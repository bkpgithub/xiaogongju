#!/usr/bin/env python3
"""PDF 转图片工具。"""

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


def convert_pdf(
    input_path: Path,
    output_dir: Path,
    fmt: str,
    dpi: int,
    pages: str | None,
) -> int:
    fitz = ensure_fitz()
    output_dir.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(input_path)
    zoom = dpi / 72
    matrix = fitz.Matrix(zoom, zoom)

    if pages:
        indices = []
        for part in pages.split(","):
            part = part.strip()
            if "-" in part:
                start, end = part.split("-", 1)
                indices.extend(range(int(start) - 1, int(end)))
            else:
                indices.append(int(part) - 1)
        page_list = [doc[i] for i in indices if 0 <= i < doc.page_count]
    else:
        page_list = [doc[i] for i in range(doc.page_count)]

    ext = "jpg" if fmt == "jpg" else "png"
    stem = input_path.stem

    for page in page_list:
        pix = page.get_pixmap(matrix=matrix, alpha=False)
        out = output_dir / f"{stem}_p{page.number + 1:03d}.{ext}"
        pix.save(out)

    print(f"共导出 {len(page_list)} 张图片 -> {output_dir}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="pdf2img", description="PDF 每页导出为 PNG/JPG 图片")
    parser.add_argument("input", type=Path, help="输入 PDF 文件")
    parser.add_argument("-o", "--output-dir", type=Path, help="输出目录，默认 ./pdf_images")
    parser.add_argument("-f", "--format", choices=["png", "jpg"], default="png", help="图片格式")
    parser.add_argument("--dpi", type=int, default=150, help="分辨率，默认 150")
    parser.add_argument("-p", "--pages", help="页码范围，如 1,3,5-8")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    input_path = args.input.resolve()

    if not input_path.is_file():
        print(f"文件不存在: {input_path}", file=sys.stderr)
        return 1

    output_dir = (args.output_dir or Path("pdf_images")).resolve()
    try:
        return convert_pdf(input_path, output_dir, args.format, args.dpi, args.pages)
    except Exception as exc:
        print(f"转换失败: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
