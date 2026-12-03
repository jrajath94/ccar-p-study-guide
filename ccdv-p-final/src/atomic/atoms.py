"""Split the CCDV-P Skilljar lesson notes into atomic units and check coverage in target HTML files.
Usage: python3 atoms.py SOURCE_DIR OUT_JSON [TARGET_HTML ...]"""
import html, json, os, re, sys

COURSE2DOM = {1: "D2", 2: "D1", 3: "D3", 4: "D5", 5: "D7", 6: "D4", 7: "D8", 8: "D6"}
STOP = set("which their there about after before would should could these those where while other every first using being under within without between always never only also then than that this with from into your have will when what does each more less most some same make made like need needs used uses just they them source course lesson example right idea watch remember layer".split())


LTITLE = {}


def norm(t):
    t = re.sub(r'\*\*|`|_\{|\}', '', t)
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    return re.sub(r'\s+', ' ', t).strip()


def sentences(t):
    parts = re.split(r'(?<=[.?!])\s+(?=[A-Z"(])', t)
    return [p.strip() for p in parts if len(p.strip()) > 3]


def parse(src):
    units = []
    for d in sorted(os.listdir(src)):
        m = re.match(r'devpro-(\d)-', d)
        if not m:
            continue
        c = int(m.group(1))
        lesson = ""
        for f in sorted(os.listdir(os.path.join(src, d))):
            if not f.startswith('part-'):
                continue
            sec, sub = "", ""
            text = open(os.path.join(src, d, f)).read()
            text = re.sub(r'```.*?```', '', text, flags=re.S)
            text = re.sub(r'::: meta.*?:::', '', text, flags=re.S)
            header = None
            for line in text.split('\n'):
                s = line.strip()
                if not s or s.startswith(':::') or s.startswith('|---') or re.match(r'^\|[\s:|-]+\|$', s):
                    continue
                if s.startswith('## '):
                    sec = s[3:]
                    sub = ""
                    lesson = "" if sec.startswith(("Exam traps", "Numbers", "Self-test", "In one minute", "Course map")) else lesson
                    header = None
                    continue
                if s.startswith('### '):
                    h = s[4:]
                    mm = re.match(r'(L\d+)', h)
                    lesson = mm.group(1) if mm else lesson
                    if mm:
                        LTITLE[(c, lesson)] = re.sub(r'^L\d+\s*.\s*', '', h)
                    sub = h
                    header = None
                    continue
                if s.startswith('|'):
                    cells = [norm(x) for x in s.strip('|').split('|')]
                    if header is None:
                        header = cells
                        continue
                    units.append(dict(c=c, dom=COURSE2DOM[c], lesson=lesson, sec=sec, sub=sub, kind="row", head=header, text=" | ".join(cells)))
                    continue
                header = None
                s = re.sub(r'^[-*]\s+|^\d+\.\s+', '', s)
                s = norm(s)
                s = re.sub(r'^(Layer \d\. [A-Za-z ]+\.|Watch out\.|Remember\.|Example\.)\s*', '', s)
                for sn in sentences(s):
                    units.append(dict(c=c, dom=COURSE2DOM[c], lesson=lesson, sec=sec, sub=sub, kind="line", text=sn))
    seen, out = set(), []
    for u in units:
        k = u["text"].lower()
        if k in seen:
            continue
        seen.add(k)
        out.append(u)
    return out


NOISE = re.compile(r"Not in source|companion|work-along|The source asks|Estimated time|Record it in|fill the table|in these notes|source course", re.I)


def keep(u):
    if u["sec"].startswith("Self-test") or u["sec"] in ("In one minute", "Course map"):
        return False
    t = u["text"]
    if NOISE.search(t) or t.endswith("?"):
        return False
    return len(keys(t)) >= 2


def keys(t):
    ws = [w.strip('.,:;()"\'?!') for w in re.findall(r"[A-Za-z0-9_./$%<>\-]+", t.lower())]
    return [w for w in ws if w and (len(w) > 4 or any(ch.isdigit() for ch in w)) and w not in STOP]


def doc_text(path):
    s = open(path).read()
    s = re.sub(r'<style.*?</style>|<svg.*?</svg>|<script.*?</script>', ' ', s, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).lower().replace('`', '')


def covered(u, t, words):
    ks = keys(u["text"])
    if len(ks) < 2:
        return True, ks, []
    miss = [k for k in ks if k not in words and k not in t]
    hard = [k for k in miss if any(ch.isdigit() for ch in k) or re.search(r'[_/]|\w\.\w|-\w', k)]
    ok = (len(miss) / len(ks) <= 0.2) and not hard
    return ok, ks, miss


if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    units = [u for u in parse(src) if keep(u)]
    targets = sys.argv[3:]
    for p in targets:
        t = doc_text(p)
        words = set(re.findall(r"[a-z0-9_./$%<>\-]+", t))
        n = 0
        for u in units:
            ok, ks, miss = covered(u, t, words)
            u.setdefault("cov", {})[os.path.basename(p)] = ok
            n += ok
        print(os.path.basename(p), n, "of", len(units))
    json.dump(units, open(out, "w"), indent=0)
