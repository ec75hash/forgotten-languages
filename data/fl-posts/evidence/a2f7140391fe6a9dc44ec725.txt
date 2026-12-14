"""Second pass: align each invented-language paragraph to the paper with a gapped alignment (words may be split or merged),
growing the dictionary over a few rounds. Reuses the token streams and seeds from align.py."""
import json, re, collections, io, contextlib, importlib.util
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('a', HERE / 'align.py'); a = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(a)
WORD = a.WORD
# English units: also split "nonX" into "non" + "X" when X is itself a word of the paper
raw = a.E; vocab = {u.split('+')[0] for u in raw}
E = []
for u in raw:
    b, _, of = u.partition('+')
    if b.startswith('non') and len(b) > 5 and b[3:] in vocab: E += ['non', b[3:] + ('+of' if of else '')]
    else: E.append(u)
Ebase = [u.split('+')[0] for u in E]
ids = {}; 
def ID(s): return ids.setdefault(s, len(ids))
Eid = np.array([ID(u) for u in E]); Ebid = np.array([ID(b) for b in Ebase])
paras = [(p, [x.lower() for x in WORD.findall(p.replace('-', ' '))]) for p in a.fl_paras]
G = 1.5
def align(t, D):
    n, m = len(t), len(E); H = np.zeros((n + 1, m + 1)); jj = np.arange(m + 1) * G
    S = np.empty((n, m))
    for i, f in enumerate(t):
        k = D.get(f); s = np.full(m, 0.3)
        if k is None and f.endswith('an') and len(f) > 4 and f[:-2] in D: k = D[f[:-2]].split('+')[0] + '+of'
        if k is not None:
            s = np.full(m, -3.0); s[Ebid == ID(k.split('+')[0])] = 2.0; s[Eid == ID(k)] = 3.0
        s[Ebid == ID(f)] = 4.0                        # word left untouched by the encoder
        S[i] = s
        A = np.maximum(H[i, :-1] + s, H[i, 1:] - G)   # diagonal, or leave this FL word unmatched
        row = np.concatenate(([-(i + 1) * G], A))
        H[i + 1] = np.maximum.accumulate(row + jj) - jj   # or skip English words
    j = int(np.argmax(H[n])); best = float(H[n, j]); i = n; pairs = []; end = j
    while i > 0 and j > 0:
        if abs(H[i, j] - (H[i - 1, j - 1] + S[i - 1, j - 1])) < 1e-9: pairs.append((i - 1, j - 1)); i -= 1; j -= 1
        elif abs(H[i, j] - (H[i - 1, j] - G)) < 1e-9: i -= 1
        else: j -= 1
    return best, j, end, pairs[::-1]
D = {f: e for f, e in zip(a.seed_fl, a.seed_en)}
for rnd in range(6):
    votes = collections.defaultdict(collections.Counter); res = []
    for p, t in paras:
        sc, start, end, pairs = align(t, D); res.append((sc, start, end, pairs))
        if sc / len(t) >= 0.9:
            for i, j in pairs: votes[t[i]][E[j]] += 1
    newD = {f: e for f, e in zip(a.seed_fl, a.seed_en)}
    for f, c in votes.items():
        e, k = c.most_common(1)[0]
        if k / sum(c.values()) >= 0.6: newD.setdefault(f, e)
    grown = len(newD) - len(D); D = newD
    print(f"round {rnd}: dictionary {len(D)} words | paragraphs with score/len >= 0.9: {sum(r[0]/len(t) >= 0.9 for r, (_, t) in zip(res, paras))} of {len(paras)}")
    if grown <= 0 and rnd > 1: break
print('\nparagraph  FLwords  EN start-end   aligned 1:1   score/len   order')
last = -1
for n, ((p, t), (sc, start, end, pairs)) in enumerate(zip(paras, res)):
    print(f'{n:>5} {len(t):>9}   {start:>5}-{end:<5}  {len(pairs):>6}      {sc/len(t):6.2f}    {"in order" if start > last else "JUMP BACK"}')
    last = start
votes = collections.defaultdict(collections.Counter)
for (p, t), (sc, start, end, pairs) in zip(paras, res):
    for i, j in pairs: votes[t[i]][E[j]] += 1
dic = {f: dict(english=c.most_common(1)[0][0], count=c.most_common(1)[0][1], agreement=round(c.most_common(1)[0][1] / sum(c.values()), 2), others=[x for x, _ in c.most_common(4)[1:]]) for f, c in votes.items()}
(HERE / 'dictionary.json').write_text(json.dumps(dic, ensure_ascii=False, indent=1))
reading = []
for n, ((p, t), (sc, start, end, pairs)) in enumerate(zip(paras, res)):
    amap = dict(pairs); rows = []
    for i, f in enumerate(t):
        e = E[amap[i]] if i in amap else None
        k = D.get(f) or (D[f[:-2]].split('+')[0] + '+of' if f.endswith('an') and len(f) > 4 and f[:-2] in D else None)
        differs = bool(e and k and k.split('+')[0] != e.split('+')[0] and f != e.split('+')[0])
        rows.append(dict(fl=f, source=e, dictionary=k, differs=differs))
    reading.append(dict(paragraph=n, fl=p, source_text=' '.join(E[start:end]), source_span=[start, end], score_per_word=round(sc / len(t), 2), words=rows))
(HERE / 'reading.json').write_text(json.dumps(reading, ensure_ascii=False, indent=1))
tot = sum(len(t) for _, t in paras); ali = sum(len(r[3]) for r in res)
print(f'\nFL words aligned to a source word: {ali} of {tot} ({100*ali/tot:.0f}%) | dictionary: {len(dic)} FL word forms, {sum(1 for v in dic.values() if v["count"]>=2 and v["agreement"]>=0.8)} confirmed by 2+ consistent uses')
