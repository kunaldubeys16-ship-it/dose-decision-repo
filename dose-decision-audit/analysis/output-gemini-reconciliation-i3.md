# FINAL ANALYSIS — Dose-decision audit

**25 programs, 283 cohort rows. 30 November 2026.**

Database: `fda-reviews/fda_case_studies.sqlite` (read through a temporary copy; the database was not modified).
Integrity check: `ok`. Programs: 25. Cohort rows: 283.
Cohort rows by type: expansion: 6; phase1_escalation: 251; phase2: 22; phase3: 3; pooled: 1.

This report is the final analysis. It replaces the pipeline test (`analysis/test-output-pipeline.md`, preserved untouched as the pipeline record). Every number here is re-derived from the raw per-dose values by `analysis/analyze.py`, using only the frozen rules (§6) as amended by the pre-analysis decisions §12 (D1–D13, recorded 30 November 2026 before this analysis was run) and the post-analysis adjudication §13 (30 November 2026). Stored first-pass labels are a comparison only (D3).

**Adjudicated re-run (§14/§15, 30 November 2026).** This run applies `dose-decision-audit/validation/adjudicated-values-gemini-reconciliation.csv` as the source of truth for the adjudicated fields (dual independent extraction, agreement 175/225 = 77.8%, all 50 disagreements adjudicated against the review text). The overrides are applied to the temp copy only — the original database was not modified — and every override is listed in §13. The D14 four-way FDA verdict replaces the D6 buckets for reporting. This run also applies the three GPT-verified corrections of 30 November 2026 (talquetamab, selpercatinib, vorasidenib); see §13 and `validation/gpt-corrections-report.md`. This run also applies the Gemini reconciliation of 30 November 2026 (design doc §19): the talquetamab GPT correction is withdrawn (PopPK-simulated values), the mobocertinib 120 mg value is voided (no N, no observed label), the adagrasib 400 mg response is the confirmed ORR, and the tarlatamab Table 63/14 values are added; see §13 and `validation/gemini-reconciliation-report.md`.

**Reading applied (I3 sensitivity run).** This run applies the narrower I3 reading as primary (per `--i3-sensitivity`): a missing DLT window alone does not force indeterminate (a). The literal §6 reading (§13) is the primary endpoint; its counts are reported as a sensitivity in §4.9, computed by the same code.

## 1. §12 implementation status

| Decision | Implemented | Note |
|---|---|---|
| D1 shape anchors (flat = full range; rising = lowest→RP2D; rising N/A if RP2D is the lowest evaluable dose) | Yes | `rp2d_is_lowest` computed per program; rising is not tested when it holds. |
| D2 mixed shape label; justification judged on the activity component; reason (c) retired | Yes | Mixed is a shape label; indeterminate keeps (a) and (b) only. Interpretation I2 (see §7) governs how 'the rising justification applies' is read. |
| D3 frozen definition governs; stored labels are a comparison only; agreement rates reported | Yes | Agreement reported in §6. |
| D4 RP2D below the most efficacious dose, using D5 tolerability thresholds | Yes | Fired for 2 programs (asciminib, vorasidenib); both indeterminate (a) because tolerability data are absent at the comparator dose. |
| D5 acceptable tolerability and materially-worse thresholds | PARTIAL | Only the DLT leg is testable. **No Grade ≥3 TEAE rate or dose-reduction/interruption rate is stored per dose level anywhere in the database**, so those two legs cannot be tested. A 'materially worse' call therefore rests on DLTs present at the comparator dose. Where DLT data are absent at the comparator dose the comparison is reported as indeterminate (a), not as 'not worse'. |
| D6 fifth FDA verdict bucket with priority order | Replaced by D14 | D6 is retained in the code as a fallback; for reporting the D14 four-way classification (§14) replaces it — the D6 'aligned' bucket conflated explicit endorsement with silence on the dose. |
| D14 four-way FDA verdict (dose-comparison requirement / explicit optimization concern / explicit endorsement / no documented concern), priority 1 > 2 > 3 | Yes | All 25 programs mapped; 0 unmapped; category 4 is empty. Agreement with the independent extraction on the D14 category: 20/25 (see §13). |
| D7 dose ordering by total daily dose; flag when regimen missing | Yes | Frequency parsed from dose_regimen; unparseable rows flagged per program (see §8). |
| D8 steady-state PK preferred; flag single-dose-only | Yes | Steady-state rows preferred per level; single-dose-only levels flagged. AUC normalised to a daily basis from auc_interval (I5). |
| D9 expansion/backfill rows in the tested range; shape with and without as a sensitivity | Yes | Sensitivity in §4: no program's shape changed when expansion rows were excluded. |
| D10 primary/intended population; flag mixed-population programs | Yes | Applied for asciminib (T315I rows excluded from the primary analysis). Other mixed-population levels are pooled (n-weighted) and flagged in §8. |
| D11 modality and dose-lock point; milestone-only sensitivity not computable if dose-lock dates absent | Yes | Dose-lock point is now recorded for 6 of 25 programs (4 dated, 2 point-only); the milestone-only sensitivity is STILL NOT COMPUTABLE, because the per-cohort evidence itself is not dated in the reviews — knowing the lock date does not let the test be re-run (see §7). |
| D12 replication confounders where present; otherwise unadjusted and flagged | Yes | Confounders are populated for 8 programs; of the 8 replication pairs, epcoritamab and zanubrutinib have confounders recorded — the other 6 are reported unadjusted and flagged. |
| D13 primary RP2D; step-up titration doses are not separate levels | Yes | Step-up rows mapped to their target dose (glofitamab, elranatamab). Four secondary RP2D rows analysed separately (see §5). |

**Decisions not fully implementable:** D5 (Grade ≥3 TEAE and dose-reduction/interruption legs — no data source in the database); D11's milestone-only sensitivity (the dose-lock point is now recorded for 6 programs and dated for 4, but the per-cohort evidence itself is not dated, so the test cannot be re-run). No substitute rule was invented for either; both are reported as limitations.

## 2. Primary endpoint — three-way RP2D classification

| Classification | n | % (95% CI, Clopper–Pearson) | Programs |
|---|---|---|---|
| Justified | 2 | 8.0% (95% CI 1.0–26.0) | avapritinib, zanubrutinib |
| Not justified | 2 | 8.0% (95% CI 1.0–26.0) | sotorasib, tarlatamab |
| Indeterminate | 21 | 84.0% (95% CI 63.9–95.5) | 21 programs (see below) |
| &nbsp;&nbsp;(a) evidence absent from the review | 21 | 84.0% (95% CI 63.9–95.5) | adagrasib, amivantamab, asciminib, belzutifan, dostarlimab, elranatamab, epcoritamab, glofitamab, inavolisib, mobocertinib, pemigatinib, pirtobrutinib, pralsetinib, repotrectinib, revumenib, ripretinib, selpercatinib, talquetamab, trastuzumab_deruxtecan, vorasidenib, zenocutuzumab |
| &nbsp;&nbsp;(b) evidence too sparse to classify | 0 | 0.0% (95% CI 0.0–13.7) | — |
| Total | 25 | 100.0% | |

**Reading.** The pre-specified hypothesis was that the RP2D is frequently *not justified* (H1). It is not supported as framed: only 2 of 25 programs (8.0% (95% CI 1.0–26.0)) are classified not justified, and only 4 of 25 (16.0% (95% CI 4.5–36.1)) yield a determinate classification at all. The dominant finding is indeterminate — 21 of 25 (84.0% (95% CI 63.9–95.5)) — and every one of those is reason (a), evidence absent from the review, not (b). The record does not contain the per-dose evidence needed to judge the dose in most programs. That is the paper's primary result (Discussion scenario C).

**Determinate programs (4):**
- **avapritinib** — justified. Clause (i): RP2D is the lowest dose achieving maximal activity (87.5% max, within 10pp) and maximal exposure.
- **sotorasib** — not justified. Evidence present and dose not supported: shape mixed (exposure fold 1.33, response range 25.0pp); the RP2D is neither the lowest dose achieving maximal activity nor supported by a rising exposure-response.
- **tarlatamab** — not justified. Inverted: 3 mg (3/day) responded 44.4% vs RP2D 33.3% (+11.1pp above the RP2D). The RP2D sits above the most efficacious dose; §12 gives no tolerability escape for this direction.
- **zanubrutinib** — justified. Clause (i): RP2D is the lowest dose achieving maximal activity (85.7% max, within 10pp) and maximal exposure.

## 3. Shape classification (frozen §6 rules + D1, D2)

| Shape | n | % (95% CI) | Programs |
|---|---|---|---|
| flat | 0 | 0.0% (95% CI 0.0–13.7) | — |
| rising | 0 | 0.0% (95% CI 0.0–13.7) | — |
| inverted | 1 | 4.0% (95% CI 0.1–20.4) | tarlatamab |
| mixed | 3 | 12.0% (95% CI 2.5–31.2) | asciminib, sotorasib, zanubrutinib |
| unclear | 2 | 8.0% (95% CI 1.0–26.0) | avapritinib, vorasidenib |
| not evaluable | 19 | 76.0% (95% CI 54.9–90.6) | adagrasib, amivantamab, belzutifan, dostarlimab, elranatamab, epcoritamab, glofitamab, inavolisib, mobocertinib, pemigatinib, pirtobrutinib, pralsetinib, repotrectinib, revumenib, ripretinib, selpercatinib, talquetamab, trastuzumab_deruxtecan, zenocutuzumab |

**Sensitivity — response cells with n<5 included** (the frozen rule excludes them from the response-change component only):

| Shape | n (small cells included) | Change vs primary |
|---|---|---|
| flat | 0 |  |
| rising | 0 |  |
| inverted | 2 | ← vorasidenib |
| mixed | 3 |  |
| unclear | 1 |  |
| not evaluable | 19 |  |

Only one program changes: **vorasidenib** moves unclear → inverted when the n=1 cell at 25 mg (100.0% ORR) is counted. That single-patient cell is exactly why the frozen n<5 rule exists; the primary classification is unchanged.

**The 6 classifiable programs in detail:**

- **asciminib** — shape mixed; justification indeterminate ((a)). PK metric auc; exposure fold across range 1.44; response range 12.6pp. Lowest evaluable dose 40 mg BID (80/day); RP2D level 40 mg BID (80/day) (response 16.0%). Rising lowest→RP2D: exposure 1.00-fold, response 0.0pp. Best below RP2D n/a% (none); best above RP2D 28.6% (80 mg QD (80/day)). D4 fired: 80 mg QD (80/day) responded 28.6% vs RP2D 16.0% (+12.6pp) but tolerability data are absent at that dose (DLT: DLT data absent at this level); the Grade>=3 and dose-reduction legs of D5 are not in the database, so the comparison cannot be made.
- **avapritinib** — shape unclear; justification justified. PK metric auc; exposure fold across range 14.16; response range 14.8pp. Lowest evaluable dose 300 mg (300/day); RP2D level 300 mg (300/day) (response 87.5%). Rising lowest→RP2D: exposure 1.00-fold, response 0.0pp. Best below RP2D n/a% (none); best above RP2D 72.7% (400 mg (400/day)). Clause (i): RP2D is the lowest dose achieving maximal activity (87.5% max, within 10pp) and maximal exposure.
- **sotorasib** — shape mixed; justification not justified. PK metric auc; exposure fold across range 1.33; response range 25.0pp. Lowest evaluable dose 360 mg (360/day); RP2D level 960 mg (960/day) (response 47.1%). Rising lowest→RP2D: exposure 0.83-fold, response 22.1pp. Best below RP2D 50.0% (720 mg (720/day)); best above RP2D n/a% (none). Evidence present and dose not supported: shape mixed (exposure fold 1.33, response range 25.0pp); the RP2D is neither the lowest dose achieving maximal activity nor supported by a rising exposure-response.
- **tarlatamab** — shape inverted; justification not justified. PK metric auc; exposure fold across range 317.98; response range 33.3pp. Lowest evaluable dose 0.3 mg (0.3/day); RP2D level 10 mg (10/day) (response 33.3%). Rising lowest→RP2D: exposure 27.19-fold, response 22.2pp. Best below RP2D 44.4% (3 mg (3/day)); best above RP2D 19.7% (100 mg (100/day)). Inverted: 3 mg (3/day) responded 44.4% vs RP2D 33.3% (+11.1pp above the RP2D). The RP2D sits above the most efficacious dose; §12 gives no tolerability escape for this direction.
- **vorasidenib** — shape unclear; justification indeterminate ((a)). PK metric auc; exposure fold across range 14.38; response range 28.6pp. Lowest evaluable dose 50 mg QD (50/day); RP2D level 50 mg QD (50/day) (response 0.0%). Rising lowest→RP2D: exposure 1.00-fold, response 0.0pp. Best below RP2D n/a% (none); best above RP2D 28.6% (100 mg QD (100/day)). D4 fired: 100 mg QD (100/day) responded 28.6% vs RP2D 0.0% (+28.6pp) but tolerability data are absent at that dose (DLT: DLT data absent at this level); the Grade>=3 and dose-reduction legs of D5 are not in the database, so the comparison cannot be made.
- **zanubrutinib** — shape mixed; justification justified. PK metric cmax; exposure fold across range 7.70; response range 2.4pp. Lowest evaluable dose 160 mg BID (320/day); RP2D level 160 mg BID (320/day) (response 85.7%). Rising lowest→RP2D: exposure 1.00-fold, response 0.0pp. Best below RP2D n/a% (none); best above RP2D 83.3% (320 mg QD (320/day)). Clause (i): RP2D is the lowest dose achieving maximal activity (85.7% max, within 10pp) and maximal exposure.

**Why the other 19 are not evaluable:** all 19 have <2 dose levels with per-dose PK data, or <2 with per-dose response data (or both). Per program (PK levels / evaluable response levels): adagrasib (0 / 0); amivantamab (0 / 1); belzutifan (2 / 0); dostarlimab (2 / 1); elranatamab (0 / 0); epcoritamab (0 / 6); glofitamab (0 / 9); inavolisib (0 / 1); mobocertinib (0 / 2); pemigatinib (4 / 0); pirtobrutinib (0 / 1); pralsetinib (0 / 0); repotrectinib (2 / 0); revumenib (2 / 0); ripretinib (0 / 1); selpercatinib (9 / 0); talquetamab (0 / 3); trastuzumab_deruxtecan (0 / 3); zenocutuzumab (0 / 1). The binding constraint is per-dose PK: 13 of the 19 have ≤1 PK level. No program has ≥2 per-dose levels of both kinds but <2 evaluable response levels, so reason (b) is empty — the problem is absence of data, not sparseness.

## 4. Secondary endpoints and sensitivities

### 4.1 RP2D is the highest dose tested (D7, I8)

**5 of 24** (20.8% (95% CI 7.1–42.2)) — adagrasib, elranatamab, glofitamab, sotorasib, zanubrutinib. Dostarlimab is not determinable (regimen-switch RP2D) and is excluded from the denominator (n=24). Ties for the maximum total daily dose: adagrasib (600 mg BID and 1200 mg QD both 1200 mg/day) and zanubrutinib (160 mg BID and 320 mg QD both 320 mg/day). Elranatamab is 'yes' within the mg unit group (76 mg highest of 44/76 mg; the µg/kg escalation is a separate unit group).

### 4.2 MTD reached (stored field)

MTD identified in **5 of 25** (20.0% (95% CI 6.8–40.7)) — avapritinib, glofitamab, inavolisib, mobocertinib, pralsetinib. Not reached: 14; not stated: 6.

### 4.3 FDA verdict (D14, four-way classification, priority 1 > 2 > 3)

| Verdict category | n | % (95% CI) | Programs |
|---|---|---|---|
| Dose-comparison requirement | 3 | 12.0% (95% CI 2.5–31.2) | adagrasib, inavolisib, sotorasib |
| Explicit optimization concern | 6 | 24.0% (95% CI 9.4–45.1) | asciminib, pirtobrutinib, revumenib, trastuzumab_deruxtecan, vorasidenib, zenocutuzumab |
| Explicit endorsement | 16 | 64.0% (95% CI 42.5–82.0) | amivantamab, avapritinib, belzutifan, dostarlimab, elranatamab, epcoritamab, glofitamab, mobocertinib, pemigatinib, pralsetinib, repotrectinib, ripretinib, selpercatinib, talquetamab, tarlatamab, zanubrutinib |
| No documented concern | 0 | 0.0% (95% CI 0.0–13.7) | — |

**9 of 25** (36.0% (95% CI 18.0–57.5)) carry an FDA dose-comparison requirement or an explicit optimization concern (H2, categories 1+2): the 3 dose-comparison programs (adagrasib, inavolisib, sotorasib) plus 6 with an explicit concern and no requirement (asciminib, pirtobrutinib, trastuzumab deruxtecan, revumenib, vorasidenib, zenocutuzumab). The three programs that move from the D6 'aligned' bucket to D14-2 are revumenib, vorasidenib, and zenocutuzumab — the first extraction missed the concern language in each. Every review contains at least an endorsement or a concern: category 4 (no documented concern) is empty. Under a stricter reading of vorasidenib (only the words 'not optimized' / 'not determined' trigger category 2), the headline is 8/25 (32.0% (95% CI 14.9–53.5)) instead of 9/25.

**The 'not fully characterized' rule (adjudication §4).** Category 2's third trigger is 'the exposure–response basis for the dose is not characterized'. Three programs carry 'not fully characterized' exposure–response language and were adjudicated on a documentable distinction, not on the phrase alone. Dostarlimab is category 3: the FDA said the exposure–response relationships 'have not been fully characterized' but also that they 'did not suggest any necessary changes of the recommended therapeutic dose' and agreed the regimen is appropriate — the FDA closed the question itself. Vorasidenib is category 2: the exposure–response relationship 'has not been fully characterized' and efficacy exposure–response 'remains inconclusive' at the 40 mg QD dose, with no readable endorsement of the adult dose and a redacted FDA disagreement on dosing — the question is left open. Trastuzumab deruxtecan is category 2 on different language ('unclear whether lower doses may maintain efficacy'; 'minimal effective dose not determined'), not on the phrase.

**Agreement with the re-derived justification (determinate programs only):** avapritinib is justified (FDA verdict: Explicit endorsement); sotorasib is not justified (FDA verdict: Dose-comparison requirement) — dose-comparison PMR (240 mg vs 960 mg QD); tarlatamab is not justified (FDA verdict: Explicit endorsement); zanubrutinib is justified (FDA verdict: Explicit endorsement).

### 4.4 Evidence completeness (Table 5)

| Field | Present | % (95% CI) | Missing |
|---|---|---|---|
| DLT window stated (dlt_window_days) | 2 | 8.0% (95% CI 1.0–26.0) | 23 |
| Per-dose PK table (≥2 dose levels with PK) | 12 | 48.0% (95% CI 27.8–68.7) | 13 |
| Per-dose DLT counts (all Phase 1 rows) | 3 | 12.0% (95% CI 2.5–31.2) | 22 |
| Per-dose response (≥2 dose levels) | 12 | 48.0% (95% CI 27.8–68.7) | 13 |
| Both per-dose PK and per-dose response at ≥2 dose levels | 6 | 24.0% (95% CI 9.4–45.1) | 19 |
| Decision milestone identifiable (decision_milestone_dose) | 2 | 8.0% (95% CI 1.0–26.0) | 23 |
| Dose-lock point recorded (dose_lock_point ≠ 'not stated') | 6 | 24.0% (95% CI 9.4–45.1) | 19 |

Per-dose DLT counts are present for *some* Phase 1 rows in 9 of 25 programs, but complete (every Phase 1 row) in only 3 (amivantamab, epcoritamab, pirtobrutinib). The decision milestone is identifiable in only 2 programs (asciminib 40 mg BID, sotorasib 180 mg).
Dose-lock point is recorded for 6 of 25 programs and dated for 4 (amivantamab, elranatamab, pirtobrutinib, tarlatamab); 2 more state the point without a date (pralsetinib, selpercatinib). The milestone-only sensitivity is STILL not computable: the per-cohort evidence itself is not dated in the reviews, so knowing the lock date does not let the test be re-run (see §7).

**Level-counting rule (§13).** 'Per-dose response ≥2 levels' counts programs with ≥2 dose levels carrying a response rate with a stated denominator — including revumenib's Table 62 relative levels (L-2/L-1/RP2D/L+1/L+2), which are real dose levels even though their absolute doses are not mapped. 'Both PK and response ≥2' uses the shape-evaluability rule's independent level counts (≥2 PK levels AND ≥2 evaluable response levels): revumenib does not count, because its Table 62 response levels cannot be placed on the dose axis alongside its PK levels (RP2D variants under different CYP3A4-inhibitor conditions). Caveat: vorasidenib's PK and response levels overlap at three levels (50, 100, and 200 mg) — the rule counts levels independently, as the frozen evaluability rule does, which is why vorasidenib is classifiable for shape.

### 4.5 Paired replication — Phase 1 vs registrational response at the RP2D (D12)

| Program | Phase 1 response at RP2D (n) | Registrational response (n) | Difference (pp) | Confounders recorded |
|---|---|---|---|---|
| avapritinib | 87.5% (n=32) | 84.0% (n=43) | -3.5 | none in DB — unadjusted, flagged |
| epcoritamab | 67.0% (n=12) | 63.1% (n=157) | -3.9 | recorded — see note |
| mobocertinib | 50.0% (n=28) | 28.1% (n=114) | -21.9 | none in DB — unadjusted, flagged |
| pirtobrutinib | 58.4% (n=77) | 50.0% (n=120) | -8.4 | none in DB — unadjusted, flagged |
| sotorasib | 47.1% (n=34) | 37.4% (n=123) | -9.7 | none in DB — unadjusted, flagged |
| tarlatamab | 33.3% (n=24) | 41.4% (n=99) | +8.1 | none in DB — unadjusted, flagged |
| trastuzumab_deruxtecan | 51.0% (n=51) | 60.3% (n=184) | +9.3 | none in DB — unadjusted, flagged |
| zanubrutinib | 85.7% (n=14) | 83.7% (n=86) | -2.0 | recorded — see note |

**8 pairs.** Median difference **-3.7 pp** (range -21.9 to +9.3 pp). 5 of 8 pairs differ by more than 5 pp; only avapritinib (−3.5), epcoritamab (−3.9) and zanubrutinib (−2.0) are within 5 pp. The largest fall is mobocertinib: 50.0% (n=28) in Phase 1 at 160 mg vs 28.1% (n=114) in Phase 2 at the same dose; the drug was later withdrawn after its confirmatory trial failed.

**Confounders recorded (D12) for two pairs:**

- **Epcoritamab:** Phase 1 escalation population R/R B-NHL vs expansion R/R DLBCL; response assessed by the investigator (Lugano) in Phase 1 vs by an independent review committee in the registrational trial.
- **Zanubrutinib:** both the Phase 1 efficacy population and the registrational population are relapsed/refractory mantle cell lymphoma (the Phase 1 trial enrolled B-cell malignancies broadly); line of therapy is the same (at least one prior therapy); response-assessment method is not stated for either.
The other 6 pairs have no confounders recorded in the database and are reported unadjusted and flagged (D12).

**Not in the table:** amivantamab has no pair — the Phase 1 response at the RP2D (1050 mg) is reported as 34.1% with no denominator or numerator recorded, so it cannot be used as an evaluable response (the frozen rule requires n≥5); the two Phase 2 rows at 1050 mg both report 39.5% (n=81 and n=114). Ripretinib's registrational trial is Phase 3 (INVICTUS): Phase 1 150 mg 11.3% (n=142) vs Phase 3 150 mg 9.4% (n=85), difference −1.9 pp — reported separately because the implemented endpoint is the phase2 pair (I9). Inavolisib's Phase 3 row (58.4%, n=161) has no single Phase 1 comparator (three Phase 1 arms at 9 mg); vorasidenib's Phase 3 row (40 mg) has no ORR; trastuzumab deruxtecan's pooled row (5.4 mg/kg, 58.3%, n=235) is a pooled Phase 1/2 figure, not a registrational comparator.

### 4.6 Sensitivity — shape with and without expansion rows (D9)

**No program's shape changed** when expansion rows were excluded. The only expansion rows are: asciminib 200 mg BID (T315I — already excluded from the primary analysis), dostarlimab 500 mg / 500 mg (RTD) / 1000 mg, and zenocutuzumab 400 mg Q1W / 750 mg Q3W (no response or PK). The D9 sensitivity is therefore null.

### 4.7 Sensitivity — excluding programs with <3 dose levels

No program has fewer than 3 dose levels by the D7 ordering, so this sensitivity is null: excluding nothing leaves justified 2, not justified 2, indeterminate 21. The primary conclusion is unchanged.

### 4.8 Subgroup — three-way classification by modality (D11)

| Modality | n | Justified | Not justified | Indeterminate |
|---|---|---|---|---|
| antibody-drug conjugate | 1 | 0 | 0 | 1 |
| biologic | 8 | 0 | 1 | 7 |
| small molecule | 16 | 2 | 1 | 13 |

Determinate classifications: 4 (avapritinib, sotorasib, tarlatamab, zanubrutinib), all in biologic / small molecule. 7 of the 8 biologics are indeterminate (a); tarlatamab is determinate under this reading. 6 of the 8 have ≤1 per-dose PK level; dostarlimab has 2 PK levels but only 1 evaluable response level. An exposure-response can be assessed for tarlatamab; for the other biologics it cannot. The single ADC (trastuzumab deruxtecan) is also indeterminate (a) — one PK level, so the shape cannot be classified; the RP2D (5.4 mg/kg) sits below the most efficacious dose (7.4 mg/kg, 81.0%), but the D4 comparison cannot be run without a classifiable shape.

### 4.9 Sensitivity — literal reading of the §6 indeterminate definition (I3)

This run applies the narrower I3 reading as primary (per `--i3-sensitivity`): a missing DLT window alone does not force indeterminate (a). The literal §6 reading (§13) is the primary endpoint; applied literally, a missing DLT window alone forces indeterminate (a), which would flip 3 programs — avapritinib, tarlatamab, zanubrutinib — to indeterminate. The literal counts are: justified 0 (0.0% (95% CI 0.0–13.7)), not justified 1 (4.0% (95% CI 0.1–20.4)), indeterminate 24 (96.0% (95% CI 79.6–99.9); 24 reason (a), 0 reason (b)).

## 5. Secondary RP2D rows (D13)

| Program | Secondary RP2D | Shape | Justification | Basis |
|---|---|---|---|---|
| amivantamab | >=80 kg | not evaluable | indeterminate ((a)) | Not evaluable: 1 evaluable response levels, 0 PK levels (needs >=2 of each). |
| asciminib | T315I population | rising | justified | Clause (i): RP2D is the lowest dose achieving maximal activity (42.2% max, within 10pp) and maximal exposure. |
| revumenib | with strong CYP3A4 inhibitor | not evaluable | indeterminate ((a)) | Not evaluable: 0 evaluable response levels, 2 PK levels (needs >=2 of each). |
| talquetamab | Q2W schedule | not evaluable | indeterminate ((a)) | Not evaluable: 3 evaluable response levels, 0 PK levels (needs >=2 of each). |

Three of the four secondary rows are indeterminate (a). The exception is **asciminib 200 mg BID (T315I): shape rising, justified** — the RP2D is the lowest dose achieving maximal activity (42.2% maximum response; the next-best dose, 80 mg QD at 28.6%, falls below the 32.2% threshold) and maximal exposure (daily AUC 75.1 at 200 mg BID vs 10.5 at 40 mg BID, a 7.14-fold rise). Caveat: the T315I comparison mixes populations — the only T315I response in the database is at 200 mg BID (42.2%, n=45); the lower-dose responses (40 mg BID 16.0%, 80 mg QD 28.6%) are from non-T315I patients, because no T315I response is recorded at any other dose. The classification is therefore conditional on that cross-population comparison. Amivantamab 1400 mg (≥80 kg), revumenib 163 mg (with CYP3A4 inhibitor) and talquetamab 0.8 mg/kg Q2W are not evaluable (no per-dose PK, and no evaluable response for revumenib).

## 6. Agreement with stored first-pass labels (D3)

| Comparison | Agreement | Detail |
|---|---|---|
| Shape (re-derived vs stored dose_response_shape) | 14/25 (56.0%) | 'Not evaluable' is mapped to 'unclear' (both mean the dose could not be classified). All 3 re-derived 'mixed' shapes (asciminib, sotorasib, zanubrutinib) disagree with the stored labels (asciminib: rising, sotorasib: flat, zanubrutinib: unclear): the first-pass labels were assigned before the mixed label existed. |
| Justification (re-derived vs stored rp2d_justified_by_milestone_data) | 21/25 (84.0%) | Agreements are dominated by 'both indeterminate' (20 of 21). Disagreements: asciminib is indeterminate on re-derivation where the stored label is 'yes'; avapritinib is justified on re-derivation where the stored label is 'not assessable'; tarlatamab is not justified on re-derivation where the stored label is 'not assessable'; zanubrutinib is justified on re-derivation where the stored label is 'not assessable'. |
| RP2D-is-highest (re-derived vs stored rp2d_is_highest_dose_tested) | 23/24 (95.8%) | Dostarlimab excluded (not determinable). The single disagreement is adagrasib: the stored label compares dose_mg (600 < 1200), while the D7 rule compares total daily dose (600 mg BID = 1200 mg/day, tied with 1200 mg QD for the maximum). |

## 7. Milestone-only sensitivity — NOT COMPUTABLE (D11)

The design doc's primary endpoint is the justification assessed 'at the decision milestone' with an earliest-milestone sensitivity. The dose-lock point is now recorded for 6 of 25 programs and dated for 4 (amivantamab 11 Feb 2019, elranatamab 22 Jul 2022, pirtobrutinib 07 May 2020, tarlatamab 09 Nov 2022) — but the milestone-only sensitivity is STILL not computable, for a different reason than before: the per-cohort evidence itself is not dated in the reviews. Knowing when the RP2D was locked does not tell us which per-dose values existed at that date, so the justification test cannot be re-run using only the evidence available at the earliest decision milestone. It is therefore reported as not computable, never estimated — this is a limitation of the record, not of the analysis. The classifications in §2 use all Phase 1 evidence in the review (including expansion/backfill cohorts), per the revised design.

## 8. Per-program record

| Program | Modality | D7 levels | PK levels | Evaluable response levels | Shape | Justification | Flags / notes |
|---|---|---|---|---|---|---|---|
| adagrasib | small molecule | 6 | 0 | 0 | not evaluable | indeterminate ((a)) | Not evaluable: 0 evaluable response levels, 0 PK levels (needs >=2 of each).; RP2D-highest: tied for the highest total daily dose |
| amivantamab | biologic | 6 | 0 | 1 | not evaluable | indeterminate ((a)) | row 6: regimen missing — dose_mg used as-is (D7); row 7: regimen missing — dose_mg used as-is (D7); row 8: regimen missing — dose_mg used as-is (D7); row 9: regimen missing — dose_mg used as-is (D7); row 10: regimen missing — dose_mg used as-is (D7); row 11: regimen missing — dose_mg used as-is (D7); row 12: regimen missing — dose_mg used as-is (D7); row 13: regimen missing — dose_mg used as-is (D7); 1050 mg (1050/day): response value(s) present but n not stated and not used: 34.1% (n not stated, 1050_RP2D); 1400 mg (1400/day): multiple cohorts pooled at this level: 42.3% (n=26); 47.6% (n=21); Not evaluable: 1 evaluable response levels, 0 PK levels (needs >=2 of each). |
| asciminib | small molecule | 10 | 2 | 2 | mixed | indeterminate ((a)) | row 33: T315I row excluded from the primary (non-T315I) analysis (D10); row 34: T315I row excluded from the primary (non-T315I) analysis (D10); row 35: T315I row excluded from the primary (non-T315I) analysis (D10); row 36: T315I row excluded from the primary (non-T315I) analysis (D10); row 37: T315I row excluded from the primary (non-T315I) analysis (D10); row 38: T315I row excluded from the primary (non-T315I) analysis (D10); row 39: T315I row excluded from the primary (non-T315I) analysis (D10); row 40: T315I row excluded from the primary (non-T315I) analysis (D10); row 41: T315I row excluded from the primary (non-T315I) analysis (D10); mixed shape (D2): exposure and response disagree |
| avapritinib | small molecule | 7 | 7 | 2 | unclear | justified | row 184: regimen missing — dose_mg used as-is (D7); row 185: regimen missing — dose_mg used as-is (D7); row 186: regimen missing — dose_mg used as-is (D7); row 187: regimen missing — dose_mg used as-is (D7); row 188: regimen missing — dose_mg used as-is (D7); row 189: regimen missing — dose_mg used as-is (D7); row 190: regimen missing — dose_mg used as-is (D7); unclear: pattern fits no label |
| belzutifan | small molecule | 7 | 2 | 0 | not evaluable | indeterminate ((a)) | row 63: regimen missing — dose_mg used as-is (D7); row 64: regimen missing — dose_mg used as-is (D7); row 65: regimen missing — dose_mg used as-is (D7); row 66: regimen missing — dose_mg used as-is (D7); row 67: regimen missing — dose_mg used as-is (D7); row 68: regimen missing — dose_mg used as-is (D7); Not evaluable: 0 evaluable response levels, 2 PK levels (needs >=2 of each).; RP2D-highest: tied for the highest total daily dose |
| dostarlimab | biologic | 6 | 2 | 1 | not evaluable | indeterminate ((a)) | row 192: regimen missing — dose_mg used as-is (D7); row 193: regimen missing — dose_mg used as-is (D7); row 194: regimen missing — dose_mg used as-is (D7); row 197: regimen missing — dose_mg used as-is (D7); 500 mg Q3W (23.8095/day): single-dose PK only (D8); 1000 mg Q6W (23.8095/day): single-dose PK only (D8); Not evaluable: 1 evaluable response levels, 2 PK levels (needs >=2 of each).; RP2D-highest: not determinable; RP2D-highest: RP2D is a regimen switch (500 mg Q3W -> 1000 mg Q6W) and the escalation is in mg/kg while the RP2D is in flat mg; no single ordering exists; RP2D is a regimen: 500 mg Q3W x4 then 1000 mg Q6W. |
| elranatamab | biologic | 14 | 0 | 0 | not evaluable | indeterminate ((a)) | row 91: regimen missing — dose_mg used as-is (D7); row 92: regimen missing — dose_mg used as-is (D7); row 93: regimen missing — dose_mg used as-is (D7); row 94: regimen missing — dose_mg used as-is (D7); row 95: regimen missing — dose_mg used as-is (D7); row 96: regimen missing — dose_mg used as-is (D7); row 97: regimen missing — dose_mg used as-is (D7); row 98: regimen missing — dose_mg used as-is (D7); row 99: regimen missing — dose_mg used as-is (D7); row 100: regimen missing — dose_mg used as-is (D7); row 101: regimen missing — dose_mg used as-is (D7); row 102: regimen missing — dose_mg used as-is (D7); row 103: regimen missing — dose_mg used as-is (D7); row 104: step-up dose 600 mapped to target 1000 ('600 (priming, 1000) µg/kg') — not a separate level (D13); row 104: regimen missing — dose_mg used as-is (D7); row 105: step-up dose 44 mapped to target 76 ('44 (priming, 76) mg') — not a separate level (D13); row 105: regimen missing — dose_mg used as-is (D7); row 106: regimen missing — dose_mg used as-is (D7); Not evaluable: 0 evaluable response levels, 0 PK levels (needs >=2 of each).; RP2D-highest: mixed units in this program (mg, µg/kg); compared within the RP2D's unit group (mg); RP2D is the 76 mg maintenance dose after 12/32 mg step-up. |
| epcoritamab | biologic | 12 | 0 | 6 | not evaluable | indeterminate ((a)) | row 198: regimen missing — dose_mg used as-is (D7); row 199: regimen missing — dose_mg used as-is (D7); row 200: regimen missing — dose_mg used as-is (D7); row 201: regimen missing — dose_mg used as-is (D7); row 202: regimen missing — dose_mg used as-is (D7); row 203: regimen missing — dose_mg used as-is (D7); row 204: regimen missing — dose_mg used as-is (D7); row 205: regimen missing — dose_mg used as-is (D7); row 206: regimen missing — dose_mg used as-is (D7); row 207: regimen missing — dose_mg used as-is (D7); row 208: regimen missing — dose_mg used as-is (D7); row 209: regimen missing — dose_mg used as-is (D7); row 210: regimen missing — dose_mg used as-is (D7); row 211: regimen missing — dose_mg used as-is (D7); row 212: regimen missing — dose_mg used as-is (D7); row 213: regimen missing — dose_mg used as-is (D7); row 214: regimen missing — dose_mg used as-is (D7); Not evaluable: 6 evaluable response levels, 0 PK levels (needs >=2 of each).; RP2D is the 48 mg full dose after 0.16/0.8 mg step-up. |
| glofitamab | biologic | 15 | 0 | 9 | not evaluable | indeterminate ((a)) | row 71: regimen missing — dose_mg used as-is (D7); row 72: regimen missing — dose_mg used as-is (D7); row 73: regimen missing — dose_mg used as-is (D7); row 74: regimen missing — dose_mg used as-is (D7); row 75: regimen missing — dose_mg used as-is (D7); row 76: regimen missing — dose_mg used as-is (D7); row 77: regimen missing — dose_mg used as-is (D7); row 78: regimen missing — dose_mg used as-is (D7); row 79: regimen missing — dose_mg used as-is (D7); row 80: regimen missing — dose_mg used as-is (D7); row 81: regimen missing — dose_mg used as-is (D7); row 82: regimen missing — dose_mg used as-is (D7); row 83: regimen missing — dose_mg used as-is (D7); row 84: regimen missing — dose_mg used as-is (D7); row 85: regimen missing — dose_mg used as-is (D7); row 86: step-up dose 10 mapped to target 16 ('10 (16, stepup, DLBC) mg') — not a separate level (D13); row 86: regimen missing — dose_mg used as-is (D7); row 87: step-up dose 10 mapped to target 16 ('10 (16, stepup, FL) mg') — not a separate level (D13); row 87: regimen missing — dose_mg used as-is (D7); row 88: step-up dose 0.5 mapped to target 30 ('0.5 (2.5, 10, 30, stepup) mg') — not a separate level (D13); row 88: regimen missing — dose_mg used as-is (D7); row 89: step-up dose 2.5 mapped to target 16 ('2.5 (10, 16, stepup) mg') — not a separate level (D13); row 89: regimen missing — dose_mg used as-is (D7); row 90: step-up dose 2.5 mapped to target 30 ('2.5 (10, 30, stepup, RP2D) mg') — not a separate level (D13); row 90: regimen missing — dose_mg used as-is (D7); row 269: regimen missing — dose_mg used as-is (D7); 16 mg (16/day): multiple cohorts pooled at this level: 65.0% (n=23); 48.0% (n=56); 71.0% (n=14); 59.0% (n=17); 30 mg (30/day): multiple cohorts pooled at this level: 80.0% (n=30); 56.0% (n=132); Not evaluable: 9 evaluable response levels, 0 PK levels (needs >=2 of each).; RP2D is the 30 mg target dose of the 2.5/10/30 mg step-up. |
| inavolisib | small molecule | 4 | 0 | 1 | not evaluable | indeterminate ((a)) | 9 mg QD (9/day): multiple cohorts pooled at this level: 52.0% (n=25); 40.0% (n=15); 16.7% (n=18); Not evaluable: 1 evaluable response levels, 0 PK levels (needs >=2 of each). |
| mobocertinib | small molecule | 11 | 0 | 2 | not evaluable | indeterminate ((a)) | row 42: regimen missing — dose_mg used as-is (D7); row 43: regimen missing — dose_mg used as-is (D7); row 44: regimen missing — dose_mg used as-is (D7); row 45: regimen missing — dose_mg used as-is (D7); row 46: regimen missing — dose_mg used as-is (D7); row 47: regimen missing — dose_mg used as-is (D7); row 48: regimen missing — dose_mg used as-is (D7); row 49: regimen missing — dose_mg used as-is (D7); Not evaluable: 2 evaluable response levels, 0 PK levels (needs >=2 of each). |
| pemigatinib | small molecule | 4 | 4 | 0 | not evaluable | indeterminate ((a)) | Not evaluable: 0 evaluable response levels, 4 PK levels (needs >=2 of each). |
| pirtobrutinib | small molecule | 7 | 0 | 1 | not evaluable | indeterminate ((a)) | row 154: regimen missing — dose_mg used as-is (D7); row 155: regimen missing — dose_mg used as-is (D7); row 156: regimen missing — dose_mg used as-is (D7); row 157: regimen missing — dose_mg used as-is (D7); row 158: regimen missing — dose_mg used as-is (D7); row 159: regimen missing — dose_mg used as-is (D7); row 160: regimen missing — dose_mg used as-is (D7); Not evaluable: 1 evaluable response levels, 0 PK levels (needs >=2 of each). |
| pralsetinib | small molecule | 9 | 0 | 0 | not evaluable | indeterminate ((a)) | row 173: regimen missing — dose_mg used as-is (D7); row 174: regimen missing — dose_mg used as-is (D7); row 175: regimen missing — dose_mg used as-is (D7); row 176: regimen missing — dose_mg used as-is (D7); row 177: regimen missing — dose_mg used as-is (D7); row 178: regimen missing — dose_mg used as-is (D7); row 179: regimen missing — dose_mg used as-is (D7); Not evaluable: 0 evaluable response levels, 0 PK levels (needs >=2 of each). |
| repotrectinib | small molecule | 7 | 2 | 0 | not evaluable | indeterminate ((a)) | Not evaluable: 0 evaluable response levels, 2 PK levels (needs >=2 of each).; RP2D is a sequence: 160 mg QD x14 days then 160 mg BID (maintenance). |
| revumenib | small molecule | 6 | 2 | 0 | not evaluable | indeterminate ((a)) | row 126: regimen missing — dose_mg used as-is (D7); row 127: regimen missing — dose_mg used as-is (D7); row 128: regimen missing — dose_mg used as-is (D7); row 129: regimen missing — dose_mg used as-is (D7); row 130: regimen missing — dose_mg used as-is (D7); row 131: regimen missing — dose_mg used as-is (D7); row 132: regimen missing — dose_mg used as-is (D7); row 133: regimen missing — dose_mg used as-is (D7); row 134: regimen missing — dose_mg used as-is (D7); row 135: regimen missing — dose_mg used as-is (D7); row 136: regimen missing — dose_mg used as-is (D7); row 137: regimen missing — dose_mg used as-is (D7); row 138: regimen missing — dose_mg used as-is (D7); row 140: regimen missing — dose_mg used as-is (D7); Not evaluable: 0 evaluable response levels, 2 PK levels (needs >=2 of each). |
| ripretinib | small molecule | 9 | 0 | 1 | not evaluable | indeterminate ((a)) | Not evaluable: 1 evaluable response levels, 0 PK levels (needs >=2 of each). |
| selpercatinib | small molecule | 9 | 9 | 0 | not evaluable | indeterminate ((a)) | Not evaluable: 0 evaluable response levels, 9 PK levels (needs >=2 of each).; 160 mg BID (120 mg BID if <50 kg); 160 mg BID analysed. |
| sotorasib | small molecule | 4 | 4 | 3 | mixed | not justified | row 1: regimen missing — dose_mg used as-is (D7); row 2: regimen missing — dose_mg used as-is (D7); row 3: regimen missing — dose_mg used as-is (D7); row 4: regimen missing — dose_mg used as-is (D7); mixed shape (D2): exposure and response disagree |
| talquetamab | biologic | 7 | 0 | 3 | not evaluable | indeterminate ((a)) | row 108 skipped: dose_mg missing; row 109: no frequency stated — weekly assumed from the RP2D text (D7) — dose_mg used as-is (D7); row 110: no frequency stated — weekly assumed from the RP2D text (D7) — dose_mg used as-is (D7); row 111: no frequency stated — weekly assumed from the RP2D text (D7) — dose_mg used as-is (D7); row 112: no frequency stated — weekly assumed from the RP2D text (D7) — dose_mg used as-is (D7); 0.4 mg/kg QW (0.0571429/day): multiple cohorts pooled at this level: 72.7% (n=143); 71.4% (n=21); 0.8 mg/kg Q2W (0.0571429/day): multiple cohorts pooled at this level: 55.2% (n=145); 69.4% (n=36); 1.2 mg/kg Q2W (0.0857143/day): response value(s) present but n not stated and not used: 75.0% (n not stated, 1.2_Q2W); 0.8 mg/kg WEEKLY (0.114286/day): response value(s) present but n not stated and not used: 72.7% (n not stated, 0.8_weekly); Not evaluable: 3 evaluable response levels, 0 PK levels (needs >=2 of each). |
| tarlatamab | biologic | 6 | 6 | 6 | inverted | not justified | row 118: regimen missing — dose_mg used as-is (D7); row 119: regimen missing — dose_mg used as-is (D7); row 120: regimen missing — dose_mg used as-is (D7); row 121: regimen missing — dose_mg used as-is (D7); row 122: regimen missing — dose_mg used as-is (D7); row 123: regimen missing — dose_mg used as-is (D7); row 274: regimen missing — dose_mg used as-is (D7); row 275: regimen missing — dose_mg used as-is (D7); row 276: regimen missing — dose_mg used as-is (D7); row 277: regimen missing — dose_mg used as-is (D7); row 278: regimen missing — dose_mg used as-is (D7); row 279: regimen missing — dose_mg used as-is (D7); row 280: regimen missing — dose_mg used as-is (D7); row 281: regimen missing — dose_mg used as-is (D7); row 282: regimen missing — dose_mg used as-is (D7); row 283: regimen missing — dose_mg used as-is (D7); RP2D is the 10 mg target dose after 1 mg step-up. |
| trastuzumab_deruxtecan | antibody-drug conjugate | 7 | 0 | 3 | not evaluable | indeterminate ((a)) | row 54: regimen missing — dose_mg used as-is (D7); row 55: regimen missing — dose_mg used as-is (D7); row 56: regimen missing — dose_mg used as-is (D7); row 57: regimen missing — dose_mg used as-is (D7); row 58: regimen missing — dose_mg used as-is (D7); row 59: regimen missing — dose_mg used as-is (D7); row 60: regimen missing — dose_mg used as-is (D7); Not evaluable: 3 evaluable response levels, 0 PK levels (needs >=2 of each). |
| vorasidenib | small molecule | 6 | 6 | 3 | unclear | indeterminate ((a)) | 10 mg QD (10/day): response value(s) present but n not stated and not used: 37.5% (n not stated, 10_QD_C001); 50 mg QD (50/day): response value(s) present but n not stated and not used: 50.0% (n not stated, 50_QD_C001); Registrational dose is 40 mg QD (F2); analysed RP2D is 50 mg QD (F1), PK-comparable per the review.; unclear: pattern fits no label |
| zanubrutinib | small molecule | 5 | 5 | 2 | mixed | justified | RP2D-highest: tied for the highest total daily dose; 160 mg BID or 320 mg QD are equivalent regimens (320 mg/day); 160 mg BID analysed.; mixed shape (D2): exposure and response disagree |
| zenocutuzumab | biologic | 12 | 0 | 1 | not evaluable | indeterminate ((a)) | row 219: regimen missing — dose_mg used as-is (D7); row 220: regimen missing — dose_mg used as-is (D7); row 221: regimen missing — dose_mg used as-is (D7); row 222: regimen missing — dose_mg used as-is (D7); row 223: regimen missing — dose_mg used as-is (D7); row 224: regimen missing — dose_mg used as-is (D7); row 225: regimen missing — dose_mg used as-is (D7); row 226: regimen missing — dose_mg used as-is (D7); row 227: regimen missing — dose_mg used as-is (D7); 750 mg Q2W (53.5714/day): multiple cohorts pooled at this level: 33.3% (n=75); 41.4% (n=29); Not evaluable: 1 evaluable response levels, 0 PK levels (needs >=2 of each). |

## 9. Interpretations applied (not in the design doc)

I1. 'Lowest dose achieving maximal activity' = the lowest dose level whose response is within 10 points of the maximum observed response (the frozen 10-point threshold). 'Maximal exposure' = the RP2D's exposure within 2-fold of the maximum observed exposure (the frozen 2-fold threshold).

I2. D2's 'the rising justification applies' is read under D3 (frozen definition governs): the rising justification is the §6 test — a rising *exposure*-response with acceptable tolerability. In a mixed program the exposure component is flat by definition, so the rising test cannot be met on the activity leg alone; the RP2D is judged by clause (i). Reading it the other way would call sotorasib justified despite a flat exposure-response and an FDA 'not optimized' verdict.

I3. This run applies the I3 reading as primary (per `--i3-sensitivity`): indeterminate (a) is driven by the per-dose evidence the justification judgement needs (PK, response, or tolerability where D4/D5 applies); a missing DLT window alone does not force (a). The literal §6 reading (§13) is the primary endpoint; its counts are the sensitivity in §4.9.

I4. Dose levels are distinct regimens (dose_mg + frequency), ordered by total daily dose; regimens sharing a total daily dose are separate levels ordered by dose_mg.

I5. AUC is normalised to a daily (24-hour) basis from auc_interval before any fold is computed. This changes one shape label relative to raw-AUC-tau: asciminib's exposure fold is 1.44 (daily AUC) versus 2.87 (raw 0-12h/0-24h tau) — daily normalisation is the pharmacologically correct comparison for a BID vs QD regimen, and it is what makes asciminib 'mixed' rather than 'unclear'.

I6. Tolerability evidence hierarchy for D5: row-level dlt_count, then the stored total_dlt_in_escalation == 0, then absent. The 'review does not state the dose was not tolerated' leg of D5 is not a database field and is not testable here.

I7. The mirror case of D4 (best dose below the RP2D) has no §12 rule; an inverted pattern is classified not justified, and no tolerability escape is applied. No primary program is inverted, so I7 does not move any primary count. (The talquetamab secondary RP2D row, 0.8 mg/kg Q2W, is inverted — see §5 — but secondary rows are not counted in the primary endpoint.)

I8. RP2D-is-highest is computed by total daily dose within the RP2D's unit group; dostarlimab is not determinable; a tie for the maximum counts as 'yes'.

I9. The replication pair uses phase2 rows at the RP2D dose; ripretinib's Phase 3 pair is reported separately.

I10. (Adjudicated re-run only.) Zanubrutinib's PK metric is Cmax, not AUC: Table 64 reports AUC as AUC8h,ss (arithmetic means), which is not directly comparable to the §6.2.1 AUC0-24h (geometric means), while the Cmax fold (7.7x) is interval-independent. The §6.2.1 PK values at 160 mg BID and 320 mg QD are superseded by the Table 64 values (their PK fields are voided; the rows keep their response data). The frozen 2-fold / 10-point thresholds are unchanged.

I11. (Adjudicated re-run only.) Two adjudicated values are recorded but not executed as cohort-row changes, because the analysis already uses the merged values. (a) Epcoritamab: the database already stores the combined-cohort values in each split row, and Level.response() dedupes identical (n_orr, orr_pct) pairs, so the merged values (e.g. 48 mg 67.0%, n=12) are already what the analysis uses; deleting the split rows would only change the cohort-row count. (b) Revumenib response: the Table 62 values are relative dose levels with no mapped absolute doses, so they cannot be placed on the dose axis; they are counted in the completeness field via COMPLETENESS_OVERRIDES, not as cohort rows.

## 10. Table 1 data (for the manuscript)

| Program | Drug | Application | Trial (NCT) | Modality | RP2D (primary) | Dose-lock point | Milestone identifiable |
|---|---|---|---|---|---|---|---|
| adagrasib | Adagrasib (Krazati) | NDA 216340 | KRYSTAL-1 (Study 849-001) (NCT03785249) | small molecule | 600 BID | not stated | No |
| amivantamab | Amivantamab (Rybrevant) | BLA 761210 | CHRYSALIS (Study EDI1001) (NCT02609776) | biologic | 1050  | end of Phase 1 (EOP1 agreement) | No |
| asciminib | Asciminib (Scemblix) | NDA 215358 | CABL001X2101 (NCT02081378) | small molecule | 40 BID | not stated | Yes — 40 mg BID |
| avapritinib | Avapritinib (Ayvakit) | NDA 212608 | NAVIGATOR (BLU-285-1101) (NCT02508532) | small molecule | 300 QD | not stated | No |
| belzutifan | Belzutifan (Welireg) | NDA 215383 | MK-6482-001 (NCT02974738) | small molecule | 120 QD | not stated | No |
| dostarlimab | Dostarlimab (Jemperli) | BLA 761174 | GARNET (Study 4010-01-001) (NCT02715284) | biologic | 500 Q3W | not stated | No |
| elranatamab | Elranatamab (Elrexfio) | BLA 761345 | C1071001 (NCT03269136) | biologic | 76 QW | post-expansion (EOP1 agreement) | No |
| epcoritamab | Epcoritamab (Epkinly) | BLA 761324 | EPCORE NHL-1 (GCT3013-01) (NCT03625037) | biologic | 48 QW | not stated | No |
| glofitamab | Glofitamab (Columvi) | BLA 761309 | NP30179 (NCT03075696) | biologic | 30 Q3W | not stated | No |
| inavolisib | Inavolisib (Itovebi) | NDA 219249 | GO39374 (NCT03006172) | small molecule | 9 QD | not stated | No |
| mobocertinib | Mobocertinib (Exkivity) | NDA 215310 | AP32788-15-101 (NCT02716116) | small molecule | 160 QD | not stated | No |
| pemigatinib | Pemigatinib (Pemazyre) | NDA 213736 | INCB 54828-101 (FIGHT-101) (NCT02393248) | small molecule | 13.5 QD | not stated | No |
| pirtobrutinib | Pirtobrutinib (Jaypirca) | NDA 216059 | BRUIN (LOXO-BTK-18001) (NCT03740529) | small molecule | 200 QD | end of Phase 1 | No |
| pralsetinib | Pralsetinib (Gavreto) | NDA 213721 | ARROW (BLU-667-1101) (NCT03037385) | small molecule | 400 QD | end of escalation | No |
| repotrectinib | Repotrectinib (Augtyro) | NDA 218213 | TRIDENT-1 (TPX-0005-01) (NCT03093116) | small molecule | 160 BID | not stated | No |
| revumenib | Revumenib (Revuforj) | NDA 218944 | SNDX-5613-0700 (AUGMENT-101) (NCT04065399) | small molecule | 276 Q12H | not stated | No |
| ripretinib | Ripretinib (Qinlock) | NDA 213973 | DCC-2618-01-001 (NCT02571036) | small molecule | 150 QD | not stated | No |
| selpercatinib | Selpercatinib (Retevmo) | NDA 213246 | LIBRETTO-001 (LOXO-RET-17001) (NCT03157128) | small molecule | 160 BID | end of Phase 1 (SRC selection) | No |
| sotorasib | Sotorasib (Lumakras) | NDA 214665 | CodeBreaK 100 (Study 20170543) (NCT03600883) | small molecule | 960 QD | not stated | Yes — 180 mg QD |
| talquetamab | Talquetamab (Talvey) | BLA 761342 | 64407564MMY1001 (MonumenTAL-1) (NCT03399799) | biologic | 0.4 QW | not stated | No |
| tarlatamab | Tarlatamab (Imdelltra) | BLA 761344 | Study 20160323 (DeLLphi-300) (NCT03319940) | biologic | 10 Q2W | post-interim-analysis (FDA agreement) | No |
| trastuzumab_deruxtecan | Trastuzumab deruxtecan (Enhertu, T-DXd) | BLA 761139 | DS8201-A-J101 (NCT02564900) | antibody-drug conjugate | 5.4 Q3W | not stated | No |
| vorasidenib | Vorasidenib (Voranigo) | NDA 218784 | AG881-C-002 (NCT02481154) | small molecule | 50 QD | not stated | No |
| zanubrutinib | Zanubrutinib (Brukinsa) | NDA 213217 | BGB-3111-AU-003 (NCT02343120) | small molecule | 160 BID | not stated | No |
| zenocutuzumab | Zenocutuzumab (Bizengri) | BLA 761352 | MCLA-128-CL01 (eNRGy) (NCT02912949) | biologic | 750 Q2W | not stated | No |

## 11. What the analysis does NOT establish

- It does not establish that sponsors systematically chose doses that were too high: only 2 of 25 programs is classified not justified, and the determinate set (n=4) is too small to support a directional claim.
- It does not establish that the 21 indeterminate programs had unjustified doses: indeterminate means the record does not contain the evidence, not that the dose was wrong.
- It does not test the decision *at the milestone*: the dose-lock date is now known for 4 programs, but the per-cohort evidence itself is not dated, so the milestone-only sensitivity cannot be computed (see §7). Dual independent extraction HAS been performed (validation §14/§15; agreement 175/225 = 77.8%, all 50 disagreements adjudicated; this run is on the adjudicated values). The remaining pre-submission gap is a data source for the Grade ≥3 adverse-event and dose-reduction legs of the tolerability rule (D5 partial).
- The replication comparison is unadjusted for 6 of 8 pairs (confounders not recorded in the database).

## 12. Files and reproducibility

- Analysis script: `dose-decision-audit/analysis/analyze.py` (this script; re-run with `--db` / `--output`).
- This report: `dose-decision-audit/analysis/output.md`.
- Pipeline test (preserved, not results): `dose-decision-audit/analysis/test-output-pipeline.md`.
- Database: `fda-reviews/fda_case_studies.sqlite` (283 cohort rows, integrity `ok`).

## 13. Adjudicated re-run — overrides applied (§14/§15)

Method: `dose-decision-audit/validation/adjudicated-values-gemini-reconciliation.csv` is the source of truth for the adjudicated fields. It was applied to a temp copy of the database by `apply_adjudicated_overrides()` in this script (--adjudicated-csv); the original database was not modified. The re-run then re-derived every shape and justification from the adjudicated values with the frozen rules (§6, D1–D13, §13 literal primary, I3 sensitivity).
The GPT corrections of 30 November 2026 are included in this run: the combined CSV carries the validation values plus three GPT-verified corrections (talquetamab, selpercatinib, vorasidenib), marked '[GPT CORRECTION]' in the CSV and applied by the GPT block in `apply_adjudicated_overrides()` to the temp copy only. They are listed in the override log below with the 'GPT correction' prefix and documented in `validation/gpt-corrections-report.md`.

Program-level overrides applied:

- amivantamab: dose-lock 'not stated' -> 'end of Phase 1 (EOP1 agreement)', date 2019-02-11 (adjudicated).
- elranatamab: dose-lock 'not stated' -> 'post-expansion (EOP1 agreement)', date 2022-07-22 (adjudicated).
- pirtobrutinib: dose-lock 'not stated' -> 'end of Phase 1', date 2020-05-07 (adjudicated).
- pralsetinib: dose-lock 'not stated' -> 'end of escalation' (adjudicated).
- repotrectinib: DLT window 28 days is DERIVED, not stated (adjudicated).
- selpercatinib: dose-lock 'not stated' -> 'end of Phase 1 (SRC selection)' (adjudicated).
- sotorasib: MTD 'no' -> 'not stated' (adjudicated).
- tarlatamab: dose-lock 'not stated' -> 'post-interim-analysis (FDA agreement)', date 2022-11-09 (adjudicated).
- zanubrutinib: voided §6.2.1 PK on rows 216/217 (geometric means superseded by Table 64).
- zanubrutinib: inserted Table 64 observed PK at 40/80/160 mg QD, 320 mg QD, 160 mg BID (Cmax 79/179/390/608/344 ng/mL; AUC8h,ss 339/595/1277/2279/1195 ng.h/mL; stored in ug units).
- amivantamab: set dlt_count = 1 on cohort 13 (1050 mg RP2D row) — the single DLT belongs to the 1050 mg cohort (row-split artefact merge).
- elranatamab: set AUC 4152 ug.h/mL on cohort 106 (AUCtau 173 mcg.day/mL, Table 72).
- glofitamab: inserted RP2D PK at 30 mg (Cmax 9.41 mcg/mL, AUCtau 44.47 day.mcg/mL = 1067.28 ug.h/mL, Table 25).
- inavolisib: set Cmax 0.069 ug/mL on cohort 258 (69 ng/mL, p.39).
- mobocertinib: set AUC 0.951 ug.h/mL on cohort 48 (951 ng.h/mL, p.43).
- revumenib: set AUCtau 10.15 ug.h/mL on cohort 128 (276 mg) and 22.61 ug.h/mL on cohorts 131/134 (163 mg, p.88).
- ripretinib: inserted single-dose 150 mg PK (cancer 0.502/6.634; healthy 0.592/9.753 ug units).
- repotrectinib: inserted Phase 1a single-dose 160 mg PK (0.714/10.0 ug units, Table 28).
- tarlatamab: set Cmax 4.3 on cohort 119 (peak, p.94; units as printed). Trough 0.44 has no database field and is recorded here only.
- vorasidenib: inserted 50 mg single-dose PK (fasted 0.0754/2.81 ug units, p.116).
- epcoritamab: no row changes — combined-cohort values already stored in each split row; Level.response() dedupe already yields the merged values (I11).
- revumenib: no response rows added — Table 62 relative levels have no absolute doses; counted in the completeness field via COMPLETENESS_OVERRIDES (I11).
- GPT correction — talquetamab: set Cmax 2.94 ug/mL on cohort 111 (0.4 mg/kg QW RP2D) and 3.41 ug/mL on cohort 113 (0.8 mg/kg Q2W RP2D) — 'Accumulation and Drug Exposure' table, PDF p.74 (printed p.73), BLA 761342; 16 weeks (90% steady state), geometric mean. Rows already existed with that pk_day and NULL PK; no duplicate rows inserted. Table 14 response rows NOT added (investigator IMWG 2011 vs DB's IRC IMWG 2016).
- GPT correction — selpercatinib: set observed Cycle 1 Day 8 PK (Table 19.11, PDF pp.384-385) on cohorts 162-167, 169, 170 (20 QD 0.123/1.33; 20 BID 0.275/4.58; 40 BID 0.546/9.20; 60 BID 1.07/17.74; 80 BID 1.34/21.60; 120 BID 2.30/38.20; 200 BID 2.65/44.00; 240 BID 5.27/87.80 ug units, AUC daily-normalised per I5). 160 mg BID row 168 already matches and is untouched. Table gives no n_pk per dose; 200 mg BID dips below 160 mg BID.
- GPT correction — vorasidenib: set repeat-dose C2D1 PK (Table 20, PDF p.105 / printed p.104) on cohorts 248-251 (25 mg 0.0665/0.506; 50 mg 0.206/1.581; 100 mg 0.233/1.475; 200 mg 0.361/2.845 ug units, AUC0-10) and set the 10 mg QD row's AUC 0.23 -> 0.277 (cohort 247; Table 20 value supersedes §6.2.2.1 p.112, timing not stated). Adjudicated 50 mg single-dose row untouched.
- GEMINI reconciliation — talquetamab: voided Cmax on cohorts 111 (0.4 mg/kg QW, was 2.94 ug/mL) and 113 (0.8 mg/kg Q2W, was 3.41 ug/mL) — the p.74 values reproduce FDA Tables 34-35 (PDF pp.273-274), which state 'Exposure simulated in 392 MonumenTAL-1 patients'; they are PopPK-simulated, not observed PK. The GPT correction is withdrawn. PK levels 2 -> 0.
- GEMINI reconciliation — mobocertinib: voided Cmax on cohort 47 (120 mg, was 0.0527 ug/mL) — narrative value, no N, no observed-vs-PopPK label (PDF pp.90-91). PK levels 2 -> 1; the I3 justified call is withdrawn.
- GEMINI reconciliation — adagrasib: set cohort 20 (400 mg BID) response to confirmed ORR 50.0% (2/4), superseding preliminary 66.7% (4/6) (FDA assessment, PDF p.93). N=4 is ineligible under the n>=5 rule. No 400 mg BID PK in the DB (Table 51's 400 mg column is healthy-volunteer data).
- GEMINI reconciliation — tarlatamab: voided Cmax 4.3 on cohort 119 (10 mg peak, p.94) — superseded by Table 63 geometric-mean Cmax 2.80 (N=19).
- GEMINI reconciliation — tarlatamab: inserted Table 63 observed Cycle 2 PK at 0.3/1/3/10/30/100 mg (Cmax 0.056/0.23/0.98/2.80/9.3/25.1 ug/mL; AUCtau 8.9/23.8/106/242/879/2830 ug.day/mL = 213.6/571.2/2544/5808/21096/67920 ug.h/mL; N=5/7/5/19/4/40). Step-up regimens (1/3, 1/10, 1/30, 1/100) inserted at target doses (D13). N=1 rows (0.003-0.1 mg) not added — the review excludes them.
- GEMINI reconciliation — tarlatamab: inserted Table 14 response at 0.3 mg 11.1% (1/9), 1 mg 12.5% (1/8), 3 mg 44.4% (4/9), 30 mg 12.5% (1/8) (reviewer's analysis, study 20160232). The 10 mg (33.3%, 8/24) and 100 mg (19.7%, 15/76) values already in the DB match Table 14 and are untouched.
- GEMINI reconciliation — no row changes for pemigatinib (Table 40 values already in the DB; Gemini misread nM as ng/mL), avapritinib (Table 67 arithmetic means; Table 61 retained), asciminib (Week 24 MMR retained), amivantamab, revumenib, inavolisib, elranatamab, epcoritamab, belzutifan (verified, no changes), or selpercatinib, vorasidenib, sotorasib, zanubrutinib (GPT corrections stand).

Agreement with the independent extraction (validation report §1): overall 175/225 (77.8%); RP2D 21/25, per-dose PK 11/25, per-dose response 16/25, per-dose DLT counts 22/25, DLT window 24/25, MTD 22/25, FDA dose statements 20/25, dose-lock point/date 19/25, D14 category 20/25. Of the 50 disagreements, 24 were resolved in favour of the independent extraction, 17 in favour of the first extraction, 9 partial; 33 changed or added an adjudicated value. (D14 agreement is independent-vs-inferred: the first extraction assigned no D14 category.)

**Conditional items resolved (adjudication §5.4–§5.5).**

- **Zanubrutinib shape flat → mixed (confirmed).** Table 64 observed Cmax range 79→608 ng/mL is a 7.7-fold exposure change with a 2.4-point response range — the exposure component meets the rising threshold while the response component is flat (D2 mixed). Shape counts are now flat 0, rising 0, inverted 0, mixed 4, unclear 2, not evaluable 19. The I3 justification is unchanged (RP2D exposure within 2-fold of max: Cmax 608/344 = 1.77x; maximal response at the RP2D).
- **Per-dose response ≥2 levels 11 → 12 (confirmed).** Revumenib's Table 62 relative levels count (5 levels with response data, 3 evaluable); see the level-counting rule below.
- **Both PK and response ≥2 levels: stays 6 (confirmed).** Level-counting rule: 'both' uses the shape-evaluability rule's independent level counts (≥2 dose levels with per-dose PK AND ≥2 with per-dose evaluable response). Revumenib does not count — its Table 62 response levels are relative levels that cannot be placed on the dose axis alongside its PK levels (RP2D variants under different CYP3A4-inhibitor conditions). The count does not rise on non-overlapping levels, per the adjudication recommendation. Caveat: vorasidenib's PK and response levels overlap at three levels (50, 100, and 200 mg).
- **Per-dose DLT counts complete 2 → 3 (confirmed).** Amivantamab joins epcoritamab and pirtobrutinib after the 1050 mg row-split merge (the single DLT belongs to the 1050 mg cohort).
- **Epcoritamab split-row merge: no numerical impact (confirmed).** The combined-cohort values were already what the analysis used (I11); no rows were deleted for the merge. The 10 additional rows in this run are the adjudicated PK inserts listed above (273 rows analysed vs 263 extracted).

**Numbers changed by this re-run (vs the pre-validation output).** Primary endpoint: unchanged (justified 0, not justified 1 sotorasib, indeterminate 24). I3 sensitivity: unchanged (3/1/21). Shape: flat 1→0, mixed 3→4 (zanubrutinib). FDA verdict: D6 buckets replaced by D14 four-way (3/6/16/0); headline 6/25 (24.0%) → 9/25 (36.0%). DLT window stated 3→2 (repotrectinib derived). Dose-lock recorded 0→6 (dated 4). MTD: not reached 15→14, not stated 5→6 (sotorasib). Per-dose response ≥2 levels 11→12 (revumenib). Per-dose DLT counts complete 2→3 (amivantamab). Shape agreement with stored labels unchanged at 13/25 (zanubrutinib disagreed in both runs — re-derived flat vs stored 'unclear' before, mixed vs 'unclear' now). RP2D-is-highest 5/24 and replication (8 pairs, median −3.7 pp) unchanged.

**Numbers changed by the GPT corrections (vs the validated output, `analysis/output.md` / `analysis/output-i3-sensitivity.md`).** Cohort rows analysed: 283 — the same 273 as the validated re-run (263 extracted + 10 adjudicated inserts); the GPT corrections set PK values on existing rows, so no rows were added. Primary endpoint (literal §6 reading): justified 0 (was 0), not justified 1 (was 1, sotorasib), indeterminate 24 (was 24). I3 sensitivity: justified 2 (was 3), not justified 2 (was 1), indeterminate 21 (was 21). Shape: flat 0 (was 0), rising 0 (was 0), inverted 1 (was 0), mixed 3 (was 4), unclear 2 (was 2), not evaluable 19 (was 19). Evidence completeness: per-dose PK ≥2 levels 12 (was 11); per-dose response ≥2 levels 12 (was 12); both PK and response ≥2 levels 6 (was 6); DLT window stated 2 (was 2); per-dose DLT counts complete 3 (was 3); dose-lock recorded 6 (was 6); decision milestone identifiable 2 (was 2). FDA verdict (D14): dose-comparison requirement 3 (was 3), explicit optimization concern 6 (was 6), explicit endorsement 16 (was 16), no documented concern 0 (was 0); headline (categories 1+2) 9 (was 9). MTD identified 5 (was 5); not reached 14 (was 14); not stated 6 (was 6). RP2D-is-highest 5/24 (was 5/24). Replication: 8 pairs, median -3.7 pp (was 8 pairs, median −3.7 pp). Agreement with stored labels: shape 14/25 (was 13/25), RP2D-is-highest 23/24 (was 23/24). Secondary RP2D rows (§5): talquetamab 0.8 mg/kg Q2W is now classifiable — shape not evaluable, justification under this run's reading indeterminate ((a)) (was not evaluable / indeterminate (a)).
