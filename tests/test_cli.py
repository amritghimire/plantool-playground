import json
import subprocess
import sys
import unittest


class CliTests(unittest.TestCase):
    def run_cli(self, *args, text=True):
        return subprocess.run(
            [sys.executable, "-m", "playground", *args],
            capture_output=True,
            text=text,
        )

    def test_success(self):
        result = self.run_cli("Ada")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "Hello, Ada!\n")
        self.assertEqual(result.stderr, "")

    def test_name_with_surrounding_whitespace(self):
        result = self.run_cli(" Ada ")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "Hello, Ada!\n")
        self.assertEqual(result.stderr, "")

    def test_json_output(self):
        for name in ("Ada", "Zoë 東京"):
            with self.subTest(name=name):
                result = self.run_cli("--json", f" {name} ", text=False)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, b"")
                output = result.stdout.decode("utf-8")
                self.assertEqual(
                    json.loads(output),
                    {"name": name, "greeting": f"Hello, {name}!"},
                )
                self.assertIn(name.encode("utf-8"), result.stdout)

    def test_blank_name(self):
        for flags in ((), ("--json",)):
            for name in ("", " \t "):
                with self.subTest(flags=flags, name=name):
                    result = self.run_cli(*flags, name)
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(result.stdout, "")
                    self.assertTrue(result.stderr.startswith("usage: "))
                    self.assertTrue(result.stderr.endswith(": error: name must not be empty\n"))

    def test_missing_name(self):
        for flags in ((), ("--json",)):
            with self.subTest(flags=flags):
                result = self.run_cli(*flags)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("the following arguments are required: name", result.stderr)

    def test_unknown_option(self):
        for flags in ((), ("--json",)):
            with self.subTest(flags=flags):
                result = self.run_cli(*flags, "Ada", "--unknown")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("unrecognized arguments: --unknown", result.stderr)

    def test_abbreviated_json_option_is_rejected(self):
        result = self.run_cli("--j", "Ada")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("unrecognized arguments: --j", result.stderr)

    def test_extra_positional_argument(self):
        result = self.run_cli("Ada", "Lovelace")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("unrecognized arguments: Lovelace", result.stderr)
