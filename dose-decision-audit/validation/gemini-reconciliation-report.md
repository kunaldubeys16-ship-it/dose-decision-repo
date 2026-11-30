# Gemini reconciliation — corrections report

**Date:** 30 November 2026
**Source:** Gemini's FINAL revision, `~/workspace/user/files/Dose-selection-audit-V2-FINAL_6_6y9o.docx`
("Can Phase 2 Dose Selection Be Reconstructed from Public FDA Reviews? A 25-Program
Oncology Audit, Source-Page Provenance Reassessment, and Interim Blinded Verification",
5,483 words; primary 7/25, inclusive 10/25)
**Method:** every Gemini claim used below was checked against the source FDA
multidisciplinary review PDF in `fda-reviews/` by reading the rendered page (not
extracted text) and checking the table's provenance (observed vs simulated, study,
population, units). Where a Gemini claim could not be verified from the review, it
was not adopted.
**Inputs:** original database `fda-reviews/fda_case_studies.sqlite` (25 programs,
263 cohort rows, SHA-256 `0d32913fb9280761f682dce1eadbab52fb42e98ccb35b7b98af8f8393b7fc2d3`,
verified unchanged after the re-run); adjudicated-values source
`validation/adjudicated-values-gemini-reconciliation.csv` (the GPT-corrections CSV
with the Gemini changes); analysis script `dose-decision-audit/analysis/analyze.py`
(minimal additions: `_clear_pk`, `_set_response`, `_insert_row` helpers and a
`[GEMINI RECONCILIATION]` block applied after the GPT block, so the talquetamab
reversal undoes the GPT correction on the same rows).
**Outputs:** `analysis/output-gemini-reconciliation.md` (literal frozen rule),
`analysis/output-gemini-reconciliation-i3.md` (I3 sensitivity). Cohort rows analysed:
**283** (273 + 10 tarlatamab inserts).

## Headline result

| Measure | V3 (GPT-corrected) | V4 (Gemini-reconciled) | Change |
|---|---|---|---|
| Primary, literal frozen rule: justified / not justified / indeterminate | 0 / 1 / 24 | **0 / 1 / 24** | none |
| I3 sensitivity: justified / not justified / indeterminate | 4 / 1 / 20 | **2 / 2 / 21** | mobocertinib and talquetamab justified calls withdrawn; tarlatamab not justified added |
| Programs flipping literal → I3 | 4 of 5 determinate | **3 of 4 determinate** | — |
| Shape: flat / rising / inverted / mixed / unclear / not evaluable | 0 / 0 / 0 / 5 / 2 / 18 | **0 / 0 / 1 / 3 / 2 / 19** | inverted +1 (tarlatamab); mixed −2 (talquetamab, mobocertinib); not evaluable +1 |
| Per-dose PK at ≥2 levels | 13/25 (52.0%) | **12/25 (48.0%)** | talquetamab −2 levels, mobocertinib −1, tarlatamab +6; pemigatinib already counted |
| Per-dose response at ≥2 levels | 12/25 (48.0%) | **12/25 (48.0%)** | none (adagrasib 1→0 response levels, but it was already below the ≥2 threshold) |
| Both PK and response at ≥2 levels | 7/25 (28.0%) | **6/25 (24.0%)** | talquetamab and mobocertinib drop out; tarlatamab enters |
| DLT window stated | 2/25 | **2/25** | none |
| Per-dose DLT counts complete | 3/25 | **3/25** | none |
| Decision milestone identifiable | 2/25 | **2/25** | none |
| Dose-lock point recorded (dated) | 6/25 (4 dated) | **6/25 (4 dated)** | none |
| FDA verdict (D14): requirement / concern / endorsement / none | 3 / 6 / 16 / 0; headline 9/25 | **3 / 6 / 16 / 0; headline 9/25** | none |
| MTD identified / not reached / not stated | 5 / 14 / 6 | **5 / 14 / 6** | none |
| RP2D is highest dose tested | 5/24 | **5/24** | none |
| Replication pairs, median difference | 8 pairs, −3.7 pp | **8 pairs, −3.7 pp** | none |
| Shape agreement with stored labels | 13/25 | **14/25** | talquetamab re-derived "not evaluable" now agrees with its stored "unclear" |
| Binding constraint (not-evaluable programs with ≤1 PK level) | 12 of 18 | **13 of 19** | — |

**The primary finding is unchanged:** 0 justified, 1 not justified (sotorasib),
24 indeterminate (96.0%), all reason (a) — evidence absent from the review. The
reconciliation changes which programs are classifiable and what the I3 sensitivity
says, not the primary endpoint. The primary is driven by the DLT-window rule
(§13), not by PK counts, so it is robust to these data corrections.

## Corrections applied

### 1. Talquetamab — GPT correction withdrawn (PopPK-simulated, not observed)

- **Gemini's claim:** the p.74 Cmax values are PopPK-simulated.
- **Verified:** the p.74 values (2,940 ng/mL at 0.4 mg/kg QW, 3,410 ng/mL at
  0.8 mg/kg Q2W, at 16 weeks) match FDA Tables 34–35 (PDF pp.273–274) exactly,
  and those tables state "Exposure simulated in 392 MonumenTAL-1 patients". The
  p.74 table is a rounded reproduction of simulated exposures, not observed PK.
  The GPT correction of 30 Nov 2026 was wrong here.
- **Action:** both Cmax values voided on cohorts 111 (0.4 mg/kg QW RP2D) and
  113 (0.8 mg/kg Q2W RP2D) via `_clear_pk`. Response values stand (Table 14,
  p.93 — response is not affected).
- **Effect:** talquetamab PK levels 2 → 0; shape mixed → not evaluable; I3
  justified → indeterminate. The manuscript's "first classifiable biologic" /
  "first determinate biologic under I3" claims for talquetamab are withdrawn;
  the Table 14 sensitivity (which response cut) is moot for talquetamab's PK —
  it has none.
- **Transfer:** tarlatamab is now the first classifiable biologic (shape
  inverted) and the first determinate biologic under I3 (not justified).

### 2. Tarlatamab — Table 63 PK and Table 14 response added (real recovery)

- **Gemini's claim:** Table 63 has observed Cycle 2 PK; Table 14 has response.
- **Verified:** Table 63 (PDF p.277) is observed Cycle 2 PK (geometric means,
  no simulated-data footnote). It has **10 dose rows** (0.003, 0.01, 0.03, 0.1,
  0.3, 1, 1/3, 1/10, 1/30, 1/100 mg) — Gemini counted 9, missing the 0.1 mg
  row (N=1, all N/A). Six regimens have N≥4 and were added:
  0.3 mg (N=5, Cmax 0.056 µg/mL, AUCtau 8.9 µg·day/mL),
  1 mg (N=7, 0.23, 23.8),
  1/3 mg (N=5, 0.98, 106),
  1/10 mg (N=19, 2.80, 242),
  1/30 mg (N=4, 9.3, 879),
  1/100 mg (N=40, 25.1, 2830).
  Q2W tau = 336 h; AUCtau stored in µg·h/mL (×24) with interval
  "0-336h (tau, Q2W)" so `daily_auc()` normalises per I5. The 1/3, 1/10, 1/30,
  1/100 labels are step-up regimens (1 mg step-up → target dose), inserted at
  their target doses per D13. The N=1 rows (0.003–0.1 mg) were NOT added — the
  review itself excludes them from its dose-proportionality assessment.
  Table 14 (PDF p.86, reviewer's analysis, study 20160232) has 6 response
  cohorts: 0.3 mg 11.1% (1/9), 1 mg 12.5% (1/8), 3 mg 44.4% (4/9),
  10 mg 33.3% (8/24), 30 mg 12.5% (1/8), 100 mg 19.7% (15/76). The DB's
  existing 10 mg and 100 mg values matched Table 14 exactly, so only the 4
  new response cohorts (0.3, 1, 3, 30 mg) were added. Caveat: p.86 does not
  label Table 14's population as SCLC. The 10 mg row's adjudicated Cmax 4.3
  (peak, p.94) was voided — Table 63's geometric-mean Cmax 2.80 (N=19)
  supersedes it.
- **Effect:** tarlatamab PK levels 0 → 6, response levels 2 → 6; shape
  **inverted** (the first inverted program); literal justification indeterminate
  (a) (no DLT window); I3 **not justified** — 3 mg responded 44.4% vs RP2D
  33.3% (+11.1 pp above the RP2D); the RP2D sits above the most efficacious
  dose and §12 gives no tolerability escape for this direction (I7). Detail:
  exposure fold across range 317.98 (AUC, daily-normalised); response range
  33.3 pp; rising lowest→RP2D 27.19-fold exposure, +22.2 pp response; best
  below RP2D 44.4% (3 mg); best above RP2D 19.7% (100 mg).
- **Sensitivity / fragility:** the inverted call rests on a 9-patient cohort
  (3 mg, 4/9) and the +11.1 pp difference is just above the frozen 10 pp
  threshold. If the 3 mg cohort had responded one patient fewer (3/9 = 33.3%),
  tarlatamab would not be inverted. This is recorded, not smoothed over: the
  call follows the frozen rule from the values, and the values are what the
  review reports.

### 3. Pemigatinib — Table 40 verified; NO correction (unit trap)

- **Gemini's claim:** Table 40 has observed steady-state PK at 4 regimens.
- **Verified:** Table 40 (PDF p.182, printed p.181) is observed steady-state PK
  in cancer patients (Study 101): 6 QD (N=4, Cmax 79), 9 QD (N=18, Cmax 162),
  13.5 QD (N=57, Cmax 236), 20 QD (N=13, Cmax 421). **The values are in nM,
  not ng/mL** (AUC 1050/1670/2620/4150 nM·h). The DB's current values
  (Cmax 38.5/79/115/205 ng/mL; AUC 512/814/1277/2023 ng·h/mL) are Table 40
  itself converted at MW 487.5 g/mol — CORRECT. Gemini mislabelled the units;
  superseding with 79/162/236/421 ng/mL would have doubled the true Cmax.
- **Action:** none. Pemigatinib stays PK-only (4 PK levels, 0 response levels).
  Recorded as a verification, not a recovery. Lesson: check the units, not
  just the numbers.

### 4. Adagrasib — response corrected to confirmed ORR; no PK to remove

- **Gemini's claim:** Table 51's 200 mg SD and 400 mg BID columns are healthy
  volunteers; the 400 mg BID response is preliminary 67% (4/6) vs confirmed
  50% (2/4).
- **Verified:** Table 51 (PDF p.264): the 200 mg SD and 400 mg BID columns are
  from study 849-006 = healthy subjects; only the 600 mg columns are cancer
  patients (849-001). The DB holds **no 400 mg BID PK value** (cohort 20's
  source note already says "no per-dose PK or DLT data reported for 400 mg
  BID"), so there is nothing to remove. FDA assessment, p.93 (printed p.92):
  400 mg BID preliminary ORR 67% (4/6) vs confirmed ORR 50% (2/4).
- **Action:** cohort 20 response set to confirmed ORR 50.0% (2/4) via
  `_set_response`. N=4 → ineligible under the frozen N≥5 rule, consistent with
  the manuscript's use of confirmed ORR elsewhere.
- **Effect:** adagrasib evaluable response levels 1 → 0 (PK levels already 0).
  Adagrasib remains not evaluable; no count changes.
- **Sensitivity:** if the preliminary 4/6 were used, the cohort would qualify
  at 66.7% and adagrasib would have 1 evaluable response level — still not
  classifiable (needs ≥2 response levels and ≥2 PK levels; PK is 0). The
  choice does not move any reported count, but it is recorded because the
  frozen rules do not settle which ORR cut to use when a review reports both.

### 5. Mobocertinib — 120 mg Cmax voided (no N, no observed label)

- **Gemini's claim:** the 120 mg Cmax,ss 52.7 ng/mL is unresolved (no N, no
  observed-vs-PopPK label).
- **Verified:** the 120 mg value appears in narrative text (PDF p.91, printed
  p.90) as "in patients" with **no N and no observed-vs-PopPK label**. The
  160 mg value (70.4) has a table source (Table 67, PDF p.283, N=70).
- **Action:** the 120 mg Cmax voided on cohort 47 via `_clear_pk`. The 160 mg
  value stands.
- **Effect:** mobocertinib PK levels 2 → 1 → not classifiable; its I3 justified
  call is withdrawn to indeterminate.
- **Sensitivity:** if the 120 mg value were counted as observed, mobocertinib
  would have 2 PK levels (120, 160 mg) and 2 response levels (19.0% → 50.0%,
  +31.0 pp; exposure fold 1.34) — shape mixed, and under I3 the RP2D (160 mg,
  the highest dose, maximal response 50.0% and maximal exposure) would meet
  clause (i) → **I3-justified**. The primary is unaffected either way
  (indeterminate (a) under the literal rule). Gemini reports primary
  completeness 7/25 with an upper bound of 8/25 if this value is observed —
  that bound is exactly this sensitivity.

### 6. Asciminib — no value change; Week 24 MMR retained (sensitivity recorded)

- **Gemini's claim:** Table 15 has steady-state exposure at 3 regimens;
  Table 32 has MMR response.
- **Verified:** Table 15 (PDF p.102) is a formal steady-state exposure table
  at 3 regimens (80 QD Cmax 1781 ng/mL; 40 BID 793; 200 BID 5642) with no
  simulated/predicted label. The DB's rows 25 (40 BID: Cmax 0.793 µg/mL,
  AUC 5.262) and 30 (80 QD: Cmax 1.781, AUC 15.112) already match it exactly
  — no value change. Table 32 (PDF p.174, printed p.173) confirms the DB's
  16.0% (4/25) and 28.6% (4/14) are **MMR by Week 24**; Overall MMR is 60.0%
  (15/25) and 50.0% (7/14).
- **Decision:** retain the Week 24 values. They are a fixed timepoint and the
  pre-existing extraction choice (the primary CML endpoint timepoint); changing
  the timepoint after seeing the consequence would be outcome-driven.
- **Sensitivity:** under Overall MMR, D4 would not fire (best above RP2D 50.0%
  vs RP2D 60.0%) and clause (i) would fail on exposure (RP2D AUC 5.262 vs max
  15.112 — 2.87-fold, outside the 2-fold tolerance), yielding **not justified
  under the literal reading**. The asciminib DLT window IS stated (28 d), so
  the literal rule would not force this to indeterminate. This is the one
  program where the response-timepoint choice moves a determinate call, and it
  is recorded here rather than resolved by re-extraction.
- **Caveats recorded:** Table 15 gives no N per regimen. The T315I 200 mg BID
  response 42.2% (19/45) is not in Table 32 — it comes from a different table;
  secondary row only, no change.

### 7. Avapritinib — no value change (Table 67 arithmetic means; Table 65 match)

- **Gemini's claim:** Table 67 has PK at 5 regimens; Table 65 has response.
- **Verified:** Table 67 (PDF p.174, printed p.173) observed Day 15 values are
  **arithmetic means** ("Data are presented as Mean"), systematically 2.6–10%
  higher than the DB's Table 61 values at 90–400 mg (90 mg 239/4660 vs
  233/4560; 135 mg 435/8030 vs 424/7820; 200 mg 526/10100 vs 503/9550;
  300 mg 905/16900 vs 813/15400; 400 mg 1140/21300 vs 1040/19400 ng units);
  no N per regimen in Table 67, no 30/60 mg rows. Table 65 (PDF p.166),
  image-only, PDGFRA exon 18: 300 mg ORR 87.5% (N=32), 400 mg 72.7% (N=11)
  — matches the DB's rows 189/190 exactly.
- **Decision:** retain Table 61 (the primary PK summary). No value change;
  shape stays unclear either way (the Table 67 values would not change the
  shape label: exposure fold and response range move together within the same
  band).

### 8. Amivantamab — no change (monkey TK); Gemini's "only table" claim corrected

- **Gemini's claim:** Table 10 is cynomolgus monkey TK.
- **Verified:** Table 10 (PDF p.65) is cynomolgus monkey TK ("TK parameters in
  monkeys dosed subcutaneously with JNJ-61186372"). The DB has no human PK
  from Table 10 (rows 6–13 all NULL PK) — correct, nothing to remove.
- **Correction to Gemini:** Table 10 is NOT the only numeric Cmax/AUC display
  in the review — two further monkey TK displays exist (PDF pp.56, 60). No
  human cross-dose PK table exists in the review. No change.

### 9. Belzutifan — no change

- Single dose 120 mg QD. Row 66 (120 QD: Cmax 1.7, AUC 18.1); row 69
  (120 BID: AUC 42.4, an "up to" maximum, no Cmax, no N) — the analysis counts
  2 PK levels for belzutifan. No change in this reconciliation; the 120 BID
  "up to" value is recorded as an open minor question in design doc §19.

### 10. Revumenib — no change (relative-dose values not imputed)

- **Gemini's claim:** Tables 62/67 pool relative-dose response across CYP3A4
  inhibitor strata.
- **Verified:** Table 62 values match the DB exactly (L-1 7/29, RP2D 22/104,
  L+1 5/9). Table 67 pooling confirmed — Arm B spans 113–226 mg (not
  113–163 mg as Gemini's text states in one place) and Arm C (cobicistat) also
  feeds the same relative labels. The DB does not impute pooled relative-dose
  values to absolute regimens (consistent with I11); the Table 62 relative
  levels are counted in the completeness field via COMPLETENESS_OVERRIDES, not
  as cohort rows. No change.

### 11. Inavolisib — no change (pooled dose-normalized means)

- **Gemini's claim:** Table 52 is pooled dose-normalized means.
- **Verified:** Table 52 (PDF p.225) is pooled dose-normalized geometric means
  only; no other dose-specific PK table exists (Table 49 is 9 mg by
  formulation; p.39 steady-state Cmax 69 ng/mL at 9 mg confirmed). The DB is
  correct: only row 258 (9 mg) carries PK, via adjudication. No change.

### 12. Elranatamab — rules difference, not an error (no change)

- **Gemini's claim:** Table 68 has single-dose PK at 10 regimens; Gemini
  counts elranatamab (flagged) under its Rule 2.
- **Verified:** Table 68 (PDF p.189) is Week 1 single-dose PK (4 IV + 6 SC
  cohorts). Table 72 (PDF p.210) is Week 24 PK only at 76 mg (Cmax 25.8,
  Ctrough 23.9, AUCtau 173). Flag: Table 68 prints 50 µg/kg IV AUCtau 0.121,
  out of sequence vs 0.780 at 30 µg/kg — likely a source typo, not used.
- **Decision:** single-dose PK substitution is NOT adopted into the frozen
  rules — that would change the frozen rules post-hoc. Under my frozen rules
  elranatamab stays as the analysis has it (0 PK levels, not evaluable).
  Recorded as a rules difference, not an error.

### 13. Epcoritamab — no change (PopPK only)

- **Gemini's claim:** Table 86 is PopPK model-predicted.
- **Verified:** Table 86 (PDF p.255) is PopPK model-predicted ("Dose
  Proportionality Assessment Using Final Population Pharmacokinetics Model";
  Week 4: 6 regimens; Week 12: 7 regimens, 1.5–60 mg). Not counted (observed
  PK required). No change.
- **Open minor question:** the DB holds one Cmax value at 48 mg (Table 22,
  steady-state Cmax 10.8 µg/mL at end of Cycle 3, row 213); the analysis counts
  0 PK levels for epcoritamab because the PK metric requires ≥2 levels carrying
  it. Gemini also counts 0. No count changes either way; whether Table 22's
  single value should be treated as observed steady-state PK is left open.

### 14. Selpercatinib, vorasidenib, sotorasib, zanubrutinib — GPT corrections stand

- Gemini confirms all four GPT corrections. Values verified against Gemini's
  Table 3: sotorasib 4 PK levels, vorasidenib 6 PK levels, selpercatinib
  9 PK levels — all match the re-run. No mismatches, no changes.
- **Zanubrutinib counting note:** Gemini's Table 3 lists "2 obs repeat
  (160 BID, 320 QD)" — the matched-regimen count (levels with both PK and
  evaluable response, the ones plotted in its Figure 3). The DB carries 5
  Table 64 PK levels (40/80/160 QD, 320 QD, 160 BID). The shape (mixed, Cmax
  fold 7.7×) is computed from the evaluable levels and is the same under either
  count. No change.

## Divergences from Gemini (not adopted)

- **Gemini's headline (7/25 primary, 10/25 inclusive) is not my headline.**
  Gemini's "primary completeness" is a different endpoint from my primary
  justification classification: it counts programs with ≥2 PK levels and ≥2
  evaluable response levels (7/25, or 6/25 repeat-dose only), while my primary
  asks whether the RP2D is justified (0/25) under the literal frozen rule,
  which additionally requires a stated DLT window. The two numbers answer
  different questions. My completeness table's "both ≥2 levels" (6/25) is the
  closest analogue to Gemini's 7/25; the difference is elranatamab (single-dose
  substitution, which my frozen rules do not admit) and the mobocertinib
  120 mg value (which I void and Gemini leaves unresolved, bounding its
  primary at 7–8/25).
- **Gemini's V1 baseline uses pre-correction numbers** (11/25 PK, 6/25 both,
  I3 3/1/21). The corrected V1 baseline is 13/25 PK, 7/25 both, I3 4/1/20
  (GPT-corrected V2). Gemini's V2 verification package (extraction_all25.csv,
  coverage_all25.csv, SHA manifest, figure code) and its Data Availability
  statement link to the deleted `proceed-kill-timing` repo; the current repo is
  `dose-decision-repo` and the manuscript is not on GitHub. None of Gemini's
  cited V2 files were in my possession.
- **Inter-pass agreement discrepancy (unresolved, minor):** my validation
  reports 175/225 fields (77.8%, 9 fields); Gemini reports 155/200 (77.5%,
  8 fields). The difference is one field per program (200 vs 225); which field
  Gemini omitted is not established from its text. My reported number is
  unchanged.

## What Gemini got wrong (for the record)

- **Talquetamab provenance** (see §1): Gemini was RIGHT here — it identified
  Tables 34–35 as pooled PopPK simulations ("false completeness from ineligible
  sources"). The error was mine: the GPT correction of 30 Nov 2026 added the
  p.74 values as observed PK without checking their source table. The values
  are now out.
- **Pemigatinib units** (see §3): Table 40 values are nM, not ng/mL.
- **Tarlatamab regimen count** (see §2): Table 63 has 10 dose rows, not 9 —
  Gemini missed the 0.1 mg row (N=1, all N/A). Immaterial (N=1 rows are
  excluded by both methods), but the count in its text is wrong.
- **Amivantamab "only table"** (see §8): Table 10 is not the only numeric
  Cmax/AUC display; two further monkey TK displays exist (pp.56, 60).
- **Revumenib Arm B range** (see §10): Arm B spans 113–226 mg, not 113–163 mg.

## Method notes

- The overrides mechanism was extended minimally: `_clear_pk` (voids cmax/auc
  on a cohort row, keeping response/DLT data), `_set_response` (sets
  orr_pct/n_orr/orr_n), `_insert_row` (inserts a new cohort row). The Gemini
  block runs after the GPT block in `apply_adjudicated_overrides`, so the
  talquetamab reversal undoes the GPT correction on the same rows.
  `apply_adjudicated_overrides` now returns `(log, gpt_mode, gemini_mode)`.
- The tarlatamab inserts initially used auc_interval `"tau (336h, Q2W)"`,
  which `auc_interval_hours()` does not parse (it needs `0-336h`, `(336h)`, or
  the hardcoded `tau`+`168h` case); the output carried an "AUC interval not
  parseable" flag on all 6 tarlatamab levels. Fixed to `"0-336h (tau, Q2W)"`
  and re-run; the flag is gone and the exposure fold is unchanged (317.98 —
  the interval is the same for all levels). The glofitamab interval
  `"504h (tau, Q3W)"` has the same parse problem (pre-existing, V3) and was
  not changed.
- A stale hardcoded narrative string in `analyze.py` (§4.4 level-counting
  rule and the §13 log) said vorasidenib's PK and response levels "overlap at
  only one level (50 mg)". Checked against the analysed temp DB: vorasidenib
  has 6 AUC levels (10/25/50/100/200/300 mg) and 3 evaluable response levels
  (50 mg 0.0% n=5; 100 mg 28.6% n=7; 200 mg 16.7% n=6) — the overlap is
  **three levels (50, 100, and 200 mg)**, as the manuscript's Table 5 note
  already says. Both strings were corrected and the analysis re-run; the
  diff against the previous outputs is exactly those two strings — no number
  changed. (Pre-existing V1-era error, not a Gemini finding.)
- The original sqlite was never modified (SHA-256 unchanged after the re-run).
- Small-cells sensitivity: only vorasidenib changes (unclear → inverted),
  same as V3.
- D9 sensitivity null (no program's shape changed when expansion rows were
  excluded). The <3-dose-levels sensitivity is null (no program has <3 levels).
  The milestone-only sensitivity remains not computable (per-cohort evidence is
  not dated in the reviews).

## Files changed in this reconciliation

- `dose-decision-audit/validation/adjudicated-values-gemini-reconciliation.csv`
  (new; 25 rows — the GPT-corrections CSV with the Gemini changes)
- `dose-decision-audit/analysis/analyze.py` (minimal additions, documented in
  the module docstring and design doc §19)
- `dose-decision-audit/analysis/output-gemini-reconciliation.md` (new)
- `dose-decision-audit/analysis/output-gemini-reconciliation-i3.md` (new)
- `dose-decision-audit/validation/gemini-reconciliation-report.md` (this file)
- Design doc §19; manuscript draft Version 4; V4 PDF/docx (see §19 for the
  manuscript changes).
