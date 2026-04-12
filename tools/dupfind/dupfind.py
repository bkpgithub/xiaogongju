#!/usr/bin/env python3
"""重复文件查找工具。"""

from __future__ import annotations

import argparse
import hashlib
import sys
from collections import defaultdict
from pathlib import Path


def file_hash(path: Path, algorithm: str = "md5") -> str:
    h = hashlib.new(algorithm)
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def scan_duplicates(root: Path, glob_pattern: str, min_size: int) -> dict[str, list[Path]]:
    by_size: dict[int, list[Path]] = defaultdict(list)
    for path in sorted(root.rglob(glob_pattern)):
        if not path.is_file():
            continue
        size = path.stat().st_size
        if size < min_size:
            continue
        by_size[size].append(path)

    duplicates: dict[str, list[Path]] = defaultdict(list)
    for size, paths in by_size.items():
        if len(paths) < 2:
            continue
        by_hash: dict[str, list[Path]] = defaultdict(list)
        for path in paths:
            digest = file_hash(path)
            by_hash[digest].append(path)
        for digest, group in by_hash.items():
            if len(group) > 1:
                duplicates[digest].extend(group)
    return duplicates


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="dupfind", description="按哈希查找重复文件")
    parser.add_argument("directory", type=Path, help="扫描目录")
    parser.add_argument("-g", "--glob", default="*", help="文件匹配模式")
    parser.add_argument("--min-size", type=int, default=1, help="最小文件大小（字节）")
    parser.add_argument("--summary", action="store_true", help="仅输出摘要")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    root = args.directory.resolve()
    if not root.is_dir():
        print(f"目录不存在: {root}", file=sys.stderr)
        return 1

    duplicates = scan_duplicates(root, args.glob, args.min_size)
    if not duplicates:
        print("未发现重复文件")
        return 0

    groups = list(duplicates.values())
    wasted = sum(sum(p.stat().st_size for p in g[1:]) for g in groups)

    if args.summary:
        print(f"重复组数: {len(groups)}")
        print(f"涉及文件: {sum(len(g) for g in groups)}")
        print(f"可释放空间: {wasted} 字节 ({wasted / 1024 / 1024:.2f} MB)")
        return 0

    for idx, group in enumerate(groups, start=1):
        print(f"=== 重复组 #{idx} ({group[0].stat().st_size} 字节) ===")
        for path in group:
            print(f"  {path}")
        print()

    print(f"共 {len(groups)} 组重复，预计可释放 {wasted / 1024 / 1024:.2f} MB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
