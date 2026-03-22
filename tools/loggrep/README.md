# loggrep

日志快速检索与分析工具。

## 功能

- 关键字搜索（`-k`）
- 正则表达式搜索（`-e`）
- 查看末尾 N 行（`--tail`）
- 日志级别统计（`--stats`）
- 反向匹配（`-v`）

## 快速开始

```bash
# 搜索 ERROR
python loggrep.py app.log -k ERROR

# 正则匹配 IP
python loggrep.py access.log -e "\d+\.\d+\.\d+\.\d+"

# 查看最后 50 行
python loggrep.py app.log --tail 50

# 统计日志级别
python loggrep.py app.log --stats
```

## 依赖

Python 3.10+，仅使用标准库。

## 文档

- [USAGE.md](./USAGE.md) — 完整参数说明与示例
