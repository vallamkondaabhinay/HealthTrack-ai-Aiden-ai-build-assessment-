import tempfile
import unittest
from pathlib import Path

from core.config import DATASET_PATH, TOP_N
from core.errors import PredictionError
from core.predictor import Predictor
from core.service import analyze
from ml.train import train


class ModelTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.model_path = Path(cls.tmp.name) / "model.joblib"
        cls.metrics = train(DATASET_PATH, cls.model_path, metrics_path=None)
        cls.predictor = Predictor.load(cls.model_path)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_evaluation_metrics_are_reasonable(self):
        self.assertGreater(self.metrics["accuracy"], 0.85)
        self.assertGreater(self.metrics["top3_accuracy"], 0.95)

    def test_returns_at_least_three_conditions_with_valid_confidence(self):
        predictions = self.predictor.predict(["fever", "cough"])
        self.assertGreaterEqual(len(predictions), 3)
        self.assertLessEqual(len(predictions), TOP_N)
        for p in predictions:
            self.assertGreaterEqual(p.confidence, 0.0)
            self.assertLessEqual(p.confidence, 1.0)
        confidences = [p.confidence for p in predictions]
        self.assertEqual(confidences, sorted(confidences, reverse=True))

    def test_sensible_prediction(self):
        top = self.predictor.predict(["burning urination", "frequent urination"])[0]
        self.assertEqual(top.condition, "Urinary Tract Infection")

    def test_unknown_symptoms_raise_prediction_error(self):
        with self.assertRaises(PredictionError):
            self.predictor.predict(["glowing elbows"])

    def test_missing_model_file_raises_prediction_error(self):
        with self.assertRaises(PredictionError):
            Predictor.load(Path(self.tmp.name) / "does_not_exist.joblib")

    def test_service_reports_ignored_symptoms(self):
        result = analyze(["fever"], "glowing elbows", lambda: self.predictor)
        self.assertEqual(result.symptoms, ["fever"])
        self.assertEqual(result.ignored, ["glowing elbows"])

    def test_service_fails_when_nothing_is_recognised(self):
        with self.assertRaises(PredictionError):
            analyze([], "glowing elbows", lambda: self.predictor)

    def test_service_propagates_model_loading_failure(self):
        def broken():
            raise PredictionError("boom")

        with self.assertRaises(PredictionError):
            analyze(["fever"], "", broken)


if __name__ == "__main__":
    unittest.main()
