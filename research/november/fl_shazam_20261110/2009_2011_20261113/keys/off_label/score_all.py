"""Apply unchanged encoding keys to every target post; retain every score."""
import collections,hashlib,json,math,sys
from pathlib import Path
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parent;KEYS=OUT.parent;RUN=KEYS.parent
sys.path.insert(0,str(KEYS));import family_keys as fk
POSTS=[json.loads(l) for l in (RUN/'posts.jsonl').open()]
TOKENS={p['url']:[fk.norm(w) for w in fk.rhythm.TOK.findall(fk.rhythm.STRIP.sub(' ','\n'.join(fk.rhythm.hidden_lines(p['text'])))) if w not in fk.rhythm.MARKS] for p in POSTS}
df=collections.Counter(w for F in TOKENS.values() for w in set(F));scores=[]
for family in fk.CONFIG:
 path=KEYS/family/'dictionary.json';lex=json.loads(path.read_text());key={f:v['english'] for f,v in lex.items() if v['english'] is not None}
 for pi,p in enumerate(POSTS):
  F=TOKENS[p['url']];known=[w for w in F if w in key];unique=set(known);frac=len(known)/len(F) if F else 0
  informative=sum(math.log((len(POSTS)+1)/(df[f]+1)) for f in known)
  row=dict(index=pi,url=p['url'],title=p['title'],date=p['published'][:10],labels=[l.strip() for l in p.get('labels',[])],family=family,on_label=family in [l.strip() for l in p.get('labels',[])],tokens=len(F),known_tokens=len(known),unique_known_tokens=len(unique),known_fraction=frac,
   idf_known_mass=informative,attention_score=informative*frac*frac,matched_words=[dict(fl=f,english=key[f],occurrences=known.count(f),corpus_post_frequency=df[f]) for f in sorted(unique,key=lambda f:(df[f],f))])
  scores.append(row)
fk.save(OUT/'all_scores.json',scores)
off=sorted((r for r in scores if not r['on_label']),key=lambda r:r['attention_score'],reverse=True);fk.save(OUT/'off_label_scores.json',off)
readings=[]
# Reading files are views of all nonempty off-label key applications, never a
# confidence promotion. Zero-match applications remain in the score tables.
for r in off:
 if not r['known_tokens']:continue
 p=POSTS[r['index']];lex=json.loads((KEYS/r['family']/'dictionary.json').read_text());gloss,total,known=fk.render(p,lex)
 name=r['family']+'_'+hashlib.sha256(r['url'].encode()).hexdigest()[:20]+'.txt';file=OUT/'readings'/name;file.parent.mkdir(exist_ok=True)
 file.write_text(p['title']+'\n'+p['url']+'\nKey: '+r['family']+'\nLabels: '+', '.join(r['labels'])+'\n\nOFF-LABEL KEY-ONLY VIEW\nNo donor-source words fill unknowns. Brackets retain unknown tokens; daggers mark alternative meanings. Common-word matches may be incidental.\n\n'+gloss+'\n')
 readings.append(dict(url=r['url'],family=r['family'],reading_file=str(file),known_tokens=known,total_tokens=total,known_fraction=r['known_fraction']))
fk.save(OUT/'readings.json',readings)
fk.save(OUT/'provenance.json',dict(posts=len(POSTS),applications=len(scores),off_label_applications=len(off),nonempty_off_label_views=len(readings),key_sha256={f:hashlib.sha256((KEYS/f/'dictionary.json').read_bytes()).hexdigest() for f in fk.CONFIG},script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),ranking='IDF-weighted known-token mass times squared coverage; all scores retained. This orders inspection only, never source promotion.'))
for r in off[:35]:print(r['family'],r['index'],r['date'],r['title'][:56],r['known_tokens'],r['tokens'],round(r['known_fraction'],3),round(r['attention_score'],1),r['labels'])
