#!/usr/bin/env python3
"""Excel 转 Word 工具。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def ensure_deps() -> tuple[object, object]:
    try:
        import openpyxl
        from docx import Document
    except ImportError as exc:
        print("缺少依赖，请执行: pip install openpyxl python-docx", file=sys.stderr)
        raise SystemExit(1) from exc
    return openpyxl, Document


def cell_text(value: object) -> str:
    if value is None:
        return ""
    return str(value)


def sheet_to_doc(openpyxl_mod, Document, sheet, doc) -> None:
    rows = list(sheet.iter_rows(values_only=True))
    if not rows:
        doc.add_paragraph("(空工作表)")
        return

    max_cols = max(len(row) for row in rows)
    table = doc.add_table(rows=len(rows), cols=max_cols)
    table.style = "Table Grid"

    for r_idx, row in enumerate(rows):
        for c_idx in range(max_cols):
            value = row[c_idx] if c_idx < len(row) else ""
            table.rows[r_idx].cells[c_idx].text = cell_text(value)


def convert_excel(input_path: Path, output_path: Path, sheet_name: str | None) -> int:
    openpyxl, Document = ensure_deps()
    wb = openpyxl.load_workbook(input_path, data_only=True)
    doc = Document()
    doc.add_heading(input_path.stem, level=1)

    if sheet_name:
        if sheet_name not in wb.sheetnames:
            print(f"工作表不存在: {sheet_name}", file=sys.stderr)
            print(f"可用: {', '.join(wb.sheetnames)}", file=sys.stderr)
            return 1
        sheets = [wb[sheet_name]]
    else:
        sheets = [wb[name] for name in wb.sheetnames]

    for sheet in sheets:
        doc.add_heading(sheet.title, level=2)
        sheet_to_doc(openpyxl, Document, sheet, doc)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="excel2word", description="Excel (.xlsx) 转 Word (.docx)")
    parser.add_argument("input", type=Path, help="输入 Excel 文件 (.xlsx)")
    parser.add_argument("-o", "--output", type=Path, help="输出 Word 文件，默认同名 .docx")
    parser.add_argument("-s", "--sheet", help="仅转换指定工作表名称")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    input_path = args.input.resolve()

    if not input_path.is_file():
        print(f"文件不存在: {input_path}", file=sys.stderr)
        return 1
    if input_path.suffix.lower() != ".xlsx":
        print("仅支持 .xlsx 格式", file=sys.stderr)
        return 1

    output_path = args.output or input_path.with_suffix(".docx")
    try:
        convert_excel(input_path, output_path.resolve(), args.sheet)
    except Exception as exc:
        print(f"转换失败: {exc}", file=sys.stderr)
        return 1

    print(f"已生成: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
