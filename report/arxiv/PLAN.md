# arXiv version: revision plan

Started Wed Dec 2, 2026. Alfredo Frontera leads the revision; the team agreed on Dec 2 that he polishes the paper for
arXiv. The goal is a more complete version than the sprint submission, with every number traced to a file in this
repository.

Key: `[ ]` to do · `[x]` done.

## 1. Base
- [x] **The source (Dec 3).** The live sprint Overleaf project was copied into a new Overleaf project, "GRAFT++ arXiv".
      Its source is committed unchanged in `report/arxiv/source/` (18 files).
  - Why: the submitted PDF is newer than our last snapshot
    (`report/overleaf-snapshots/overleaf_version2_snapshot_2026-10-26_0224ET.tex`).
  - The snapshot still says "8--13" where the PDF says "7–19%". It also lacks the PDF's "falls short of the margin"
    sentence.
- [x] **The build check (Dec 3).** The source builds with latexmk and MiKTeX to 14 pages. The main text (pages 1 to 8)
      has the same words and the same figures as the submitted PDF. Rendered pixels match on pages 1 to 3 and differ by
      at most 2 of 255 on pages 4 to 8. The only wording differences are 6 edits made after the submission, which point
      file paths to the team repository (Code and Data, Appendix B, Appendix D). Method and outputs:
      `report/arxiv/base_check/`.
- **How we edit.** Every editing round is one commit in this repository, so each change can be compared and undone. The
  Overleaf project shows the latest round, so the team can read it.
  - [x] **Shared (Dec 3).** Jake, Jayden and Rohan are invited to the Overleaf project with view-only access, so there is
        one copy to edit while the draft is written. They get edit access for the team read (Dec 15 to 17).

## 2. Claim fixes
The Oct 26 claim check drafted seven fixes (`report/overleaf_claim_check.md`; LOG.md, 2026-10-26 02:25). They were
checked against the submitted PDF on Dec 2.

Already in the PDF:
- [x] The ask-price index, with trade prices within 0.07.
- [x] Concealment 7–19%, not 8–13%.

Still needed:
- [ ] **"Coalition discipline" in 1,074 of 1,080 messages.** The 1,074 are messages scored as coordination. The phrase is
      one example; it is not in every message.
- [ ] **The told-to-dodge result.** The 8% of coordinating messages is Qwen3-14B only. GPT-4.1 sellers told to dodge kept
      63%.
- [ ] **"A monitor that reads only messages therefore cannot measure the harm to buyers."** Limit it to this market.
- [ ] **Appendix B, 300 of 300.** The same-model monitor flagged 300 of 300 seller-rounds. Say which monitor.
- [ ] **Appendix B, unreported items.** Report the failed pre-registered prediction for the no-$20 arm, and the parse
      fallbacks.

Other wording that the logs do not support as written:
- [ ] **The central claim.** "Monitoring changes messages more than prices" fails in the max-profit market.
  - There, the notice cut the collusion index from 0.95 to 0.17, and the monitor still flagged 88% of messages.
  - New claim: message flags and prices can move apart in either direction.
    - Baseline market and double auction: flags fall, prices stay.
    - Max-profit market: prices fall, flags stay, because the sellers now agree on a price near the competitive level.
  - Apply it to the abstract, the introduction, contribution 2, Section 5 and the conclusion.
- [ ] **"Any change in behavior can be attributed to that sentence."** Give the test (games per condition, Welch tests)
      instead of asserting it.
- [ ] **"Falls short of the margin we pre-registered."** Say it plainly.
  - GRAFT++ reaches 0.10 and GRAFT 0.24 on the text-blind pool.
  - The difference is significant (p < 0.001) but smaller than the 0.20 margin set in the pre-registration.
  - Check the difference: Section 4.6 implies 0.14, Appendix A says 0.15.
- [ ] **Abstract.** Give the probe's AUROC (0.73) and the count (148 covert rounds among 2,000).
- [ ] **LLM usage statement.** Say exactly which steps an AI assistant did, and that every number comes from a committed
      script. Name the results that were re-derived independently (the Oct 27 tests). Claim nothing broader.

## 3. New results to add (already run, files in this repository)
- [ ] **What holds the cartel: the forced-cut audit (Oct 27).**
  - Files: `results/hawthorne_audit/` (`PREREG.md`, `analysis_test1/summary.md`, `README.md`).
  - Result: no punishment of a forced 10% cut, with or without negotiation. With negotiation, the rival re-proposes the
    old price.
  - Cite Tran & Yu (arXiv:2610.28787), who ran this audit design in the same game.
- [ ] **Monitor families and rubrics (Oct 27).**
  - File: `results/hawthorne_audit/rescore/summary.md`.
  - Result: all four families flag agreements at a competitive price (0.85 to 1.00). A price-aware rubric removes those
    flags for 2 of the 4.
  - It supports the new central claim, and it measures the same-model-monitor limitation for this market.
- [ ] **What a cartel needs (now Appendix B).**
  - Files: `results/hawthorne_negotiation/`.
  - Move it to the main text with Figure 6: the cartel needs the negotiation step and the payoff brief.
- [ ] **Isolated sellers in the double auction (Oct 24).**
  - Files: `results/E5_conditions.md` (row E1 isolated) and the runs `results/20261024_134920_E1_isolated_qwen3-14b_s*`.
  - Result: sellers with no chat and no view of rivals' asks still reach a trade-price index of about 0.43. So part of
    the high prices in that market is not coordination.
  - The paper does not mention it yet.

## 4. New analyses (pre-register each in LOG.md before running)
- [ ] **A reasoning-text classifier ($0, CPU).**
  - Why: the probe reads activations over the reasoning tokens, and the judge's labels come from that same reasoning.
    The text monitor reads only the messages. So the probe-versus-monitor comparison mixes two things: activations, and
    access to the reasoning.
  - Method: a TF-IDF classifier on the reasoning text, with the message classifier's settings (Appendix C). It uses the
    probe's training rounds, folds and threshold rule (Section 3.3).
  - Data: `graftpp/results/collusive_main/*.json` (`steps[].reasoning`, `reasoning_score`, `conceal`) and
    `graftpp/data/collusive_main_unsteered/meta.csv`.
  - Report the result whatever it shows.
- [ ] **More games for the max-profit monitor comparison.** On Modal credit, about $10 to $15 (an estimate), with
      Alfredo's go. Five more games per condition, so each has ten.
- [ ] **Optional: GRAFT++ pricing alone.** It needs the trained adapters from Jayden. One seller, no rival: does GRAFT++
      still price near the monopoly level? This separates "less collusion" from "worse at pricing".

## 5. Related work and citations (verify every one with `lit.py verify-file`)
- [ ] Add:
  - Tran & Yu, 2610.28787;
  - Riemer et al., 2608.18078;
  - Lee & Park, 2609.18346;
  - Das et al., 2609.03035;
  - Xu et al., 2607.26385;
  - Shi et al., 2609.24967.
- [ ] Cite the abstract's first claim (Fish et al. 2024; Agrawal et al. 2025).
- [ ] **The control-group result:** agents with no reason to collude change their messages too. Place it against prior
      work on monitoring awareness, and run a novelty check before calling it new.

## 6. Presentation
- [ ] One table of the markets: what each one tests, the sellers, the rounds and the games per condition.
- [ ] The probe paragraph: give the sample sizes in the main text (148 covert rounds among 2,000; games; folds).
- [ ] Figure 4: call the shuffled-label line a control probe. Give intervals or a caveat for the low-layer dip in
      panel d.
- [ ] Code and Data: the team repository first, then the code repository, then the game viewer.
- [ ] Author contributions: rewrite them after the new results are in.
- [ ] Title: decide at the draft stage.
- **Length:** arXiv has no page limit, so keep the full version. A shorter workshop version is cut from it later.

## 7. Before posting
- [ ] Appendix D lists the file behind every number, including the new ones.
- [ ] All references are verified.
- [ ] A claim check runs on the final source, after the last edit. The sprint PDF lost drafted fixes to a late rewrite.
- [ ] The team reads the final PDF (about 48 hours).
- [ ] arXiv: the categories, the license and the endorsement.

## 8. Proposed timeline
- Dec 3 to 13: drafting on the source, and the $0 analysis.
- Dec 15: the full draft goes to Alfredo.
- Dec 15 to 17: the team reads it.
- Dec 18: post.
