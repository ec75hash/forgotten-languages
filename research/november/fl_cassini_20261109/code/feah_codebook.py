#!/usr/bin/env python3
"""Build the FL->English dictionary from aligned word pairs.
usage: feah_codebook.py ENGLISH_FREQ.json OUT.json PAIRS.json [PAIRS2.json ...]"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter, defaultdict
from feah_lib import Decoder
freq = json.load(open(sys.argv[1]))
byf = defaultdict(Counter); bye = defaultdict(Counter)
for fn in sys.argv[3:]:
    for f, e, n in json.load(open(fn)):
        byf[f.lower()][e.lower()] += n
D = Decoder(freq, extra_vocab=[e for c in byf.values() for e in c if e.isalpha()])
cb = {}; nrule = ncode = 0; eng_code = Counter(); eng_rule = Counter()
for f, c in byf.items():
    tot = sum(c.values()); e, n = c.most_common(1)[0]
    cand = [w for s, w in D.candidates(f)] if f.isalpha() else []
    alts = [(w, m) for w, m in c.most_common(4) if m >= max(2, 0.15 * tot)] or [(e, n)]
    derivable = e in cand[:3]
    if derivable:
        eng_rule[e] += n; nrule += 1; kind = 'r'
    else:
        kind = 'c'; eng_code[e] += n; ncode += 1
        if len(alts) == 1 and n / tot < 0.5:
            continue
    if kind == 'c' or len(alts) > 1 or (cand and cand[0] != e and n >= 2):
        cb[f] = {'en': e, 'n': n, 'of': tot, 'kind': kind, 'alts': alts}
rate = {}
for e in set(eng_code) | set(eng_rule):
    rate[e] = eng_rule[e] / (eng_rule[e] + eng_code[e])
print('FL forms', len(byf), 'respelled', nrule, 'codebook', ncode, 'dictionary entries kept', len(cb))
print('codebook entries seen once:', sum(1 for v in cb.values() if v['kind'] == 'c' and v['n'] == 1))
json.dump({'codebook': cb, 'rule_rate': rate}, open(sys.argv[2], 'w'), ensure_ascii=False, indent=0)
