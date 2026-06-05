# 综合说明文档

本文档是 `gitxiaogongju` 项目的完整说明。

---

## 1. 项目背景

本项目包含 **14 个** CLI 工具：

- **基础工具（9 个）**：仅使用 Python 标准库
- **文档转换（5 个）**：需 `pip install -r requirements.txt`

---

## 2. 安装

```bash
git clone https://github.com/bkpgithub/xiaogongju.git
cd xiaogongju
pip install -r requirements.txt
```

---

## 3. 工具选型

### 基础工具

| 场景 | 工具 | 命令 |
|------|------|------|
| JSON 格式化 | jsonfmt | `python jsonfmt.py data.json` |
| 批量重命名 | renamer | `python renamer.py ./dir --dry-run` |
| 时间戳转换 | tsconv | `python tsconv.py 1748851200` |
| 文件哈希 | hashcheck | `python hashcheck.py file.zip` |
| 日志检索 | loggrep | `python loggrep.py app.log -k ERROR` |
| URL/Base64 | urltool | `python urltool.py text -m url-encode` |
| 重复文件 | dupfind | `python dupfind.py ./dir --summary` |
| CSV 预览 | csvpeek | `python csvpeek.py data.csv` |
| 密码生成 | pwdgen | `python pwdgen.py -l 16 --symbol` |

### 文档转换

| 场景 | 工具 | 命令 |
|------|------|------|
| Excel → Word | excel2word | `python excel2word.py data.xlsx` |
| Word → PDF | word2pdf | `python word2pdf.py report.docx` |
| PDF → 图片 | pdf2img | `python pdf2img.py doc.pdf --dpi 200` |
| 图片 → PDF | img2pdf | `python img2pdf.py a.png b.png -o out.pdf` |
| 合并 PDF | pdfmerge | `python pdfmerge.py a.pdf b.pdf -o all.pdf` |

---

## 4. 文档链接

| 工具 | README | USAGE |
|------|--------|-------|
| jsonfmt | [link](../tools/jsonfmt/README.md) | [link](../tools/jsonfmt/USAGE.md) |
| renamer | [link](../tools/renamer/README.md) | [link](../tools/renamer/USAGE.md) |
| tsconv | [link](../tools/tsconv/README.md) | [link](../tools/tsconv/USAGE.md) |
| hashcheck | [link](../tools/hashcheck/README.md) | [link](../tools/hashcheck/USAGE.md) |
| loggrep | [link](../tools/loggrep/README.md) | [link](../tools/loggrep/USAGE.md) |
| urltool | [link](../tools/urltool/README.md) | [link](../tools/urltool/USAGE.md) |
| dupfind | [link](../tools/dupfind/README.md) | [link](../tools/dupfind/USAGE.md) |
| csvpeek | [link](../tools/csvpeek/README.md) | [link](../tools/csvpeek/USAGE.md) |
| pwdgen | [link](../tools/pwdgen/README.md) | [link](../tools/pwdgen/USAGE.md) |
| excel2word | [link](../tools/excel2word/README.md) | [link](../tools/excel2word/USAGE.md) |
| word2pdf | [link](../tools/word2pdf/README.md) | [link](../tools/word2pdf/USAGE.md) |
| pdf2img | [link](../tools/pdf2img/README.md) | [link](../tools/pdf2img/USAGE.md) |
| img2pdf | [link](../tools/img2pdf/README.md) | [link](../tools/img2pdf/USAGE.md) |
| pdfmerge | [link](../tools/pdfmerge/README.md) | [link](../tools/pdfmerge/USAGE.md) |

---

## 5. 版本

- 当前版本：**v0.9.0**（2026-06-05）
- 详见 [CHANGELOG.md](../CHANGELOG.md)

---

*最后更新：2026-06-05*
