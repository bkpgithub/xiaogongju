# img2pdf 使用文档

## 命令格式

```bash
python img2pdf.py <图片或目录...> -o <output.pdf> [选项]
```

| 参数 | 说明 |
|------|------|
| `inputs` | 一个或多个图片文件/目录 |
| `-o, --output` | 输出 PDF（必填） |
| `-r, --recursive` | 递归扫描目录 |

## 支持格式

png, jpg, jpeg, bmp, gif, tif, tiff, webp

## 示例

```bash
python img2pdf.py a.png b.png c.png -o merged.pdf
python img2pdf.py ./photos -r -o all_photos.pdf
```
