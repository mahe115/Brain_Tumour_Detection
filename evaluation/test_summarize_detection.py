import unittest
from summarize_detection import summarize
class MetricEvidenceTests(unittest.TestCase):
    def test_recorded_metrics(self):
        result = summarize()
        self.assertEqual(result["epoch"], 50)
        self.assertAlmostEqual(result["validation_box_metrics"]["map50"], 0.9672)
        self.assertAlmostEqual(result["validation_box_metrics"]["map50_95"], 0.80262)
        self.assertAlmostEqual(result["validation_box_metrics"]["precision"], 0.95074)
        self.assertAlmostEqual(result["validation_box_metrics"]["recall"], 0.94166)
if __name__ == "__main__":
    unittest.main()
