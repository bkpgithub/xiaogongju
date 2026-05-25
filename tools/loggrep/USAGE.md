# loggrep 使用文档

## 命令格式

```bash
python loggrep.py <日志文件> [选项]
```

| 参数 | 说明 |
|------|------|
| `file` | 日志文件路径 |
| `-k, --keyword` | 关键字搜索 |
| `-e, --regex` | 正则表达式搜索 |
| `-i, --ignore-case` | 忽略大小写 |
| `-v, --invert` | 反向匹配（排除命中行） |
| `-n, --limit` | 最多输出条数 |
| `--tail` | 查看末尾 N 行 |
| `--stats` | 统计日志级别出现次数 |

> `-k` 与 `-e` 互斥，不可同时使用。

## 使用示例

### 关键字搜索

```bash
python loggrep.py server.log -k "NullPointerException"
python loggrep.py server.log -k timeout -i -n 20
```

输出格式：

```
   142| 2025-06-01 10:23:01 ERROR NullPointerException at ...
   891| 2025-06-01 15:44:12 ERROR NullPointerException at ...

共 2 条匹配
```

### 正则搜索

```bash
# 匹配 HTTP 5xx 状态码
python loggrep.py access.log -e "HTTP/1\.1\" 5\d{2}"

# 排除 INFO 级别
python loggrep.py app.log -k INFO -v
```

### 查看尾部

```bash
python loggrep.py app.log --tail 100
```

等价于 `tail -100`，但无需额外工具。

### 日志级别统计

```bash
python loggrep.py app.log --stats
# 日志级别统计:
#   ERROR       12
#   WARN         45
#   INFO       1203
#   DEBUG       876
```

## 常见场景

**排查线上报错（最近 200 行中的 ERROR）：**

```bash
python loggrep.py /var/log/app.log --tail 200 | python loggrep.py /dev/stdin -k ERROR
```

或直接：

```bash
python loggrep.py /var/log/app.log -k ERROR -n 50
```

**Windows 路径示例：**

```bash
python loggrep.py D:\logs\app.log -k ERROR -n 30
```

## 退出码

| 码 | 含义 |
|----|------|
| 0 | 成功（含"未找到匹配"） |
| 1 | 文件不存在 / 参数错误 |
