# GPT Corrections Report — Dose-Decision Audit

**Date:** 30 November 2026
**Scope:** GPT reviewed the manuscript and the repo and found three missed
image-only PK tables plus an overstated timing limitation. All four
claims were verified against the source FDA review PDFs by direct page
reads. This report documents the corrections, the judgment calls, the
re-run, and every number that changed vs the validated output
(`analysis/output.md` / `analysis/output-i3-sensitivity.md`).

**Method.** The original database (`fda-reviews/fda_case_studies.sqlite`,
263 cohort rows) was NOT modified — its SHA-256 is unchanged after the
re-run (see §7). The corrections were applied through the
adjudicated-overrides mechanism to a temp DB copy, exactly as the
validation re-run did: `analysis/analyze.py --adjudicated-csv
validation/adjudicated-values-gpt-corrections.csv`, in both modes
(literal primary and `--i3-sensitivity`). The combined CSV is the
validation CSV with only three rows changed (talquetamab, selpercatinib,
vorasidenib — `per_dose_pk` and `adjudication_notes` only); all 25
validation rows and every validation value are intact. The script
detects the `"[GPT CORRECTION]"` marker in the CSV and applies the GPT
block in `apply_adjudicated_overrides()`; a plain validation re-run
with the unmarked CSV would not include the GPT corrections. The
manuscript was NOT edited — the re-run and this report are the
deliverables; the manuscript revision follows separately.

**One implementation fact that changes how the corrections read:**
in all three programs the database already held placeholder rows at the
corrected dose levels with NULL PK. The corrections therefore SET the
PK fields on the existing rows — no duplicate rows were inserted and
the cohort-row count stays 273 (263 extracted + 10 adjudicated
inserts), the same as the validated re-run:
- Talquetamab: cohorts 111 (0.4 mg/kg QW RP2D) and 113 (0.8 mg/kg Q2W
  RP2D) already carried pk_day "Week 16 (90% steady state, popPK)"
  with NULL PK; the Cmax values were set on those rows.
- Selpercatinib: cohorts 162–167, 169, 170 already existed with NULL
  PK; the Table 19.11 values were set on them. Cohort 168 (160 mg BID)
  already matched exactly and was not touched.
- Vorasidenib: cohorts 248–251 already existed with NULL PK; the
  Table 20 values were set on them. Cohort 247 (10 mg QD) had its AUC
  updated (see §3).

## 1. Talquetamab — steady-state Cmax (BLA 761342)

**Source.** "Accumulation and Drug Exposure" table, PDF p.74 (printed
p.73), BLA 761342.

**Correction.** 0.4 mg/kg QW Cmax 2,940 ng/mL = **2.94 ug/mL**;
0.8 mg/kg Q2W Cmax 3,410 ng/mL = **3.41 ug/mL**. Both at 16 weeks (90%
steady state), geometric mean. Applied to existing cohorts 111 and 113.
Under frozen I4 these are two distinct dose levels (distinct regimens).

**Result.** Talquetamab gains 2 PK levels (0 → 2) and becomes
classifiable: shape **not evaluable → mixed** (Cmax fold 1.16 across
the range; response range 22.5pp; RP2D response 72.5% pooled, n=164;
best below RP2D 50.0% at 0.135 mg/kg QW; best above RP2D 58.0% at
0.8 mg/kg Q2W). Lowest evaluable dose is the RP2D itself, so rising is
N/A (D1). Under the literal primary the program stays indeterminate
(a) — the DLT-window gate (§13) pre-empts the justification test, as
no DLT window is stated. **Under I3 it becomes justified** via clause
(i): the RP2D is the lowest dose achieving maximal activity (72.5%
max, within 10pp) and maximal exposure (RP2D Cmax 2.94 vs max 3.41,
within 2-fold). The secondary RP2D row (0.8 mg/kg Q2W) also becomes
classifiable: shape **inverted** (0.4 mg/kg QW 72.5% vs 58.0%,
+14.5pp); indeterminate (a) under the literal reading, **not
justified** under I3 (I7 — §12 gives no tolerability escape for this
direction).

**Judgment call — FDA Table 14 response rows NOT added.** The FDA
Table 14 response rows (PDF p.93, printed p.92) were not added to the
primary analysis, for two reasons. First, they use a different
response assessment — investigator-assessed IMWG 2011 — from the DB's
existing rows (IRC-assessed IMWG 2016, Applicant Tables 8/9); mixing
assessments in one dose-response series would conflate a method change
with a dose effect. Second, the DB already has ≥2 evaluable response
levels for talquetamab (3), so the Table 14 rows are not needed for
evaluability. The Table 14 values are recorded here for the record:
0.005 mg/kg n=4, 0%; 0.015 n=4, 0%; 0.045 n=6, 17%; 0.135 n=8, 50%;
0.405 n=30, 63%; 0.8 QW n=11, 73%; 0.8 Q2W n=44, 57%; 1.2 Q2W n=16,
62%.

**Table 14 sensitivity (computed, not assumed).** The sensitivity was
run through the real analysis code on a temp copy: the adjudicated
overrides (validation + GPT) were applied, then talquetamab's response
values were replaced with the Table 14 values on the existing rows
(0.045 → 17.0% n=6; 0.135 → 50.0% n=8; 0.4 QW → 63.0% n=30;
0.8 Q2W → 57.0% n=44; 0.8 weekly → 73.0% n=11; 1.2 Q2W → 62.0% n=16),
and `build_levels` + `shape_and_justification` were re-run in both
modes. Result: shape stays **mixed** (exposure fold 1.16; response
range 56.0pp); the literal primary is unchanged — indeterminate (a)
via the DLT-window gate. **The I3 classification WOULD change:
justified → indeterminate (a).** D4 fires: 0.8 mg/kg weekly 73.0% vs
RP2D 63.0% is exactly +10.0pp, at the frozen threshold, and DLT data
are absent at the 0.8 weekly level (row 115 dlt_count NULL;
program total_dlt_in_escalation NULL), so the comparison cannot be
made and the program is indeterminate (a) — not "not justified".
Under Table 14 the I3 counts would revert to 3/1/21 (the same counts
as the validated output, with talquetamab indeterminate rather than
justified). The secondary Q2W row under Table 14 / I3 is mixed /
indeterminate (a) via D4 (0.8 weekly 73.0% vs 57.0%, +16.0pp, DLT
absent). The Table 14 sensitivity therefore turns on a single
threshold point (+10.0pp) and on absent DLT data; it does not touch
the literal primary.

## 2. Selpercatinib — Table 19.11 observed C1D8 PK (NDA 213246)

**Source.** Table 19.11, PDF pp.384–385 (table begins p.384, numerical
rows on p.385), NDA 213246. Image table.

**Correction.** Observed Cycle 1 Day 8 PK, Observed rows only — the
Predicted and Pred/Obs rows are PBPK model output and were excluded.
AUC normalised to a daily basis per frozen I5 (BID ×2, QD ×1) before
storage, so `auc_interval` is "0-24h" (daily) and the daily
normalisation returns the stored value unchanged; Cmax in ug/mL:

| Dose | Cmax (ug/mL) | AUC daily (ug.h/mL) |
|---|---|---|
| 20 mg QD | 0.123 | 1.33 |
| 20 mg BID | 0.275 | 4.58 |
| 40 mg BID | 0.546 | 9.20 |
| 60 mg BID | 1.07 | 17.74 |
| 80 mg BID | 1.34 | 21.60 |
| 120 mg BID | 2.30 | 38.20 |
| 200 mg BID | 2.65 | 44.00 |
| 240 mg BID | 5.27 | 87.80 |

The 160 mg BID row already matches the DB exactly (AUC 51.6 / Cmax
2.98) and was not duplicated. Applied to existing cohorts 162–167,
169, 170, with pk_day "Cycle 1 Day 8 (repeat-dose, near steady
state)".

**Flags.** The table gives no n_pk per dose level. The 200 mg BID
values dip below 160 mg BID (AUC 44.00 vs 51.6; Cmax 2.65 vs 2.98) —
likely small-n noise (starting count n=3); no adjustment was made, and
the values are stored as reported.

**Result.** Selpercatinib gains 9 PK levels (0 → 9) but still has 0
evaluable response levels (only Phase 2 rows at 160 mg BID, which are
not Phase 1 levels), so it stays **not evaluable** and indeterminate
(a). Its contribution is to completeness only: per-dose PK ≥2 levels
rises by one program.

## 3. Vorasidenib — Table 20 C2D1 PK and the 10 mg AUC correction (NDA 218784)

**Source.** Table 20, PDF p.105 (printed p.104), NDA 218784. Image
table.

**Correction.** Repeat-dose (C2D1) PK, AUC0-10 to match the DB's
existing vorasidenib AUC basis (`auc_interval` "0-10h"; the script
normalises to a daily basis, so the daily values are 2.4× the stored
AUC0-10):

| Dose | Cmax (ug/mL) | AUC0-10 (ug.h/mL) |
|---|---|---|
| 25 mg QD | 0.0665 | 0.506 |
| 50 mg QD | 0.206 | 1.581 |
| 100 mg QD | 0.233 | 1.475 |
| 200 mg QD | 0.361 | 2.845 |

Applied to existing cohorts 248–251, with pk_day "C2D1
(multiple-dose, repeat-dose)". Also **SET the existing 10 mg QD row's
AUC to the Table 20 value 0.277** (276.6 h.ng/mL; cohort 247).

**The 10 mg AUC discrepancy (0.23 vs 0.277).** The DB's 0.23 came from
§6.2.2.1 (p.112), where the timing of the measurement is not stated.
Table 20 is the repeat-dose (C2D1) value, so it supersedes 0.23 for
the per-dose PK series: the correction replaces the value rather than
adding a second 10 mg row. The discrepancy is small (0.047 ug.h/mL)
and does not change any classification — the 10 mg level's response
cell is n=3 and is excluded from the response-change component under
the frozen n<5 rule either way.

**Adjudicated single-dose 50 mg row untouched.** The validation's
50 mg single-dose insert (fasted 0.0754/2.81) stays as a separate row.
At the 50 mg level the analysis now has two PK rows (single-dose and
C2D1); the C2D1 value wins on value for both the daily AUC (3.79 vs
2.81) and Cmax (0.206 vs 0.0754). Implementation note: the pk_day
string "C2D1 (multiple-dose, repeat-dose)" does not match the
script's steady-state patterns (no "steady state" or "cycle N" text),
so the preference is by value rather than by the D8 steady-state
rule; the outcome is the same (the repeat-dose value is used), and
the 50 mg level no longer carries the "single-dose PK only" flag or
the "AUC interval not parseable: '0-t'" flag in the per-program
record.

**Result.** Vorasidenib gains PK levels 3 → 6; exposure fold across
the range 17.32 → **14.38** (daily AUC 0.66 → 9.56). Shape stays
**unclear** (exposure fold ≥2 and response range 28.6pp — neither
flat nor mixed; the RP2D is itself the lowest evaluable dose, so
rising is N/A; no evaluable response level below the RP2D, so not
inverted). Justification stays indeterminate (a) under both readings:
literal via the DLT-window gate; I3 via D4 (100 mg QD 28.6% vs RP2D
0.0%, +28.6pp, DLT data absent at 100 mg). The small-cells
sensitivity is unchanged (vorasidenib still flips unclear → inverted
when the n=1 cell at 25 mg, 100.0%, is counted).

## 4. Timing wording — corrected (no DB change)

The blanket statement "the per-cohort evidence itself is not dated",
which appears in ~5 places in the manuscript, is overstated: some
programs do carry dated efficacy cutoffs. The corrected wording to use
in the manuscript revision is:

> "The reviews do not consistently date the per-cohort evidence —
> efficacy results carry cutoff dates in some programs (e.g.,
> mobocertinib June 2019; vorasidenib 17 October 2022) but per-dose
> pharmacokinetics generally do not — and the dose-lock date is stated
> in only 4 of 25 reviews. We therefore could not consistently
> establish which results were available when the registrational dose
> was chosen, and the milestone-only sensitivity remains not
> computable."

Note: the generated output files retain the script's stock phrasing
("the per-cohort evidence itself is not dated in the reviews") in the
§1 D11 row and §7 — the script text was not changed for this, because
the wording correction belongs to the manuscript revision that follows
separately. The milestone-only sensitivity remains not computable in
both runs; nothing in the corrections dates the per-dose PK.

## 5. Numbers that changed vs the validated output

Outputs: `analysis/output-gpt-corrections.md` (literal primary) and
`analysis/output-gpt-corrections-i3.md` (I3 as primary). Both were
re-derived from the same code; the counts below are confirmed in both
files (shape and completeness are mode-independent; the I3 file's §4.9
reports the literal counts as its sensitivity and vice versa).

### 5.1 Headline numbers that MOVE

| Endpoint | Validated | After GPT corrections |
|---|---|---|
| I3 sensitivity — justified | 3 (12.0%, CI 2.5–31.2) | **4 (16.0%, CI 4.5–36.1)** — talquetamab joins avapritinib, mobocertinib, zanubrutinib |
| I3 sensitivity — indeterminate | 21 (84.0%, CI 63.9–95.5) | **20 (80.0%, CI 59.3–93.2)** |
| I3 determinate set | 4 programs | **5 programs** |
| Shape — mixed | 4 (16.0%, CI 4.5–36.1) | **5 (20.0%, CI 6.8–40.7)** — talquetamab joins asciminib, mobocertinib, sotorasib, zanubrutinib |
| Shape — not evaluable | 19 (76.0%, CI 54.9–90.6) | **18 (72.0%, CI 50.6–87.9)** |
| Classifiable programs | 6 | **7** |
| Per-dose PK ≥2 levels (Table 5) | 11 (44.0%, CI 24.4–65.1) | **13 (52.0%, CI 31.3–72.2)** — talquetamab and selpercatinib join |
| Both PK and response ≥2 levels | 6 (24.0%, CI 9.4–45.1) | **7 (28.0%, CI 12.1–49.4)** — talquetamab joins |
| Binding constraint (≤1 PK level among not-evaluable) | 14 of 19 | **12 of 18** |
| Biologics with assessable exposure-response | 0 of 8 | **1 of 8 (talquetamab)** — first classifiable biologic; first determinate biologic under I3 |
| Secondary RP2D rows (§5) | talquetamab Q2W not evaluable | **talquetamab Q2W inverted** — indeterminate (a) literal; **not justified** under I3 |
| Justification agreement with stored labels (I3 run) | 21/25 (84.0%) | **20/25 (80.0%)** — talquetamab now justified vs stored "not assessable" |

### 5.2 Headline numbers that DO NOT MOVE

| Endpoint | Value (unchanged) |
|---|---|
| **Primary endpoint (literal)** | **justified 0, not justified 1 (sotorasib), indeterminate 24/25 (96.0%, CI 79.6–99.9)** |
| I3 — not justified | 1 (sotorasib) |
| FDA verdict (D14 four-way) | dose-comparison requirement 3, explicit optimization concern 6, explicit endorsement 16, no documented concern 0; headline (1+2) **9/25 (36.0%, CI 18.0–57.5)** |
| MTD | identified 5, not reached 14, not stated 6 |
| RP2D is highest dose tested | 5/24 (20.8%) |
| Replication | 8 pairs, median **−3.7pp** (range −21.9 to +9.3); 5 of 8 differ by >5pp |
| Per-dose response ≥2 levels | 12 (48.0%) |
| DLT window stated | 2/25 (8.0%) — asciminib, sotorasib only |
| Per-dose DLT counts complete | 3/25 (12.0%) |
| Dose-lock recorded / dated | 6/25 (24.0%) / 4/25 |
| Decision milestone identifiable | 2/25 (8.0%) |
| Shape agreement with stored labels | 13/25 (52.0%) — talquetamab disagreed in both runs (stored "rising"; re-derived not evaluable → "unclear" before, mixed now) |
| Justification agreement (literal run) | 24/25 (96.0%) |
| RP2D-is-highest agreement | 23/24 (95.8%) |
| D9 sensitivity (expansion rows excluded) | null — no program's shape changes |
| <3-dose-levels sensitivity | null |
| Small-cells sensitivity | vorasidenib only (unclear → inverted when the n=1 cell is counted) |

The paper's primary result is unchanged: the record still does not
contain the per-dose evidence needed to audit the dose in 24 of 25
programs. What moves is the sensitivity and the completeness picture:
one more program is classifiable, one more is determinate under the
narrower I3 reading, and the per-dose PK evidence base is 13/25
rather than 11/25.

### 5.3 Per-program records (the three corrected programs)

**Talquetamab** (biologic; 7 D7 levels): PK levels 0 → **2**;
evaluable response levels 3 (unchanged); shape not evaluable →
**mixed** (PK metric Cmax; exposure fold 1.16; response range
22.5pp; RP2D 0.4 mg/kg QW response 72.5% pooled n=164; best below
50.0% at 0.135 mg/kg QW; best above 58.0% at 0.8 mg/kg Q2W).
Justification: indeterminate (a) literal; **justified under I3**
(clause (i)). Secondary Q2W row: inverted; indeterminate (a)
literal; not justified under I3.

**Selpercatinib** (small molecule; 9 D7 levels): PK levels 0 →
**9**; evaluable response levels 0 (unchanged); shape **not
evaluable** (unchanged); justification indeterminate (a)
(unchanged).

**Vorasidenib** (small molecule; 6 D7 levels): PK levels 3 →
**6**; evaluable response levels 3 (unchanged); shape **unclear**
(unchanged); exposure fold 17.32 → **14.38**; justification
indeterminate (a) under both readings (unchanged).

## 6. Script changes (audit trail)

`analysis/analyze.py` was edited to implement the corrections; the
frozen rules (§6), thresholds, and §12 decisions are untouched.

1. **GPT block in `apply_adjudicated_overrides()`** — applies the
   three corrections to the temp copy only, in the same pattern as
   the validation block (CSV documents the values; the code
   implements them). Detection is by the `"[GPT CORRECTION]"`
   marker in the combined CSV, so a plain validation re-run is
   unaffected. Every GPT change is logged in the output's §13 with
   the "GPT correction" prefix (3 log lines).
2. **Combined CSV** `validation/adjudicated-values-gpt-corrections.csv`
   — the validation CSV with only the three programs' `per_dose_pk`
   and `adjudication_notes` changed; all validation values intact.
3. **Output header / §13 method paragraph** now name the CSV actually
   passed (`--adjudicated-csv`), instead of hardcoding
   `validation/adjudicated-values.csv`. A dynamic "Numbers changed by
   the GPT corrections" paragraph was added to §13, comparing the
   computed counts against the validated baselines (literal 0/1/24,
   I3 3/1/21, shapes 0/0/0/4/2/19, completeness 2/11/3/12/6/2/6,
   verdicts 3/6/16/0, MTD 5/14/6, RP2D-highest 5/24, replication 8
   pairs median −3.7pp, shape agreement 13/25).
4. **§4.8 modality paragraph** — two hardcoded sentences became
   false because of the corrections and were made computed: "All 8
   biologics are indeterminate (a)" is now stated per reading (in
   the I3 run: 7 of 8 indeterminate, talquetamab determinate), and
   "no exposure-response can be assessed for any biologic" is now
   conditional (talquetamab's can be assessed). The I7 paragraph in
   §9 was likewise corrected: no *primary* program is inverted; the
   talquetamab secondary row is.
5. **Pre-existing inconsistency flagged, not changed.** §4.8 still
   says trastuzumab deruxtecan has "one PK level"; the Phase 1
   record has 0 PK levels for it (the 5.4 mg/kg Cmax/AUC row is not
   a Phase 1 escalation row). That sentence predates the GPT
   corrections and was left as-is in the script; it is a candidate
   fix for the manuscript revision, not part of this re-run.

## 7. Verification

- Original database unmodified: SHA-256
  `0d32913fb9280761f682dce1eadbab52fb42e98ccb35b7b98af8f8393b7fc2d3`
  before and after (263 rows). `analysis/output.md`,
  `analysis/output-i3-sensitivity.md`, and
  `validation/adjudicated-values.csv` are byte-identical to before.
- Both re-runs applied 25 override log lines (22 validation +
  3 GPT) and analysed 273 cohort rows.
- Both runs reproduce identical shape/completeness/verdict/MTD/
  replication counts; the literal run gives 0/1/24 with I3 4/1/20,
  and the I3 run gives 4/1/20 with literal 0/1/24 — the two readings
  cross-check each other.
- The Table 14 sensitivity was computed through the real analysis
  functions (`build_levels` + `shape_and_justification`) on a temp
  copy, not by hand: adjudicated overrides applied, then talquetamab
  response values replaced with Table 14 on rows 109–116, both modes
  re-run. Result: I3 justified → indeterminate (a); literal
  unchanged.
- Hand-checks that match the script output: talquetamab Cmax fold
  3.41/2.94 = 1.16; vorasidenib daily-AUC fold 9.56/0.66 = 14.38;
  selpercatinib 9 PK levels with 0 evaluable response levels.
