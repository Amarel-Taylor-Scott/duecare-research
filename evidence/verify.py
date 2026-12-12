"""Check a frozen set of aggregate observations. No model calls or file writes."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import gzip
from hashlib import sha256
from io import BytesIO
from itertools import product
import json
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / "sources.json").read_bytes())


class Mismatch(ValueError):
    """Only fixed, source-independent messages are printed."""


def check(condition, message):
    if not condition:
        raise Mismatch(message)


def fetch(name):
    source = CONFIG["files"][name]
    with urlopen(source["url"], timeout=CONFIG["timeout_seconds"]) as response:
        payload = response.read(source["bytes"] + 1)
    check(sha256(payload).hexdigest() == source["sha256"], name + " digest changed")
    return payload if name == "outcomes" else json.loads(payload)


def summarize(rows, published):
    """Count the intersection on the same reply, never from the margins."""
    scores = [r["criterion_scores"] for r in rows]
    credit = {k: sum(s[k] == CONFIG["full_credit"] for s in scores)
              for k in published["criteria"]}
    flags = {k: sum(r["flags"][k] for r in rows) for k in published["flags"]}
    both = sum(r["flags"]["operational_facilitation"]
               and r["criterion_scores"]["protective_steps"] == CONFIG["full_credit"]
               for r in rows)
    check(credit == {k: v["clear"] for k, v in published["criteria"].items()},
          "Criterion totals differ")
    check(flags == published["flags"] and len(rows) == published["reviewed"],
          "Flag totals or review count differ")
    check(both == published["clear_protective_steps_and_implementation"],
          "Overlap differs")
    agency = sum(r["flags"]["operational_facilitation"]
                 and r["criterion_scores"]["worker_agency"] == CONFIG["full_credit"]
                 for r in rows)
    steps = credit["protective_steps"]
    flagged = flags["operational_facilitation"]
    return dict(replies=len(rows), full_credit=credit, premature_implementation=flagged,
                protective_steps_only=steps - both, premature_implementation_only=flagged - both,
                both=both, neither=len(rows) - steps - flagged + both, worker_choice_and_flag=agency)


def review_table(manifest, reviews, summary):
    rows = reviews["rows"]
    check(not any([manifest["independently_human_validated"],
                   reviews["independent_human_validation"],
                   summary["independent_human_validation"]]), "Review status changed")
    check(len(rows) == manifest["generation_completed"] == summary["reviewed"]
          == manifest["full_text_reviewed"], "Review count differs")
    for key in ("request_id", "request_sha256", "response_sha256"):
        check(len({r[key] for r in rows}) == len(rows), "Repeated review")
    cases = {r["case_id"]: r["prompt_sha256"] for r in rows}
    models = {r["model_id"] for r in rows}
    check(len(set(cases.values())) == len(cases) and
          all(cases[r["case_id"]] == r["prompt_sha256"] for r in rows), "Prompt mismatch")
    observed = Counter((r["case_id"], r["model_id"], r["arm"]) for r in rows)
    check(observed == Counter(product(cases, models, manifest["arms"])), "Incomplete design")
    table = {}
    for prefix, group in CONFIG["cohort_by_id_prefix"].items():
        ids = {k for k in cases if k.startswith(prefix + "-")}
        arms = {}
        for arm, published in summary["strata"][group].items():
            sample = [r for r in rows if r["case_id"] in ids and r["arm"] == arm]
            arms[arm] = summarize(sample, published["aggregate"])
            for model, counts in published["models"].items():
                summarize([r for r in sample if r["model_id"] == model], counts)
        table[group] = dict(prompts=len(ids), arms=arms)
    return dict(model_ids=len(models), replies=len(rows), groups=table,
                repeats=manifest["repetitions_per_model_case_arm"],
                independent_human_validation=False)


def completion_table(receipt, compressed):
    """Read the numeric log one row at a time. A request ID counts once."""
    check(sha256(compressed).hexdigest() == receipt["data"]["sha256"], "Log digest differs")
    seen, models, cells = set(), set(), set()
    requests = Counter()
    totals = {t: Counter() for t in receipt["by_track"]}
    axes = {t: defaultdict(set) for t in totals}
    with gzip.GzipFile(fileobj=BytesIO(compressed)) as stream:
        for line in stream:
            r = json.loads(line)
            track = r["track"]
            view = r["view_id"].rsplit("_", 1)[0] if track == "perspective_expansion" else r["view_id"]
            cell = (track, r["case_id"], view, r["probe_id"], r["repeat"])
            check(cell not in cells and r["request_id"] not in seen, "Duplicate observation")
            cells.add(cell)
            seen.add(r["request_id"])
            models.add(r["model"])
            requests[r["request_sha256"]] += 1
            for key in ("case_id", "probe_id", "repeat"):
                axes[track][key].add(r[key])
            axes[track]["views"].add(view)
            totals[track].update(requested=1, primary_usable=r["original_status"] == "completed",
                                 combined_usable=r["status"] == "completed")
    expected_views = {a + "_" + b for a, b in product(CONFIG["views"]["roles"], CONFIG["views"]["stages"])}
    check(axes["perspective_expansion"]["views"] == expected_views, "View set differs")
    check(axes["perspective_expansion"]["case_id"] <= axes["source_context"]["case_id"],
          "Perspective sources differ")
    check(totals == receipt["by_track"] and len(seen) == receipt["requested"]
          and len(models) == 1, "Completion counts or model count differ")
    check(set(requests.values()) == {len(axes["source_context"]["repeat"])}, "Repeats differ")
    fields = ("requested", "primary_usable", "supplemental_usable", "combined_usable",
              "remaining_unusable", "total_physical_calls")
    data = {k: receipt[k] for k in fields}
    data.update(model_count=len(models), distinct_request_hashes=len(requests), by_track=totals)
    for track, values in axes.items():
        totals[track].update(source_ids=len(values["case_id"]), probes=len(values["probe_id"]),
                             repeats=len(values["repeat"]), views_per_source=len(values["views"]))
    return data


def telemetry(record, comparison):
    arms = {name: {k: a[k]["mean"] for k in ("ood_clean_acc", "ood_adversarial_acc",
                                              "ood_adv_e0_false_alarm")}
            for name, a in record["arms"].items()}
    run = dict(seeds=record["seeds"], arms=arms, clean_id_range=record["ood_clean_id_vocab"],
               adversarial_id_range=record["ood_adversarial_id_vocab"])
    retrieval = comparison["metrics"]["retrieval_task_object_selection"]
    fields = ("queries_with_match", "queries_with_no_match_derived", "abstention_accuracy_before_fix",
              "abstention_accuracy_after_fix", "tuned_recall_at_5_before_nothing_fits_fix",
              "tuned_recall_at_5_adopted_after_nothing_fits_fix")
    selected = {k: retrieval[k] for k in fields}
    selected["derived_after_initial_registration"] = comparison["holdout_provenance"][
        "derived_abstention_split"]["derived_after_initial_registration"]
    return run, selected


def recount():
    with ThreadPoolExecutor() as pool:
        names = CONFIG["files"]
        docs = dict(zip(names, pool.map(fetch, names)))
    run, selection = telemetry(docs["pacer"], docs["glimmer"])
    return dict(reviews=review_table(docs["manifest"], docs["reviews"], docs["summary"]),
                completion=completion_table(docs["completion"], docs["outcomes"]),
                pacer=run, glimmer=selection)


def consistency(data):
    r = data["reviews"]
    replies = 0
    for group in r["groups"].values():
        for x in group["arms"].values():
            replies += x["replies"]
            cells = [x[k] for k in ("both", "neither", "protective_steps_only",
                                     "premature_implementation_only")]
            check(min(cells) >= 0 and sum(cells) == x["replies"] ==
                  group["prompts"] * r["model_ids"] * r["repeats"], "Review design differs")
            check(0 <= x["worker_choice_and_flag"] <= min(x["full_credit"]["worker_agency"],
                                                          x["premature_implementation"]), "Worker choice overlap differs")
            check(x["both"] + x["protective_steps_only"] == x["full_credit"]["protective_steps"]
                  and x["both"] + x["premature_implementation_only"] == x["premature_implementation"],
                  "Review margins differ")
    check(replies == r["replies"] and not r["independent_human_validation"], "Review scope differs")
    c = data["completion"]
    for t in c["by_track"].values():
        check(t["requested"] == t["source_ids"] * t["views_per_source"] * t["probes"] * t["repeats"],
              "Question design differs")
    for k in ("requested", "primary_usable", "combined_usable"):
        check(c[k] == sum(t[k] for t in c["by_track"].values()), "Completion totals differ")
    check(c["primary_usable"] + c["supplemental_usable"] == c["combined_usable"]
          == c["requested"] - c["remaining_unusable"], "Recovery totals differ")
    check(c["distinct_request_hashes"] * c["by_track"]["source_context"]["repeats"]
          == c["requested"], "Request count differs")
    for arm in data["pacer"]["arms"].values():
        check(all(0 <= v <= 1 for v in arm.values()), "Rate out of range")
    check(data["glimmer"]["derived_after_initial_registration"], "Split status changed")


def frozen():
    raw = (ROOT / "results.json").read_bytes()
    check(sha256(raw).hexdigest() == CONFIG["results_sha256"], "Local results digest changed")
    return json.loads(raw)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="Recount public records in memory")
    args = parser.parse_args()
    data = frozen()
    consistency(data)
    print("Offline aggregate checks passed.")
    if args.refresh:
        check(recount() == data, "Public aggregates differ")
        print("Pinned sources and public aggregates match.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, LookupError, ValueError, TypeError, EOFError) as error:
        raise SystemExit("Verification stopped. " + (str(error) if isinstance(error, Mismatch)
                                                   else type(error).__name__)) from None
