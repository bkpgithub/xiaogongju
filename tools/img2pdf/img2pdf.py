#!/usr/bin/env python3
"""图片合并为 PDF 工具。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".gif", ".tif", ".tiff", ".webp"}


def ensure_fitz():
    try:
        import fitz
    except ImportError as exc:
        print("缺少依赖，请执行: pip install pymupdf", file=sys.stderr)
        raise SystemExit(1) from exc
    return fitz


def collect_images(paths: list[Path], recursive: bool) -> list[Path]:
    files: list[Path] = []
    for path in paths:
        if path.is_file() and path.suffix.lower() in IMAGE_EXTS:
            files.append(path)
        elif path.is_dir():
            pattern = "**/*" if recursive else "*"
            files.extend(
                sorted(p for p in path.glob(pattern) if p.is_file() and p.suffix.lower() in IMAGE_EXTS)
            )
    return files


def images_to_pdf(images: list[Path], output_path: Path) -> int:
    fitz = ensure_fitz()
    doc = fitz.open()

    for image_path in images:
        img_doc = fitz.open(image_path)
        pdf_bytes = img_doc.convert_to_pdf()
        img_pdf = fitz.open("pdf", pdf_bytes)
        doc.insert_pdf(img_pdf)
        img_doc.close()
        img_pdf.close()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path)
    doc.close()
    print(f"已生成: {output_path} ({len(images)} 张图片)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="img2pdf", description="多张图片合并为一个 PDF")
    parser.add_argument("inputs", nargs="+", type=Path, help="图片文件或目录")
    parser.add_argument("-o", "--output", type=Path, required=True, help="输出 PDF 路径")
    parser.add_argument("-r", "--recursive", action="store_true", help="递归扫描目录")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    images = collect_images([p.resolve() for p in args.inputs], args.recursive)
    if not images:
        print("未找到支持的图片文件", file=sys.stderr)
        return 1

    try:
        return images_to_pdf(images, args.output.resolve())
    except Exception as exc:
        print(f"转换失败: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
