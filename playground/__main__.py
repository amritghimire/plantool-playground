"""Run with python3 -m playground [--json] NAME."""
import argparse
import json
import sys

from . import greet


def main() -> None:
    parser = argparse.ArgumentParser(
        description="A tiny PlanTool workflow fixture", allow_abbrev=False
    )
    parser.add_argument("--json", action="store_true", help="output the greeting as JSON")
    parser.add_argument("name")
    args = parser.parse_args()
    name = args.name.strip()
    try:
        name.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        parser.error("name must be valid UTF-8")

    try:
        greeting = greet(name)
    except ValueError as error:
        parser.error(str(error))

    if args.json:
        payload = json.dumps({"name": name, "greeting": greeting}, ensure_ascii=False)
        sys.stdout.buffer.write((payload + "\n").encode("utf-8"))
    else:
        print(greeting)


if __name__ == "__main__":
    main()
