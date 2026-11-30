# Dose-Decision Audit — Project Plan

**Working title:** *The RP2D is the highest tolerable dose, not the lowest
effective dose: a per-cohort audit of dose decisions in FDA reviews of
approved oncology drugs*

**Hypothesis (one line):** In approved oncology drugs, the RP2D carried
into registrational trials is not justified by the per-cohort Phase 1
evidence at the decision milestone — the dose-response is flat, or the
RP2D sits above the plateau, and the dose is set at maximum tolerated
exposure rather than minimum effective exposure.

**Design doc:** `../dose-decision-audit-HYPOTHESIS_AND_APPROACH.md`
(endpoints, shape-classification rules, falsification criteria, and
limitations are frozen there — do not change them mid-analysis).

**Target journal:** Clinical Pharmacology & Therapeutics (first choice —
published the 2025 dose-determinations audit); Therapeutic Innovation &
Regulatory Science; Clinical Cancer Research.

## Phases

1. **Hypothesis & approach — DONE (29 Nov 2026).** Clean standalone
   document; PDF building.
2. **Data collection — IN PROGRESS.** Mining agent expanding
   `fda-reviews/fda_case_studies.sqlite` from 7 programs / 70 cohort
   rows to ~20 programs, appending derived fields per program:
   `dose_response_shape`, `mtd_reached`, `total_dlt_in_escalation`,
   `rp2d_is_highest_dose_tested`, `rp2d_justified_by_milestone_data`
   (+ basis note). Pool = the 24-drug validation list.
3. **Verification — NEXT.** When mining lands: check DB integrity,
   program/cohort counts, and spot-check extracted values against the
   review text. **Re-derive every shape and justification classification
   from the raw per-dose values using the frozen rules in the H&A doc
   (§6, §11); the mining agent's labels are a first pass only, compared
   as a check, never used as results.** No threshold is adjusted after
   seeing a dose-response pattern.
4. **Analysis.** Apply the pre-specified endpoints: primary = proportion
   of assessable programs where the RP2D was justified by milestone
   data, with exact 95% CI. Secondary: shape counts, RP2D-is-highest,
   MTD identified, FDA verdict, evidence completeness, Phase 1 vs
   registrational replication. Sensitivity: exclude <3-dose-level
   programs; subgroup by modality. Figures: dose-response shape per
   drug; milestone-justification table.
5. **Independent second extraction.** The design calls for two
   independent extractors on the key fields. A second agent will
   re-extract per-dose PK, response, DLTs, RP2D, and FDA verdict for a
   subset (or all) programs; disagreements adjudicated, agreement
   reported.
6. **Write-up.** Introduction (references being gathered), Methods,
   Results, Discussion. Then submission prep.

## Files

- `../dose-decision-audit-HYPOTHESIS_AND_APPROACH.md` — design (frozen)
- `../fda-reviews/fda_case_studies.sqlite` — case-study database
- `../fda-reviews/README.md` — DB documentation
- `references.md` — verified citations for the introduction (DONE Nov 29:
  33 verified references; all 7 requested items verified; correction: the
  ADC review is by **Hu**, not "Hua"; nearest competitor Op 't Hoog et
  al., *Lancet Oncol* 2024 — the introduction must state explicitly how
  the audit differs: per-cohort extraction from FDA reviews, shape
  classification, decision-milestone test, FDA verdict as endpoint)
- `analysis/` — analysis scripts and outputs (to be created in Phase 4)
- `manuscript/` — draft (to be created in Phase 6)

## Open items

- None blocking. The mining agent is the current bottleneck.
- GitHub check-in of the wider project remains blocked (Muse GitHub App
  cannot see the repo until the user adds it in the installation's
  repository selection). The dose-audit files join the same check-in set
  when that unblocks.

## Overnight plan — complete manuscript by morning (Nov 29–30, 2026)

User instruction 29 Nov ~23:43: prepare the complete dose-optimization
manuscript; user delegated all decisions; deliver PDF + editable docx by
morning.

- **Critical path:** mining agent expanding `fda_case_studies.sqlite`
  from 7 to ~20 programs. Manuscript results cannot be written until it
  lands.
- **In progress overnight:** manuscript scaffold (intro, methods,
  discussion framework, empty table shells, references) + analysis
  script implementing the frozen §6 rules, pipeline-tested on the
  7-program DB (test output labeled NOT RESULTS). **Update Nov 30
  ~00:00:** scaffold + script DONE and verified (manuscript-draft.md
  ~5,300 words, 125 [TBD] placeholders, no invented numbers; analyze.py
  runs, Clopper–Pearson implemented dependency-free). Mining at **17
  programs / 191 cohort rows** (DB integrity ok). Scaffold run surfaced
  **13 design ambiguities**; all decided and recorded in H&A doc §12
  (30 Nov 2026, before the real analysis): shape anchors (D1), mixed
  shape label + activity-based justification (D2), frozen definition
  governs (D3), RP2D-below-best-dose rule (D4), tolerability thresholds
  (D5), fifth FDA verdict bucket (D6), total-daily-dose ordering (D7),
  steady-state preference (D8), expansion rows included + sensitivity
  (D9), mixed populations (D10), modality + dose-lock fields (D11),
  replication confounders (D12), multi-RP2D rule (D13). Mining agent
  asked to capture D11/D12 fields. Pipeline test on the incomplete
  17-program DB classifies everything indeterminate under the literal
  rules — that is pipeline behaviour, NOT a result.
- **On mining landing:** verify DB (integrity, counts, spot-check vs
  review text) → re-derive all classifications from raw per-dose values
  → run analysis → fill results tables + abstract → build PDF + docx →
  deliver in the morning. **Update Nov 30 ~00:30:** mining DONE (25
  programs, 263 rows, verified). Final analysis + manuscript draft DONE
  (5,121 words). **Adjudication:** the analysis applied a narrower
  reading (I3) of indeterminate (a) that produced 4 determinate
  programs; verified the DLT window is stated in only 3/25 reviews, so
  under the literal frozen §6 rule avapritinib, mobocertinib,
  zanubrutinib flip to indeterminate. Adjudicated: literal frozen rule
  governs the primary (justified 0, not justified 1 sotorasib,
  indeterminate 24); I3 retained as sensitivity. Recorded in H&A §13.
  Re-run DONE (literal 0/1/24 confirmed, secondaries unchanged).
  Manuscript draft verified and fixed (framework note removed; word
  count corrected to 5,293). **PDF + editable docx builds dispatched
  Nov 30 ~00:45.** Remaining pre-submission steps: dual independent
  extraction + second-reviewer shape adjudication; Grade ≥3 /
  dose-reduction data source; authors, affiliations, funding,
  conflicts [TBD] for the user; GitHub check-in still blocked on the
  user adding dose-decision-repo to the Muse GitHub App.
- **Decision rules (user-delegated):** proceed rule — full manuscript if
  ≥15 programs classifiable, otherwise the narrower reporting study,
  stated plainly. No thresholds adjusted after seeing results. No
  numbers invented; any program that fails mining is reported as a
  limitation, not filled in.
