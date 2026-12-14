#!/usr/bin/env python3
"""Punctuation-rhythm search ("Shazam for FL").

A word-for-word cipher keeps the number of words between punctuation marks. Every text becomes a sequence
of gap counts; K consecutive counts are packed exactly into one 64-bit key (8 bits per count, capped at 255).
FL posts supply the query keys; candidate books are streamed past them.

Book-side variants cover the encoders seen so far:
  raw   one FL word per source word
  of    English "of" is fused into the neighbouring word (not counted)
  hy    hyphenated words are split (each inner hyphen adds a word)
  ofhy  both
"""
import re, json
import numpy as np

MARKS = '.,;:?!؟،؛。，'
TOK = re.compile(r"[.,;:?!؟،؛。，]|[^\s.,;:?!؟،؛。，]+")
STRIP = re.compile(r'[¿¡«»"“”\(\)\[\]]')
HY = re.compile(r'(?<=\w)-(?=\w)')
K = 8
MINSUM = 5 * K          # query shingles must cover at least this many words
MINDISTINCT = 5         # and contain at least this many different counts
VARIANTS = ('raw', 'of', 'hy', 'ofhy')
_W = (np.uint64(1) << (np.arange(K, dtype=np.uint64) * np.uint64(8)))
_OF = {'of', 'Of', 'OF'}


def gaps(text, variants=True):
    """dict variant -> int array of words between punctuation marks (text after the last mark is ignored)."""
    toks = TOK.findall(STRIP.sub(' ', text))
    n = len(toks)
    if n == 0:
        return {}
    isp = np.fromiter((len(x) == 1 and x in MARKS for x in toks), bool, n)
    marks = np.flatnonzero(isp)
    if len(marks) == 0:
        return {}
    cw = np.cumsum(~isp)
    raw = np.diff(np.concatenate(([0], cw[marks])))
    out = {'raw': raw[raw > 0]}
    if not variants:
        return out
    of = np.fromiter((x in _OF for x in toks), np.int64, n)
    hy = np.fromiter((len(HY.findall(x)) if '-' in x else 0 for x in toks), np.int64, n)
    cof = np.diff(np.concatenate(([0], np.cumsum(of)[marks])))
    chy = np.diff(np.concatenate(([0], np.cumsum(hy)[marks])))
    for name, g in (('of', raw - cof), ('hy', raw + chy), ('ofhy', raw - cof + chy)):
        out[name] = g[g > 0]
    return out


def pack(g):
    """keys for every window of K counts, plus the window sums."""
    if len(g) < K:
        return np.zeros(0, np.uint64), np.zeros(0, np.int64)
    sw = np.lib.stride_tricks.sliding_window_view(np.minimum(g, 255).astype(np.uint64), K)
    return (sw * _W).sum(axis=1, dtype=np.uint64), sw.sum(axis=1).astype(np.int64)


def query_keys(g):
    """keys of the windows that pass the query constraints, with their positions."""
    if len(g) < K:
        return np.zeros(0, np.uint64), np.zeros(0, np.int64)
    c = np.minimum(g, 255).astype(np.uint64)
    sw = np.lib.stride_tricks.sliding_window_view(c, K)
    s = np.sort(sw, axis=1)
    distinct = (s[:, 1:] != s[:, :-1]).sum(axis=1) + 1
    ok = (sw.sum(axis=1) >= MINSUM) & (distinct >= MINDISTINCT)
    h = (sw * _W).sum(axis=1, dtype=np.uint64)
    pos = np.flatnonzero(ok)
    return h[pos], pos


PG_START = re.compile(r'\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG[^\n]*\n', re.I)
PG_END = re.compile(r'\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG', re.I)


def clean_book(t):
    m = PG_START.search(t)
    if m:
        t = t[m.end():]
    m = PG_END.search(t)
    if m:
        t = t[:m.start()]
    return re.sub(r'-\n', '', t)


class Table:
    """FL query table: sorted unique keys -> (post, position) entries. Posts >= n_posts are decoys
    (the same post read back to front)."""

    def __init__(self, path):
        z = np.load(path)
        self.u, self.start, self.count = z['u'], z['start'], z['count']
        self.post, self.pos = z['post'], z['pos']
        self.meta = json.load(open(path.replace('.npz', '.meta.json')))
        self.n_posts = len(self.meta['urls'])

    def lookup(self, h):
        """for book keys h: arrays (book_pos, post, fl_pos) of all matches."""
        if len(h) == 0 or len(self.u) == 0:
            z = np.zeros(0, np.int64)
            return z, z, z
        i = np.searchsorted(self.u, h)
        i[i >= len(self.u)] = len(self.u) - 1
        hit = np.flatnonzero(self.u[i] == h)
        if len(hit) == 0:
            z = np.zeros(0, np.int64)
            return z, z, z
        ui = i[hit]
        cnt = self.count[ui]
        bpos = np.repeat(hit, cnt)
        base = np.repeat(self.start[ui], cnt)
        off = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        e = base + off
        return bpos, self.post[e].astype(np.int64), self.pos[e].astype(np.int64)


# ---------- FL side helpers ----------
TEXTS = 'texts.jsonl'
ENG = 'fl_cassini_20261109/english_freq.json'
_WORD = re.compile(r"[A-Za-z']+")
_common = None


def is_english(line):
    global _common
    if _common is None:
        _common = {w for w, c in json.load(open(ENG)).items() if c >= 200 and len(w) >= 2}
    w = [x.lower() for x in _WORD.findall(line) if len(x) >= 2]
    return len(w) >= 6 and sum(x in _common for x in w) / len(w) >= 0.5


def hidden_lines(text):
    """the invented-language lines of a post: no reference lines, no English lines."""
    out = []
    for l in text.split('\n'):
        s = l.strip()
        if not s or 'forgottenlanguages' in s or re.match(r'^\W{0,3}FL[- ]?\d{6}', s):
            continue
        if is_english(s):
            continue
        out.append(s)
    return out


def segments(text, variant='raw'):
    """list of (count under the variant, words) for every counted stretch between punctuation marks."""
    toks = TOK.findall(STRIP.sub(' ', text))
    out, cur = [], []
    for x in toks:
        if len(x) == 1 and x in MARKS:
            if cur:
                n = len(cur)
                if variant in ('of', 'ofhy'):
                    n -= sum(1 for w in cur if w in _OF)
                if variant in ('hy', 'ofhy'):
                    n += sum(len(HY.findall(w)) for w in cur if '-' in w)
                if n > 0:
                    out.append((n, cur))
            cur = []
        else:
            cur.append(x)
    return out
