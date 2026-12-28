# Erdős problem 1208, second note: distinct-distance subsets in R³ with exponent 2/9

F_d(n) is the largest m such that every set of n points in R^d contains m points with all pairwise distances distinct.

**Result (conditional on arXiv:2608.14454).** (1) If N points of R³ have at most N^{2/3}·deg γ points on any algebraic curve γ and at most N^{2/3} on any plane or sphere, then the number of quadruples with |pp'| = |qq'| is at most N^{10/3+o(1)}. (2) F_3(n) ≥ c·n^{2/9−ε} for every ε > 0 (before: 1/5 − ε in our first note, 2/11 − ε before it). (3) Slightly better exponents in R^d for every d ≥ 4, for example 8/51 for d = 4 and 1/8 for d = 5. The upper bound n^{1/d} is not changed. It is a partial result.

**The proof depends on an arXiv preprint.** Four theorems of J. Tidor, H.-H. H. Yu and D. Zakharov, *The Erdős distinct distances problem in R³* (arXiv:2608.14454), are used as black boxes, together with the geometry of their Section 3. They are quoted in `PROOF.md`. Their proofs were not checked.

* `PROOF.md`: statements, earlier work with links, complete proof by hand from the quoted theorems, limits.
* `code/check_exponents.py`: the main exponents with exact fractions; the recursion for d ≤ 600.
* `code/check_lemmas.py`: the elementary steps on small point sets, exact integers and fractions.
* `code/check_geometry.py`: the facts about rigid motions that the proof uses, exact fractions.
* `run_all.sh`: runs everything in about 5 seconds and exits with a non-zero status if a check fails.
* `NOTES.md`: sources, searches, doubts, attempts.

The programs are tests. The proof does not depend on them.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the programs and the text at the request of Daniel Seijo. No human mathematician has checked it.
