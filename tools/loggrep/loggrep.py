#!/usr/bin/env python3
"""日志快速检索工具。"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


def match_line(line: str, keyword: str | None, pattern: re.Pattern | None, ignore_case: bool) -> bool:
    if keyword:
        hay = line.lower() if ignore_case else line
        needle = keyword.lower() if ignore_case else keyword
        if needle not in hay:
            return False
    if pattern and not pattern.search(line):
        return False
    return True


def tail_lines(path: Path, count: int) -> list[str]:
    with path.open("r", encoding="utf-8", errors="replace") as f:
        return f.readlines()[-count:]


def grep_file(
    path: Path,
    keyword: str | None,
    pattern: re.Pattern | None,
    ignore_case: bool,
    invert: bool,
    limit: int,
) -> list[tuple[int, str]]:
    results: list[tuple[int, str]] = []
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for lineno, line in enumerate(f, start=1):
            matched = match_line(line, keyword, pattern, ignore_case)
            if invert:
                matched = not matched
            if matched:
                results.append((lineno, line.rstrip("\n")))
                if limit and len(results) >= limit:
                    break
    return results


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="loggrep",
        description="日志关键字 / 正则检索与尾部查看",
    )
    parser.add_argument("file", type=Path, help="日志文件路径")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-k", "--keyword", help="关键字搜索")
    group.add_argument("-e", "--regex", help="正则表达式搜索")
    parser.add_argument("-i", "--ignore-case", action="store_true", help="忽略大小写")
    parser.add_argument("-v", "--invert", action="store_true", help="反向匹配")
    parser.add_argument("-n", "--limit", type=int, default=0, help="最多输出条数，0 为不限")
    parser.add_argument("--tail", type=int, help="仅查看末尾 N 行")
    parser.add_argument("--stats", action="store_true", help="统计各级别日志出现次数")
    return parser


def print_stats(lines: list[str]) -> None:
    levels = ("ERROR", "WARN", "WARNING", "INFO", "DEBUG")
    counter: Counter[str] = Counter()
    for line in lines:
        upper = line.upper()
        for level in levels:
            if level in upper:
                counter[level] += 1
                break
    print("日志级别统计:")
    for level, count in counter.most_common():
        print(f"  {level:8s} {count}")


def main() -> int:
    args = build_parser().parse_args()
    path = args.file

    if not path.is_file():
        print(f"文件不存在: {path}", file=sys.stderr)
        return 1

    if args.tail:
        lines = tail_lines(path, args.tail)
        for line in lines:
            print(line.rstrip("\n"))
        return 0

    pattern = re.compile(args.regex, re.IGNORECASE if args.ignore_case else 0) if args.regex else None

    if args.stats:
        with path.open("r", encoding="utf-8", errors="replace") as f:
            print_stats(f.readlines())
        return 0

    if not args.keyword and not args.regex:
        print("请指定 -k/--keyword 或 -e/--regex，或使用 --tail / --stats", file=sys.stderr)
        return 1

    results = grep_file(path, args.keyword, pattern, args.ignore_case, args.invert, args.limit)
    if not results:
        print("未找到匹配行")
        return 0

    for lineno, line in results:
        print(f"{lineno:6d}| {line}")

    print(f"\n共 {len(results)} 条匹配")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
