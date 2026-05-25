# pwdgen 使用文档

## 命令格式

```bash
python pwdgen.py [选项]
```

| 参数 | 说明 |
|------|------|
| `-l, --length` | 密码长度，默认 16 |
| `-n, --count` | 生成数量，默认 1 |
| `--no-lower` | 不包含小写字母 |
| `--no-upper` | 不包含大写字母 |
| `--no-digit` | 不包含数字 |
| `--symbol` | 包含特殊符号 `!@#$%^&*-_=+` |
| `--custom` | 额外可用字符 |

## 示例

```bash
# 默认 16 位密码
python pwdgen.py

# 生成 5 个 24 位强密码
python pwdgen.py -l 24 --symbol -n 5

# 仅数字+小写
python pwdgen.py -l 8 --no-upper --symbol --no-symbol
```

## 安全说明

本工具使用 Python 标准库 `secrets` 模块，适合生成临时密码和测试凭证，请勿用于替代专业密码管理器。

## 退出码

| 码 | 含义 |
|----|------|
| 0 | 成功 |
| 1 | 参数无效或字符集为空 |
