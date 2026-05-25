# jsonfmt 使用文档

## 命令格式

```bash
python jsonfmt.py [input] [选项]
```

| 参数 | 说明 |
|------|------|
| `input` | 输入文件，省略则从 stdin 读取 |
| `-o, --output` | 输出文件，省略则输出到 stdout |
| `-m, --mode` | `format` / `minify` / `validate`，默认 format |
| `--indent` | 缩进空格数，默认 2 |
| `--sort-keys` | 按 key 字母序排序输出 |

## 使用示例

### 1. 格式化 JSON 文件

```bash
python jsonfmt.py config.json -o config.pretty.json
```

输入：

```json
{"name":"demo","items":[1,2,3]}
```

输出：

```json
{
  "name": "demo",
  "items": [1, 2, 3]
}
```

### 2. 压缩 JSON

```bash
python jsonfmt.py config.json -m minify
```

### 3. 校验 JSON 语法

```bash
python jsonfmt.py config.json -m validate
echo $?   # 0=合法, 1=非法
```

### 4. 配合 curl 使用

```bash
curl -s https://api.example.com/data | python jsonfmt.py --sort-keys
```

## 退出码

| 码 | 含义 |
|----|------|
| 0 | 成功 |
| 1 | JSON 解析失败或校验不通过 |

## 常见问题

**Q: 中文乱码？**  
A: 工具默认 UTF-8 读写，请确保终端编码为 UTF-8。

**Q: 超大 JSON 文件？**  
A: 当前版本一次性读入内存，建议单文件不超过 100MB。
