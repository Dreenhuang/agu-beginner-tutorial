import os
import re
import glob

# 章节顺序
chapters = [
    "第01章-A股市场概览.md",
    "第02章-核心交易制度.md",
    "第03章-交易成本与费用.md",
    "第04章-账户体系与开户流程.md",
    "第05章-A股专属风险体系.md",
    "第06章-退市与风险警示制度.md",
    "第07章-常见投资误区与风险警示.md",
    "第08章-财务报表解读基础.md",
    "第09章-估值与盈利指标.md",
    "第10章-行业与公司分析.md",
    "第11章-宏观经济与政策影响.md",
    "第12章-K线与成交量基础.md",
    "第13章-常用技术指标.md",
    "第14章-趋势与形态分析.md",
    "第15章-资金管理铁律.md",
    "第16章-止盈止损体系.md",
    "第17章-分散投资与对冲.md",
    "第18章-市场参与者行为分析.md",
    "第19章-信息披露与信息获取.md",
    "第20章-投资心理学基础.md",
    "第21章-模拟交易实践.md",
    "第22章-极低风险入门玩法.md",
    "第23章-投资体系构建.md",
    "附录A-核心术语表.md",
    "附录B-推荐学习资源.md",
    "附录C-计算工具与模板.md",
    "附录D-常见问题FAQ.md",
    "附录E-谨慎型投资者终身戒律.md",
]

def md_to_html(md_text):
    html = md_text

    # 代码块
    html = re.sub(r'```(\w+)?\n(.*?)```', r'<pre><code>\2</code></pre>', html, flags=re.DOTALL)

    # 表格
    lines = html.split('\n')
    new_lines = []
    in_table = False
    table_lines = []
    for line in lines:
        if '|' in line and not in_table:
            in_table = True
            table_lines = [line]
        elif '|' in line and in_table:
            table_lines.append(line)
        elif in_table:
            new_lines.append(convert_table(table_lines))
            in_table = False
            table_lines = []
            new_lines.append(line)
        else:
            new_lines.append(line)
    if in_table:
        new_lines.append(convert_table(table_lines))
    html = '\n'.join(new_lines)

    # 标题
    html = re.sub(r'^###### (.*?)$', r'<h6>\1</h6>', html, flags=re.MULTILINE)
    html = re.sub(r'^##### (.*?)$', r'<h5>\1</h5>', html, flags=re.MULTILINE)
    html = re.sub(r'^#### (.*?)$', r'<h4>\1</h4>', html, flags=re.MULTILINE)
    html = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)

    # 粗体
    html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html)
    # 斜体
    html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', html)

    # 列表
    lines = html.split('\n')
    new_lines = []
    in_ul = False
    in_ol = False
    for line in lines:
        ul_match = re.match(r'^[\s]*[-\*] (.*)', line)
        ol_match = re.match(r'^[\s]*(\d+)\.\s+(.*)', line)
        if ul_match:
            if not in_ul:
                new_lines.append('<ul>')
                in_ul = True
            new_lines.append(f'<li>{ul_match.group(1)}</li>')
        elif ol_match:
            if not in_ol:
                new_lines.append('<ol>')
                in_ol = True
            new_lines.append(f'<li>{ol_match.group(2)}</li>')
        else:
            if in_ul:
                new_lines.append('</ul>')
                in_ul = False
            if in_ol:
                new_lines.append('</ol>')
                in_ol = False
            new_lines.append(line)
    if in_ul:
        new_lines.append('</ul>')
    if in_ol:
        new_lines.append('</ol>')
    html = '\n'.join(new_lines)

    # 引用块
    html = re.sub(r'^> (.*?)$', r'<blockquote>\1</blockquote>', html, flags=re.MULTILINE)

    # 水平线
    html = re.sub(r'^---+$', '<hr>', html, flags=re.MULTILINE)

    # 段落
    lines = html.split('\n')
    new_lines = []
    in_para = False
    for line in lines:
        stripped = line.strip()
        if not stripped:
            if in_para:
                new_lines.append('</p>')
                in_para = False
            new_lines.append('')
        elif stripped.startswith('<') and not stripped.startswith('<blockquote>'):
            if in_para:
                new_lines.append('</p>')
                in_para = False
            new_lines.append(line)
        else:
            if stripped.startswith('<blockquote>'):
                if in_para:
                    new_lines.append('</p>')
                    in_para = False
                new_lines.append(line)
            elif not in_para:
                new_lines.append('<p>' + line)
                in_para = True
            else:
                new_lines.append(line)
    if in_para:
        new_lines.append('</p>')
    html = '\n'.join(new_lines)

    return html

def convert_table(lines):
    rows = []
    for line in lines:
        cells = [c.strip() for c in line.split('|')]
        cells = [c for c in cells if c]
        if cells and not all(c.replace('-','').replace(':','') == '' for c in cells):
            rows.append(cells)
    if not rows:
        return ''
    html = '<table>\n<thead>\n<tr>'
    for cell in rows[0]:
        html += f'<th>{cell}</th>'
    html += '</tr>\n</thead>\n<tbody>\n'
    for row in rows[1:]:
        html += '<tr>'
        for cell in row:
            html += f'<td>{cell}</td>'
        html += '</tr>\n'
    html += '</tbody>\n</table>'
    return html

def generate_nav(current_idx):
    nav_items = []
    for i, ch in enumerate(chapters):
        name = ch.replace('.md', '')
        html_name = ch.replace('.md', '.html')
        if i == current_idx:
            nav_items.append(f'<a href="{html_name}" class="active">{name}</a>')
        else:
            nav_items.append(f'<a href="{html_name}">{name}</a>')
    return '\n'.join(nav_items)

def generate_prev_next(current_idx):
    prev_link = ''
    next_link = ''
    if current_idx > 0:
        prev_name = chapters[current_idx-1].replace('.md', '.html')
        prev_title = chapters[current_idx-1].replace('.md', '')
        prev_link = f'<a href="{prev_name}" class="nav-btn">← 上一章：{prev_title}</a>'
    if current_idx < len(chapters) - 1:
        next_name = chapters[current_idx+1].replace('.md', '.html')
        next_title = chapters[current_idx+1].replace('.md', '')
        next_link = f'<a href="{next_name}" class="nav-btn">下一章：{next_title} →</a>'
    return f'<div class="chapter-nav">{prev_link}{next_link}</div>'

def wrap_html(content, title, current_idx):
    nav = generate_nav(current_idx)
    prev_next = generate_prev_next(current_idx)
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - A股新手入门系统教程</title>
    <style>
        :root {{
            --primary: #1a5276;
            --secondary: #2874a6;
            --accent: #e74c3c;
            --bg: #f8f9fa;
            --card: #ffffff;
            --text: #2c3e50;
            --text-light: #5d6d7e;
            --border: #d5dbdb;
        }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Microsoft YaHei", sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.8;
        }}
        .top-bar {{
            background: var(--primary);
            color: white;
            padding: 12px 20px;
            position: sticky;
            top: 0;
            z-index: 100;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        .top-bar a {{ color: white; text-decoration: none; font-weight: bold; }}
        .nav-toggle {{ cursor: pointer; font-size: 1.2em; }}
        .sidebar {{
            position: fixed;
            top: 0;
            left: -300px;
            width: 300px;
            height: 100vh;
            background: var(--card);
            box-shadow: 2px 0 10px rgba(0,0,0,0.1);
            overflow-y: auto;
            transition: left 0.3s;
            z-index: 200;
            padding: 60px 15px 20px;
        }}
        .sidebar.open {{ left: 0; }}
        .sidebar a {{
            display: block;
            padding: 8px 12px;
            color: var(--text);
            text-decoration: none;
            border-radius: 6px;
            font-size: 0.9em;
            margin-bottom: 2px;
        }}
        .sidebar a:hover {{ background: #eaf2f8; }}
        .sidebar a.active {{ background: var(--secondary); color: white; }}
        .overlay {{
            display: none;
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            background: rgba(0,0,0,0.3);
            z-index: 150;
        }}
        .overlay.show {{ display: block; }}
        .content {{
            max-width: 900px;
            margin: 0 auto;
            padding: 40px 20px;
            background: var(--card);
            min-height: 100vh;
        }}
        h1 {{ color: var(--primary); font-size: 2em; margin-bottom: 20px; padding-bottom: 10px; border-bottom: 3px solid var(--secondary); }}
        h2 {{ color: var(--primary); font-size: 1.5em; margin: 30px 0 15px; padding-bottom: 8px; border-bottom: 2px solid #eaf2f8; }}
        h3 {{ color: var(--secondary); font-size: 1.2em; margin: 25px 0 10px; }}
        h4 {{ color: var(--text); font-size: 1.1em; margin: 20px 0 10px; }}
        p {{ margin-bottom: 15px; }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            font-size: 0.95em;
        }}
        th, td {{ border: 1px solid var(--border); padding: 10px 12px; text-align: left; }}
        th {{ background: var(--primary); color: white; font-weight: 600; }}
        tr:nth-child(even) {{ background: #f8f9fa; }}
        ul, ol {{ margin: 15px 0 15px 25px; }}
        li {{ margin-bottom: 8px; }}
        blockquote {{
            border-left: 4px solid var(--secondary);
            background: #eaf2f8;
            padding: 15px 20px;
            margin: 20px 0;
            border-radius: 0 8px 8px 0;
        }}
        pre {{
            background: #2c3e50;
            color: #ecf0f1;
            padding: 20px;
            border-radius: 8px;
            overflow-x: auto;
            margin: 20px 0;
        }}
        code {{
            background: #f0f0f0;
            padding: 2px 6px;
            border-radius: 4px;
            font-family: "Consolas", monospace;
            font-size: 0.9em;
        }}
        pre code {{ background: none; padding: 0; }}
        strong {{ color: var(--accent); }}
        hr {{ border: none; border-top: 2px solid var(--border); margin: 30px 0; }}
        .chapter-nav {{
            display: flex;
            justify-content: space-between;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 2px solid var(--border);
        }}
        .nav-btn {{
            display: inline-block;
            padding: 10px 20px;
            background: var(--secondary);
            color: white;
            text-decoration: none;
            border-radius: 6px;
            transition: background 0.2s;
        }}
        .nav-btn:hover {{ background: var(--primary); }}
        .back-to-top {{
            position: fixed;
            bottom: 30px;
            right: 30px;
            width: 50px;
            height: 50px;
            background: var(--secondary);
            color: white;
            border: none;
            border-radius: 50%;
            cursor: pointer;
            font-size: 1.2em;
            display: none;
            z-index: 100;
            box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        }}
        .back-to-top.show {{ display: block; }}
        @media (max-width: 768px) {{
            .content {{ padding: 20px 15px; }}
            h1 {{ font-size: 1.5em; }}
            h2 {{ font-size: 1.2em; }}
            table {{ font-size: 0.85em; }}
            th, td {{ padding: 6px 8px; }}
        }}
    </style>
</head>
<body>
    <div class="top-bar">
        <span class="nav-toggle" onclick="toggleNav()">☰ 目录</span>
        <a href="../index.html">A股新手入门系统教程</a>
    </div>
    <div class="overlay" onclick="toggleNav()"></div>
    <div class="sidebar" id="sidebar">
        {nav}
    </div>
    <div class="content">
        {content}
        {prev_next}
    </div>
    <button class="back-to-top" id="backToTop" onclick="scrollToTop()">↑</button>
    <script>
        function toggleNav() {{
            document.getElementById('sidebar').classList.toggle('open');
            document.querySelector('.overlay').classList.toggle('show');
        }}
        window.addEventListener('scroll', function() {{
            document.getElementById('backToTop').classList.toggle('show', window.scrollY > 300);
        }});
        function scrollToTop() {{
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}
    </script>
</body>
</html>'''

def main():
    base_dir = r"c:\Users\Administrator\Documents\xuexi\Agu-trae-K2.6"
    chapters_dir = os.path.join(base_dir, "chapters")
    html_dir = os.path.join(base_dir, "html")
    os.makedirs(html_dir, exist_ok=True)

    for i, ch in enumerate(chapters):
        md_path = os.path.join(chapters_dir, ch)
        if not os.path.exists(md_path):
            print(f"跳过: {ch} (不存在)")
            continue
        with open(md_path, 'r', encoding='utf-8') as f:
            md_text = f.read()
        html_content = md_to_html(md_text)
        title = ch.replace('.md', '')
        full_html = wrap_html(html_content, title, i)
        html_path = os.path.join(html_dir, ch.replace('.md', '.html'))
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(full_html)
        print(f"已生成: {html_path}")

    print("\n全部HTML文件生成完成！")

if __name__ == '__main__':
    main()
