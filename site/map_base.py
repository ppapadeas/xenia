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
RANK = {'city': 0, 'island': 1, 'town': 2, 'village': 3}
# Το OpenStreetMap έχει τα νησιά ως περιγράμματα, γι' αυτό τα μεγάλα μπαίνουν εδώ με το χέρι
ISL = '''Κέρκυρα 39.62 19.80|Παξοί 39.20 20.18|Λευκάδα 38.71 20.64|Ιθάκη 38.40 20.68|Κεφαλονιά 38.23 20.57|Ζάκυνθος 37.79 20.78|Κύθηρα 36.25 22.98|Αντικύθηρα 35.87 23.30|Σαλαμίνα 37.93 23.48|Αίγινα 37.73 23.49|Πόρος 37.52 23.48|Ύδρα 37.33 23.47|Σπέτσες 37.26 23.13|Εύβοια 38.60 23.85|Σκύρος 38.86 24.55|Σκιάθος 39.17 23.46|Σκόπελος 39.13 23.69|Αλόννησος 39.21 23.90|Θάσος 40.68 24.66|Σαμοθράκη 40.45 25.60|Λήμνος 39.90 25.20|Άγιος Ευστράτιος 39.52 25.00|Λέσβος 39.20 26.25|Χίος 38.40 26.03|Ψαρά 38.57 25.58|Σάμος 37.75 26.83|Ικαρία 37.59 26.17|Φούρνοι 37.58 26.49|Άνδρος 37.85 24.86|Τήνος 37.60 25.13|Μύκονος 37.45 25.38|Σύρος 37.43 24.92|Κέα 37.62 24.33|Κύθνος 37.39 24.43|Σέριφος 37.16 24.49|Σίφνος 36.97 24.70|Κίμωλος 36.81 24.56|Μήλος 36.69 24.43|Πάρος 37.06 25.19|Νάξος 37.05 25.50|Αμοργός 36.85 25.90|Ίος 36.72 25.33|Φολέγανδρος 36.62 24.91|Σίκινος 36.68 25.12|Σαντορίνη 36.40 25.44|Ανάφη 36.36 25.78|Πάτμος 37.32 26.55|Λειψοί 37.30 26.76|Λέρος 37.15 26.85|Κάλυμνος 37.00 26.98|Κως 36.80 27.10|Αστυπάλαια 36.56 26.35|Νίσυρος 36.59 27.16|Τήλος 36.44 27.37|Σύμη 36.60 27.84|Χάλκη 36.23 27.56|Ρόδος 36.17 27.95|Κάρπαθος 35.60 27.14|Κάσος 35.39 26.92|Καστελλόριζο 36.145 29.59|Κρήτη 35.22 24.85|Γαύδος 34.84 24.08'''
d['places'] = [p for p in d['places'] if p[2] not in ('island', 'islet')] + [[float(a), float(b), 'island', n, str(999 - i)] for i, (n, a, b) in enumerate(s.rsplit(' ', 2) for s in ISL.split('|'))]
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
