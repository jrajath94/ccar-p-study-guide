#!/usr/bin/env python3
"""Build: markdown -> HTML (pandoc) -> render diagrams in Chromium -> static HTML + PDF.
Usage: build.py OUT_BASENAME TITLE md1 [md2 ...]"""
import sys, subprocess, base64, html, re, os, json
ROOT = os.path.dirname(os.path.abspath(__file__))
out, title, mds = sys.argv[1], sys.argv[2], sys.argv[3:]
src = "\n\n".join(open(m).read().strip() for m in mds)
# normalise markmap / mermaid fences into raw html placeholders
def fence(m):
    lang, body = m.group(1), m.group(2)
    if lang == 'mermaid':
        body = re.sub(r'(?m)^(\s*[A-Za-z0-9_]+) +(\[|\(|\{)', r'\1\2', body)
        body = re.sub(r'(-->|---|-\.->|==>) *([A-Za-z0-9_]+) +(\[|\(|\{)', r'\1 \2\3', body)
        return '\n```{=html}\n<div class="diagram"><pre class="mermaid-src">' + html.escape(body) + '</pre></div>\n```\n'
    return '\n```{=html}\n<div class="diagram mm"><pre class="markmap-src">' + html.escape(body) + '</pre></div>\n```\n'
src = re.sub(r'^```(mermaid|markmap)[^\n]*\n(.*?)^```\s*$', fence, src, flags=re.S | re.M)
tmp = out + '.tmp.md'
open(tmp, 'w').write(src)
body = subprocess.run(['pandoc', tmp, '-f', 'markdown+fenced_divs+pipe_tables+raw_html-smart', '-t', 'html5', '--toc', '--toc-depth=2', '-s',
                       '--template', os.path.join(ROOT, 'tpl.html'), '-M', 'title=' + title],
                      capture_output=True, text=True, check=True).stdout
os.remove(tmp)
f = lambda p: base64.b64encode(open(os.path.join(ROOT, 'fonts', p), 'rb').read()).decode()
css = open(os.path.join(ROOT, 'style.css')).read()
css = css.replace('FONT_PJSI', 'data:font/woff2;base64,' + f('PlusJakartaSans-400-italic.woff2'))
css = css.replace('FONT_PJS', 'data:font/woff2;base64,' + f('PlusJakartaSans-400-normal.woff2'))
css = css.replace('FONT_JBM', 'data:font/woff2;base64,' + f('JetBrainsMono-400-normal.woff2'))
body = body.replace('/*CSS*/', css)
open(out + '.pre.html', 'w').write(body)
r = subprocess.run(['node', os.path.join(ROOT, 'render.js'), out + '.pre.html', out + '.html', out + '.pdf'], capture_output=True, text=True)
sys.stdout.write((r.stdout[-3000:]+r.stderr[-3000:]).strip()+'\n')
os.remove(out + '.pre.html')
