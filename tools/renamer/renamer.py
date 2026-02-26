#!/usr/bin/env python3
"""??????????"""

from __future__ import annotations

__version__ = "0.1.1"

import argparse
import re
import sys
from pathlib import Path


def preview_rename(src: Path, dst: Path) -> str:
    return f"{src.name}  ->  {dst.name}"


def apply_pattern(name: str, pattern: str, replacement: str) -> str:
    return re.sub(pattern, replacement, name)


def sequential_name(index: int, width: int, prefix: str, suffix: str, ext: str) -> str:
    return f"{prefix}{index:0{width}d}{suffix}{ext}"


def collect_files(directory: Path, glob_pattern: str, recursive: bool) -> list[Path]:
    if recursive:
        files = sorted(directory.rglob(glob_pattern))
    else:
        files = sorted(directory.glob(glob_pattern))
    return [f for f in files if f.is_file()]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="renamer",
        description="???????????? / ????",
    )
    parser.add_argument("directory", type=Path, help="????")
    parser.add_argument("-g", "--glob", default="*", help="????????? *")
    parser.add_argument("-r", "--recursive", action="store_true", help="?????")
    parser.add_argument("--regex", help="?????????????")
    parser.add_argument("--replace", default="", help="??????")
    parser.add_argument("--prefix", default="", help="??????????")
    parser.add_argument("--suffix", default="", help="??????????")
    parser.add_argument("--start", type=int, default=1, help="???????? 1")
    parser.add_argument("--width", type=int, default=3, help="??????? 003")
    parser.add_argument("--dry-run", action="store_true", help="??????????")
    parser.add_argument("-y", "--yes", action="store_true", help="????????")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    directory = args.directory.resolve()

    if not directory.is_dir():
        print(f"?????: {directory}", file=sys.stderr)
        return 1

    files = collect_files(directory, args.glob, args.recursive)
    if not files:
        print("???????")
        return 0

    plans: list[tuple[Path, Path]] = []

    if args.regex:
        for file_path in files:
            new_name = apply_pattern(file_path.name, args.regex, args.replace)
            if new_name != file_path.name:
                plans.append((file_path, file_path.with_name(new_name)))
    else:
        ext_counter: dict[str, int] = {}
        for file_path in files:
            ext = file_path.suffix
            idx = ext_counter.get(ext, args.start)
            ext_counter[ext] = idx + 1
            new_name = sequential_name(idx, args.width, args.prefix, args.suffix, ext)
            plans.append((file_path, file_path.with_name(new_name)))

    if not plans:
        print("??????????")
        return 0

    print(f"? {len(plans)} ???????:\n")
    for src, dst in plans:
        print(preview_rename(src, dst))

    if args.dry_run:
        print("\n[dry-run] ???????")
        return 0

    if not args.yes:
        answer = input("\n????? [y/N]: ").strip().lower()
        if answer not in {"y", "yes"}:
            print("???")
            return 0

    conflict = [dst for _, dst in plans if dst.exists()]
    if conflict:
        print("?????????????:", file=sys.stderr)
        for path in conflict[:5]:
            print(f"  - {path.name}", file=sys.stderr)
        return 1

    for src, dst in plans:
        src.rename(dst)

    print(f"\n??????? {len(plans)} ???")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
