"""Exact fractions. Part 1: the main powers in Sections 4-7 of PROOF.md
(not the terms with L_x in 5.1).
kappa = N^a, u = N^b, K = N^k. All inequalities are linear in (a,b,k), so it is
enough to test the vertices of the ranges; a fine grid is tested as well.
Part 2: the recursion of Section 8 for d <= 600. Exit status 1 on failure."""
from fractions import Fraction as F
import sys
bad = 0
def ok(c, name):
    global bad
    if not c:
        bad += 1
        print("FAIL", name)
G = F(10, 3); A = F(2, 3)
def grid(lo, hi, m=60):
    return [lo + (hi - lo) * F(i, m) for i in range(m + 1)]

# 4.3 large richness: kappa^2 X <= kappa S^2, S = N^2/k^3 + N A/k^2 + N
for a in grid(F(2, 15), A):
    S = max(2 - 3 * a, 1 + A - 2 * a, F(1))
    ok(a + 2 * S <= G, ("4.3", a))
# control: the threshold 2/15 is necessary for this argument
a = F(2, 15) - F(1, 1000)
ok(a + 2 * max(2 - 3 * a, 1 + A - 2 * a, F(1)) > G, "control 4.3")

for a in grid(F(0), F(2, 15)):
    ok(max(2 - 3 * a, 1 + A - 2 * a, F(1)) == 2 - 3 * a, ("S_kappa", a))
    # 5.2 captured lines, K = N^k with 2/3 <= k <= 1
    for k in grid(A, F(1), 12):
        ok(max(-2 * a, A - k - a, a - k) <= 0, ("5.2", a, k))
    # 5.3 (a) lines in Z(f)
    SZ = max(F(4, 3) - a, a + 1)
    for part in (a + 2 * A - 2 * a, a + A, 2 * a + A, a + 1):
        ok(part <= SZ, ("5.3 parts", a, part))
    ok(-a + SZ + 2 - 3 * a <= G - 2 * a, ("5.3 a", a))
    # 5.4 heavy curves: M = N/k^3, B = N^(2/3)/k, n = N/k^(3/2)
    M = 1 - 3 * a; B = A - a; n = 1 - F(3, 2) * a
    ok(n == F(3, 2) * B and M <= n, ("n", a))
    ok(2 * (M + 1) - B == G - 5 * a, ("5.4 i", a))
    ok(1 + M + 1 == 3 - 3 * a, ("5.4 ii", a))
    for b in grid(F(0), a, 12):          # 2 <= u <= 2 kappa
        ok(max(G - 5 * a, 3 - 3 * a) - 2 * b <= G - a - b, ("5.4 heavy", a, b))
        # 5.5 + 5.6
        lemma4 = A + B
        for t in (n, 2 * B, A + B):       # lines at infinity, exceptional, planes and ruled
            ok(t <= lemma4, ("Lemma 4", a))
        ok(lemma4 + 2 - b == G - a - b, ("5.6", a, b))
        # 5.3 (b): |R_u| <= (u/kappa) Y(u)
        ok(b - a + (G - a - b) == G - 2 * a, ("5.3 b", a, b))
# 5.1 Lemma 3
for k in grid(A, F(1)):
    ok(1 - 2 * k <= 0, ("5.1 planar term", k))
    ok(1 + (G - 2 * k) - F(3, 2) * k <= G - 2 * k, ("5.1 b", k))
# control: with Theorem 7.10 for all pairs the bound would not be enough
ok(max(3 - F(3, 2) * k - (G - 2 * k) for k in grid(A, F(1))) > 0, "control 5.1")

# Section 7. N = t^x. Lemma 6 with d=3, s=2, theta = t^2, T = U = t^3
d, s = 3, 2
kap = F(d * s - 2 * d + 1, d - 1)
ok((2 + 3 + 3) / F(2) == 4, "isosceles ii")
ok(((1 + kap) * 2 + 3) / (3 - s + kap) == 4, "isosceles iii")
ok(F(3) / A == F(9, 2) and F(9, 2) > 4, "9/2")
# value of the direct route (Section 2): N^(10/3) t^(1/6) <= N^4/t^3
ok(1 / ((3 + F(1, 6)) / A) == F(4, 19), "4/19")

# Section 8
def a_(b, d): return 3 + F(d - 1, d) * b
def b_(b, d): return (6 * d + (d - 1) * b) / F(d + 1)
for d in range(3, 601):                    # raw exponents from Lemma 6, theta = t^3
    for s in ((2,) if d == 3 else (2, 3)):
        kap = F(d * s - 2 * d + 1, d - 1); x = F(10, 7)
        ok(((1 + kap) * 3 + x) / (3 - s + kap) == (a_ if s == 2 else b_)(x, d), ("raw", d, s))
        lam = F(d * s - 1, d - 1)
        ok(lam == kap + 2 and 1 - F(d * (s - 1), d * s - 1) == 1 / lam, ("lambda", d, s))
def sig(j):
    return F(3 * (j + 1), 2) - (F(9, 2 * (j + 1)) if j % 2 == 0 else F(9 * (j - 1), 2 * j * j))
first = {2: F(3), 3: F(5)}                 # recursion of the first note
for d in range(4, 601):
    first[d] = min(a_(first[d - 1], d), b_(first[d - 2], d))
beta = {3: F(9, 2)}
for d in range(3, 601):
    ok(sig(d) == first[d] and sig(2) == 3, ("closed form of the first note", d))
    if d % 2 == 0:
        ok(b_(sig(d - 2), d) == sig(d) and (3 + sig(d - 2) + sig(d - 1)) / 2 <= sig(d), ("8.1 even", d))
    else:
        ok(a_(sig(d - 1), d) == sig(d) and (3 + 2 * sig(d - 1)) / 2 <= sig(d), ("8.1 odd", d))
    if d == 3:
        continue
    if d % 2:
        beta[d] = F(3 * (d - 1) * (d + 3), 2 * (d + 1))
        ok(b_(beta[d - 2], d) == beta[d] and (3 + beta[d - 2] + sig(d - 1)) / 2 <= beta[d], ("8.2 odd", d))
    else:
        x = a_(beta[d - 1], d); y = (3 + beta[d - 1] + sig(d - 1)) / 2
        beta[d] = max(x, y)
        ok((x >= y) == (d <= 6), ("which one", d))
        ok(x == F(3 * (d + 1), 2) - F(6 * (d - 1), d * d), ("x", d))
        ok(y == F(3 * (d + 1), 2) - F(3, d) - F(9 * (d - 2), 4 * (d - 1) ** 2), ("y", d))
    ok(F(3 * d, 2) <= beta[d] < sig(d), ("better, and not below the limit", d))
def tr(q): return "0." + str(int(q * 10000)).zfill(4)
for d in range(3, 9):
    print(d, beta[d], tr(1 / beta[d]), "first note", sig(d), tr(1 / sig(d)), "1/d", tr(F(1, d)), "2/(3d)", tr(F(2, 3 * d)))
print("failures:", bad)
sys.exit(1 if bad else 0)
