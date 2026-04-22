#!/usr/bin/env python3
"""CSV 快速预览与分析工具。"""

from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path


def read_rows(path: Path, delimiter: str, encoding: str) -> list[list[str]]:
    with path.open("r", encoding=encoding, newline="") as f:
        return list(csv.reader(f, delimiter=delimiter))


def print_head(rows: list[list[str]], limit: int) -> None:
    if not rows:
        print("空文件")
        return
    header = rows[0]
    print(f"列数: {len(header)} | 行数(含表头): {len(rows)}")
    print("表头:", " | ".join(header))
    print("-" * 60)
    for row in rows[1 : limit + 1]:
        print(" | ".join(row))


def filter_rows(rows: list[list[str]], column: int, keyword: str) -> list[list[str]]:
    if not rows:
        return []
    result = [rows[0]]
    for row in rows[1:]:
        if column < len(row) and keyword in row[column]:
            result.append(row)
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="csvpeek", description="CSV 预览、统计与筛选")
    parser.add_argument("file", type=Path, help="CSV 文件路径")
    parser.add_argument("-n", "--head", type=int, default=10, help="预览前 N 行，默认 10")
    parser.add_argument("-d", "--delimiter", default=",", help="分隔符，默认逗号")
    parser.add_argument("--encoding", default="utf-8", help="文件编码，默认 utf-8")
    parser.add_argument("-c", "--column", type=int, help="筛选列索引（从 0 开始）")
    parser.add_argument("-k", "--keyword", help="筛选关键字")
    parser.add_argument("--stats", action="store_true", help="仅输出统计信息")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    path = args.file
    if not path.is_file():
        print(f"文件不存在: {path}", file=sys.stderr)
        return 1

    try:
        rows = read_rows(path, args.delimiter, args.encoding)
    except UnicodeDecodeError:
        print("编码错误，请尝试 --encoding gbk", file=sys.stderr)
        return 1

    if args.column is not None and args.keyword:
        rows = filter_rows(rows, args.column, args.keyword)
        print(f"筛选后行数(含表头): {len(rows)}\n")

    if args.stats:
        data_rows = max(len(rows) - 1, 0)
        cols = len(rows[0]) if rows else 0
        print(f"文件: {path.name}")
        print(f"列数: {cols}")
        print(f"数据行数: {data_rows}")
        return 0

    print_head(rows, args.head)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
