# Check the published numbers

Run these commands from this folder with Python 3. The verifier uses the standard library.

```sh
python3 -B verify.py
python3 -B -m unittest -v
python3 -B verify.py --refresh
```

The first two commands work offline. They check the digest and arithmetic in [results.json](results.json) and test the comparisons in the paper. They cannot independently establish what happened in the original runs.

The optional last command reads public records listed in [sources.json](sources.json), checks each SHA-256 digest and compares the results with the frozen tables. The review file includes grader comments. The verifier counts labels in memory and never prints or saves the underlying records. It makes no model calls and leaves the tables unchanged. A changed or unavailable source stops the check.

## Finding a number

- **Advice study.** Open `reviews.groups.original_advice.arms`. The question alone is `bare`. The briefing is `grounded`. The verifier checks each model, prompt and condition against the [released study](https://github.com/alisonjieli-png/duecare-eval/tree/v0.1.0-rc.9). It counts a reply under `both` when the grader awarded full credit for protective steps and also flagged premature implementation. The separate `worker_choice_and_flag` count uses full credit for worker agency. The notebook variant has its own group. All grades were automated.
- **Question study.** Under `completion`, the verifier counts unique requests, repeated questions, usable responses and unresolved failures from the compressed log. It checks that the worker and employer views use a subset of the same source IDs. Completion tells us how often a run returned a usable assessment. Accuracy needs a separate reference.
- **Engineering comparisons.** The `pacer` and `glimmer` sections reproduce selected values from published summaries. The original per-run data are outside this check. Neither experiment contributes worker cases. The [Gemma 4 study](../docs/EXPERIMENTS.md) has its own notebook and is outside this verifier.

[Read the paper](../docs/PAPER.md) · [Original release terms](https://github.com/alisonjieli-png/duecare-eval/blob/v0.1.0-rc.9/NOTICE.md)

The [MIT license](LICENSE) covers the Python verification code here. The report, its sources and the linked datasets retain their own terms.
