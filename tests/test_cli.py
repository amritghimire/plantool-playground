import json
import os
import subprocess
import sys
import unittest


class CliTests(unittest.TestCase):
    def run_cli(self, *args, env=None):
        return subprocess.run(
            [sys.executable, "-m", "playground", *args],
            capture_output=True,
            env=env,
        )

    def test_success(self):
        result = self.run_cli("Ada")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.replace(b"\r\n", b"\n"), b"Hello, Ada!\n")
        self.assertEqual(result.stderr, b"")

    def test_name_with_surrounding_whitespace(self):
        result = self.run_cli("  Ada  ")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.replace(b"\r\n", b"\n"), b"Hello, Ada!\n")
        self.assertEqual(result.stderr, b"")

    def test_json_name_with_surrounding_whitespace(self):
        result = self.run_cli("--json", " Ada ")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        self.assertEqual(
            json.loads(result.stdout.decode("utf-8")),
            {"name": "Ada", "greeting": "Hello, Ada!"},
        )

    def test_json_unicode_with_ascii_stdout(self):
        env = dict(os.environ, PYTHONIOENCODING="ascii:strict", PYTHONUTF8="1")
        result = self.run_cli("--json", " Zoë ", env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, b"")
        self.assertIn("Zoë".encode("utf-8"), result.stdout)
        self.assertEqual(
            json.loads(result.stdout.decode("utf-8")),
            {"name": "Zoë", "greeting": "Hello, Zoë!"},
        )

    def test_blank_name(self):
        for options in ((), ("--json",)):
            with self.subTest(options=options):
                result = self.run_cli(*options, " ")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                stderr = result.stderr.replace(b"\r\n", b"\n")
                self.assertTrue(stderr.endswith(b"error: name must not be empty\n"))

    @unittest.skipUnless(os.name == "posix", "requires byte-valued process arguments")
    def test_unencodable_name(self):
        env = dict(os.environ, PYTHONUTF8="1")
        for options in ((), ("--json",)):
            with self.subTest(options=options):
                result = self.run_cli(*options, b"Ada\xff", env=env)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                stderr = result.stderr.replace(b"\r\n", b"\n")
                self.assertTrue(stderr.endswith(b"error: name must be valid UTF-8\n"))

    def test_missing_name(self):
        for options in ((), ("--json",)):
            with self.subTest(options=options):
                result = self.run_cli(*options)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertIn(b"the following arguments are required: name", result.stderr)

    def test_unknown_option(self):
        for option in ("--unknown", "--j"):
            with self.subTest(option=option):
                result = self.run_cli(option, "Ada")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, b"")
                self.assertIn(f"unrecognized arguments: {option}".encode("ascii"), result.stderr)

    def test_extra_positional_argument(self):
        result = self.run_cli("Ada", "Lovelace")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, b"")
        self.assertIn(b"unrecognized arguments: Lovelace", result.stderr)
