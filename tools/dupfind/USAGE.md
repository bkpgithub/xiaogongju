# dupfind 使用文档

## 命令格式

```bash
python dupfind.py <目录> [选项]
```

| 参数 | 说明 |
|------|------|
| `directory` | 扫描目录 |
| `-g, --glob` | 文件匹配模式，默认 `*` |
| `--min-size` | 最小文件大小（字节），默认 1 |
| `--summary` | 仅输出摘要 |

## 示例

```bash
# 扫描整个目录
python dupfind.py ./backup

# 仅扫描 PDF
python dupfind.py ./docs -g "*.pdf" --summary

# 忽略小于 1KB 的文件
python dupfind.py ./data --min-size 1024
```

## 输出说明

默认模式会列出每组重复文件的完整路径；`--summary` 模式输出组数、文件数和可释放空间。

## 退出码

| 码 | 含义 |
|----|------|
| 0 | 成功 |
| 1 | 目录不存在 |
