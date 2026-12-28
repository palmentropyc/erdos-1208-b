**Statement.** Problem 1208 asks for the order of F_d(n), the largest m such that every set of n points in R^d contains m points with all pairwise distances distinct. This is a partial result, conditional on an arXiv preprint (2608.14454) whose proofs we have not checked: a better lower bound for d ≥ 3, mainly for d = 3.

**Known.** F_d(n) = O_d(n^{1/d}) from the grid. For d = 3 the lower bounds were n^{1/6} (Conlon, Fox, Gasarch, Harris, Ulrich, Zbarsky, arXiv:1401.6734), n^{2/11−ε} (QuiqueAlfa, December 2026) and n^{1/5−ε} (our first note, 28 December 2026). The first note also mentions, without proof, that Theorem 13.10 of Tidor, Yu and Zakharov (arXiv:2608.14454, below [TYZ]) should give 4/19.

**Result.** For P ⊂ R³ let E(P) be the number of (p,p',q,q') ∈ P⁴ with p ≠ p' and |pp'| = |qq'|.

> **Theorem 1.** Let P ⊂ R³ have N points, with at most N^{2/3}·deg γ of them on any algebraic curve γ ⊂ C³ and at most N^{2/3} on any plane or sphere. Then E(P) ≤ N^{10/3+o(1)}.

> **Theorem 2.** For every ε > 0 there is c > 0 with F_3(n) ≥ c·n^{2/9−ε} for all n ≥ 1.

> **Theorem 3.** In R^d, d ≥ 4, F_d(n) ≥ c·n^{1/β_d−ε} with β_4 = 51/8, β_5 = 8, β_6 = 29/3, β_d = 3(d−1)(d+3)/(2(d+1)) for odd d, and an explicit value for even d (in `PROOF.md`). For d = 4: 8/51 = 0.1568 in place of 5/33 = 0.1515. For d = 5: 1/8 in place of 25/207.

**Dependence.** Theorems 7.1, 7.10, 10.1 and 13.10 of [TYZ], together with the geometry of their Section 3, are used as black boxes. They are quoted in `PROOF.md`. We have not checked their proofs.

The exponent 10/3 is best possible (grid). The deletion method cannot give more than 2/(3d), so for d = 3 it is now at its limit, up to ε.

**Method.** A coincidence |pp'| = |qq'| is a pair of points on an "isotropic" line in R⁶ = {(p,q)}. Such a line λ is an isometry between two lines of R³, and its richness is the number of p ∈ P that it sends to a point of P. [TYZ] bound the number of lines of bounded richness by N^{10/3+o(1)}. For E(P) one needs the bound N^{10/3+o(1)}/κ² for the lines of richness about κ.
1. *κ ≥ N^{2/15}*: the Guth–Katz bound for rich lines in R³ is enough.
2. *Lines captured by a motion that preserves at least C·N^{2/3}·log N points.* From Theorems 13.10 and 7.10, Beck's theorem and the Guth–Katz incidence bound, there are at most N^{10/3+o(1)}/K² orientation-reversing motions that preserve about K points. (A stronger bound of this kind is Theorem 7.1 of OpenAI's preprint on distinct distances in R^d, September 2026.)
3. *The other lines.* Cut R³ with a polynomial of degree about κ/16. Cells have O(N/κ³) points, and a line λ meets at most κ/4 pairs of cells (lines inside the zero set are counted separately), so most of its richness is inside pairs of cells. After removing curves with many points in a cell, apply Theorem 7.1 at the scale of the cell, to random subsets Q₁, Q₂ of two cells. This produces surfaces of small total degree. Then use Theorem 10.1 and the bound for planes at the scale of the whole set P. The gain is a factor κ, exactly what is needed.
4. *Deletion.* If P has no t points with distinct distances, then planes and spheres contain at most t^{3+o(1)} points of P (Charalambides, d = 2) and curves at most 16·t³·deg γ. So Theorem 1 applies if N ≥ t^{9/2+ε}, and there are fewer than N⁴/(32t³) coincidences between disjoint pairs. The isosceles triangles are bounded with an incidence theorem of Lund, Sheffer and de Zeeuw (arXiv:1411.6868), for N ≥ t^{4+ε}. A random subset with 2t expected points then gives a contradiction.
5. For d ≥ 4, put 9/2 into the induction of the first note. On spheres nothing changes.

**How to check.** `PROOF.md` has the complete proof by hand, given the quoted theorems. The points to look at are Lemma 4 (two scales; the hypotheses of Theorems 7.1 and 10.1), Lemma 3, and the count of cells in 5.3. `sh run_all.sh` takes about 5 seconds (Python 3, no packages): exact fractions for the main exponents on the whole range of κ and for the recursion up to d = 600, and exact tests of the elementary steps on small sets. The programs are tests; the proof does not use them.

**What is not ours.** The theorems of [TYZ], their description of rigid motions and the scheme of the proof of the central Lemma 4 (their Theorem 13.1); the incidence theorem of Lund, Sheffer and de Zeeuw, which uses Fox, Pach, Sheffer, Suk and Zahl; polynomial partitioning and the incidence bounds (Guth–Katz, Szemerédi–Trotter, Beck); the deletion method (Lefmann–Thiele, Charalambides); the case d = 2 (Charalambides). New, as far as we know: the bound for all richnesses (step 3), hence Theorem 1, and its use for F_d.

**Status.** Partial result, conditional on the correctness of [TYZ]. The upper bound n^{1/d} is not changed. We searched arXiv, GitHub, DataCite (with Zenodo) and the web on 28 December 2026 and found no equal or better exponent for F_d and no statement of Theorem 1. Claude Opus 5.6 (in Claude Code) wrote the proof, the programs and this text at the request of Daniel Seijo. No human mathematician has checked it.
