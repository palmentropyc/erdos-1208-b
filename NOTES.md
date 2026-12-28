# Notes, problem 1208, second note

State: reviewed (28 December 2026). Conditional on arXiv:2608.14454.

## Sources opened
- arXiv:2608.14454v1 (Tidor, Yu, Zakharov): source and PDF. Read: introduction, outline, large parts of Sections 3 and 8, the statements of Theorems 6.1, 7.1, 7.10, 10.1, 11.1, 11.2, 13.10, the proof of Theorem 13.1 (model for Lemma 4), the remark after Conjecture 7.13. Not checked: the proofs of 7.1, 7.10, 10.1, 13.10. The theorem numbers were read in the PDF of version 1.
- OpenAI, The higher-dimensional Erdős distinct-distances conjecture (GitHub openai/math, 23 September 2026): introduction, Section 2, start of Section 7 (Theorem 7.1, very rich motions).
- arXiv:1011.4105 (Guth, Katz): Theorem 4.1. arXiv:1411.6868 Theorem 2.5, arXiv:1211.1776, arXiv:1401.6734: as in the first note.
- Zenodo 25436226 (Kandipati, 20 December 2026), "A polynomial bound for distinct-distance subsets in high dimension": read the description on DataCite. It is about problem 1088 (fixed size of the subset, dimension to infinity), not about F_d(n) for fixed d.
- arXiv:2611.32669 (Barnwal, Chen, and others), distances for k-degenerate graphs: abstract and a text search for "energy"; it has pinned energies, no bound for the energy of all pairs in R³ and no bound for F_d.

## Searches (28 December 2026)
- Local registers: ghprior.sh 1208 'distance energy'; status.py 1208 (open, claims of June and July 2026, both known); mm.py 1208 (open for partials).
- arXiv API: "distance energy"; "distinct distances" with "three dimensions", with "rigid motions", and alone since September 2026; "distance quadruples"; Tidor + distances; "distance energy" in math.CO; "rigid motions" + incidence; rainbow + distances; Sidon + distances.
- DataCite (includes Zenodo): 'distance energy three dimensions', 'distance quadruples rigid motions R^3', 'number of rich partial symmetries point set', 'distinct distances subset three-dimensional Guth-Katz energy', 'distinct distance subset', "Erdős problem 1208", titles with "distinct distances".
- Web: energy N^{10/3} in R³ and follow-ups of 2608.14454; subset with n^{2/9}; follow-ups of the OpenAI preprint with n^{4-2/d}.
- OpenAlex answered HTTP 429; not searched.
Nothing found with an exponent of 1/5 or better for F_3, or with Theorem 1.

## Doubts, for a referee
1. Lemma 4 is the central step. Theorem 7.1 is applied to a set of n = N/κ^{3/2} points (the points of two cells without the heavy curves, and grid points as padding), and Theorem 10.1 to the whole set P. Both allow any subset H. Theorem 10.1 needs total degree O(N^{2/3}) of the ruled surfaces in each flat; here it is O(N^{2/3}/κ).
2. Lines λ captured by an orientation-reversing motion that preserves more than C·N^{2/3}·log N points of P are removed before the partition (5.2). In Lemma 4 the motions of the planes S are therefore poor for P, not only for H.
3. Lemma 3 uses Theorem 13.10 to count the lines through a point x, in the sum over x. OpenAI's Theorem 7.1 is stronger and could replace it.
4. The case d = 3 of the isosceles triples needs only N ≥ t^{4+ε}, so there is room.

## Attempts that gave less
- Theorem 13.10 on random subsets and deletion of the pairs on lines with more than C·t^{1/2} points: 4/19. This was the sketch in the first note.
- The same with the unit distance bound N^{3/2} for each distance: 3/14. Variants: 5/23, 47/212, 155/699.
- Theorem 13.10 inside the cells of a partition: loses a factor κ when a cell has a plane or curve with many points. Using Theorems 7.1 and 10.1 separately, at two scales, removes this loss.
- OpenAI's preprint for d ≥ 4: the argument is by contradiction from few distances, and the "sparse cones" theorem is stated only in that situation. No bound for the energy of a general set was found in it.

## Review before publication (28 December 2026)
A separate instance of the same model rederived the proof (given the quoted theorems), compared every quoted statement with the source of arXiv:2608.14454v1 and computed exact energies of about 18 families of sets with up to about 7400 points. Verdict: correct, given the quoted theorems; no equal or better exponent and no statement of Theorem 1 found. Its changes were applied: the dependence on the preprint is stated first and for all three theorems, credit for the scheme of Lemma 4 and for the treatment of curves and spheres, the remark on even d >= 10, and the exact description of what the programs test. It changed the programs in 13 places: 11 changes were detected. The two that were not concern the constants in (6.1) and in Lemma 5, which the programs do not test sharply.
arXiv:2606.05841 (Clemen, Fuehrer, Roche-Newton) improves the case d = 2 by removing a logarithm; this changes no exponent here.
