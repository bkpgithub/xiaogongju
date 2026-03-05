#!/usr/bin/env python3
"""时间戳转换工具。"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


DEFAULT_TZ = "Asia/Shanghai"


def parse_timestamp(value: str) -> float:
    value = value.strip()
    if value.isdigit():
        ts = int(value)
        if ts > 1_000_000_000_000:
            return ts / 1000
        return float(ts)

    for fmt in (
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d",
        "%Y/%m/%d %H:%M:%S",
    ):
        try:
            dt = datetime.strptime(value, fmt)
            return dt.replace(tzinfo=ZoneInfo(DEFAULT_TZ)).timestamp()
        except ValueError:
            continue

    raise ValueError(f"无法解析时间: {value}")


def format_timestamp(ts: float, tz_name: str, fmt: str) -> str:
    tz = ZoneInfo(tz_name)
    dt = datetime.fromtimestamp(ts, tz=timezone.utc).astimezone(tz)
    return dt.strftime(fmt)


def now_timestamp() -> float:
    return datetime.now(tz=ZoneInfo(DEFAULT_TZ)).timestamp()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tsconv",
        description="Unix 时间戳 ↔ 可读时间 互转",
    )
    parser.add_argument("value", nargs="?", help="输入值：时间戳或日期字符串")
    parser.add_argument(
        "-m",
        "--mode",
        choices=["auto", "to-date", "to-ts"],
        default="auto",
        help="转换模式",
    )
    parser.add_argument("--tz", default=DEFAULT_TZ, help=f"时区，默认 {DEFAULT_TZ}")
    parser.add_argument(
        "--format",
        default="%Y-%m-%d %H:%M:%S",
        help="输出日期格式",
    )
    parser.add_argument("--now", action="store_true", help="输出当前时间戳")
    return parser


def main() -> int:
    args = build_parser().parse_args()

    if args.now:
        ts = now_timestamp()
        print(f"当前时间戳(秒): {int(ts)}")
        print(f"当前时间戳(毫秒): {int(ts * 1000)}")
        print(f"可读时间: {format_timestamp(ts, args.tz, args.format)}")
        return 0

    if not args.value:
        print("请提供时间戳或日期，或使用 --now", file=sys.stderr)
        return 1

    try:
        if args.mode == "to-ts" or (args.mode == "auto" and not args.value.isdigit()):
            ts = parse_timestamp(args.value)
            print(f"Unix 时间戳(秒): {int(ts)}")
            print(f"Unix 时间戳(毫秒): {int(ts * 1000)}")
        else:
            ts = parse_timestamp(args.value)
            print(format_timestamp(ts, args.tz, args.format))
            print(f"Unix(秒): {int(ts)}")
            print(f"Unix(毫秒): {int(ts * 1000)}")
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
