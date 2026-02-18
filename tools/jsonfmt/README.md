# jsonfmt

JSON 格式化、压缩与校验 CLI 工具。

## 功能

- **format** — 美化 JSON，支持自定义缩进与 key 排序
- **minify** — 压缩为单行 JSON
- **validate** — 校验 JSON 语法，输出错误位置

## 快速开始

```bash
# 格式化文件
python jsonfmt.py data.json

# 压缩
python jsonfmt.py data.json -m minify -o compact.json

# 校验
python jsonfmt.py broken.json -m validate

# 从管道读取
echo '{"a":1}' | python jsonfmt.py
```

## 依赖

Python 3.10+，仅使用标准库。

## 文档

- [USAGE.md](./USAGE.md) — 完整参数说明与示例
