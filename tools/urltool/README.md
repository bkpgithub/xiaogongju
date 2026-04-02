# urltool

URL 编解码与 Base64 转换 CLI 工具。

## 功能

- URL 编码 / 解码
- Base64 编码 / 解码
- 支持 `application/x-www-form-urlencoded` 风格（`--plus`）

## 快速开始

```bash
python urltool.py "你好 world" -m url-encode
python urltool.py "%E4%BD%A0%E5%A5%BD" -m url-decode
python urltool.py "hello" -m b64-encode
python urltool.py "aGVsbG8=" -m b64-decode
```

## 文档

- [USAGE.md](./USAGE.md)
