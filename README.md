# gitxiaogongju

> 一套轻量级 Python 命令行小工具集合，开箱即用，零第三方依赖。

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Last Update](https://img.shields.io/badge/更新-2026--06--03-brightgreen.svg)]()

## 项目简介

`gitxiaogongju` 收录了 **9 个**日常开发/运维中高频使用的 CLI 小工具，全部采用 Python 标准库实现，无需 `pip install`，克隆即可运行。

## 工具列表

| 工具 | 目录 | 说明 |
|------|------|------|
| **jsonfmt** | [`tools/jsonfmt`](tools/jsonfmt/) | JSON 格式化 / 压缩 / 校验 |
| **renamer** | [`tools/renamer`](tools/renamer/) | 批量文件重命名（正则 / 序号） |
| **tsconv** | [`tools/tsconv`](tools/tsconv/) | Unix 时间戳 ↔ 日期互转 |
| **hashcheck** | [`tools/hashcheck`](tools/hashcheck/) | 文件 MD5/SHA 哈希计算与校验 |
| **loggrep** | [`tools/loggrep`](tools/loggrep/) | 日志关键字 / 正则检索 |
| **urltool** | [`tools/urltool`](tools/urltool/) | URL 编解码 / Base64 转换 |
| **dupfind** | [`tools/dupfind`](tools/dupfind/) | 重复文件查找 |
| **csvpeek** | [`tools/csvpeek`](tools/csvpeek/) | CSV 预览 / 统计 / 筛选 |
| **pwdgen** | [`tools/pwdgen`](tools/pwdgen/) | 安全随机密码生成 |

## 快速开始

```bash
git clone https://github.com/bkpgithub/xiaogongju.git
cd xiaogongju

python --version   # 需要 Python 3.10+

python tools/jsonfmt/jsonfmt.py --help
python tools/pwdgen/pwdgen.py -l 16 --symbol
python tools/urltool/urltool.py "hello" -m b64-encode
```

## 目录结构

```
gitxiaogongju/
├── README.md
├── CHANGELOG.md
├── docs/GUIDE.md
└── tools/
    ├── jsonfmt/   ├── renamer/   ├── tsconv/
    ├── hashcheck/ ├── loggrep/  ├── urltool/
    ├── dupfind/   ├── csvpeek/   └── pwdgen/
```

## 文档索引

- [综合说明文档](docs/GUIDE.md)
- [CHANGELOG](CHANGELOG.md)
- 各工具目录下的 `README.md` 与 `USAGE.md`

## 最近更新

| 日期 | 内容 |
|------|------|
| 2026-06-03 | 新增 urltool / dupfind / csvpeek / pwdgen 四个工具，升级 v0.8.0 |
| 2026-06-02 | 修复 GUIDE.md 中文编码，loggrep 新增 stats |
| 2026-05-25 | 完善全部工具 USAGE 文档 |
| 2026-05-02 | 新增 pwdgen 密码生成工具 |
| 2026-04-22 | 新增 csvpeek CSV 分析工具 |
| 2026-04-12 | 新增 dupfind 重复文件查找 |
| 2026-04-02 | 新增 urltool URL/Base64 工具 |
| 2026-03-22 | 新增 loggrep 日志检索 |
| 2026-03-14 | 新增 hashcheck 哈希校验 |
| 2026-03-05 | 新增 tsconv 时间戳转换 |
| 2026-02-26 | 新增 renamer 批量重命名 |
| 2026-02-18 | 项目初始化，首个工具 jsonfmt |

## License

MIT License
