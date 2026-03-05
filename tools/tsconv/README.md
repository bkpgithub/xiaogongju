# tsconv

Unix 时间戳与可读日期时间互转工具。

## 功能

- 秒级 / 毫秒级时间戳识别
- 多种日期格式解析
- 支持时区配置（默认 Asia/Shanghai）
- `--now` 快速查看当前时间

## 快速开始

```bash
# 时间戳 → 日期
python tsconv.py 1748851200

# 日期 → 时间戳
python tsconv.py "2025-06-02 12:00:00"

# 查看当前时间
python tsconv.py --now
```

## 依赖

Python 3.10+（使用 `zoneinfo`，无需第三方库）。

## 文档

- [USAGE.md](./USAGE.md) — 完整参数说明与示例
