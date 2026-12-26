"""Φτιάχνει το base.json (δρόμοι, οικισμοί, κορυφές) από το osm_base.json.gz. Εκτέλεση: python3 map_base.py osm_base.json.gz"""
import gzip, json, math, sys, collections, pathlib
KX = math.cos(math.radians(38.3)) * 1000
xy = lambda la, lo: (round((lo - 19.25) * KX * 10), round((41.9 - la) * 10000))   # μονάδα: ένα δέκατο του χιλιοστού της μοίρας
d = json.load(gzip.open(sys.argv[1], 'rt', encoding='utf-8'))

def chain(ways):
    """Ενώνει τα κομμάτια κάθε δρόμου που ακουμπούν, για μικρότερο αρχείο"""
    ways = {i: [xy(*w[j:j + 2]) for j in range(0, len(w), 2)] for i, w in enumerate(ways)}
    ends = collections.defaultdict(set)
    for i, w in ways.items():
        ends[w[0]].add(i); ends[w[-1]].add(i)
    out = []
    while ways:
        i, w = ways.popitem()
        ends[w[0]].discard(i); ends[w[-1]].discard(i)
        for _ in 0, 1:
            while len(w) < 400:
                j = next(iter(ends[w[-1]]), None)
                if j is None: break
                v = ways.pop(j); ends[v[0]].discard(j); ends[v[-1]].discard(j)
                w = w + (v if v[0] == w[-1] else v[::-1])[1:]
            w = w[::-1]
        w = [p for k, p in enumerate(w) if not k or p != w[k - 1]]
        if len(w) > 1: out.append(w)
    return out

def delta(w):
    r, a, b = [], 0, 0
    for x, y in w:
        r += [x - a, y - b]; a, b = x, y
    return r

R = [[delta(w) for w in chain(d['roads'][a] + d['roads'].get(b, []))] for a, b in (('motorway', 'trunk'), ('primary', ''), ('secondary', ''))]
num = lambda s: int(''.join(c for c in str(s) if c.isdigit()) or 0)
RANK = {'city': 0, 'island': 1, 'town': 2, 'village': 3, 'islet': 4}
P = sorted((RANK[t], -num(n), *xy(la, lo), name) for la, lo, t, name, n in d['places'])
K = []
for la, lo, name, e in d['peaks']:
    try: h = float(str(e).replace(',', '.').split()[0])
    except (ValueError, IndexError): continue
    if 900 <= h < 2918.9: K.append((-h, *xy(la, lo), f'{name} {h:.0f} μ.'))
P = [[p[0], *p[2:]] for p in P] + [[5, *k[1:]] for k in sorted(K)]
out = pathlib.Path(__file__).resolve().parent / 'base.json'
out.write_text(json.dumps({'r': R, 'p': P}, ensure_ascii=False, separators=(',', ':')))
print([len(r) for r in R], len(P), out.stat().st_size)
