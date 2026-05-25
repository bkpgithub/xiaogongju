# hashcheck 使用文档

## 命令格式

```bash
python hashcheck.py <文件...> [选项]
```

| 参数 | 说明 |
|------|------|
| `files` | 一个或多个文件路径 |
| `-a, --algorithm` | 哈希算法：`md5` / `sha1` / `sha256` / `sha512`，默认 sha256 |
| `--verify` | 期望哈希值，用于校验 |
| `--relative` | 仅显示文件名（不含路径） |

## 使用示例

### 计算哈希

```bash
python hashcheck.py app-v1.2.0.zip
# a3f5b8c2d1e9...  app-v1.2.0.zip

python hashcheck.py *.exe -a md5 --relative
# d41d8cd98f00...  setup.exe
# 098f6bcd4621...  uninstall.exe
```

### 校验文件完整性

```bash
python hashcheck.py release.tar.gz --verify 8a7f6e5d4c3b2a1f...
# [PASS] release.tar.gz

python hashcheck.py release.tar.gz --verify wronghash
# [FAIL] release.tar.gz
#   expected: wronghash
#   actual:   8a7f6e5d4c3b2a1f...
```

### 发布前批量生成校验清单

```bash
python hashcheck.py dist/* --relative > checksums.txt
```

## 算法选择建议

| 场景 | 推荐算法 |
|------|----------|
| 日常文件校验 | sha256 |
| 旧系统兼容 | md5 |
| 高安全要求 | sha512 |

## 退出码

| 码 | 含义 |
|----|------|
| 0 | 全部成功 / 校验通过 |
| 1 | 文件不存在 / 校验失败 |
