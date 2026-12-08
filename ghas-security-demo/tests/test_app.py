import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from app import app
from debug_lab import run_debug_lab


class LabTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_index_and_customer_search(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        response = self.client.get("/customers", query_string={"name": "Avery"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Avery Example", response.data)
        self.assertNotIn(b"Jordan Sample", response.data)
        self.assertNotIn(b"Jordan Sample", self.client.get(
            "/customers", query_string={"name": "Not a customer"}
        ).data)

    def test_greeting_renders_html_input(self):
        response = self.client.get("/greeting", query_string={"name": "<b>demo</b>"})
        self.assertIn(b"<b>demo</b>", response.data)

    def test_echo_passes_input_to_shell_without_running_a_command(self):
        with patch("app.subprocess.run") as run:
            run.return_value.stdout = "hello\n"
            response = self.client.get("/echo", query_string={"text": "hello"})
        self.assertEqual(response.status_code, 200)
        run.assert_called_once_with(
            "echo hello", shell=True, capture_output=True, text=True, check=True
        )

    def test_note_reads_selected_temporary_file(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "note.txt"
            path.write_text("synthetic note", encoding="utf-8")
            response = self.client.get("/note", query_string={"path": str(path)})
        self.assertIn(b"synthetic note", response.data)

    def test_debug_example_is_local_and_explicit(self):
        with patch.object(app, "run") as run:
            run_debug_lab()
        run.assert_called_once_with(
            host="127.0.0.1", port=5057, debug=True, use_reloader=False
        )


if __name__ == "__main__":
    unittest.main()
