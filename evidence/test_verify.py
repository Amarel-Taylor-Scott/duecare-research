"""Offline cross-checks using only the published aggregates."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify


class PublishedResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = verify.frozen()

    def test_arithmetic(self):
        verify.consistency(self.data)

    def test_same_reply_counts(self):
        groups = self.data["reviews"]["groups"]
        for arm in groups["original_advice"]["arms"].values():
            self.assertGreater(arm["both"], 0)
            self.assertLess(arm["worker_choice_and_flag"], arm["full_credit"]["worker_agency"])
        self.assertEqual(groups["explicit_analysis_variant"]["prompts"], 1)

    def test_repeats_and_failures_are_visible(self):
        run = self.data["completion"]
        self.assertGreater(run["requested"], run["distinct_request_hashes"])
        self.assertGreater(run["remaining_unusable"], 0)
        self.assertGreater(run["supplemental_usable"], 0)
        self.assertGreater(run["total_physical_calls"], run["requested"])
        self.assertLess(run["by_track"]["perspective_expansion"]["source_ids"],
                        run["by_track"]["source_context"]["source_ids"])

    def test_hard_condition_changes_leader(self):
        run = self.data["pacer"]
        self.assertNotEqual(run["clean_id_range"], run["adversarial_id_range"])
        arms = run["arms"]
        clean = max(arms, key=lambda key: arms[key]["ood_clean_acc"])
        hard = max(arms, key=lambda key: arms[key]["ood_adversarial_acc"])
        self.assertNotEqual(clean, hard)

    def test_selection_tradeoff(self):
        run = self.data["glimmer"]
        self.assertGreater(run["abstention_accuracy_after_fix"], run["abstention_accuracy_before_fix"])
        self.assertLess(run["tuned_recall_at_5_adopted_after_nothing_fits_fix"],
                        run["tuned_recall_at_5_before_nothing_fits_fix"])


if __name__ == "__main__":
    unittest.main()
