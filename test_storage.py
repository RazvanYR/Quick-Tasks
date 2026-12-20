import json
import tempfile
import unittest
from pathlib import Path

from quicktasks.storage import load_tasks, save_tasks


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.path = Path(self.temp_dir.name) / "nested" / "tasks.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_missing_file_returns_empty_list(self):
        self.assertEqual(load_tasks(self.path), [])

    def test_save_and_load_round_trip(self):
        tasks = [{"id": 1, "title": "Cumpărături 🛒", "done": False}]
        save_tasks(self.path, tasks)
        self.assertEqual(load_tasks(self.path), tasks)

    def test_invalid_json_raises_value_error(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_text("{not-json", encoding="utf-8")
        with self.assertRaises(ValueError):
            load_tasks(self.path)

    def test_invalid_shape_raises_value_error(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_text(json.dumps({"not": "a list"}), encoding="utf-8")
        with self.assertRaises(ValueError):
            load_tasks(self.path)


if __name__ == "__main__":
    unittest.main()
