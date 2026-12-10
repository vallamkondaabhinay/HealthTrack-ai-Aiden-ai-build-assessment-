import tempfile
import unittest
from pathlib import Path

from core.predictor import Prediction
from core.service import AnalysisResult
from core.storage import list_results, save_result


class StorageTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name) / "nested" / "test.db"

    def tearDown(self):
        self.tmp.cleanup()

    def _result(self):
        return AnalysisResult(
            ["fever"], [], [Prediction("Influenza", 0.6), Prediction("COVID-19", 0.3), Prediction("Dengue Fever", 0.1)]
        )

    def test_save_and_list_roundtrip(self):
        saved_id = save_result(self._result(), self.db)
        items = list_results(self.db)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0].id, saved_id)
        self.assertEqual(items[0].symptoms, ["fever"])
        self.assertEqual(items[0].predictions[0]["condition"], "Influenza")

    def test_newest_first(self):
        first = save_result(self._result(), self.db)
        second = save_result(self._result(), self.db)
        self.assertEqual([i.id for i in list_results(self.db)], [second, first])

    def test_empty_database(self):
        self.assertEqual(list_results(self.db), [])


if __name__ == "__main__":
    unittest.main()
