#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
import re
from pathlib import Path

def register_chinese_fonts():
    """注册中文字体"""
    # 尝试注册常见的中文字体
    fonts_to_try = [
        ('/System/Library/Fonts/PingFang.ttc', 'PingFang'),
        ('/System/Library/Fonts/STHeiti Light.ttc', 'STHeiti'),
        ('/System/Library/Fonts/STSong.ttf', 'STSong'),
        ('/System/Library/Fonts/STKaiti.ttf', 'STKaiti'),
        ('/System/Library/Fonts/STFangsong.ttf', 'STFangsong'),
        ('/Library/Fonts/Arial Unicode.ttf', 'ArialUnicode'),
    ]

    registered_font = None
    for font_path, font_name in fonts_to_try:
        try:
            pdfmetrics.registerFont(TTFont(font_name, font_path))
            registered_font = font_name
            print(f"成功注册字体: {font_name}")
            break
        except:
            continue

    if registered_font is None:
        print("警告: 无法找到中文字体，使用默认字体")
        registered_font = 'Helvetica'

    return registered_font

def parse_markdown(md_content):
    """解析Markdown内容"""
    lines = md_content.split('\n')
    elements = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        # 一级标题
        if line.startswith('# '):
            title = line[2:].strip()
            elements.append(('h1', title))

        # 二级标题
        elif line.startswith('## '):
            title = line[3:].strip()
            elements.append(('h2', title))

        # 三级标题
        elif line.startswith('### '):
            title = line[4:].strip()
            elements.append(('h3', title))

        # 分隔线
        elif line.startswith('---'):
            elements.append(('hr', ''))

        # 普通段落
        else:
            # 处理粗体
            line = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', line)
            # 处理斜体
            line = re.sub(r'\*(.*?)\*', r'<i>\1</i>', line)
            elements.append(('p', line))

    return elements

def create_pdf(md_file, pdf_file):
    """创建PDF文件"""

    # 注册中文字体
    chinese_font = register_chinese_fonts()

    # 创建PDF文档
    doc = SimpleDocTemplate(
        pdf_file,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )

    # 创建样式
    styles = getSampleStyleSheet()

    # 标题样式
    title_style = ParagraphStyle(
        'ChineseTitle',
        parent=styles['Heading1'],
        fontName=chinese_font,
        fontSize=24,
        textColor='#2c3e50',
        alignment=TA_CENTER,
        spaceAfter=0.5*cm,
        leading=30
    )

    # 章节标题样式
    chapter_style = ParagraphStyle(
        'ChineseChapter',
        parent=styles['Heading2'],
        fontName=chinese_font,
        fontSize=18,
        textColor='#34495e',
        alignment=TA_LEFT,
        spaceAfter=0.4*cm,
        spaceBefore=0.8*cm,
        leading=24
    )

    # 小标题样式
    subchapter_style = ParagraphStyle(
        'ChineseSubChapter',
        parent=styles['Heading3'],
        fontName=chinese_font,
        fontSize=14,
        textColor='#7f8c8d',
        alignment=TA_LEFT,
        spaceAfter=0.3*cm,
        spaceBefore=0.6*cm,
        leading=20
    )

    # 正文样式
    normal_style = ParagraphStyle(
        'ChineseNormal',
        parent=styles['BodyText'],
        fontName=chinese_font,
        fontSize=12,
        textColor='#333333',
        alignment=TA_JUSTIFY,
        spaceAfter=0.3*cm,
        firstLineIndent=2*cm,  # 首行缩进
        leading=22
    )

    # 读取markdown文件
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # 解析markdown
    elements = parse_markdown(md_content)

    # 构建PDF元素
    story = []

    for elem_type, content in elements:
        if elem_type == 'h1':
            story.append(Paragraph(content, title_style))
            story.append(Spacer(1, 0.3*cm))

        elif elem_type == 'h2':
            story.append(Paragraph(content, chapter_style))

        elif elem_type == 'h3':
            story.append(Paragraph(content, subchapter_style))

        elif elem_type == 'hr':
            story.append(Spacer(1, 0.5*cm))

        elif elem_type == 'p':
            if content:
                story.append(Paragraph(content, normal_style))

    # 生成PDF
    doc.build(story)

    print(f"PDF已生成: {pdf_file}")

if __name__ == "__main__":
    # 文件路径
    base_dir = Path("/Users/fangxitao/Documents/Calude_New/exV3/追逐与被追逐的距离")
    md_file = base_dir / "追逐与被追逐的距离_完整版.md"
    pdf_file = base_dir / "追逐与被追逐的距离.pdf"

    # 生成PDF (转换为字符串)
    create_pdf(str(md_file), str(pdf_file))
