# PIPELINE TEST ONLY — NOT RESULTS

This output was produced by running the analysis script against the **current 17-program database** to test the pipeline. It is NOT a finding, NOT the study result, and must not be quoted, cited, or carried into the manuscript. The study analysis will be re-run on the completed ~20-program database.

# Dose-Decision Audit — Analysis Output

Generated: 2026-11-30  |  Database: `/home/hatch/workspace/research_notes/proceed-kill-timing-db/fda-reviews/fda_case_studies.sqlite` (analysed from a read-only copy)  |  Programs: 17

DB integrity check: `ok`

## Schema introspection (runtime)

- programs columns present: ['application_number', 'application_type', 'decision_milestone_basis', 'decision_milestone_dose', 'design', 'dlt_window_days', 'dose_response_basis', 'dose_response_shape', 'drug', 'fda_reference_id', 'in_cohort_db', 'mtd_reached', 'phase', 'program', 'retrieval_date', 'review_url', 'rp2d', 'rp2d_is_highest_dose_tested', 'rp2d_justified_basis', 'rp2d_justified_by_milestone_data', 'source_pdf', 'total_dlt_in_escalation', 'trial_name', 'trial_nct_id']
- cohorts columns present: ['auc', 'auc_interval', 'cmax', 'cohort_id', 'cohort_type', 'dlt_count', 'dlt_description', 'dose_label', 'dose_mg', 'dose_regimen', 'dose_unit', 'n_orr', 'n_pk', 'n_treated', 'orr_95ci', 'orr_n', 'orr_pct', 'pk_day', 'program', 'response_endpoint', 'source_page', 'source_table', 't_half', 'tmax']
- fda_assessments columns present: ['dose_optimized_fda_view', 'notes', 'pmr_details', 'pmr_dose_study', 'program', 'source_page', 'source_table']
- Stored derived fields present (used ONLY for the agreement comparison):
  - `dose_response_shape`: present
  - `rp2d_justified_by_milestone_data`: present
  - `mtd_reached`: present
  - `total_dlt_in_escalation`: present
  - `rp2d_is_highest_dose_tested`: present

## Primary endpoint — three-way classification of the RP2D

| Classification | n | % (95% CI) |
|---|---:|---|
| justified | 0 | 0.0% (95% CI 0.0–19.5) |
| not justified | 0 | 0.0% (95% CI 0.0–19.5) |
| indeterminate | 17 | 100.0% (95% CI 80.5–100.0) |
| **Total** | **17** | **100%** |

Indeterminate split by reason:
- (a) evidence absent from the review: 13
- (c) pattern not covered by the frozen rules: 4

## Secondary — dose-response shape

| Shape | n (primary, n<5 excluded) | % (95% CI) | n (sensitivity, small cells included) |
|---|---:|---|---:|
| flat | 0 | 0.0% (95% CI 0.0–19.5) | 0 |
| rising | 0 | 0.0% (95% CI 0.0–19.5) | 0 |
| inverted | 0 | 0.0% (95% CI 0.0–19.5) | 0 |
| unclear (mixed pattern) | 4 | 23.5% (95% CI 6.8–49.9) | 4 |
| not evaluable | 13 | 76.5% (95% CI 50.1–93.2) | 13 |

## Secondary — other proportions

- RP2D is the highest dose tested: 1/17 — 5.9% (95% CI 0.1–28.7)
- MTD identified (as-extracted, D11): yes 4, no 9, not stated 4, missing/other 0
- FDA verdict (mutually exclusive buckets; rule-based mapping, D8):
  - Aligned / no dose issue: 3 — 17.6% (95% CI 3.8–43.4)
  - PMR/PMC or dose-comparison/optimization requirement: 2 — 11.8% (95% CI 1.5–36.4)
  - Dose reduction/modification required: 0 — 0.0% (95% CI 0.0–19.5)
  - No FDA record / not applicable: 0 — 0.0% (95% CI 0.0–19.5)
  - UNMAPPED: 12 — 70.6% (95% CI 44.0–89.7)

## Evidence completeness

- DLT window stated: 3/17 — 17.6% (95% CI 3.8–43.4)
- Per-dose PK table present (>=2 dose levels with PK): 5/17 — 29.4% (95% CI 10.3–56.0)
- Per-dose DLT counts present (all Phase 1 rows): 1/17 — 5.9% (95% CI 0.1–28.7)
- Per-dose response present (>=2 dose levels): 9/17 — 52.9% (95% CI 27.8–77.0)
- Decision milestone identifiable: 2/17 — 11.8% (95% CI 1.5–36.4)
- Dose-lock point recorded: NOT IN DB — no dose-lock field exists (see Ambiguities)

## Paired replication — Phase 1 vs registrational ORR at the RP2D

- Paired programs: 6/17; median paired difference (registrational − Phase 1): -5.9 pp; range -21.9 to +9.3 pp.
- Population / line-of-therapy / response-assessment concordance: NOT IN DB — fields do not exist in the current schema (see Ambiguities).

| Program | Phase 1 ORR at RP2D (n) | Registrational ORR at RP2D (n) | Difference (pp) |
|---|---|---|---|
| amivantamab | 34.1% (n=n/a) | 39.5% (n=81) | +5.4 |
| avapritinib | 87.5% (n=32) | 84.0% (n=43) | -3.5 |
| mobocertinib | 50.0% (n=28) | 28.1% (n=114) | -21.9 |
| pirtobrutinib | 58.4% (n=77) | 50.0% (n=120) | -8.4 |
| sotorasib | 47.1% (n=34) | 37.4% (n=123) | -9.7 |
| trastuzumab_deruxtecan | 51.0% (n=51) | 60.3% (n=184) | +9.3 |

## Sensitivity analyses

- Excluding programs with <3 dose levels: excluded 0 program(s); remaining 17. Three-way counts among remaining: {'indeterminate': 17}.
- Shape with small cells included: see Table in the shape section above.
- Justification re-run on earliest-milestone evidence only: NOT COMPUTABLE — no per-row timing / dose-lock date in the DB (see Ambiguities).
- Subgroup by modality: NOT COMPUTABLE — no modality field in the DB (see Ambiguities).

## Agreement: re-derived labels vs stored (first-pass) labels

Stored labels are the mining agent's first-pass classifications. Per the freeze (§11), they are compared as a check and never used as results.

| Program | Re-derived shape | Stored shape | Shape agree? | Re-derived justification | Stored justification | Justification agree? | RP2D-highest re-derived / stored |
|---|---|---|---|---|---|---|---|
| adagrasib | not evaluable | unclear | yes | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| amivantamab | not evaluable | unclear | yes | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| asciminib | unclear (mixed pattern) | rising | NO | indeterminate ((c) pattern not covered by the frozen rules) | yes | NO | no / no |
| avapritinib | unclear (mixed pattern) | inverted | NO | indeterminate ((c) pattern not covered by the frozen rules) | not assessable | yes | no / no |
| belzutifan | not evaluable | unclear | yes | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| elranatamab | not evaluable | unclear | yes | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / yes |
| glofitamab | not evaluable | rising | NO | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / yes |
| mobocertinib | unclear (mixed pattern) | rising | NO | indeterminate ((c) pattern not covered by the frozen rules) | not assessable | yes | no / no |
| pirtobrutinib | not evaluable | flat | NO | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| pralsetinib | not evaluable | unclear | yes | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| repotrectinib | not evaluable | unclear | yes | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| revumenib | not evaluable | flat | NO | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| selpercatinib | not evaluable | unclear | yes | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| sotorasib | unclear (mixed pattern) | flat | NO | indeterminate ((c) pattern not covered by the frozen rules) | no | NO | yes / yes |
| talquetamab | not evaluable | rising | NO | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| tarlatamab | not evaluable | inverted | NO | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |
| trastuzumab_deruxtecan | not evaluable | rising | NO | indeterminate ((a) evidence absent from the review) | not assessable | yes | no / no |

- Shape agreement: 7/17.
- Justification agreement: 15/17.

## Per-program detail (re-derived)

### adagrasib (Adagrasib (Krazati))
- Application: NDA 216340; RP2D: 600 mg BID (parsed primary: 600.0 mg BID)
- Dose levels tested (Phase 1): 5 ([150.0, 300.0, 400.0, 600.0, 1200.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 1, response 1.
  - Note: Not Evaluable: 1 dose level(s) with PK data, 1 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); no per-dose response (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: 3)
- MTD reached (as-extracted): not stated
- FDA verdict: PMR/PMC or dose-comparison/optimization requirement (rule: pmr_dose_study = 1)
- DLT window: None days; milestone identifiable: no

### amivantamab (Amivantamab (Rybrevant))
- Application: BLA 761210; RP2D: 1050 mg (<80 kg) / 1400 mg (>=80 kg) IV weekly x4 then q2w (parsed primary: 1050.0 mg; MULTI-RP2D — only first-listed tested)
- Dose levels tested (Phase 1): 6 ([140.0, 350.0, 700.0, 1050.0, 1400.0, 1750.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 0, response 1.
  - Note: Not Evaluable: 0 dose level(s) with PK data, 1 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: 1)
- MTD reached (as-extracted): no
- FDA verdict: Aligned / no dose issue (rule: keyword: adequately justified / acceptable balance / concurred)
- DLT window: None days; milestone identifiable: no
- Replication pair: Phase 1 34.1% (n=n/a) vs registrational 39.5% (n=81); difference +5.4 pp

### asciminib (Asciminib (Scemblix))
- Application: NDA 215358; RP2D: 40 mg BID (non-T315I) / 200 mg BID (T315I) (parsed primary: 40.0 mg BID; MULTI-RP2D — only first-listed tested)
- Dose levels tested (Phase 1): 8 ([10.0, 20.0, 40.0, 80.0, 120.0, 150.0, 160.0, 200.0])
- Shape: **unclear (mixed pattern)** — PK metric AUC; exposure fold across range: 7.1354998099581906; response range: 26.200000000000003 pp; lowest→RP2D exposure fold: 1.0; lowest→RP2D response change: 0.0 pp; evaluable dose levels — PK 3, response 3.
  - Note: Mixed pattern: fits no frozen shape label (exposure fold 7.1354998099581906, response range 26.200000000000003 pp, lowest->RP2D exposure fold 1.0, lowest->RP2D response change 0.0 pp).
- Justification: **indeterminate** — (c) pattern not covered by the frozen rules. Basis: Mixed pattern: fits no frozen shape label (exposure fold 7.1354998099581906, response range 26.200000000000003 pp, lowest->RP2D exposure fold 1.0, lowest->RP2D response change 0.0 pp).
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): no
- FDA verdict: UNMAPPED (rule: FDA states dose not optimized/not determined but no PMR/PMC was issued — no frozen bucket covers this)
- DLT window: 28 days; milestone identifiable: yes

### avapritinib (Avapritinib (Ayvakit))
- Application: NDA 212608; RP2D: 300 mg QD (parsed primary: 300.0 mg QD)
- Dose levels tested (Phase 1): 7 ([30.0, 60.0, 90.0, 135.0, 200.0, 300.0, 400.0])
- Shape: **unclear (mixed pattern)** — PK metric AUC; exposure fold across range: 14.160583941605838; response range: 14.799999999999997 pp; lowest→RP2D exposure fold: 1.0; lowest→RP2D response change: 0.0 pp; evaluable dose levels — PK 7, response 2.
  - Note: Mixed pattern: fits no frozen shape label (exposure fold 14.160583941605838, response range 14.799999999999997 pp, lowest->RP2D exposure fold 1.0, lowest->RP2D response change 0.0 pp).
- Justification: **indeterminate** — (c) pattern not covered by the frozen rules. Basis: Mixed pattern: fits no frozen shape label (exposure fold 14.160583941605838, response range 14.799999999999997 pp, lowest->RP2D exposure fold 1.0, lowest->RP2D response change 0.0 pp).
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): yes
- FDA verdict: UNMAPPED (rule: no keyword rule matched view text: "Effective and tolerable - 'The proposed dosage of 300 mg QD is effective and shows to have a manageable safety profile' (p60); FDA agreed with pooling 300/400 mg efficacy data; no 'not optimal' language, and no FDA statement on whether 300 mg is optimal vs merely effective/tolerable")
- DLT window: None days; milestone identifiable: no
- Replication pair: Phase 1 87.5% (n=32) vs registrational 84.0% (n=43); difference -3.5 pp

### belzutifan (Belzutifan (Welireg))
- Application: NDA 215383; RP2D: 120 mg QD (parsed primary: 120.0 mg QD; RP2D row match AMBIGUOUS)
- Dose levels tested (Phase 1): 6 ([20.0, 40.0, 80.0, 120.0, 160.0, 240.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 1, response 0.
  - Note: Not Evaluable: 1 dose level(s) with PK data, 0 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); no per-dose response (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): no
- FDA verdict: Aligned / no dose issue (rule: keyword: adequately justified / acceptable balance / concurred)
- DLT window: None days; milestone identifiable: no

### elranatamab (Elranatamab (Elrexfio))
- Application: BLA 761345; RP2D: 12 mg Day 1 / 32 mg Day 4 / 76 mg Day 8 QW, then Q2W after >=24 weeks for responders (parsed primary: 12.0 mg; MULTI-RP2D — only first-listed tested; RP2D row NOT FOUND in Phase 1 rows)
- Dose levels tested (Phase 1): 15 ([0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 44.0, 50.0, 76.0, 80.0, 130.0, 215.0, 360.0, 600.0, 1000.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 1, response 0.
  - Note: Not Evaluable: 1 dose level(s) with PK data, 0 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); no per-dose response (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 1)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): not stated
- FDA verdict: UNMAPPED (rule: no keyword rule matched view text: "Reasonable - Applicant's proposed 12/32 mg step-up dosing regimen 'appears to be reasonable' (p96); E-R 'appeared to support the 76 mg' (p259); a Type C dose-optimization meeting was held 2022-04-05")
- DLT window: None days; milestone identifiable: no

### glofitamab (Glofitamab (Columvi))
- Application: BLA 761309; RP2D: 2.5/10/30 mg step-up Q3W (after obinutuzumab 1000 mg) (parsed primary: 30.0 mg; MULTI-RP2D — only first-listed tested; RP2D row NOT FOUND in Phase 1 rows)
- Dose levels tested (Phase 1): 16 ([0.005, 0.015, 0.045, 0.07, 0.1, 0.22, 0.3, 0.5, 0.6, 1.0, 1.8, 2.5, 4.0, 10.0, 16.0, 25.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 0, response 10.
  - Note: Not Evaluable: 0 dose level(s) with PK data, 10 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 1)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): yes
- FDA verdict: UNMAPPED (rule: no keyword rule matched view text: "Acceptable - FDA agreed the RP2D is acceptable (p76); no 'dose optimization' / Project Optimus language anywhere in the review")
- DLT window: None days; milestone identifiable: no

### mobocertinib (Mobocertinib (Exkivity))
- Application: NDA 215310; RP2D: 160 mg QD (parsed primary: 160.0 mg QD)
- Dose levels tested (Phase 1): 9 ([5.0, 10.0, 20.0, 40.0, 60.0, 80.0, 120.0, 160.0, 180.0])
- Shape: **unclear (mixed pattern)** — PK metric Cmax; exposure fold across range: 1.3358633776091082; response range: 31.0 pp; lowest→RP2D exposure fold: 1.3358633776091082; lowest→RP2D response change: 31.0 pp; evaluable dose levels — PK 2, response 2.
  - Note: Mixed pattern: fits no frozen shape label (exposure fold 1.3358633776091082, response range 31.0 pp, lowest->RP2D exposure fold 1.3358633776091082, lowest->RP2D response change 31.0 pp).
- Justification: **indeterminate** — (c) pattern not covered by the frozen rules. Basis: Mixed pattern: fits no frozen shape label (exposure fold 1.3358633776091082, response range 31.0 pp, lowest->RP2D exposure fold 1.3358633776091082, lowest->RP2D response change 31.0 pp).
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): yes
- FDA verdict: Aligned / no dose issue (rule: keyword: adequately justified / acceptable balance / concurred)
- DLT window: None days; milestone identifiable: no
- Replication pair: Phase 1 50.0% (n=28) vs registrational 28.1% (n=114); difference -21.9 pp

### pirtobrutinib (Pirtobrutinib (Jaypirca))
- Application: NDA 216059; RP2D: 200 mg QD (parsed primary: 200.0 mg QD)
- Dose levels tested (Phase 1): 7 ([25.0, 50.0, 100.0, 150.0, 200.0, 250.0, 300.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 1, response 1.
  - Note: Not Evaluable: 1 dose level(s) with PK data, 1 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); no per-dose response (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: 0 (stored: 0)
- MTD reached (as-extracted): no
- FDA verdict: UNMAPPED (rule: FDA states dose not optimized/not determined but no PMR/PMC was issued — no frozen bucket covers this)
- DLT window: None days; milestone identifiable: no
- Replication pair: Phase 1 58.4% (n=77) vs registrational 50.0% (n=120); difference -8.4 pp

### pralsetinib (Pralsetinib (Gavreto))
- Application: NDA 213721; RP2D: 400 mg QD, fasted (parsed primary: 400.0 mg QD)
- Dose levels tested (Phase 1): 7 ([30.0, 60.0, 100.0, 200.0, 300.0, 400.0, 600.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 1, response 0.
  - Note: Not Evaluable: 1 dose level(s) with PK data, 0 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); no per-dose response (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): yes
- FDA verdict: UNMAPPED (rule: no keyword rule matched view text: "Agreed - FDA generally agrees with the Applicant's position (p107); 400 mg QD has 'an acceptable safety profile'; no 'not optimal' language")
- DLT window: None days; milestone identifiable: no

### repotrectinib (Repotrectinib (Augtyro))
- Application: NDA 218213; RP2D: 160 mg QD x 14 days then 160 mg BID (parsed primary: 160.0 mg QD; MULTI-RP2D — only first-listed tested; RP2D row match AMBIGUOUS)
- Dose levels tested (Phase 1): 6 ([40.0, 80.0, 120.0, 160.0, 200.0, 240.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 1, response 0.
  - Note: Not Evaluable: 1 dose level(s) with PK data, 0 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); no per-dose response (<2 dose levels)
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: 3)
- MTD reached (as-extracted): no
- FDA verdict: UNMAPPED (rule: no keyword rule matched view text: "Optimal - 'the cumulative data support the 160 mg QD/BID dose regimen... as the optimal dose' (Sec 6.3.2.2, p84); caveat: >90% of data from a single dose level")
- DLT window: 28 days; milestone identifiable: no

### revumenib (Revumenib (Revuforj))
- Application: NDA 218944; RP2D: 163 mg q12h with strong CYP3A4 inhibitor / 276 mg q12h without (parsed primary: 163.0 mg; MULTI-RP2D — only first-listed tested; RP2D row match AMBIGUOUS)
- Dose levels tested (Phase 1): 5 ([113.0, 163.0, 226.0, 276.0, 339.0])
- Shape: **not evaluable** — PK metric Cmax; exposure fold across range: 1.5692007797270955; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 2, response 0.
  - Note: Not Evaluable: 2 dose level(s) with PK data, 0 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose response (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): not stated
- FDA verdict: UNMAPPED (rule: no keyword rule matched view text: "Agreed - FDA generally agrees revumenib at the proposed dosages induces clinical responses (p100); no 'dose optimization' language")
- DLT window: None days; milestone identifiable: no

### selpercatinib (Selpercatinib (Retevmo))
- Application: NDA 213246; RP2D: 160 mg BID (120 mg BID if <50 kg) (parsed primary: 160.0 mg BID; MULTI-RP2D — only first-listed tested)
- Dose levels tested (Phase 1): 8 ([20.0, 40.0, 60.0, 80.0, 120.0, 160.0, 200.0, 240.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 1, response 0.
  - Note: Not Evaluable: 1 dose level(s) with PK data, 0 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); no per-dose response (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): no
- FDA verdict: UNMAPPED (rule: no keyword rule matched view text: "Agreed - FDA generally agrees with the Applicant's assessment of the 160 mg BID dosage regimen (p116); no 'not optimal' language")
- DLT window: None days; milestone identifiable: no

### sotorasib (Sotorasib (Lumakras))
- Application: NDA 214665; RP2D: 960 mg QD (parsed primary: 960.0 mg QD)
- Dose levels tested (Phase 1): 4 ([180.0, 360.0, 720.0, 960.0])
- Shape: **unclear (mixed pattern)** — PK metric AUC; exposure fold across range: 1.32807570977918; response range: 25.0 pp; lowest→RP2D exposure fold: 0.8329048843187661; lowest→RP2D response change: 22.1 pp; evaluable dose levels — PK 4, response 3.
  - Note: Mixed pattern: fits no frozen shape label (exposure fold 1.32807570977918, response range 25.0 pp, lowest->RP2D exposure fold 0.8329048843187661, lowest->RP2D response change 22.1 pp).
- Justification: **indeterminate** — (c) pattern not covered by the frozen rules. Basis: Mixed pattern: fits no frozen shape label (exposure fold 1.32807570977918, response range 25.0 pp, lowest->RP2D exposure fold 0.8329048843187661, lowest->RP2D response change 22.1 pp).
- RP2D is highest dose tested: yes (stored: 1)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: 0)
- MTD reached (as-extracted): no
- FDA verdict: PMR/PMC or dose-comparison/optimization requirement (rule: pmr_dose_study = 1)
- DLT window: 21 days; milestone identifiable: yes
- Replication pair: Phase 1 47.1% (n=34) vs registrational 37.4% (n=123); difference -9.7 pp

### talquetamab (Talquetamab (Talvey))
- Application: BLA 761342; RP2D: 0.4 mg/kg weekly SC and 0.8 mg/kg Q2W SC (step-up 0.01/0.06 mg/kg) (parsed primary: 0.4 mg; MULTI-RP2D — only first-listed tested; RP2D row match AMBIGUOUS)
- Dose levels tested (Phase 1): 6 ([0.045, 0.135, 0.4, 0.8, 1.2, 1.6])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 0, response 3.
  - Note: Not Evaluable: 0 dose level(s) with PK data, 3 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): not stated
- FDA verdict: UNMAPPED (rule: no keyword rule matched view text: "Agreed - FDA generally agrees with the Applicant's summary of pharmacology and clinical pharmacokinetics (p66); E-R supports the RP2Ds; no 'dose optimization' language")
- DLT window: None days; milestone identifiable: no

### tarlatamab (Tarlatamab (Imdelltra))
- Application: BLA 761344; RP2D: 1 mg Day 1 -> 10 mg Day 8, Day 15, Q2W thereafter (parsed primary: 1.0 mg; MULTI-RP2D — only first-listed tested; RP2D row NOT FOUND in Phase 1 rows)
- Dose levels tested (Phase 1): 4 ([3.0, 10.0, 30.0, 100.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 0, response 2.
  - Note: Not Evaluable: 0 dose level(s) with PK data, 2 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: None)
- MTD reached (as-extracted): no
- FDA verdict: UNMAPPED (rule: no keyword rule matched view text: "Agreed - FDA generally agrees E-R analyses plus clinical findings support the proposed 1/10 mg regimen (p160); no 'dose optimization' language")
- DLT window: None days; milestone identifiable: no

### trastuzumab_deruxtecan (Trastuzumab deruxtecan (Enhertu, T-DXd))
- Application: BLA 761139; RP2D: 5.4 mg/kg IV Q3W (parsed primary: 5.4 mg)
- Dose levels tested (Phase 1): 7 ([0.8, 1.6, 3.2, 5.4, 6.4, 7.4, 8.0])
- Shape: **not evaluable** — PK metric None; exposure fold across range: None; response range: None pp; lowest→RP2D exposure fold: None; lowest→RP2D response change: None pp; evaluable dose levels — PK 1, response 3.
  - Note: Not Evaluable: 1 dose level(s) with PK data, 3 dose level(s) with evaluable response (need >=2 of each).
- Justification: **indeterminate** — (a) evidence absent from the review. Basis: no per-dose PK table (<2 dose levels); DLT window not stated
- RP2D is highest dose tested: no (stored: 0)
- Total DLTs in escalation: NOT RE-DERIVABLE — DLT counts missing for some Phase 1 rows (stored: 0)
- MTD reached (as-extracted): no
- FDA verdict: UNMAPPED (rule: FDA states dose not optimized/not determined but no PMR/PMC was issued — no frozen bucket covers this)
- DLT window: None days; milestone identifiable: no
- Replication pair: Phase 1 51.0% (n=51) vs registrational 60.3% (n=184); difference +9.3 pp

## Ambiguities in the frozen design (NOT resolved by this script)

These are gaps or inconsistencies in the frozen design doc that the script had to work around with documented implementation decisions (D1–D12). They require a decision by the study team; the script invents no rule.

1. **Shape anchors are inconsistent.** 'Flat' is defined across the tested dose range, but 'rising' is defined from the lowest dose to the RP2D. When the RP2D is the lowest evaluable dose, 'rising' is degenerate (lowest→RP2D change is zero by construction). The script applies the literal text.
2. **Mixed patterns have no label.** Exposure rising >=2-fold with response change <10 points (or vice versa) is neither flat nor rising under the frozen rules. The script reports these as 'unclear (mixed pattern)' / indeterminate (c).
3. **'Justified' vs the mining agent's reading.** The frozen definition requires the RP2D to be the lowest dose achieving maximal activity (or a higher dose supported by a rising exposure-response). The first-pass labels appear to use a looser 'supported as effective and tolerable' reading. The script follows the frozen definition.
4. **No rule for RP2D below the most efficacious dose.** A dose below the most active dose (highest response above the RP2D) is covered by neither the 'not justified' clauses nor the shape labels (inverted is defined only for the highest response BELOW the RP2D).
5. **'Acceptable tolerability' has no threshold.** The justified definition includes it, but no DLT or discontinuation threshold is specified. The script applies no tolerability test (D7).
6. **FDA verdict buckets do not cover 'not optimized, no action'.** A review stating the dose was not determined or not optimized, with no PMR/PMC issued, fits no frozen bucket. The script reports these as UNMAPPED.
7. **Dose ordering by mg ignores regimen.** QD vs BID rows at the same mg are distinct exposure levels, but the frozen rules order doses by dose level without defining how regimens compare. The script orders by dose_mg only (D3).
8. **No steady-state flag.** The frozen rules refer to steady-state exposure, but the DB carries no steady-state indicator; stored cmax/auc values are used as-is (D2).
9. **Expansion cohorts in the shape.** The frozen rules do not say whether expansion/backfill rows count toward the tested dose range. The script includes them (D1); excluding them would change some shapes.
10. **Mixed populations within a program.** Some programs have separate cohorts for different populations (e.g. T315I vs non-T315I) pooled in the same dose range. The frozen rules do not address this; the script pools them and the per-program detail flags the cohort mix only implicitly via dose labels.
11. **Earliest-milestone sensitivity and modality subgroup are not computable from the current schema.** No per-row timing / dose-lock date and no modality field exist in the DB (D12).
12. **Replication confounders are not in the DB.** Population, line of therapy, and response-assessment method for the paired cohorts are not stored; the replication table reports the paired numbers only.
13. **Multi-RP2D programs.** Weight-based and mutation-specific RP2Ds (e.g. two RP2Ds in one program) are tested on the first-listed RP2D only (D6); the frozen rules do not say how to handle them.

## Implementation decisions (D1–D12)

See the module docstring of `analyze.py` for the full text of each decision. None changes a frozen threshold; each exists only where the design doc is silent.
