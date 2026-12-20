import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from quicktasks.cli import run


class CliTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = str(Path(self.temp_dir.name) / "tasks.json")
        self.env = patch.dict(os.environ, {"QUICKTASKS_DATA": self.data_file})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        self.temp_dir.cleanup()

    def invoke(self, args):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = run(args)
        return code, output.getvalue()

    def test_add_list_done_remove_flow(self):
        code, output = self.invoke(["add", "Read a book"])
        self.assertEqual(code, 0)
        self.assertIn("Added task #1", output)

        code, output = self.invoke(["list"])
        self.assertEqual(code, 0)
        self.assertIn("[ ] #1 Read a book", output)

        code, output = self.invoke(["done", "1"])
        self.assertEqual(code, 0)
        self.assertIn("Completed task #1", output)

        code, output = self.invoke(["list"])
        self.assertIn("[x] #1 Read a book", output)

        code, output = self.invoke(["remove", "1"])
        self.assertEqual(code, 0)
        self.assertIn("Removed task #1", output)

    def test_unknown_task_returns_error(self):
        code, _ = self.invoke(["done", "404"])
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
