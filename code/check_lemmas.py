"""Exact integer tests of the finite steps of PROOF.md on small point sets in Z^3.
No use of the assert statement; exit status 1 if a check fails."""
import itertools, math, random, sys
from collections import Counter, defaultdict
from fractions import Fraction as F
random.seed(1208)
bad = 0
count = Counter()
def ok(c, name):
    global bad
    count[name] += 1
    if not c:
        bad += 1
        print("FAIL", name)
def d2(a, b): return sum((x - y) ** 2 for x, y in zip(a, b))
def grid(a, b, c): return [(x, y, z) for x in range(a) for y in range(b) for z in range(c)]
def rnd(n, m):
    s = set()
    while len(s) < n: s.add(tuple(random.randrange(m) for _ in range(3)))
    return sorted(s)
def prim(v):
    g = 0
    for x in v: g = math.gcd(g, x)
    v = tuple(x // g for x in v)
    return v if next(x for x in v if x) > 0 else tuple(-x for x in v)
def linekey(x, y):
    """key of the line through x != y in Z^k: direction and moments"""
    d = prim(tuple(b - a for a, b in zip(x, y)))
    return d, tuple(x[i] * d[j] - x[j] * d[i] for i in range(len(x)) for j in range(i))

SETS = {"grid333": grid(3, 3, 3), "grid432": grid(4, 3, 2), "random24": rnd(24, 5), "random20": rnd(20, 9),
        "lines": [(i, 0, 0) for i in range(8)] + [(0, i, 3) for i in range(8)] + [(i, i, 7) for i in range(5)],
        "cylinder": [(x, y, z) for x, y in ((5, 0), (0, 5), (-5, 0), (0, -5), (3, 4), (4, 3)) for z in range(4)]}

for name, P in SETS.items():
    N = len(P)
    # isotropic lines, by pairs of pairs. 2*phi(p,q) = (p+q, p-q)
    lines = defaultdict(set)
    bydist = defaultdict(list)
    for p in P:
        for p1 in P:
            if p != p1: bydist[d2(p, p1)].append((p, p1))
    E = 0
    for r, L in bydist.items():
        E += len(L) ** 2
        for (p, p1) in L:
            for (q, q1) in L:
                x = tuple(a + b for a, b in zip(p, q)) + tuple(a - b for a, b in zip(p, q))
                y = tuple(a + b for a, b in zip(p1, q1)) + tuple(a - b for a, b in zip(p1, q1))
                lines[linekey(x, y)].update(((p, q), (p1, q1)))
    ok(E == sum(len(v) * (len(v) - 1) for v in lines.values()), "formula (3.1)")
    rich = {}
    for u, v in itertools.combinations(P, 2): rich.setdefault(linekey(u, v), set()).update((u, v))
    per = Counter()
    info = []
    for key, v in lines.items():
        ps = [x[0] for x in v]; qs = [x[1] for x in v]
        ok(len(set(ps)) == len(v) == len(set(qs)), "p and q are injective on an isotropic line")
        l, l1 = linekey(ps[0], ps[1]), linekey(qs[0], qs[1])
        ok(set(ps) <= rich[l] and set(qs) <= rich[l1], "matched points are collinear")
        per[l, l1] += len(v)
        info.append((len(v), v))
    ok(all(c <= 2 * len(rich[l]) * len(rich[l1]) for (l, l1), c in per.items()), "4.2, one pair of lines")
    for k in range(2, 9):
        S = sum(len(v) for v in rich.values() if len(v) >= k)
        ok(k * sum(1 for c, _ in info if c >= k) <= 2 * S * S, "4.2, all k-rich lines")
    # 5.3 (b): f = product of D planes, cells = sign vectors (finer than the classes of f)
    for D in (1, 2, 3, 5):
        planes = [tuple(random.randrange(-4, 5) for _ in range(3)) + (random.randrange(-6, 7),) for _ in range(D)]
        planes = [w if any(w[:3]) else (1, 1, 1, w[3]) for w in planes]
        def cell(p):
            s = tuple((a := w[0] * p[0] + w[1] * p[1] + w[2] * p[2] + w[3]) and (1 if a > 0 else -1) for w in planes)
            return None if 0 in s else s
        C = {p: cell(p) for p in P}
        for c, v in info:
            if c < 3: continue
            ps = [x[0] for x in v]; qs = [x[1] for x in v]
            def inside(pts):        # the whole line lies in one of the planes
                return any(all(w[0] * p[0] + w[1] * p[1] + w[2] * p[2] + w[3] == 0 for p in pts[:2]) for w in planes)
            if inside(ps) or inside(qs): continue
            cnt = Counter((C[p], C[q]) for p, q in v if C[p] is not None and C[q] is not None)
            ok(len(cnt) <= 2 * D + 1 and sum(cnt.values()) >= c - 2 * D, "5.3 (b), cells on a line")
    # (6.1)
    s = Counter()
    for (r, L) in bydist.items():
        for a, b in L: s[a, r] += 1
    S2 = sum(v * v for v in s.values())
    X3 = sum(v * (v - 1) // 2 for v in s.values())
    X4 = sum((len(L) // 2) * (len(L) // 2 - 1) // 2 for L in bydist.values()) - X3
    ok(2 * X3 <= S2 and 8 * X4 <= E and 8 * X4 <= N * S2, "(6.1)")

# Lemma 5 on small sets, with the exact size of the largest rainbow subset
def largest(P):
    best = 0
    def go(i, cur, used):
        nonlocal best
        best = max(best, len(cur))
        if len(cur) + len(P) - i <= best: return
        for j in range(i, len(P)):
            new = [d2(P[j], c) for c in cur]
            if len(set(new)) == len(new) and not used & set(new):
                go(j + 1, cur + [P[j]], used | set(new))
    go(0, [], set())
    return best
small = [grid(2, 2, 2), grid(3, 2, 2), grid(3, 3, 1), grid(3, 3, 2), grid(4, 2, 2)] + [rnd(k, m) for k in (9, 12, 14, 16) for m in (3, 4, 6) if k <= m ** 3]
for P in small:
    N = len(P); mx = largest(P); t = mx + 1
    by = Counter(d2(a, b) for a, b in itertools.combinations(P, 2))
    s = Counter()
    for a in P:
        for b in P:
            if a != b: s[a, d2(a, b)] += 1
    X3 = sum(v * (v - 1) // 2 for v in s.values()); X4 = sum(m * (m - 1) // 2 for m in by.values()) - X3
    for i in range(1, 21):
        q = F(i, 20)
        ok(q * N - q ** 3 * X3 - q ** 4 * X4 <= mx, "Lemma 5, expectation")
    if N >= 2 * t: ok(16 * t * t * X3 > N ** 3 or 32 * t ** 3 * X4 > N ** 4, "Lemma 5")

# 5.4: at most two centres at a given distance from three points
pts = grid(5, 5, 3)
for _ in range(1500):
    z = random.sample(pts, 3)
    c = Counter()
    for a in itertools.product(range(-3, 8), repeat=3):
        r = d2(a, z[0])
        if r == d2(a, z[1]) == d2(a, z[2]): c[r] += 1
    ok(not c or max(c.values()) <= 2, "5.4, two centres")
# Lemma 4: curves and the grid {1..m}^3 (parametrized rational curves of degree 1,2,3; conics)
for m in (4, 7, 10):
    G = set(itertools.product(range(1, m + 1), repeat=3))
    for _ in range(300):
        deg = random.choice((1, 2, 3))
        co = [[random.randrange(-3, 4) for _ in range(deg + 1)] for _ in range(3)]
        if all(not any(c[1:]) for c in co): continue
        C = {tuple(sum(c[i] * F(s, 2) ** i for i in range(deg + 1)) for c in co) for s in range(-60, 61)}
        ok(sum(1 for p in C if p in G) <= m * deg, "Lemma 4, grid and curves")
    for c in range(1, 2 * m * m + 1):
        ok(sum(1 for p in G if p[2] == 1 and (p[0] - 2) ** 2 + (p[1] - 1) ** 2 == c) <= 2 * m, "Lemma 4, grid and circles")
# 5.6: probability of exactly two survivors
u = 2
while u <= 512:
    q = F(1, u)
    for w in range(max(2, -(-3 * u // 4)), 2 * u):
        if u > 64 and w % 37 and w not in (max(2, -(-3 * u // 4)), 2 * u - 1): continue
        ok(F(w * (w - 1), 2) * q * q * (1 - q) ** (w - 2) >= F(9, 1024), "5.6, probability")
    u *= 2
# 5.4 / 5.3: elementary counting facts on w, h, u
for w in range(2, 400):
    u = 2 ** int(math.log2(w)); u = u if u <= w < 2 * u else u // 2
    ok(u <= w < 2 * u and w * w >= u * u, "dyadic class")
    for h in range(0, w + 1):
        if 4 * h >= w: ok(8 * h * (w - 1) >= w * w, "5.4, heavy case")
        else: ok(w - h >= 2 and 4 * (w - h) >= 3 * u, "5.4, light case")

print("numerical evidence only: energy of the grid m^3 divided by N^(10/3)")
for m in range(2, 13):
    cnt = Counter()
    f = Counter(abs(i - j) for i in range(m) for j in range(m))
    for (a, x), (b, y), (c, z) in itertools.product(f.items(), repeat=3): cnt[a * a + b * b + c * c] += x * y * z
    cnt.pop(0)
    print("  m =", m, " E/N^(10/3) = %.4f" % (sum(v * v for v in cnt.values()) / m ** 10))
for k, v in sorted(count.items()): print("%8d  %s" % (v, k))
print("failures:", bad)
sys.exit(1 if bad else 0)
