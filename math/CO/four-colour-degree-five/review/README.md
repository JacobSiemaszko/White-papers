# Review of 14 December 2026

Before release the note was reviewed by three separate AI agents (Claude, Anthropic, model Fable 5.2), each started without knowledge of how the note had been produced. This is a review by AI agents. It is not a review by a mathematician and not peer review.

| File | What it is |
| --- | --- |
| `references.md` | Every reference and attribution compared with its source, as far as the source could be opened |
| `referee_a.md` | Referee report on lines 1 to 608 of the note |
| `referee_b.md` | Referee report on lines 486 to 1009 of the note |
| `code_a/`, `code_b/` | The programs the two referees wrote from scratch to recompute formulas. They read plantri output and contain paths of the machine they were written on |

Line numbers in the reports refer to `note.md` as it was before the review (commit `efda739`). The findings were then worked into the note by Claude; the section "Provenance" of the note lists what was found.

Two points where the note does not follow a report:

- `references.md` (A5) says that the result of Dvořák and Lidický covers triangulations with at most 17 vertices. The count there is the number of vertices of the disc T − v. With the vertex v included it is 18, which is what the note says.
- `referee_a.md` (M1) says the lemma 2 C_iso + C_one ≤ 2 G_0′ + G_1 carries no weight once C − C_d ≤ B is known. The note keeps the lemma, because the constant in the consequence of conjecture D2 uses it.

The reports list what the reviewers did not check: the enumerations beyond 20 vertices, the linear programmes, the Lie algebra paragraph, and sources that could not be opened.
