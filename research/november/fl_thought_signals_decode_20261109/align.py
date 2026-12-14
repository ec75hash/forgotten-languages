"""Line the invented-language text of the FL post 'Thought Signals and Data Contamination' (2021-03) up, word for word,
against Pandarakalam (2018), 'Do Reincarnation-type Cases Involve Consciousness Transfer?', NeuroQuantology 16(11):30-43.
Reads the local FL corpus and the paper text; writes a dictionary and a glossed reading here."""
import json, re, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
CORPUS = HERE.parent / 'fl_corpus_frequency/articles.jsonl'
post = next(json.loads(l) for l in CORPUS.open() if 'thought-signals-and-data-contamination' in l)
WORD = re.compile(r"[^\W_]+(?:['’][^\W_]+)?", re.U)

# ---- English side: one stream of units; hyphenated words split, "X of" merged to "X+of" (FL writes that as X-an)
eng = (HERE / 'panda_flat.txt').read_text(encoding='utf-8')
eng = re.sub(r'www\.neuroquantology\.com \d+ NeuroQuantology \| November 2018 \| Volume 16 \| Issue 11 \| Page 30-43 \| doi: 10\.14704/nq\.2018\.16\.11\.1882 Pandarakalam J\. ?P\., Do Reincarnation-type Cases Involve Consciousness Transfer\?', ' ', eng)
eng = re.sub(r'\([^()]{0,80}\d{4}[^()]{0,20}\)', ' ', eng)          # drop (Author, 2001) citations
etok = [w.lower() for w in WORD.findall(eng.replace('–', ' ').replace('-', ' '))]
E = []
for w in etok:
    if w == 'of' and E and not E[-1].endswith('+of'): E[-1] += '+of'
    else: E.append(w)

# ---- FL side: narration paragraphs only (skip the English quotations and the bibliography)
ENGW = set('the of and to a in is that it for as with was be by on not this are or from at we you they but have'.split())
paras = [p.strip() for p in re.split(r'\n\s*\n', post['text']) if p.strip()]
fl_paras = []
for p in paras:
    w = [x.lower() for x in WORD.findall(p)]
    if len(w) < 12: continue
    if sum(x in ENGW for x in w) / len(w) > 0.12: continue          # English passage
    fl_paras.append(p)
sents = []
for p in fl_paras:
    for s in re.split(r'(?<=[.?!:])\s+(?=[^\W\d_a-zšţçžņŗķāēīūḑ])', p):
        t = [x.lower() for x in WORD.findall(s.replace('-', ' '))]
        if len(t) >= 3: sents.append((s.strip(), t))
print('FL narration paragraphs:', len(fl_paras), '| sentences:', len(sents), '| FL words:', sum(len(t) for _, t in sents), '| English units:', len(E))

# ---- seeds: the first two sentences, checked by hand, line up one for one
seed_fl = 'al albiwyn almam gantei aynheiya algai yek larçeš ayņen dansidir aydkei alnēyl al alčaiaid u almam išhiz tarzuiḑ albaieyl aljaç fadčaiayl išhāb lyrges almeiym al aldail sāt keitan alhaye zirkaiş alheym yek keit almam alnawyn alşiç al psi u tartaieyš psi mifsāid'.split()
seed_en = 'the belief that human beings have a non biological component associated with the brain and that it survives after physical extinction is opposed to the current reductionist model+of mind we need a model that will accommodate the psi and super psi phenomena'.split()
assert len(seed_fl) == len(seed_en)
D = collections.defaultdict(collections.Counter)
for f, e in zip(seed_fl, seed_en): D[f][e] += 5
def stem_an(f):                       # FL "X-an" = "X of"
    return f[:-2] if f.endswith('an') and len(f) > 4 else None
def known(f):
    if f in D: return D[f].most_common(1)[0][0]
    s = stem_an(f)
    if s and s in D: return D[s].most_common(1)[0][0].split('+')[0] + '+of'
    return None
def score_at(t, p):
    sc = 0; hits = 0
    for i, f in enumerate(t):
        if p + i >= len(E): return -99, 0
        e = E[p + i]; k = known(f)
        if f == e: sc += 3; hits += 1                      # untouched word (psi, karmic, names, numbers)
        elif k is None: continue
        elif k == e or k.split('+')[0] == e.split('+')[0]: sc += 2; hits += 1
        else: sc -= 2
    return sc, hits
placed = {}
for rnd in range(12):
    new = 0
    for si, (s, t) in enumerate(sents):
        best = max(((score_at(t, p), p) for p in range(len(E) - len(t))), key=lambda x: x[0][0])
        (sc, hits), p = best
        if hits >= max(3, 0.45 * len(t)) and sc >= 1.2 * hits:          # confident, mostly consistent placement
            if placed.get(si) != p: new += 1
            placed[si] = p
    D2 = collections.defaultdict(collections.Counter)
    for f, e in zip(seed_fl, seed_en): D2[f][e] += 5
    for si, p in placed.items():
        for i, f in enumerate(sents[si][1]):
            D2[f][E[p + i]] += 1
    D = D2
    print(f'round {rnd}: sentences placed {len(placed)} of {len(sents)} | dictionary entries {len(D)}')
    if not new: break

# ---- outputs
dic = {}
for f, c in D.items():
    e, n = c.most_common(1)[0]; tot = sum(c.values())
    dic[f] = dict(english=e, count=n, agreement=round(n / tot, 2), others=[x for x, _ in c.most_common(4)[1:]])
(HERE / 'dictionary.json').write_text(json.dumps(dic, ensure_ascii=False, indent=1))
out = []
for si, (s, t) in enumerate(sents):
    if si in placed:
        p = placed[si]; src = ' '.join(E[p:p + len(t)])
        diff = [(f, E[p + i]) for i, f in enumerate(t) if known(f) and known(f).split('+')[0] != E[p + i].split('+')[0] and f != E[p + i]]
        out.append(dict(n=si, fl=s, source=src, position=p, mismatches=diff))
    else:
        out.append(dict(n=si, fl=s, source=None, gloss=' '.join((known(f) or f if f in E or known(f) else '___') for f in t)))
(HERE / 'reading.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
stable = sum(1 for v in dic.values() if v['count'] >= 2 and v['agreement'] >= 0.8)
print('dictionary: %d FL words, %d seen 2+ times with a consistent meaning' % (len(dic), stable))
print('placed sentences cover %d of %d FL words' % (sum(len(sents[i][1]) for i in placed), sum(len(t) for _, t in sents)))
