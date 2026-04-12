# dupfind

按文件哈希查找重复文件，帮助释放磁盘空间。

## 功能

- 递归扫描目录
- 先按大小分组，再按 MD5 哈希确认
- 输出重复组及可释放空间估算

## 快速开始

```bash
python dupfind.py ./downloads --summary
python dupfind.py D:\photos -g "*.jpg"
```

## 文档

- [USAGE.md](./USAGE.md)
