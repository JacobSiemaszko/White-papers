REFEREE REPORT B: note.md lines 486-1009 (608-1009 in most depth)

Nothing in the repository was edited. My test code is in /tmp/review_b (lib.py, t1.py ... t11.py), written from scratch; none of the note's scripts were run or read.

Headline: I found no proved statement whose conclusion is false, except one sentence at line 766 (repeated as a route reason at line 885). There are several proof gaps, convention problems and overclaimed "cannot work" statements.

=====================================================
1. VERDICT PER PROVED STATEMENT
=====================================================

Lines 486-608

- L500 particle move: CORRECT BUT IMPRECISELY STATED. "Adding t on one side" has two choices that differ by a global colour translation, so the move is defined only on colourings up to colour renaming. Add: "colourings are counted up to permutation of the four colours throughout; the two sides give the same colouring in this sense."
- L512 orbits are cycles: CORRECT. I re-derived the target classes (B_j goes to P_{j+3} or B_{j+2} for one particle, P_{j+2} or B_{j+3} for the other).
- L514 2A + B = 2G_0 + G_1 as a count of free-move ends: CORRECT.
- L516 examples (icosahedron; 17-vertex pole with ten G_0BCB orbits, one 20-cycle, one 40-orbit): CORRECT, reproduced.
- L522-524 direction lemma: CORRECT, all four cases checked by hand. Orbits without free moves need the wording "orient so that e = +1".
- L526-530 (3·good − bad)/5 = W + J: CORRECT.
- L540-544 parity lemma: CORRECT. Add "multiple edges allowed": the application at L548 adds two chords and can create a double edge; the proof still works.
- L548-549 relations o_b = o_c = o_d = o_a + 1 (bad) and o_a = o_b = o_c = o_d + 1 (good): CORRECT.
- L553-555 type theorem: statement CORRECT, proof has a GAP. The proof says a rotation step "exchanges b and d on a set" and "the class of c is untouched". The particle move adds t on the whole region, which also exchanges a and c on every chain enclosed by K_1 (L502 admits this). The same gap affects the free-move and jump cases. Repair: (1) prove the interior-chain case first; (2) note that the region of a particle move is a union of chains of one split, exactly one of which meets the ring, so the move is that chain's Kempe swap composed with swaps of interior chains; (3) apply the written argument to the pure chain swap. The jump case should also say that for one particle the exchanged pair is a/c, not a/b.
- L559-560 corollaries 1 and 2 (R even, W even, pure cycle length divisible by 10): CORRECT.
- L561 corollary 3: "Petersen configuration" and its "rotation" are never defined. GAP in formulation.
- L562 corollary 4: CORRECT, but the step "so every class contains equally many of both types" needs the explicit argument: even_{j+2} = odd_j, and going five times round an odd cycle gives even_j = odd_j. Note also that in T/e the Tutte parity equals the type for B_{k+2} and B_{k+3} and type + 1 for B_k; the conclusion holds anyway.
- L566 "one class is enough": CORRECT.
- L567 Lie algebra form: INCONSISTENT AS WRITTEN (not derived by me). With C acting as c = s(s+1), Q·C² + ω·C gives c[(3c+1)·good − (c+2)·bad]/5. The stated (3c−1)·good + (2−c)·bad, which does match the spin 1/2, 1 and 3/2 examples, needs ω = (2·bad − good)/5 or a Casimir acting as −s(s+1). State the convention or flip the sign. The symbol ω is also reused for the swap from L606 on.

Lines 608-1009

- L610 three partitions: CORRECT.
- L612 partition identity and the values 8 + 2ξ, 9 − 2·lock + 2η, 9 − 2·lock + 2ζ: CORRECT, re-derived and verified.
- L614 a move shifts a pairing: CORRECT. "Closed curves are exactly the chains inside D" should read "are in bijection with (outer boundaries of)".
- L618 Kempe's double swap: CORRECT. The note does not say why "no common edge" equals the earlier "K_1 and K_4 neither meet nor touch". It is true: no common edge implies no common triangle, so the regions are disjoint and non-adjacent; the converse is immediate. Add this.
- L620 three families: CORRECT up to Klein translations. "ω = recolouring along all closed curves" holds only up to a colour transposition.
- L622-630 both ring-vertex formulas: CORRECT. I re-derived them by counting signed crossings of one cut on the circle Z/5 with h(P_u) = 2u−1, h(B_j) = 2j+4.
- L632 rotation/jump parity: CORRECT (Σ deg_T over the region ≡ number of path triangles). The last sentence is imprecise: chains joining n_j and n_{j+2} around n_{j+1} also occur in B_{j+1} colourings with a free move and are not counted. Say "one per rotation step B_j↔B_{j+2} or jump step P_{j+3}↔P_{j+4}".
- L640 "only negative winding matters": CORRECT but only a restatement of the count. "Winding" here means Q, whereas L526 defines the winding number as W; "−q" also clashes with q = number of colours.
- L644 cut formula: CORRECT, re-derived.
- L648 two lock chains cross: CORRECT for the particle rotation.
- L650 lock bits: CORRECT. It relies on σ always moving the particle at e_{j+1} (bad) or e_u (good), which should be stated.
- L652 two colours around a ring vertex: CORRECT.
- L658 band rule: CORRECT (extension counts 2+2 and 2+4 verified; tower values and golden-ratio limit correct). The Summary (L44) omits the hypothesis "the five further neighbours are distinct".
- L662 gears (i)-(vi): CORRECT. (v) is stated without proof and is ambiguous: it is true when B and W count all steps, not only steps at which x moves, and (vi) needs that reading. Proof to add: the indicator ε_x keeps its value across a move and flips otherwise, and sign changes between consecutive moves occur exactly at even gaps, which cancel in pairs. "In 20 steps" should be "per 20 steps of the colour-labelled cycle".
- L664 half a chain per step: the step identity is CORRECT. With enclosed vertices the exact correction to ξ(c)+ξ(c′)+ζ(c)+η(c′) is Σ(2−deg) over enclosed s-vertices minus the same over enclosed u-vertices; this matches the note's "half a correction" for Σ(ξ+η). But "So a locked cycle always carries chains inside D ..., on average half a chain per colouring" is OVERCLAIMED. It is proved only when no pocket encloses anything; otherwise it is observed. Summary L43 lists it as Proved without the restriction. Also ξ+η is a difference of chain counts, so it gives only a lower bound on chains containing the special colour.
- L666 flow form: CORRECT (12 directed cycles; Q values 1, 0, 3, −1; {Q ≥ 0} is the cone of the other 11 rays).
- L670: CORRECT, including the odd/even parity statements for K_1, K_4, the two lock chains and interior chains.
- L672-678 chain identity: CORRECT; matches Tutte's formula on the sphere.
- L680 no rigid rotation: CORRECT for the pure chain swap, where V_a and V_c are unchanged. The orbits elsewhere use the particle rotation, which changes V_a and V_c on enclosed chains. The conclusion survives because without interior chains the two rotations coincide. Say which rotation is meant.
- L690-692 runs and corollary: CORRECT.
- L696-704 free-move count for bad and good colourings: CORRECT.
- L700 "averaged over a completely locked class ... = 1/2": CORRECT, but no proof is given and L664 covers only empty pockets. Proof to add: use the chain-swap rotation, a bijection of the class, for which the step identity is exact and ζ(c′) = η(c).
- L716-726 exact rule at degree 5: CORRECT.
- L733-738 two more forms, star twist: CORRECT.
- L762 q(q−1)(q−2)(q−3)(q−4)·F_D(q) = λ(q) + Σ(2 − joined); C − A ≤ G_0 + 2G_1 + 3G_2: CORRECT.
- L764 two adjacent degree-5 vertices: PARTLY CHECKED. I confirmed two admissible patterns per class, that a rotation step maps patterns to patterns in a determined way, and the count of ten hexagon patterns. I did not check "exactly six occur", "side by side / cross", or "differ exactly by the exchange of the two colour pairs".
- L766: the crossing criterion and the evenness of crossings are CORRECT. The sentence "The total number of crossings between the curves of two colour pairs depends only on the signs of the triangles at the ring edges" is WRONG. Counterexample: 10 vertices, plantri -a graph index 94, v = 1; three colourings with identical ring colours, ring-triangle signs and apex colours have 0, 0 and 4 crossings. Only the parity is determined, since N_cross ≡ (S − boundary terms)/2 mod 2. Replace "total number" by "parity of the total number". The Petersen 5-pole statements are undefined, since paths "crossing" in a non-planar object are not explained.
- L768 "no combination of these identities ... can produce a contradiction": GAP / OVERCLAIMED. Locked cycles in colourable maps show the identities are consistent on one cycle. They do not show consistency with the hypothesis of a minimal counterexample (every colouring locked at every degree-5 vertex), for which no model exists. Replace by "we found no way; any contradiction must use that all colourings are locked".
- L770 signed identities: CORRECT. S odd; τ = +1 exactly for even type; a rotation flips τ and other moves keep it; [B]+2[C] = 0; 2[A]+[B] = 2[G_0]+[G_1]; [bad] = [G_0]+[G_1]/2.
- L772: IMPRECISE. The signed identities give [C] = 0 per orbit and per Kempe class; "every class B_j" needs corollary 4's odd-cycle argument. "Changes S by 4, 12, 20, 28 or 36" presupposes a sign normalisation, since S is defined only up to sign. With the note's own move I get |ΔS| in {2, 6, 10, ...}; the list fits if S is normalised to ≡ 1 mod 4. State the convention.
- L778-788 degree 4: CORRECT. Fix "the chain at n_2" as a convention; "once for each way to split the four colours into pairs" should be "once for each of the two splits that separate the two ring colours".
- L790-800 degree 5 with q ≥ 5: CORRECT, provided the recolouring is always done at a fixed end of the unjoined pair; otherwise "at most q − 4" fails.
- L802-818 identities for every q: CORRECT.
- L829 4ΣP(D_i,4) ≥ 5P(D,4): CORRECT.
- L834-842 small interior vertices: CORRECT. D′ and D″ can be pinched (two ring vertices glued) or have zero colourings, so the induction runs over planar graphs with five marked outer vertices, not triangulated discs.
- L850-866 circuit double covers: both identities and the 1/Z² form CONFIRMED numerically. No proof is given, as the note says. The first identity is false for non-planar graphs, as expected.
- L907-909 algebraic obstruction: NOT VERIFIABLE as written; see section 2.

=====================================================
2. FAILED ROUTES WITH WRONG OR OVERCLAIMED REASONS
=====================================================

- L885 "Totals of crossings depend only on the triangles at the ring edges": WRONG; only the parity does (counterexample above). The honest reason is "we found no count that sees the parity".
- L886 "so they cannot contradict each other": NON SEQUITUR. True identities never contradict each other; the route asks whether they contradict the all-locked hypothesis. Reword to "no contradiction was found; the identities are satisfied on single locked cycles of colourable maps".
- L881 "Algebra: closure forces every member to be at least as strong ...", and L909 "no induction of this shape exists. A proof must use information beyond counts": OVERCLAIMED. The argument treats the numbers P(G − R, 4) as free non-negative variables and only excludes formal linear implications. Reword to "no formal linear induction of this shape".
- L877 "Bounded swap depth ... False: depth 4 occurs at 17 vertices": the row refutes depth 3 only. Retitle "Swap depth at most 3" or say "no bound found".
- L903 "The surface defined by σ and ω has genus 8 for the icosahedron": true only if colourings are counted modulo Klein translations (orbits of 40). With the note's own count (one orbit of 20) the genus is 2, and with 20 triangles genus 8 is impossible. The conclusion "not a sphere" stands; state the convention (also at L606).
- L904 "changes the Heawood sum by 4, 12, 20, 28 or 36, so there is no unit charge": depends on an unstated sign normalisation of S (see L772).
- L897 orbit law: fine and arithmetically consistent, but see section 3 on "false from 21 vertices on".

Reasons I could not check: L874, L875, L876, L879, L880, L882, L887, L889, L890, L893, L898, L901, L905 rest on LP or enumeration output. L888 (2 of 14) and L899 (1 of 1,249) I reproduced.

=====================================================
3. OTHER FINDINGS BY SEVERITY
=====================================================

Critical: none.

Major
- Two definitions of "deeply locked". L213: "stays locked under both of Kempe's single recolourings" (chain swaps). L634: "its two neighbours on the orbit are locked" (particle moves). They differ: at 17 vertices, minimum degree 5, I get 252 (chain) versus 266 (particle); at 18, 51 versus 53; at 16, 12 versus 12. The chain rotation and particle rotation give different colourings in 56 rotation steps at 17 vertices, and lockedness of the image differs in 18. The note's 593,144 (L577) fits the chain definition; 642,807 (L634) evidently uses the other. Fix: name them differently, and state for every table and for conjectures D/D2 which is used.
- L553-555 proof gap in the type theorem (section 1).
- L766 / L885 wrong statement on total crossings.
- L768 / L886 and L881 / L909 overclaimed impossibility.
- L664 / Summary L43 "half a chain per colouring" listed as proved without its restriction.
- L569, L598, L604 "false from 21 vertices on" for single orbits contradicts L636 and L658: pure rotation 20-cycles (0 good, 20 bad, Q = −4) exist at 17 vertices. Correct for "orbits that contain a good colouring" only; say so in all three places.

Minor
- L567 sign/convention, and reuse of ω.
- Notation clashes: T_k is "T with v n_k contracted" at L718 but "D with n_i and n_{i+2} glued" at L810, which L826 calls D_i. Q is called "winding" from L622 on, W at L526. A, B are both colouring counts and vertex sets (L612); q is a winding at L642.
- Case counts for apparently the same range: 3,375 (L354, L822), 3,365 (L379, L666), 3,427 (L770). I count 3,375 degree-5 cases for 7-11 vertices and 3,377 including 6 vertices. Explain or unify.
- L924: the golden identity is, to my knowledge, in Tutte's "More about chromatic polynomials and the golden ratio" (1970 Calgary proceedings), not J. Combin. Theory 9, 289-296, which has the bound |P(T, φ+1)| ≤ φ^(5−n). Verify.
- Novelty, L69 "Two particles ... not found in the literature": the particles are the two singleton colours on the dangling edges of the dual 5-pole, and a particle move is a Kempe switch along a two-coloured path of a Tait colouring. This is standard in the multipole/snark literature (Nedela-Škoviera and successors, where the Petersen 5-pole is the classical Kempe-closed obstruction). The orbit and winding bookkeeping may be new; the objects are not. Cite and soften.
- Novelty, L850: the formula looks like a restatement of known Penrose-polynomial results: Aigner 1997, for plane cubic G, P(G,3) = (−1/4)^(V/2)·P(G,−2) = Tait count; and Ellis-Monaghan and Moffatt 2013, the Penrose polynomial as a sum of chromatic polynomials of duals of partial Petrials. Twists with a non-circuit face give loops and vanish, leaving the circuit double covers. Check and cite. This is from my recollection, not looked up.
- L616 and L606: "left unchanged by ω" holds only up to colour permutation; with Klein-translation classes ω has no fixed point on the icosahedron.
- L1005 says "one conversation on 11 and 12 December"; the addenda extend it to 13 and 14 December. Harmless.
- The two 2026 sources I could spot-check (arXiv 2607.24724 on circuit double covers; the Barnette manuscript, via the exposition arXiv 2610.30490) exist. I did not read them, nor check the other post-2025 citations.

=====================================================
4. COMPUTATIONS AND OUTCOMES
=====================================================

All in Python, each run under 30 s.
- t1/t2: all triangulations with 6-11 vertices (3,377 degree-5 cases, 6,512 orbits), minimum degree 5 with 12-17 vertices, towers with 2 and 3 rings. Zero failures for: involution and two distinct moves; direction lemma; Q = W + J; R even; W even; pure cycles of length divisible by 10; type theorem; S odd; τ versus type; signed identities per case and per orbit; both ring-vertex formulas; cut formula; the three parity statements; circulation law; "one class is enough". The 17-vertex pole example reproduced exactly.
- t3 (7-11 vertices; minimum degree 5 to 18; tower): zero failures for the chain identity, partition identities, free-move formula (bad and good), ring-chain counts, parities of lock and interior chains, the I(c)+1 / I(a)−1 step, the step identity with my correction term, repairable ⟺ no common edge ⟺ fan orbit, double-swap monochromatic edges = common edges, even crossings, ω involution and fixed-point rule. Reproduced the note's 775 locked and 252 deeply locked at 17 vertices. Found the two discrepancies above (deep-lock definitions; crossing totals not constant in 761 of 28,866 boundary classes up to 11 vertices, parity always constant).
- t4/t5: gears (i), (iv), (v), (vi) and Σ(ξ+η) = 10 on the 20-cycle; icosahedron genus 2 (20 colourings) versus 8 (orbits of 40).
- t6 (403 discs, 7-10 vertices; one triangulation in six at 10): five-ring relation at q = 4 to 7; F_D(q) ≥ 0; L_5 factorisation; the λ identity at q = 5, 6; the independent-set and acyclic-orientation formulas. All hold.
- t7: X_3 = X_4 + 2X_2 at 776 degree-4 vertices; 2 of 14 at 8 vertices divisible by 3; 1 of 1,249 at 11 vertices balanced; band-rule extension counts.
- t8/t10: both double-cover identities on all 10 planar cubic graphs dual to triangulations with 4-7 vertices and 4 of the 14 with 8; the P(K_C,3) identity on K_{3,3} and Petersen; the 1/Z² coefficient on K4, prism and cube.

=====================================================
5. OVERALL ASSESSMENT
=====================================================

The proved statements in lines 486-1009 are, with one exception, correct: I re-derived each formula by hand and none failed in independent computation. The exception is the "total number of crossings" sentence at L766, which is false as a count and true only mod 2, and which is reused as the reason for a failed route. The weakest proof is that of the type theorem, which argues with pure chain swaps although the moves it is applied to also recolour enclosed chains; the repair is three lines. The most consequential editorial defect is that "rotation" and "deeply locked" silently mean two different things (chain swap versus particle move), which gives different counts and should be fixed before publication. Several "this cannot work" statements (L768, L886, L881, L909) claim more than is shown and should be reworded as "not found". The novelty claims for the two-particle picture and the double-cover formula should be softened and tied to the multipole and Penrose-polynomial literature. The note is otherwise careful about separating proved from observed, and it does not claim the theorem.

Not checked: any enumeration beyond 17-18 vertices and all "observed" tables; all LP infeasibility claims; the Lie-algebra, spin-network and drift/Newton-polygon paragraphs beyond the sign check; the algebraic obstruction; the full content of L764; the content of post-2025 literature; lines 1-486 beyond the definitions.
