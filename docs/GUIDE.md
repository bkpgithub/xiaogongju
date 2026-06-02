# 综合说明文档

本文档是 `gitxiaogongju` 项目的完整说明，涵盖安装部署、使用约定、工具选型与最佳实践。

---

## 1. 项目背景

在日常开发和运维中，经常需要处理 JSON 格式化、批量重命名、时间戳转换、文件校验、日志检索、编码转换、重复文件清理等重复性任务。本项目将这些场景封装为独立的 Python CLI 工具，特点如下：

- **零依赖**：全部基于 Python 标准库
- **单文件运行**：每个工具一个 `.py` 文件，方便复制分发
- **文档齐全**：每个工具均有 README + USAGE 双文档
- **跨平台**：Windows / macOS / Linux 通用

---

## 2. 安装与部署

### 2.1 获取代码

```bash
git clone https://github.com/bkpgithub/xiaogongju.git
cd xiaogongju
```

### 2.2 验证环境

```bash
python --version
# 需要 Python 3.10+
```

---

## 3. 工具选型指南

| 你想做什么 | 推荐工具 | 典型命令 |
|-----------|---------|---------|
| 美化/压缩 JSON | jsonfmt | `python jsonfmt.py data.json` |
| 批量改文件名 | renamer | `python renamer.py ./dir --dry-run` |
| 调试 timestamp | tsconv | `python tsconv.py 1748851200` |
| 验证文件哈希 | hashcheck | `python hashcheck.py file.zip` |
| 日志找 ERROR | loggrep | `python loggrep.py app.log -k ERROR` |
| URL/Base64 转换 | urltool | `python urltool.py "中文" -m url-encode` |
| 找重复文件 | dupfind | `python dupfind.py ./downloads --summary` |
| 预览 CSV | csvpeek | `python csvpeek.py data.csv --stats` |
| 生成随机密码 | pwdgen | `python pwdgen.py -l 20 --symbol` |

---

## 4. 通用约定

| 退出码 | 含义 |
|--------|------|
| 0 | 成功 |
| 1 | 参数错误 / 文件不存在 |

---

## 5. 各工具文档链接

| 工具 | 简介 | 详细用法 |
|------|------|---------|
| jsonfmt | [README](../tools/jsonfmt/README.md) | [USAGE](../tools/jsonfmt/USAGE.md) |
| renamer | [README](../tools/renamer/README.md) | [USAGE](../tools/renamer/USAGE.md) |
| tsconv | [README](../tools/tsconv/README.md) | [USAGE](../tools/tsconv/USAGE.md) |
| hashcheck | [README](../tools/hashcheck/README.md) | [USAGE](../tools/hashcheck/USAGE.md) |
| loggrep | [README](../tools/loggrep/README.md) | [USAGE](../tools/loggrep/USAGE.md) |
| urltool | [README](../tools/urltool/README.md) | [USAGE](../tools/urltool/USAGE.md) |
| dupfind | [README](../tools/dupfind/README.md) | [USAGE](../tools/dupfind/USAGE.md) |
| csvpeek | [README](../tools/csvpeek/README.md) | [USAGE](../tools/csvpeek/USAGE.md) |
| pwdgen | [README](../tools/pwdgen/README.md) | [USAGE](../tools/pwdgen/USAGE.md) |

---

## 6. 版本与维护

- 当前版本：**v0.8.0**（2026-06-03）
- 变更详情见 [CHANGELOG.md](../CHANGELOG.md)
- 项目自 2026-02 起持续迭代

---

*最后更新：2026-06-03*
