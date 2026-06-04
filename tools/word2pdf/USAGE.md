# word2pdf 使用文档

## 命令格式

```bash
python word2pdf.py <input.docx> [选项]
```

| 参数 | 说明 |
|------|------|
| `input` | 输入 Word 文件（.doc / .docx） |
| `-o, --output` | 输出 PDF，默认同名 .pdf |

## 环境要求

- **操作系统**：Windows
- **软件**：已安装 Microsoft Word

## 示例

```bash
python word2pdf.py proposal.docx
python word2pdf.py proposal.docx -o D:\out\proposal.pdf
```

## 说明

本工具通过 Word COM 接口转换，格式还原度最高。Linux/macOS 用户建议使用 LibreOffice 命令行替代。
