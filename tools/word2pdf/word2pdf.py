#!/usr/bin/env python3
"""Word 转 PDF 工具（Windows 需已安装 Microsoft Word）。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def convert_word(input_path: Path, output_path: Path) -> int:
    if sys.platform != "win32":
        print("word2pdf 当前仅支持 Windows，且需安装 Microsoft Word", file=sys.stderr)
        return 1

    try:
        import comtypes.client
    except ImportError as exc:
        print("缺少依赖，请执行: pip install comtypes", file=sys.stderr)
        return 1

    word = comtypes.client.CreateObject("Word.Application")
    word.Visible = False
    doc = None
    try:
        doc = word.Documents.Open(str(input_path.resolve()))
        output_path.parent.mkdir(parents=True, exist_ok=True)
        # 17 = wdFormatPDF
        doc.SaveAs(str(output_path.resolve()), FileFormat=17)
    finally:
        if doc is not None:
            doc.Close(False)
        word.Quit()

    print(f"已生成: {output_path}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="word2pdf",
        description="Word (.doc/.docx) 转 PDF（Windows + Microsoft Word）",
    )
    parser.add_argument("input", type=Path, help="输入 Word 文件")
    parser.add_argument("-o", "--output", type=Path, help="输出 PDF，默认同名 .pdf")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    input_path = args.input.resolve()

    if not input_path.is_file():
        print(f"文件不存在: {input_path}", file=sys.stderr)
        return 1
    if input_path.suffix.lower() not in {".doc", ".docx"}:
        print("仅支持 .doc / .docx", file=sys.stderr)
        return 1

    output_path = args.output or input_path.with_suffix(".pdf")
    try:
        return convert_word(input_path, output_path.resolve())
    except Exception as exc:
        print(f"转换失败: {exc}", file=sys.stderr)
        print("请确认已安装 Microsoft Word", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
