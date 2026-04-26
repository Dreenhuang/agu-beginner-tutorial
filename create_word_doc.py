#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Create Word document from Markdown with specific formatting:
- Font: SimSun (宋体)
- Size: 四号 (14pt)
- Line spacing: 22pt (fixed)
- Page numbers: continuous from 1 at bottom center
"""

import re
import sys
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
from docx.opc.constants import RELATIONSHIP_TYPE as RT

def set_run_font(run, font_name='宋体', font_size=14, bold=False, italic=False):
    """Set font properties for a run."""
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    # Set East Asian font
    run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)

def set_paragraph_format(paragraph, line_spacing=22, space_before=0, space_after=0, alignment=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent=None):
    """Set paragraph formatting."""
    pf = paragraph.paragraph_format
    pf.line_spacing = Pt(line_spacing)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.alignment = alignment
    if first_line_indent is not None:
        pf.first_line_indent = Cm(first_line_indent)

def add_page_number_footer(section):
    """Add centered page number footer to a section."""
    footer = section.footer
    footer.is_linked_to_previous = False
    
    # Clear existing paragraphs
    for p in footer.paragraphs:
        p.clear()
    
    # Create paragraph for page number
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Add "- " prefix
    run = p.add_run("- ")
    set_run_font(run, '宋体', 14)
    
    # Add PAGE field
    fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    run1 = p.add_run()
    run1._element.append(fldChar1)
    set_run_font(run1, '宋体', 14)
    
    instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
    run2 = p.add_run()
    run2._element.append(instrText)
    set_run_font(run2, '宋体', 14)
    
    fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run3 = p.add_run()
    run3._element.append(fldChar2)
    set_run_font(run3, '宋体', 14)
    
    # Add " -" suffix
    run = p.add_run(" -")
    set_run_font(run, '宋体', 14)

def parse_inline_formatting(text):
    """Parse inline markdown formatting: bold, italic, code."""
    segments = []
    i = 0
    current_bold = False
    current_italic = False
    current_code = False
    current_text = []
    
    while i < len(text):
        # Check for inline code `
        if text[i] == '`':
            if current_text:
                segments.append((''.join(current_text), current_bold, current_italic, current_code))
                current_text = []
            current_code = not current_code
            i += 1
            continue
        
        # Check for bold ** or __
        if i + 1 < len(text) and ((text[i] == '*' and text[i+1] == '*') or (text[i] == '_' and text[i+1] == '_')):
            if current_text:
                segments.append((''.join(current_text), current_bold, current_italic, current_code))
                current_text = []
            current_bold = not current_bold
            i += 2
            continue
        
        # Check for italic * or _ (but not ** or __)
        if (text[i] == '*' or text[i] == '_') and not (i + 1 < len(text) and (text[i+1] == '*' or text[i+1] == '_')):
            if current_text:
                segments.append((''.join(current_text), current_bold, current_italic, current_code))
                current_text = []
            current_italic = not current_italic
            i += 1
            continue
        
        current_text.append(text[i])
        i += 1
    
    if current_text:
        segments.append((''.join(current_text), current_bold, current_italic, current_code))
    
    if not segments:
        segments.append((text, False, False, False))
    
    return segments

def add_formatted_paragraph(doc, text, style='Normal', font_size=14, bold=False, italic=False, alignment=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent=None):
    """Add a paragraph with inline formatting support."""
    p = doc.add_paragraph(style=style)
    set_paragraph_format(p, line_spacing=22, alignment=alignment, first_line_indent=first_line_indent)
    
    segments = parse_inline_formatting(text)
    for seg_text, seg_bold, seg_italic, seg_code in segments:
        if seg_text:
            run = p.add_run(seg_text)
            if seg_code:
                set_run_font(run, 'Courier New', font_size, bold=seg_bold, italic=seg_italic)
            else:
                set_run_font(run, '宋体', font_size, bold=seg_bold or bold, italic=seg_italic or italic)
    
    return p

def add_table(doc, rows):
    """Add a table from markdown rows."""
    if not rows:
        return
    
    max_cols = max(len(row) for row in rows)
    table = doc.add_table(rows=len(rows), cols=max_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = 'Table Grid'
    
    for i, row_data in enumerate(rows):
        row = table.rows[i]
        for j, cell_text in enumerate(row_data):
            if j < max_cols:
                cell = row.cells[j]
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                
                # Clear default paragraph and add formatted content
                cell.paragraphs[0].clear()
                cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
                
                run = cell.paragraphs[0].add_run(cell_text)
                set_run_font(run, '宋体', 14)
                
                # Set cell paragraph format
                set_paragraph_format(cell.paragraphs[0], line_spacing=22)

def markdown_to_docx(markdown_file, output_file):
    """Convert markdown file to formatted DOCX."""
    
    # Read markdown content
    with open(markdown_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create document
    doc = Document()
    
    # Set up document styles
    style = doc.styles['Normal']
    font = style.font
    font.name = '宋体'
    font.size = Pt(14)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    
    pf = style.paragraph_format
    pf.line_spacing = Pt(22)
    pf.line_spacing_rule = WD_LINE_SPACING.EXACTLY
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    
    # Set page margins (standard A4)
    section = doc.sections[0]
    section.page_height = Cm(29.7)
    section.page_width = Cm(21.0)
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.18)
    section.right_margin = Cm(3.18)
    
    # Add page number footer
    add_page_number_footer(section)
    
    # Parse markdown line by line
    lines = content.split('\n')
    in_code_block = False
    in_table = False
    table_rows = []
    code_lines = []
    
    for raw_line in lines:
        line = raw_line.rstrip('\r')
        
        # Code blocks
        if line.startswith('```'):
            if in_code_block:
                # End code block
                in_code_block = False
                if code_lines:
                    code_text = '\n'.join(code_lines)
                    p = doc.add_paragraph()
                    set_paragraph_format(p, line_spacing=22)
                    run = p.add_run(code_text)
                    set_run_font(run, 'Courier New', 12)
                    code_lines = []
            else:
                in_code_block = True
            continue
        
        if in_code_block:
            code_lines.append(line)
            continue
        
        # Tables
        if line.startswith('|'):
            if not in_table:
                in_table = True
                table_rows = []
            
            # Skip separator lines
            clean = line.strip().replace('|', '').replace('-', '').replace(' ', '').replace(':', '')
            if clean:
                cells = [c.strip() for c in line.split('|')[1:-1]]
                table_rows.append(cells)
            continue
        elif in_table:
            in_table = False
            if table_rows:
                add_table(doc, table_rows)
            table_rows = []
        
        # Empty lines
        if not line.strip():
            continue
        
        # Horizontal rules
        if line.strip() in ('---', '***', '___'):
            continue
        
        # Blockquotes
        if line.startswith('>'):
            quote_text = line[1:].strip()
            add_formatted_paragraph(doc, quote_text, alignment=WD_ALIGN_PARAGRAPH.LEFT)
            continue
        
        # Headings
        if line.startswith('# '):
            text = line[2:].strip()
            p = doc.add_paragraph()
            set_paragraph_format(p, line_spacing=22, space_before=12, space_after=12, alignment=WD_ALIGN_PARAGRAPH.CENTER)
            run = p.add_run(text)
            set_run_font(run, '宋体', 18, bold=True)
            continue
        
        if line.startswith('## '):
            text = line[3:].strip()
            p = doc.add_paragraph()
            set_paragraph_format(p, line_spacing=22, space_before=12, space_after=6)
            run = p.add_run(text)
            set_run_font(run, '宋体', 16, bold=True)
            continue
        
        if line.startswith('### '):
            text = line[4:].strip()
            p = doc.add_paragraph()
            set_paragraph_format(p, line_spacing=22, space_before=8, space_after=4)
            run = p.add_run(text)
            set_run_font(run, '宋体', 14, bold=True)
            continue
        
        if line.startswith('#### '):
            text = line[5:].strip()
            p = doc.add_paragraph()
            set_paragraph_format(p, line_spacing=22, space_before=6, space_after=3)
            run = p.add_run(text)
            set_run_font(run, '宋体', 14, bold=True)
            continue
        
        # List items
        list_match = re.match(r'^(\s*)([-*+]|\d+\.)\s+(.+)$', line)
        if list_match:
            indent = len(list_match.group(1))
            marker = list_match.group(2)
            text = list_match.group(3)
            
            p = doc.add_paragraph()
            set_paragraph_format(p, line_spacing=22, first_line_indent=0.74 if indent == 0 else 1.48)
            
            run = p.add_run(f'{marker} ')
            set_run_font(run, '宋体', 14)
            
            segments = parse_inline_formatting(text)
            for seg_text, seg_bold, seg_italic, seg_code in segments:
                if seg_text:
                    run = p.add_run(seg_text)
                    if seg_code:
                        set_run_font(run, 'Courier New', 14, bold=seg_bold, italic=seg_italic)
                    else:
                        set_run_font(run, '宋体', 14, bold=seg_bold, italic=seg_italic)
            continue
        
        # Regular paragraphs with inline formatting
        add_formatted_paragraph(doc, line, first_line_indent=0.74)
    
    # Handle remaining table
    if in_table and table_rows:
        add_table(doc, table_rows)
    
    # Save document
    doc.save(output_file)
    print(f"Document created successfully: {output_file}")

if __name__ == '__main__':
    input_file = r'c:\Users\Administrator\Documents\xuexi\Agu-trae-K2.6\A股新手入门系统教程-完整版.md'
    output_file = r'c:\Users\Administrator\Documents\xuexi\Agu-trae-K2.6\A股新手入门系统教程-完整版.docx'
    markdown_to_docx(input_file, output_file)
