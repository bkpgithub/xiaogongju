# pdf2img

将 PDF 每一页导出为 PNG 或 JPG 图片。

## 依赖

```bash
pip install pymupdf
```

## 快速开始

```bash
python pdf2img.py document.pdf
python pdf2img.py document.pdf -o ./images --dpi 200 -f jpg
python pdf2img.py document.pdf -p 1,3,5-10
```

## 文档

- [USAGE.md](./USAGE.md)
