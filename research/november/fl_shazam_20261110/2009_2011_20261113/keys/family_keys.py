"""Reuse verified source windows to fit encoding-specific partial keys.

Whole overlapping source ranges stay in the same holdout group. Repeated
mirror posts cannot put the same source range into both training and test.
Actual source-word occurrences are deduplicated across duplicate FL posts.
This does not infer unseen words from a candidate source during rendering.
"""
import collections,hashlib,json,re,sys
from pathlib import Path
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent;RUN=HERE.parent;BASE=RUN.parent
sys.path.insert(0,str(BASE/'code'))
import rhythm,verify
POSTS=[json.loads(l) for l in (RUN/'posts.jsonl').open()];BY_URL={p['url']:p for p in POSTS}
DIARY=json.loads((BASE/'diary.json').read_text())
PRIOR={('https://forgottenlanguages-full.forgottenlanguages.org'+p['u']):p['s'] for p in DIARY['posts']}
def save(p,x):p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def norm(w):return verify.norm(w.casefold().replace('’',"'").replace('‘',"'"))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
CONFIG={
 'Dediaalif':{'books':{'14209'},'sources':{'14209':str(BASE.parent/'fl_bibliographies_20261109/skeleton/donors/pg14209.txt')}},
 'Niriden':{'books':{'8933','64189'},'sources':{'8933':str(HERE/'sources/pg8933.txt'),'64189':str(HERE/'sources/pg64189.txt')}},
 'Dwryne':{'books':{'7885','35862'},'sources':{'7885':str(HERE/'sources/pg7885.txt'),'35862':str(HERE/'sources/pg35862.txt')}},
}
def pgid(book):
 if book=='kybalion':return '14209'
 return re.sub('^pg:?','',book.split(':')[-1].split('-')[0])
records=[]
for path in BASE.glob('*verify*.json'):
 try:data=json.loads(path.read_text())
 except (ValueError,UnicodeDecodeError):continue
 if isinstance(data,list):records.extend(dict(r,prior_evidence_file=str(path)) for r in data if isinstance(r,dict) and 'url' in r and r['url'] in BY_URL)

def occurrence_pairs(rec,source):
 bs=rhythm.segments(rhythm.clean_book(source),rec['variant']);fs=rhythm.segments('\n'.join(rhythm.hidden_lines(BY_URL[rec['url']]['text'])),'raw')
 pairs,offs=verify.check(bs,fs);byf=collections.defaultdict(list)
 for bi,fi in pairs:byf[fi].append(bi)
 out=[]
 for fi,choices in sorted(byf.items()):
  bi=max(choices,key=lambda i:offs[i-fi]);bw=verify.book_words(bs[bi][1],rec['variant']);fw=fs[fi][1]
  if len(bw)==len(fw):
   for wi,(f,e) in enumerate(zip(fw,bw)):
    out.append(dict(source_stretch=bi,fl_stretch=fi,word_index=wi,fl=norm(f),english=norm(e)))
 return out

def fit(observations):
 votes=collections.defaultdict(collections.Counter);seen=set()
 for rec in observations:
  for pair in rec['pairs']:
   # Same source and written occurrence are one observation even when the
   # archive has duplicate URLs or resegmented versions of a post.
   key=(rec['pg'],pair['source_stretch'],pair['word_index'],pair['fl'],pair['english'])
   if key in seen:continue
   seen.add(key);votes[pair['fl']][pair['english']]+=1
 lex={}
 for f,c in votes.items():
  if not f:continue
  ordered=c.most_common();winner=ordered[0][0] if len(ordered)==1 or ordered[0][1]>ordered[1][1] else None
  lex[f]=dict(english=winner,count=sum(c.values()),agreement=ordered[0][1]/sum(c.values()),alternatives=dict(c))
 return lex

def render(post,lex):
 lines=[];total=known=0
 for line in rhythm.hidden_lines(post['text']):
  pieces=[]
  for tok in rhythm.TOK.findall(rhythm.STRIP.sub(' ',line)):
   if tok in rhythm.MARKS:pieces.append(tok);continue
   total+=1;v=lex.get(norm(tok))
   if v and v['english'] is not None:known+=1;pieces.append(v['english']+('†' if len(v['alternatives'])>1 else ''))
   else:pieces.append('['+tok+']')
  if pieces:lines.append(' '.join(pieces))
 return '\n'.join(lines),total,known

def main():
 summary=[]
 for family,cfg in CONFIG.items():
  cache={};best={}
  for rec in records:
   pg=pgid(rec['book']);p=BY_URL[rec['url']]
   if pg not in cfg['books'] or family not in [l.strip() for l in p.get('labels',[])]:continue
   # Candidate logs also contain weak rejected coincidences. Fit from the
   # diary's prior directly checked source records, not all machine hits.
   if not any(pgid(s['id'])==pg and s['k'] in ('checked','decoded','codex') for s in PRIOR.get(rec['url'],[])):continue
   path=Path(cfg['sources'].get(pg,''))
   if not path.is_file():continue
   if rec['url'] not in best or rec['word_pairs']>best[rec['url']]['word_pairs']:best[rec['url']]=dict(rec,pg=pg)
  observations=[]
  for url,rec in best.items():
   pg=rec['pg'];path=Path(cfg['sources'][pg]);cache.setdefault(pg,path.read_text(errors='replace'))
   pairs=occurrence_pairs(rec,cache[pg])
   if pairs:observations.append(dict(url=url,title=BY_URL[url]['title'],pg=pg,variant=rec['variant'],source_range=[min(p['source_stretch'] for p in pairs),max(p['source_stretch'] for p in pairs)],prior_evidence_file=rec['prior_evidence_file'],pairs=pairs))
  if not observations:continue
  # Connected source intervals define an indivisible group, even when
  # differently segmented posts share only part of their donor interval.
  groups=[]
  for rec in sorted(observations,key=lambda r:(r['pg'],r['source_range'][0],r['source_range'][1])):
   a,b=rec['source_range']
   if groups and groups[-1]['pg']==rec['pg'] and a<=groups[-1]['end']:
    groups[-1]['end']=max(groups[-1]['end'],b);groups[-1]['observations'].append(rec)
   else:groups.append(dict(pg=rec['pg'],start=a,end=b,observations=[rec]))
  tests=[]
  for gi,group in enumerate(groups):
   train=[r for i,g in enumerate(groups) if i!=gi for r in g['observations']];lex=fit(train);seen=set();total=known=correct=0
   for rec in group['observations']:
    for pair in rec['pairs']:
     key=(rec['pg'],pair['source_stretch'],pair['word_index'],pair['fl'],pair['english'])
     if key in seen:continue
     seen.add(key);total+=1
     if pair['fl'] in lex and lex[pair['fl']]['english'] is not None:known+=1;correct+=lex[pair['fl']]['english']==pair['english']
   tests.append(dict(group=gi,pg=group['pg'],source_range=[group['start'],group['end']],heldout_urls=[r['url'] for r in group['observations']],test_tokens=total,known_tokens=known,correct=correct,known_accuracy=correct/known if known else None,known_fraction=known/total if total else None))
  lex=fit(observations);out=HERE/family;out.mkdir(exist_ok=True,parents=True)
  save(out/'dictionary.json',lex);save(out/'matched_occurrences.json',observations);save(out/'source_range_holdouts.json',tests)
  readings=[]
  for post in POSTS:
   if family not in [l.strip() for l in post.get('labels',[])]:continue
   gloss,total,known=render(post,lex);slug='_'.join(post['url'].split('/')[-3:]).removesuffix('.html');path=out/(slug+'_reading.txt')
   path.write_text(post['title']+'\n'+post['url']+'\n\nPARTIAL KEY-ONLY GLOSS\nSquare brackets retain unknown words. A dagger means the key has competing source meanings; see dictionary.json. This reading does not fill missing words from a source.\n\n'+gloss+'\n')
   readings.append(dict(url=post['url'],title=post['title'],date=post['published'],source_matched=post['url'] in best,total_tokens=total,known_tokens=known,known_fraction=known/total if total else 0,reading_file=str(path)))
  save(out/'readings.json',readings)
  s=dict(family=family,source_posts=len(observations),source_groups=len(groups),dictionary_words=len(lex),all_labeled_posts=len(readings),not_previously_source_matched=sum(not r['source_matched'] for r in readings),
   heldout_test_tokens=sum(t['test_tokens'] for t in tests),heldout_known_tokens=sum(t['known_tokens'] for t in tests),heldout_correct=sum(t['correct'] for t in tests),
   source_files={str(p):sha(p) for p in map(Path,cfg['sources'].values()) if p.is_file()},note='Leave-one-connected-source-range-out lexical transfer, deduplicated source occurrences. Whole duplicate/mirrored source intervals held out together. Source positions selected by punctuation structure, not heldout word identity.')
  summary.append(s);print(json.dumps(s,ensure_ascii=False))
 save(HERE/'summary.json',summary)
if __name__=='__main__':main()
