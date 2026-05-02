#!/usr/bin/env python3
"""随机密码生成工具。"""

from __future__ import annotations

import argparse
import secrets
import string
import sys


def build_charset(use_lower: bool, use_upper: bool, use_digit: bool, use_symbol: bool, custom: str) -> str:
    chars = ""
    if use_lower:
        chars += string.ascii_lowercase
    if use_upper:
        chars += string.ascii_uppercase
    if use_digit:
        chars += string.digits
    if use_symbol:
        chars += "!@#$%^&*-_=+"
    chars += custom
    return chars


def generate_password(length: int, charset: str, count: int) -> list[str]:
    return ["".join(secrets.choice(charset) for _ in range(length)) for _ in range(count)]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pwdgen", description="安全随机密码生成")
    parser.add_argument("-l", "--length", type=int, default=16, help="密码长度，默认 16")
    parser.add_argument("-n", "--count", type=int, default=1, help="生成数量，默认 1")
    parser.add_argument("--no-lower", action="store_true", help="不包含小写字母")
    parser.add_argument("--no-upper", action="store_true", help="不包含大写字母")
    parser.add_argument("--no-digit", action="store_true", help="不包含数字")
    parser.add_argument("--symbol", action="store_true", help="包含特殊符号")
    parser.add_argument("--custom", default="", help="额外可用字符")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.length < 4:
        print("密码长度至少为 4", file=sys.stderr)
        return 1
    if args.count < 1:
        print("生成数量至少为 1", file=sys.stderr)
        return 1

    charset = build_charset(
        not args.no_lower,
        not args.no_upper,
        not args.no_digit,
        args.symbol,
        args.custom,
    )
    if not charset:
        print("字符集为空，请至少启用一种字符类型", file=sys.stderr)
        return 1

    passwords = generate_password(args.length, charset, args.count)
    for idx, pwd in enumerate(passwords, start=1):
        if args.count > 1:
            print(f"{idx:02d}. {pwd}")
        else:
            print(pwd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
