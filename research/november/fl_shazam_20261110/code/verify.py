#!/usr/bin/env python3
"""Second, independent check of every rhythm match: do the words line up as a codebook?

For each (book, FL post) match, pair the book's words with the post's words inside every matched stretch
(same position in a stretch of equal length). If the post really is that book re-encoded word for word,
a book word that occurs several times maps to the same FL word nearly every time. A chance rhythm match
gives no such agreement.

usage: verify.py HITS.jsonl LIST.tsv OUT.json [MINHITS] [--procs N]
Writes one record per match: word pairs, consistency (share of repeated book words mapped to their usual
FL word), the passage of the book that was used, and a sample of the word pairs.
"""
import sys, json, os, collections
from multiprocessing import get_context
sys.path.insert(0, 'fl_shazam_20261110/code')
from rhythm import segments, hidden_lines, clean_book, TEXTS, K, HY, _OF

META = json.load(open('fl_shazam_20261110/fl_table.meta.json'))
N = len(META['urls'])
POSTS = None


def book_words(words, variant):
    w = words
    if variant in ('of', 'ofhy'):
        w = [x for x in w if x not in _OF]
    if variant in ('hy', 'ofhy'):
        o = []
        for x in w:
            o += [y for y in HY.split(x) if y] if '-' in x else [x]
        w = o
    return w


def norm(w):
    return w.lower().strip("'’‘-—–_*")


def check(bs, fs):
    """bs, fs: lists of (count, words). Returns aligned stretch pairs via shared K-windows."""
    bc = [n for n, _ in bs]; fc = [n for n, _ in fs]
    idx = collections.defaultdict(list)
    for i in range(len(bc) - K + 1):
        idx[tuple(bc[i:i + K])].append(i)
    pairs = set(); offs = collections.Counter()
    for j in range(len(fc) - K + 1):
        key = tuple(fc[j:j + K])
        if sum(key) < 5 * K or len(set(key)) < 5:
            continue
        for i in idx.get(key, ()):
            offs[i - j] += 1
            for t in range(K):
                pairs.add((i + t, j + t))
    return pairs, offs


def work(job):
    book, path, title, items = job
    raw = open(path, 'rb').read()
    try: text = raw.decode('utf-8')
    except UnicodeDecodeError: text = raw.decode('latin-1')
    return verify_text(book, title, text, items)


def verify_text(book, title, text, items):
    text = clean_book(text)
    cache = {}
    out = []
    for variant, pi in items:
        if variant not in cache:
            cache[variant] = segments(text, variant)
        bs = cache[variant]
        fs = segments('\n'.join(hidden_lines(POSTS[pi])), 'raw')
        pairs, offs = check(bs, fs)
        # one FL stretch may match several book places (repeated passages): keep, per FL stretch, the book
        # stretch on the most common offset
        byf = collections.defaultdict(list)
        for i, j in pairs:
            byf[j].append(i)
        wp = []; used_b = []
        for j, cand in byf.items():
            i = max(cand, key=lambda i: offs[i - j])
            bw = book_words(bs[i][1], variant); fw = fs[j][1]
            if len(bw) != len(fw):
                continue
            used_b.append(i)
            wp += [(norm(a), b.lower()) for a, b in zip(bw, fw)]
        m = collections.defaultdict(collections.Counter)
        for a, b in wp:
            if a:
                m[a][b] += 1
        rep = [(a, c) for a, c in m.items() if sum(c.values()) >= 2]
        tot = sum(sum(c.values()) for a, c in rep); agree = sum(c.most_common(1)[0][1] for a, c in rep)
        # chance level: the same pairs with the FL words shuffled within the post
        import random
        rnd = random.Random(pi)
        fl_words = [b for a, b in wp]; rnd.shuffle(fl_words)
        m2 = collections.defaultdict(collections.Counter)
        for (a, _), b in zip(wp, fl_words):
            if a:
                m2[a][b] += 1
        rep2 = [(a, c) for a, c in m2.items() if sum(c.values()) >= 2]
        tot2 = sum(sum(c.values()) for a, c in rep2); agree2 = sum(c.most_common(1)[0][1] for a, c in rep2)
        used_b.sort()
        top = sorted(((a, c.most_common(1)[0][0], sum(c.values())) for a, c in rep), key=lambda x: -x[2])[:25]
        first = ' '.join(bs[used_b[0]][1])[:160] if used_b else ''
        out.append({'book': book, 'title': title, 'variant': variant, 'post': pi, 'url': META['urls'][pi],
                    'fl_title': META['titles'][pi], 'date': META['dates'][pi], 'labels': META['labels'][pi],
                    'fl_stretches': len(fs), 'stretches_matched': len(used_b), 'word_pairs': len(wp),
                    'repeated_tokens': tot, 'consistency': round(agree / tot, 4) if tot else None,
                    'chance_consistency': round(agree2 / tot2, 4) if tot2 else None,
                    'book_range': [used_b[0], used_b[-1]] if used_b else None, 'book_first_words': first,
                    'offsets': offs.most_common(4), 'top_pairs': top})
    return out


def main():
    global POSTS
    hits, lst, outp = sys.argv[1:4]
    minhits = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4].isdigit() else 5
    procs = int(sys.argv[sys.argv.index('--procs') + 1]) if '--procs' in sys.argv else max(1, (os.cpu_count() or 4) - 2)
    paths = {}
    for l in open(lst, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        paths[f[0]] = (f[1], f[2] if len(f) > 2 else '')
    best = {}
    for l in open(hits, encoding='utf-8'):
        r = json.loads(l)
        if 'post' in r and r['post'] < N and r['hits'] >= minhits:
            k = (r['book'], r['post'])
            if k not in best or (r['hits'], r['diag']) > (best[k]['hits'], best[k]['diag']):
                best[k] = r
    jobs = collections.defaultdict(list)
    for (b, p), r in best.items():
        jobs[b].append((r['variant'], p))
    POSTS = [json.loads(l).get('text') or '' for l in open(TEXTS)]
    joblist = [(b, paths[b][0], paths[b][1], it) for b, it in jobs.items()]
    res = []
    with get_context('fork').Pool(procs) as pool:
        for out in pool.imap_unordered(work, joblist, chunksize=2):
            res += out
    res.sort(key=lambda r: (r['book'], r['date']))
    json.dump(res, open(outp, 'w'), ensure_ascii=False, indent=1)
    good = [r for r in res if r['consistency'] is not None and r['repeated_tokens'] >= 20]
    print(f'matches checked {len(res)} | with 20+ repeated word tokens {len(good)}')
    import statistics as st
    if good:
        print('consistency median', round(st.median(r['consistency'] for r in good), 3), '| chance median', round(st.median(r['chance_consistency'] for r in good if r['chance_consistency'] is not None), 3))
        print('matches with consistency >= 0.8:', sum(r['consistency'] >= 0.8 for r in good), '| below 0.5:', sum(r['consistency'] < 0.5 for r in good))


if __name__ == '__main__':
    main()
