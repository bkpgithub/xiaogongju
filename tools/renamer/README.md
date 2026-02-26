# renamer

批量文件重命名工具，支持正则替换与序号命名两种模式。

## 功能

- 正则表达式批量替换文件名
- 按序号批量命名（如 `img_001.jpg`）
- 支持 glob 过滤与递归子目录
- `--dry-run` 预览模式，安全可控

## 快速开始

```bash
# 预览：将所有 .txt 改为 .bak 后缀
python renamer.py ./docs --glob "*.txt" --regex "\.txt$" --replace ".bak" --dry-run

# 序号命名
python renamer.py ./photos --glob "*.jpg" --prefix "trip_" --start 1 --width 3

# 去掉文件名中的空格
python renamer.py ./files --regex " " --replace "_" -y
```

## 依赖

Python 3.10+，仅使用标准库。

## 文档

- [USAGE.md](./USAGE.md) — 完整参数说明与示例
