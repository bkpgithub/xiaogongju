# csvpeek 使用文档

## 命令格式

```bash
python csvpeek.py <file> [选项]
```

| 参数 | 说明 |
|------|------|
| `file` | CSV 文件路径 |
| `-n, --head` | 预览行数，默认 10 |
| `-d, --delimiter` | 分隔符，默认 `,` |
| `--encoding` | 文件编码，默认 utf-8 |
| `-c, --column` | 筛选列索引（从 0 开始） |
| `-k, --keyword` | 筛选关键字 |
| `--stats` | 仅输出统计 |

## 示例

```bash
# 预览前 20 行
python csvpeek.py users.csv -n 20

# 制表符分隔
python csvpeek.py report.tsv -d "\t"

# GBK 编码
python csvpeek.py legacy.csv --encoding gbk

# 筛选第 3 列包含 error 的行
python csvpeek.py logs.csv -c 2 -k error
```

## 退出码

| 码 | 含义 |
|----|------|
| 0 | 成功 |
| 1 | 文件不存在或编码错误 |
