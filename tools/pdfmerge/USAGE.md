# pdfmerge 使用文档

## 命令格式

```bash
python pdfmerge.py <file1.pdf> <file2.pdf> ... -o <output.pdf>
```

| 参数 | 说明 |
|------|------|
| `inputs` | 按顺序排列的 PDF 文件 |
| `-o, --output` | 合并后的输出路径 |

## 示例

```bash
python pdfmerge.py cover.pdf body.pdf appendix.pdf -o full_report.pdf
```

## 说明

- 文件按命令行顺序依次拼接
- 适用于合同附件合并、扫描件拼接等场景
