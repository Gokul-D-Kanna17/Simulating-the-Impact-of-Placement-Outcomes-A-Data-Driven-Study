import unittest

from analysis.reproduce_scenarios import ROOT, prepare, project, summaries


class ScenarioTests(unittest.TestCase):
    def test_baseline_and_simple_projection(self):
        # 25% of records have backlogs; placement rates by group are .2 and .6.
        self.assertAlmostEqual(project(.5, .25, .2, .6, 0), .5)
        self.assertAlmostEqual(project(.5, .25, .2, .6, .5), .55)
        self.assertAlmostEqual(project(.5, .25, .2, .6, 1), .6)

    def test_mover_rate_sensitivity(self):
        self.assertAlmostEqual(project(.5, .25, .2, .6, .5, mover_rate=.4), .525)
        self.assertAlmostEqual(project(.5, .25, .2, .6, .5, mover_rate=.2), .5)

    def test_reject_inconsistent_inputs(self):
        with self.assertRaises(ValueError):
            project(.5, .25, .2, .6, 1.1)
        with self.assertRaises(ValueError):
            project(.4, .25, .2, .6, .5)

    def test_repository_snapshot_matches_original_notebook_table(self):
        raw, frame = prepare(ROOT / "data" / "Student_records.csv")
        _, output = summaries(frame)
        self.assertEqual((raw, len(frame)), (990, 956))
        self.assertEqual(output["projected_placement_pct"].round(2).tolist(),
                         [49.27, 51.62, 53.97, 56.32, 58.67, 61.02])


if __name__ == "__main__":
    unittest.main()
