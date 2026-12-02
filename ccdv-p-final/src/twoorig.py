"""Extract decision rules, checkpoint answers and traps from the original devpro 2-hour HTML."""
import re

COURSE2DOM = {1: "D2", 2: "D1", 3: "D3", 4: "D5", 5: "D7", 6: "D4", 7: "D8", 8: "D6"}


def _clean(s):
    s = re.sub(r'<div class="diagram.*?</div>\s*(?=<)', '', s, flags=re.S)
    s = re.sub(r'<svg.*?</svg>', '', s, flags=re.S)
    s = re.sub(r'\s(id|class)="[^"]*"', '', s)
    return s.strip()


def extract(path):
    s = open(path).read()
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    h2 = [m for m in re.finditer(r'<h2[^>]*>(.*?)</h2>', s, flags=re.S)]
    out = {}
    traps_html = None
    for i, m in enumerate(h2):
        title = re.sub(r'<[^>]+>|\s+', ' ', m.group(1)).strip()
        end = h2[i + 1].start() if i + 1 < len(h2) else len(s)
        seg = s[m.end():end]
        mm = re.match(r'(\d)\s', title)
        if mm:
            dom = COURSE2DOM[int(mm.group(1))]
            parts = re.split(r'(<h3[^>]*>.*?</h3>)', seg, flags=re.S)
            rules = cps = ""
            for j in range(1, len(parts), 2):
                h = re.sub(r'<[^>]+>|\s+', ' ', parts[j]).strip()
                if h.startswith('Decision rules'):
                    rules = _clean(parts[j + 1])
                if h.startswith('Checkpoint'):
                    cps = _clean(parts[j + 1])
            out[dom] = {"course": title, "rules": rules, "checkpoints": cps, "body": seg}
        elif title.startswith('All exam traps'):
            parts = re.split(r'(<h3[^>]*>.*?</h3>)', seg, flags=re.S)
            for j in range(1, len(parts), 2):
                h = re.sub(r'<[^>]+>|\s+', ' ', parts[j]).strip()
                dom = COURSE2DOM[int(h[0])]
                out.setdefault(dom, {})["traps"] = _clean(parts[j + 1])
    return out
