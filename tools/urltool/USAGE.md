# urltool 使用文档

## 命令格式

```bash
python urltool.py [text] [选项]
```

| 参数 | 说明 |
|------|------|
| `text` | 输入文本，省略则从 stdin 读取 |
| `-m, --mode` | `url-encode` / `url-decode` / `b64-encode` / `b64-decode` |
| `--plus` | URL 编码时使用 `+` 代替空格 |

## 示例

```bash
# URL 编码中文
python urltool.py "搜索关键词" -m url-encode

# URL 解码
python urltool.py "%E6%90%9C%E7%B4%A2" -m url-decode

# Base64
echo "admin:123456" | python urltool.py -m b64-encode
```

## 退出码

| 码 | 含义 |
|----|------|
| 0 | 成功 |
| 1 | 输入为空或转换失败 |
