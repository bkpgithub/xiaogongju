# hashcheck

文件哈希计算与校验工具，支持 MD5 / SHA1 / SHA256 / SHA512。

## 功能

- 批量计算文件哈希
- 与期望值比对校验（`--verify`）
- 适合下载文件完整性检查、发布包校验

## 快速开始

```bash
# 计算 SHA256
python hashcheck.py release.zip

# 计算 MD5
python hashcheck.py setup.exe -a md5

# 校验哈希
python hashcheck.py release.zip --verify a1b2c3d4...
```

## 依赖

Python 3.10+，仅使用标准库。

## 文档

- [USAGE.md](./USAGE.md) — 完整参数说明与示例
