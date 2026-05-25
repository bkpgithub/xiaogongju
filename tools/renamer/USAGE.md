# renamer 使用文档

## 命令格式

```bash
python renamer.py <目录> [选项]
```

| 参数 | 说明 |
|------|------|
| `directory` | 目标目录（必填） |
| `-g, --glob` | 文件匹配模式，默认 `*` |
| `-r, --recursive` | 递归子目录 |
| `--regex` | 正则匹配文件名 |
| `--replace` | 正则替换内容 |
| `--prefix` | 序号模式前缀 |
| `--suffix` | 序号模式后缀 |
| `--start` | 序号起始值，默认 1 |
| `--width` | 序号位数，默认 3（即 001） |
| `--dry-run` | 仅预览，不执行 |
| `-y, --yes` | 跳过确认 |

## 两种工作模式

### 模式 A：正则替换（指定 `--regex`）

对匹配 `--glob` 的文件名做正则替换。

```bash
# 将 IMG_20250501_123456.jpg 简化为 20250501_123456.jpg
python renamer.py ./photos --glob "*.jpg" \
  --regex "^IMG_" --replace "" --dry-run

# 批量改后缀
python renamer.py ./backup --glob "*.txt" \
  --regex "\.txt$" --replace ".md" -y
```

### 模式 B：序号命名（不指定 `--regex`）

按文件顺序依次编号，保留原扩展名。

```bash
python renamer.py ./screenshots --glob "*.png" \
  --prefix "screen_" --width 4 --start 10 --dry-run
# screen_0010.png, screen_0011.png, ...
```

## 安全机制

1. 默认需要输入 `y` 确认后才执行
2. `--dry-run` 只打印计划，不修改任何文件
3. 若目标文件名已存在，操作自动中止

## 使用建议

> 重要：首次操作建议始终加 `--dry-run` 预览结果。

```bash
python renamer.py ./my_folder --regex "old" --replace "new" --dry-run
# 确认无误后
python renamer.py ./my_folder --regex "old" --replace "new" -y
```

## 退出码

| 码 | 含义 |
|----|------|
| 0 | 成功 / 无文件需处理 |
| 1 | 目录不存在 / 目标冲突 |
