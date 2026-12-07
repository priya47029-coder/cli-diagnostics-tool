
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from diagnostics_tool.checks import (
    check_python,
    check_disk_space,
    check_developer_tools
)
from diagnostics_tool.cli import load_config
from diagnostics_tool.reports import (
    generate_json_report,
    generate_text_report
)


class TestDiagnostics(unittest.TestCase):

    def test_python_version(self):
        result = check_python()

        self.assertIn("version", result)
        self.assertIn("executable", result)

    def test_disk_space(self):
        result = check_disk_space(".")

        self.assertGreater(result["total_gb"], 0)
        self.assertGreaterEqual(result["free_gb"], 0)

    @patch("diagnostics_tool.checks.shutil.which")
    def test_missing_dependency(self, mock_which):
        mock_which.return_value = None

        result = check_developer_tools(["git"])

        self.assertFalse(result["git"])

    def test_valid_configuration(self):
        with tempfile.TemporaryDirectory() as folder:
            config_file = Path(folder) / "config.json"

            config_file.write_text(
                json.dumps({
                    "disk_path": folder,
                    "required_tools": ["git"]
                }),
                encoding="utf-8"
            )

            result = load_config(config_file)

            self.assertEqual(result["required_tools"], ["git"])

    def test_missing_configuration_file(self):
        with self.assertRaises(ValueError):
            load_config("missing_config.json")

    def test_malformed_configuration(self):
        with tempfile.TemporaryDirectory() as folder:
            config_file = Path(folder) / "bad.json"
            config_file.write_text(
                "{invalid json",
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                load_config(config_file)

    def test_report_generation(self):
        data = {
            "operating_system": "Windows",
            "python": {
                "version": "3.14.0",
                "executable": "python.exe"
            },
            "disk": {
                "total_gb": 100,
                "used_gb": 40,
                "free_gb": 60
            },
            "environment": {
                "PATH": "Available"
            },
            "developer_tools": {
                "git": True
            }
        }

        with tempfile.TemporaryDirectory() as folder:
            json_file = Path(folder) / "report.json"
            text_file = Path(folder) / "report.txt"

            generate_json_report(data, json_file)
            generate_text_report(data, text_file)

            self.assertTrue(json_file.exists())
            self.assertTrue(text_file.exists())

            with json_file.open(encoding="utf-8") as file:
                saved_data = json.load(file)

            self.assertEqual(saved_data, data)


if __name__ == "__main__":
    unittest.main()
