import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
R = json.loads((HERE / 'reading.json').read_text()); D = json.loads((HERE / 'dictionary.json').read_text())
lines = []
for r in R:
    lines += [f"--- paragraph {r['paragraph']}  (paper words {r['source_span'][0]}-{r['source_span'][1]}, fit {r['score_per_word']})", 'FL:     ' + r['fl'], 'SOURCE: ' + r['source_text'], '']
(HERE / 'reading.txt').write_text('\n'.join(lines))
print('WHERE THE INVENTED TEXT DEPARTS FROM THE PAPER')
for r in R:
    w = r['words']; notes = []
    for i, x in enumerate(w):
        ctx = ' '.join((y['source'] or '[' + y['fl'] + ']') for y in w[max(0, i-4):i+5])
        if x['source'] is None: notes.append(f"   added word '{x['fl']}'   …{ctx}…")
        elif x['differs'] and D.get(x['fl'], {}).get('count', 0) >= 2: notes.append(f"   '{x['fl']}' elsewhere = {x['dictionary']}, here the paper has '{x['source']}'   …{ctx}…")
    if notes: print(f"paragraph {r['paragraph']}:"); print('\n'.join(notes[:14]))
print('\nUNTOUCHED TOKENS IN THE INVENTED TEXT (not re-spelled):')
keep = sorted({x['fl'] for r in R for x in r['words'] if re.search(r'\d', x['fl']) or x['fl'] in ('psi','karmic','neuro','discarnate','superintelligence','apparitional','mortem','sv06n','sv09r','sv17q')})
print('  ', keep)
for n in (2, 16, 17):
    r = R[n]; print(f"\nPARAGRAPH {n} in full\nFL:     {r['fl']}\nSOURCE: {r['source_text']}")
print('\nsample of the dictionary (most used):')
top = sorted(D.items(), key=lambda kv: -kv[1]['count'])[:60]
print('  ' + ', '.join(f"{f}={v['english']}" for f, v in top))
