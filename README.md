# dose-decision-repo

This repository holds the dose-decision audit: **"Was the Dose Justified? A per-cohort audit of dose selection in FDA reviews of approved oncology drugs."**

## What it is

A per-cohort audit of dose selection in 25 approved oncology drugs, using the per-dose Phase 1 evidence in the FDA multidisciplinary reviews. Primary result: the selected dose was justified in 0 programs, not justified in 1 (sotorasib), and indeterminate in 24 of 25 (96%) — the regulatory record does not contain the per-dose evidence needed to audit the dose at all. FDA verdict: dose-comparison requirement 3, explicit optimization concern 6, explicit endorsement 16 (headline 9/25).

## Contents

- `dose-decision-audit-HYPOTHESIS_AND_APPROACH.md` — frozen design: primary endpoint, classification rules, pre-analysis decisions, and the §19 Gemini reconciliation
- `dose-decision-audit/analysis/` — analysis script (`analyze.py`) and outputs, including the I3 sensitivity, the GPT-corrections re-run, and the Gemini-reconciliation re-run
- `dose-decision-audit/validation/` — dual independent extraction, comparison, and adjudication; the GPT-corrections report and the Gemini-reconciliation report with the adjudicated-values CSVs
- `dose-decision-audit/references.md` — 34 verified references
- `dose-decision-audit/PROJECT_PLAN.md` — six-phase plan from data collection through write-up
- `fda-reviews/` — case-study database build (`build_db.py`) and CSV exports (25 programs, 263 cohort rows)

## Notes

- The manuscript draft and the PDF/Word files are kept locally, not in this repo.
- The case-study database (`.sqlite`), the FDA review PDFs, and the earlier Phase 1 cohort work (19,372 trials, including `trials.csv`) are kept locally, not in this repo. The cohort file is not used by this audit.
- The analysis reads only `fda-reviews/fda_case_studies.sqlite` plus the adjudicated-values CSV for the current re-run (`dose-decision-audit/validation/adjudicated-values-gemini-reconciliation.csv`; earlier re-runs used `adjudicated-values.csv` and `adjudicated-values-gpt-corrections.csv`).
