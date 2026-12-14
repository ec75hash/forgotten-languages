#!/usr/bin/env python3
"""Translate posts written in FL's "feah" language into English.
usage: feah_translate.py ENGLISH_FREQ.json DICT.json BIGRAMS.json INPUT.json OUT.json [cassini]
INPUT: list of {url, text}. With 'cassini' the text is solver output ('*' and '?' flags, <sym|colour|flag> for unsolved symbols)."""
import json, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from feah_lib import Decoder, Translator, norm
freq = json.load(open(sys.argv[1])); dd = json.load(open(sys.argv[2])); lm = json.load(open(sys.argv[3]))
cb = {f: v['en'] for f, v in dd['codebook'].items()}
alts = {f: v.get('alts') for f, v in dd['codebook'].items() if v.get('alts')}
D = Decoder(freq, extra_vocab=[e for v in dd['codebook'].values() for e, _ in (v.get('alts') or [(v['en'], 1)]) if e.isalpha()])
D.rule_rate = dd.get('rule_rate', {})
T = Translator(D, cb, alts, lm)
TOK = re.compile(r"[A-Za-z\u00c0-\u024f][A-Za-z\u00c0-\u024f']*|\d+|\u2591|\n|[^\sA-Za-z\u00c0-\u024f\d]")
posts = json.load(open(sys.argv[4])); cass = len(sys.argv) > 6
out = []; total = Counter(); unk = Counter()
for p in posts:
    txt = norm(p['text'])
    if cass:
        txt = re.sub(r'(?<=\S)\*', '', txt)
        txt = re.sub(r'[^\s<]*<[^>]*>\S*', ' \u2591 ', txt)       # word with an unsolved symbol
        txt = txt.replace('?', '')
    toks = TOK.findall(txt)
    res = T.run(toks); kinds = Counter(); s = ''
    for (e, k), t in zip(res, toks):
        if t == '\u2591': kinds['s'] += 1; piece = '\u2591'
        elif k == '.': piece = t
        else:
            kinds[k] += 1
            if k == 'u': unk[t.lower()] += 1; piece = '[' + t + ']'
            else: piece = e
        if piece == '\n': s = s.rstrip(' ') + '\n'; continue
        if s and s[-1] not in '(\n"' and (piece[0].isalnum() or piece[0] in '[(\u2591'): s += ' '
        elif s and s[-1] == '"' and (piece[0].isalnum() or piece[0] in '[\u2591') and s.count('"') % 2 == 0: s += ' '
        s += piece
    out.append({'url': p['url'], 'title': p.get('title', ''), 'english': s, 'kinds': dict(kinds)})
    total.update(kinds)
n = sum(total.values())
print('words', n, '| codebook', total['c'], f"({100*total['c']/n:.1f}%)", '| respelled', total['r'], f"({100*total['r']/n:.1f}%)", '| plain English', total['p'], f"({100*total['p']/n:.1f}%)",
      '| unread', total['u'], f"({100*total['u']/n:.1f}%)", '| unsolved symbol', total['s'], f"({100*total['s']/n:.1f}%)")
print('top unread:', unk.most_common(50))
json.dump({'posts': out, 'unread': unk.most_common()}, open(sys.argv[5], 'w'), ensure_ascii=False, indent=1)
