#!/usr/bin/env python3
"""Answer key for the 2 April 2012 symbol post: compare the page, sign by sign, with its source text
(Takahashi 2008, FSU thesis) and report (1) every difference between the page and the thesis and
(2) what each sign on the page stands for, with counts.

usage: apr2012_answer_key.py symbols.json THESIS.txt OUT.json
"""
import sys, os, re, json, itertools, collections, html as _html

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(sys.argv[1]))
p = [x for x in S if x['url'].endswith('2012/04/cassini-diskus_9302.html')][0]
thesis = open(sys.argv[2], encoding='utf-8', errors='replace').read().replace('’', "'").replace('“', '"').replace('”', '"')

# ---------------------------------------------------------------- the three stretches of the thesis that the page uses
def stretch(a, b):
    i = thesis.index(a); j = thesis.index(b, i) + len(b)
    return re.sub(r'\n\s*\n\s*\d+\s*\n\s*\n', ' ', thesis[i:j])          # drop page numbers
parts = [stretch('Subliminal messages have become', 'or have financial success.'),
         stretch('The research outlined in this study', 'messages work.'),
         stretch('In past studies, scholars', 'senses.')]
WORD = re.compile(r"[A-Za-z]+(?:'[a-z]+)?|\d+[a-z']*|&")
tw = []
for k, part in enumerate(parts):
    for w in WORD.findall(part.replace('-', ' ')):
        tw.append((w.lower(), k))
print('thesis words in the three stretches:', len(tw), [sum(1 for w, k in tw if k == i) for i in range(3)])

# ---------------------------------------------------------------- the page
SAL, ORA, GRN, YEL, BLK, NON = '#ff8080', '#ff8000', '#008000', '#ffff00', '#000000', None
COLS = ['#f0f8ff', '#faebd7', '#00ffff', '#7fffd4', '#f0ffff', '#f5f5dc', '#ffe4c4', '#000000', '#ffebcd', '#0000ff', '#8a2be2', '#deb887', '#5f9ea0', '#7fff00', '#d2691e', '#ff7f50', '#6495ed', '#fff8dc', '#dc143c', '#00ffff', '#00008b', '#008b8b', '#b8860b', '#a9a9a9', '#006400', '#bdb76b']
SQ = {('■', col): 'abcdefghijklmnopqrstuvwxyz'[i] for i, col in enumerate(COLS)}
SQ[('■', '#00ffff')] = 't'
def geo(c): return len(c) == 1 and (0x2500 <= ord(c) <= 0x27FF)
body = None
for line in open('cassini_bodies.jsonl'):
    d = json.loads(line)
    if d['url'] == p['url']:
        body = d['body_html']; break
body = body[body.index('<p'):]
TOKRE = re.compile(r'<font color="([^"]+)">([^<]*)</font>|<[^>]+>|([^<]+)')
toks = []; cur = []
def flush():
    global cur
    if cur: toks.append(cur); cur = []
for m in TOKRE.finditer(body):
    col, inner, text = m.group(1), m.group(2), m.group(3)
    if col is not None:
        inner = _html.unescape(inner)
        if inner == '': cur.append(('∅', col.lower()))
        for ch in inner:
            if ch == '\xa0': cur.append(('\xa0', col.lower()))
            elif ch.isspace(): flush()
            elif geo(ch): cur.append((ch, col.lower()))
            else: cur.append(ch.lower())
    elif text is not None:
        for ch in _html.unescape(text):
            if ch == '\xa0': cur.append(('\xa0', None))
            elif ch.isspace(): flush()
            elif geo(ch): cur.append((ch, None))
            else: cur.append(ch.lower())
flush()
PUNCT_SIGN = {('■', '#483d8b'): ',', ('■', '#e9967a'): '.'}
PUNC = '.,;:!?()"“”‘’\'’-–—'

# ---------------------------------------------------------------- readings worked out BEFORE the thesis was known (copied from apr2012_english.py)
K = {}
for i_, col_ in enumerate(COLS):
    K[('■', col_)] = ['abcdefghijklmnopqrstuvwxyz'[i_]]
K[('■', '#00ffff')] = ['t', 'c']
R = {
 # light red
 ('▤', SAL): ['su', 'dr'], ('■', SAL): ['sa', 'ch'], ('▩', SAL): ['ti', 'pr'], ('▮', SAL): ['th', 'wi'], ('▴', SAL): ['a'], ('▫', SAL): ['tu'],
 ('□', SAL): ['c', 'se'], ('▯', SAL): ['wh', 'wo'], ('▧', SAL): ['ta', 'fr'], ('▸', SAL): ['for'], ('▶', SAL): ['de'], ('▢', SAL): ['si', 'br'],
 ('▨', SAL): ['te', 'gr'], ('▪', SAL): ['to'], ('▵', SAL): ['an', 'ly'], ('▭', SAL): ['we', 'ph'], ('▱', SAL): ['pl', 'za'], ('▰', SAL): ['sh'],
 ('△', SAL): ['you'], ('▷', SAL): ['and'], ('▬', SAL): ['wa'], ('▣', SAL): ['so'],
 # green
 ('▪', GRN): ['li'], ('▯', GRN): ['mi'], ('▲', GRN): ['na'], ('▮', GRN): ['me'], ('▩', GRN): ['le'], ('▨', GRN): ['la'], ('▰', GRN): ['mo'],
 ('△', GRN): ['ne'], ('▷', GRN): ['pa'], ('▸', GRN): ['pe'], ('▴', GRN): ['ni'], ('▭', GRN): ['ma'], ('▱', GRN): ['mu'], ('▫', GRN): ['lo'],
 ('▵', GRN): ['no'], ('□', GRN): ['ja'], ('■', GRN): ['gu'], ('▶', GRN): ['nu'], ('▹', GRN): ['pi'], ('▬', GRN): ['lu'],
 # orange
 ('▸', ORA): ['ge'], ('▢', ORA): ['be'], ('▭', ORA): ['da'], ('△', ORA): ['fe'], ('▯', ORA): ['di'], ('▩', ORA): ['ke'], ('▤', ORA): ['bo'],
 ('▴', ORA): ['fi'], ('▷', ORA): ['ga'], ('▪', ORA): ['ki'], ('▧', ORA): ['bu'], ('▵', ORA): ['fo'], ('▲', ORA): ['fa'], ('▨', ORA): ['ka'],
 # black
 ('▶', BLK): ['re'], ('▵', BLK): ['ra'], ('▴', BLK): ['pu'], ('▹', BLK): ['ru'], ('▸', BLK): ['ro'], ('▷', BLK): ['ri'],
 # yellow
 ('▪', YEL): ['i'], ('□', YEL): ['or'], ('▢', YEL): ['its'], ('▧', YEL): ['exist'], ('▶', YEL): ['out'],
 # colour tag missing on the page
 ('□', NON): ['in', 've'], ('▢', NON): ['on', 'vi'], ('▧', NON): ['h', 'have'], ('▰', NON): ['at'], ('▣', NON): ['is'], ('▱', NON): ['as'],
 ('▸', NON): ['by'], ('△', NON): ['us'], ('▷', NON): ['all'], ('▩', NON): ['x'], ('▮', NON): ['he'], ('▫', NON): ['our'], ('▲', NON): ['up'],
 ('▤', NON): ['are'], ('▨', NON): ['q'], ('■', NON): ['va'], ('\xa0', NON): ['it', ' of', ' [&]'], ('\u2205', GRN): ['po'],
 # punctuation
 ('■', '#483d8b'): [','], ('■', '#e9967a'): ['.'], ('■', '#ff8c00'): ['z'],
}
K.update(R)
K[('\xa0', NON)] = ['it', ' of', ' it', ' &']
import difflib
def norm_words(sx):
    return [w for w in re.findall(r"[a-z]+(?:'[a-z]+)?|\d+[a-z']*|&", sx.lower().replace('’', "'").replace('-', ' '))]
def is_plain(t): return not any(isinstance(x, tuple) for x in t)
ENG = json.load(open('english_freq.json'))
def cands(t):
    opts = []
    for x in t:
        if isinstance(x, tuple): opts.append(K.get(x, ['<' + x[0] + '>']))
        else: opts.append([x])
    return list(itertools.product(*opts))
thesis_words = [w for w, k in tw]
tset = set(thesis_words)
# first pass: each token's reading = the candidate whose words are all thesis words if any, else most frequent English
tok_combos = []; page_words = []; owner = []
for ti, t in enumerate(toks):
    cs = cands(t)
    def score(c):
        ws = norm_words(''.join(c))
        if not ws: return 0
        return sum(3 if w in tset else (1 if ENG.get(w, 0) > 0 else -2) for w in ws) / len(ws)
    best = max(cs, key=score)
    tok_combos.append((t, cs, best))
    for w in norm_words(''.join(best)):
        page_words.append(w); owner.append(ti)
sm = difflib.SequenceMatcher(None, thesis_words, page_words, autojunk=False)
diffs = []; fixed = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    if tag == 'replace' and (i2 - i1) == (j2 - j1):
        for k in range(i2 - i1):
            w = thesis_words[i1 + k]; ti = owner[j1 + k]; t, cs, best = tok_combos[ti]
            alt = [c for c in cs if w in norm_words(''.join(c))]
            if alt:
                fixed[ti] = alt[0]
            else:
                diffs.append(('page differs', w, page_words[j1 + k]))
    else:
        diffs.append(({'delete': 'in the thesis, not on the page', 'insert': 'on the page, not in the thesis', 'replace': 'page differs'}[tag],
                      ' '.join(thesis_words[i1:i2]), ' '.join(page_words[j1:j2])))
final_words = []; key = collections.defaultdict(collections.Counter); examples = collections.defaultdict(lambda: collections.defaultdict(list))
nsign = nmatch = 0
for ti, (t, cs, best) in enumerate(tok_combos):
    combo = fixed.get(ti, best); word = ''.join(combo)
    final_words.append(word)
    if is_plain(t): continue
    nsign += 1
    ws = norm_words(word)
    ok = bool(ws) and all(w in tset for w in ws)
    nmatch += ok
    for x, r in zip(t, combo):
        if isinstance(x, tuple) and x in R or (isinstance(x, tuple) and x[0] in ('\xa0', '\u2205')):
            key[x][r.strip()] += 1; examples[x][r.strip()].append(word.strip(PUNC + ' '))
names = {SAL: 'light red', ORA: 'orange', GRN: 'green', YEL: 'yellow', BLK: 'black', None: 'colour tag missing', '#ff8c00': 'dark orange', '#483d8b': 'dark slate blue', '#e9967a': 'dark salmon'}
def nm(x): return ('blank' if x[0] == '\xa0' else 'character missing' if x[0] == '\u2205' else x[0]) + ' / ' + names.get(x[1], str(x[1]))
text = ' '.join(final_words)
for a_, b_ in ((' .', '.'), (' ,', ','), ('( ', '('), (' )', ')')): text = text.replace(a_, b_)
m_eq = sum(i2 - i1 for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag == 'equal')
print(f'thesis words {len(thesis_words)} | page words {len(page_words)} | identical in place before any fix {m_eq} | reading-choice fixes taken from the thesis {len(fixed)}')
print(f'page tokens written in signs: {nsign} | reading as thesis words: {nmatch} ({100*nmatch/nsign:.1f}%)')
print('\nDIFFERENCES between page and thesis (after the fixes):')
for kind, th, pg in diffs: print(f'   {kind:32} thesis: {th!r:44} page: {pg!r}')
print('\nwhere my program had picked the other reading of a sign (now fixed from the thesis):')
for ti, combo in fixed.items(): print('   ', repr(''.join(tok_combos[ti][2])), '->', repr(''.join(combo)))
print('\nSIGNS with more than one reading on this page:')
multi = 0
for x, c in sorted(key.items(), key=lambda kv: -sum(kv[1].values())):
    if len(c) > 1:
        multi += 1
        print(f'   {nm(x):30}', ' | '.join(f"{r!r} x{n} ({', '.join(sorted(set(examples[x][r]))[:4])})" for r, n in c.most_common()))
print(f'\nsigns on the page other than letter squares and punctuation: {len(key)}; one reading: {len(key) - multi}; two or more: {multi}')
print('\nPAGE TEXT:\n' + text)
json.dump({'url': p['url'], 'thesis_words': len(thesis_words), 'page_words': len(page_words), 'identical_before_fix': m_eq,
           'differences': [{'kind': k, 'thesis': a_, 'page': b_} for k, a_, b_ in diffs],
           'reading_choice_fixes': [[''.join(tok_combos[ti][2]), ''.join(c)] for ti, c in fixed.items()],
           'key': [{'sign': nm(x), 'shape': x[0], 'colour': x[1], 'readings': {r: {'count': n, 'words': sorted(set(examples[x][r]))} for r, n in c.most_common()}} for x, c in sorted(key.items(), key=lambda kv: -sum(kv[1].values()))],
           'page_text': text}, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
