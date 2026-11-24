import os
import subprocess
from PIL import Image
import pygments
from pygments.lexers import CppLexer
from pygments.formatters import HtmlFormatter

BASE_DIR = '/Volumes/Data/Backup-Mac-2026-11-09/Project/dasarPemrograman_CPP/praktikum_12_filehandling'
ASSETS_DIR = os.path.join(BASE_DIR, 'assets')
os.makedirs(ASSETS_DIR, exist_ok=True)

CHROME_BIN = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

CSS_TEMPLATE = '''
@import url('https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;500;600&display=swap');

* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    padding: 0;
    background: transparent;
    font-family: 'Fira Code', 'JetBrains Mono', Menlo, Monaco, Consolas, monospace;
}

.card-container {
    display: inline-block;
    padding: 38px 44px;
    background: #8e9ea9;
    border-radius: 16px;
    overflow: hidden;
}

.window {
    background: #232738;
    border-radius: 12px;
    box-shadow: 0 20px 45px rgba(0, 0, 0, 0.4);
    min-width: 680px;
    width: max-content;
}

.header {
    background: #1c1e2b;
    padding: 13px 20px;
    display: flex;
    align-items: center;
}

.traffic-lights {
    display: flex;
    gap: 8px;
}

.dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
}

.dot.red { background: #ff5f56; }
.dot.yellow { background: #ffbd2e; }
.dot.green { background: #27c93f; }

.title {
    color: #8c93a8;
    font-size: 13.5px;
    font-weight: 500;
    margin: 0 auto;
    transform: translateX(-18px);
}

.editor-body {
    padding: 22px 26px;
    font-size: 14.5px;
    line-height: 1.62;
}

table.highlighttable {
    border-spacing: 0;
    width: auto;
}

td.linenos {
    text-align: right;
    padding-right: 18px;
    color: #555b77;
    user-select: none;
    border-right: 1px solid rgba(255, 255, 255, 0.08);
    font-size: 14.5px;
    line-height: 1.62;
}

td.code {
    padding-left: 20px;
    white-space: pre;
}

pre {
    margin: 0;
    font-family: inherit;
    color: #cdd3de;
    white-space: pre;
}

/* Custom Token Styling matching Material Pale Night */
.c, .c1, .cm { color: #676e95; font-style: italic; }
.k, .kd, .kn, .kp, .kr { color: #c792ea; font-weight: 500; }
.kt { color: #ffcb6b; font-weight: 500; }
.s, .s1, .s2 { color: #c3e88d; }
.mi, .mf, .mh, .il { color: #f78c6c; }
.nb { color: #82aaff; }
.nf { color: #82aaff; }
.p, .o { color: #89ddff; }
.cp { color: #c792ea; }

/* Terminal Specific Styles */
.terminal-window {
    background: #181a24;
}

.terminal-body {
    padding: 22px 26px;
    font-size: 14.5px;
    line-height: 1.65;
    color: #e2e8f0;
}

.prompt-line {
    margin-bottom: 14px;
    white-space: nowrap;
}

.prompt-symbol {
    color: #4ade80;
    font-weight: bold;
}

.prompt-path {
    color: #38bdf8;
    font-weight: bold;
}

.prompt-git {
    color: #f472b6;
    margin: 0 4px;
}

.prompt-cmd {
    color: #f8fafc;
    font-weight: 600;
}

.term-output {
    color: #cbd5e1;
    white-space: pre;
    line-height: 1.6;
}
'''

def render_html_to_png(html_content, output_png):
    temp_html = output_png.replace('.png', '.html')
    with open(temp_html, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    cmd = [
        CHROME_BIN,
        '--headless',
        '--disable-gpu',
        f'--screenshot={output_png}',
        '--window-size=1800,4000',
        '--hide-scrollbars',
        '--default-background-color=00000000',
        temp_html
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    im = Image.open(output_png)
    bbox = im.getbbox()
    if bbox:
        cropped = im.crop(bbox)
        cropped.save(output_png)
    
    if os.path.exists(temp_html):
        os.remove(temp_html)
    print(f"Generated: {output_png} ({im.size if not bbox else cropped.size})")

def make_code_card(title, code, start=1):
    formatter = HtmlFormatter(style='material', linenos=True, cssclass='codehilite', linenostart=start)
    highlighted = pygments.highlight(code, CppLexer(), formatter)
    
    return f'''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{CSS_TEMPLATE}
</style>
</head>
<body>
  <div class="card-container">
    <div class="window">
      <div class="header">
        <div class="traffic-lights">
          <div class="dot red"></div>
          <div class="dot yellow"></div>
          <div class="dot green"></div>
        </div>
        <div class="title">{title}</div>
      </div>
      <div class="editor-body">
        {highlighted}
      </div>
    </div>
  </div>
</body>
</html>'''

def make_terminal_card(title, command, output):
    output_escaped = output.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return f'''<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
{CSS_TEMPLATE}
</style>
</head>
<body>
  <div class="card-container">
    <div class="window terminal-window">
      <div class="header">
        <div class="traffic-lights">
          <div class="dot red"></div>
          <div class="dot yellow"></div>
          <div class="dot green"></div>
        </div>
        <div class="title">{title}</div>
      </div>
      <div class="terminal-body">
        <div class="prompt-line">
          <span class="prompt-symbol">➜</span>
          <span class="prompt-path">praktikum_12_filehandling</span>
          <span class="prompt-git">git:(main)</span>
          <span class="prompt-cmd">{command}</span>
        </div>
        <div class="term-output">{output_escaped}</div>
      </div>
    </div>
  </div>
</body>
</html>'''

TASKS = [
    {"id":"12_1","file":"12_1.cpp","title":"12_1.cpp — Reading & Writing File","term_title":"zsh — clang++ 12_1.cpp & ./12_1","compile_cmd":"clang++ -std=c++17 12_1.cpp -o 12_1 && ./12_1","run_cmd":"./12_1"},
    {"id":"12_2","file":"12_2.cpp","title":"12_2.cpp — Writing Data to a File","term_title":"zsh — clang++ 12_2.cpp & ./12_2","compile_cmd":"clang++ -std=c++17 12_2.cpp -o 12_2 && ./12_2","run_cmd":"./12_2"},
    {"id":"12_3","file":"12_3.cpp","title":"12_3.cpp — Updating Data (ios::app)","term_title":"zsh — clang++ 12_3.cpp & ./12_3","compile_cmd":"clang++ -std=c++17 12_3.cpp -o 12_3 && ./12_3","run_cmd":"./12_3"},
    {"id":"12_4","file":"12_4.cpp","title":"12_4.cpp — Deleting Files (remove)","term_title":"zsh — clang++ 12_4.cpp & ./12_4","compile_cmd":"clang++ -std=c++17 12_4.cpp -o 12_4 && ./12_4","run_cmd":"./12_4"},
]

for task in TASKS:
    cpp_path = os.path.join(BASE_DIR, task["file"])
    with open(cpp_path, 'r', encoding='utf-8') as f:
        code = f.read().strip()
    
    code_html = make_code_card(task["title"], code)
    code_png = os.path.join(ASSETS_DIR, f"code_{task['id']}.png")
    render_html_to_png(code_html, code_png)
    
    res = subprocess.run(task["compile_cmd"], shell=True, cwd=BASE_DIR, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Error in {task['file']}: {res.stderr}")
    out_text = res.stdout.strip()
    
    term_html = make_terminal_card(task["term_title"], task["run_cmd"], out_text)
    term_png = os.path.join(ASSETS_DIR, f"output_{task['id']}.png")
    render_html_to_png(term_html, term_png)

# Task 12_5 (Interactive menu - Sistem Billing Warnet)
cpp_12_5 = os.path.join(BASE_DIR, "12_5.cpp")
with open(cpp_12_5, 'r', encoding='utf-8') as f:
    code_5 = f.read().strip()

render_html_to_png(make_code_card("12_5.cpp — Sistem Billing Warnet (OOP Menu)", code_5),
                   os.path.join(ASSETS_DIR, "code_12_5.png"))

lines_5 = code_5.split("\n")
cut = next(i for i, l in enumerate(lines_5) if "// Part 3:" in l)
for name, a, b, title in [("12_5a", 0, cut, "12_5.cpp (1/2) — WarnetData & ReadWarnetData"),
                          ("12_5b", cut, len(lines_5), "12_5.cpp (2/2) — NewWarnetData, FileManager & main()")]:
    render_html_to_png(make_code_card(title, "\n".join(lines_5[a:b]), a + 1),
                       os.path.join(ASSETS_DIR, f"code_{name}.png"))

# Compile 12_5 and run with simulated interactive session
subprocess.run("clang++ -std=c++17 12_5.cpp -o 12_5", shell=True, cwd=BASE_DIR, check=True)
sim_input = "1\nAl-Ghani Desta\nPC-01\n3\n2\n3\nBudi Santoso\nPC-05\n2\n4\ny\n5\n"
res5 = subprocess.run("./12_5", shell=True, cwd=BASE_DIR, input=sim_input, capture_output=True, text=True)

# Format interactive output with echoed user inputs for clarity
raw_out = res5.stdout
replacements = [
    ("Choose menu (1-5): ", "Choose menu (1-5): 1\n", 1),
    ("Enter Customer Name: ", "Enter Customer Name: Al-Ghani Desta\n", 1),
    ("Enter PC Number (e.g. PC-01): ", "Enter PC Number (e.g. PC-01): PC-01\n", 1),
    ("Enter Duration (hours): ", "Enter Duration (hours): 3\n", 1),
    ("Choose menu (1-5): ", "Choose menu (1-5): 2\n", 1),
    ("Choose menu (1-5): ", "Choose menu (1-5): 3\n", 1),
    ("Enter Customer Name: ", "Enter Customer Name: Budi Santoso\n", 1),
    ("Enter PC Number (e.g. PC-02): ", "Enter PC Number (e.g. PC-02): PC-05\n", 1),
    ("Enter Duration (hours): ", "Enter Duration (hours): 2\n", 1),
    ("Choose menu (1-5): ", "Choose menu (1-5): 4\n", 1),
    ("Are you sure you want to delete this file? (y/n): ", "Are you sure you want to delete this file? (y/n): y\n", 1),
    ("Choose menu (1-5): ", "Choose menu (1-5): 5\n", 1),
]
# Walk sequentially to replace each occurrence in order
formatted = ""
pos = 0
for prompt, rep, _ in replacements:
    idx = raw_out.find(prompt, pos)
    if idx != -1:
        formatted += raw_out[pos:idx] + rep
        pos = idx + len(prompt)
formatted += raw_out[pos:]

render_html_to_png(make_terminal_card("zsh — clang++ 12_5.cpp & ./12_5", "./12_5", formatted.strip()),
                   os.path.join(ASSETS_DIR, "output_12_5.png"))

print("All code and output images for Praktikum 12 generated successfully!")
