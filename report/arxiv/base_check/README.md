# Base check: the arXiv source against the submitted sprint PDF (Dec 3, 2026)

**Result:** the main text (pages 1 to 8) of the source in `report/arxiv/source/` builds to the same pages as the
submitted sprint PDF: the same words, and the same pixels at 72 dpi. The source differs from the submission only by six
edits made to the live Overleaf project after the submission. Each one points a file path to the team repository.

## What was compared
- **The source:** the live sprint Overleaf project, copied on Dec 3 into a new Overleaf project ("GRAFT++ arXiv") and
  downloaded as `GRAFT___arXiv.zip` (18 files, SHA-256 `e891f9578c3254f5356f6276375fe789ba9c1820579d67a50ec8f7e63597de69`).
  It is committed unchanged in `report/arxiv/source/`.
- **The submitted PDF:** `sprint_submission_2026-10-26.pdf` in this folder (14 pages, built Oct 26 02:52 ET, SHA-256
  `589dbeff6d51588836e1775d120c7d9d88a2447947b2e3c5988f8311e6f022c4`). The report linked from the Apart project page
  (`submission-KRA1vPIfi2i7ioWbEMOCtp5EcVPP5l.pdf`, downloaded Nov 12) has the same hash.

## How
1. Build: `cd report/arxiv/source && latexmk -pdf -norc -outdir=<build dir> main.tex` (MiKTeX, pdfTeX). The build has 14
   letter pages and no Type 3 fonts.
2. Words: `py -I report/arxiv/tools/pdf_text_diff.py <submitted.pdf> <built.pdf>` joins hyphenated line breaks, then
   diffs the two word sequences. Output: `text_diff.txt`.
3. Pixels and fonts: `py -I report/arxiv/tools/pdf_pixel_diff.py <submitted.pdf> <built.pdf> 72` renders every page
   at 72 dpi and counts the pixels that differ. Output: `pixel_diff.txt`.

## Results
- Pages 1 to 8 and page 10: 0.000% of pixels differ, and the fonts are the same.
- Pages 9 and 11 to 14 differ, and all 6 word differences fall on them. Each edit adds a path in the team repository:

| # | Where | Submitted PDF | Live source |
|---|---|---|---|
| 1 | Code and Data, pre-existing work | `double_auction/provenance/PREEXISTING.md` | `PREEXISTING.md` in the team repository, and the old path |
| 2 | Appendix B, data location | `results/negotiation_test/` | `results/hawthorne_negotiation/` in the team repository, and the old path |
| 3, 4 | Appendix D, first sentence | "a file in the code repository." | "a file in the team repository (github.com/AlfredoFFD/graftpp-collusion-monitoring), whose `PAPER_SOURCES.md` maps every path below to its current location; the code repository's own files are under `graftpp/`." |
| 5 | Appendix D, double auction | `double_auction/results/` | `results/` in the team repository, frozen at tag `results-freeze`, and the old path |
| 6 | Appendix D, negotiation test | `results/negotiation_test/summary.json` | `results/hawthorne_negotiation/summary.json` in the team repository, and the old path |

The other pixel differences on those pages come from the text moving to make room for these edits.

## Build note
The first local build drew the typewriter and italic text of the appendices with bitmap (Type 3) fonts, because the
MiKTeX font map did not list the cm-super fonts. `initexmf --mkmaps` fixed it. Overleaf and arXiv use TeX Live, which
does not have this problem.
