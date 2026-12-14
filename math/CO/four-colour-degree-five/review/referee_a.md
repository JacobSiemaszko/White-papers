REFEREE REPORT A: note.md lines 1–608
File: /home/claude/white-papers/math/CO/four-colour-degree-five/note.md (nothing in the repository was edited). My code: /tmp/review_a/{rev.py, extra.py, runk.py, misc.py, qlaw.py, parity.py, genus.py}.

No proved statement in lines 1–608 is false. Two proofs have repairable gaps, the degree-6 case rests on an identity that is only checked numerically, and several surrounding sentences are wrong (list in section 2).

Convention used below: ring (a,b,c,d,b) read from the special vertex n_0; K_1 = b–d chain of n_1, K_4 = b–c chain of n_4.

====================================================
1. VERDICT PER PROVED STATEMENT
====================================================

L86, quarter law implies 4CT: CORRECT.

L88, sharpness (pentagon with two chords): CORRECT. P(T,4)=24, P(T−v,4)=96.

L112–117, "quarter law is exactly F_D(4) ≥ 0", and the equivalence "for every real q above 2.62": the q=4 part is CORRECT; the real-q equivalence is WRONG as stated.
- With p=ΣP_u, b=ΣB_j, s=S and the five-ring relation p = 2b − 5s (L805 summed over u), L_5 = (q−2)²P(T) − (q−3)³P(T−v) = q(q−1)(q−2)(q−3)(q²−3q+1)·F_D(q).
- The factor (q−3) is negative for 2.618 < q < 3, so there L_5 ≥ 0 ⟺ F_D ≤ 0. My check at q=2.8 for n ≤ 11: L_5 and F_D had opposite signs in every non-zero case.
- The ratio form also needs P(T−v,q) > 0, which is unknown for non-integer 4<q<5 and false in places for 3<q<4.
- Fix: "For every real q: L_5(q) = q(q−1)(q−2)(q−3)(q²−3q+1)·F_D(q). So for q > 3, (q−2)²P(T,q) ≥ (q−3)³P(T−v,q) ⟺ F_D(q) ≥ 0." Drop the ratio or add "where P(T−v,q) > 0". The same caveat applies to the ratio display at L374 and to "This explains the bound 2.62" at L379.

L131–138, identity 2A+B = 2G_0+G_1 and the equivalent form of the quarter law: CORRECT BUT IMPRECISELY STATED.
- The algebra is right.
- The bijection is only a bijection once it is fixed which end of the unjoined pair is recoloured. L131 says "recolour n_j to c or to d"; Fig. 3, L205 and L555 recolour the other vertex (n_{j+2} to a). Both conventions work, but they give different good colourings. Choose one.
- "Joined through the fourth colour" should read: "lie in one Kempe chain in their common colour and the colour absent from the ring".
- Nowhere is it said that A, B, C, G_k, C_d are counted up to renaming the colours (equivalently, with one fixed ring colouring per class, summed over the five classes). Every number in the note (20-cycle, A=10, "orbit of 20") depends on this. As labelled colourings they are 24 times larger.

L152–154, separation lemma: statement CORRECT, proof has a GAP.
- When K contains a cycle, contracting K creates loops at k. Two neighbours of k on either side of a loop end are the two apexes of the loop edge, which need not be equal or adjacent. So "two consecutive ones are equal or span an inner face with k" fails there.
- Repair: "Keep the loops. For a loop coming from an edge k_1k_2 of K, the rotation at k reads …, u, [loop end], r, …, r, [loop end], u, …, where u, r are the apexes of the two triangles on k_1k_2. Exactly one of the two arcs between the loop ends contains the outer corner of k; delete the other arc. Its two flanking neighbours are the same vertex. After doing this for all loops, consecutive neighbours are equal or adjacent."
- No triangle has three vertices in K, so two loop ends are never consecutive.

L144, L156–162, bijection repairable locked ↔ G_0 with chains apart: CORRECT. I re-derived all five steps. Step 2's "closed by the ring edges at n_1 … on its other side" is clumsy; say "the a–c path from n_0 to n_2 separates n_1 from n_3, n_4 in D". Computation: C_k = #(G_0 apart) in every case tested.

L164–168, quarter law ⟺ C_e ≤ A + G_0′ + 2G_1 + 3G_2: CORRECT.

L172–180, rotation bijection and three consequences: CORRECT. "Colours permuted by a 4-cycle" after five steps is right (a→c→b→d→a).

L190–192, two chains per colouring: CORRECT BUT IMPRECISELY STATED, and no proof is written.
- "The five two-colour chains" is undefined for the pair (n_1,n_4), which has one colour. In type A, n_1 and n_4 are in one b–d chain, which would give three.
- Fix: "for each i, say n_i and n_{i+2} are joined if they have different colours and lie in one chain in those two colours; exactly two of the five pairs are joined".
- The two exactly-one alternatives (a–c n_0~n_2 xor b–d n_1~n_3; a–d n_0~n_3 xor b–c n_4~n_2) held in all cases.

L194–209, lemma 2C_iso + C_one ≤ 2G_0′ + G_1: CORRECT. Injectivity (step 3) works because the unjoined pair of g tells which of K_1/K_4 was swapped; it needs the end-of-pair convention fixed as above. See also the first major finding: its only use is superseded.

L213, "These are the interior points of the chains and all points of the cycles": WRONG as worded.
- A locked colouring next to a singly blocked end of a chain is not deeply locked. At the Errera pole the ten chains each have one locked colouring, all interior, none deep.
- Fix: "the locked colourings both of whose rotation neighbours are locked: all points of the cycles, and the points of a chain at distance at least two from both ends".

L215–219, C − C_d ≤ 2G_0 + G_1 = 2A + B: CORRECT (needs "repairable ⟹ both single recolourings unlock", which is true and held in all cases), but weaker than a one-line consequence of the note's own rotation section; see section 2.

L247, D2 ⟹ bad ≤ 4G_0 + 2.5G_1 (one fifth), D ⟹ one sixth, either gives 4CT: CORRECT. The D2 derivation must use the lemma in the form C_iso + C_one ≤ 2G_0′ + G_1 together with C_k + G_0′ = G_0; using only C − C_d ≤ 2G_0+G_1 leaves a stray C_k. Spell this out.

L263, D ⟺ 2C_d ≤ 2G_0 + G_1: CORRECT.

L296, J ⟹ 4CT: CORRECT. L311 fan reformulation: CORRECT.

L323–329, F ⟹ quarter law, and F ⟺ C_e ≤ A + G_0′ + (7/6)G_1: CORRECT.

L379, L_5 = q(q−1)(q−2)(q−3)(q²−3q+1)F_D, golden-factor divisibility, Tutte's vertex elimination: CORRECT.
- Verified as exact polynomial identities for every vertex of degree 4–7 in all triangulations with n ≤ 11.
- The sign and exponent of the Tutte formula are consistent with L_d(φ+1) = 0.
- "For d = 5 it is the coefficient positivity of F_D" is imprecise: K = (q−3)F_D, so K ≥ 0 coefficientwise is implied by, not equivalent to, F_D ≥ 0 coefficientwise.

L381, proved cases of the q-law:
- Degree 4: CORRECT. L_4 = (q²−3q+1)·N_2(q) exactly (verified).
- Degree 5, integer q ≥ 5: CORRECT, given the Birkhoff–Lewis five-ring relation, which is cited and not proved in the note.
- Degree 6, integer q ≥ 6: GAP. M ≥ 0 is correctly proved (at most 3 of 9 non-crossing diagonals). The identity L_6 = q(q−1)(q²−3q+1){…A + …M} is only "checked on 2,489 cases". I confirmed it as an exact polynomial identity on all 2,512 degree-6 cases with n ≤ 11, but a finite check is not a proof.
- Fix: derive the identity from the six-ring relations, or change the Summary row (L41) and L67 to "degree 6: proved modulo an identity verified on 2,489 cases".

L383, "equivalent forms" (1)–(4): (1), (2) CORRECT. (3), (4) are consequences, not equivalent forms, and both are conditional on the unproved law.
- In (3), "With four colours: the k vertices miss a colour in at least the share 2^(3−k)" does not follow from the displayed inequality. P(G+w)/P(G) = E[4 − r] ≤ 3·Pr[r ≤ 3], so the display gives only the share 2^(3−k)/3. The share form is a separate, stronger conjecture when the k vertices can carry one or two colours.
- The same distinction applies at L369: there "in particular" points in the valid direction, but the note should say which form was tested.
- In (4), "at least as strong as their conjecture" holds only for the numerical bound P(T,q) ≥ q(q−1)(q−2)(q−3)^(n−3). The Birkhoff–Lewis conjecture is coefficientwise. The deletion–contraction step in (3) also needs P(G/e,q) ≥ 0 at real q, which is not addressed.

L385, chords and ears: CORRECT (formula re-derived; ear factor (q−2)(q−3) correct). "The law for both parts gives the law for D" needs P(T_2,q) ≥ 0 and P(D_1,q) ≥ 0: fine for integer q, unproved for real 4<q<5. Add "for integer q".

L403, R-swap is an involution: CORRECT, in the form "swap all a–b chains that miss the ring".

L434, rigid ⟺ dual path through every triangle; good/bad by distance of the end edges: CORRECT.

L438, lollipop pairing: CORRECT with a HIDDEN ASSUMPTION. "The last triangle of the path has one neighbour that is not its predecessor" fails when the last triangle has two ring edges (a ring vertex of degree 2 in D, degree 3 in T). The pentagon with two chords, used as the example, has such ears. State the rule for that case (switch the exit edge) or assume minimum degree ≥ 4.

L454, "at most 17 times as many": CORRECT.

L492–502, particle picture and particle move: CORRECT BUT IMPRECISELY STATED.
- "Adding t on one side" is defined only up to a global renaming (the two sides differ by adding t everywhere). Say so.
- "T_1 and T_4" are never defined.
- Verified in all cases: forced walk, odd number of triangles, ends on an x-edge, result proper, involution.

L512–516, orbits; types read off; fan orbit; examples: CORRECT. Icosahedron (one orbit of 20, G_0/A alternating) and Errera pole (10 × G_0BCB, one 20-cycle of C, one 40-orbit (G_1G_2G_1A)×10) reproduced exactly. "Repairable ⟹ orbit of four" depends on the L618 equivalence; I proved "K_1, K_4 apart ⟺ the two particle paths share no edge" by hand, and #fan orbits = C_k in all cases.

L522–528, direction lemma and (3·good − bad)/5 = W + J: CORRECT. All four cases checked by hand; asserted on every orbit computed. "Total displacement multiple of 5" holds even if the two particles come back exchanged, because the sum of positions mod 5 is restored. Say this.

L540–544, parity lemma (Tutte/Fisk): CORRECT, properly credited.

L548–555, type relations and the type theorem: CORRECT, proof IMPRECISE.
- A particle move adds t on a whole side and so changes all four colour classes. "The class of c is untouched" and "its class [d] is untouched" are false for the move as defined at L500.
- Repair: write each particle move as the swap of the one ring-meeting chain on that side (for which the argument given is right) followed by swaps of chains that miss the ring (covered by the last case of the proof).
- Verified on every move computed.

L559–562, corollaries 1, 2, 4: CORRECT. The step "so every class has both types equally" needs the five-step argument (five is odd); add it. "1 of 1,249" and "11 of 7,595" reproduced exactly. Corollary 3 (Petersen) not checked.

L566, "one class is enough": CORRECT. From L805: P_j + P_{j+2} + P_{j+3} − B_j = ΣB − 3S for every j; verified in all cases.

L567, Lie algebra form: contains a SIGN ERROR. With Q and ω as defined, Q·c² + ω·c = c[(3c+1)·good − (c+2)·bad]/5. That contradicts the next sentence and the three spin checks, which correspond to Q·c² − ω·c. Fix: write "Q·C² − ω·C", or set ω = (2·bad − good)/5. The rest of the paragraph (trace formulas, spin networks) is not checkable from the text.

L569, drift form: arithmetic CORRECT.

L590–592, L598, L600: CORRECT implications.

L604–606, statements about the swaps and ω (involution, keeps ring pattern, exactly three paths end at a particle): CORRECT. Verified: ω is an involution, and ω(c) = c exactly when the joining path visits every triangle.

====================================================
2. OTHER FINDINGS BY SEVERITY
====================================================

No critical error: no proved statement is false and nothing claims the 4CT.

MAJOR

M1. L218 / Summary L34 / Fig. 6, "C − C_d ≤ 2A + B". This is weaker than a trivial bound. A locked colouring that is not deep has ρ(c) or ρ⁻¹(c) singly blocked, and ρ is injective, so C − C_d ≤ B. Verified in every case. The "proved lemma" L194–209 is correct but its only use is superseded. Fix: state C − C_d ≤ B with this one-line proof. Keep the lemma only if its finer content is wanted, and say so.

M2. L416, "which is the bound D2 with equality". Wrong by the note's own numbers. At the Errera pole C_d=20, A=10, C_k=10, G_1=20, so D2 reads 20 ≤ 30. What is tight is C_d = A + C_k (and D). Fix: "which is C_d = A + C_k; D2 has slack G_1/2 = 10 here".

M3. L112–117 (and L374, L379), "for every real q above 2.62": sign error on (2.618, 3) and unstated positivity of P(T−v,q). Details in section 1.

M4. L140, "C never exceeds half of the bad colourings". True on the 3,375 cases with 7–11 vertices; false in general. At 17 vertices, minimum degree 5, the note's own F-tight case (A,B,C)=(2,16,20) has C=20 > 19. Fix: "in these 3,375 cases (7 to 11 vertices) …; it fails at 17 vertices".

M5. L41, L67, L381, degree 6 called "Proved" while resting on a numerically checked identity. See section 1.

M6. Counting convention never stated (L131 and throughout). All counts are up to renaming colours. Add one sentence at L131.

M7. L26, "held in every case of complete enumerations up to 26 vertices". Only minimum degree 5 goes to 26; all triangulations stop at 16. J is false without the degree condition. Fix: "all triangulations up to 16 vertices and all of minimum degree 5 up to 26".

M8. L26, "Kempe's argument of 1879 is correct for every colouring except … the deeply locked". Kempe's simultaneous double swap is valid only on repairable colourings. For the other non-deep locked ones what holds is that one rotation step followed by one free move succeeds. Fix: "two successive swaps, the second chosen after the first, succeed for every colouring that is not deeply locked".

MINOR

m1. L231, "the only two recolourings … that change which ring vertex is special". Four of the eight ring chains do: K_1, K_4, the b–d chain through n_3,n_4 and the b–c chain through n_1,n_2. The last two act like the rotation up to renaming. The paragraph accounts for only 2 + 4 of the 8 chains.

m2. L282, "the two chains from the special vertex cross each other". Contradicts L192, where crossing is type A and locked is a fan. Undefined and unproved; delete or define.

m3. L422 vs L444–448, "rigid". Defined for all six pairs (2, 16, 190 at 12–14 vertices), but the table at L444 headed "Rigid deeply locked" lists 839 and 7,739, which by L409–410 are the colourings rigid for the split ab|cd only. Rename the column. L450 "all three colour pairs" should be "all three splits".

m4. L424 "six pattern-preserving swaps", L454 "nine … swap variants", L573 "nine moves that swap all chains of one colour pair". There are six colour pairs. Nine is 3 splits × (one pair, the other, both). Make consistent.

m5. L606, "one triangle for each colouring … genus is 8 for the icosahedron". Ill-defined. Twenty triangles cannot form a closed surface of genus above 5. The note's script uses the triple (σ², σ⁻¹ω, ωσ⁻¹) on 20 points; with cycle counts 2, 2, 2 that gives χ = −14, hence 8 if connected (connectivity not checked by me). The standard dessin (σ, ω, ωσ) gives cycle counts 1, 15, 2, χ = −2, genus 2. State the triple used, or just say "not a sphere".

m6. L606, "So the open step can be stated for two permutations". The ⟨σ,ω⟩ statement is a strengthening that would imply the 4CT, not a restatement of the Kempe-class question. Say "a stronger statement".

m7. L170, "the four colour theorem is a bound on …" should be "would follow from".

m8. L247 and L57, "any bound of C_d by a fixed multiple of the other colourings". Correct; define "other" as all colourings of T−v that are not deeply locked.

m9. L354 "3,375" vs L379 "3,365". Both are right for different ranges (7–11 and 8–11 vertices; the two 6-vertex cases are excluded). Likewise "2,489" covers 9–11 vertices. State the ranges.

m10. L514, "runs … alternate, so there are equally many of both. That is the identity". The identity is the double count of free moves from the bad and the good side. Reword.

m11. L417, "This is why D and D2 hold with room in small maps". Causal claim without proof; write "consistent with".

m12. L65, "Dvořák and Lidický (2019; J. Graph Theory …)". arXiv 2019, journal 2022. Their Conjecture 9 is 3·Σn(a_i) ≥ Σn(b_i) and the "fewer than 30 vertices" result is their Corollary 20; both confirmed from the arXiv PDF (1907.04066).

m13. L36 Summary, "a parity that every other move keeps". Not every Kempe change keeps it; the b–d chain through n_3,n_4 behaves like a rotation. Say "free moves, jumps and swaps of chains that miss the ring".

m14. Novelty. 2A+B = 2G_0+G_1 and the rotation bijection are plain Kempe-chain double counts of the block-count kind. "Not found in the searches" is honest wording, but L66 should not suggest they are more than elementary.

====================================================
3. COMPUTATIONS (own code, Python, plantri input)
====================================================

Ranges: all triangulations with 6–12 vertices (20,067 degree-5 cases, 226,513 colourings at n=12) and minimum degree 5 with 12–18 vertices; Kempe classes for n ≤ 11 and minimum degree 5 with 16–20.

Asserted in every case, no failure:
- 2A+B = 2G_0+G_1; B⁺ = B⁻; C_k = #(G_0 apart); repairable ⟹ isolated; 2C_iso + C_one ≤ 2G_0′+G_1; C − C_d ≤ B.
- P_j + P_{j+2} + P_{j+3} − B_j constant and equal to (3·good − bad)/5.
- Hex alternatives; particle walk properties; move involution; move type = A/B/C/G_k type.
- Direction lemma; 5 | F − R − 2J; (3·good − bad)/5 = W + J; R and W even.
- Type relations and type theorem; #fan orbits = C_k; ω involution and its fixed-point criterion.
- Quarter law, D, D2, J, F; law on ⟨σ,ω⟩ orbits.

Numbers reproduced exactly:
- 3,375 cases and 1,505 tight (7–11 vertices); 489 cases at 10 vertices.
- No non-repairable locked colouring below 9 vertices; one exists at 9 with minimum degree 4 (Fig. 4).
- Deeply locked: 487 up to 12 vertices; 12, 252, 51 at 16, 17, 18 (minimum degree 5); 38 cases and 1,164 slots at 17.
- Errera pole (10,20,30;10,20,10), its orbits and W values; F-tight case (2,16,20;4,12,0); quarter-law equality at 17 with minimum degree 5, at (6,20,22;16,0,0).
- Rigid deeply locked at 12 vertices: 2. Largest bad/good at 18 vertices: 1.68.
- 19,041 orbits at 20 vertices, none with a good colouring violating the orbit law.
- 647 deep cases forming 653 Kempe classes for 17–20 vertices; no locked class and no class-law failure in my ranges.
- At most 2 swaps needed up to 11 vertices; 4 needed in 18 cases at 17.
- Even = odd colourings for 1 of 1,249 and 11 of 7,595 triangulations.

q-colour checks (exact polynomials, n ≤ 11, degrees 4–7):
- L_4, L_5, L_6 identities; divisibility by q(q−1)(q−2)(q²−3q+1); K and F_D with non-negative coefficients in q−4.
- M(4) < 0 in 25 of 2,489 cases; S(4) < 0 occurs.
- Share form of the general-degree law at q=4 for degrees 4–9, n ≤ 11: no failure.

Refuted by computation: L112 equivalence on (2.62, 3); L140 beyond 11 vertices; L416 D2 equality; L606 genus under the standard convention.

NOT checked:
- All large-range counts (58.0 million, 4.9 million, 2.07 million, 8.2 million classes, 13.9/14.2 million orbits) and anything above 20 vertices.
- Matching tables L267–278; R/R′ swap tables L407–412; lollipop and walk tables; gluing and annealing; escape-depth table.
- The group with the two ring-chain swaps (L604) and the three "false sharper statements" at L606.
- L387; the q = 3.95 value; the Petersen configuration; the LP at L586; Lie-algebra and spin-network claims beyond the arithmetic.
- "3 swaps needed from 12"; the two J failures at 17/18 vertices; Tilley's 12-vertex claim.
- MathWorld does carry the Xie–Bowling 2026 statement.

====================================================
4. ASSESSMENT
====================================================

The combinatorial core of lines 1–608 is sound. The Kempe bijection for repairable colourings, the rotation structure, the particle/orbit picture with W + J, the direction lemma, the type theorem and its parity corollaries, the chord formula and the implications from each conjecture to the 4CT are all correct and survived independent computation on about 20,000 vertex cases. Every small-range number I could reproduce matched exactly, which speaks well for the data pipeline, though I could not test the large enumerations.

The fragile parts are of three kinds. First, two proofs are sloppier than their statements (separation lemma with cycles in K; type theorem written for single chains but applied to whole-side moves); both are repairable. Second, some sentences around the proofs are wrong or overstated: the real-q equivalence below 3, "interior points of the chains", D2 "with equality", "C never exceeds half", the Lie-algebra sign, "genus 8", degree 6 called proved on a numerically checked identity. Third, the central "reduction" C − C_d ≤ 2A + B is weaker than the one-line bound C − C_d ≤ B that follows from the rotation section, so the "proved lemma" carries no weight as used.

The global counting convention (up to colour renaming) and the choice of which pair end a free move recolours must be stated once; several statements are ambiguous without them. Nothing in this half claims more than partial results. The mathematical content is elementary and largely classical Kempe-chain double counting plus Tutte–Fisk parity, and the note should say so plainly where it lists what is "new".
