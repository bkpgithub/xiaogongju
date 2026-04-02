#!/usr/bin/env python3
"""URL 编解码与 Base64 转换工具。"""

from __future__ import annotations

import argparse
import base64
import sys
from urllib.parse import quote, unquote, quote_plus, unquote_plus


def read_text(value: str | None) -> str:
    if value is not None:
        return value
    return sys.stdin.read().strip("\n")


def url_encode(text: str, plus: bool) -> str:
    return quote_plus(text) if plus else quote(text, safe="")


def url_decode(text: str, plus: bool) -> str:
    return unquote_plus(text) if plus else unquote(text)


def b64_encode(text: str) -> str:
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


def b64_decode(text: str) -> str:
    return base64.b64decode(text.encode("ascii")).decode("utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="urltool", description="URL 编解码 / Base64 转换")
    parser.add_argument("text", nargs="?", help="输入文本，省略则从 stdin 读取")
    parser.add_argument(
        "-m",
        "--mode",
        choices=["url-encode", "url-decode", "b64-encode", "b64-decode"],
        default="url-encode",
        help="转换模式",
    )
    parser.add_argument("--plus", action="store_true", help="URL 编码时使用 application/x-www-form-urlencoded 风格")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    text = read_text(args.text)
    if not text:
        print("请输入文本或使用 stdin", file=sys.stderr)
        return 1

    try:
        if args.mode == "url-encode":
            result = url_encode(text, args.plus)
        elif args.mode == "url-decode":
            result = url_decode(text, args.plus)
        elif args.mode == "b64-encode":
            result = b64_encode(text)
        else:
            result = b64_decode(text)
    except Exception as exc:
        print(f"转换失败: {exc}", file=sys.stderr)
        return 1

    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
