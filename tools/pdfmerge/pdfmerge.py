#!/usr/bin/env python3
"""PDF 合并工具。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def ensure_fitz():
    try:
        import fitz
    except ImportError as exc:
        print("缺少依赖，请执行: pip install pymupdf", file=sys.stderr)
        raise SystemExit(1) from exc
    return fitz


def merge_pdfs(inputs: list[Path], output_path: Path) -> int:
    fitz = ensure_fitz()
    merged = fitz.open()

    for pdf_path in inputs:
        src = fitz.open(pdf_path)
        merged.insert_pdf(src)
        src.close()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    merged.save(output_path)
    merged.close()
    print(f"已合并 {len(inputs)} 个 PDF -> {output_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pdfmerge", description="合并多个 PDF 为一个文件")
    parser.add_argument("inputs", nargs="+", type=Path, help="输入 PDF 文件（按顺序合并）")
    parser.add_argument("-o", "--output", type=Path, required=True, help="输出 PDF 路径")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    inputs = [p.resolve() for p in args.inputs]

    for path in inputs:
        if not path.is_file():
            print(f"文件不存在: {path}", file=sys.stderr)
            return 1
        if path.suffix.lower() != ".pdf":
            print(f"不是 PDF 文件: {path}", file=sys.stderr)
            return 1

    try:
        return merge_pdfs(inputs, args.output.resolve())
    except Exception as exc:
        print(f"合并失败: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
