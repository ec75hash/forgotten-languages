"""Turn each Cassini Diskus symbol-text post into a sequence of (character, colour, flags) read from the markup.
usage: parse_symbols.py cassini_bodies.jsonl OUT.json"""
import sys, json, re, html
src, out = sys.argv[1:3]
TOK = re.compile(r'<(/?)([a-zA-Z0-9]+)\b([^>]*)>|([^<]+)', re.S)
def colour_of(att):
    m = re.search(r'\bcolor\s*=\s*["\']?\s*([#\w]+)', att, re.I) or re.search(r'(?<![-\w])color\s*:\s*([#\w]+)', att, re.I)
    return m.group(1).lower() if m else None
def size_of(att):
    m = re.search(r'\bsize\s*=\s*["\']?\s*([-+\w]+)', att, re.I) or re.search(r'font-size\s*:\s*([-\w.]+)', att, re.I)
    return m.group(1).lower() if m else None
def fam_of(att):
    m = re.search(r'font-family\s*:\s*([^;"\']+)', att, re.I) or re.search(r'\bface\s*=\s*["\']?([^"\'>]+)', att, re.I)
    return m.group(1).strip().lower() if m else None
posts = []
for line in open(src):
    p = json.loads(line)
    if len(p['text'] or '') <= 200: continue
    stack = []; seq = []; in_a = 0
    for m in TOK.finditer(p['body_html']):
        close, tag, att, text = m.group(1), (m.group(2) or '').lower(), m.group(3) or '', m.group(4)
        if text is not None:
            if in_a: continue
            col = next((s['c'] for s in reversed(stack) if s.get('c')), None); size = next((s['s'] for s in reversed(stack) if s.get('s')), None); fam = next((s['f'] for s in reversed(stack) if s.get('f')), None)
            fl = ''.join(k for k, t in (('B', 'blink'), ('^', 'sup'), ('_', 'sub'), ('U', 'u'), ('S', 'strong'), ('E', 'em')) if any(s['t'] == t for s in stack))
            for ch in html.unescape(text):
                seq.append([ch, col, fl, size, fam])
        elif tag == 'a': in_a += -1 if close else 1; in_a = max(in_a, 0)
        elif tag in ('br', 'p', 'div', 'center') :
            if not seq or seq[-1][0] != '\n': seq.append(['\n', None, '', None, None])
        elif tag in ('img',): seq.append(['<IMG>', None, '', None, None])
        elif close:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i]['t'] == tag: del stack[i]; break
        else:
            stack.append(dict(t=tag, c=colour_of(att), s=size_of(att), f=fam_of(att)))
    posts.append(dict(url=p['url'], title=p['title'], published=p['published'], labels=[l.strip() for l in p['labels']], seq=seq))
json.dump(posts, open(out, 'w'), ensure_ascii=False)
print(len(posts), 'posts;', sum(len(p['seq']) for p in posts), 'characters')
