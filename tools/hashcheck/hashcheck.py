#!/usr/bin/env python3
"""文件哈希校验工具。"""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path


SUPPORTED_ALGOS = ("md5", "sha1", "sha256", "sha512")


def compute_hash(file_path: Path, algorithm: str, chunk_size: int = 8192) -> str:
    h = hashlib.new(algorithm)
    with file_path.open("rb") as f:
        while chunk := f.read(chunk_size):
            h.update(chunk)
    return h.hexdigest()


def verify_hash(file_path: Path, algorithm: str, expected: str) -> bool:
    actual = compute_hash(file_path, algorithm)
    return actual.lower() == expected.lower()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hashcheck",
        description="计算或校验文件 MD5 / SHA 哈希值",
    )
    parser.add_argument("files", nargs="+", type=Path, help="目标文件")
    parser.add_argument(
        "-a",
        "--algorithm",
        choices=SUPPORTED_ALGOS,
        default="sha256",
        help="哈希算法，默认 sha256",
    )
    parser.add_argument("--verify", help="期望哈希值，用于校验")
    parser.add_argument("--relative", action="store_true", help="输出相对路径")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    exit_code = 0

    for file_path in args.files:
        if not file_path.is_file():
            print(f"文件不存在: {file_path}", file=sys.stderr)
            exit_code = 1
            continue

        digest = compute_hash(file_path, args.algorithm)
        display = file_path.name if args.relative else str(file_path)

        if args.verify:
            ok = verify_hash(file_path, args.algorithm, args.verify)
            status = "PASS" if ok else "FAIL"
            print(f"[{status}] {display}")
            if not ok:
                print(f"  expected: {args.verify.lower()}")
                print(f"  actual:   {digest}")
                exit_code = 1
        else:
            print(f"{digest}  {display}")

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
