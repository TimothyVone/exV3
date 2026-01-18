#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import markdown
from weasyprint import HTML, CSS
from pathlib import Path

def markdown_to_pdf(md_file, pdf_file):
    """将Markdown文件转换为PDF"""

    # 读取markdown文件
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # 转换markdown为HTML
    html_content = markdown.markdown(
        md_content,
        extensions=['extra', 'codehilite', 'tables', 'fenced_code']
    )

    # 添加CSS样式
    css_style = """
    @page {
        size: A4;
        margin: 2cm;
        @bottom-center {
            content: counter(page);
            font-size: 10pt;
        }
    }

    body {
        font-family: "PingFang SC", "Microsoft YaHei", "SimSun", serif;
        font-size: 12pt;
        line-height: 1.8;
        color: #333;
    }

    h1 {
        font-size: 24pt;
        text-align: center;
        margin-top: 1cm;
        margin-bottom: 0.5cm;
        color: #2c3e50;
        page-break-after: avoid;
    }

    h2 {
        font-size: 18pt;
        margin-top: 0.8cm;
        margin-bottom: 0.4cm;
        color: #34495e;
        page-break-after: avoid;
    }

    h3 {
        font-size: 14pt;
        margin-top: 0.6cm;
        margin-bottom: 0.3cm;
        color: #7f8c8d;
        page-break-after: avoid;
    }

    p {
        text-indent: 2em;
        margin-bottom: 0.3cm;
        text-align: justify;
    }

    .chapter-title {
        font-size: 20pt;
        text-align: center;
        margin-top: 1cm;
        margin-bottom: 0.6cm;
        font-weight: bold;
        page-break-after: avoid;
    }

    hr {
        border: none;
        border-top: 1px solid #ddd;
        margin: 0.5cm 0;
    }

    strong {
        font-weight: bold;
        color: #2c3e50;
    }

    em {
        font-style: italic;
    }

    blockquote {
        margin-left: 1cm;
        padding-left: 0.5cm;
        border-left: 3px solid #3498db;
        color: #7f8c8d;
    }
    """

    # 完整的HTML文档
    full_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>{css_style}</style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """

    # 生成PDF
    HTML(string=full_html).write_pdf(pdf_file, stylesheets=[CSS(string=css_style)])

    print(f"PDF已生成: {pdf_file}")

if __name__ == "__main__":
    # 文件路径
    base_dir = Path("/Users/fangxitao/Documents/Calude_New/exV3/追逐与被追逐的距离")
    md_file = base_dir / "追逐与被追逐的距离_完整版.md"
    pdf_file = base_dir / "追逐与被追逐的距离.pdf"

    # 生成PDF
    markdown_to_pdf(md_file, pdf_file)
