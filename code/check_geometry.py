"""Exact fractions. Tests of the facts about rigid motions that Sections 5.1 and 5.5 of
PROOF.md take from arXiv:2608.14454, in elementary terms (rotations as unit quaternions
up to sign = points of a projective 3-space). Exit status 1 on failure."""
from fractions import Fraction as F
import random, sys
from collections import Counter
random.seed(5)
bad = 0; count = Counter()
def ok(c, name):
    global bad
    count[name] += 1
    if not c: bad += 1; print("FAIL", name)
def R(k=5): return F(random.randint(-k, k), random.randint(1, 3))
def V():
    while True:
        v = (R(), R(), R())
        if any(v): return v
def Q():
    while True:
        q = (R(), R(), R(), R())
        if any(q): return q
def mul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return (a0*b0-a1*b1-a2*b2-a3*b3, a0*b1+a1*b0+a2*b3-a3*b2, a0*b2-a1*b3+a2*b0+a3*b1, a0*b3+a1*b2-a2*b1+a3*b0)
def conj(a): return (a[0], -a[1], -a[2], -a[3])
def nrm(a): return sum(x * x for x in a)
def rot(q, v):
    w = mul(mul(q, (F(0),) + tuple(v)), conj(q)); n = nrm(q)
    return tuple(x / n for x in w[1:])
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def add(a, b): return tuple(x + y for x, y in zip(a, b))
def sub(a, b): return tuple(x - y for x, y in zip(a, b))
def sc(c, a): return tuple(c * x for x in a)
def phi(p, q): return sc(F(1, 2), add(p, q)) + sc(F(1, 2), sub(p, q))
def nullspace(M, n):
    M = [list(r) for r in M]; piv = []; r = 0
    for c in range(n):
        k = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; M[r] = [x / M[r][c] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0: M[i] = [x - M[i][c] * y for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
    out = []
    for c in (c for c in range(n) if c not in piv):
        v = [F(0)] * n; v[c] = F(1)
        for i, pc in enumerate(piv): v[pc] = -M[i][c]
        out.append(tuple(v))
    return out
def line_rot(u, v):
    """quaternions g with g u = v g, i.e. rotations u -> v (|u| = |v|): a linear space"""
    E = [tuple(F(int(i == j)) for j in range(4)) for i in range(4)]
    cols = [sub(mul(e, (F(0),) + tuple(u)), mul((F(0),) + tuple(v), e)) for e in E]
    return nullspace([[cols[j][i] for j in range(4)] for i in range(4)], 4)
# orientation-reversing motion tau(x) = b - rot(g, x)
for _ in range(300):
    g, b, p, w = Q(), V(), V(), V()
    tau = lambda x: sub(b, rot(g, x))
    p1 = add(p, w); q, q1 = tau(p), tau(p1)
    # the line through phi(p,q), phi(p1,q1) is isotropic and lies in the graph of tau
    x, y = phi(p, q), phi(p1, q1); dlt = sub(y, x)
    ok(dot(dlt[:3], dlt[3:]) == 0, "graph of a motion: isotropic lines")
    s = R(); z = add(x, sc(s, dlt)); ps = add(z[:3], z[3:]); qs = sub(z[:3], z[3:])
    ok(tau(ps) == qs, "the whole line lies in the graph")
    # the identity |pp'|^2 - |qq'|^2 for arbitrary pairs
    a, c = V(), V(); e = sub(phi(a, c), x)
    ok(4 * dot(e[:3], e[3:]) == nrm(sub(a, p)) - nrm(sub(c, q)), "isotropic <=> equal distances")
    # 5.1: reversing motions with p -> q, p1 -> q1 form a projective line (2-dim space of quaternions)
    L = line_rot(w, sc(F(-1), sub(q1, q)))
    ok(len(L) == 2, "lambda^- is a line")
    ok(all(dot(n, g) == 0 for n in nullspace(L, 4)), "tau lies on lambda^-")
    # 5.1: the plane a^perp of F_x^-. A line lambda^- lies in it iff rho = rot(a,.) maps w to its image
    h = Q()
    img = rot(h, w)                                   # rho: x -> q + rot(h, x-p), orientation-preserving
    L2 = line_rot(w, sc(F(-1), img))
    ok(len(L2) == 2 and all(dot(v, h) == 0 for v in L2), "plane of F_x^- : the lines given by rho lie in it")
    h2 = Q()
    if rot(h2, w) != img:
        ok(not all(dot(v, h2) == 0 for v in L2), "plane of F_x^- : other lines do not")
    # 5.5: S = F_pq^+ n F_tau^+ : tau composed with reflections in planes through p. The preserving
    # motions with p -> q, p1 -> q1 are tau o (reflection in a plane that contains p and p1)
    n0 = V(); nn = sub(n0, sc(dot(n0, w) / dot(w, w), w))
    if any(nn):
        refl = lambda x: sub(x, sc(2 * dot(sub(x, p), nn) / dot(nn, nn), nn))
        rho = lambda x: tau(refl(x))
        ok(rho(p) == q and rho(p1) == q1, "lambda^+ is in the plane S")
        A = [sub(rho(add(p, e)), q) for e in ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1)))]
        det = sum(A[0][i] * (A[1][(i+1) % 3] * A[2][(i+2) % 3] - A[1][(i+2) % 3] * A[2][(i+1) % 3]) for i in range(3))
        ok(det == 1 and all(dot(A[i], A[j]) == (i == j) for i in range(3) for j in range(3)), "it is an orientation-preserving motion")
        t2 = add(p, V())
        in_plane = dot(sub(t2, p), nn) == 0
        ok((rho(t2) == tau(t2)) == in_plane, "agrees with tau exactly on the plane")
for k, v in sorted(count.items()): print("%6d  %s" % (v, k))
print("failures:", bad)
sys.exit(1 if bad else 0)
