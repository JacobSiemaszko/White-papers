# Counting four-colourings at a vertex of degree five: lemmas, conjectures and evidence

**Jakub Piotr Siemaszko** · 19 December 2026 · research note, not peer-reviewed · v0.1

A copy with the same content as one file: [note.pdf](note.pdf). Scripts: [scripts/](scripts/). Review reports of 14 December: [review/](review/).

> **Reader's note from the author.** This note was written by Claude, an AI model, in sessions that I directed. I am not a mathematician. I followed a few of the proofs step by step (they are named under "Provenance" at the end); the rest I cannot judge. **The note contains no proof of the four colour theorem.** It records partial results, conjectures with computer evidence, and thirty-three routes that were tried and failed. I publish it so that people who can judge it, can. Corrections are welcome as issues in this repository.


## The four colour theorem

**Theorem (Appel and Haken, 1976; Robertson, Sanders, Seymour and Thomas, 1997).** The countries of every map drawn in the plane can be coloured with four colours so that two countries with a common border always get different colours.

In graph terms: put a vertex in each country and join two vertices when their countries share a border. The result is a planar graph, and the theorem says that every planar graph has a proper vertex colouring with four colours. It is enough to prove this for triangulations, where every face is a triangle.

![The theorem · a map and its graph](figures/fig01.png)

*Figure 1. The theorem · a map and its graph*

The map on the left needs all four colours. The theorem says that no map in the plane needs a fifth.

Every known proof checks hundreds or thousands of configurations by computer. This note is about one step of the classical argument, and about what a proof without such a check would have to show.

## Summary

This note contains no proof of the four colour theorem. It studies one step of the classical argument: a vertex v of degree 5 whose five neighbours carry all four colours. It shows that Kempe's double swap of 1879 is valid exactly on the colourings called repairable below, and that two successive swaps, the second chosen after the first, succeed for every colouring except one class, the deeply locked colourings. So the theorem would follow from any bound on the size of that class by a fixed multiple of the rest. It states conjectured inequalities, each of which would give the theorem and each of which held in every case of complete enumerations: all triangulations with up to 16 vertices and all triangulations of minimum degree 5 with up to 26 vertices (conjecture J needs the minimum-degree condition from 17 vertices on). The first of them, the quarter law, is a conjecture of Dvořák and Lidický, who proved it for triangulations with up to 18 vertices; the others are variants that were not found in the literature. A second description of the same colourings, by two particles that move around the ring, turns the quarter law into a statement about winding numbers, gives a parity invariant of Kempe's rotation, and describes the classes of colourings that Kempe changes cannot unlock. Such classes exist: Righi and, independently, Ueno found them in December 2026 in triangulations with 67 and more vertices. So no argument by Kempe changes alone can prove the theorem, and the statements that this note had conjectured for single Kempe classes are false in general; the counting statements for whole vertices are not affected. The note also records thirty-three routes that fail, each with its reason. The section after this summary separates what was known from what is new here.

| Kind | Statement | Status |
| --- | --- | --- |
| Proved | Degree 4: at least half of the colourings of T − v extend to v | Elementary proof |
| Proved | Degree 5 with q ≥ 5 colours: F\_D(q) ≥ 0 | Elementary proof |
| Proved | Counting identities for the ring classes, including 2A + B = 2G\_0 + G\_1 | Elementary proof |
| Proved | A bound on the locked colourings that one recolouring frees | Elementary proof |
| Proved | C − C\_d ≤ B: only deeply locked colourings are uncontrolled | One line, from the rotation |
| Proved | Two particle moves split the colourings of T − v into cycles, the orbits. On every orbit (3 × good − bad)/5 = W + J, with W the winding number of the orbit and J its number of jumps | Elementary proof |
| Proved | Kempe's rotation step changes the type of a colouring, a parity that free moves, jumps and swaps of chains inside D keep. Every orbit has an even number of rotation steps and an even winding number | Elementary proof, from the parity lemma of Tutte and Fisk |
| Proved | A counting identity for Kempe chains. A bad colouring is locked exactly when a count of chains inside D is as large as possible, and two consecutive locked colourings of the rotation never both lack chains inside D | Elementary proof, from Euler's formula. The identity is Tutte's formula of 1969 carried over to the disc D |
| Proved | On an orbit without two consecutive locked colourings bad ≤ 3 × good. So bad ≤ 3 × good holds in every Kempe class without such a pair, in particular for every class of colourings without chains inside D | Elementary proof |
| Proved | Kempe's double swap of 1879 leaves exactly the common edges of the two particle paths with one colour at both ends. It repairs a locked colouring exactly when the two paths have no edge in common | Elementary proof |
| Proved | The winding number can be counted at one ring vertex: (3 × good − bad)/5 = g\_j + A\_j − C\_j + J\_{j+1} + J\_{j+3} for every j, on every orbit. A step is a rotation or a jump according to the parity of the number of odd-degree vertices that it encloses | Elementary proof, from the counting identities |
| Proved | Law for q colours, (q − 2)^(d−3) P(T, q) ≥ (q − 3)^(d−2) P(T − v, q): degree 4 for every integer q and degree 5 for q ≥ 5. Degree 6 for q ≥ 6 is proved only up to one polynomial identity that was verified by computer and not derived | Kempe's argument; it needs as many colours as the vertex has neighbours, so four colours at degree 5 is the first case it does not reach |
| Observed | The same law for every degree and every real q ≥ 4; after division by Tutte's golden factor q² − 3q + 1 the coefficients in powers of q − 4 are non-negative | 565,562 vertex cases, degrees 4 to 9. It would imply P(T, q) > 0 for 4 ≤ q < 5, the positivity form of the conjecture of Birkhoff and Lewis, which is open |
| Proved | Colour winding numbers on a cycle of locked colourings (the gears): every ring vertex turns once in 20 steps; the two inner neighbours of a ring vertex of degree 5 turn backwards; the degree-weighted sum of the winding numbers equals the surplus of chains of the special pair; a cycle whose pockets enclose no vertex carries on average half a chain inside D per colouring (observed for the other cycles) | Elementary proof; also checked on all 1,065 pure rotation cycles of maps with minimum degree 5 and at most 26 vertices |
| Proved | Band rule: if all five neighbours of v have degree 5 and their five further neighbours are distinct, then good = 2g₁ + 2b₁ and bad = 2g₁ + 4b₁, so the quarter law holds at v | Elementary proof; the count form of a classical reducible case (Birkhoff 1913) |
| Proved | In a minimal counterexample with two adjacent vertices of degree 5, every local colour pattern around the edge occurs in exactly half of the colourings of each class | Elementary proof; an instance of block-count reducibility, and no contradiction follows from it |
| Observed | The law for the two moves σ and ω at 25 and 26 vertices | Minimum degree 5: 405,465 and 1,504,769 vertex cases, no failure. Stretches of locked colourings on which ω does not help grow slowly, up to 10 colourings at 26 vertices |
| Conjecture | Quarter law of Dvořák and Lidický: bad ≤ 3 × good at a vertex of degree 5 | Proved by Dvořák and Lidický for triangulations with up to 18 vertices. Our enumerations: no failure in 58.0 million cases up to 16 vertices (inside their range), and none in minimum degree 5 up to 26 vertices (beyond it from 19 vertices on) |
| Conjecture | J: 2C ≤ 3B in minimum degree 5 | No failure in minimum degree 5 up to 26 vertices; fails when a vertex of degree 4 is present |
| Conjecture | F: 6C ≤ 12A + 3B + 4G\_1 | No failure on the same ranges; tight at 17 vertices |
| Conjecture | D: C\_d ≤ A + B/2, and D2: C\_d ≤ A + C\_k + G\_1/2 | No failure on the same ranges; D is tight |
| Observed | Swaps, lollipop rotations and the adaptive walk free all but a few hundredths of a percent of deeply locked colourings | A remainder stays from 15 vertices on, so this gives no proof |
| Refuted (Righi 2026) | Class law: in every Kempe class of T − v, bad ≤ 3 × good; in particular no Kempe class consists of bad colourings only; the bounds D, D2, J and F hold in every class | True in all triangulations up to 15 vertices (7.6 million vertex cases) and in minimum degree 5 up to 24 vertices. False in general: Righi's triangulations with 67, 81 and 87 vertices have a Kempe class of exactly 20 colourings, all of them bad |
| Refuted in general (Righi 2026); observed in the range tested | The law holds on smaller sets than Kempe classes: bad ≤ 3 × good on every orbit of the group generated by the particle moves and the swaps of the two ring chains R and R′, and on every orbit of the still smaller group generated by the particle moves and one swap ω along the path that joins the two particles | No failure for all triangulations up to 15 vertices (14.2 million orbits of the smaller group) and for minimum degree 5 up to 24 vertices (221,543 orbits) |

In the table, "elementary proof" means that the proof uses only counting, parity, Euler's formula and the fact that two chains in the plane cannot cross. The word describes the tools and says nothing about the strength of a statement. Every statement marked as proved is a partial result; none of them is the four colour theorem.

The open step is the same in every formulation: bound the number of deeply locked colourings at a vertex of degree 5 by a fixed multiple of the other colourings. A statement without counting, that no Kempe class of T − v consists of bad colourings only, would also have been enough. It is false: Righi (2026) and Ueno (2026) exhibit such classes. So the open step has to be a count.

## What was known and what is new

The literature was searched during the work and again on 13 December 2026; the sources are listed under "Prior work and credit". In the table below, "in this note" means: not found in those searches. Nothing in the right-hand column has been checked by a specialist, and nothing in it proves the theorem.

| Topic | Known before | In this note |
| --- | --- | --- |
| The quarter law | Conjectured by Dvořák and Lidický (arXiv 2019; J. Graph Theory 100 (2022) 84–100, doi 10.1002/jgt.22767) for 3-edge-colourings of plane near-cubic graphs; the name "quarter law" and the form for 4-colourings are our translation. They proved it for all plane near-cubic graphs with fewer than 30 vertices, by a structural argument with computer-certified cones. A near-cubic graph with n vertices corresponds to a triangulation with (n + 8)/2 vertices, so this covers triangulations with up to 18 vertices. They described the cone of ring counts with its extra ray, and showed that it expresses block-count reducibility (Cohen; Gismondi and Swart 1991) | Enumerations. For the quarter law itself those up to 18 vertices only re-check the range that was already proved; minimum degree 5 with 19 to 26 vertices goes beyond it. The conjectures J, F, D and D2, which their result does not cover |
| Kempe's argument and where it fails | Kempe (1879), Heawood (1890), Errera's map (1921), Kittell's operations (1935). The question whether Kempe changes always resolve an impasse (Tutte 1948; Tilley 2017; Wagon 2002; called open by Xie and Bowling 2026) was answered in the negative in December 2026 by Righi and, independently, by Ueno: there are triangulations with a vertex of degree 5 and a Kempe class of 20 colourings that are all bad. Locking at an edge (Tilley 2018) | The classification of the bad colourings by their free moves, the identity 2A + B = 2G₀ + G₁ (an elementary double count of Kempe chains), and the reduction of the quarter law to the deeply locked colourings. The class law, bad ≤ 3 × good in every Kempe class, was stated here as a conjecture with exhaustive evidence up to 24 vertices; it is false from 67 vertices on. The proved statements of this note about completely locked classes were tested on Righi's examples and hold there |
| Chromatic polynomials | Birkhoff and Lewis (1946): the ring relations, positivity for q ≥ 5, and their conjecture for q ≥ 4, which is open. Tutte's golden identity and vertex elimination (1970). Real chromatic roots of planar triangulations arbitrarily close to 4 (Royle) | The law for q colours at one vertex, (q − 2)^(d−3) P(T, q) ≥ (q − 3)^(d−2) P(T − v, q): proved for degree 4 and for degree 5 with q ≥ 5, with an exact identity at degree 5, and for degree 6 with q ≥ 6 up to one identity that was only verified by computer; its divisibility by the golden factor, from Tutte's theorem; observed for degrees 4 to 9 and every real q ≥ 4 |
| Parity and counts of chains | Tutte's formula for the Kempe chains of a 4-coloured triangulation and the parity of 4-colourings (Tutte 1969, Fisk 1977, Mohar and Singer 2021) | The same count in the disc D; the type of a colouring; a colouring is locked exactly when a chain count is as large as possible; no rotation of locked colourings without chains inside D; half a chain per step |
| Two particles on the ring | The objects are standard: the particles are the two single colours on the dangling edges of the dual 5-pole, and a particle move is a Kempe switch along a two-coloured path of a Tait colouring, as in the literature on multipoles and snarks (for example Nedela and Škoviera 1996). The bookkeeping by orbits and winding numbers was not found in the literature that was searched | The orbits of two particle moves; (3 × good − bad)/5 = W + J on every orbit; the same number counted at one ring vertex; the parity that separates rotation and jump; the move ω; colour winding numbers (gears) |
| Minimal counterexamples | The Birkhoff diamond is reducible (1913); block-count reducibility | The band rule in count form and the exact frequencies at two adjacent vertices of degree 5. Both are instances of the known techniques and give no new reducible configuration |
| Negative results | None found for these statements | Thirty-three natural strengthenings and routes, each tested and refuted, with the smallest counterexample found |
| The open step | The conjecture of Dvořák and Lidický; the conjecture of Birkhoff and Lewis; in gauge theory the conjecture of Kronheimer and Mrowka. The Kempe impasse question is closed: Kempe changes do not always succeed (Righi 2026, Ueno 2026) | Every formulation in this note ends at one of these known open problems. The note makes the open step precise; it does not go around it |

In short: the proved statements are partial results around a known open problem, the conjectures sharpen a known conjecture, and the open step is not new.

## The target: the quarter law at a degree-5 vertex

The four colour theorem follows from one counting inequality at a vertex with five neighbours. Notation: T is a planar triangulation, v a vertex of degree 5, D = T − v the disc left when v is removed, and P(G, q) the number of proper q-colourings of G.

**Quarter law** (our name; conjectured by Dvořák and Lidický, 2019, for 3-edge-colourings of plane near-cubic graphs; the form below is our translation). At least a quarter of the 4-colourings of T − v use at most three colours on the five neighbours of v, and so extend to v:

```math
P(T,4)\;\ge\;\tfrac14\,P(T-v,4)
```

Why this gives the theorem. A smallest non-4-colourable planar graph can be taken to be a triangulation. It has a vertex v of degree at most 5, and T − v is 4-colourable because it is smaller. Degree 3 is trivial and degree 4 is Kempe's argument from 1879. At degree 5 Kempe's argument breaks, and the quarter law replaces it: the right side is positive, so the left side is.

The law is sharp. Equality holds when D is a pentagon cut into three triangles by two chords.

### Ring patterns

The five neighbours n\_0 … n\_4 form a ring. A colouring of the ring has one of three shapes, and for each shape we count the colourings of the rest of D that match one fixed ring colouring.

![The setting · the ring of five and its ten colour classes](figures/fig02.png)

*Figure 2. The setting · the ring of five and its ten colour classes*

Each small pentagon shows the ring, top vertex n0, up to renaming the colours. In class P with index u the vertex with that index is the only one of its colour. In class B with index j the two ring neighbours of that vertex share a colour.

| Shape of the ring colouring | Count | Extends to v with 4 colours |
| --- | --- | --- |
| Three colours, n\_u is the only vertex with its colour | P\_u(q) | yes ("good") |
| Four colours, the two neighbours of n\_j share a colour | B\_j(q) | no ("bad") |
| Five different colours (needs q ≥ 5) | S(q) | no |

All three are polynomials in q. At q = 4 the value S(4) is not a count and can be negative. With

```math
F_D(q)\;=\;\sum_{j=0}^{4}B_j(q)\;-\;3\,S(q)
```

the quarter law is exactly the statement F\_D(4) ≥ 0. More generally, for every real q above 3,

```math
(q-2)^2\,P(T,q)\;\ge\;(q-3)^3\,P(T-v,q)
\quad\Longleftrightarrow\quad F_D(q)\ge 0 ,
```

because the difference of the two sides is q(q − 1)(q − 2)(q − 3)(q² − 3q + 1) · F\_D(q) (see "General-degree law"), and every factor in front of F\_D is positive for q > 3.

## Kempe's argument and the reduction to deeply locked colourings

Kempe's proof of 1879 recolours two-colour chains to free a colour for the removed vertex. This section follows that argument step by step, shows exactly where it is valid, and proves that every bad colouring it leaves over belongs to one class.

![Kempe swaps · a free move, a locked colouring and the rotation step](figures/fig03.png)

*Figure 3. Kempe swaps · a free move, a locked colouring and the rotation step*

The chains run through the map outside the ring. In the locked case each fence encloses one of the two vertices coloured b, which is what makes the single swap valid.

### In Kempe's own case split

Throughout this note colourings are counted up to renaming the four colours; equivalently, for one fixed ring colouring of each of the ten classes, added over the classes. As labelled colourings all counts are 24 times larger.

Take a bad colouring with ring colours a, b, c, d, b starting at n\_j. Kempe's two moves recolour n\_{j+2} from c to a, by swapping the a–c chain of n\_{j+2}, or n\_{j+3} from d to a, by swapping the a–d chain of n\_{j+3}. (Recolouring n\_j itself to c or to d works equally well; one convention has to be fixed, and this note uses the first.) Each move is available when that chain does not contain n\_j. Let A, B, C count the bad colourings with 2, 1, 0 moves available; C is the case where Kempe's proof fails. Let G\_k count the good colourings in which k of the two pairs of equal ring vertices are joined, that is, lie in one Kempe chain of their common colour and the colour absent from the ring. Then

```math
2A+B\;=\;2G_0+G_1
\qquad\text{(exact)},
\qquad\qquad
\text{quarter law}\iff 2C\;\le\;4A+B+3G_1+6G_2 .
```

In the 3,375 vertex cases with 7 to 11 vertices the inequality is tight in 1,505, and C never exceeds half of the bad colourings there. In larger maps it does: 20 of 38 in the 17-vertex case (A, B, C) = (2, 16, 20) that appears under conjecture F.

### Where Kempe's argument works, and what is left

Kempe's 1879 step recolours the chains at the two neighbours of the special vertex at the same time. Call a locked colouring repairable when those two chains neither meet nor touch, so that the step is valid. The step is then a bijection between the repairable locked colourings and the good colourings of type G\_0 whose corresponding chains are also apart. This is proved, and it was confirmed in every case computed.

![Kempe's error · the smallest example found by search, nine vertices, every degree at least 4](figures/fig04.png)

*Figure 4. Kempe's error · the smallest example found by search, nine vertices, every degree at least 4*

This is a real triangulation and a real colouring, found by exhaustive search (find.py). Each swap alone is valid. Done together they recolour the two ends of one edge to b, because the b–d chain and the b–c chain touch there. The colouring is locked but not repairable.

**Separation lemma.** Let D be a triangulated disc with a proper 4-colouring, and split the four colours into two pairs. Let x be a ring vertex, K its chain in the pair that contains its colour, and suppose K contains no other ring vertex. Then the two ring neighbours of x lie in one chain of the other pair.

Proof. Call a vertex black if its colour lies in the pair of x and white otherwise. Both ring neighbours y and z of x are adjacent to x and outside K, so they are white. If the ring is a triangle, y and z are adjacent. Otherwise cut the ring into four consecutive arcs: x alone, y alone, the rest of the ring, z alone. By the Hex lemma for a triangulated disc, either a black path joins the first arc to the third or a white path joins the second to the fourth. A black path from x stays inside K, and K contains no other ring vertex. So a white path joins y to z: they lie in one chain of the other pair. ∎

**Proof of the bijection.** Let the ring read a, b, c, d, b from the special vertex n\_0. K\_1 is the b–d chain of n\_1 and K\_4 the b–c chain of n\_4. A good colouring with ring a, d, c, d, c has missing colour b; write L\_1 for the b–d chain of n\_1 and L\_4 for the b–c chain of n\_4 in it.

1. Each swap is valid and the two commute. A swap of a whole chain is always proper. If K\_1 and K\_4 are disjoint and no edge joins them, swapping one changes no vertex of the other and no neighbour of the other, so the other is still a chain with the same vertices.
2. The result is good. The a–c path from n\_0 to n\_2 separates n\_1 from n\_3 and n\_4 in D, and a b–d chain cannot cross it; so K\_1 contains neither. The a–d chain from n\_0 to n\_3 separates n\_4 from n\_1 and n\_2, so K\_4 contains neither. After both swaps the ring reads a, d, c, d, c.
3. The result lies in G\_0 with chains apart. By step 1, L\_1 = K\_1 and L\_4 = K\_4 as vertex sets, so they are apart. n\_3 is not in L\_1 and n\_2 is not in L\_4, so neither equal pair is joined: the colouring is of type G\_0.
4. The inverse exists. Take a G\_0 colouring with ring a, d, c, d, c whose chains L\_1 and L\_4 are apart, and swap both. By step 1 this is proper, and the ring reads a, b, c, d, b. The b–d chain of n\_1 is still L\_1; it contains neither n\_3, by G\_0, nor n\_4, which lies in L\_4. So it meets the ring only in n\_1, and by the separation lemma an a–c chain joins n\_0 to n\_2. In the same way the b–c chain of n\_4 is L\_4 and contains neither n\_2 nor n\_1, so an a–d chain joins n\_0 to n\_3. The colouring is locked, and it is repairable because K\_1 = L\_1 and K\_4 = L\_4 are apart.
5. The two maps undo each other, because they swap the same two vertex sets.

Write C\_e for the locked colourings that are not repairable and G\_0′ for the G\_0 colourings whose chains meet or touch. The quarter law is exactly

```math
C_e\;\le\;A+G_0'+2G_1+3G_2 .
```

So Kempe's proof is correct on the repairable colourings, and the four colour theorem would follow from a bound on the colourings where his step breaks.

### The rotation (proved)

Take a bad colouring with ring colours a, b, c, d, b starting at n\_0, and suppose the a–c chain from n\_0 to n\_2 exists. That chain cuts n\_1 off from n\_3 and n\_4, so the b–d chain at n\_1 can be recoloured. The ring becomes a, d, c, d, b. The vertex whose two neighbours agree is now n\_2, and the old a–c chain is its chain back to n\_0. The mirror-image move undoes this, so the map is a bijection between bad colourings with the first chain and bad colourings with the second.

Three consequences follow at once.

- The bad colourings blocked only on one side are as many as those blocked only on the other side.
- The locked colourings, counted by C, fall into chains and cycles. A chain starts at a singly blocked colouring, passes through locked ones, and ends at a singly blocked one. A cycle consists of locked colourings only.
- The number of chains is B/2.

This is Kempe's own procedure, iterated. Each step moves the special vertex two places round the pentagon, and five steps bring it back with the colours permuted by a 4-cycle. On the fivefold-symmetric 17-vertex triangulation of Errera type, a pole has A = 10, B = 20, C = 30: ten chains with one locked colouring each, and one cycle of 20.

![The rotation at one vertex · ten chains and one cycle, counts from the 17-vertex Errera-type graph](figures/fig05.png)

*Figure 5. The rotation at one vertex · ten chains and one cycle, counts from the 17-vertex Errera-type graph*

The picture shows how 50 of the 60 bad colourings at that vertex are linked by the rotation; the ten of type A are blocked on neither side and take no part in it. It is drawn from the counts, not from the colourings themselves.

### Two chains per colouring (proved)

Call a pair n\_i, n\_{i+2} joined if its two vertices have different colours and lie in one chain of those two colours. By the Hex lemma exactly two of the five pairs are joined in every bad colouring: with ring a, b, c, d, b from n\_0, exactly one of the pairs n\_0 n\_2 and n\_1 n\_3, and exactly one of n\_0 n\_3 and n\_4 n\_2 (the pair n\_1 n\_4 has one colour and does not count). The two joining chains either cross or meet at a ring vertex, the apex of a fan. Crossing is type A. In a fan the special vertex is the apex, which is type C, or one of the two far ends, which is type B.

### A proved lemma

Among the non-repairable locked colourings, let C\_iso count those that leave the locked state under either single recolouring, and C\_one those that leave it under exactly one. Then

```math
2\,C_{\mathrm{iso}}+C_{\mathrm{one}}\;\le\;2G_0'+G_1 .
```

Proof. Let the ring read a, b, c, d, b from the special vertex n\_0. Write K\_1 for the b–d chain of n\_1 and K\_4 for the b–c chain of n\_4; the two single recolourings swap K\_1 and K\_4.

1. The left side counts pairs (colouring, single recolouring) in which the colouring is locked and not repairable and the recoloured colouring is not locked.
2. Take the recolouring of K\_1. The ring becomes a, d, c, d, b with special vertex n\_2. The a–c chain from n\_0 to n\_2 is untouched, so the new colouring is blocked on that side. Not locked means it is free on the other side, and that free move recolours n\_4 from b to c. The ring becomes a, d, c, d, c: a good colouring g, together with the pair {n\_2, n\_4} that is not joined by a chain.
3. The map from the pair in step 1 to (g, unjoined pair) is injective. The free move is undone by the bijection behind 2A + B = 2G\_0 + G\_1. The intermediate colouring is blocked on exactly one side, and that side points back to the previous special vertex, so the single recolouring to undo is determined.
4. In total, g is the starting colouring after swapping K\_1 and then the b–c chain of n\_4. This is Kempe's double recolouring, carried out in an order in which it is valid.
5. g is never a G\_0 colouring whose two chains are apart. If the two chains neither meet nor touch, undoing the first swap does not disturb the second chain, so that chain is K\_4, and K\_1 and K\_4 are apart in the starting colouring. That colouring is then repairable, which was excluded.
6. The possible targets number two for each colouring counted by G\_0′ and one for each counted by G\_1. The recolouring of K\_4 is the mirror image.

### The open core: deeply locked colourings

Everything in the quarter law except one class of colourings is now covered by proved statements, at the price of a weaker constant. Call a locked colouring deeply locked when it stays locked under both of Kempe's single recolourings, and write C\_d for their number. In terms of the rotation these are the locked colourings both of whose neighbours are locked: all points of the cycles, and the points of a chain at distance at least two from both ends.

A locked colouring that is not deeply locked has a rotation neighbour of type B. A colouring of type B is blocked on one side only, so it is the neighbour of at most one locked colouring. Hence

```math
C-C_d\;\le\;B .
```

In words: the locked colourings that are not deeply locked are at most as many as the colourings with exactly one free move. (Earlier versions of this note stated the weaker bound 2A + B, which the figure below still shows.)

The lemma above says more about the same colourings. Every locked colouring is repairable, or counted by C\_iso or C\_one, or deeply locked; a repairable one is never deeply locked, because after one of the two swaps the other is still free. With C\_k = G\_0 − G\_0′ for the number of repairable colourings this gives C − C\_d = C\_k + C\_iso + C\_one ≤ C\_k + 2G\_0′ + G\_1, which is used for D2 below.

![The reduction · four classes of bad colourings, three of them bounded](figures/fig06.png)

*Figure 6. The reduction · four classes of bad colourings, three of them bounded*

The first three rows are proved. The four colour theorem would follow from closing the fourth row with any constant.

### What the ring alone can and cannot do

Eight two-colour chains touch the ring of a locked colouring. Swapping one of them changes which ring vertex is special in four cases: K\_1 and K\_4, which give the rotation and its inverse, and the b–d chain through n\_3 and n\_4 and the b–c chain through n\_1 and n\_2, which act like a rotation step up to renaming colours. A cycle of the rotation is closed under the rotation and its inverse and consists of bad colourings only. The 20-cycle on the Errera-type graph is one. Counting that reads only ring colourings and their chains cannot do better either, because the Kempe cone contains the Petersen ray.

The other four chains leave the ring pattern unchanged when swapped, so the classical ring analysis treats them as doing nothing, but they change the colouring inside the disc. These swaps do leave the 20-cycle; see the section "One more classical swap, and where it stops".

## Candidate bounds

Four conjectured inequalities would each close the gap. None is proved. Each held in every case of the enumerations listed with it.

### Conjectures D and D2

```math
\textbf{D:}\quad C_d\;\le\;A+\tfrac12 B ,
\qquad\qquad
\textbf{D2:}\quad C_d\;\le\;A+C_k+\tfrac12 G_1 ,
```

where C\_k counts the repairable locked colourings. With the lemma in the form C − C\_d ≤ C\_k + 2G\_0′ + G\_1 and C\_k + G\_0′ = G\_0, D2 gives C ≤ A + 2G\_0 + 1.5 G\_1 and so bad ≤ 4 G\_0 + 2.5 G\_1: at least one fifth of the colourings of T − v extend to v. With C − C\_d ≤ B, D gives bad ≤ 2A + 2.5 B ≤ 5 G\_0 + 2.5 G\_1, so one sixth. Either one gives the four colour theorem. So would any bound of C\_d by a fixed multiple of the number of colourings of T − v that are not deeply locked, because in a smallest counterexample every colouring is deeply locked.

| Class tested (D and D2) | Range | Vertex cases | Failures |
| --- | --- | --- | --- |
| All triangulations | up to 16 vertices | 58.0 million | 0 |
| 4-connected | 17 and 18 vertices | 4.9 million | 0 |
| Minimum degree 5 | up to 26 vertices | 2.07 million | 0 |

D is tight on the Errera-type graph: 20 deeply locked colourings against A = 10 and B = 20.

Gadget substitution gave no failure either. Replacing a vertex of degree 5 in one triangulation of minimum degree 5 with 12 to 17 vertices by the disc of another, in all ten ways of matching the rings, gives 1,878 distinct triangulations, 928 of them with 27 vertices and so beyond the exhaustive range. On their 15,441 vertex cases the quarter law, J, D and D2 all hold, and none is tight (glue.py).

Substitution moves away from the bound rather than towards it. Measure D by the ratio 2C\_d / (2A + B), which is 1 in the tight 17-vertex case. Over the 27-vertex substituted triangulations the largest ratio is 0.22. Gluing the tight disc once more into each vertex of degree 5 of the 25 triangulations with the largest ratio gives 366 triangulations with 37 vertices and 6,930 vertex cases; the quarter law, J, D and D2 hold in all of them and the largest ratio is 0.20 (glue2.py, kstat6b.c).

### D as a matching

By the identity 2A + B = 2G\_0 + G\_1, conjecture D is the same as 2C\_d ≤ 2G\_0 + G\_1. Give every deeply locked colouring two tokens, and call a slot a pair (good colouring, ring pair of it that is not joined). There are 2G\_0 + G\_1 slots, so D says the tokens fit. A proof could be an explicit matching of tokens to slots.

On the tight 17-vertex example such a matching exists with one move per token: 40 tokens, 40 slots, all matched after one pattern-preserving swap followed by the proved pairings. On the other triangulations of minimum degree 5 the same moves do not give a matching, although D holds in every case and slots are plentiful (1,164 slots for 504 tokens at 17 vertices).

| All sizes from 17 up to | Tokens needed | Matched, swaps only | Matched, swaps and rotation, up to four steps | Matched, swaps and one path rotation |
| --- | --- | --- | --- | --- |
| 17 | 504 | 264 | 344 | 396 |
| 18 | 606 | 334 | 434 | 486 |
| 19 | 976 | 605 | 797 | 829 |
| 20 | 4,240 | 3,193 | 3,943 | 3,898 |

The deficit sits in the rigid colourings. At 17 vertices, 102 of the 252 deeply locked colourings reach no slot by swaps, and every one of them is rigid for at least two of the three colour splits, where pattern-preserving swaps do nothing. The path rotation for the split ab | cd reduces these to 32. Reaching a good colouring is not enough here: a good colouring with both pairs joined offers no slot.

With path rotations for all three colour splits, the two splits with four ring cuts closed by a cap triangle, the matched counts in the four rows rise to 496, 598, 968 and 4,214, and up to 20 vertices every deeply locked colouring reaches at least one slot. The shortfall that remains comes from colourings that reach only one slot, and from one nearly tight case at 17 vertices with 26 tokens and 28 slots, of which 22 are reached. From 21 vertices on some colourings again reach no slot: 5 at 21 vertices and 73 at 22, where 58,749 of 59,344 tokens are matched over all sizes from 17 (hall4.py, diag4.py).

Almost always all colourings of T − v form a single family under arbitrary Kempe swaps (each of the 38 cases with deeply locked colourings at 17 vertices is one family; the 647 such cases up to 20 vertices make 653 families), and D holds inside each family; this was later checked for every Kempe class up to 24 vertices (section on two particles). So the matching exists as a count in every case tested, and no rule built from the moves in this note constructs it (hall.py, hall2.py, hall3.py, diag.py, diag2.py).

### The mechanism seen in small cases

Recolouring one interior two-colour component of a deeply locked colouring, in the colours of the special vertex and its ring neighbours, usually turns it into a colouring of type A. Among all triangulations with at most 12 vertices this, or the analogous move in the other two colours, works injectively for 460 of the 487 deeply locked colourings. It is not the whole story: the remaining 27 are not reached by a single move, and some deeply locked colourings have no recolourable interior component of these kinds at all. So the bound cannot be proved inside one family of colourings that share a colour split.

### Conjecture J

A second inequality, about bad colourings only, also implies the four colour theorem. It holds at every degree-5 vertex of every triangulation of minimum degree 5 with at most 26 vertices. It does not follow from the quarter law, and it is not known to imply it.

At every vertex of degree 5 in a triangulation of minimum degree 5,

```math
2C\;\le\;3B ,
```

that is, at most three locked colourings per chain on average, cycles included.

Why it gives the four colour theorem. A smallest counterexample has minimum degree 5, and at a degree-5 vertex no colouring of T − v is good. Then 2A + B = 2G\_0 + G\_1 = 0, so A = B = 0, and the conjecture forces C = 0. But T − v has a colouring.

| Class tested | Range | Vertex cases | Failures |
| --- | --- | --- | --- |
| All triangulations | up to 16 vertices | 58.0 million | 0 |
| Minimum degree 5 | up to 26 vertices | 2.07 million | 0 |
| Errera-type towers, minimum degree 5 | 12 to 37 vertices | 6 graphs | 0 |
| 4-connected (both failures have a vertex of degree 4) | 17 and 18 vertices | 4.9 million | 2 |

Equality holds at the pole of the 17-vertex Errera-type graph. For minimum degree 5 and 18 to 24 vertices the largest value of 2C/3B is 0.78.

The two failures are a warning. Both graphs contain vertices of degree 4, so the inequality is not robust, and it may fail for larger graphs of minimum degree 5. One attempt to build such a failure, by replacing the degree-4 vertices of the 17-vertex example with icosahedral caps (38 vertices), did not produce one.

A directed search also found no failure. Simulated annealing over edge flips that keep the minimum degree at 5 was run on 20 to 30 vertices, 18 runs of 200,000 steps. At 26, 28 and 30 vertices it converged to graphs whose counts are exact multiples of the Errera pole's (10, 20, 30), where equality holds, and never went beyond. The same search aimed at the quarter law converged to exact equality at 26, 28 and 30 vertices and never beyond. A search of this kind can miss examples, so it is weaker evidence than the exhaustive counts.

Three further facts about J. In the language of fans it says that the apex is the special vertex in at most three fifths of all fan colourings, and on the Errera-type graph the share is exactly three fifths. It holds only as a total around the pentagon: taken for one position of the special vertex, or for one apex, it fails in thousands of cases. Without the minimum-degree condition the best constant in the data is 5/2 instead of 3/2: the inequality 2C ≤ 5B has no failure and is tight at the 17-vertex graph where J fails.

### Conjecture F

One inequality that implies the quarter law has no failure in any data, with or without a minimum-degree condition.

**Conjecture F.** At every vertex of degree 5 of every triangulation,

```math
6C\;\le\;12A+3B+4G_1 .
```

It implies the quarter law because of the identity

```math
4A+B+3G_1+6G_2-2C\;=\;\tfrac13\,(12A+3B+4G_1-6C)\;+\;\tfrac53\,G_1+6G_2 ,
```

whose left side is the slack of the quarter law. In terms of non-repairable locked colourings F reads C\_e ≤ A + G\_0′ + (7/6) G\_1.

| Class tested | Range | Vertex cases | Failures |
| --- | --- | --- | --- |
| All triangulations | up to 16 vertices | 58.0 million | 0 |
| 4-connected | 17 and 18 vertices | 4.9 million | 0 |
| Minimum degree 5 | up to 26 vertices | 2.07 million | 0 |

Equality with G\_1 > 0 first occurs at 17 vertices, on one triangulation of minimum degree 5, where (A, B, C; G\_0, G\_1, G\_2) = (2, 16, 20; 4, 12, 0). The constant 4/3 in front of G\_1 is fixed by that one graph. The same inequality without the G\_1 term held up to 16 vertices and failed at 17, so F may fail at larger sizes in the same way. Up to 25 vertices it is the only such graph. Annealing on 20 to 30 vertices with minimum degree 5 found no failure, and at 26 and 30 vertices it reached multiples of the same count vector.

## Conjectures with exhaustive evidence

The statements below held in every case of a complete enumeration and remain unproved. Triangulations were generated with plantri. "Main range" means every triangulation of the sphere with at most 14 vertices plus every 4-connected one with at most 17.

| Statement | Range | Vertex cases | Failures |
| --- | --- | --- | --- |
| Quarter law at degree 5 | all triangulations up to 16 vertices | 58.0 million | 0 |
| Quarter law at degree 5 | 4-connected, 17 and 18 vertices | 4.9 million | 0 |
| Quarter law at degree 5 | minimum degree 5, up to 26 vertices | 2.07 million | 0 |
| General-degree law, d = 4 to 8 | main range | 7.1 million | 0 |
| No locked Kempe class at degree 5; in every class bad ≤ 3 × good (false from 67 vertices on) | main range | 1.9 million | 0 |
| No locked Kempe class at degree 5; in every class bad ≤ 3 × good (false from 67 vertices on) | all triangulations up to 15 vertices | 7.6 million | 0 |
| No locked Kempe class at degree 5; in every class bad ≤ 3 × good (false from 67 vertices on) | minimum degree 5, up to 24 vertices | 157,874 | 0 |
| bad ≤ 3 × good on every orbit of the group generated by the particle moves and the two ring-chain swaps | all triangulations up to 15 vertices | 7.6 million | 0 |
| bad ≤ 3 × good on every orbit of the group generated by the particle moves and the two ring-chain swaps | minimum degree 5, up to 24 vertices | 157,874 | 0 |
| F\_D(q) has non-negative coefficients in powers of q − 4 | up to 11 vertices | 3,375 | 0 |
| Real-q law for d = 4 to 7 and all q ≥ 4 | up to 12 vertices | 72,771 | 0 |
| General-degree law, d = 3 to 10 (second, independent program) | all triangulations with 9 to 15 vertices; minimum degree 5 with 20 to 22 vertices | 35.5 million at 15 vertices alone | 0 |
| Law for q colours, d = 4 to 9: the quotient K(q) has non-negative coefficients in powers of q − 4 | all triangulations with 9 to 13 vertices; minimum degree 5 with 12 to 17 vertices | 565,562 | 0 |

The quarter law is sharp even in the class that matters for the four colour theorem. Among triangulations of minimum degree 5 it holds with equality at 17 vertices and again at 24 vertices.

![Computed with maxr.c on plantri output · minimum degree 5, 12 to 24 vertices, 157,874 vertex cases](figures/fig07.png)

*Figure 7. Computed with maxr.c on plantri output · minimum degree 5, 12 to 24 vertices, 157,874 vertex cases*

There is no triangulation of minimum degree 5 with 13 vertices. Between the two tight sizes the largest ratio climbs steadily, from 1.68 at 18 vertices to 3 at 24.

### General-degree law

At a vertex v of degree d, at least the share 2^(3−d) of the 4-colourings of T − v use at most three colours on the neighbours of v. In particular

```math
P(T-v,4)\;\le\;2^{\,d-3}\,P(T,4),
\qquad
(q-2)^{d-3}\,P(T,q)\;\ge\;(q-3)^{d-2}\,P(T-v,q)\quad(q\ge 4).
```

Equality holds when T − v is a d-gon cut into triangles by chords. Degree 3 is trivial, degree 4 is proved in the section "Further proved results", degree 5 is the Dvořák–Lidický conjecture. For d ≥ 6 the statement was not found in the literature searched; it may be new or folklore. The real-q form fails just below 4: at q = 3.95 a degree-4 case misses by 0.043.

**The same law for every number of colours (observed; proved in two cases, and in a third up to one identity).** For a vertex v of degree d and q colours put L\_d(q) = (q − 2)^(d−3) · P(T, q) − (q − 3)^(d−2) · P(T − v, q). For d = 5 this is q(q − 1)(q − 2)(q − 3)(q² − 3q + 1) · F\_D(q), so L\_5(q) ≥ 0 is the q-colour form of the quarter law (checked on 3,365 cases with 8 to 11 vertices, consist.py). For every d, L\_d is zero when T − v is a d-gon cut into triangles by chords, and L\_d is divisible by q² − 3q + 1: at the golden root q = φ + 1 the equation L\_d = 0 is the vertex-elimination theorem of Tutte (1970), P(T, φ + 1) = (−1)^d φ^(1−d) P(T − v, φ + 1). The factor q − 3 in L\_5 is the reason why the equivalence in the section on the quarter law is stated for q > 3. Write L\_d(q) = q(q − 1)(q − 2)(q² − 3q + 1) · K(q). In all data K has non-negative coefficients in powers of q − 4: all triangulations with 9 to 13 vertices and degrees 4 to 9 (565,405 vertex cases), and minimum degree 5 with 12 to 17 vertices (157 cases, degrees 5 to 7). That would give L\_d(q) ≥ 0 for every real q ≥ 4. At q = 4 it is the general-degree law; for d = 5, where K = (q − 3) · F\_D, it follows from the coefficient positivity of F\_D, here found again with independent programs and extended to every degree.

**Proved cases of the law for q colours.** Degree 4, every integer q: K is the number of q-colourings of D with both pairs of opposite ring vertices glued, divided by q(q − 1)(q − 2). This is the four-ring relation of Birkhoff and Lewis; at q = 4 it reads bad = (three ring colours) − 2 · (two ring colours). Degree 5, integer q ≥ 5: the section "Further proved results". Degree 6, integer q ≥ 6, up to one identity: let N\_r be the number of colourings with exactly r colours on the ring, A = N\_2 / (q(q − 1)) and M = N\_5 / (q(q − 1)(q − 2)(q − 3)(q − 4)) − 6 · N\_6 / (q(q − 1)(q − 2)(q − 3)(q − 4)(q − 5)). Then L\_6 = q(q − 1)(q² − 3q + 1) · { \[(q − 2)³ + (q − 3)²(q − 1)\] · A + (q − 2)²(q − 3)² · M }. This identity between polynomials was verified on 2,489 cases with 9 to 11 vertices (six.py) and, in the review of 14 December, on all 2,512 cases with at most 11 vertices. It has not been derived from the ring relations, so degree 6 is proved only up to this identity. M ≥ 0 for q ≥ 6 by the argument of degree 5: in a colouring with six ring colours, pairs of ring vertices joined by two-colour chains cannot cross, so at most 3 of the 9 pairs are joined (checked directly, kempe6.py). With four colours M can be negative (25 of the 2,489 cases); the law then holds only together with A. In each degree Kempe's argument needs as many colours as the vertex has neighbours. Degree 5 with four colours is the first case out of its reach.

**The law in words (two equivalent forms and two consequences; all four depend on the unproved law).** (1) In a uniformly random q-colouring of D, the expected number of colours on the ring is at most what it is for a d-gon cut into triangles by chords. Vertices inside the disc can only make the ring less colourful on average. (2) For d = 5: the expected number of pairs n\_i, n\_{i+2} with equal colours is at least (3q − 7)/(q − 2)²; with four colours this is 5/4. (3) For any k ≥ 3 vertices on the outer face of a planar graph G and a new vertex w joined to these k: (q − 2)^(k−3) · P(G + w) ≥ (q − 3)^(k−2) · P(G). With four colours this reads P(G + w, 4) ≥ 2^(3−k) · P(G, 4). The statement that the k vertices miss a colour in at least the share 2^(3−k) of the 4-colourings is stronger and is a separate conjecture. For integer q the inequality follows from the law for full rings by P(G) = P(G + e) + P(G/e), with e drawn in the outer face across a ring vertex that is not among the k (checked on 21 million subsets, sub.c). (4) Build a triangulation by adding vertices one at a time, each joined to a path of the outer cycle. The law gives one factor per step, and by Euler's formula the exponents add up to n − 3 and 0. The result is P(T, q) ≥ q(q − 1)(q − 2)(q − 3)^(n−3). Birkhoff and Lewis proved positivity of P for real q ≥ 5 and conjectured it for 4 < q < 5, which is open. At q = 4 the bound says P(T, 4) ≥ 24. So the law for real q between 4 and 5 would give the positivity form of their conjecture, P(T, q) > 0 for 4 < q < 5. Their original conjecture is a stronger statement.

**Chords and ears (proved).** If D has a chord, it splits into D₁ and D₂ with d₁ + d₂ = d + 2, and L(D) = \[L(D₁) · (q − 2)^(d₂−3) P(T₂) + (q − 3)^(d₁−2) P(D₁) · L(D₂)\] / (q(q − 1)), where T₂ is D₂ with its cone vertex. So, for integer q, the law for both parts gives the law for D (for real q this also needs P(T₂) ≥ 0 and P(D₁) ≥ 0). A ring vertex with only its two ring neighbours multiplies L by (q − 2)(q − 3). Only discs without chords need to be considered.

**Three stronger statements that are false.** (1) A second-order law for two vertices v, w of degree 5 at distance at least 3, formed from the two expressions 3 · good − bad: negative for 37 of 78 pairs at 17 vertices (second.py). (2) Adding the ring vertices one at a time: in general there is no order of the ring vertices in which every step loses at most a factor 2 (11 of 489 cases at degree 5 and 10 vertices, step2.c). (3) The Kempe count M of degree 6 with four colours, as above, and its analogue for degree 7.

### Kempe classes do not lock at a degree-5 vertex in small maps

Two colourings of T − v are in the same Kempe class when a sequence of two-colour chain swaps turns one into the other. If every class contained a colouring that extends to v, Kempe's method would always succeed after enough swaps and the four colour theorem would follow. This is false in general: Righi (2026) gives triangulations with 67, 81 and 87 vertices in which one class consists of 20 bad colourings (see the section on two particles). In the main range every class contains a good colouring, and no class has more than three bad colourings per good one. The same holds for all triangulations with at most 15 vertices and for minimum degree 5 up to 24 vertices; the section on two particles takes this up.

Tilley (2018) studied the same question at an edge instead of a vertex and found locked triangulations from 12 vertices up. So locking is real at edges and absent at degree-5 vertices on the same range. The number of swaps needed is not bounded by a small constant: 2 suffice up to 11 vertices, 3 are needed from 12, and 4 at 17 vertices (18 cases).

The table above reports exhaustive counts only. Earlier random searches were discarded after one of them missed Tilley's 12-vertex example.

## One more classical swap, and where it stops

Kempe's two moves and the rotation use two of the eight two-colour chains that touch the ring. This section looks at two others.

### The special vertex's own chain

Take a bad colouring with ring colours (a, b, c, d, b), read from the special vertex. The special vertex and its two ring neighbours lie in one a–b chain R. Swapping a and b on R keeps the ring pattern and the special vertex, so the classical ring analysis counts it as no change. Inside the disc it does change the colouring: up to renaming a and b, it swaps every a–b chain that does not touch the ring. It is an involution on the colourings with a given ring colouring. The opposite ring edge lies in a c–d chain R′, and swapping R′ is a second involution of the same kind. Operations of this kind go back to Kittell (1935).

### What the swaps do to deeply locked colourings

| Range | Deeply locked | After swapping R | Still deeply locked after R, R′ and both |
| --- | --- | --- | --- |
| All triangulations, 9 to 14 vertices | 33,501 | 31,758 have both Kempe moves free (95%) | 839, exactly those with no a–b or c–d chain inside the disc |
| All triangulations, 15 vertices | 278,345 | 260,863 have both moves free (94%) | 7,965, of which 7,739 have no such chain inside |
| Minimum degree 5, 16 to 22 vertices | 31,804 | 12,553 have both moves free (39%) | 8,445 |
| Errera-type pole, 17 vertices | 20 | 10 have both moves free | 0: the other 10 become repairable after swapping R′ |

Three things follow.

- The 20-cycle is not closed once these swaps are allowed. At the pole the two swaps match the 20 deeply locked colourings one to one with the 10 free and the 10 repairable colourings, that is, C\_d = A + C\_k at this vertex. Conjecture D is tight here, and D2 has room G\_1/2 = 10.
- Up to 14 vertices a deeply locked colouring survives the swaps only if they do nothing. This is consistent with D and D2 holding with room in small maps.
- It is not a rule that works in every case. From 15 vertices on, some deep locks survive a swap that does change the colouring (145 cases at 15 vertices), and in graphs of minimum degree 5 with 16 to 22 vertices about a quarter of the deeply locked colourings (8,445 of 31,804) stay deeply locked under both swaps.

### Rigid colourings

Call a colouring rigid if no two-colour chain lies wholly inside the disc, for any of the six colour pairs. Then every pattern-preserving swap only renames colours and the rotation is the only move left. In the dual picture the three two-colour path systems have no closed cycles, and one of them is a single path through every triangle. Rigid deeply locked colourings exist from 12 vertices on: 2, 16, 190 and 1,844 at 12, 13, 14 and 15 vertices, and 1,858 in graphs of minimum degree 5 with 17 to 22 vertices. In the 235 of them checked for this (all triangulations with 12 and 13 vertices; minimum degree 5 with 17, 19 and 20 vertices), neither neighbour on the rotation chain is rigid.

Counting the six pattern-preserving swaps and the two rotation steps as moves, the number of moves needed to leave the set of deeply locked colourings is 1 for every case up to 13 vertices, at most 2 in minimum degree 5 up to 20 vertices, and 3 at 21 vertices. It grows with the graph. No proof is known that Kittell's operations always succeed, and these counts do not supply one.

Scripts for this section: kiota2.c, explore1.py to explore6.py, graded.c and annlp.py.

## A move that is not a Kempe swap: rotating the path

For rigid colourings every swap that keeps the ring pattern does nothing. This section tests a move of a different kind on them.

### Rigid colourings are paths through every triangle

Take a bad colouring with ring colours (a, b, c, d, b) and look at the edges that join an a- or b-vertex to a c- or d-vertex. In the dual map they form one path from the ring edge after the special vertex's right neighbour to the ring edge before its left neighbour, plus closed loops around the inner a–b and c–d chains. The colouring is rigid for this pair of colours exactly when there are no loops: the path then runs through every triangle of the disc. Conversely every path through all triangles between two ring edges gives a colouring. It is good when the two ring edges are next to each other and bad when they are two apart.

### The lollipop rotation

Thomason's lollipop argument (1978) applies to such paths. Keep one end fixed. The last triangle of the path has one neighbour that is not its predecessor; that neighbour lies on the path. (This assumes that the last triangle has only one ring edge. A triangle with two ring edges, at a ring vertex without neighbours inside D, needs the usual variant in which the exit edge is switched.) Cut the path just after that neighbour and reconnect, which reverses the tail and gives a new last triangle. Repeat until the last triangle lies on the ring again. The result is a second path through all triangles with the same fixed end, and the rule applied to it leads back. So rigid colourings that share one end are paired up, with no colouring paired to itself. The partner is in general not reachable by a bounded number of Kempe swaps. On the pentagon triangulated by two chords the pairs are exactly the edges of Kempe's square.

For the other two colour pairs the corresponding edges form two paths. Gluing one triangle onto the outside of the ring joins them into a single path, and the same rotation applies. This gives six rotations for a locked colouring, two for each colour pair in which it is rigid.

### What the rotation does to rigid deeply locked colourings

| Range | Deeply locked and rigid for the split ab, cd | Partner is a good colouring | Both partners deeply locked |
| --- | --- | --- | --- |
| All triangulations, 12 to 14 vertices | 839 | 85% of partners | 0 |
| All triangulations, 15 vertices | 7,739 | 83% of partners | 4 |
| Minimum degree 5, 17 to 21 vertices | 1,831 | between 43% and 70% | 50 |

Of the 2,052 deeply locked colourings up to 15 vertices that are rigid for all three colour splits, every one has a good partner, and 2,016 have two.

### All moves together

Count as one move each of: the two rotation steps of Kempe, the nine pattern-preserving swap variants (for each of the three colour splits: all chains inside D of one pair, of the other pair, or of both), and the six lollipop rotations. Each is a one-to-one pairing where it applies, so if every deeply locked colouring had a partner outside the deeply locked set under at least one of the 17, there would be at most 17 times as many deeply locked colourings as others, and the four colour theorem would follow.

| Range | Deeply locked | Left unmoved by all 17 |
| --- | --- | --- |
| All triangulations up to 15 vertices | 311,846 | 0 |
| Minimum degree 5, 16 to 20 vertices | 2,132 | 0 |
| Minimum degree 5, 21 vertices | 5,530 | 1 |
| Minimum degree 5, 22 vertices | 24,142 | 23 |

So the statement holds in every map checked up to 20 vertices and fails from 21 on. The lollipop pairing by itself also has closed families of bad colourings: following it alternately from both ends gives cycles, and cycles without any good colouring exist from 10 vertices on. A proof along these lines would need a move whose length adapts to the map, with an argument that it must stop at a colouring that is not deeply locked. The lollipop has that form for paths; no version for colourings with inner loops was found, because undoing the absorption of a loop competes with the rotation and the pairing is lost.

Scripts for this section: lolli.py, lcycles.py, diag.py, klolli.c, kres.c and kres2.c.

### The adaptive version, tested

A forward-only version for colourings with inner loops was then built and run. It starts as the lollipop does: keep one end of the path and release the other. When the reconnection step meets an inner loop, the path absorbs the whole loop, which is an ordinary Kempe step. Otherwise it rotates as before. The walk stops when the free end reaches the ring. It is defined for every bad colouring, for all three colour pairs and from both ends, so there are six walks per colouring. It is not a pairing, because absorbing a loop is not undone by the same rule, and between 7% and 11% of the walks at 22 vertices run in a circle and never stop.

| Range | Deeply locked | All six walks end deeply locked or never stop | Also unmoved by rotation and swaps |
| --- | --- | --- | --- |
| All triangulations, 9 to 14 vertices | 33,501 | 0 | 0 |
| All triangulations, 15 vertices | 278,345 | 2 | 0 |
| Minimum degree 5, 16 to 21 vertices | 7,662 | 0 | 0 |
| Minimum degree 5, 22 vertices | 24,142 | 11 | 5 |
| Minimum degree 5, 23 vertices | 91,482 | 30 | 2 |
| Minimum degree 5, 24 vertices | 470,106 | 194 | 1 |

In graphs of minimum degree 5 with 21 to 24 vertices, about 85% of deeply locked colourings have a walk that ends at a good colouring, and 99.6% have one that ends at a colouring that is not locked. The walks are close to one-to-one: at 24 vertices, 2,165,906 end points are reached from one deeply locked colouring, 55,256 from two and 2,888 from three or more.

The remainder is small and not empty. This was the stopping point agreed for this line of attack: five times a rule built from Kempe swaps or path rotations has freed every deeply locked colouring in small maps and left some in larger ones.

Scripts: kwalk.c and kwalk2.c.

## Two particles on the ring: orbits, winding and type

The colourings of T − v can also be described by two particles on the ring. The description gives an exact form of the quarter law in terms of winding numbers, a parity invariant of Kempe's rotation, and a description of the classes of colourings that Kempe changes cannot unlock. Statements marked "proved" have complete elementary proofs below. Statements marked "observed" are computer observations and nothing more.

### The picture

Write the four colours as the elements of the Klein four-group, so that two colours can be added. Give every ring edge e\_i = n\_i n\_{i+1} the sum of its two end colours. In every colouring of D three of the five ring edges carry one value, call it x, and the other two carry the two remaining non-zero values. These two ring edges are the **particles**. The colouring is good exactly when the particles are neighbouring ring edges (they flank the ring vertex whose colour occurs once), and bad when they are two apart: in class B\_j the particles are e\_{j+1} and e\_{j+3}.

![Two particles on the ring · a good and a bad colouring](figures/fig08.png)

*Figure 8. Two particles on the ring · a good and a bad colouring*

The ring edges of the two particles are drawn thick. In the good colouring they meet at the ring vertex whose colour occurs once. In the bad colouring they lie on both sides of the ring edge opposite the special vertex.

**Particle move.** Let a particle sit on the ring edge e with value s, and put t = x + s. Start in the triangle on e and walk from triangle to triangle, crossing alternately an edge of value x and an edge of value s. The walk is forced, it never repeats a triangle, and it leaves the disc through a ring edge of value x. Because walks of this kind cannot cross each other, that ring edge is the nearest ring edge of value x on one side of e, where the other particle is skipped. Adding t to the colour of every vertex on one side of the walk gives a new proper colouring, in which the particle sits at the other end of the walk. (The two sides give colourings that differ by adding t everywhere, so they are the same colouring up to renaming colours.) Doing the same move again restores the old colouring.

A move is a **free move** if it leads from a bad to a good colouring or back, a **rotation step** if both colourings are bad, and a **jump** if both are good (the particle passes over the other particle and lands two ring edges further). For a locked colouring the two moves are the swaps of the chains K\_1 and K\_4, each followed by the swaps of all chains of the same colour split that the chain encloses. So the particle rotation and the chain rotation of the section on Kempe's argument are the same move when the chain encloses nothing, and can differ otherwise. Where the difference matters, the text says which one is meant.

![The three kinds of move · before and after, on the ring](figures/fig09.png)

*Figure 9. The three kinds of move · before and after, on the ring*

In a bad colouring a particle steps to one of its two neighbouring ring edges; the colouring decides which. Towards the other particle the result is good. Away from it the result is bad again, with the special vertex two places further round the ring. In a good colouring a particle steps away from the other one, which is a free move read backwards, or it jumps over the other one.

### Orbits (proved)

Every colouring has exactly two moves, one for each particle. The two results lie in different classes, so they are different colourings. Hence the graph whose vertices are the colourings and whose edges are the moves is a disjoint union of cycles. Call them **orbits**.

The types of this note can be read off from an orbit. A bad colouring is of type A, B or C when two, one or none of its moves are free. A good colouring is G\_0, G\_1 or G\_2 when none, one or two of its moves are jumps. Counting the free moves once from their bad end and once from their good end gives the identity 2A + B = 2G\_0 + G\_1 again. A repairable locked colouring always lies in an orbit of four colourings: G\_0, B, C, B.

Examples. Icosahedron: one orbit of 20 colourings, alternately G\_0 and A. Errera pole (17 vertices): ten orbits G\_0 B C B, one orbit of 20 locked colourings, and one orbit of 40 colourings with the pattern G\_1 G\_2 G\_1 A repeated ten times.

### Direction lemma and winding formula (proved)

Number the ring edges around the ring and give each move its displacement d: +1 or −1 for a move to a neighbouring ring edge, +2 or −2 for a jump.

**Lemma (direction).** Walk once around an orbit. Then all free moves have displacements of the same sign, and all rotation steps and all jumps have the opposite sign.

*Proof.* Put e = d for a free move, e = −d for a rotation step and e = −d/2 for a jump. It is enough to show that two consecutive moves of an orbit have the same e. The first move is made by one particle and ends in some colouring; the second is made by the other particle. Suppose the colouring in between is bad, with particles on the ring edges u and u+2, and the first move brought a particle to u. That particle came from u−1 (a rotation step with d = +1) or from u+1 (a free move with d = −1), so e = −1. The other particle then moves from u+2 to u+1 (free, d = −1) or to u+3 (rotation, d = +1), and again e = −1. The three other cases (the first particle arrives at u+2; the colouring in between is good and the first particle arrives at its left or at its right ring edge) are checked in the same way. ∎

Orient every orbit so that free moves have displacement +1. Let F, R and J be its numbers of free moves, rotation steps and jumps. When the orbit closes, the pair of particles is back on its ring edges, so the total displacement F − R − 2J is a multiple of 5 (also if the two particles have changed places, because the sum of their two positions modulo 5 is restored). Write F − R − 2J = 5W. The integer W is the **winding number** of the orbit. Counting the two moves at every colouring gives 2·good = 2J + F and 2·bad = 2R + F for the orbit. Therefore

**(3·good − bad)/5 = W + J for every orbit.**

So the quarter law says that the sum of W + J over all orbits is not negative, or in other words: rotation steps ≤ free moves + 3·jumps. Orbits of the form G\_0 B C B have W = J = 0. An orbit that consists of locked colourings only, a **pure rotation cycle**, of length L has W = −L/5.

![Four orbits and their values W + J · icosahedron and the pole of the 17-vertex Errera-type graph](figures/fig10.png)

*Figure 10. Four orbits and their values W + J · icosahedron and the pole of the 17-vertex Errera-type graph*

At the pole of the 17-vertex Errera-type graph the ten fan orbits add 0 each, the cycle of 20 locked colourings adds −4 and the orbit of 40 colourings adds 16. The sum 12 is (3 × 40 − 60)/5 for the 40 good and 60 bad colourings at that vertex.

### The type of a colouring (proved)

**Lemma (parity).** In a 4-coloured triangulation of the sphere (multiple edges allowed), the number of vertices of odd degree with colour k has the same parity for all four colours k.

*Proof.* Let F\_k be the set of triangles that do not contain colour k. Take two colours k and m and let p, q be the other two. Every edge with end colours p and q lies in exactly two triangles, and each of them belongs to F\_k or to F\_m. Every triangle of F\_k or F\_m contains exactly one such edge. So the sizes of F\_k and F\_m add up to an even number, and all four sets F\_k have sizes of the same parity. The sum of the degrees of the vertices of colour k is the number of triangles that contain colour k, which is the number of all triangles minus the size of F\_k. ∎

A Kempe change leaves two of the four colour classes as they are, so this common parity is the same for colourings that differ by Kempe changes. This is the distinction between even and odd colourings of Tutte (1969) and Fisk (1977). The lemma is theirs.

Now take a colouring of D and use the degrees that the vertices have in T. For a colour k let o\_k be the parity of the number of vertices of D that have colour k and odd degree.

- Bad colouring, ring (a, b, c, d, b) read from the special vertex n\_j. Add the two chords from n\_j. This is a triangulation of the sphere in which n\_j has one neighbour more, and n\_{j+1} and n\_{j+4} (both coloured b) one neighbour less, than in T. By the lemma o\_b = o\_c = o\_d = o\_a + 1.
- Good colouring, ring (a, b, c, b, c), colour d absent from the ring. Put v back with colour d; v has degree 5. By the lemma o\_a = o\_b = o\_c = o\_d + 1.

**Definition.** The marked colour of a colouring is the colour of its special ring vertex if it is bad, and the colour absent from the ring if it is good. The **type** of the colouring is o\_m for the marked colour m: the parity of the number of odd-degree vertices that have the marked colour.

**Theorem (type).** A rotation step changes the type. Free moves, jumps and Kempe changes of chains that do not meet the ring leave it unchanged.

*Proof.* By the two relations above, the type o\_m equals o\_k + 1 for every colour k other than the marked colour m.

Chains inside D. A Kempe change of a chain that does not meet the ring leaves the ring, and so the marked colour m, as it is. It leaves two colour classes untouched, and at least one of them is not the class of m. The type is the parity of that class plus one, so it does not change.

Reduction to one chain. A particle move adds t = x + s on one side of its walk. The walk crosses only edges of value x or s, so no edge of value t leaves the recoloured region: the region is a union of chains of the colour split that belongs to t, and the move swaps each of them. Exactly one of these chains meets the ring. For a rotation step or a free move the region contains one ring vertex; for a jump it contains two, and they are joined by the ring edge of the other particle, whose value is t. So every particle move is the Kempe change of one chain that meets the ring, followed by Kempe changes of chains inside D, and by the first step it is enough to treat the chain that meets the ring.

Rotation step from a bad colouring with ring (a, b, c, d, b): the chain is the b–d chain of n\_{j+1}. The new special vertex is n\_{j+2} with colour c, and the class of c is untouched. New type = o\_c = o\_a + 1 = old type + 1. Free move from the same colouring: the chain is the a–c chain of n\_{j+2}. The new ring is (a, b, a, d, b), which is good with c absent. The class of b is untouched, so the new type is o\_c(new) = o\_b(new) + 1 = o\_b(old) + 1 = o\_a(old), the old type. Jump from a good colouring with ring (a, b, c, b, c): the chain is the a–c chain through n\_0 and n\_4 for one particle and the a–b chain through n\_0 and n\_1 for the other. In both cases the colour d stays absent and its class is untouched. The remaining moves are mirror images of these. ∎

**Corollaries.**

1. Every orbit contains an even number of rotation steps, and its winding number W is even. (F is even because good and bad runs alternate, and 5W = F − R − 2J.)
2. A pure rotation cycle has a length divisible by 10.
3. Planarity is used. Take the Petersen 5-pole: the Petersen graph with one of its 5-cycles removed, which leaves five dangling edges. It is not the dual of a disc, but the same moves are defined on its Tait colourings, and its five colourings form one pure rotation cycle of length 5, with W = −1. (Not re-checked in the review of 14 December.)
4. In a minimal counterexample all colourings of D are locked, the rotation is a bijection from class B\_j to class B\_{j+2}, and it reverses the type. So every class contains equally many colourings of both types: if e\_j and o\_j count the colourings of the two types in B\_j, then e\_{j+2} = o\_j and o\_{j+2} = e\_j, and five steps around the odd cycle of classes give e\_j = o\_j. Hence each triangulation T/e, with e an edge at v, has equally many even and odd colourings. This alone is no contradiction: equality occurs for 1 of the 1,249 triangulations with 11 vertices and for 11 of the 7,595 with 12.

### Other forms found on the way

- **One class is enough.** By the identities between the classes, P\_j + P\_{j+2} + P\_{j+3} − B\_j has the same value for every j, namely (3·good − bad)/5. The quarter law is the statement B\_j ≤ P\_j + P\_{j+2} + P\_{j+3} for one j.
- **Lie algebra form.** Attach the five legs of the dual of D to a circle that carries a representation of sl(2). The resulting central element is Q·C² − E·C, with C the Casimir element acting as s(s+1), Q = (3·good − bad)/5 and E = (good − 2·bad)/5. On the representation of spin s, with c = s(s+1), it is a positive multiple of (3c − 1)·good + (2 − c)·bad. Spin 1/2 counts all colourings, spin 1 counts the good ones, and the limit of large spin is the quarter law. The four colour theorem would follow from non-negativity at one spin of at least 3/2 (at spin 3/2: 41·good ≥ 7·bad). The two trace formulas behind this were checked numerically. There is no proof of non-negativity. The same number is, up to a non-zero factor, the evaluation of a planar spin network: the cubic graph dual to T with spin s on the five edges around the face of v and spin 1 on all other edges. With spin 1 everywhere this is Penrose's count of the 3-edge-colourings. For a fixed planar cubic graph the evaluations for all spins are the coefficients of one rational generating function (Westbury 1998; Garoufalidis and van der Veen 2013). Evaluations of planar spin networks change sign in general, so positivity at spin 3/2 would have to come from the special form of this network.

**Drift form.** Orient every orbit as in the direction lemma, so that free moves have displacement +1 and rotation steps −1, and give each colouring the displacement d of its forward move, with a jump counted as +3 instead of −2. So d = +1 before a free move, −1 before a rotation step and +3 before a jump, and the sum of d over an orbit is 5(W + J). The quarter law for a set of orbits says that the sum of d over its colourings is not negative: on average the pair of particles drifts in the direction of the free moves. With a variable z, let U(z) be the matrix that sends each colouring c to its successor with the factor z^d(c). The cycles of U are the orbits, the slopes of its Newton polygon are the mean displacements of the orbits, and the law for a Kempe class says that the determinant of its block of U has non-negative order in z. A lattice over the power series in z that U maps into itself exists exactly when every single orbit has non-negative drift, which is false: pure rotation cycles have negative drift (from 17 vertices on), and from 21 vertices on so do some orbits that contain a good colouring. A proof of this shape needs a lattice that becomes stable only when the swaps inside D are taken into account. None is known.

### Observed, and refuted

**Escape depth (observed).** Take the 17 one-to-one moves: the two rotation steps, the nine pattern-preserving swap variants, and six lollipop moves. Count how many moves a deeply locked colouring needs to leave the set of deeply locked colourings. Deeply locked is meant here as in the first definition, with the chain rotation.

| Maps | Deeply locked | 1 move | 2 moves | More |
| --- | --- | --- | --- | --- |
| Minimum degree 5; 17 and 20 to 24 vertices | 593,144 | 592,894 | 250 | 0 |
| Glued, 27 vertices | 145,748 | 145,667 | 81 | 0 |
| Glued, 37 vertices | 1,507,913 | 1,499,918 | 7,995 | 0 |
| Glued, 47 vertices (24 maps) | 1,757,163 | 1,747,194 | 9,969 | 0 |

If a fixed number of moves were always enough, the number of deeply locked colourings would be bounded by a constant times the number of all others, and the four colour theorem would follow. Nothing of this is proved, and an earlier statement of the same kind (from bad to good in a bounded number of swaps) failed when the maps became larger.

**Orbit law (refuted).** Conjecture: every orbit that contains a good colouring has W + J ≥ 0, that is, it satisfies the quarter law on its own. True for all degree-5 vertices of the triangulations with minimum degree 5 and at most 20 vertices (19,041 orbits at 20). False at 21 vertices (two orbits, one of them without jumps: 6 good and 38 bad colourings, W = −4) and at 22 (one orbit). The quarter law itself holds in these maps, and it holds in every single Kempe class of them (the class law below).

**Maximum principle on a ring of six (no certificate).** Sliding v across a boundary triangle gives a disc with a ring of six and six ways to cut it back to a ring of five. If the quarter quantity of one cut were bounded below by a combination of the others, as a consequence of Kempe consistency on the ring of six, the quarter law would follow by a minimum argument. A linear programme finds no such certificate; the obstruction is a set of ten ring colourings that behaves like the Petersen configuration.

### A Kempe class can be completely locked (Righi and Ueno, December 2026)

Call a Kempe class of the colourings of D (colourings that can be turned into each other by swapping Kempe chains of D) **completely locked** if it contains no good colouring. In a minimal counterexample every colouring of D is bad, so every class is completely locked. Hence the four colour theorem would follow, by the usual induction, from the statement:

**No Kempe class of T − v is completely locked, for any planar triangulation T and any vertex v of degree 5.**

This is Kempe's argument of 1879 with "two swaps" replaced by "some sequence of swaps". **The statement is false.** It is the negation of a problem that Tutte posed in 1945 (published 1948), noting that its insolubility would complete a proof of the four colour conjecture. Tilley (2017) conjectured the statement under the name D-resolvability, Wagon (2002) conjectured that the Kempe–Kittell algorithm of Hutchinson and Wagon (1998) always halts, and Xie and Bowling (2026) still called the question open.

On 16 December 2026 M. A. Righi published triangulations with 67, 81 and 87 vertices, the last one internally 6-connected, and a vertex v of degree 5 at which one Kempe class of T − v has exactly 20 colourings up to colour names, all of them bad; the finite checks are certified in Lean 4. S. Ueno studied the same question independently at the same time; according to Righi he proves that a completely locked class has at least 20 colourings. Both works were produced with AI systems and, at the time of writing, have not been reviewed by a specialist. We recomputed the three classes with a program of our own (below).

The examples have 4-colourings and contain reducible configurations, so they say nothing against the four colour theorem and nothing about minimal counterexamples. What they show is that no argument that only moves colourings by Kempe changes, at an arbitrary vertex of degree 5 and from an arbitrary colouring, can prove the theorem. The quarter law and the conjectures D, D2, J and F for whole vertices are counts over all colourings of T − v and are not affected: at the vertex v of the 67-vertex example the 20 locked colourings stand against 52 million others. According to Righi, the version of Wagon's conjecture with restarts and Questions 1 and 2 of Hutchinson and Wagon remain open.

**Earlier work on the rotation (Tutte 1948).** According to Righi's account, the rotation step of this note is one of the λ-operations of Tutte's paper, and Tutte proved there that a circuit of λ-operations in a completely locked class has a length that is divisible by 10 and different from 10. The first of these is corollary 2 of the type theorem above, which is therefore not new. The second is not in this note. Tutte's paper was not seen by us.

**The statements of this note on Righi's examples (righi\_class.py, count67.c).** The proved statements of this note about a completely locked class were tested on the three classes, read from the data files of Righi's repository. All of them hold. Each class is one cycle of 20 steps of the chain rotation, and every colouring is locked. Each class B\_j contains four of the colourings, two of each type, and a rotation step reverses the type. Every chain inside D has an even number of vertices of odd degree, and K\_1, K\_4 and the two joining chains have an odd number. The counting identity for chains, the formula for the number of free moves, and the change of I(c) and I(a) by one per step hold. The balance of the chains inside D is exactly 1/2 per colouring.

The examples are extremal for the statement "no rigid rotation" below. Of two consecutive colourings of the cycle exactly one has a chain inside D, and it has exactly one. That is the smallest number of chains inside D that a locked cycle can have. According to Righi, the swaps of these ten chains are the only Kempe changes besides the rotation that change the colouring, and each joins two colourings ten steps apart; an even distance is what the type theorem requires.

At the vertex v of the 67-vertex example T − v has 52,150,284 colourings up to colour names: (A, B, C) = (6,854,868, 15,324,924, 7,162,666), of which 245,918 are deeply locked, and (G\_0, G\_1, G\_2) = (9,200,768, 10,633,124, 2,973,934). So 2A + B = 2G\_0 + G\_1 = 29,034,660 and bad = 1.29 × good. The quarter law and the conjectures D, D2 and F hold at this vertex with much room; J was not tested. The class law fails there through the one class of 20.

Tilley (2018) studies the version for an edge instead of a vertex; there locking does occur, and in every example he found the map contains a Birkhoff diamond.

**Small maps (computer search, klock.c).** No completely locked class exists for any degree-5 vertex of any triangulation with at most 15 vertices (6,591,318 cases at 15 vertices, of which 550,611 have more than one Kempe class), nor for the triangulations with minimum degree 5 and at most 24 vertices (112,977 cases at 24).

**Class law (observed in small maps, false in general; klock2.c).** In the same searches every Kempe class satisfies the quarter law on its own: bad ≤ 3 × good. This was checked for all 8.2 million Kempe classes at the degree-5 vertices of the triangulations with at most 15 vertices, and for all 170,378 classes in minimum degree 5 with at most 24 vertices. Equality is frequent; in minimum degree 5 it occurs in 2 classes at 17 vertices, 2 at 21, 11 at 22, 139 at 23 and 441 at 24. A Kempe class is a union of orbits, because a particle move is a composition of Kempe changes. The class law implies the quarter law, by adding over the classes, and it implies the statement above, because a completely locked class has no good colouring. Since that statement is false, the class law is false in general. The same law for single orbits that contain a good colouring is false from 21 vertices on (see above); pure rotation cycles violate it from 17 vertices on.

**The candidate bounds, class by class (observed in small maps, false for Righi's classes; klock4.c).** Conjectures D, D2, J and F also hold in every single Kempe class: in all 8.2 million classes of the triangulations with at most 15 vertices and in all 170,378 classes for minimum degree 5 with at most 24 vertices. For D this is Hall's condition for a matching of the deeply locked colourings to the free slots along Kempe paths of any length, because such a path stays inside one class and a class is connected. So the matching exists in every class that was tested; what is missing is a reason.

### The law on smaller sets: two moves are enough

**The law on smaller sets: orbits of a group (observed in small maps, false in general; xlaw.c).** The class law can be sharpened. Call the X pairs of a colouring the two colour pairs whose sum is the value carried by three of the five ring edges; for a bad colouring with ring (a, b, c, d, b) they are ab and cd. Each X pair has exactly one chain that meets the ring. Swapping all chains of one X pair that do not meet the ring is a bijection of the set of colourings of T − v onto itself. It is its own inverse, and the two bijections commute. Up to renaming two colours they are the swaps of the ring chains R and R′ of the section "One more classical swap". Together with the particle moves they generate a group of permutations of the colourings, and each orbit of this group is a union of orbits of the particle moves inside one Kempe class. In every case tested each orbit of the group satisfies bad ≤ 3 × good: all triangulations with at most 15 vertices (7.6 million vertex cases, 13.9 million orbits of the group) and minimum degree 5 with at most 24 vertices (157,874 cases, 208,287 orbits of the group against 170,378 Kempe classes). Neither swap can be left out: with only the swap for the X pair that contains the marked colour the law fails at 21 vertices, and with only the other one at 17 and at 24. With the swaps for all six colour pairs the orbits are the Kempe classes in most cases but not in all (at 15 vertices 7,200,757 orbits against 7,147,163 Kempe classes), and the law holds on them as well. This is an observation and nothing more. The same law for the orbits of the particle moves that contain a good colouring held up to 20 vertices and failed at 21, and in larger maps this law fails as well: Righi's classes are unions of such orbits without a good colouring.

**Two moves are enough (observed, xlaw2.c).** The group can be made smaller still. In the dual picture a colouring has exactly three two-colour paths that end at a particle: the path along which the first particle moves, the path along which the second particle moves, and the path that joins the two particles. That third path is the boundary between the ring chains R and R′. Let ω be the recolouring along it: on one side of the path the two colours of each X pair are exchanged. The particles keep their ring edges, the ring keeps its pattern, and ω is its own inverse. Write σ for the forward particle move. On every orbit of the group generated by σ and ω alone the law bad ≤ 3 × good held as well: all triangulations with at most 15 vertices (7.6 million vertex cases, 14.2 million orbits of this group) and minimum degree 5 with at most 24 vertices (157,874 cases, 221,543 orbits), without exception. In all these cases the colouring ω(c) lies in the orbit of c under the group with the two ring-chain swaps, so the new orbits are pieces of the old ones. So a stronger form of the statement, which is false in general by Righi's examples, can be stated for two permutations of a finite set: no orbit of the group generated by σ and ω consists of bad colourings only. Three sharper statements were tested and are false. The law for the cycles of the single permutation ωσ fails at 17 vertices (xlaw3.c). The law for one orbit of the particle moves together with its images under the two ring-chain swaps fails at 17 vertices (sibl.py). The two permutations define a surface for every orbit, and this surface is not a sphere. For the icosahedron its genus is 8 with the triple of permutations (σ², σ⁻¹ω, ωσ⁻¹) used in dessin.py, and 2 with the triple (σ, ω, ωσ) on the 20 colourings (review of 14 December). So the set of colourings has no planar structure of this kind.

### Three partitions, three moves and exact formulas

**Three partitions and three moves (proved).** A colouring splits the vertices of D in three ways into two colour pairs: by the X split, and by the two splits that belong to the values of the two particles. Call the partitions Π\_X, Π\_Y and Π\_Z. No triangle of D lies inside one class of such a partition, because a triangle has three colours. The move of the first particle exchanges two pairs of colours on one side of its path; this changes Π\_X and Π\_Y on that side and leaves Π\_Z as it is. The move of the second particle leaves Π\_Y as it is, and ω leaves Π\_X as it is. So each of the three moves keeps one of the three partitions and cuts the other two along one path. Along an orbit the two particles keep their values, so the same particle always keeps the same partition.

**The counting identity for a partition (proved).** Let the vertices of D be split into two sets A and B so that no triangle lies inside A or inside B. Write κ(A) for the number of components of the graph induced on A, where a component that meets the ring counts once and one that does not counts twice. Then 2·|A| − (sum of the degrees in D of the vertices of A) + 2m − 8 = κ(A) − κ(B). (In this paragraph A and B are sets of vertices, not the counts of the same name, and m is the number of vertices of D.) Proof: the induced graphs have no triangles, so by Euler's formula the number of edges inside A is |A| minus the number of its components plus the number of components of B that do not meet the ring, and the same with A and B exchanged; D has 3m − 8 edges. This is the counting identity for chains added over the two colours of a pair. For a bad colouring take in each partition the class A that contains the colour of the special vertex. Then the number 2·|A| − (sum of the degrees of A) + 2m equals 8 + 2ξ for Π\_X, and 9 − 2·lock + 2η and 9 − 2·lock + 2ζ for the other two partitions. Here ξ, η, ζ are the differences of the numbers of chains inside D of the two pairs of the split, and lock is 1 if the move of Kempe that belongs to the partition is blocked and 0 if it is free. So a lock is read off from one partition alone.

**A move shifts a pairing (proved).** Let the path of a particle move pass through the triangles τ\_1, …, τ\_{2h−1}. Each of them has one edge that the path does not cross. Before the move, the two-colour curves of the system that contains the joining path pair these edges as (start, 1), (2, 3), …, (2h−2, 2h−1), where "start" is the ring edge of the particle. After the move they pair them as (1, 2), (3, 4), …, (2h−1, end), where "end" is the ring edge on which the particle arrives. Away from the path nothing changes. The same holds for ω and the curves of a particle's system. So each move changes the other two curve systems by one shift of a pairing along a path, which is the way curve systems are composed in the Temperley–Lieb algebra. The closed curves of a system correspond one to one to the chains inside D of the corresponding split: each curve runs around one chain.

**Further checks (observed).** On the 15,441 vertex cases of the glued triangulations with up to 27 vertices the law for the group generated by σ and ω also holds (21,897 orbits). A colouring is left unchanged by ω, up to renaming colours, exactly when the joining path passes through every triangle, which means that the X split cuts D into two trees. Up to five consecutive locked colourings of this kind occur along an orbit (17 vertices), but in no case tested was a whole cycle of locked colourings of this kind (xrig.py). A potential that is a fixed linear combination of the numbers of chains inside D, the type of the colouring and the degree sum of the marked colour class does not exist: the linear programme for it is infeasible already on the triangulations with at most 11 vertices (feat.py, lp.py).

**Kempe's double swap, exactly (proved).** In the picture of the two paths the statement on Kempe's step of 1879 becomes exact. Take a locked colouring and the two paths along which its particles would move. Kempe's step recolours along both paths at once. The result has the ring pattern of a good colouring, and it is a proper colouring except on the edges that lie on both paths: exactly these edges get the same colour at both ends. The reason is short. An edge changes its value only if a path crosses it. One path exchanges the values x and y, the other exchanges x and z. An edge on one path only keeps a value different from zero. An edge on both paths has the value x and receives x + y + z = 0. The first of the three statements below is the earlier condition that K\_1 and K\_4 neither meet nor touch: two paths without a common edge have no common triangle, so the two recoloured regions are disjoint and no edge joins them, and the converse is immediate. So for a locked colouring three statements are equivalent: the two paths have no edge in common; Kempe's double swap is a proper colouring; the orbit is a fan orbit of four colourings. For the last one: if the paths share no edge, the two moves do not disturb each other, and σ² and σ⁻² give the same good colouring. Conversely, if σ²(c) = σ⁻²(c), then the second move of each particle recolours the same region as its first move would, so its path is the old path; but after the first move a common edge has the value y, and the second path only crosses edges of value x or z. Checked on 2,778 locked colourings (kempe2.py). At 17 vertices 294 of the 775 locked colourings have no common edge, 284 have one and 197 have two to seven.

**Three families through every colouring (proved).** For each of the three pairs of values, the colourings that have the same curves of this pair form a family. Inside a family the curves can be recoloured independently of each other, so a family is a cube with one coordinate for each curve. Every colouring lies in three families, one for each pair, and two different colourings have at most one family in common. A particle move stays inside the family of the pair that consists of x and the value of the particle, and ω stays inside the family of the pair y, z. Whether the move of a particle is a free move, a rotation step or a jump is the same for all colourings of its family that have the particle on the same ring edge, because the path is the same. In the family of the pair y, z the swap ω has a second description: up to renaming two colours it is the recolouring along all closed curves at once, the map of the cube that changes every coordinate (omcheck.py, 10,134 colourings).

**The winding number, counted at one ring vertex (proved).** For an orbit of the particle moves, Q = (3 × good − bad)/5 is the number of turns of the pair of particles around the ring, a jump counted as three steps forward. In the notation of the winding formula Q = W + J, and from here on "winding" means Q. A number of turns can be counted at one place. Fix a ring vertex n\_j. Let g\_j be the number of good colourings in which n\_j has the colour that occurs once on the ring, A\_j and C\_j the numbers of bad colourings with special vertex n\_j that have two free moves and no free move, and J\_k the number of jump steps between the classes P\_k and P\_{k+1}. Then for every j

Q = g\_j + A\_j − C\_j + J\_{j+1} + J\_{j+3}.

The colourings counted by g\_j and A\_j are passed forward, the locked ones backward, a colouring with exactly one free move is a turning point and does not count, and the two kinds of jump pass over this place. A second form counts steps. With R\_j the number of rotation steps between B\_j and B\_{j+2},

Q = g\_j + g\_{j+2} + J\_{j+3} − R\_j.

Both formulas follow from the counting identities and hold on every single orbit, hence on every set of orbits (ident2.py: 13,097 orbits). So the quarter law, and the law for the orbits of σ and ω, say the following for any one j, and then for all five: C\_j ≤ A\_j + g\_j + J\_{j+1} + J\_{j+3}. In words: the locked colourings with special vertex n\_j are at most as many as the colourings with the same special vertex and two free moves, the good colourings in which n\_j has the single colour, and the jumps over this place, taken together. The swap ω keeps the ring class, so it maps the bad colourings with special vertex n\_j to each other. A proof has to pair the locked colourings of this one set with the other three kinds.

**Rotation or jump: a parity (proved).** A rotation step between B\_j and B\_{j+2} and a jump step between P\_{j+3} and P\_{j+4} are two cases of one situation. In both, n\_j and n\_{j+2} lie in one two-coloured chain, and this chain cuts off a region around the ring vertex n\_{j+1} between them. The step is a rotation if this region contains an odd number of vertices that have odd degree in T, and a jump if it contains an even number. The region cut off by a free move also contains an odd number of such vertices. Reason: a path that moves a particle passes through an odd number of triangles, a path between two ring edges of value x through an even number, and by counting edges the number of triangles on a path that cuts off one ring vertex has the same parity as the number of odd-degree vertices in the region (parity.py, 44,512 steps). For example, if n\_{j+1} has even degree in T and the chain consists of its neighbours, the step is a jump. With this the second formula reads: Q is g\_j + g\_{j+2} minus a signed count of the steps between B\_j and B\_{j+2} and between P\_{j+3} and P\_{j+4}. Each such step has a chain that joins n\_j and n\_{j+2} around n\_{j+1}; it counts +1 if the chain encloses an odd number of odd-degree vertices and −1 if it encloses an even number.

**Further checks, second part (observed).** Call a locked colouring orbit-deeply locked when its two neighbours on the orbit of the particle moves are locked as well. This is not quite the deeply locked of the earlier sections, which is defined with the chain rotation: the particle move also swaps the chains that the ring chain encloses, and that can change whether the neighbour is locked. In the maps with minimum degree 5 and 17 vertices there are 266 orbit-deeply locked and 252 deeply locked colourings; conjectures D and D2 and all tables before this section use the earlier definition. Every orbit-deeply locked colouring reaches a colouring that is not orbit-deeply locked by at most five applications of σ, its inverse and ω: 642,807 such colourings in the maps with minimum degree 5 and 17 to 24 vertices, and 160,420 in the glued maps with up to 27 vertices (xlaw4.c). For 94% of them one application is enough. The single permutation ωσ is not enough: it has cycles without a good colouring (2 at 17 vertices, 9 at 21, 5 at 22; xlaw3.c). A potential that is a fixed linear combination of the lengths of the three paths, the numbers of their common edges, the sizes of the recoloured regions and the chain numbers does not exist either (feat2.py, lp2.py: infeasible on the triangulations with 9 and 10 vertices).

**Where the law has room (observed).** Orbits of the particle moves alone with more than three times as many bad as good colourings are rare: 2, 2, 5, 5 and 52 of them in the maps with minimum degree 5 and 17, 21, 22, 23 and 24 vertices. Not all of them are cycles of locked colourings: one orbit at 21 vertices has 6 good and 38 bad colourings and no jump. In every one of these cases the orbit of σ and ω that contains such an orbit satisfies the law with a wide margin. Its value of Q is at least 12, 12, 17, 39 and 40 for these numbers of vertices, and at least 208 in the glued maps with up to 27 vertices (xlaw5.c, xlaw6.c, bigorb.py). So in the tested range the law for σ and ω holds with equality only on orbits in which every orbit of the particle moves has equality by itself, and the dangerous orbits are never close to the bound.

### Orbits with negative winding and their neighbours

**The open step concerns only the orbits with negative winding (proved).** By the formula above, inside one orbit of the particle moves the locked colourings with special vertex n\_j can be paired with the payers of the same place (colourings with two free moves, good colourings with n\_j single, jumps over the place) like opening and closing brackets along the orbit. If the winding Q of the orbit is not negative, every locked colouring finds a partner and Q payers are left over at each of the five places. If Q is negative, exactly −Q locked colourings are left over at each place. So the law for σ and ω is the statement that the windings of the particle orbits inside one orbit of σ and ω add up to at least zero, and all the difficulty sits in the rare orbits with negative winding.

**The neighbours of an orbit with negative winding (observed).** Call two particle orbits neighbours when ω sends a colouring of one to the other. In all cases computed, an orbit with winding −k has neighbours whose windings add up to at least 3k, and for all but one of them to at least 4k: the 66 such orbits in the maps with minimum degree 5 and 17 to 24 vertices, and the 14 in the glued maps with up to 27 vertices (xlaw7.c). The neighbours of such an orbit are almost never negative themselves (4 of the 52 orbits at 24 vertices and 2 of the 14 in the glued maps have a negative neighbour). So in the tested range the compensation is found one step of ω away. In the examples looked at closely the neighbours with large winding owe it to jumps, and a jump is the even twin of a rotation step by the parity rule above.

**The winding number, counted at one cut (proved).** Count instead the steps between the places of n\_j and n\_{j+2}. Let N\_CC be the number of rotation steps from B\_j to B\_{j+2} between two locked colourings, and N\_BB the number of those between two colourings that each have a free move. Then, on every orbit and for every j, Q = A\_j + A\_{j+2} + N\_BB − N\_CC + J\_j + J\_{j+1} + J\_{j+3}. A rotation step with a free move at one end is cancelled by that free move. So only the rotation steps between two locked colourings have to be paid, and if for one j there is no such step, the law holds (cut.py: 13,097 orbits).

### Locks: crossing chains, lock bits and shortcuts that fail

**Two lock chains cross inside the region of the step (proved).** Take a rotation step between two locked colourings c and c′, with special vertices n\_j and n\_{j+2}; it recolours a region around n\_{j+1}. In c the special vertex n\_j is chained to n\_{j+3}, in c′ the special vertex n\_{j+2} is chained to n\_{j+4}. The ends of these two chains alternate around the ring, so the chains must meet in a vertex. A vertex has one colour in each colouring, the two chains use disjoint pairs of colours, and c and c′ differ only inside the recoloured region. So the common vertex lies inside that region and changes its colour. In particular the region of a rotation step between two locked colourings never consists of the ring vertex alone, and both outer chains enter it (cut.py: 1,202 such steps). Along a run of locked colourings the chains of consecutive steps therefore interlock: the chain of step i−1 and the chain of step i+1 cross inside the region of step i.

**Lock bits (proved).** Give every colouring two bits, one for each particle: the bit is 1 when the move of the particle is a rotation step (bad colouring) or a jump (good colouring). In both cases this means that the two ring vertices next to the passed ring vertex are joined by a chain. A bad colouring with bits 0, 1, 2 in total is of type A, B, C. Write P for the particle that σ moves and Q for the other one. The bit of P in c and the bit of Q in ω(c) are read off from the same system of curves, the one of the pair x and the value of P, cut along the path that joins the particles. So the surplus of locked over doubly free colourings with special vertex n\_j, C\_j − A\_j, is the sum over these colourings c of (bit of P in c) + (bit of Q in ω(c)) − 1, a quantity that needs one system of curves per colouring.

**A ring vertex with two colours around it (proved).** If some colouring of a Kempe class has only two colours on the neighbours in D of a ring vertex m, the class contains a good colouring. Reason: m can take either of the two other colours. If m has even degree in T, or if the two ring vertices away from m do not use both remaining colours, one of the two choices leaves at most three colours on the ring. Otherwise both choices are bad colourings joined by a rotation step whose region is m alone, and by the statement on two lock chains above they cannot both be locked, so one of them has a free move.

**Four shortcuts that fail (observed).** Each of the following would have closed the open step, and each is false in the maps with minimum degree 5. (1) Every Kempe class contains a colouring with two colours around some ring vertex: true up to 17 vertices and at 19 and 20, false in 8 of 164 classes at 18 vertices, 7 of 2,947 at 21, 46 of 10,016 at 22 and 193 of 33,337 at 23; the exceptions are small classes, a few of them with locked colourings that Kempe's double swap does not repair (h1.c). (2) Along a run of locked colourings the image under ω is soon unlocked: the longest stretch of consecutive locked colourings whose images under ω are all locked has 5, 2, 3, 5, 6 and 8 colourings at 17 to 22 vertices. It never fills a whole cycle, but there is no fixed bound (xwin.c). (3) Swapping chains inside D of the pair formed by the colour of the special vertex and the doubled colour, or of the complementary pair, always produces a colouring that is not locked: false for 82 of 568 such families at 17 vertices and 1,522 of 27,844 at 20 (xfam.py). (4) A lock that survives every swap in the family of the other particle is carried by the chains that meet the ring: false for 144 of 1,300 locks at 17 vertices, because the two halves of one chain inside D can both close the lock (rigid.py).

### Towers of pentagonal rings and gears

**Towers of pentagonal rings (band rule proved; orbits observed).** Take two poles and k rings of five vertices, consecutive rings joined by a band of ten triangles. This map has 5k + 2 vertices, and k = 3 is the 17-vertex map with the locked 20-cycle. The band rule: suppose all five neighbours of v have degree 5 and their five further neighbours are distinct. Then these form a second ring around a smaller disc D₁. Let g₁ and b₁ count the colourings of D₁ with three and with four colours on that second ring. Every colouring of D₁ has exactly two continuations that are good at v, and in addition two bad ones if it is good on its own ring and four bad ones if it is bad (list colourings of a pentagon, two cases by hand). So good = 2g₁ + 2b₁, bad = 2g₁ + 4b₁ and Q = (4g₁ + 2b₁)/5 > 0: at a vertex of degree 5 whose neighbours all have degree 5 the quarter law holds with room to spare. This is the count form of a classical fact, since such a vertex lies in a Birkhoff diamond (Birkhoff 1913). For the towers the rule gives (good, bad) = (10, 10), (40, 60), (200, 320), (1040, 1680), … with ratio tending to the golden ratio. Among the towers with up to seven rings, negative σ-orbits occur only for an odd number of rings (17, 27, 37 vertices) and all have Q = −4: the pure 20-cycles at 17 vertices, and longer orbits with 60 to 420 colourings in which locked runs are separated by a few open colourings. Along every locked run of every negative orbit the images under ω alternate strictly between locked and type A, so the alternation seen at 17 vertices persists with period two in the larger towers. The type A images of a negative orbit of length ℓ all lie on one neighbouring orbit, of length 1.5ℓ + 10, with ℓ + 10 good colourings and Q = ℓ/2 + 6. For the 20-cycle this partner is the pattern G₁, G₂, G₁, A ten times: two rotation steps correspond under ω to a free move, two jumps and a free move. In the colourings of the cycle every ring of the tower except the innermost is a bad ring, and passing to the next ring inwards is the same as one rotation step: the colouring is a helix, and a rotation step shifts it by one ring (tow.py, tow2.py, partner.py, fam.py).

**The layers are not the cause (observed).** A minimal counterexample is internally 6-connected: apart from the rings around single vertices of degree 5 it has no separating cycle of length at most 5, so it contains no tower. Negative σ-orbits nevertheless occur in internally 6-connected maps of minimum degree 5: none up to 20 vertices, 2 at 21, 3 at 22 (two of them pure 20-cycles) and 4 at 23 (filter6.c). There the images under ω show no period along a locked cycle (for example locked, A, locked, A, locked, locked, locked, A, …), some colourings are fixed by ω, and some are mapped into the same cycle. The longest stretch of locked colourings with locked image under ω keeps growing slowly: 5, 2, 3, 5, 6, 8, 9 at 17 to 23 vertices, and 9 and 10 at 25 and 26 vertices among the maps that have negative orbits. The law for the orbits of σ and ω was extended to minimum degree 5 with 25 and 26 vertices (405,465 and 1,504,769 vertex cases) without a failure. The smallest value of Q on an orbit that contains a negative σ-orbit is 16 and 12 there, so the margin does not grow with the number of vertices. From 25 vertices on there are pure rotation cycles of length 60, and from 26 of length 40.

**Gears: colour winding numbers on a locked cycle (proved).** Along a run of rotation steps the pair X, which splits the colours into {s, t} and {u, w}, is one and the same pair of actual colours. Put the four colours on a square in the order t, w, s, u, so that the two classes of X are its diagonals. A rotation step recolours the pocket of the moving ring vertex, and every vertex of the pocket moves one step along the square: forward if its colour lies in the class of the special colour, backward otherwise. On a pure rotation cycle each vertex x therefore makes a whole number w(x) of turns. (i) Every ring vertex makes exactly one turn per 20 steps of the cycle: four times it is the only ring vertex of the pocket, and each time it moves forward. (ii) For neighbours x and y, w(x) − w(y) is the number of times x overtakes y minus the number of times y overtakes x, where x overtakes y when both lie in the pocket and y has the colour to which x moves; a vertex that moves forward overtakes all its neighbours of that colour. (iii) A ring vertex is never overtaken, so its neighbours inside D turn at most as often as it does; by the crossing lemma it overtakes at least one of them at each of its four moves. (iv) If a ring vertex has degree 5 in T, exactly one of its two neighbours inside D is overtaken at each move, so their winding numbers add up to −2 in 20 steps. If all five ring vertices have degree 5, every vertex of the second ring makes exactly one turn backwards: the pattern +1, −1, 0, 0 of the towers is forced by the first band alone. (v) w(x) = (B − W)/4, where B and W count the steps at which x lies in the class of the special colour and in the other class; all steps of the cycle are counted, whether x moves or not. (vi) Summing the split identity over the cycle gives: the sum over all vertices x of (2 − deg x) · w(x) equals the sum over the steps of ξ, where deg is the degree in D and ξ is the number of chains inside D of the pair {s, t} minus the number of chains inside D of the pair {u, w}. All six statements were also checked on every pure rotation cycle up to 26 vertices (1,065 cycles, windall.py).

**Half a chain per step (proved for pockets that enclose nothing).** Let η be the number of chains inside D of the pair {s, u} minus that of {t, w}, and ζ the same for {s, w} and {t, u}, in the roles of each colouring. For a rotation step between locked colourings c and c′ whose pocket is a single chain that encloses nothing, ξ(c) + ξ(c′) + ζ(c) + η(c′) = 1, and always ζ(c′) = η(c), because the step does not change the partition for the pair {s, u}. Summed over a pure cycle of P steps this gives Σ (ξ + η) = P/2. For pockets that enclose something, half of a correction is added: 2 − deg summed over the enclosed vertices of colour s, minus the same sum for colour u. On 997 of the 1,065 cycles the sum is exactly P/2; on the others it lies between 6 and 14 per 20 steps (chainsum.py). So a locked cycle whose pockets enclose nothing carries chains inside D, with Σ (ξ + η) equal to half a chain per colouring; for the other cycles this is observed, not proved. Because ξ and η are differences of chain numbers, the sum is a lower bound for the number of chains that contain the special colour. These are chains whose swap changes nothing on the ring; ω swaps those of the pair {s, t}. A cycle of colourings without any chain inside D is impossible in every case, by the consequence "no rigid rotation" below. One natural sharpening is false: Σ ξ alone is positive on all 136 cycles up to 25 vertices (between 6 and 18 per 20 steps) but equals −2 on two of the 929 cycles at 26 vertices. There the chains belong to the pairs {s, u} and {s, w}, and the number of colourings in one cycle that ω leaves fixed rises to 9 of 20.

**The ring data as a flow (proved; a repackaging of the five-ring relation).** Take the five ring edges as the vertices of a tournament with arcs k+1 → k and k → k+2. Each colouring has its two particles on two ring edges. Let the arc k+1 → k carry the number of good colourings with particles on those two edges (the class P\_{k+1}) and the arc k → k+2 the number of bad ones (the class B\_{k−1}). The five-ring relation says exactly that this is a circulation: P\_k + B\_{k−1} = P\_{k+1} + B\_{k+2} for every k (flowcheck.py, 3,365 discs). The twelve directed cycles of this tournament are the twelve extreme rays of the cone of non-negative ring vectors: five triangles (pinches, Q = 1), five 4-cycles (fans, Q = 0), the pentagon (wheel, Q = 3) and the pentagram (the Petersen ray, Q = −1). The σ-orbits cut the circulation into closed walks, the particle at the tail of the arc being the one that moves, and a pure rotation 20-cycle is the pentagram four times. The quarter law says that the circulation can be cut into directed cycles without the pentagram.

### Chains inside D: what is proved about a completely locked class

**What the results of this section say about a completely locked class.** All its orbits are pure rotation cycles, so their lengths are divisible by 10. Every class B\_j contains the same number of its colourings, half of each type. Its counts are a multiple of those of the Petersen configuration. Every Kempe chain that does not meet the ring contains an even number of vertices of odd degree, and each of the chains K\_1 and K\_4 and the two chains that join n\_j to n\_{j+2} and to n\_{j+3} contains an odd number. (The last two statements hold for every locked colouring; they follow from the proof of the type theorem.) None of this is a contradiction, and none can be found this way: such classes exist (Righi 2026), and all of these statements were checked on them.

**A counting identity for chains (proved).** Take a colouring of D and a colour k. Let p(k) be the number of Kempe chains of the three colour pairs that contain k, and q(k) the number of chains of the three other pairs that do not meet the ring. Let V\_k be the set of vertices of colour k and m the number of vertices of D. Then

**p(k) − q(k) = 2·|V\_k| + m − (sum of the degrees in D of the vertices of colour k).**

*Proof.* Fix a second colour l. The vertices of colours k and l induce a plane graph. Its components are the chains of the pair {k, l}. Each of its independent cycles surrounds exactly one chain of the complementary pair that does not meet the ring, and every such chain is surrounded in this way. By Euler's formula the number of edges between V\_k and V\_l is |V\_k| + |V\_l| − (chains of {k, l}) + (chains of the complementary pair that do not meet the ring). Adding this over the three colours l gives the sum of the degrees of the vertices of colour k. ∎

For a triangulation of the whole sphere with n vertices this identity is due to Tutte (1969): there every chain is counted, and the right-hand side is 2·|V\_k| + n − 3 minus the sum of the degrees. The identity above is the same count in the disc D. Euler's formula is used as in Grinberg's theorem on Hamiltonian circuits. Checked on 30,969 pairs of a colouring and a colour without exception (psi.py).

**Consequence: no rigid rotation (proved).** The right-hand side depends only on the set V\_k, so it does not change under a Kempe change of a colour pair that does not contain k. In a locked colouring with ring (a, b, c, d, b) the numbers of chains that meet the ring are known: one for each of the pairs ab, ac, ad, cd and two for each of bc, bd. Put I(k) = (chains of pairs containing k that do not meet the ring) − (chains of the other pairs that do not meet the ring). If a locked colouring and the next colouring of the chain rotation (the swap of K\_1 alone) are both locked, the step exchanges b and d, the classes of a and c stay as they are, the colour c becomes the colour of the new special vertex and a takes the place that d had. Comparing the identity before and after the step gives: I(c) goes up by 1 and I(a) goes down by 1. In particular the two colourings cannot both be free of chains inside. (Without chains inside D the chain rotation and the particle rotation are the same move, so this holds for both.)

So in a planar map a rotation of locked colourings always has Kempe chains inside D that can be swapped: the rotation steps are never the only Kempe changes that are available. In the Petersen configuration they are the only ones; the proof uses Euler's formula for the disc, so it uses planarity. Such a swap need not lead out of the locked class: in Righi's examples the swaps of these chains stay inside the same cycle of 20 colourings, and no sequence of swaps unlocks.

![The open step · what is proved about a cycle of locked colourings and what is missing](figures/fig11.png)

*Figure 11. The open step · what is proved about a cycle of locked colourings and what is missing*

(The figure was drawn before Righi's examples were known. What it calls missing is now known to be false in general.) On the left the five locked colourings of the Petersen configuration, where nothing but the rotation can be done. On the right a rotation cycle in a planar map: of two consecutive colourings at least one has a chain inside D, and swapping it is a further Kempe change.

**Runs of locked colourings (proved).** Walk around an orbit that contains a good colouring. The bad colourings come in runs between two free moves. A run is a single colouring of type A, or it has the form B, C, …, C, B with some number ℓ ≥ 0 of locked colourings between two colourings of type B. Good runs and bad runs alternate, so there are equally many of both, and every good run has at least one colouring. Hence bad ≤ (2 + L) × good on the orbit, where L is the largest number of consecutive locked colourings.

**Corollary.** If no two consecutive colourings of an orbit are locked, the orbit satisfies bad ≤ 3 × good, with equality exactly for the orbits G\_0 B C B, repeated any number of times. By the consequence above, this covers every orbit all of whose colourings are free of chains inside D. So the class law is true for every Kempe class in which no two consecutive colourings are locked, and in particular for every class of colourings without chains inside D. A violation of the quarter law needs runs of at least two locked colourings, and each such pair needs a chain inside D.

**What remains (observed, klock3.c, classorb.py, runs.py).** The cases with more than one Kempe class at 18 to 24 vertices (minimum degree 5) have 12,504 classes besides the largest class of each case. In 11,078 of them no two consecutive colourings are locked, so for these the class law is proved. None of the 12,504 classes contains an orbit that violates the quarter law on its own. In the largest classes long runs are common; a run of 21 locked colourings occurs at 21 vertices. All 595 classes with equality at 17 to 24 vertices (alltight.py) consist of orbits that are tight one by one and have no jumps: G\_0 B C B repeated up to five times, G\_0 A G\_0 B C C C B once or twice, G\_0 A G\_0 B B G\_0 B C C C C B, and at 17 vertices one orbit of 24 colourings with a run of nine locked colourings. Long runs do not need many chains inside D: at 17 vertices there are runs of five locked colourings with 1, 0, 1, 0, 1 chains inside D, and no swap of these chains unlocks. None of these classes is large: the largest has 384 colourings, and 419 of them are a single orbit G\_0 B C B. At 24 vertices the one case in which the quarter law itself holds with equality has 100 classes, each of them a single orbit of this kind.

**The number of free moves as a count (proved).** For a bad colouring with ring (a, b, c, d, b) the pairs ac and ad have one chain meeting the ring when the corresponding free move is blocked and two when it is open. Putting this into the identity for the colour a of the special vertex gives

**number of free moves = 2·|V\_a| + m − 3 − (sum of the degrees in D of the vertices of colour a) − I(a).**

So a bad colouring is locked exactly when I(a) takes the largest value that the class V\_a allows. A Kempe change of a chain inside D of one of the pairs bc, bd, cd leaves V\_a as it is; applied to a locked colouring it can never raise I(a), and it unlocks exactly when it lowers I(a). In a completely locked class no such change ever lowers it. Averaged over a completely locked class, the identity also fixes the balance of the chains inside D: (chains of ab − chains of cd) + (chains of ac − chains of bd) = 1/2, counting only chains that do not meet the ring. (Reason, supplied in the review of 14 December: the chain rotation is a bijection of the class, and for it the step identity of the section on gears holds without a correction term.)

The formula was checked on 12,232 bad colourings without exception (freemove.py).

**The same formula for good colourings (proved).** Take a good colouring with ring (a, b, c, b, c) and let d be the colour that is absent from the ring. The particle on the ring edge between the vertices coloured a and b makes a free move exactly when the two ring vertices of colour b lie in different b–d chains, and the other particle makes a free move exactly when the two ring vertices of colour c lie in different c–d chains. So the pairs ad, bd and cd have 3 + (number of free moves) chains that meet the ring, and the identity for the colour d gives: number of free moves = 2·|V\_d| + m − 3 − (sum of the degrees in D of the vertices of colour d) − I(d). With the marked colour of the definition of the type (the colour of the special vertex of a bad colouring, the absent colour of a good one) one formula therefore holds for all colourings. Checked on 11,134 good colourings (psiorb.py).

**Which swaps unlock (observed, unlock.py).** The degree-5 vertices of the triangulations with minimum degree 5 and 17 to 20 vertices have 23,622 locked colourings. One swap of a single chain inside D unlocks 16,329 of them (69%). For the other 7,293 no single swap inside D unlocks. Chains of each of the six colour pairs unlock in some cases and not in others, and this includes chains that consist of one vertex. So no rule of the form "swap a chain of this colour pair" can work, and one swap inside D is not always enough.

The scripts for this section are listed in the table of scripts at the end of the note.

## What a proof still needs

A proof has to use planarity in a second way, beyond the fact that two chains cannot cross. This section states where that need comes from and which shapes a conceptual proof could take.

### The exact rule at degree 5 has a minus sign

At q = 4, a vertex v of degree 2, 3 or 4 can be removed by an exact rule with non-negative terms: P(T) = 2 P(T − v), P(T) = P(T − v), and P(T) = P(D/{n\_0 = n\_2}) + P(D/{n\_1 = n\_3}). Positivity of the count passes through each of them.

At degree 5, let T\_k be T with the edge v n\_k contracted, and T'\_j be T with both edges v n\_{j−1} and v n\_{j+1} contracted. Then, for every k,

```math
P(T,4)\;=\;P(T'_k,4)+P(T'_{k+2},4)+P(T'_{k+3},4)-P(T_k,4).
```

Proof. Count ring classes. The colourings of T'\_j are those of classes B\_j, P\_{j+2} and P\_{j+3}. The colourings of T\_k are those of classes B\_k, B\_{k+2}, B\_{k+3} and P\_k. The right side then equals the sum of the five P\_u, which is P(T,4) per ring class. This is elementary and not claimed as new.

No rule with only plus signs exists among fillings of the pentagon: the data of the wheel is an extreme ray of the cone B\_j ≥ 0, P\_u ≥ 0. The quarter law is the inequality that would stand in for the missing rule.

### Two more forms of the quarter law

Both are exact restatements, obtained by the same class count.

```math
\sum_{k=0}^{4}P(T_k,4)\;\le\;2\sum_{j=0}^{4}P(T'_j,4)
\qquad\text{and}\qquad
\mathrm{Tait}(G^{\star})\;\le\;3\,\mathrm{Tait}(G).
```

In the second, G is the cubic dual of T, and G⋆ is G with the five outer edges of the pentagonal face of v re-attached in the order 0, 2, 4, 1, 3. Tait(G) is a quarter of the number of good colourings and Tait(G⋆) a quarter of the number of bad ones. G⋆ is not planar. The Petersen graph is the pentagonal prism twisted this way: 30 Tait colourings become 0. The identity was checked on the icosahedron and on 400 triangulations with 11 vertices (twist.py).

![The star twist · pentagonal prism and Petersen graph](figures/fig12.png)

*Figure 12. The star twist · pentagonal prism and Petersen graph*

The five spokes are the same in both graphs. Only the order in which the inner cycle meets them changes.

So the quarter law says that a planar graph keeps at least a third of the Tait colourings of its twisted version. Chain arguments cannot see the difference: on the ring of five, the Petersen data satisfies every constraint they impose.

### Shapes a conceptual proof could take

Each makes positivity of the count visible. None is available at q = 4 today.

| Shape | Example | State at q = 4 |
| --- | --- | --- |
| A square | Tutte's golden identity (1970): P(T, φ + 2) = (φ + 2) φ^(3n − 10) P(T, φ + 1)² for a triangulation with n vertices, from which Tutte concluded P(T, φ + 2) > 0 | No analogous identity is known |
| A dimension | [Kronheimer and Mrowka](https://arxiv.org/pdf/1508.07205): an instanton homology space for each web (a trivalent graph embedded in space), which for planar webs is non-zero exactly when the graph has no bridge; for planar webs its dimension is [at least the Tait count](https://arxiv.org/pdf/1710.05002) | Equality is conjectured and open. A [2022 preprint by Zhuang](https://arxiv.org/pdf/2202.13091) claims it; the authors' [2025 paper](https://arxiv.org/pdf/2505.02755) proves it for an SU(3) variant and still states the original as a conjecture. [Boozer](https://arxiv.org/pdf/2304.07659) showed that the combinatorial stand-in is a different functor |
| An inequality that carries induction | The quarter law | Conjecture; see the summary |

Sources for the middle row were read on 12 December 2026.

### Where the open part sits

**What Kempe's count gives with four colours, and where the open part sits (proved).** With five or more colours the count behind the law (see "Degree 5 with five or more colours" below) is an exact identity. For every integer q ≥ 5, q(q − 1)(q − 2)(q − 3)(q − 4) · F\_D(q) = λ(q) + Σ (2 − number of joined diagonals). Here λ(q) counts the pairs formed by a colouring with four ring colours and a colour e that is not on the ring, such that the two ring vertices of equal colour are joined by a chain of their colour and e. The sum runs over the colourings with five ring colours; at most two of the five diagonals are joined there, so both terms are non-negative. Call the right-hand side G(q). It is a polynomial with G(4) = 0, and the quarter law is the statement G′(4) ≥ 0. Written out by the number of extra colour classes, G′(4) is the alternating formula with acyclic orientations of the section "Identities valid for every q", so this is a restatement and not a new route. With four colours the same count gives exactly one identity, 2A + B = 2G₀ + G₁: the free moves of bad colourings against the moves from good colourings to bad ones. Locked colourings do not occur in it. The whole unproved part is the inequality C − A ≤ G₀ + 2G₁ + 3G₂ for the number C of locked colourings. With five or more colours nothing corresponds to them.

**Two adjacent vertices of degree 5 in a minimal counterexample (derived; a statement about block counts; only partly re-checked in the review of 14 December).** Let T have no 4-colouring while every smaller triangulation has one, and let v and n₀ be adjacent vertices of degree 5. Every colouring of T − v is then bad and locked, and the five classes B\_j have the same size β. Let y₁ and y₂ be the two neighbours of n₀ other than v, n₁ and n₄, with y₁ next to n₁. Two colours never suffice around a ring vertex, so in each class only two colour patterns of the pair (y₁, y₂) are possible, and a rotation step carries patterns to patterns in a fixed way. Following the five steps shows that each of the two patterns occurs in exactly half of the colourings of each class, and that along a rotation cycle the pattern at n₀ has period 10. In particular y₁ and y₂ each make exactly one turn backwards in 20 steps. In symmetric form: contract the edge between v and n₀. The six vertices n₁, n₂, n₃, n₄, y₂, y₁ around the new vertex form a hexagon coloured with three colours. Of the ten possible patterns exactly six occur, each in β/2 colourings: the pattern abcabc, the three patterns in which exactly one pair of opposite vertices has equal colours, and two of the six patterns abacab, those with the single colour at n₄ and at n₁. The other patterns would leave two colours around v or around n₀. Among the colourings in which n₀ is the special vertex, half have n₁ and n₄ as the only equal opposite pair, and there the two lock chains run side by side; the other half have the pattern abcabc, and there the lock chains cross. The rotation at n₀ acts on the same colourings. On the first half the two rotations are inverse to each other. On the second half their results differ exactly by the exchange of the two colour pairs on everything that lies outside both pockets, the lock chain included. All of this concerns the colourings of the hexagon only. It is an instance of block-count reducibility in the sense of Dvořák and Lidický, and it gives no contradiction: the counts are consistent, also for three mutually adjacent vertices of degree 5.

**Where planarity enters beyond the ring (proved), and why totals do not see it.** In a locked colouring the path of the first particle joins the ring edges j+1 and j, and the path of the second joins j+3 and j+4. These ends do not interlace, so in a planar disc the two paths cross an even number of times. They meet only along common edges, and they cross at a common edge exactly when its two triangles have the same Heawood sign, that is, when the two vertices opposite to that edge have different colours. This is the condition under which the edge can be flipped without spoiling the colouring, a signed flip in the sense of Eliahou and of Gravier and Payan. In the Petersen 5-pole, which has the ring data of a disc with locked colourings only, the same two paths have interlaced ends and cross an odd number of times. So this parity separates planar discs from the Petersen 5-pole colouring by colouring, and it cannot be read off from the ring. It is a fact about two moves at once: the common edges are exactly where the double swap of Kempe's original argument fails. We found no count over single colourings that sees it. The total number of crossings between the curves of two colour pairs is not such a count: in the cases computed its parity depends only on the ring colouring and the triangles at the ring edges, and is the same whether the colouring is locked or not, while the number itself varies (at 10 vertices three colourings with the same ring data have 0, 0 and 4 crossings). An earlier version of this note wrongly said that the number itself is fixed by the ring data.

**Why the identities found here do not close the open step.** Every identity in this note (the split identities, the chain identities, the gear statements, the parity of pockets) holds on pure rotation cycles, and such cycles exist in triangulations that do have 4-colourings, from 17 vertices on. So the identities are consistent on a single locked cycle. A contradiction could only come from the hypothesis of a minimal counterexample, that every colouring at every vertex of degree 5 is locked, and we found no combination of the identities that uses this hypothesis to produce one. The other way is to exhibit a colouring that is not locked. There are three sources for such a colouring, and none of them is available at present. The first is a sequence of Kempe changes; by the examples of Righi and Ueno this cannot work for an arbitrary vertex and an arbitrary colouring. The second is induction on smaller maps: with four colours every reduction at a vertex of degree 5 has a term with a minus sign, and the positivity that would repair this is of the kind conjectured by Birkhoff and Lewis; the positivity of the coefficients of F\_D in powers of q − 4 is a local statement of that kind. The third is an inequality for the count vectors of discs that block counts do not imply; the quarter law is the first of these. What this note contributes is the precise form of the open step, the proved cases and identities around it, and the list of tested statements, true and false.

Signed counts: the locked colourings cancel (proved; checked at 3,427 vertex cases, namely all triangulations with at most 11 vertices and minimum degree 5 with 12, 14 and 16 vertices, signed.py). Let S be the Heawood sum of a colouring of D: the number of inner triangles whose three colours run one way round, minus the number whose colours run the other way. S is odd. Put τ = +1 if S ≡ ±1 (mod 8) and τ = −1 if S ≡ ±3 (mod 8). A rotation step changes τ and every other move keeps it, so τ is, up to a fixed sign, the type of the parity lemma written with Heawood's signs (the form already checked with hmod4.py). For a bad colouring of class B\_j it is the parity of Tutte (1969) in the triangulation obtained by contracting the path n\_{j+1} v n\_{j+4}. Write \[X\] for the number of colourings in X with τ = +1 minus the number with τ = −1. A move that holds one particle is its own inverse. A rotation step joins two bad colourings of opposite sign, and a free move joins a bad and a good colouring of equal sign. Counting the ends of these steps gives \[B\] + 2\[C\] = 0 and 2\[A\] + \[B\] = 2\[G\_0\] + \[G\_1\], hence \[bad\] = \[G\_0\] + \[G\_1\]/2. In the signed count the locked colourings are fixed by the other types; only their plain number C is open.

For a minimal counterexample this gives again corollary 4 of the type theorem: every class has equally many colourings of both signs, which is a necessary condition and no contradiction. S itself is defined up to sign. With the sign fixed by the ring colouring so that S ≡ 3 (mod 4) for every bad colouring (the factor κ in heawood\_step.py), a rotation step changed S by ±4, ±12, ±20, ±28 or ±36 in the cases checked, so no rule fixes the size of the change.

## Further proved results

Three statements have complete elementary proofs. None is claimed as new; the second is close to results of Birkhoff and Lewis (1946).

### 1. Degree 4: at least half of the colourings extend

Let v have degree 4 and let X\_k be the number of 4-colourings of T − v with exactly k colours on the ring n\_0 n\_1 n\_2 n\_3. Then

```math
X_3 \;=\; X_4 + 2X_2 ,
\qquad\text{hence}\qquad
\frac{X_2+X_3}{X_2+X_3+X_4}\;\ge\;\tfrac12 .
```

Proof. In a triangulated disc with ring colours a, b, c, d exactly one of two things happens: n\_0 and n\_2 are joined by a chain coloured a and c, or n\_1 and n\_3 are joined by a chain coloured b and d. This is the Hex lemma. If n\_0 and n\_2 are not joined, recolour the chain at n\_2 and the ring becomes a, b, a, d. That map is a bijection between 4-colour rings and those 3-colour rings whose repeated pair is not joined through the fourth colour. A 3-colour ring whose repeated pair is joined has its other pair cut apart, and recolouring there gives a 2-colour ring. Each 2-colour ring arises exactly twice, once for each of the two splits of the four colours into pairs that separate the two ring colours.

### 2. Degree 5 with five or more colours

For every integer q ≥ 5 and every planar D with the ring on its outer face, F\_D(q) ≥ 0. So the q-colour form of the quarter law holds for q = 5, 6, 7, …

Proof. Take a colouring with five different ring colours. Look at the five pairs n\_i, n\_{i+2}, each with its own two colours. Two pairs that follow each other use four different colours and their ends alternate around the ring, so planarity forbids both being joined by two-colour chains. At most two of the five pairs are joined, so at least three are not. Recolouring a fixed end of one unjoined pair (say n\_{i+2} to the colour of n\_i) gives a ring with four colours. Each four-colour ring is reached from at most q − 4 five-colour rings, one per unused colour. Counting gives

```math
3\,S(q)\;\le\;\sum_{j}B_j(q)\qquad(q=5,6,7,\dots).
```

The same count at q = 4 is empty, because no colouring has five ring colours. That is the whole difficulty.

### 3. Identities valid for every q

```math
P_u \;=\; B_{u+2}+B_{u-2}-S ,
\qquad
P(T,q)\;=\;\sum_{i=0}^{4}P(D_i,q)+(q-5)\,P(T-v,q).
```

The first is the five-ring relation of Birkhoff and Lewis in this note's normalisation. In the second, D\_i is D with n\_i and n\_{i+2} glued together. Two more follow from standard chromatic-polynomial identities, with the ring held fixed and U, I ranging over sets of interior vertices:

```math
F_D(4)\;=\;\sum_{U}(-1)^{|U|}\,\mathrm{AO}(D[U])\,F_{D-U}(5),
\qquad
\sum_{I\ \text{independent}}F_{D-I}(4)\;=\;F_D(5)\;\ge\;0 .
```

AO counts acyclic orientations. The second formula says the quarter law holds on average over all ways of deleting an independent set of interior vertices.

## Other exact forms of the quarter law

Each statement below is equivalent to the quarter law for the same disc D. All equivalences were checked numerically on 3,375 cases (7 to 11 vertices); none of the statements is proved.

### As chromatic values of planar graphs

With D\_i the disc D in which n\_i and n\_{i+2} are glued together,

```math
4\sum_{i=0}^{4}P(D_i,4)\;\ge\;5\,P(D,4).
```

### After removing small interior vertices

At q = 4 an interior vertex of degree 3 can be deleted without changing F\_D. An interior vertex x of degree 4 splits the problem into two smaller ones:

```math
F_D(4)\;=\;F_{D'}(4)+F_{D''}(4),
```

where D′ and D″ are D − x with one or the other pair of opposite neighbours of x glued. So a smallest disc that violates the law has all interior vertices of degree at least 5. (D′ and D″ can have two ring vertices glued or no colouring at all, so the induction runs over planar graphs with five marked outer vertices, not over triangulated discs.)

The same holds for short separating cycles: a smallest counterexample has no triangle or 4-cycle with vertices inside, and no 5-cycle with two or more vertices inside. Reason: the vectors (B\_0, …, B\_4; S) allowed by non-negativity of all ten counts form a cone with 12 extreme rays. Eleven are pieces with at most one inner vertex (five pentagons with two ring vertices merged, five pentagons triangulated by two chords, and the wheel), and the twelfth is the Petersen ray. The quarter law removes exactly the Petersen ray. A piece inside a 5-cycle that obeys the law is therefore a positive combination of the eleven small pieces, and each of them gives a smaller disc. The decomposition can be written down by hand; it is a fractional vertex cover of a 5-cycle. This is the analogue for a ring of five of a lemma of Dvořák and Lidický, who prove for their extremal graphs with outer length 7 that there is no essential edge cut of size at most five (arXiv:1907.04066). The derivation here uses their description of the cone, was done on 12 December and is not claimed as new.

### Why the q ≥ 5 proof does not transfer

F\_D is a polynomial that is non-negative at 5, 6, 7, … and, in all data, has non-negative coefficients around q = 4. A proof of that coefficient positivity would finish the four colour theorem. It is a local statement of the kind that Birkhoff and Lewis conjectured in 1946; their conjecture is still open.

## A formula over circuit double covers

For a planar cubic graph, the number of proper 3-edge-colourings is a signed sum over all its circuit double covers. This was derived in the session and checked on all 23 cubic graphs dual to triangulations with at most 8 vertices. It was not found in the literature in this form; no priority is claimed and no written proof is given here. It is closely related to known properties of the Penrose polynomial, and may be a restatement of them: for a plane cubic graph the Penrose polynomial at 3, and up to the factor (−1/4)^(|V|/2) at −2, counts the 3-edge-colourings (Penrose 1971; Aigner 1997), and Ellis-Monaghan and Moffatt (2013) write the Penrose polynomial of a plane graph as a sum of chromatic polynomials of twisted duals. This relation was pointed out in the review of 14 December and has not been worked out.

A circuit double cover of a cubic graph G is a set of circuits that contains every edge exactly twice. These are exactly the face boundaries of the embeddings of G in closed surfaces in which every face is bounded by a circuit. For such a cover C let K\_C be the graph whose vertices are the circuits, two being adjacent when they share an edge. Write P for the chromatic polynomial and Tait(G) for the number of proper 3-edge-colourings, which is a quarter of the number of 4-colourings of the dual triangulation.

```math
\sum_{C}P(K_C,-2)\;=\;(-4)^{|V(G)|/2}\,\mathrm{Tait}(G)
\quad(G\ \text{planar}),
\qquad\qquad
\sum_{C}P(K_C,3)\;=\;\mathrm{Tait}(G)
\quad(\text{every cubic }G).
```

The second identity is elementary: a 3-edge-colouring is the same thing as a double cover by two-coloured cycles together with a 3-colouring of those cycles. The first is where planarity enters. The term of an embedding has sign +1 or −1 according to the parity of its Euler genus, and its size counts acyclic orientations of the dual graph with a compatible labelling by two values. The planar embedding contributes the value at −2 of the chromatic polynomial of the dual triangulation.

Equivalently, with Z the sum over all even subgraphs of the product of edge variables, the coefficient of the product of all squared edge variables in 1/Z² equals (−4)^{|V|/2} Tait(G). The ingredients are Penrose's theorem that all 3-edge-colourings of a planar cubic graph carry the same sign, the generating function for spin-network evaluations, and the expansion of an inverse power of an independence polynomial into heaps.

The four colour theorem says this sum never vanishes for a bridgeless planar graph. The planar term alone does not decide it: for stacked triangulations with 8 or more vertices the negative terms outweigh it.

## Routes that fail, with reasons

Thirty-three approaches were tested and closed. Each row gives the concrete obstruction, so the route need not be tried again in the same form.

| Route | Idea | Why it fails |
| --- | --- | --- |
| Kempe cone | Derive the law from all linear inequalities that Kempe-chain counting forces on ring counts | The cone for ring size 5 has a 12th ray, the Petersen ray, with no good colourings. Adding all Kempe constraints for larger rings up to size 10 still allows extendable share 0 |
| Closed family | Find a family of count vectors containing all discs, closed under gluing, where the law holds | Kempe constraints plus the general-degree law are not closed: merging two legs of a 6-ring piece can give share 0 |
| Charging rule | Move weight from bad to good colourings by a uniform rule that reads only the ring and its chains | The linear program is infeasible in all four variants tested |
| Swap depth at most 3 | Show every bad colouring reaches a good one within 3 swaps | False: depth 4 occurs at 17 vertices |
| Locked colourings paid by free ones | Prove 2C ≤ 4A + B, which uses bad colourings only and implies the quarter law | True in all 58.0 million cases up to 16 vertices. False at 17, 25 and 26 vertices, in graphs of minimum degree 5 |
| Vertex-deletion induction | Law for D − x plus positive correlation at x gives the law for D | 43 of 797 small pieces have no usable vertex x |
| Product law for several holes | Carry the slack through a hierarchy of inequalities with several deleted vertices | The sharp product law fails for pairs (36 of 927 at up to 9 vertices), and its valid scale shrinks as holes are added |
| Any corrected linear hierarchy | Replace the product law by another fixed linear family closed under re-inserting a vertex | Comparing coefficients, closure forces every member to be at least as strong as the product law, which is false. This excludes formal linear inductions of this shape and nothing more |
| Positive reducibility | Write the count for a configuration as a positive combination of counts for smaller fillings, so reducible configurations give sign-free recursions | In 1,309 fillings this works exactly when some interior vertex has degree ≤ 4. The single 5-vertex, the 5–5 pair, the 5–5–5 triangle and the Birkhoff diamond all fail |
| Meaning of the coefficients | If the coefficients of F\_D in powers of q − 4 counted something, the constant term would be non-negative | This is a local statement of the Birkhoff–Lewis kind, and it is open. Written out from the exact identity for five or more colours, the constant term is the alternating formula with acyclic orientations |
| Forced frequencies at a small configuration | In a minimal counterexample the rotation steps force exact frequencies of local colour patterns; look for a system with no solution | For two and for three mutually adjacent vertices of degree 5 all frequencies are 1/2 and consistent. The method sees only the ring of the configuration: it is block-count reducibility |
| A count that feels the crossing parity | The two particle paths of a locked colouring cross an even number of times in a planar disc and an odd number of times in the Petersen 5-pole | No such count was found. The total number of crossings between the curves of two colour pairs has, in the cases computed, a parity fixed by the ring data, and it takes the same values on locked and unlocked colourings. The parity of the two paths is a fact about pairs of moves |
| Degree-weighted identities with Euler's formula | Sum the gear identity over all vertices of degree 5, as in discharging | All these identities hold on locked cycles of maps that have 4-colourings, so on their own they give no contradiction. No way was found to bring in the hypothesis that every colouring is locked |
| Graded quarter law | Grade colourings by the degree of the colouring map to the tetrahedron and ask for the law with a quantum integer in place of 3 | Negative coefficients already at 7 vertices; 16 of 100 cases at 9 vertices |
| Invariant modulo 3 | Show the number of colourings up to permutation is never divisible by 3 | It is divisible by 3 for 2 of the 14 triangulations with 8 vertices |
| Flow technique from the 2026 cycle double cover proof | Lift a nowhere-zero flow and solve a linear system for vertex potentials | The system is always solvable on planar graphs, but the four colour theorem needs the step from 8-flows to 4-flows and the target is not closed under the lift |
| Sign-reversing pairing for S(4) | Cancel the negative part of S(4) against the positive part by an involution | The two sides are equal in size in simple cases (224 against 224), leaving nothing to compare with the B\_j |
| A potential that some swap always improves | Find a quantity (number of two-colour chains inside the disc, sizes of the two blocking clusters, and eight others) that a swap can always improve until the lock opens | Each one fails. No swap increases the number of inner chains for the 6 deeply locked colourings at 9 vertices; the size potentials fail in graphs of minimum degree 5 with 17 to 20 vertices |
| Quarter law graded by inner chains | Ask for the law separately among colourings with the same number of inner chains of the colour pair that splits the ring into two blocks | Fails at 8 vertices for one inner chain and at 10 vertices for none |
| Induction on one inner 5-vertex with Kempe constraints on the annulus | Derive the law for D from the laws for the ten smaller pieces that refill the hole of an inner degree-5 vertex, using every Kempe constraint between the hole and the ring | The linear program (14,763 boundary colourings, 85,698 chain variables) has optimum −0.6. A mixture of two products of the Petersen ray and the wheel meets every hypothesis and breaks the conclusion |
| One canonical move always suffices | Show that every deeply locked colouring has a partner outside the deeply locked set under one of 17 one-to-one moves (rotation, pattern-preserving swaps, lollipop rotations) | True for all triangulations up to 15 vertices and minimum degree 5 up to 20. False for 1 colouring at 21 vertices and 23 at 22 |
| Lollipop cycles | Show that following the lollipop pairing from both ends always reaches a good colouring | False: cycles of four bad colourings exist at 10 vertices, and 15 discs with 12 vertices have rigid bad colourings but no rigid good one |
| Adaptive path walk | Extend the lollipop to all colourings: absorb an inner loop when the path meets it, otherwise rotate; six walks per colouring, of any length | Not a pairing, and a remainder stays: 2 colourings at 15 vertices; 11, 30 and 194 at 22, 23 and 24 vertices in minimum degree 5 (5, 2 and 1 when rotation and swaps are added) |
| Orbit law | Every orbit of the two particle moves that contains a good colouring satisfies the quarter law on its own (W + J ≥ 0). | True up to 20 vertices (minimum degree 5), false at 21: an orbit with 6 good and 38 bad colourings, no jumps, W = −4. Orbits with a good colouring can wind backwards. |
| Maximum principle on a ring of six | Slide v across a boundary triangle and show that the quarter quantity has no negative local minimum, using only Kempe consistency on the ring of six. | A linear programme finds no certificate. Ten ring colourings that satisfy every Kempe condition give −10 at one cut and at least 0 at the other five; they behave like the Petersen configuration. |
| Even and odd colourings never balance | A minimal counterexample forces equally many even and odd colourings in every contraction T/e at a degree-5 vertex. If that never happened, the theorem would follow. | It does happen: 1 of the 1,249 triangulations with 11 vertices and 11 of the 7,595 with 12 have equally many of both. |
| Kempe changes always unlock (class law) | Every Kempe class of T − v contains a good colouring, so some sequence of Kempe changes always frees a colour; more strongly, bad ≤ 3 × good in every class | False. True in all triangulations up to 15 vertices and in minimum degree 5 up to 24 vertices. Righi (2026) and Ueno (2026) give triangulations with 67 and more vertices and a class of exactly 20 colourings, all bad; certified in Lean 4 and recomputed here (righi\_class.py) |
| Long runs need many chains | A long run of consecutive locked colourings forces many chains inside D, and swapping them gives many unlocked colourings in the same Kempe class. | False. Of two consecutive locked colourings one needs a chain inside D, but no more than that: at 17 vertices runs of five locked colourings have 1, 0, 1, 0, 1 chains inside D, and swapping them leads to locked colourings again. |
| Nested pockets | The region cut off behind the blocking chain around one ring vertex shrinks or grows steadily along the rotation, which would give a quantity that moves in one direction. | False. The pocket around the same ring vertex five steps later was never nested with the earlier one (1,602 comparisons at 17 to 19 vertices); the pocket sizes along a run repeat with period four. |
| Wrapping number of the disc | A colouring maps the disc D onto the surface of a tetrahedron. Use the number of times it wraps around as a quantity that Kempe changes keep or move in one direction. | The only topological invariant of such a map with fixed boundary is its degree, and Kempe changes keep the parity of the degree (Tutte, Fisk) and, in the cases computed, nothing more of it. That parity is the type of this note. The degree itself moves in both directions: the signed number of triangles changes by up to 34 in one move at 17 and 18 vertices, and good and bad colourings take the same values. |
| Sharper forms of the group law | The law bad ≤ 3 × good holds on the orbits of the group generated by the particle move σ and the swap ω. Make the set smaller: the cycles of the single permutation ωσ; or one orbit of the particle moves with its images under the ring-chain swaps; or use that the orbit forms a sphere. | All three are false. Cycles of ωσ violate the law at 17 vertices (14 cycles). The sum over one orbit and its swapped images is negative for 71 orbits at 17 vertices. The surface defined by σ and ω is not a sphere (genus 2 or 8 for the icosahedron, depending on the triple of permutations used). The compensation happens across the whole orbit of the group, not near a single orbit of the particle moves. |
| Phase-weighted sum counted in two ways (after the AI-written, not peer-reviewed proof of Barnette's conjecture in the OpenAI collection, 2026) | Barnette's conjecture (every 3-connected cubic bipartite planar graph has a Hamiltonian cycle) asks, in dual form, for a pairing of the triangles whose shared edges contain no cycle; the four colour theorem asks for one whose shared edges contain no odd cycle. The proof of Barnette's conjecture cancels every candidate with a cycle by a rotation that reverses a sign, and shows that the weighted sum is not zero because every cycle has charge exactly one | The cancellation carries over: with the sign τ all rotation steps cancel in pairs. The second half does not. A rotation step changes the normalised Heawood sum by ±4, ±12, ±20, ±28 or ±36, so there is no unit charge; the cycles of a cubic graph that is not bipartite have no orientation; and even and odd colourings can be exactly balanced (11 vertices). The sum can then vanish without contradiction |
| Heawood signs with prescribed winding numbers, as a flow problem | Heawood (1898): T is 4-colourable exactly when the triangles can be signed +1 or −1 with every vertex sum divisible by 3. Fix the winding number w(v) at every vertex; the condition becomes exact, sum = 3w(v), and a 3-colouring of the medial graph is an orientation with prescribed circulation round every face, which for 3-colourings is a flow problem with a Hall-type criterion | The Gauss law holds, but the existence step does not follow. Every triangular face of the medial graph has circulation ±3 on three edges, so every such face is a saturated cut: the flow criterion has no slack and only restates Heawood's condition. Choosing the signs is an exact cover by triples, not a matching, so neither Hall's theorem nor a sum over pairs of states applies |

### The algebraic obstruction in one paragraph

Write a candidate inequality for a graph G with a set S of deleted vertices as a fixed linear combination of the numbers P(G − R, 4), R ⊆ S. Ask that the inequality for (G, S) follows from the inequalities for (G, S ∪ x) and (G − x, S) plus non-negative counts. Comparing coefficients shows that the weights for S ∪ x are bounded above, entry by entry, by the weights for S tensored with (1, −μ). Starting from weight 1 on the empty set, every member is then at least as strong as the product law. Since the product law is false at the sharp constant, no formal linear induction of this shape exists. The argument treats the numbers P(G − R, 4) as free non-negative variables, so it excludes nothing else. It suggests that a proof must use information beyond counts on a fixed set of rings.

## Prior work and credit

The central conjecture and most of the framework are other people's. This note rediscovered them before finding the sources, and claims no priority for any of it.

| Source | What comes from it |
| --- | --- |
| [Z. Dvořák and B. Lidický, Coloring count cones of planar graphs](https://arxiv.org/abs/1907.04066), arXiv:1907.04066 (2019); J. Graph Theory 100 (2022) 84–100 | The quarter law as a conjecture (stated for 3-edge-colourings), the cone of ring counts with its twelfth ray, and the fact that the four colour theorem is equivalent to no planar piece lying on that ray. The names quarter law, Kempe cone and Petersen ray are ours. They proved the law for all plane near-cubic graphs with fewer than 30 vertices, which covers triangulations with up to 18 vertices. They also give computer-certified cones that contain the count functions for outer faces up to length 8, reduce any counterexample to a smaller one with outer length 7, and prove that a smallest such graph has no essential cut of five or fewer edges and at least 28 vertices. The description of the ring-5 cone by 11 rays plus the Petersen ray, and the reduction to pieces without short separating cycles, are theirs |
| [G. D. Birkhoff and D. C. Lewis, Chromatic polynomials](https://www.ams.org/journals/tran/1946-060-00/S0002-9947-1946-0018401-4/S0002-9947-1946-0018401-4.pdf), Trans. Amer. Math. Soc. 60 (1946) 355–451. | The ring relations, the theorem P(T, q) > 0 for q ≥ 5 and the still-open conjecture for 4 ≤ q < 5. The paper was not read in full; the form of the ring relations used here was not compared with the original |
| [Hušek and Šámal, Exponentially many circuit double covers (2026)](https://arxiv.org/abs/2607.24724) | The planarity criterion in terms of solvable flow systems |
| Expositions by [Oum](https://arxiv.org/abs/2607.16356) and [Geelen](https://arxiv.org/abs/2607.15399) (2026) | The flow-and-potential technique of the 2026 AI-found proof of the cycle double cover conjecture |
| G. Brinkmann and B. D. McKay, Fast generation of planar graphs, MATCH Commun. Math. Comput. Chem. 58 (2007) 323–357; the program [plantri](https://users.cecs.anu.edu.au/~bdm/plantri/). | The generator used for all exhaustive enumerations |
| [I. Kittell, A group of operations on a partially colored map](https://projecteuclid.org/journals/bulletin-of-the-american-mathematical-society/volume-41/issue-6/A-group-of-operations-on-a-partially-colored-map/bams/1183498239.full), Bull. Amer. Math. Soc. 41(6) (1935) 407–413. | The swaps of chains that touch the ring of a degree-5 vertex that cannot be coloured, including the pattern-preserving ones used in the section on one more swap. No proof is known that they always succeed |
| A. G. Thomason, Hamiltonian cycles and uniquely edge colourable graphs, Ann. Discrete Math. 3 (1978) 259–268. | The lollipop argument: paths through all vertices with a fixed start are paired up by rotations. Used here on rigid colourings |
| W. T. Tutte, On chromatic polynomials and the golden ratio, J. Combin. Theory 9 (1970) 289–296; W. T. Tutte, More about chromatic polynomials and the golden ratio, in Combinatorial Structures and their Applications, Gordon and Breach, 1970, pp. 439–453. | The first paper has the vertex-elimination theorem and the golden inequality, \|P(T, φ + 1)\| ≤ φ^(5−n). The golden identity is attributed to the second; that reference was not seen and its details were not verified. Together they give the one case where positivity of the chromatic polynomial of every planar triangulation has a short proof |
| [P. Fendley and V. Krushkal, Tutte chromatic identities from the Temperley–Lieb algebra](https://arxiv.org/abs/0711.0016), Geom. Topol. 13 (2009) 709–741. | A modern account of the golden identity and of Tutte's identities at φ + 1, and their source in the Temperley–Lieb algebra. Only the abstract and introduction were read |
| W. T. Tutte, Chromatic sums for rooted planar triangulations II: the case λ = τ + 1, Canad. J. Math. 25 (1973) 657–671, doi 10.4153/CJM-1973-066-8. | States the vertex-elimination theorem as Theorem 1.1, with the proof in the 1970 paper above: P(T, τ²) = (−1)^m τ^(1−m) P(T\_v, τ²) for a vertex v of valency m. The law for q colours of this note is zero at this value of q for that reason. |
| G. D. Birkhoff, The reducibility of maps, American Journal of Mathematics 35 (1913) 115–128. | Four vertices of degree 5 forming a diamond cannot occur in a minimal counterexample. A vertex of degree 5 whose five neighbours have degree 5 lies in such a diamond; the band rule is the count form of that special case. |
| S. Eliahou, Signed diagonal flips and the four color theorem, European Journal of Combinatorics 20 (1999) 641–647. S. Gravier and C. Payan, Flips signés et triangulations d'un polygone, European Journal of Combinatorics 23 (2002) 817–821. | Signed diagonal flips. Conjecture of Eliahou and of Kryuchkov that any two triangulations of a polygon are joined by a sequence of signed flips; Gravier and Payan proved that it is equivalent to the four colour theorem. A common edge of the two particle paths is a crossing exactly when it admits a signed flip. |
| A. B. Kempe, On the geographical problem of the four colours, American Journal of Mathematics 2 (1879) 193–200. P. J. Heawood, Map-colour theorem, Quarterly Journal of Pure and Applied Mathematics 24 (1890) 332–338. A. Errera, Du colorage de cartes et de quelques questions d'analysis situs, thesis, Gauthier-Villars, Paris, 1921. | Kempe's argument, Heawood's discovery of the gap in it, and Errera's map with 17 countries, on which Kempe's method, run as an algorithm, reaches an impasse for some orderings of the countries (about one in ten according to Wagon 2002). The criterion with signs +1 and −1 on the triangles and vertex sums divisible by 3 is from a later paper of Heawood (On the four-colour map theorem, Quart. J. Pure Appl. Math. 29 (1898) 270–285; reference details not verified). The towers of pentagonal rings in this note start from Errera's map. The three sources were not read in the original. |
| K. Appel and W. Haken, Every planar map is four colorable, Illinois Journal of Mathematics 21 (1977) 429–567 (two parts, the second with J. Koch). N. Robertson, D. Sanders, P. Seymour and R. Thomas, The four-colour theorem, Journal of Combinatorial Theory, Series B 70 (1997) 2–44. | The two computer-assisted proofs named in the statement of the theorem. |
| E. Gethner and W. M. Springer II, How false is Kempe's proof of the four color theorem?, Congr. Numer. 164 (2003) 159–175; E. Gethner, B. Kallichanda, A. S. Mentis and others, How false is Kempe's proof of the four color theorem? Part II, Involve 2 (2009) 249–265. | Experiments with Kempe's algorithm and with the algorithm of Kempe and Kittell on the classical examples. The randomised version coloured every graph that was tried; no proof that it always succeeds is known. Only summaries were read. |
| D. I. A. Cohen, Block count consistency and the four color problem, manuscript; S. J. Gismondi and E. R. Swart, A new type of 4-colour reducibility, Congressus Numerantium 82 (1991) 33–48. Both as cited by Dvořák and Lidický. | Block-count reducibility: reducibility arguments that use the numbers of extensions of ring colourings and not only their existence. The statements of this note about a minimal counterexample (the band rule, two adjacent vertices of degree 5) are of this kind. The two sources were not read. |
| G. Royle, Planar triangulations with real chromatic roots arbitrarily close to four, arXiv:math/0511304. | Chromatic polynomials of planar triangulations have real roots arbitrarily close to 4. This fits the observation that the law for q colours fails just below q = 4. Only the abstract was read. |
| [P. B. Kronheimer and T. S. Mrowka, Tait colorings, and an instanton homology for webs and foams](https://arxiv.org/abs/1508.07205), J. Eur. Math. Soc. 21(1) (2019) 55–119. | The gauge-theory programme: a non-vanishing theorem and the conjecture that would give a proof without case checking |
| P. B. Kronheimer and T. S. Mrowka, A deformation of instanton homology for webs, [arXiv:1710.05002](https://arxiv.org/abs/1710.05002); Z. Zhuang, [arXiv:2202.13091](https://arxiv.org/abs/2202.13091); P. B. Kronheimer and T. S. Mrowka, [arXiv:2505.02755](https://arxiv.org/abs/2505.02755); D. Boozer, [arXiv:2304.07659](https://arxiv.org/abs/2304.07659). | The lower bound by the Tait count for planar webs, the claimed equality, the SU(3) variant, and the difference from the combinatorial version; see the table of shapes. Only abstracts and introductions were read |
| [Inoue, Kawarabayashi, Miyashita, Mohar, Thomassen and Thorup, The Four Color Theorem with Linearly Many Reducible Configurations and Near-Linear Time Coloring (arXiv 2603.24880, 2026)](https://arxiv.org/pdf/2603.24880) | A new computer-assisted proof of the theorem with 8,202 D-reducible configurations (its Lemma 3.2) and a near-linear colouring algorithm. It confirms that the newest proof still rests on a large case check; nothing from it is used here |
| [J. P. Steinberger, An unavoidable set of D-reducible configurations](https://arxiv.org/abs/0905.0043), arXiv:0905.0043. | A further computer-assisted proof, with 2,822 D-reducible configurations. Only the abstract was read |
| W. T. Tutte, Even and odd 4-colorings, in Proof Techniques in Graph Theory (F. Harary, ed.), Academic Press, 1969, pp. 161–169; S. Fisk, Geometric coloring theory, Adv. Math. 24(3) (1977) 298–340. Tutte's results were read in [B. Mohar and J. Salas, J. Phys. A 42 (2009) 225204](https://arxiv.org/abs/0901.1010) and in [B. Mohar and N. Singer (2021)](https://arxiv.org/abs/1912.07205), not in the original. | Even and odd 4-colourings. For a 4-coloured triangulation of the sphere with n vertices and a colour class A, Tutte's formula says J\_A = 2\|A\| − deg(A) + n − 3, where J\_A is the number of Kempe chains of the three colour pairs that contain A minus the number of chains of the other three pairs, and deg(A) is the sum of the degrees in A. The parity of J\_A is the same for all four classes, and Kempe changes keep it. The parity lemma of this note is that statement, and the counting identity for chains is Tutte's count carried out in the disc D. The type of a colouring, the statement about rotation steps and the statements about locked colourings are ours. |
| [B. Mohar and N. Singer, The last temptation of William T. Tutte](https://arxiv.org/abs/1912.07205), European J. Combin. (2021), doi 10.1016/j.ejc.2020.103221, arXiv:1912.07205. | Components of Tutte's 4-colouring complex of a planar triangulation and their parities. The paper answers a question of Tutte (several components of the same parity can occur) and conjectures that a complex with more than one component has an even and an odd component (its Conjecture 8). Its Theorem 1 states Tutte's formula with a short proof. |
| J. A. Tilley, Kempe-locking configurations, Mathematics 6(12) (2018) 309; [The Birkhoff diamond as double agent](https://arxiv.org/abs/1809.02807), arXiv:1809.02807. | A minimal counterexample is Kempe-locked with respect to every edge; every Kempe-locked triangulation found in his search contains a Birkhoff diamond; conjecture that this is the only fundamental locking configuration. Our completely locked classes are the version for a vertex of degree 5. |
| J. P. Hutchinson and S. Wagon, Kempe revisited, Amer. Math. Monthly 105(2) (1998) 170–174; S. Wagon, A machine resolution of a four-color hoax, Proc. 14th Canadian Conference on Computational Geometry (2002) 174–185 (pages as given by MathWorld and by Righi; another source gives 181–193); W. Xie and A. Bowling, To color the Errera map and its variations using four colors, J. Combin. Math. Combin. Comput. 129 (2026) 113–130, as reported in [MathWorld, Kempe chain](https://mathworld.wolfram.com/KempeChain.html). | A modern account of Kempe's error, the Errera-type examples and Kittell's operations. Wagon (2002) states as a conjecture that the Kempe–Kittell algorithm always halts; the question whether Kempe chain exchanges can always resolve a Kempe impasse was called open by Xie and Bowling and is answered by the next row. The paper of 1998 was not opened. |
| [M. A. Righi, A planar triangulation in which Kempe changes cannot always free a vertex of degree five](https://github.com/righi/kempe-degree-five), Hexagon 2612.02983 (16 December 2026; version 3 of 17 December), doi 10.5281/zenodo.25268018. | Triangulations with 67, 81 and 87 vertices and an infinite family, each with a vertex of degree 5 and a Kempe class of exactly 20 colourings that are all bad; certified in Lean 4. It refutes the class law of this note, solves Tutte's problem, refutes Tilley's conjecture and shows that the Kempe–Kittell algorithm without restarts need not halt. Produced with AI systems (Claude, ChatGPT) under the author's direction and not reviewed by a specialist. We read the introduction and the data files and recomputed the three classes |
| S. Ueno, Boundary coverings, fiber relations, and a gap conjecture in pentagonal Kempe dynamics, manuscript, Zenodo (2026), doi 10.5281/zenodo.25260635. | Independent and concurrent work on the same question; according to Righi it contains the lower bound of 20 colourings for a class of bad colourings. Not read by us |
| W. T. Tutte, On the four-colour conjecture, Proc. London Math. Soc. (2) 50 (1948) 137–149. | The problem of a Kempe class without a colouring that extends to the pentagon, the λ-operations (the rotation of this note), and the theorems that a circuit of them in such a class has a length divisible by 10 and different from 10. Known to us only through Righi's account |
| J. A. Tilley, D-resolvability of vertices in planar graphs, J. Graph Algorithms Appl. 21(4) (2017) 649–661. | The conjecture that every vertex of a planar graph is D-resolvable, which is the class statement of this note; refuted by Righi. Not read by us This is the open step of this note. The paper of Xie and Bowling was not read; its statement is taken from MathWorld. |
| [C. Feghali, Kempe equivalence of 4-critical planar graphs](https://arxiv.org/abs/2101.04065), arXiv:2101.04065; [J. Florek, Kempe equivalence of 4-colourings of some plane triangulations](https://arxiv.org/abs/2511.00485), arXiv:2511.00485. | Recent results on Kempe classes of planar graphs. Feghali: the 4-colourings of a 4-critical planar graph form one Kempe class. Florek: for the triangulations with two poles of degree n and 2n vertices of degree 5 (the icosahedron for n = 5), all 4-colourings are Kempe equivalent once one pole is removed. Only the abstracts were read. |
| [D. Bar-Natan, Lie algebras and the four color theorem](https://arxiv.org/abs/q-alg/9606016), Combinatorica 17(1) (1997) 43–52; R. Penrose, Applications of negative dimensional tensors, in Combinatorial Mathematics and its Applications (D. J. A. Welsh, ed.), Academic Press, 1971, pp. 221–244. | Counting 4-colourings with sl(2) weight systems and tensor contractions. The Lie algebra form of the quarter law in this note is in that framework. |
| È. Ja. Grinberg, Plane homogeneous graphs of degree three without Hamiltonian circuits, Latvian Math. Yearbook 4 (1968) 51–58 (in Russian); English translation by D. Zeps, [arXiv:0908.2563](https://arxiv.org/abs/0908.2563). | Euler's formula applied to the two sides of a Hamiltonian circuit. The proof of the counting identity for chains uses Euler's formula in the same way, for the three colour splits of a 4-colouring at once. |
| B. W. Westbury, A generating function for spin network evaluations, Banach Center Publ. 42 (1998) 447–456; S. Garoufalidis and R. van der Veen, Asymptotics of classical spin networks, Geom. Topol. 17 (2013) 1–37, arXiv:0902.3113. | Evaluations of planar spin networks: they are integers, and for a fixed planar cubic graph they are the coefficients of one rational generating function. The spin form of the quarter law in this note is such an evaluation. Only abstracts and citations were read. |
| OpenAI, Paired states and Hamiltonian cycles in cubic bipartite planar graphs, manuscript of 24 September 2026 in the collection github.com/openai/math (written by an AI model and not peer-reviewed; the collection reports a Lean formalization). An independent exposition is Z. Li, A note on the proof of Barnette's conjecture, [arXiv:2610.30490](https://arxiv.org/abs/2610.30490), which was not read | Claimed proof of Barnette's conjecture by a phase-weighted sum over pairs of Tutte states. Source of the two-way sum in the table of routes |
| S. Baldridge and B. McCarty, A new way to prove configuration reducibility using gauge theory, arXiv:2412.18558 | Proves that the Birkhoff diamond is reducible by a new method (state-reducibility, with filtered 3- and 4-colour homology and without Kempe changes) and conjectures that the method extends. No further configuration is treated. Only the abstract was read |
| M. Aigner, The Penrose polynomial of a plane graph, Math. Ann. 307 (1997) 173–189; [J. A. Ellis-Monaghan and I. Moffatt, A Penrose polynomial for embedded graphs](https://arxiv.org/abs/1106.5279), European J. Combin. 34 (2013) 424–445. | The Penrose polynomial: its values at 3 and −2 count the 3-edge-colourings of a plane cubic graph, and it is a sum of chromatic polynomials of twisted duals. The formula over circuit double covers in this note is probably a form of these results. Only abstracts were read; the page numbers of the second paper were not verified |
| R. Nedela and M. Škoviera, Decompositions and reductions of snarks, J. Graph Theory 22 (1996) 253–279. | Multipoles (cubic graphs with dangling edges) and Kempe switches on their Tait colourings. The dual picture of this note, a 5-pole whose colourings have two single legs, is in that framework. The paper was not read; it is cited as the standard reference |

Every known proof of the four colour theorem is computer-assisted. No proof without a large case check exists as of this date.

## Scripts

Every number in this note comes from a script written in the same session. The scripts are published with the note, in the folder scripts of the same repository, as they were left by the session; see the file README there for how to run them.

| Script | What it checks |
| --- | --- |
| ex.c (reads plantri output) | General-degree law for d = 4 to 8, Kempe classes, locked classes, swap depth, on the main range |
| kstat.c, kstat5.c (read plantri output) | Quarter law, conjectures J and F, and the inequality 2C ≤ 4A + B at every degree-5 vertex; all ranges in the tables above |
| kstat4.c | Repairable, non-repairable and deeply locked colourings; the bijection with G\_0, the proved lemma, conjectures D and D2 (kstat6.c); interior recolourings of deeply locked colourings (uncross.py, rhofibre.py) |
| kstatj.c, kapex.c | J for single positions of the special vertex and for single apexes |
| chains.py | Kempe's rotation: chain lengths and cycles |
| anneal2.c, anneal3.c, annealF.c | Annealing searches for failures of J, the quarter law and F |
| hull6.py | Facets of the cone spanned by the refined counts |
| cdcsum2.py, ppoly.py | The formula over circuit double covers |
| qlaw.py | Real-q law on all triangulations up to 12 vertices |
| ringpoly.py, taylor.py | Five-ring relation; F\_D in powers of q − 4 |
| spare.py, regress.py | Kempe case split: 2A + B = 2G\_0 + G\_1 and the equivalent inequality |
| bridge.py | Formula linking F\_D(4) to values at q = 5 |
| corr.py, corr2.py | Positive-correlation lemma and its failures |
| ml.py, ml2.py | Product law for pairs, triples and quadruples of holes |
| posred.py | Positive reducibility of 1,309 fillings |
| bd.py, lift10.py, closure.py | Kempe cone linear programs up to ring size 10 |
| rule.py, rule2.py | Charging-rule linear programs |
| grade.py, mod3.c | Graded quarter law; counts modulo 3 |
| cdcsys.py, annih.py, pairs.py | Flow systems from the cycle double cover technique |
| twist.py | Star-twist form of the quarter law: Tait counts of the dual graph and of its twisted version against good and bad colourings |
| maxr.c | Largest ratio of bad to good colourings per number of vertices, minimum degree 5, 12 to 24 vertices; source of the evidence chart |
| find.py | Smallest triangulation with minimum degree 4 and a locked colouring on which Kempe's double swap fails; source of the figure of Kempe's error |
| glue.py | Gadget substitution: one small triangulation of minimum degree 5 glued into a degree-5 vertex of another; output checked with kstat6 |
| glue2.py, kstat6b.c | Second-generation substitution to 37 vertices and the checker extended to 47 vertices |
| hall.py to hall4.py, diag.py, diag2.py, diag4.py | Matching form of conjecture D: tokens, slots, maximum flow, and the diagnosis of the shortfall |
| orbits.py, orbtest.py, orbstat.py, orbshow.py | The two particle moves, the orbits and their numbers of free moves, rotation steps and jumps; the examples and the test of the orbit law |
| wpar.py, zeta.py, heawood.py, hmod4.py | Winding numbers are even; the type changes at every rotation step and at no other move; the same invariant computed from Heawood's signs |
| evenodd.c | Numbers of even and odd colourings of each triangulation |
| kdepth2.c, kdepth3.c, glue3.py | Escape depth of deeply locked colourings under the 17 moves, including the glued maps with 27 to 47 vertices |
| kchain.c | Lengths of the chains and cycles of Kempe's rotation |
| kcone.py, slide6b.py, witness6.py | Linear programmes for the ring of six and the ten ring colourings that block the maximum principle |
| spinj.py | The two trace formulas behind the Lie algebra form |
| righi\_class.py, count67.c | The statements about completely locked classes on Righi's examples with 67, 81 and 87 vertices (his data files are not included; see his repository); the counts of all colourings at v of the 67-vertex example |
| klock.c, klock2.c | Kempe classes of T − v: whether a class is completely locked, and the quarter law in every single class |
| psi.py, chainpar.py, freemove.py | The counting identity for chains and its consequence for the rotation; parities of odd-degree vertices in chains; the formula for the number of free moves |
| unlock.py | Which swaps of a single chain inside D unlock a locked colouring |
| klock3.c, classorb.py, runs.py, psiorb.py | Composition of every Kempe class; the orbits inside each class and their runs of locked colourings; the chains inside D along such runs; the formula for the number of free moves on good colourings |
| klock4.c, tightmain.py, pockets.py, wrap.py | Conjectures D, D2, J and F in every Kempe class; the orbits of the largest classes with equality; the pockets along the rotation; the exact change of the signed number of triangles under each move |
| klock4c.c, alltight.py | The orbits of every Kempe class with equality, 17 to 24 vertices |
| xlaw.c, xlaw2.c, xlaw3.c, gclass.py, gsub.py, sib.py, sibl.py, ompair.py, dessin.py | Orbits of the groups generated by the particle moves and the swaps of all chains of one colour pair inside D; the law on every such orbit; which swaps are needed; the types inside the sets of four colourings linked by the two ring-chain swaps; the group generated by the forward particle move and the swap ω along the path that joins the particles; the cycles of single combined permutations; the surface defined by the two permutations |
| xrig.py, feat.py, lp.py, cyclen.py | Runs of locked colourings that ω leaves unchanged; the linear programme for a potential built from chain counts; cycle lengths of σ, ωσ and their commutator |
| arcs.py, kempe2.py, omcheck.py, ident.py, ident2.py, parity.py, feat2.py, lp2.py, xlaw4.c, xlaw5.c, xlaw6.c, xlaw7.c, poleorb.py, bigorb.py, tightlook.py, neglook.py, radius.py, cut.py | The three paths of a colouring; Kempe's double swap and the common edges of the two particle paths; ω as the recolouring of all closed curves; the two formulas for the winding number at one ring vertex, for whole cases and for single orbits; the parity of the regions cut off by the moves; the search for a potential built from path data; the number of steps a deeply locked colouring needs to get out; the orbits of σ and ω at the Errera pole and in the cases where an orbit of the particle moves breaks the law; the neighbours of the orbits with negative winding; the formula at one cut and the crossing of the lock chains |
| degd.c, sub.c, step.c, step2.c, second.py, mpoly.c, mpolyd.c, manald.py, qlaw.c, qanal2.py, consist.py, six.py, kempe5.py, kempe6.py | General-degree law up to 15 vertices and its form for subsets of the ring; the law for q colours and the quotient by the golden factor; the exact formulas for degrees 5 and 6; direct checks of Kempe's count with 5, 6 and 7 colours; the three stronger statements that fail |
| h1.c, omwin.py, xwin.c, xfam.py, rigid.py, pole.py | The four shortcuts that fail: two colours around a ring vertex in every class; stretches of locked colourings with locked images under ω; families of swaps that stay locked; locks not carried by ring chains. The locked 20-cycle of the 17-vertex map in detail |
| towers.py, tow.py, tow2.py, towcyc.py, partner.py, fam.py, inter.py, filter6.c, win.py, neg.py | Towers of pentagonal rings: counts, negative orbits, images under ω along them, partner orbits, families. Filter for internally 6-connected maps; locked stretches and negative orbits in single maps. |
| wind.py, windall.py, chainsum.py, flowcheck.py | Colour winding numbers on pure rotation cycles and the six gear statements; the step identity for chains inside D and its sum over a cycle; the circulation law for the ten ring classes. |
| eo.py, signed.py, heawood\_step.py | Even and odd 4-colourings of all triangulations with at most 11 vertices; the signed identities \[B\] + 2\[C\] = 0 and 2\[A\] + \[B\] = 2\[G\_0\] + \[G\_1\] at 3,427 vertex cases; the change of the Heawood sum under rotation steps |

To rerun the main check: generate triangulations with `plantri -a N` (all) or `plantri -c4 -a N` (4-connected) and pipe the output into the compiled ex.c or kstat.c. Minimum degree 5 is the option -m5.

## Provenance

All mathematics and all code here were produced by an AI model (Claude, Anthropic, model Fable 5.2) in one conversation from 11 to 14 December 2026 (see the addenda). Jakub Siemaszko directed the work. He is not a mathematician. With the introductory courses in logic, set theory and graph theory of a bachelor's programme in computer science that he is following, he read the proofs of the exact rule at degree 5, the identity 2A + B = 2G\_0 + G\_1, the lemma on locked colourings and the bound C − C\_d ≤ 2A + B step by step and found no error. (That bound was replaced on 14 December by the shorter C − C\_d ≤ B, which he had not read at the time of release.) These arguments need no more than that background. The remaining proofs, the conjectures and the computations have not been independently checked, and nothing has been peer reviewed. Statements are marked as proved, checked by computer on a stated range, or conjectured.

Addendum of 13 December 2026. The work continued in the same conversation on 13 December; the paragraphs from "Towers of pentagonal rings" to "Why identities alone cannot close the open step" date from that day. During the work Jakub Siemaszko also consulted the free versions of two other AI systems, ChatGPT and Gemini 4, for reviews of drafts and for suggestions of directions. Their suggestions were treated like every other idea in this note: stated, tested, and recorded as proved, observed or failed. The text of the note was written by Claude.

Addendum of 14 December 2026. On 13 December the two last rows of the table of routes and the paragraph on signed counts were added, after reading a manuscript in OpenAI's public collection of AI-written mathematics. On 14 December Claude reread the whole note once and corrected inconsistencies; this is no independent check. Nothing in the note has been read by a specialist. The note is released as a record of partial results, conjectures with evidence and failed routes. It claims no proof of the four colour theorem.

Review of 14 December 2026. Before release, three separate AI agents (Claude, the same model, started without knowledge of how the note had been produced) reviewed this note. One compared every reference with its source as far as the source could be opened. Two acted as referees for the two halves of the note: they re-derived the statements marked as proved and recomputed the formulas with programs written from scratch, on about 20,000 vertex cases with at most 20 vertices. They found one false sentence (on the total number of crossings of two curve systems), two proofs with gaps (the separation lemma and the type theorem), an identity at degree 6 that had been called proved but was only verified by computer, two definitions of "deeply locked" that do not agree, a bound that could be replaced by a shorter and stronger one (C − C\_d ≤ B), several sentences that claimed more than was shown, and about ten inaccurate references. All of this is corrected in the present version. Not re-checked by them: the enumerations beyond 20 vertices, the linear programmes, the Lie algebra paragraph, the full content of the paragraph on two adjacent vertices of degree 5, and the sources that could not be opened (these are marked in the table of prior work). This was a review by AI agents. It is not a review by a mathematician and not peer review.

Addendum of 19 December 2026. On 16 December M. A. Righi published triangulations in which a Kempe class at a vertex of degree 5 consists of 20 bad colourings, and S. Ueno published related work. This refutes the class law, which the earlier versions of this note stated as a conjecture, and it closes the question that those versions called open. Claude read the introduction of Righi's paper and his data files, wrote a new program that recomputes the three classes and tests the proved statements of this note on them (all hold), and counted all colourings at the vertex of the 67-vertex example. The note was changed accordingly: the class law and its variants are marked as refuted, a thirty-third failed route was added, and Tutte (1948), Tilley (2017), Righi and Ueno were added to the prior work. Tutte's and Tilley's papers and Ueno's manuscript were not read. This addendum was not reviewed by the review agents of 14 December.
