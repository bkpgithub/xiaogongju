# excel2word 使用文档

## 命令格式

```bash
python excel2word.py <input.xlsx> [选项]
```

| 参数 | 说明 |
|------|------|
| `input` | 输入 Excel 文件（仅 .xlsx） |
| `-o, --output` | 输出 Word 路径，默认同名 .docx |
| `-s, --sheet` | 仅转换指定工作表 |

## 示例

```bash
python excel2word.py sales.xlsx
python excel2word.py sales.xlsx -o report.docx
python excel2word.py sales.xlsx -s "2026Q1"
```

## 说明

- 默认转换全部工作表，每个 Sheet 在 Word 中作为二级标题 + 表格
- 公式单元格输出为计算后的值
- 不支持旧版 `.xls`，请先另存为 `.xlsx`
