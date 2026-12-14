# White-papers

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24024689.svg)](https://doi.org/10.5281/zenodo.24024689)
The scientific questions that I like, researched and sometimes proven using AI.

**Plain statement:** I am not a scientist in these fields. The notes here are written by AI models in sessions I direct; I usually cannot verify the content myself. Each note says exactly what the model did and what I did (normally: run the scripts). I publish them so that people who can judge them, can.

## Layout

Notes are filed by field using the [arXiv taxonomy](https://arxiv.org/category_taxonomy): `<archive>/<subject class>/<note>/`, e.g. `cs/CC/` for computational complexity, `math/NT/` for number theory. Each note folder holds the note (`note.md`), the scripts that reproduce its numbers, and a `CITATION.cff`.

## Contents

| Path | Title | Status | Date |
| --- | --- | --- | --- |
| [`cs/CC/hurwitz-sqrt2/`](cs/CC/hurwitz-sqrt2/note.md) | An N^{√2+o(1)} upper bound for Hurwitz's sum-of-squares problem from the ETH-refutation construction (cross-list: math.RA); [plain-language explainer](cs/CC/hurwitz-sqrt2/explainer.md) | research note, not peer-reviewed; v0.5, DOI (all versions) [10.5281/zenodo.24024689](https://doi.org/10.5281/zenodo.24024689) | 2026-11-07 |
| [`math/CO/four-colour-degree-five/`](math/CO/four-colour-degree-five/note.md) | Counting four-colourings at a vertex of degree five: lemmas, conjectures and evidence. No proof of the four colour theorem; partial results, conjectures with exhaustive evidence and 32 failed routes ([PDF](math/CO/four-colour-degree-five/note.pdf), [scripts](math/CO/four-colour-degree-five/scripts/)) | research note, not peer-reviewed; v0.1 | 2026-12-14 |

## Licenses

- Written material (notes, PDFs): [CC BY 4.0](LICENSE-docs).
- Source code (scripts): [MIT](LICENSE).

## Provenance

These notes are produced by AI models (named in each note) in sessions I direct. I am not a mathematician; what I check myself is stated in each note's "What has and has not been checked" section, usually that the scripts run and reproduce the reported numbers. Results depend on the sources they cite. Corrections and counterexamples are welcome as issues; I will mark a note as withdrawn or corrected if one holds.
