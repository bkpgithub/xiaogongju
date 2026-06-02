# gitxiaogongju

> 一套轻量级 Python 命令行小工具集合，覆盖日常开发、运维与文档处理。

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Last Update](https://img.shields.io/badge/更新-2026--06--05-brightgreen.svg)]()

> 这些工具都是平时工作里顺手攒下来的小脚本，开源分享出来。**如有需要，直接 clone 取用就好**——单个 `.py` 文件也能单独拎出来用。  
> 不追求 star 数量，只希望能帮到你省一点时间、少踩一点坑。有问题欢迎提 Issue，一起让它更好用。

## 项目简介

`gitxiaogongju` 收录 **14 个** CLI 小工具：9 个基础工具仅依赖标准库；5 个文档转换工具需 `pip install -r requirements.txt`。

## 工具列表

### 基础工具（标准库）

| 工具 | 目录 | 说明 |
|------|------|------|
| **jsonfmt** | [`tools/jsonfmt`](tools/jsonfmt/) | JSON 格式化 / 压缩 / 校验 |
| **renamer** | [`tools/renamer`](tools/renamer/) | 批量文件重命名 |
| **tsconv** | [`tools/tsconv`](tools/tsconv/) | Unix 时间戳 ↔ 日期互转 |
| **hashcheck** | [`tools/hashcheck`](tools/hashcheck/) | 文件哈希计算与校验 |
| **loggrep** | [`tools/loggrep`](tools/loggrep/) | 日志关键字 / 正则检索 |
| **urltool** | [`tools/urltool`](tools/urltool/) | URL 编解码 / Base64 |
| **dupfind** | [`tools/dupfind`](tools/dupfind/) | 重复文件查找 |
| **csvpeek** | [`tools/csvpeek`](tools/csvpeek/) | CSV 预览 / 统计 / 筛选 |
| **pwdgen** | [`tools/pwdgen`](tools/pwdgen/) | 安全随机密码生成 |

### 文档转换（需安装依赖）

| 工具 | 目录 | 说明 |
|------|------|------|
| **excel2word** | [`tools/excel2word`](tools/excel2word/) | Excel → Word |
| **word2pdf** | [`tools/word2pdf`](tools/word2pdf/) | Word → PDF（Windows + Word） |
| **pdf2img** | [`tools/pdf2img`](tools/pdf2img/) | PDF → 图片（PNG/JPG） |
| **img2pdf** | [`tools/img2pdf`](tools/img2pdf/) | 图片 → PDF |
| **pdfmerge** | [`tools/pdfmerge`](tools/pdfmerge/) | 合并多个 PDF |

## 快速开始

```bash
git clone https://github.com/bkpgithub/xiaogongju.git
cd xiaogongju

# 基础工具：直接运行
python tools/jsonfmt/jsonfmt.py --help

# 文档工具：先安装依赖
pip install -r requirements.txt
python tools/excel2word/excel2word.py --help
python tools/pdf2img/pdf2img.py --help
```

## 最近更新

| 日期 | 内容 |
|------|------|
| 2026-06-05 | 新增 excel2word / word2pdf / pdf2img / img2pdf / pdfmerge，v0.9.0 |
| 2026-06-03 | 扩展至 9 个基础工具，v0.8.0 |
| 2026-06-02 | 修复 GUIDE 中文编码 |
| 2026-05-02 | 新增 pwdgen |
| 2026-04-02 | 新增 urltool |
| 2026-03-14 | 新增 hashcheck |
| 2026-02-18 | 项目初始化 jsonfmt |

完整历史见 [CHANGELOG.md](CHANGELOG.md)。

## License

MIT License
