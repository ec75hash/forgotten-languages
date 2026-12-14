"""Exploratory sentence proposals using the better-performing pair model.

Automatic proposals are not translations. The saved alignment preserves labels
so that manual review can distinguish their origin.
"""
import json,pickle,re,math,collections,sys,unicodedata
from pathlib import Path
from pair_model import PairModel
from rapidfuzz import process,fuzz
P=Path(__file__).resolve().parent
base=json.loads((P/'working_pairs_v7.json').read_text())
base.update({'ai':'wua','hack':'haz','hacken':'hazan','aihack':'wuahaz','aihacken':'wuahazan','cyber':'yel','erdbeben':'redelelan','kapazität':'mahiwotät','datenintegrität':'desoyanisgomität','datenintegration':'desoyanisgomason','datengewebe':'desonirwel','systemanalyse':'yasatsifelyita','erlaubte':'reahubso','ihnen':'hifin','dass':'deas','deren':'deras','regierungen':'morreangir','regierungs':'morreangis','regierungsbehörden':'morreangislehöridan','finanzielles':'tofewelim','finanzielle':'tofewele','finanziellen':'tofewelen','ein':'ni','eine':'fi','zu':'va','aus':'su','auf':'fu','um':'mu','traditionelle':'madsiofileh','traditionellen':'madsiofilehan','geopolitische':'riophisuskihe','integrität':'nisomität','sofortige':'tutsir','sofortiges':'tutsugim','überprüfbare':'üleparüfalme','architektonischen':'rakahsiokwafyiskhen','proprietären':'mupämen','hervorgehoben':'herabroirhelan','hervorgerufenen':'herabroirwirfin','demonstriert':'dizetamihterat'})
base=json.loads((P/'working_pairs_v9.json').read_text())
base.update({'dem':'dim','das':'deas','dass':'deas','überwachung':'üleriwkahunag','moderne':'zidrifi','begann':'leeran','routine':'musufi','invasive':'nibatebe','digital':'doorseh','bewegung':'lewewenag','schnell':'kahifli','einem':'fim','könnte':'könso','systemanalyse':'yasatsifelyita','deren':'deras','integrität':'nisomität','sofortige':'tutsir','sofortiges':'tutsugim','proprietären':'mupämen','traditionelle':'madsiofileh','traditionellen':'madsiofilehan','überprüfbare':'üleparüfalme','architektonischen':'rakahsiokwafyiskhen'})
stop=set('diese dieser diesem deren seine seiner seinen ihrer ihnen werden wurden könnte könnten verwendet und aber einer einem eines davon darum während für fünf immer selbst alle alles keine allein zwar nicht nichts dennoch'.split())
train=[(w,s) for w,s in base.items() if len(w)>=5 and w not in stop]
M=PairModel(onsets=True).train(train,iters=12)
(P/'working_pairs_v10.json').write_text(json.dumps(base,ensure_ascii=False,indent=2))
print('trained',len(base),flush=True)
tok=re.compile(r'[^\W\d_]+|\d+|[^\w\s]',re.U)
U=collections.Counter();B=collections.Counter();T=collections.Counter()
for line in (P/'deu_news_2024_100K-sentences.txt').open():
    s=line.split('\t',1)[-1];ws=['<s>','<s>']+[x.lower() for x in tok.findall(s) if x[0].isalpha()]+['</s>'];U.update(ws[2:]);B.update(zip(ws,ws[1:]));T.update(zip(ws,ws[1:],ws[2:]))
total=sum(U.values());V=len(U)
def lm(h,w):
    p=(U[w]+.1)/(total+.1*V);p=(B[h[-1],w]+10*p)/(U[h[-1]]+10);p=(T[h[-2],h[-1],w]+5*p)/(B[h[-2],h[-1]]+5);return math.log(max(p,1e-12))
def sg(s):
    for a,b in zip('āēīōūàáâèéêìíîòóôùúû','aeiouaaaeeeiiiooouuu'):s=s.replace(a,b)
    return re.sub(r'(.)\1+',r'\1',s.lower().replace(' ',''))
lex=collections.defaultdict(set);known=collections.defaultdict(set);freq={}
for line in (P/'german_frequency.txt').read_text().splitlines()[:150000]:
    w,n=line.split()
    if U[w]<2:continue
    freq[w]=int(n)
for w in base:freq.setdefault(w,300)
for w in freq:
    for sc,e in M.enc(w):
        if e:lex[sg(e)].add(w)
for w,s in base.items():known[sg(s)].add(w)
for s,w in {'tiftiwmae':'software','fi':'eine','ni':'in','mi':'es','doe':'die','hime':'ihre','hahnitdi':'Palantir'}.items():known[sg(s)].add(w)
keys=list(lex);print('vocab',len(freq),'encodings',len(keys),flush=True)
with (P/'pair_dictionary.pkl').open('wb') as f:pickle.dump((dict(lex),freq,dict(known)),f)
cache={}
def candidates(q):
    q=sg(q)
    if q in cache:return cache[q]
    out=[]
    for w in known.get(q,()):out.append((w,2.2,100,'working_pair'))
    lim=100 if len(q)<=3 else (88 if len(q)<=5 else 73)
    for e,sim,_ in process.extract(q,keys,scorer=fuzz.ratio,limit=10,score_cutoff=lim):
        for w in lex[e]:
            fit=-(1-sim/100)*max(len(q),len(e))*2.0-1.7
            if not any(x[0]==w for x in out):out.append((w,fit,sim,'automatic'))
    out=sorted(out,key=lambda x:x[1]+.14*math.log(freq.get(x[0],1)+1),reverse=True)[:8]
    cache[q]=out;return out
names={'anthropic','fable','palantir','mythos','ai','snowflake','anduril'}
def clause(ts):
    states=[[] for _ in range(len(ts)+1)];states[0]=[(0,('<s>','<s>'),[])]
    for i in range(len(ts)):
        best={}
        for st in states[i]:
            if st[1] not in best or st[0]>best[st[1]][0]:best[st[1]]=st
        current=sorted(best.values(),reverse=True)[:12];opts=[]
        if ts[i].lower() in names:opts=[(1,ts[i],2,100,'literal')]
        else:
            for n in range(1,6):
                if i+n>len(ts) or any(t.lower() in names for t in ts[i:i+n]):break
                s=''.join(ts[i:i+n])
                if len(s)>34:break
                for w,sc,sim,typ in candidates(s):opts.append((n,w,sc,sim,typ))
            opts.append((1,'['+ts[i]+']',-7-.7*len(ts[i]),0,'unknown'))
        for score,h,path in current:
            for n,w,sc,sim,typ in opts:
                lp=lm(h,w.lower()) if typ not in ['literal','unknown'] else -5
                states[i+n].append((score+sc+.4*lp,(h[-1],w.lower()),path+[dict(word=w,sg=' '.join(ts[i:i+n]),kind=typ,fit=round(sc,2),similarity=round(sim,1))]))
        for n in range(1,6):
            if i+n<=len(ts) and len(states[i+n])>500:states[i+n]=sorted(states[i+n],reverse=True)[:80]
    return max(states[-1],key=lambda x:x[0])[2]
results=[]
paras=json.loads((P/'input_paragraphs.json').read_text())['invented']
order=[8,14,23,0,3,5,6,7,18]+[i for i in range(24) if i not in [8,14,23,0,3,5,6,7,18]]
for idx in order:
    ts=tok.findall(paras[idx]);chunk=[];r=[]
    for t in ts:
        if not t[0].isalpha():
            if chunk:r.extend(clause(chunk));chunk=[]
            r.append(dict(word=t,sg=t,kind='literal'))
        else:chunk.append(t)
    if chunk:r.extend(clause(chunk))
    rr=dict(paragraph=idx+1,german=' '.join(x['word'] for x in r),tokens=r);results.append(rr)
    (P/'pair_candidate_readings.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));print('P',idx+1,rr['german'],flush=True)
