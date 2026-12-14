#!/usr/bin/env python3
"""The plain-English passage inside 2013/10/cassini-diskus_25.html (between The Storm and the Eden-language tale).
Reads it with the later key plus the readings fixed here by English context, and lists every sign used with
its reading, how often it occurs in the passage, and the words it occurs in.
usage: oct25_message.py symbols.json key_late2.json OUT.json"""
import json, sys, collections
S = json.load(open(sys.argv[1])); kl = json.load(open(sys.argv[2]))
p = [x for x in S if x['url'].endswith('2013/10/cassini-diskus_25.html')][0]
K = {(a, b, c): v for a, b, c, v in kl['key']}
SAL, ORA, GRN, CFB, AQU, YEL, CRI, BLK, DSG, DSA, DSB = '#ff8080', '#ff8000', '#008000', '#6495ed', '#00ffff', '#ffff00', '#dc143c', '#000000', '#8fbc8f', '#e9967a', '#483d8b'
# readings fixed from English context in this passage (each checked against all its occurrences, listed in the output)
HAND = {
    ('△', SAL, ''): 'you', ('▰', YEL, ''): 'ask', ('▫', ORA, '_'): 'co', ('►', SAL, ''): 'of', ('▧', CFB, ''): 'have',
    ('□', SAL, ''): 'c', ('▸', CFB, ''): 'by', ('▸', SAL, ''): 'for', ('▷', SAL, ''): 'and',
    ('▯', SAL, ''): 'wh', ('►', GRN, ''): 'po', ('▣', CRI, ''): 'so', ('▷', CFB, ''): 'all', ('▫', CFB, ''): '[this/our]',
    ('▧', GRN, ''): 'ju', ('▨', ORA, '_'): 'ca', ('▷', GRN, ''): 'pa', ('▸', GRN, ''): 'pe', ('▴', BLK, ''): 'pu',
    ('■', SAL, ''): 'ch', ('▩', CFB, ''): 'will', ('▬', CFB, ''): 'your', ('▵', YEL, ''): '[also]', ('■', YEL, ''): '[the]',
    ('▱', SAL, ''): 'pl', ('▪', ORA, '_'): 'ci', ('▩', ORA, '_'): 'ce', ('■', '#00ffff', ''): 't',
    ('■', DSA, ''): '.', ('■', DSB, ''): ',', ('▱', ORA, 'B'): '"', ('■', DSG, ''): ':',
}
COLS = ['#f0f8ff', '#faebd7', '#00ffff', '#7fffd4', '#f0ffff', '#f5f5dc', '#ffe4c4', '#000000', '#ffebcd', '#0000ff', '#8a2be2', '#deb887', '#5f9ea0', '#7fff00', '#d2691e', '#ff7f50', '#6495ed', '#fff8dc', '#dc143c', '#00ffff', '#00008b', '#008b8b', '#b8860b', '#a9a9a9', '#006400', '#bdb76b']
def geo(c): return len(c) == 1 and 0x2500 <= ord(c) <= 0x27FF
line = [it for it in p['seq'] if it[0] != '\n']
out = []; cur = []
for j, (c, col, fl, sz, fam) in enumerate(line):
    if c == '\xa0':
        L = line[j - 1][0] if j else ' '; R = line[j + 1][0] if j + 1 < len(line) else ' '
        if (geo(L) or geo(R)) and L != '\xa0' and R != '\xa0': cur.append((c, col, '')); continue
    if c in ' \xa0\t':
        if cur: out.append(cur); cur = []
    elif geo(c): cur.append((c, col, ''.join(x for x in 'B^_' if x in (fl or ''))))
    else: cur.append(c)
if cur: out.append(cur)
def rd(x):
    if x in HAND: return HAND[x]
    return K.get(x, '?')
ENG = json.load(open('english_freq.json'))
AMBSIGN = ('▵', SAL, '')          # one sign, two readings (an / ly): take the reading that makes an English word
def word(t):
    if t == [('■', CFB, '')]:
        return '[if]'               # a lone cornflower-blue square (the letter q elsewhere); "if" is my reading from the sentence
    if AMBSIGN in t:
        opts = [''.join(v if x == AMBSIGN else (rd(x) if isinstance(x, tuple) else x) for x in t) for v in ('an', 'ly')]
        opts.sort(key=lambda w: -ENG.get(w, -1))
        return opts[0]
    return ''.join(rd(x) if isinstance(x, tuple) else x for x in t)
words = [word(t) for t in out]
# passage boundaries: after the closing quote+stop of The Storm, up to the last 'chance .'
start = next(i for i, w in enumerate(words) if w == 'you' and words[i + 1] == 'do')
end = max(i for i, w in enumerate(words) if w == 'chance') + 2
msg = words[start:end]
text = ' '.join(msg)
for a, b in ((' .', '.'), (' ,', ','), (' :', ':')): text = text.replace(a, b)
print('words in passage:', sum(1 for w in msg if w not in '.,:'))
print(text)
use = collections.defaultdict(list)
for t, w in zip(out[start:end], msg):
    for x in t:
        if isinstance(x, tuple) and not (x[0] == '■' and x[1] in COLS and x[2] == '' and x not in HAND):
            use[x].append(w)
names = {SAL: 'light red', ORA: 'orange', GRN: 'green', CFB: 'cornflower blue', AQU: 'aqua', YEL: 'yellow', CRI: 'crimson', BLK: 'black', DSG: 'dark sea green', DSA: 'dark salmon', DSB: 'dark slate blue', '#b8860b': 'dark goldenrod', '#006400': 'dark green', None: 'no colour'}
tab = []
print('\nsign | reading | uses in passage | source of reading | words')
for x, ws in sorted(use.items(), key=lambda kv: -len(kv[1])):
    src = 'this passage (context)' if x in HAND else 'key from the Dunsany posts'
    nm = ('blank' if x[0] == '\xa0' else x[0]) + ' ' + names.get(x[1], str(x[1])) + ({'B': ' blinking', '_': ' subscript', '^': ' superscript'}.get(x[2], ''))
    r = 'an / ly' if x == AMBSIGN else rd(x)
    print(f'{nm:32} | {r:10} | {len(ws):3d} | {src:26} | {", ".join(sorted(set(ws))[:9])}')
    tab.append({'sign': nm, 'reading': r, 'uses': len(ws), 'source': src, 'words': sorted(set(ws))})
json.dump({'url': p['url'], 'published': p['published'], 'text': text, 'signs': tab}, open(sys.argv[3], 'w'), ensure_ascii=False, indent=1)
