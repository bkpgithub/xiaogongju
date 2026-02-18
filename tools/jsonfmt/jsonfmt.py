#!/usr/bin/env python3
"""JSON ??? / ?? / ?????"""

from __future__ import annotations

__version__ = "0.1.1"

import argparse
import json
import sys
from pathlib import Path


def load_json(text: str) -> object:
    return json.loads(text)


def format_json(data: object, indent: int, sort_keys: bool) -> str:
    return json.dumps(data, ensure_ascii=False, indent=indent, sort_keys=sort_keys)


def minify_json(data: object) -> str:
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def validate_json(text: str) -> tuple[bool, str]:
    try:
        load_json(text)
        return True, "JSON ????"
    except json.JSONDecodeError as exc:
        return False, f"JSON ????: ? {exc.lineno} ?, ? {exc.colno} ? - {exc.msg}"


def read_input(path: str | None) -> str:
    if path in (None, "-"):
        return sys.stdin.read()
    return Path(path).read_text(encoding="utf-8")


def write_output(text: str, path: str | None) -> None:
    if path in (None, "-"):
        sys.stdout.write(text)
        if not text.endswith("\n"):
            sys.stdout.write("\n")
        return
    Path(path).write_text(text + ("\n" if not text.endswith("\n") else ""), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="jsonfmt",
        description="JSON ???????????",
    )
    parser.add_argument("input", nargs="?", help="??????????? stdin ??")
    parser.add_argument("-o", "--output", help="????????????? stdout")
    parser.add_argument(
        "-m",
        "--mode",
        choices=["format", "minify", "validate"],
        default="format",
        help="????: format(???) / minify(??) / validate(??)",
    )
    parser.add_argument("--indent", type=int, default=2, help="???????? 2")
    parser.add_argument("--sort-keys", action="store_true", help="? key ?????")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    text = read_input(args.input)

    if args.mode == "validate":
        ok, message = validate_json(text)
        print(message)
        return 0 if ok else 1

    try:
        data = load_json(text)
    except json.JSONDecodeError as exc:
        print(f"????: ? {exc.lineno} ? - {exc.msg}", file=sys.stderr)
        return 1

    if args.mode == "minify":
        result = minify_json(data)
    else:
        result = format_json(data, args.indent, args.sort_keys)

    write_output(result, args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
