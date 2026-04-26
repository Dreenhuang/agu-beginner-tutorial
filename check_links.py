import os
import re

base = r'c:\Users\Administrator\Documents\xuexi\Agu-trae-K2.6'

# Check index.html links
with open(os.path.join(base, 'index.html'), 'r', encoding='utf-8') as f:
    content = f.read()

links = re.findall(r'href=["\']([^"\']+)["\']', content)
html_links = [l for l in links if l.endswith('.html')]

print('=== index.html 链接检查 ===')
all_ok = True
for link in html_links:
    path = os.path.join(base, link)
    exists = os.path.exists(path)
    status = 'OK' if exists else 'BROKEN'
    if not exists:
        all_ok = False
    print(f'  {status}: {link}')

print()
if all_ok:
    print('index.html 所有链接检查通过！')
else:
    print('index.html 存在断链！')

# Check cross-references in HTML files (relative to html/ directory)
print()
print('=== HTML文件交叉链接检查 ===')
html_dir = os.path.join(base, 'html')
html_files = [f for f in os.listdir(html_dir) if f.endswith('.html')]

all_html_ok = True
for html_file in html_files:
    with open(os.path.join(html_dir, html_file), 'r', encoding='utf-8') as f:
        content = f.read()
    
    links = re.findall(r'href=["\']([^"\']+)["\']', content)
    broken = []
    for link in links:
        if link.endswith('.html') and not link.startswith('http'):
            # Resolve relative to html/ directory
            if link.startswith('../'):
                path = os.path.normpath(os.path.join(html_dir, link))
            else:
                path = os.path.join(html_dir, link)
            if not os.path.exists(path):
                broken.append(link)
    
    if broken:
        all_html_ok = False
        print(f'  {html_file}: 发现 {len(broken)} 个断链')
        for b in broken[:5]:  # Show first 5
            print(f'    - {b}')
        if len(broken) > 5:
            print(f'    ... and {len(broken)-5} more')
    else:
        print(f'  {html_file}: OK')

print()
if all_html_ok:
    print('所有HTML交叉链接检查通过！')
else:
    print('存在断链，需要修复！')
