# Erdős problem 1208, second note: the exponent 2/9 in dimension 3

A finite set of points is called *rainbow* here if all its pairwise distances are distinct. F_d(n) is the largest m such that every set of n points in R^d contains a rainbow subset of m points. Problem 1208 asks for the order of F_d(n) for fixed d.

## 1. Statement

For a finite set P ⊂ R³ let

E(P) = #{(p,p',q,q') ∈ P⁴ : p ≠ p', |pp'| = |qq'|}

be its distance energy.

All theorems below are conditional on the preprint arXiv:2608.14454, whose proofs we have not checked (see "What the proof depends on").

**Theorem 1 (energy).** There is a function η(N) = O(√(log log N / log N)) with the following property. Let P ⊂ R³ be a set of N ≥ 3 points such that

(H) |P∩γ| ≤ N^{2/3} deg γ for every curve γ ⊂ C³, |P∩Π| ≤ N^{2/3} for every plane Π ⊂ R³, and |P∩S| ≤ N^{2/3} for every sphere S ⊂ R³.

Then E(P) ≤ N^{10/3+η(N)}.

**Theorem 2.** For every ε > 0 there is c > 0 such that F_3(n) ≥ c·n^{2/9−ε} for all n ≥ 1.

**Theorem 3.** For d ≥ 4 put β_3 = 9/2 and

* β_d = 3(d−1)(d+3)/(2(d+1)) for odd d,
* β_d = max{ 3 + ((d−1)/d)·β_{d−1} , (3 + β_{d−1} + σ_{d−1})/2 } for even d, where σ_j = 3(j+1)/2 − 9(j−1)/(2j²) for odd j.

For every d ≥ 4 and ε > 0 there is c > 0 with F_d(n) ≥ c·n^{1/β_d − ε} for all n ≥ 1.

| d | β_d | 1/β_d | first note | upper bound 1/d | limit 2/(3d) of the method |
|---|---|---|---|---|---|
| 3 | 9/2 | 0.2222 | 0.2000 | 0.3333 | 0.2222 |
| 4 | 51/8 | 0.1568 | 0.1515 | 0.2500 | 0.1666 |
| 5 | 8 | 0.1250 | 0.1207 | 0.2000 | 0.1333 |
| 6 | 29/3 | 0.1034 | 0.1014 | 0.1666 | 0.1111 |
| 7 | 45/4 | 0.0888 | 0.0873 | 0.1428 | 0.0952 |
| 8 | 5037/392 | 0.0778 | 0.0769 | 0.1250 | 0.0833 |

(Decimals are truncated.)

**What the proof depends on.** Theorems 1, 2 and 3 use, as black boxes, several theorems of J. Tidor, H.-H. H. Yu and D. Zakharov, *The Erdős distinct distances problem in R³*, arXiv:2608.14454v1 ([TYZ]). This is an arXiv preprint of August 2026. We have not checked its proofs. The statements that we use are quoted in Section 3.

**Sharpness.** The cubic grid with N points has O(N^{2/3}) distances, so by Cauchy–Schwarz its energy is at least cN^{10/3}. So the exponent 10/3 cannot be lowered. For the same reason the deletion method of Section 6 cannot give more than 2/(3d) in dimension d. In dimension 3 this limit is reached, up to ε. (The grid satisfies (H) for large N: with N = m³, planes have at most m² of its points, curves at most m·deg γ, and spheres O(m^{5/3}).)

## 2. What was known

* F_d(n) = O_d(n^{1/d}) from the grid.
* First note (ours, 28 December 2026): F_3(n) ≥ c·n^{1/5−ε}, F_4(n) ≥ c·n^{5/33−ε}, and a recursion for d ≥ 5, from published theorems only, also for points on spheres. It mentions a sketch, without proof, that would give 4/19 for d = 3 from Theorem 13.10 of [TYZ]. Before it: 2/(6d−7) − ε (QuiqueAlfa, December 2026), 1/(3d−3) (Conlon, Fox, Gasarch, Harris, Ulrich, Zbarsky), 1/(3d−2) (Thiele).
* [TYZ], Theorem 13.10: under (H), the number of isotropic lines of *bounded* richness (at least 2 and at most about log^{4/3} N points, see Section 3) is at most N^{10/3+o(1)}. With Beck's theorem this gives N^{2/3−o(1)} distinct distances. The number of distances does not need the lines with more points, and [TYZ] does not count them. In the introduction the bound N^{10/3+o(1)} for the energy is mentioned as a possible strategy for the distances, and an obstacle to it is described: one rigid motion can preserve N points.
* What follows from Theorem 13.10 directly. If one applies it to a random subset of density κ^{−1/2}, one gets at most N^{10/3+o(1)}κ^{−5/3} isotropic lines with about κ points, hence N^{10/3+o(1)}κ^{1/3} coincidences on them. Pairs of points on lines with more than C·t^{1/2} points can be deleted. This gives 4/19 = 0.2105 for F_3. We claim here only what goes beyond this.
* Very rich motions. OpenAI, *The higher-dimensional Erdős distinct-distances conjecture* (preprint, 23 September 2026, [OAI]), Theorem 7.1: if P ⊂ R³ has N points and 1 plus the number of its distances is at most N^{2/3}, then Σ k_g² ≤ K·N^{10/3} over the rigid motions g with k_g = |P∩g^{−1}P| ≥ C·N^{2/3}. The preprint says that the hypothesis on the distances is used only through a bound for the number of points on a line. So Lemma 3 below is not new; [OAI] has a stronger statement. We give a short derivation from [TYZ], so that only one preprint is needed.

New here, as far as we know: the bound for the coincidences on isotropic lines of every richness (Section 5), hence Theorem 1, and its use for F_d.

## 3. Notation and the statements that we use

N is large in all statements below; for bounded N ≥ 3 Theorem 1 is trivial if the constant in η is large. A = N^{2/3}. X ≲ Y means X ≤ C·Y with an absolute constant C. "log" is the natural logarithm and "dyadic" sums run over numbers 2^i·(fixed start).

**The geometry of [TYZ].** Put φ(p,q) = ((p+q)/2, (p−q)/2) ∈ R⁶ for p,q ∈ R³. A line λ ⊂ R⁶ is *isotropic* if (a−a')·(b−b') = 0 for all (a,b),(a',b') ∈ λ. The line through φ(p,q) and φ(p',q') is isotropic if and only if |pp'| = |qq'|, because (p−p'+q−q')·(p−p'−q+q') = |pp'|²−|qq'|². For x = (p,q) we also write φ(x).

Let λ be isotropic and let φ(p,q),φ(p',q') be two of its points. Then p ≠ p' and q ≠ q' (if one is an equality then so is the other). So p and q are injective affine functions on λ, and λ is the image under φ of the graph of an isometry between two lines ℓ, ℓ' of R³. The *richness* of λ is r(λ) = |λ∩φ(P×P)|. Every (p,p',q,q') counted by E(P) gives an ordered pair of different points of φ(P×P) on exactly one isotropic line, so

(3.1) E(P) = Σ_λ r(λ)(r(λ)−1), the sum over the isotropic lines with r(λ) ≥ 2.

[TYZ] (Section 3) use three copies E^Phy, E⁺, E⁻ of a 6-dimensional quadric in P⁷, over R or C, with affine charts E^Phy_o, E⁺_o, E⁻_o ≅ F⁶. E^Phy_o is the R⁶ above. The orientation-preserving rigid motions of R³ are points of E⁺(R), and the orientation-reversing ones are points of E⁻(R). For x ∈ E^Phy there are 3-planes F⁺_x ⊂ E⁺ and F⁻_x ⊂ E⁻; F⁺_{pq} means F⁺_{φ(p,q)}. In the same way each ρ ∈ E⁺ and τ ∈ E⁻ gives 3-planes in the other two spaces. For a rigid motion τ with graph Γ_τ, F^Phy_τ∩E^Phy_o = φ(Γ_τ). We use the following facts.

* (G1) [Prop. 3.7, 3.8] x ∈ F^Phy_τ if and only if τ ∈ F⁻_x, and similarly for the other pairs of spaces. For x ≠ x', F⁺_x∩F⁺_{x'} is a line if the line through x and x' lies in E^Phy (for points of E^Phy_o: if it is isotropic), and empty otherwise. The same holds in the other spaces.
* (G2) [Prop. 3.10] Every 2-plane in one of the three spaces lies in exactly one 3-plane of each of the two families in that space.
* (G3) [Prop. 3.11] Lines λ of E^Phy correspond one-to-one to lines λ⁺ of E⁺ and λ⁻ of E⁻, such that for x ∈ λ, ρ ∈ λ⁺, τ ∈ λ⁻: x ∈ F^Phy_ρ∩F^Phy_τ, ρ ∈ F⁺_x∩F⁺_τ, τ ∈ F⁻_x∩F⁻_ρ. It follows with (G1) that λ ⊂ F^Phy_τ if and only if τ ∈ λ⁻ if and only if λ⁺ ⊂ F⁺_τ, and the same with + and − exchanged; that λ⁺ = F⁺_x∩F⁺_{x'} for x ≠ x' on λ; and that λ⁺ ⊂ F⁺_x if and only if x ∈ λ.
* (G4) [Prop. 3.14] A point ρ of E⁺(R) is a genuine rigid motion if and only if F^Phy_ρ meets E^Phy_o; the same for E⁻(R).
* (G5) [Lemma 3.22] Let 𝒫 ⊂ R³ have N points and H ⊂ 𝒫×𝒫. For all but at most N|H| of the isotropic lines λ with |λ∩φ(H)| ≥ 2, the line λ⁺ lies in at least two of the flats F⁺_{pq}, (p,q) ∈ H, in the affine chart E⁺_o.

**Theorems of [TYZ].** (Numbers as in arXiv version 1.)

> **Theorem 13.10.** Let 𝒫 ⊂ R³ be a set of N points such that |𝒫∩γ| ≤ N^{2/3} deg γ for every curve γ ⊂ C³, and |𝒫∩F| ≤ N^{2/3} for every plane F ⊂ R³, and |𝒫∩𝕊| ≤ N^{2/3} for every sphere 𝕊 ⊂ R³. There exist C ∼ log^{4/3} N and ε ∼ √(log log N/log N) so that |ℒ_{[2,C]}(φ(𝒫×𝒫))| ≤ N^{10/3+ε}.

Here ℒ_{[a,b]}(Q) is the set of isotropic lines with at least a and at most b points of Q.

> **Theorem 7.1.** Let 𝒫 ⊂ R³ be a set of size N such that |𝒫∩γ| ≤ N^{2/3} deg γ for every curve γ ⊂ C³. For H ⊆ 𝒫² define ℱ = {F⁺_{pq} : (p,q) ∈ H}, a set of physical 3-flats in positive space, E⁺_o(C). Then there exist r ≥ 1 and 𝒮_1,…,𝒮_r, sets of irreducible surfaces contained in ℱ, such that for each i ∈ [r] and each F ∈ ℱ, the total degree of the surfaces S ∈ 𝒮_i that lie in F is at most ≲ N^{2/3}. Furthermore, Σ_i deg(𝒮_i) ≲ N^{2/3}|H| log N and |ℒ_2(ℱ) \ ∪_i ℒ_2(𝒮_i;ℱ)| ≲ N^{4/3}|H| log² N. The analogous result holds in E⁻_o(C).

ℒ_2(ℱ) is the set of lines contained in at least two flats of ℱ. ℒ_2(𝒮;ℱ) is the set of lines ℓ contained in two different F,F' ∈ ℱ such that there are S,S' ∈ 𝒮 with ℓ ⊂ S ⊂ F and ℓ ⊂ S' ⊂ F'. deg(𝒮) is the sum of the degrees.

> **Theorem 7.10.** There exists a constant C > 0 such that the following holds. Let 𝒫 ⊂ R³ be a set of size N such that |𝒫∩γ| ≤ N^{2/3} deg γ for every curve γ ⊂ C³. For H ⊆ 𝒫² and k ≥ CN^{2/3} log N, let 𝒯 be the set of orientation-reversing rigid motions such that for each τ ∈ 𝒯, there are at least k pairs (p,q) ∈ H with τ(p) = q. Then |𝒯| ≲ N|H| log^{3/2} N / k^{3/2}. The same holds for orientation-preserving rigid motions.

> **Theorem 10.1.** Let 𝒫 ⊂ R³ be a set of size N such that |𝒫∩γ| ≤ N^{2/3} deg γ for every curve γ ⊂ C³, and such that every plane contains at most N^{2/3} points of 𝒫. Let C ≥ 2 be a constant and let H ⊆ 𝒫×𝒫 be any subset. For every (p,q) ∈ H, let 𝒮_{pq} be a set of singly or doubly ruled surfaces in F⁺_{pq} of total degree O(N^{2/3}). Let ℰ be the set of (p,q,p',q') ∈ H² satisfying the following: (1) (p,q) ≠ (p',q') and the line ℓ^Phy connecting φ(p,q),φ(p',q') is an isotropic line satisfying |ℓ^Phy∩φ(H)| ≤ C; and (2) ℓ⁺ is in the ruling of S and S' for some S ∈ 𝒮_{pq} and S' ∈ 𝒮_{p'q'}. Then |ℰ| ≲ C N^{2/3} log N Σ_{(p,q)∈H} deg 𝒮_{pq}.

Important for us: Theorems 7.1, 7.10 and 10.1 hold for *every* subset H, with bounds that are proportional to |H| or to the degrees.

**Classical facts**, in the form in which [TYZ] states them.

* (K1) [Theorem 11.1, from Guth's book; Guth–Katz] If at most B of the lines of ℒ lie in any plane of R³, then I(𝒬,ℒ) ≲ |𝒬|^{1/2}|ℒ|^{3/4} + B^{1/3}|𝒬|^{2/3}|ℒ|^{1/3} + |𝒬| + |ℒ| for points 𝒬.
* (K2) [Corollary 11.2] If 𝒬 ⊂ R³ has m points with at most a in any plane, the number of lines with at least k ≥ 2 points of 𝒬 is ≲ m²/k⁴ + ma/k³ + m/k.
* (K3) [Theorem 3.20, Beck] There are constants c_B, C_B > 0 (C_B ≥ 2) such that a set of m ≥ 2 points in R³ with at most m/2 points on any line has at least c_B·m² lines with at least 2 and at most C_B of its points.
* (K4) [Section 8] Let V ⊂ P³_C be an irreducible surface of degree δ. It is unruled, singly ruled, doubly ruled (a regulus, δ = 2) or a plane; a cone is singly ruled. The number of lines of V that are "not in the ruling" is O(δ²) (Corollary 8.6; for an unruled V no line is in the ruling). If V is singly ruled and not a cone, all but at most two lines of V meet at most δ other lines of V (Proposition 8.7). A regulus has two families of lines, and two lines of the same family do not meet. The lines of the ruling of a cone go through its vertex.
* (K5) Szemerédi–Trotter: a set of m points in a plane has ≲ m²/k³ + m/k lines with at least k ≥ 2 points.
* (K6) Polynomial partitioning (Guth–Katz, *On the Erdős distinct distances problem in the plane*, Theorem 4.1): for every integer D ≥ 1 and every set P of N points in R³ there is a nonzero f ∈ R[x_1,x_2,x_3] of degree at most D such that R³∖Z(f) is a disjoint union of open sets ("cells"), each with at most C_P·N/D³ points of P. The boundary of every cell lies in Z(f), so a connected subset of R³∖Z(f) lies in one cell.

## 4. Two ranges that are easier

Let P satisfy (H). A curve of degree 1 is a line, so every line has at most A points of P. For κ ≥ 2 let 𝓧_κ be the set of the isotropic lines with κ ≤ r(λ) < 2κ. The contribution of 𝓧_κ to (3.1) is at most 4κ²|𝓧_κ|. Let C_1 = C_1(N) ∼ log^{4/3} N be the number C of Theorem 13.10.

**4.1. Small richness.** By Theorem 13.10, the lines with 2 ≤ r(λ) ≤ C_1 contribute at most C_1²·N^{10/3+ε(N)} to (3.1).

**4.2. A bound for pairs of lines.** *Let 𝓛 and 𝓛' be sets of lines of R³, each with at least κ points of P. The number of isotropic lines λ with r(λ) ≥ κ that come from an isometry ℓ → ℓ' with ℓ ∈ 𝓛, ℓ' ∈ 𝓛' is at most (2/κ)·(Σ_{ℓ∈𝓛}|P∩ℓ|)·(Σ_{ℓ'∈𝓛'}|P∩ℓ'|).* Indeed, for given (p,q) ∈ (P∩ℓ)×(P∩ℓ') there are exactly two isometries ℓ → ℓ' with p ↦ q. So the sum of the richness over all isometries ℓ → ℓ' is 2|P∩ℓ||P∩ℓ'|. If r(λ) ≥ κ then ℓ and ℓ' have at least κ points of P.

Let 𝓛_κ be the set of all lines with at least κ points of P and S_κ = Σ_{ℓ∈𝓛_κ}|P∩ℓ|. By (K2) with a = A, summed over the dyadic classes 2^jκ ≤ |P∩ℓ| < 2^{j+1}κ (there are O(log N) of them),

(4.1) S_κ ≲ N²/κ³ + NA/κ² + N log N.

**4.3. Large richness.** If κ ≥ N^{2/15}, then by 4.2 and (4.1)

κ²|𝓧_κ| ≤ 2κS_κ² ≲ N⁴κ^{−5} + N^{10/3}κ^{−3} + N²κ log² N ≲ N^{10/3},

because κ ≤ A = N^{2/3} when 𝓧_κ is not empty.

So it remains to show κ²|𝓧_κ| ≤ N^{10/3+O(η)} for C_1 ≤ κ ≤ N^{2/15}. There are O(log N) dyadic values of κ.

## 5. Moderate richness

In this section C_1 ≤ κ ≤ N^{2/15}. In particular κ tends to infinity with N. We write N^{o} for factors of the form N^{O(η(N))}; powers of log N are of this form.

For a rigid motion τ let P_τ = {p ∈ P : τ(p) ∈ P}. If λ = φ(graph of τ|_ℓ) for a line ℓ, then r(λ) = |ℓ∩P_τ|. Let C_2 be a large constant and k_1 = C_2·N^{2/3} log N.

### 5.1. Very rich motions

**Lemma 3.** For K ≥ k_1 let 𝒯_K be the set of the orientation-reversing rigid motions τ with K ≤ |P_τ| < 2K. Then |𝒯_K| ≤ N^{10/3+o}·K^{−2}.

(See Section 2: [OAI] has a stronger result.)

*Proof.* Let τ ∈ 𝒯_K. A line has at most A ≤ K/2 points of P_τ. By (K3) there are at least c_B K² lines ℓ with 2 ≤ |ℓ∩P_τ| ≤ C_B. They give a set Λ_τ of at least c_B K² isotropic lines contained in φ(Γ_τ), of richness between 2 and C_B. For x = (p,τ(p)) with p ∈ P_τ let d_τ(x) be the number of lines of Λ_τ through φ(x). Then Σ_x d_τ(x) ≥ 2c_B K², and d_τ(x) < 2K because different lines through p contain different further points of P_τ. Let G_τ be the set of the x with d_τ(x) ≥ c'K, where c' = c_B/2. The other x contribute less than 2K·c'K = c_B K². So |G_τ| ≥ c_B K²/(2K) = c'K.

For x ∈ P² let Λ(x) be the set of the isotropic lines through φ(x) with richness between 2 and C_B, and L_x = |Λ(x)|. Since C_B ≤ C_1 for large N, Theorem 13.10 gives

(5.1) Σ_{x∈P²} L_x ≤ C_B·N^{10/3+ε(N)}.

*Fix x and let 𝒯(x) = {τ ∈ 𝒯_K : x ∈ G_τ}.* In the projective space F⁻_x(R) ≅ P³(R) consider the points τ ∈ 𝒯(x) and the L_x lines λ⁻, λ ∈ Λ(x). By (G1) and (G3) they lie in F⁻_x, and τ ∈ λ⁻ if and only if λ ⊂ φ(Γ_τ). So each of these points is on at least c'K of the lines. *A plane Σ of F⁻_x(R) contains at most N of the lines:* By (G2) Σ lies in a unique 3-plane F⁻_ρ with ρ ∈ E⁺, and ρ is real because Σ is real and ρ is unique. If λ⁻ ⊂ Σ ⊂ F⁻_ρ, then λ ⊂ F^Phy_ρ by (G3). So F^Phy_ρ meets E^Phy_o, and by (G4) ρ is a genuine rigid motion. The line λ contains φ(x) and another point φ(p',q') with p',q' ∈ P and q' = ρ(p'). It is determined by p'. So there are at most N such lines.

A plane of P³(R) that contains none of our finitely many points and lines can be taken as the plane at infinity. Then (K1) with B = N gives, for T = |𝒯(x)|, L = L_x,

c'K·T ≲ T^{1/2}L^{3/4} + N^{1/3}T^{2/3}L^{1/3} + T + L.

K is large, so the term T can be absorbed, and T ≲ L^{3/2}K^{−2} + N·L·K^{−3} + L·K^{−1}. Since K² ≥ N the second term is at most the third. If L_x ≤ K², then L^{3/2}K^{−2} ≤ L·K^{−1}. So

(5.2) |𝒯(x)| ≲ L_x/K if L_x ≤ K².

Let 𝓑 = {x ∈ P² : L_x > K²}. By (5.1), |𝓑| ≤ N^{10/3+o}K^{−2}. Divide 𝒯_K into two parts.

*(a) The τ with |G_τ∖𝓑| ≥ c'K/2.* By (5.2) and (5.1) their number is at most (2/(c'K))·Σ_{x∉𝓑}|𝒯(x)| ≲ K^{−2}Σ_x L_x ≤ N^{10/3+o}K^{−2}.

*(b) The τ with |G_τ∩𝓑| ≥ c'K/2.* Each of them has at least k = c'K/2 pairs (p,q) ∈ 𝓑 with τ(p) = q. If C_2 is large enough, k satisfies the hypothesis of Theorem 7.10, with H = 𝓑. The number of these τ is ≲ N|𝓑| log^{3/2} N·K^{−3/2} ≤ N^{10/3+o}K^{−2}·(N·K^{−3/2}) ≤ N^{10/3+o}K^{−2}, because K ≥ N^{2/3}. ∎

**5.2. Lines captured by a very rich motion.** Let 𝓧'_κ be the set of the λ ∈ 𝓧_κ that are contained in φ(Γ_τ) for some orientation-reversing τ with |P_τ| ≥ k_1. For τ ∈ 𝒯_K these λ correspond to lines ℓ with at least κ points of P_τ. By (K2) for the set P_τ (fewer than 2K points, at most A in a plane) their number is ≲ K²/κ⁴ + KA/κ³ + K/κ. With Lemma 3, and summing over the dyadic K ≥ k_1,

κ²|𝓧'_κ| ≤ N^{10/3+o} Σ_K (1/κ² + A/(Kκ) + κ/K) ≤ N^{10/3+o}.

From now on let 𝓡 = 𝓧_κ∖𝓧'_κ. We must show κ²|𝓡| ≤ N^{10/3+o}.

### 5.3. Partition

Let D = ⌊κ/16⌋ ≥ κ/32, let f be the polynomial of (K6) for P and D, and for each cell Ω let P_Ω = P∩Ω. Then |P_Ω| ≤ M, where M ≲ N/κ³.

**(a) Lines λ ∈ 𝓡 for which ℓ ⊂ Z(f) or ℓ' ⊂ Z(f).** Let 𝓛_Z be the set of the lines ℓ ⊂ Z(f) with at least κ points of P, and S_Z = Σ_{ℓ∈𝓛_Z}|P∩ℓ|. By 4.2 the number of these λ is at most (4/κ)·S_Z·S_κ, and by (4.1) S_κ ≲ N²/κ³ since κ ≤ N^{2/15}. We show

(5.3) S_Z ≲ N^{4/3}/κ + κN.

Factor f over C. Every ℓ ∈ 𝓛_Z lies in one of the at most D irreducible components V of Z(f) ⊂ C³ (we use the same letter for the closure in P³).

* V is a plane. If V is not real, it contains at most one real line, with at most A points. If V is real, it has at most A points of P, and (K5), summed over dyadic classes, bounds the sum of |P∩ℓ| over the ℓ ⊂ V by ≲ A²/κ² + A log N. All planes together give ≲ κ(A²/κ² + A log N) ≲ N^{4/3}/κ + κN.
* Lines not in the ruling of a component V that is not a plane. By (K4) there are ≲ Σ_V (deg V)² ≤ D² of them, each with at most A points: ≲ κ²A ≤ κN.
* Lines in the ruling of V, V singly ruled and not a cone. Except for at most two lines, ℓ meets at most deg V ≤ D ≤ κ/16 other lines of V, so at least |P∩ℓ| − κ/16 ≥ (15/16)|P∩ℓ| of its points are on no other line of V. The sum is at most (16/15)N + 2A.
* V a cone. The lines of the ruling meet only at the vertex, so Σ|P∩ℓ| ≤ 2Σ(|P∩ℓ|−1) ≤ 2N. V a regulus: two families of disjoint lines, at most 2N.

There are at most D components, so the last two items give ≲ κN in total. This proves (5.3). The number of the λ in (a) is therefore ≲ (1/κ)(N^{4/3}/κ + κN)(N²/κ³) = N^{10/3}κ^{−5} + N³κ^{−3} ≤ 2N^{10/3}κ^{−2}, as we need.

**(b) The other lines λ ∈ 𝓡.** Now f is not identically zero on ℓ or on ℓ'. Parametrize λ by a real number; p and q are affine functions on λ. The functions f(p) and f(q) are nonzero polynomials of degree at most D on λ, so together they have at most 2D zeros. They cut λ into at most 2D+1 ≤ κ/4 intervals, and on each interval p stays in one cell and q stays in one cell. For a pair of cells (Ω,Ω') let

w_{ΩΩ'}(λ) = |λ∩φ(P_Ω×P_{Ω'})|.

At most κ/4 pairs have w > 0, and Σ_{Ω,Ω'} w_{ΩΩ'}(λ) ≥ r(λ) − 2D ≥ 7κ/8. The pairs with w = 1 contribute at most κ/4. So the pairs with w ≥ 2 contribute at least 5κ/8. Let u run over 2,4,8,…, u ≤ 2κ; there are at most log₂(2κ) values. For some u the pairs with u ≤ w < 2u contribute at least 5κ/(8 log₂(2κ)), and there are at least 5κ/(16u log₂(2κ)) such pairs. Let 𝓡_u be the set of the λ for which this holds for u, and

Y(u) = Σ_{Ω,Ω'} Y_{ΩΩ'}(u), Y_{ΩΩ'}(u) = #{λ ∈ 𝓡 : u ≤ w_{ΩΩ'}(λ) < 2u}.

Then |𝓡_u| ≤ (16u log₂(2κ)/(5κ))·Y(u). So it is enough to prove

(5.4) Y(u) ≤ N^{10/3+o}/(κu) for every u.

### 5.4. Heavy curves in cells

Let n = ⌈N/κ^{3/2}⌉ and B = n^{2/3}. So N^{2/3}/κ ≤ B ≤ 2N^{2/3}/κ. In each cell Ω do the following: as long as there is an irreducible curve γ ⊂ C³ that contains more than (B/8) deg γ of the points of P_Ω that are still there, put γ into a list Γ_Ω, remove these points, and assign them to γ. Let P¹_Ω be the set of the removed points and P⁰_Ω the rest. Then

Σ_{γ∈Γ_Ω} deg γ ≤ 8|P_Ω|/B, and |P⁰_Ω∩γ| ≤ (B/8) deg γ for every irreducible curve γ.

Let E_h(Ω,Ω') be the number of (p,p',q,q') with p,p' ∈ P_Ω, q,q' ∈ P_{Ω'}, p ≠ p', |pp'| = |qq'| and (p ∈ P¹_Ω or q ∈ P¹_{Ω'}).

**Claim.** Σ_{Ω,Ω'} E_h(Ω,Ω') ≲ N^{10/3}κ^{−5} + N³κ^{−3}.

*Proof.* By symmetry it is enough to count those with p ∈ P¹_Ω. Let p be assigned to γ, and r = |qq'| > 0. Let S(p',r) be the complex quadric Σ(z_i−p'_i)² = r².

If γ ⊄ S(p',r), then for given γ, p', q, q' there are at most 2 deg γ possible p, by Bézout. This gives at most Σ_{Ω,Ω'} |P_Ω||P_{Ω'}|²·16|P_Ω|/B ≤ 16(MN)(MN)/B ≲ N^{10/3}κ^{−5}.

If γ ⊂ S(p',r), then for given p, q, q' (so γ and r are given) there are at most two possible p'. Indeed, γ contains more than B/8 ≥ 3 points of P. Suppose that three different points c_1,c_2,c_3 ∈ R³ have distance r from three different real points z_1,z_2,z_3. The c_i are not collinear, since a line meets a sphere around z_1 in at most two points. So the points equidistant from c_1,c_2,c_3 form a line, and this line has at most two points at distance r from c_1, a contradiction. This gives at most Σ_{Ω,Ω'} 2|P_Ω||P_{Ω'}|² ≤ 2N·MN ≲ N³κ^{−3}. ∎

Now let λ be counted by Y_{ΩΩ'}(u), w = w_{ΩΩ'}(λ), and let h be the number of the points φ(p,q) of λ∩φ(P_Ω×P_{Ω'}) with p ∈ P¹_Ω or q ∈ P¹_{Ω'}.

If h ≥ w/4, then λ gives h(w−1) ≥ w²/8 ≥ u²/8 of the quadruples in E_h(Ω,Ω'), and a quadruple determines λ. By the claim the number of such (λ,Ω,Ω') is ≲ (N^{10/3}κ^{−5} + N³κ^{−3})/u² ≤ 2N^{10/3}/(κu).

If h < w/4, then w⁰ = |λ∩φ(P⁰_Ω×P⁰_{Ω'})| = w−h satisfies max(2, 3u/4) ≤ w⁰ < 2u (for w = 2, 3 we have h = 0, and for w ≥ 4 we have w⁰ > 3). Let Y⁰_{ΩΩ'}(u) be the number of these λ. It remains to bound Σ Y⁰_{ΩΩ'}(u).

### 5.5. A deterministic bound

(The proof of the next lemma follows that of [TYZ], Theorem 13.1. What is new is the use of two scales.)

**Lemma 4.** Let Q_1 ⊂ P⁰_Ω, Q_2 ⊂ P⁰_{Ω'} and H = Q_1×Q_2. The number of λ ∈ 𝓡 with |λ∩φ(H)| = 2 is ≲ N^{2/3}·B·|H|·log² N.

*Proof.* We may assume that H is not empty. First we embed Q_1∪Q_2 in a set 𝒫' of exactly n points to which Theorem 7.1 applies. We have |P⁰_Ω∪P⁰_{Ω'}| ≤ 2M ≤ n, because 2M ≲ N/κ³ and κ is large. Let m = ⌈n^{1/3}⌉, let G be a translate of {1,…,m}³ that is disjoint from P, and let 𝒫' be the union of P⁰_Ω∪P⁰_{Ω'} and n − |P⁰_Ω∪P⁰_{Ω'}| points of G. Let γ ⊂ C³ be an irreducible curve of degree δ. Some coordinate is not constant on γ, and each of the m planes on which this coordinate has a given value of the grid meets γ in at most δ points. So |G∩γ| ≤ mδ, and

|𝒫'∩γ| ≤ (B/8+B/8)δ + mδ ≤ n^{2/3}δ,

since m ≤ 2n^{1/3} ≤ n^{2/3}/2 for large N. By adding over components the same holds for all curves. So 𝒫' satisfies the hypothesis of Theorem 7.1 with n in place of N.

Let ℱ = {F⁺_{pq} : (p,q) ∈ H}. By (G5) for 𝒫' and H, for all but n|H| of the λ in question λ⁺ ∈ ℒ_2(ℱ). Here n = B^{3/2} ≲ N^{2/3}B. Theorem 7.1 for 𝒫' and H gives sets 𝒮_1,…,𝒮_r of surfaces with

* total degree ≲ B of the surfaces of 𝒮_i in each F ∈ ℱ,
* Σ_i deg(𝒮_i) ≲ B|H| log N,
* all but ≲ B²|H| log² N of the lines of ℒ_2(ℱ) are in some ℒ_2(𝒮_i;ℱ).

Since B ≤ 2N^{2/3}, B² ≤ 2N^{2/3}B, so the exceptional lines are few enough. We claim that for each i

(5.5) #{λ ∈ 𝓡 : |λ∩φ(H)| = 2, λ⁺ ∈ ℒ_2(𝒮_i;ℱ)} ≲ N^{2/3} log N·deg(𝒮_i).

Summed over i this proves the lemma. Let λ be such a line, λ⁺ ⊂ S ⊂ F⁺_{pq} and λ⁺ ⊂ S' ⊂ F⁺_{p'q'} with S,S' ∈ 𝒮_i and (p,q) ≠ (p',q') in H.

*One of S, S' is a plane*, say S. By (G2) S = F⁺_{pq}∩F⁺_τ for a unique τ ∈ E⁻(C). (The flat F⁺_{pq} is also determined by S.) If τ is not real, then the real line λ⁺ lies in F⁺_τ and in F⁺_{τ̄}, which meet in at most one line by (G1); so S contains at most one such λ⁺. If τ is real, then λ ⊂ F^Phy_τ by (G3), so τ is a genuine orientation-reversing motion by (G4), and λ ⊂ φ(Γ_τ). Since λ ∈ 𝓡, |P_τ| < k_1. Moreover τ(p) = q, τ(p') = q', and λ is determined by S and p' ∈ P_τ. So S contains fewer than k_1 of the lines λ⁺. Altogether the lines of this kind number at most k_1·deg(𝒮_i) ≲ N^{2/3} log N·deg(𝒮_i).

*S and S' are not planes, and λ⁺ is not in the ruling of S, or not in the ruling of S'.* By (K4) the number of such lines is ≲ Σ_{S∈𝒮_i}(deg S)² ≲ B·deg(𝒮_i).

*S and S' are singly or doubly ruled and λ⁺ is in the ruling of both.* Apply Theorem 10.1 to the point set P (N points; the hypotheses are part of (H)), the subset H ⊂ P×P, the constant C = 2, and the set 𝒮_{pq} of the singly or doubly ruled surfaces of 𝒮_i in F⁺_{pq}, whose total degree is ≲ B ≲ N^{2/3}. The quadruple (p,q,p',q') is in the set ℰ, because φ(p,q) and φ(p',q') are on λ. So the number of such lines is ≲ N^{2/3} log N·deg(𝒮_i).

This proves (5.5) and the lemma. ∎

(The gain is here: Theorem 7.1 is used at the scale of the cell, which gives Σ deg(𝒮_i) ≲ B|H| log N with B ≈ N^{2/3}/κ, while Theorem 10.1 and the bound for planes are used at the scale of P.)

### 5.6. Random subsets

Fix (Ω,Ω') and u. Choose Q_1 ⊂ P⁰_Ω and Q_2 ⊂ P⁰_{Ω'} at random, independently of each other (also if Ω = Ω'), each point with probability u^{−1/2}, all choices independent. Let λ be counted by Y⁰_{ΩΩ'}(u), with w⁰ points φ(p_j,q_j) in φ(P⁰_Ω×P⁰_{Ω'}). The p_j are different and the q_j are different. So the events (p_j,q_j) ∈ Q_1×Q_2 are independent and have probability 1/u. The probability that exactly two of them happen is

binom(w⁰,2)·u^{−2}·(1−1/u)^{w⁰−2} ≥ (w⁰²/4)·u^{−2}·(1−1/u)^{2u} ≥ (9/64)·(1/16) = 9/1024,

because w⁰ ≥ 2, w⁰ ≥ 3u/4, w⁰ < 2u and (1−1/u)^u ≥ 1/4 for u ≥ 2. Taking expectations in Lemma 4,

(9/1024)·Y⁰_{ΩΩ'}(u) ≲ N^{2/3}·B·log² N·E|H| ≤ N^{2/3}·B·log² N·|P_Ω||P_{Ω'}|/u.

Summing over all pairs of cells, Σ Y⁰_{ΩΩ'}(u) ≲ N^{2/3}·(N^{2/3}/κ)·log² N·N²/u = N^{10/3} log² N/(κu). With 5.4 this proves (5.4).

**Proof of Theorem 1.** By (5.4), |𝓡_u| ≤ N^{10/3+o}κ^{−2}, and there are at most log₂(2κ) values of u. With 5.3(a) and 5.2, κ²|𝓧_κ| ≤ N^{10/3+o} for C_1 ≤ κ ≤ N^{2/15}. With 4.1 and 4.3, and summing the O(log N) dyadic values κ = 2^j·C_1 in (3.1), E(P) ≤ N^{10/3+o}. ∎

## 6. From coincidences to rainbow subsets

**Lemma 5 (deletion; Lefmann–Thiele, Charalambides).** Let P be a set of N points in a Euclidean space with no rainbow subset of t points, t ≥ 2, N ≥ 2t. Let X_3 be the number of unordered couples of pairs {a,b},{a,c} (b ≠ c) of points of P with |ab| = |ac|, and X_4 the number of unordered couples of disjoint pairs with the same distance. Then X_3 > N³/(16t²) or X_4 > N⁴/(32t³).

*Proof.* Choose a random subset, each point with probability q = 2t/N, and delete a point of every couple that is contained in it. The rest is rainbow, so it has fewer than t points. Its expected size is at least 2t − q³X_3 − q⁴X_4. So q³X_3 + q⁴X_4 > t. ∎

For a ∈ P and r > 0 let s(a,r) be the number of points of P at distance r from a. Then

(6.1) X_3 ≤ ½Σ s(a,r)², X_4 ≤ E(P)/8 and X_4 ≤ (N/8)Σ s(a,r)².

(For the last one: if m_r is the number of pairs at distance r, then 2m_r = Σ_a s(a,r), X_4 ≤ ½Σ m_r², and Cauchy–Schwarz.)

**Incidence theorem** (Lund, Sheffer, de Zeeuw, [LSZ], Theorem 2.5, a version of a theorem of Fox, Pach, Sheffer, Suk and Zahl). Let 𝒱 be a set of w varieties of bounded degree and P a set of n points, both in R^D, with P ⊂ V, where V is an irreducible variety of bounded degree and dimension d. Let s be a constant, and suppose that no s points of P lie on T common varieties of 𝒱. Then for every ε_1 > 0 the number of incidences is at most C_0(n^{s(d−1)/(ds−1)+ε_1}·w^{d(s−1)/(ds−1)}·T^{(d−1)/(ds−1)} + Tn + w), where C_0 ≥ 1 depends on ε_1, s, d, D and the degrees.

**Lemma 6 (as in the first note).** Let d ≥ 3, let s = 2, or s = 3 if d ≥ 4, and put e = d−s+1, κ = (ds−2d+1)/(d−1), λ = κ+2. Let X = R^d or X = S^d and P ⊂ X with |P| = n. Let U ≥ 1 and T ≥ 2 be integers such that every (d−1)-dimensional sphere contained in X has at most U points of P, and every e-dimensional flat (for X = R^d) or e-dimensional unit sphere contained in X (for X = S^d) has fewer than T points of P. Suppose Σ s(a,r)² ≥ n³/θ for some θ ≥ 1, and put L = 1+log₂(2θ). Then for every ε_1 > 0, with a constant C that depends on d, s, ε_1, one of the following holds:

(i) n ≤ Cθ; (ii) n² ≤ CθLTU; (iii) n^{3−s+κ−λε_1} ≤ Cθ^{1+κ}LT.

*Proof.* Let C_0 be the constant of the incidence theorem and σ_0 = n/(2θ). If σ_0 < 2C_0, (i) holds. So let σ_0 ≥ 2C_0. Since Σ s(a,r) < n², the (a,r) with s(a,r) < σ_0 contribute less than n³/(2θ) to Σ s². The others are in the classes σ ≤ s(a,r) < 2σ, σ = 2^iσ_0 ≤ n, and there are at most L classes. So one class 𝒮 has W ≥ 1 elements with 4Wσ² ≥ n³/(2θL). For (a,r) ∈ 𝒮 the points of P at distance r from a lie on a (d−1)-sphere of X (for X = S^d and r = 2 it is one point, which is excluded by s ≥ σ_0 > 1). So σ ≤ U.

For X = R^d let 𝒱 be the set of the spheres S(a,r), (a,r) ∈ 𝒮, V = R^d. For X = S^d let 𝒱 be the set of the hyperplanes {x : ⟨x,a⟩ = 1−r²/2}, V = S^d; one hyperplane comes from at most two pairs (a,r). So w = |𝒱| satisfies W/2 ≤ w ≤ W and wσ² ≥ n³/(16θL).

*No s points of P lie on T common varieties of 𝒱.* Suppose that p_1,…,p_s do. Choose a pair (a_i,r_i) ∈ 𝒮 for each of the T varieties. The a_i are different, because r_i = |p_1−a_i|. They are equidistant from p_1,…,p_s. The p_j are affinely independent (for s = 3: they lie on a common sphere, so they are not collinear). So the points of R^d equidistant from them form a flat of dimension d−s+1 = e. For X = S^d the points of R^{d+1} equidistant from them form a linear subspace of dimension d−s+2, which meets S^d in a unit sphere of dimension e. This contradicts the definition of T.

By the incidence theorem wσ ≤ C_0(A' + Tn + w), where A' is the first term. Since C_0 ≤ σ/2, wσ ≤ 2C_0(A'+Tn). If wσ ≤ 4C_0Tn, multiply by σ ≤ U: n³/(16θL) ≤ 4C_0TUn, which is (ii). If wσ ≤ 4C_0A', then since 1−d(s−1)/(ds−1) = 1/λ we get wσ^λ ≤ (4C_0)^λ n^{s+λε_1}T, and wσ^λ = wσ²·σ^κ ≥ (n³/(16θL))(n/(2θ))^κ. This is (iii). ∎

## 7. Proof of Theorem 2

For e ≥ 2 let N_e(t) be the supremum of |P| over the finite sets P ⊂ R^e without rainbow subset of t points, and N°_e(t) the same for P ⊂ S^e. Similarities keep the property. Charalambides ([Ch], arXiv:1211.1776) proved that n points in the plane or on the 2-sphere have a rainbow subset of size ≳ n^{1/3}/log n. So N_2(t), N°_2(t) ≤ C_ε t^{3+ε}. All these numbers are finite (for example by the first note, or by Conlon et al.).

**Claim.** N_3(t) ≤ C_ε t^{9/2+ε} for every ε > 0 and t ≥ 2.

The claim implies Theorem 2: if m is the size of the largest rainbow subset of a set of n points, then n ≤ N_3(m+1) ≤ C(2m)^{9/2+ε}.

*Proof of the claim.* Suppose that P ⊂ R³ has N ≥ t^{9/2+ε} points and no rainbow subset of t points, 0 < ε < 1. We show that t is bounded in terms of ε. This is enough, since N_3(t) is finite for each t. So let t be large.

(The way in which planes, spheres and curves are treated here is the one of [TYZ] in the deduction of their main theorem.)

*Hypothesis (H).* A plane or a sphere has at most C t^{3+ε/2} ≤ t^{3+2ε/3} ≤ N^{2/3} points of P. Let γ ⊂ C³ be an irreducible curve of degree δ, Q = P∩γ, m = |Q|. For p ∈ Q and r > 0, γ is not contained in the quadric S(p,r), because p ∈ γ is not on it. So at most 2δ points of Q have distance r from p. Apply Lemma 5 and (6.1) to Q, which has no rainbow subset of t points. If m ≥ 2t: Σ s² ≤ 2δm², so X_3 ≤ δm² and X_4 ≤ δm³/4, and Lemma 5 gives m < 16δt² or m < 8δt³. In all cases m ≤ 16δt³ ≤ N^{2/3}δ for large t. For reducible curves add over the components.

*Isosceles triples.* Suppose X_3 > N³/(16t²). Then Σ s(a,r)² > N³/θ with θ = 8t². Apply Lemma 6 with d = 3, s = 2, e = 2, κ = 1/2, U and T−1 at most C t^{3+ε'}. It gives N ≤ Ct², or N² ≤ C t^{2+6+3ε'}, or N^{3/2−5ε_1/2} ≤ C t^{3+3+2ε'}. For small ε', ε_1 all three contradict N ≥ t^{9/2} for large t, because the exponents are 2, 4+O(ε') and 4+O(ε'+ε_1).

*Disjoint pairs.* So X_4 > N⁴/(32t³). By (6.1) and Theorem 1, N⁴/(32t³) < E(P)/8 ≤ N^{10/3+η(N)}, so N^{2/3−η(N)} < 4t³. But N^{2/3} ≥ t^{3+2ε/3} and η(N) → 0. This is a contradiction for large t. ∎

## 8. Proof of Theorem 3

**8.1. Spheres.** Put σ_j = 3(j+1)/2 − 9/(2(j+1)) for even j ≥ 2 and σ_j = 3(j+1)/2 − 9(j−1)/(2j²) for odd j ≥ 3. So σ_2 = 3, σ_3 = 5, σ_4 = 33/5. *N°_j(t) ≤ C_ε t^{σ_j+ε} for all j ≥ 2.* This is the theorem of the first note for spheres, with a closed form of its exponents. We repeat the proof. It is true for j = 2. Let j = d ≥ 3 and let P ⊂ S^d have n points and no rainbow subset of t points, n ≥ 2t. By Lemma 5 and (6.1), Σ s(a,r)² > n³/(8t²) or > n³/(4t³), so the hypothesis of Lemma 6 holds with θ = 8t³. By induction U ≤ Ct^{σ_{d−1}+ε'} and T ≤ Ct^{σ_e+ε'}. (i) gives the exponent 3 for t, (ii) gives (3+σ_e+σ_{d−1})/2, and (iii), with small ε_1 and ε', gives as limit

3 + ((d−1)/d)·σ_{d−1} for s = 2, (6d + (d−1)·σ_{d−2})/(d+1) for s = 3.

If σ_j is written as 3(j+1)/2 − δ_j, these are 3(d+1)/2 − ((d−1)/d)δ_{d−1} and 3(d+1)/2 − ((d−1)/(d+1))δ_{d−2}.

* d even, s = 3: ((d−1)/(d+1))·9/(2(d−1)) = 9/(2(d+1)) = δ_d. (ii): the exponent is less than (3 + 3(d−1)/2 + 3d/2)/2 = 3d/2+3/4, and this is at most σ_d if d ≥ 5; for d = 4 it is (3+3+5)/2 < 33/5.
* d odd, s = 2: ((d−1)/d)·9/(2d) = δ_d. (ii): 3/2 + σ_{d−1} = 3(d+1)/2 − 9/(2d) < σ_d.

**8.2. Flats.** Now X = R^d, d ≥ 4. Then U comes from the spheres S^{d−1} (exponent σ_{d−1}) and T from the flats R^e (exponent β_e). Write β_j = 3(j+1)/2 − δ'_j. For odd j ≥ 3 the definition in Theorem 3 says δ'_j = 6/(j+1), since 3(j−1)(j+3) = 3(j+1)² − 12. This includes β_3 = 9/2. As in 8.1, with θ = 8t³:

* d ≥ 5 odd, s = 3: (iii) gives δ' = ((d−1)/(d+1))·6/(d−1) = 6/(d+1), so the exponent is β_d. (ii) gives (3+β_{d−2}+σ_{d−1})/2, which is less than 3d/2+3/4 ≤ β_d if d ≥ 7; for d = 5 it is (3+9/2+33/5)/2 = 7.05 < 8.
* d even, s = 2: (iii) gives 3+((d−1)/d)β_{d−1} and (ii) gives (3+β_{d−1}+σ_{d−1})/2. β_d is the maximum.

(i) gives the exponent 3 < β_d. So N_d(t) ≤ C_ε t^{β_d+ε}, and Theorem 3 follows as Theorem 2 does. ∎

For d = 4 and d = 6 the maximum is the first expression, 51/8 and 29/3. For even d ≥ 8 it is the second one. The values for even d ≥ 10 are not optimised: there Lemma 6 with s = 3 gives a slightly smaller exponent than s = 2 (for d = 10, 68853/4312 = 15.967… in place of 719/45 = 15.977…). For every d ≥ 3, β_d < σ_d, so the exponent is better than the one of the first note: for odd d, 6/(d+1) > 9(d−1)/(2d²). For even d, 6(d−1)/d² > 9/(2(d+1)), and 3/d + 9(d−2)/(4(d−1)²) > 9/(2(d+1)) because 3(d−2)(d+1) ≥ 2(d−1)² for d ≥ 3.

## 9. Remarks and limits

* All three theorems are conditional on the correctness of [TYZ]. We used Theorems 7.1, 7.10, 10.1 and 13.10 and the geometry of their Section 3. The long last part of [TYZ] (Part III) enters only through Theorem 13.10.
* *Another route, not needed above.* [TYZ] remark after their conjecture in Section 7.3 that a bound N^{10/3}/k² for the number of k-rich motions, k ≫ N^{2/3}, could replace their Part III. [OAI], Theorem 7.1, states such a bound. So it seems that Theorem 1 can also be obtained from Theorems 7.1 and 10.1 of [TYZ] and Theorem 7.1 of [OAI], with a power of log N in place of N^{η(N)}. We have not written this out.
* *The higher-dimensional preprint.* We looked in [OAI] for a bound for the number of coincidences in R^d, d ≥ 4. The proof there is by contradiction, for a sequence of sets with o(N^{2/d}) distances. The parts that we read (introduction, Section 2, beginning of Section 7) use this assumption in the selection of the pairs, and the "sparse cones" theorem is stated only under it. We did not find a bound for the energy of a general set in it. With an energy bound N^{4−2/d+o(1)} (and N^{3−4/(3d)+o(1)} isosceles triples) under suitable conditions, Lemma 5 would give 2/(3d) for F_d.
* For d = 3 the method is at its limit 2/9. A larger exponent needs another way to choose the subset. The upper bound is n^{1/3}.
* Spheres S^d with d ≥ 3 are not improved, because [TYZ] is about R³.
* The exponents have a loss ε, and the constants are not explicit.

## 10. What is computational

Nothing in the proof. The programs test steps: `code/check_exponents.py` (exact fractions: the main powers of N, κ, u, K in Sections 4–7 on the whole range, but not the terms with L_x in 5.1, and the recursion of Section 8 for d ≤ 600), `code/check_lemmas.py` (exact integers and fractions: formula (3.1), the count 4.2, the probability in 5.6, the cells in 5.3(b), the claims on centres and grids, the inequality for the expectation from which Lemma 5 follows, and (6.1), on small sets; the constants in (6.1) and in Lemma 5 are not tested sharply), `code/check_geometry.py` (exact fractions: the correspondence between isotropic lines, motions and flats used in 5.1 and 5.5).

## Sources opened

* [TYZ] J. Tidor, H.-H. H. Yu, D. Zakharov, *The Erdős distinct distances problem in R³*, https://arxiv.org/abs/2608.14454 (version 1; read: the introduction and outline, large parts of Sections 3 and 8, the statements that are used, and the proof of Theorem 13.1; the other proofs were not checked)
* [OAI] OpenAI, *The higher-dimensional Erdős distinct-distances conjecture*, https://github.com/openai/math/tree/main/preprints/The-higher-dimensional-Erdos-distinct-distances-conjecture-September-23-2026
* [Ch] M. Charalambides, *A note on distinct distance subsets*, https://arxiv.org/abs/1211.1776
* [LSZ] B. Lund, A. Sheffer, F. de Zeeuw, *Bisector energy and few distinct distances*, https://arxiv.org/abs/1411.6868
* [CFGHUZ] D. Conlon, J. Fox, W. Gasarch, D. G. Harris, D. Ulrich, S. Zbarsky, *Distinct volume subsets*, https://arxiv.org/abs/1401.6734
* [GK] L. Guth, N. H. Katz, *On the Erdős distinct distances problem in the plane*, https://arxiv.org/abs/1011.4105
* [QA] QuiqueAlfa, https://github.com/QuiqueAlfa/erdos-miner/tree/main/problems/1208
