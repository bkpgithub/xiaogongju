# pwdgen

安全随机密码生成工具，基于 `secrets` 模块。

## 功能

- 自定义密码长度与数量
- 可选大小写、数字、特殊符号
- 支持追加自定义字符集

## 快速开始

```bash
python pwdgen.py
python pwdgen.py -l 20 --symbol -n 5
python pwdgen.py -l 12 --no-upper --symbol
```

## 文档

- [USAGE.md](./USAGE.md)
