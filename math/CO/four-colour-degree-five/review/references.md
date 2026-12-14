REFERENCE CHECK — /home/claude/white-papers/math/CO/four-colour-degree-five/note.md (whole file read, 1009 lines; nothing edited, nothing written to the repo).

Method: arXiv abstract pages and PDFs, publisher pages (MSP, Cambridge, AMS, MDPI, EMS), MathWorld, MaRDI/zbMATH listings, and reference lists of primary papers. "Could not verify" means no fetch succeeded; anything from my own memory is marked as such. Fetches of wiley.com, projecteuclid.org and export.arxiv.org failed; raw.githubusercontent.com (openai/math CONTENTS.md) needed an approval nobody answered, so the OpenAI manuscript was checked only indirectly.

Three items in your brief are NOT in the note at all: Loebl arXiv:1505.03962, arXiv:2009.00864, Planken arXiv:2409.11762 (no occurrence of the names or numbers). For the record: 1505.03962 is M. Loebl, "Deciding 4-colorability of planar triangulations"; 2409.11762 is T. Planken, "Colouring the 1-skeleton of d-dimensional triangulations"; 2009.00864 is NOT Dvořák–Král'–Thomas, it is Z. Dvořák and J. Pekárek, "Characterization of 4-critical triangle-free toroidal graphs". "Conjecture 8" is not mentioned by number in the note either.

=====================================================
1. ITEM LIST
Format: item | where (line, phrase) | verdict | what the source says | replacement | URL
=====================================================

A. Dvořák–Lidický

A1. Paper identity | L917 "Coloring count cones of planar graphs (2019)" | CORRECT | Z. Dvořák, B. Lidický, arXiv:1907.04066 (v1 9 Jul 2019, v2 25 Oct 2021), DOI 10.1002/jgt.22767 | — | https://arxiv.org/abs/1907.04066

A2. Journal year | L65 "(2019; J. Graph Theory, doi 10.1002/jgt.22767)" | IMPRECISE | Journal version is J. Graph Theory 100(1) (2022) 84–100 (NSF PAR listing; Iowa State repository dates it 2022-05). 2019 is the arXiv year. | "(arXiv 2019; J. Graph Theory 100 (2022) 84–100, doi 10.1002/jgt.22767)" | https://par.nsf.gov/biblio/10363913

A3. The conjecture itself (quarter law) | L26, L47, L65, L80, L377 "conjecture of Dvořák and Lidický" | CORRECT in substance, with two caveats | arXiv v1/v2: Conjecture 7 = every plane near-cubic graph with d=5 has n_G in the cone B'_5; Conjecture 8 = the equivalent inequality 3·Σ_i n(ψ_i^{5,a}) ≥ Σ_i n(ψ_i^{5,b}), i=0..4, for 3-edge-colourings. The a-precolourings have the two singleton colours on adjacent edges, the b-precolourings two apart, so this is 3·good ≥ bad, direction as in the note. Caveats: (i) the paper never says "quarter" and does not translate to 4-colourings of T − v; "quarter law" and the form P(T,4) ≥ P(T−v,4)/4 are the note's own name and translation (L65 does say "in the language of edge colourings", good; L80 does not). (ii) The paper says the conjecture "strengthens the Four Color Theorem". | L80: "**Quarter law** (our name; Conjecture 8 of Dvořák and Lidický, arXiv:1907.04066v2, stated there for 3-edge-colourings of plane near-cubic graphs; the form below is our translation)." | https://arxiv.org/pdf/1907.04066v2

A4. "verified ... fewer than 30 vertices" | L65 "They verified it for all plane near-cubic graphs with fewer than 30", L917 same | IMPRECISE | Corollary 19 (arXiv numbering): the conjecture "holds for all plane near-cubic graphs with less than 30 vertices". It is a PROOF, not an enumeration: Lemma 12 reduces a counterexample to an extremal graph with d=7 and at least 2 fewer vertices, Lemma 18 shows an extremal graph has ≥ 28 vertices; the computer part certifies the cones K_6, K_7, K_8. | "They proved it for all plane near-cubic graphs with fewer than 30 vertices (Corollary 19; a structural argument with computer-certified cones, not an enumeration)" | same URL

A5. "that is, for triangulations with up to about 18 vertices" | L65 | IMPRECISE (my own computation, not in the paper) | The vertex count includes the special vertex v (the proof uses |V(G_0)| ≤ |V(G)| − 2). A near-cubic graph with one 5-vertex has even order n, and its dual has (n+6)/2 vertices; n ≤ 28 gives triangulations with at most 17 vertices. Consequence worth stating in the note: the note's own "all triangulations up to 16 vertices" enumeration lies inside the range already proved by Dvořák–Lidický; only the minimum-degree-5 range to 26 vertices goes beyond it. | "that is, for triangulations with at most 17 vertices (so our enumeration up to 16 vertices re-checks a proved range; the minimum-degree-5 enumeration to 26 vertices is beyond it)" | —

A6. "Lemma 17 of Dvořák and Lidický in other words" | L842 | WRONG / IMPRECISE | In arXiv v1 and v2 the "no essential edge cut of size at most five" statement is Lemma 16 (Lemma 17 is about the cycle around v). One fetch of the unversioned PDF returned every number shifted by +1 (Conj. 8/9, Lemma 17, Cor. 20), which may be the journal numbering or a reading error; I could not open the Wiley version. More important: the lemma is proved only for "extremal" graphs, which by definition have d = 7. The paper has no such statement for d = 5 discs, which is what L842 is about. | "This is the ring-5 analogue of the lemma of Dvořák and Lidický that an extremal graph has no essential edge cut of size at most five (Lemma 16 in arXiv:1907.04066v2; they prove it for outer length 7). The derivation here was done independently on 12 December and uses their cone description." | https://arxiv.org/pdf/1907.04066v2

A7. Other attributions in L917 | "Kempe cone, the Petersen ray ... 11 rays plus the Petersen ray ... equivalent to no planar piece lying on that ray ... cones for outer faces up to length 8 ... outer length 7 ... no essential cut ... at least 28 vertices" | CORRECT, minor imprecision | B_5 has 12 rays, only the 12th non-planar, giving the Petersen graph; Lemma 6 = equivalence with 3-edge-colourability of planar cubic bridgeless graphs (i.e. 4CT); cones K_d defined for d = 2..8 (K_6 102 rays, K_7 22605, K_8 4330; B_6 has 208). The K_d for d ≥ 6 are certified cones containing the count functions, not exact descriptions. "Kempe cone" and "Petersen ray" are the note's names, not the paper's. | "They also give computer-certified cones K_d containing the count functions for outer faces up to length 8" | same

A8. Block-count reducibility (Cohen; Gismondi–Swart 1991) | L65, L764, L931 | CORRECT | Their refs [3] D. I. A. Cohen, "Block count consistency and the four color problem", manuscript; [4] S. J. Gismondi, E. R. Swart, "A new type of 4-colour reducibility", Congr. Numer. 82 (1991) 33–48. Abstract: the block-count reducibility argument is equivalent to n*_G lying in a certain cone. | — | https://arxiv.org/abs/1907.04066

A9. "For d ≥ 6 the statement was not found in the literature" | L377 | CONSISTENT | The paper states no conjecture for d = 6 or general d. | — | same

B. Tutte / Fisk / Mohar

B1. Tutte 1969 | L935 "Even and odd 4-colorings, in Proof Techniques in Graph Theory ... 1969, pp. 161–169" | CORRECT (as cited by Mohar–Singer ref [2]; original not seen, as the note says) | — | — | https://arxiv.org/pdf/1912.07205

B2. Tutte's formula | L678, L935 "J_A = 2|A| − deg(A) + n − 3" | CORRECT | Mohar–Singer Theorem 1 (attributed to Tutte): J_A(f) = 2|A| − deg(A) + n − 3, with J_A = p(A,B)+p(A,C)+p(A,D) − p(B,C) − p(B,D) − p(C,D); proof given there. | — | same

B3. "The lemma is theirs" (parity) | L544, L36, L68 | CORRECT with a nuance | Mohar–Singer attribute to Tutte that all colourings in one component of the 4-colouring complex have the same parity, derived via Corollary 2 from Theorem 1. The odd-degree-vertex form in the note is a restatement, so "theirs" is fair. Fisk is cited by Mohar–Singer for a homological view of the same parity. | — | same

B4. Fisk 1977 | L935 "Geometric coloring theory, Adv. Math. 24(3) (1977) 298–340" | CORRECT | zbMATH/MaRDI listing and Mohar–Singer ref [1] | — | https://portal.mardi4nfdi.de/wiki/Publication:1239165

B5. Mohar–Singer | L936 "The last temptation of William T. Tutte ... European J. Combin. (2021), arXiv:1912.07205" | CORRECT | B. Mohar, N. Singer, arXiv 16 Dec 2019; Eur. J. Combin., DOI 10.1016/j.ejc.2020.103221, published Feb 2021 (volume 91, article 103221: volume number not confirmed by a fetched page). | add "91 (2021) 103221, doi 10.1016/j.ejc.2020.103221" after checking the volume | https://arxiv.org/abs/1912.07205

B6. Mohar–Singer content | L936 "answers a question of Tutte ... conjectures that a complex with more than one component has an even and an odd component ... Theorem 1 states Tutte's formula with a short proof" | CORRECT | Tutte asked for two components of the same parity; they give 12-vertex examples with three components and infinite families. Conjecture 8 (the only conjecture): if B(T) has at least two components, it has an even and an odd one. | optional: add "(Conjecture 8)" | https://arxiv.org/pdf/1912.07205

B7. Mohar–Salas | L935 "J. Phys. A 42 (2009) 225204, arXiv:0901.1010" | CORRECT | "A new Kempe invariant and the (non)-ergodicity of the Wang–Swendsen–Kotecký algorithm", DOI 10.1088/1751-8113/42/22/225204. Abstract: for 3-colourable triangulations of a closed oriented surface the degree of a 4-colouring mod 12 is Kempe-invariant. Whether it restates Tutte's formula: not checked. | — | https://arxiv.org/abs/0901.1010

B8. "Kempe changes keep only the parity of the degree (Tutte, Fisk)" | L902 | COULD NOT VERIFY the word "only" | Supported: parity is invariant. Mohar–Salas show a stronger invariant (mod 12) in the 3-colourable case, so "only" is too strong as a general statement. | "Kempe changes keep the parity of the degree (Tutte, Fisk); for 3-colourable triangulations even the degree modulo 12 (Mohar and Salas)" | same

B9. Tutte golden identity | L754, L924 "J. Combin. Theory 9 (1970) 289–296"; formula P(T, φ+2) = (φ+2) φ^(3n−10) P(T, φ+1)² | CORRECT | Formula as in Fendley–Krushkal and Royle; citation as in Tutte's own 1973 reference list. "P(T, φ+1) ≠ 0": Royle confirms Tutte knew this in 1970; "by a Galois-conjugate argument" not verified. | — | https://arxiv.org/pdf/0711.0016

B10. Tutte 1973 | L925 "Chromatic sums ... II: the case λ = τ + 1, Canad. J. Math. 25 (1973) 657–671, doi 10.4153/CJM-1973-066-8 ... Theorem 1.1, with the proof in the 1970 paper" | CORRECT | Theorem 1.1 "Vertex-Elimination Theorem": P(T, τ²) = (−1)^m τ^(1−m) P(T_v, τ²) for a vertex of valency m; "A proof can be found in [3]" = the 1970 JCT paper. Matches L379. | — | Cambridge PDF (search result for the title)

C. Four colour theorem proofs

C1. Appel–Haken | L12 "1976", L929 "Illinois Journal of Mathematics 21 (1977) 429–567 (two parts, the second with J. Koch)" | CORRECT | Part I Discharging 429–490 (Appel, Haken); Part II Reducibility 491–567 (Appel, Haken, Koch). Announced 1976. | — | https://thomas.math.gatech.edu/FC/fourcolor.html

C2. Robertson–Sanders–Seymour–Thomas | L12, L929 "JCT B 70 (1997) 2–44" | CORRECT | 633 reducible configurations. | — | same

C3. "Every known proof checks hundreds or thousands of configurations" | L22 | CORRECT | 633 (RSST); 2,822 D-reducible (Steinberger, arXiv:0905.0043); 8,202 (Inoue et al.); Appel–Haken 1,936 later 1,476 per secondary sources only. The note itself states no Appel–Haken or RSST count. | — | https://ar5iv.labs.arxiv.org/html/0905.0043

C4. Inoue et al. | L934 "Inoue, Kawarabayashi, Miyashita, Mohar, Thomassen and Thorup ... arXiv 2603.24880 ... 8,202 reducible configurations and a near-linear colouring algorithm" | CORRECT | Title and author order exact; submitted 25 Mar 2026 (v3 1 Oct 2026). Lemma 3.2: "The set D consists of 8202 D-reducible configurations." O(n log n) colouring; computer-assisted. The abstract itself gives no number. | optional: "8,202 D-reducible configurations (Lemma 3.2)" | https://arxiv.org/pdf/2603.24880

C5. "Every known proof ... is computer-assisted. No proof without a large case check exists" | L946 | CORRECT as far as checked | — | — | —

D. Kempe, Heawood, Errera, Kittell, impasse

D1. Kempe 1879 | L928 "Amer. J. Math. 2 (1879) 193–200" | CORRECT | — | — | https://www.ams.org/tran/1946-060-00/S0002-9947-1946-0018401-4/

D2. Heawood 1890 | L928 "Quart. J. Pure Appl. Math. 24 (1890) 332–338" | CORRECT | — | — | same

D3. Errera 1921 | L928 "thesis, Gauthier-Villars, Paris, 1921" | CORRECT | Wagon: thesis, Gauthier-Villars, Paris, 1921, 66 pp.; Gethner et al.: thesis, Université Libre de Bruxelles, 1921. | — | https://msp.org/involve/2009/2-3/involve-v2-n3-p01-s.pdf

D4. "Errera's map with 17 countries on which the argument fails at every vertex" | L928 | WRONG / unsupported | Wagon: the Errera graph has 17 vertices and "is a counterexample only if it is labeled in a certain way"; about 10% of labelings fail. Gethner et al. measured failure rates of 3.35%–10.9%. Nothing found says "fails at every vertex". | "Errera's map with 17 countries, on which Kempe's method run as an algorithm reaches an impasse for some orderings of the countries (about one in ten, according to Wagon 2002)" | https://i11www.iti.kit.edu/_media/teaching/winter2006/algorithmengineering/wagon00_four_color_hoax.pdf

D5. Kittell 1935 | L922, L403 "Bull. Amer. Math. Soc. 41(6) (1935) 407–413" | CORRECT (via two reference lists; the Project Euclid link itself could not be fetched) | — | — | —

D6. "No proof is known that they always succeed" | L424, L922 | CORRECT | Wagon: "a proof that this will always work is lacking". | — | Wagon PDF above

D7. Hutchinson–Wagon 1998 | L938 "Kempe revisited, Amer. Math. Monthly 105(2) (1998) 170–174" | CORRECT | — | — | https://mathworld.wolfram.com/KempeChain.html

D8. "Hutchinson and Wagon (1998) and Wagon (2002) ask whether their Kempe–Kittell algorithm always halts" | L594 (also L66) | IMPRECISE | Wagon 2002 states it as a conjecture: "The Kempe–Kittell algorithm always halts"; his separate QUESTION concerns the relabel-and-retry strategy. I could not open the 1998 Monthly paper, so "Hutchinson and Wagon (1998) ask" is unverified; a later preprint (arXiv:math/0408247) says Wagon raised the conjecture with Hutchinson. | "Wagon (2002) conjectures that the Kempe–Kittell algorithm of Hutchinson and Wagon (1998) always halts" | Wagon PDF above

D9. Wagon 2002 pages | L938 "Proc. 14th Canadian Conference on Computational Geometry (2002) 181–193" | COULD NOT VERIFY (sources conflict) | Demaine–O'Rourke (arXiv:cs/0212050) cite pp. 181–193; MathWorld cites pp. 174–185. | keep 181–193 or drop the page numbers | https://arxiv.org/pdf/cs/0212050

D10. Xie–Bowling | L66, L594, L938 "To color the Errera map and its variations using four colors, J. Combin. Math. Combin. Comput. 129 (2026) 113–130, as reported in MathWorld" | CORRECT | MathWorld gives exactly this reference (doi 10.61091/jcmcc129-09), says they regard it as "an open question whether Kempe chain exchanges can always resolve a Kempe impasse in a planar graph", and that they classified and repaired the impasse colourings of the Errera map. The note correctly says it relies on MathWorld. | — | https://mathworld.wolfram.com/KempeChain.html

D11. Gethner–Springer; Part II | L930 "(2003)"; "Involve 2 (2009) 249–265 ... Gethner, Kallichanda, Mentis and others" | CORRECT, incomplete | Part I: Congr. Numer. 164 (2003) 159–175. Part II: Involve 2(3) (2009) 249–265, authors Gethner, Kallichanda, Mentis, Braudrick, Chawla, Clune, Drummond, Evans, Roche, Takano. Content matches: randomized version coloured every tested graph; unknown whether switches always resolve an impasse. | add "Congr. Numer. 164 (2003) 159–175" | https://msp.org/involve/2009/2-3/p01.xhtml

D12. Tilley | L393, L594, L937 "Kempe-locking configurations, Mathematics 6(12) (2018) 309; The Birkhoff diamond as double agent, arXiv:1809.02807" | CORRECT | Smallest Kempe-locked triangulation has 12 vertices; every one found has a Birkhoff diamond; conjecture that it is the only fundamental locking configuration; a minimum counterexample must be Kempe-locked. Searches: 4-connected to 17 vertices exhaustively, samples at 18–20; 5-connected 12–24 with none locked. | — | https://www.mdpi.com/2227-7390/6/12/309

D13. Feghali; Florek | L939 | CORRECT | C. Feghali, arXiv:2101.04065: for every 4-critical planar graph the set of 4-colourings is a Kempe class (answers a 2007 question of Mohar). J. Florek, arXiv:2511.00485: triangulations G_n with two poles of degree n and 2n vertices of degree 5; with one pole deleted all 4-colourings are Kempe equivalent. | — | https://arxiv.org/abs/2101.04065 , https://arxiv.org/abs/2511.00485

D14. Heawood sign criterion | L905 "Heawood: T is 4-colourable exactly when the triangles can be signed" | COULD NOT VERIFY the source | Known result, but it is from Heawood's 1898 paper, not the 1890 paper the note cites (my memory, unverified). | add a reference to Heawood 1898 after checking it | —

E. Chromatic polynomials

E1. Birkhoff–Lewis citation | L918 "Trans. Amer. Math. Soc. 60 (1946) 355–451" | CORRECT | — | — | https://www.ams.org/tran/1946-060-00/S0002-9947-1946-0018401-4/

E2. "positivity for q ≥ 5 ... conjecture for q ≥ 4, which is open" | L67, L383, L846 | CORRECT | Surveys: proved P > 0 for real q ≥ 5, conjectured for 4 < q < 5, still open. | — | https://arxiv.org/pdf/2007.05217

E3. "expansions in powers of q − 4 and q − 5" | L918 | IMPRECISE / could not verify "q − 4" | Their own abstract (Bull. AMS 52, abstract 339) mentions expansions in powers of λ−2 and λ−5, and a numerical conjecture of complete monotonicity for λ ≥ 4 of two expressions involving (λ−3)^n and (λ−2)^n. The full paper was not read. | "expansions in powers of q − 2 and q − 5, the theorem for q ≥ 5 and the still-open conjecture for q ≥ 4" | https://www.ams.org/bull/1946-52-09/S0002-9904-1946-08661-9/S0002-9904-1946-08661-9.pdf

E4. "So the law for real q between 4 and 5 is at least as strong as their conjecture" | L383; also L42, L768, L883 "local form of the Birkhoff–Lewis conjecture" | IMPRECISE | True for the positivity form. The original conjecture is a stronger complete-monotonicity statement, which the bound P ≥ q(q−1)(q−2)(q−3)^(n−3) does not obviously imply. | "... is at least as strong as the positivity form of their conjecture (P(T, q) > 0 for 4 < q < 5)" | same

E5. "four-ring relation / five-ring relation of Birkhoff and Lewis" | L381, L810, L666 | COULD NOT VERIFY in the original | A Waterloo note confirms the "Birkhoff–Lewis equations" originate in the 1946 paper; exact form not checked. | — | https://uwaterloo.ca/combinatorics-and-optimization/sites/default/files/uploads/documents/daniel-m.pdf

E6. Royle | L67, L932 "Planar triangulations with real chromatic roots arbitrarily close to four, arXiv:math/0511304" | CORRECT | G. F. Royle, Nov 2005; infinite families with real chromatic roots arbitrarily close to 4. | — | https://arxiv.org/abs/math/0511304

E7. Birkhoff 1913 | L44, L70, L658, L926 "The reducibility of maps, Amer. J. Math. 35 (1913) 115–128" | CORRECT | AMS list: vol. 35 no. 2, pp. 115–128, April 1913. | — | https://www.ams.org/bull/1913-19-10/S0002-9904-1913-02415-7/S0002-9904-1913-02415-7.pdf

E8. "A minimal counterexample is internally 6-connected" | L660 | CORRECT | Tilley abstract; RSST. | — | https://www.mdpi.com/2227-7390/6/12/309

F. Gauge theory row (L755, L933)

F1. Kronheimer–Mrowka 2015 | L933 "Tait colorings, and an instanton homology for webs and foams, J. Eur. Math. Soc. 21(1) (2019) 55–119" | CORRECT | DOI 10.4171/JEMS/831. | — | https://ems.press/doi/pdf/10.4171/JEMS/831

F2. "an instanton homology space for each cubic graph, non-zero exactly when the graph has no bridge" | L755 | IMPRECISE | Theorem 1.1 is for webs K embedded in R³: J#(K) is zero iff K has an "embedded bridge". For planar webs this is the usual bridge condition; for an abstract cubic graph it depends on the embedding. | "an instanton homology space for each web (a trivalent graph embedded in space), which for planar webs is non-zero exactly when the graph has no bridge" | https://arxiv.org/pdf/1508.07205

F3. "for planar graphs its dimension is at least the Tait count" (link 1710.05002) | L755 | CORRECT | Kronheimer–Mrowka, "A deformation of instanton homology for webs", Corollary 1.3: for planar K, dim J#(K) ≥ number of Tait colourings; equality is Conjecture 1.1 there. | — | https://arxiv.org/pdf/1710.05002

F4. "Equality is conjectured and open"; Zhuang 2022; KM 2025; Boozer | L755 | CORRECT | Conjecture 1.2 of the 2015 paper, with the stated route to the 4CT. Z. Zhuang, arXiv:2202.13091 (v1 only), claims equality. KM, arXiv:2505.02755: SU(3) homology dimension counts Tait colourings for planar webs; says the SO(3) statement "is stated as a conjecture in [18]" (Zhuang not mentioned in the part read). D. Boozer, arXiv:2304.07659: J♯ on planar webs is not the same as the combinatorial J♭. | These four are only inline links; add them to the credit table with authors and titles | https://arxiv.org/abs/2202.13091 , https://arxiv.org/abs/2505.02755 , https://arxiv.org/abs/2304.07659

G. Other cited works

G1. Hušek–Šámal | L919 "Exponentially many circuit double covers (2026), arXiv:2607.24724" | CORRECT | Submitted 27 Jul 2026; uses the linear system from OpenAI's announced CDC proof; characterizes planarity by solvability of the system for nowhere-zero Z_2^k-flows. | — | https://arxiv.org/abs/2607.24724

G2. Oum; Geelen | L920, L889 "2026 AI-found proof of the cycle double cover conjecture" | CORRECT | S. Oum, "A proof of the cycle double cover conjecture by OpenAI: An exposition", arXiv:2607.16356; J. Geelen, "OpenAI's proof of the Cycle Double Cover Theorem", arXiv:2607.15399. Proof announced by OpenAI in July 2026. | optional: give the two titles | https://arxiv.org/abs/2607.16356 , https://arxiv.org/abs/2607.15399

G3. Brinkmann–McKay | L921 "MATCH 58 (2007) 323–357; plantri" | CORRECT | — | — | https://researchportalplus.anu.edu.au/en/publications/fast-generation-of-planar-graphs/

G4. Thomason | L438, L923 "Hamiltonian cycles and uniquely edge colourable graphs, Ann. Discrete Math. 3 (1978) 259–268" | CORRECT | Volume and pages confirmed; some citations spell the title "Hamilton cycles and uniquely edge-colourable graphs". | — | https://cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/complexity-of-thomasons-algorithm-for-finding-a-second-hamiltonian-cycle/2D6025D2237FD5C298CA04F961B3D09C

G5. Eliahou; Gravier–Payan; Kryuchkov | L766, L927 | CORRECT | Eliahou, Eur. J. Combin. 20 (1999) 641–647 (doi 10.1006/eujc.1999.0312): signed flips conjecture, implies 4CT, independently Kryuchkov. Gravier–Payan, Eur. J. Combin. 23(7) (2002) 817–821: equivalent to 4CT. A signed flip is allowed when the two triangles have the same sign, as the note says. | — | https://arxiv.org/pdf/0906.5319

G6. Bar-Natan | L940 "Lie algebras and the four color theorem, Combinatorica 17(1) (1997) 43–52" | CORRECT | Crossref: vol. 17, pp. 43–52, March 1997. | — | https://arxiv.org/abs/q-alg/9606016

G7. Penrose 1971 | L567, L864, L940 "Applications of negative dimensional tensors ... (D. J. A. Welsh, ed.), Academic Press, 1971, pp. 221–244" | Title and book CORRECT; pages COULD NOT VERIFY (221–244 agrees with my memory only) | — | — | —

G8. Grinberg | L678, L941 "Latvian Math. Yearbook 4 (1968) 51–58 (in Russian); English translation by D. Zeps, arXiv:0908.2563" | CORRECT | arXiv lists author "Emanuels Grinbergs", title "On planar regular graphs degree three without Hamiltonian cycles"; translator D. Zeps named in the PDF. | optional: add the arXiv title | https://arxiv.org/abs/0908.2563

G9. Westbury; Garoufalidis–van der Veen | L567, L942 | CORRECT | Westbury, Banach Center Publ. 42 (1998) 447–456 (planar trivalent graphs). Garoufalidis–van der Veen (appendix by Zagier), Geom. Topol. 17 (2013) 1–37, arXiv:0902.3113: evaluations are integers; rationality of the generating series. | — | https://eudml.org/doc/208822 , https://arxiv.org/abs/0902.3113

G10. Baldridge–McCarty | L944 "State sums over perfect matchings and filtered 3-colour homology; reducibility without Kempe changes. Gives equivalences and no existence statement" | IMPRECISE | S. Baldridge, B. McCarty, arXiv:2412.18558 (24 Dec 2024). The state sum is over edge subsets (half-twists), not perfect matchings (those are in their earlier papers). It proves the Birkhoff diamond "state-reducible" using filtered 3- and 4-colour homology, without Kempe switches, as one of the 633 configurations, and conjectures the approach could lead to a non-computer proof. "No existence statement" is not accurate: Theorem 2 is a reducibility result (computer-checked over 7,210 coloured caps). | "Proves that the Birkhoff diamond is reducible by a new method ('state-reducibility', using filtered 3- and 4-colour homology, without Kempe changes), and conjectures that the method extends. No further configuration is treated." | https://arxiv.org/abs/2412.18558

G11. OpenAI Barnette manuscript | L904, L943, L1009 "OpenAI, Paired states and Hamiltonian cycles in cubic bipartite planar graphs, manuscript of 24 September 2026 in the collection github.com/openai/math (written by an AI model; the collection reports a Lean formalization)" | Title, date, location CORRECT (indirectly); Lean claim and method description COULD NOT VERIFY | The repo exists: manuscripts from an unnamed internal OpenAI model, described as "raw research data"; README says about 42% of top-line results are formalized, per-manuscript status in lean/formalization.yaml (not read). Z. Li, "A note on the proof of Barnette's conjecture", arXiv:2610.30490, cites exactly this title under preprints/...-September-24-2026/paper.pdf and says the generated proof uses a complex-valued exponential sum, which Li replaces by two sign-reversing involutions on ordered pairs of perfect matchings. "Tutte states", "charge exactly one" and the Lean status for this manuscript were not confirmed. | L943: "... (written by an AI model, not peer-reviewed; an independent exposition is Z. Li, arXiv:2610.30490). Claimed proof of Barnette's conjecture by a complex-weighted sum over pairs of states." Keep "the collection reports a Lean formalization" only after checking lean/formalization.yaml for this manuscript. | https://github.com/openai/math , https://arxiv.org/abs/2610.30490

G12. Barnette's conjecture wording | L904 "asks for a pairing of the triangles whose shared edges contain no cycle" | COULD NOT VERIFY | Standard statement: every cubic 3-connected bipartite planar graph is Hamiltonian. The "pairing of triangles" form is the note's own reformulation. | add the standard statement once | https://arxiv.org/abs/2610.30490

H. Numbers that look like literature facts (not web-checked; consistent with my memory only)
- L562, L899: 1,249 triangulations with 11 vertices, 7,595 with 12; L888: 14 with 8 vertices; L850: 23 cubic duals up to 8 vertices (1+1+2+5+14).
- L365: no triangulation of minimum degree 5 with 13 vertices.
- The 17-vertex "Errera-type" tower (2 poles + 3 rings) has the degree sequence (12 of degree 5, 5 of degree 6) and automorphism order 20 of the Errera graph (Wikipedia fallback for the Errera data), so the identification is plausible.

=====================================================
2. MOST SERIOUS PROBLEMS, IN ORDER
=====================================================
1. L842 "This is Lemma 17 of Dvořák and Lidický in other words": number is Lemma 16 in the arXiv versions, and the lemma is about their d = 7 extremal graphs, not ring-5 discs (A6).
2. L65/L917 "They verified it ... fewer than 30 vertices, that is ... up to about 18 vertices": it is a proved corollary, and the range is triangulations with at most 17 vertices. The note should say that its own ≤16-vertex enumeration is inside that proved range (A4, A5).
3. L928 "Errera's map ... on which the argument fails at every vertex": not supported; it fails only for some orderings, about 10% (D4).
4. L943/L904 OpenAI Barnette manuscript: presented flatly as "Proof of Barnette's conjecture" with a Lean formalization; it is an AI-generated, non-reviewed manuscript, and the Lean status and the "Tutte states / unit charge" description were not verifiable. Cite Li's exposition (G11).
5. L944 Baldridge–McCarty summary is inaccurate ("perfect matchings", "no existence statement") (G10).
6. L383 (and L42, L768, L883) "at least as strong as their conjecture": only for the positivity form of Birkhoff–Lewis; L918 "powers of q − 4" not supported by their abstract (E3, E4).
7. L594 "Hutchinson and Wagon (1998) and Wagon (2002) ask": it is a conjecture in Wagon 2002; the 1998 attribution is unverified (D8).
8. L755 Kronheimer–Mrowka: "each cubic graph ... no bridge" should be webs / embedded bridge (F2).
9. L65 "(2019; J. Graph Theory ...)": journal year is 2022, vol. 100, pp. 84–100 (A2).
10. L80 presents the 4-colouring "quarter" form as the conjecture of Dvořák–Lidický without saying it is a translation and the note's own name (A3).
11. Small bibliographic gaps: Gethner–Springer venue (D11); Wagon page range conflict (D9); Penrose pages unverified (G7); Mohar–Singer volume (B5); L902 "only the parity" (B8).

=====================================================
3. WORKS THE NOTE SHOULD CITE (encountered during the check)
=====================================================
- Z. Li, "A note on the proof of Barnette's conjecture", arXiv:2610.30490 (23 Oct 2026): independent exposition of the OpenAI manuscript used in L904/L943; it already recasts the proof as two sign-reversing involutions, which bears directly on the "cancellation carries over" row.
- P. Fendley and V. Krushkal, "Tutte chromatic identities from the Temperley–Lieb algebra", Geom. Topol. 13 (2009) 709–741, arXiv:0711.0016: the note invokes the golden identity, Tutte's identities at φ+1 and the Temperley–Lieb algebra (L614) without a source; this is the standard one.
- Kronheimer–Mrowka, "A deformation of instanton homology for webs", arXiv:1710.05002 (Geom. Topol., doi 10.2140/gt.2019.23.1491), plus Zhuang arXiv:2202.13091, Kronheimer–Mrowka arXiv:2505.02755 and Boozer arXiv:2304.07659: used in L755 as bare links; they belong in the credit table.
- J. P. Steinberger, "An unavoidable set of D-reducible configurations", arXiv:0905.0043 (2,822 configurations): a third independent computer proof, relevant to L22 and L946 ("every known proof").
- Heawood's 1898 paper for the ±1 / divisibility-by-3 criterion used in L905 and for "Heawood signs" throughout (reference details from memory, to be checked).
- Dvořák–Lidický Corollary 19 should be cited explicitly next to the note's own evidence tables (L251, L300, L333, L345), since it proves the quarter law on the "all triangulations up to 16 vertices" range.
Not found as prior work for the claims the note marks as new (two particles/orbits, type, class law, conjectures J, F, D, D2): nothing turned up in these checks, but I did not run a dedicated novelty search.

No files were created in the repository; nothing is in /tmp/review_refs except an unused grep extract.
