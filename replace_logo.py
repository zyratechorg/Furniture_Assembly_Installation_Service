import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

navbar_old = re.compile(r'<img src="assets/images/favicon\.svg"\s*width="28"\s*height="28"\s*alt="Logo"\s*class="me-2"\s*>The Assemblers\.')
navbar_new = r'''<div class="d-inline-flex align-items-center gap-2">
                    <div style="width: 32px; height: 32px; background: linear-gradient(135deg, var(--primary), var(--secondary)); border-radius: 8px; display: flex; align-items: center; justify-content: center; color: white; font-weight: 800; font-family: sans-serif; font-size: 18px; box-shadow: 0 4px 10px rgba(0,0,0,0.1);">A</div>
                    <span style="font-weight: 700; letter-spacing: -0.5px; font-size: 22px; margin-bottom: 0;">The Assemblers.</span>
                </div>'''

footer_old = re.compile(r'<img src="assets/images/favicon\.svg"\s*width="32"\s*height="32"\s*alt="Logo"\s*class="me-2"\s*>')
footer_new = r'''<div style="width: 36px; height: 36px; background: linear-gradient(135deg, var(--primary), var(--secondary)); border-radius: 8px; display: flex; align-items: center; justify-content: center; color: white; font-weight: 800; font-family: sans-serif; font-size: 20px; box-shadow: 0 4px 10px rgba(0,0,0,0.1);" class="me-2">A</div>'''

for f in html_files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    # Fix the title tag first so we don't put HTML inside <title>
    title_regex = re.compile(r'<title>(.*?)<img.*?>(.*?)</title>')
    content = title_regex.sub(r'<title>\1\2</title>', content)

    content = navbar_old.sub(navbar_new, content)
    content = footer_old.sub(footer_new, content)
    
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)

print("Done")
