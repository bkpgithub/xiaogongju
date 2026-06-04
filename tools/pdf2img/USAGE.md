# pdf2img 使用文档

## 命令格式

```bash
python pdf2img.py <input.pdf> [选项]
```

| 参数 | 说明 |
|------|------|
| `input` | 输入 PDF 文件 |
| `-o, --output-dir` | 输出目录，默认 `./pdf_images` |
| `-f, --format` | `png` 或 `jpg`，默认 png |
| `--dpi` | 分辨率，默认 150 |
| `-p, --pages` | 页码，如 `1,3,5-8` |

## 输出命名

`文件名_p001.png`、`文件名_p002.png` ...

## 示例

```bash
python pdf2img.py scan.pdf -o D:\output --dpi 300
python pdf2img.py scan.pdf -p 1-5 -f jpg
```
