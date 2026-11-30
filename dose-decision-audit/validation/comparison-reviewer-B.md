# Comparison — Reviewer B Independent Extraction vs First Extraction
## Dose-Decision Audit Validation (12 programs)

**Date:** 2026-11-30
**Scope:** Comparison only. No new extraction was performed, and no other first-extraction source was opened (no sqlite file, no extraction notes, no CSVs, no analysis or manuscript files). No FDA review PDF/text was opened: every conflict below was resolvable from the two files as written. The independent extraction file was not modified.

**Method notes**
- One section per program; fields 1–9 per the task. Each field is marked **AGREE** or **DISAGREE**, with both values shown. The independent reviewer's value carries its source page; the first extraction's value is quoted as given in `first-extraction-for-reviewer-B.md`.
- "AGREE (trivial)" = values differ only in formatting, units, or rounding (e.g. 16.0% vs 16%, 2.09 µg/mL vs 2090 ng/mL).
- "DISAGREE (partial)" = part of the field agrees and part does not; the agreeing and disagreeing parts are spelled out.
- Where a value is NOT STATED in one extraction and given in the other, that is a DISAGREE, per instructions.
- **Field 9 (D14 FDA verdict category) — inference warning:** the first-extraction file assigns no D14 category directly; it gives a free-text FDA view label plus a PMR dose-study flag (0/1). For 10 of 12 programs the category implied by that label + flag is unambiguous and is marked "(inferred)". For two programs (trastuzumab deruxtecan, vorasidenib) the first extraction's label does not map cleanly onto the 1–4 scheme; those are recorded as **unmapped** rather than forcing a category, and are flagged for the coordinator.
- **Repotrectinib DLT window (field 5) — flagged point of interest:** see §3, field 5, and the summary. The first extraction records the 28-day value but no stated / derived / not stated classification label.

## Summary counts

- **Total fields compared:** 108 (12 programs × 9 fields)
- **AGREE:** 80
- **DISAGREE:** 28

**By field**

| Field | AGREE | DISAGREE |
|---|---|---|
| 1. RP2D | 10 | 2 |
| 2. Per-dose PK | 6 | 6 |
| 3. Per-dose response | 6 | 6 |
| 4. Per-dose DLT counts | 11 | 1 |
| 5. DLT window | 11 | 1 |
| 6. MTD | 11 | 1 |
| 7. FDA dose statements + dose-comparison PMR | 8 | 4 |
| 8. Dose-lock point/date | 9 | 3 |
| 9. D14 FDA verdict category | 8 | 4 |

**Disagreements per program:** sotorasib 1; pralsetinib 1; repotrectinib 3; revumenib 5; ripretinib 1; selpercatinib 1; talquetamab 1; tarlatamab 3; trastuzumab deruxtecan 2; vorasidenib 6; zanubrutinib 1; zenocutuzumab 3. Total 28.

---

## 1. Sotorasib

### 1. RP2D — AGREE
- **Independent:** 960 mg orally once daily (QD). Source: PDF p.18; PDF p.114. Secondary RP2D: none (planned combination dose 720 mg max, PDF p.115, is not a second RP2D).
- **First:** 960 mg QD.

### 2. Per-dose PK — AGREE
- **Independent:** Day 8 steady-state, fasted, all four levels (PDF p.93): 180 mg Cmax 6.44 µg/mL, AUC0-24h 31.7 hr·µg/mL; 360 mg 6.31 / 38.9; 720 mg 5.45 / 42.1; 960 mg 5.39 / 32.4.
- **First:** Same values, Day 8 (steady state): 180 mg 6.44 / 31.7; 360 mg 6.31 / 38.9; 720 mg 5.45 / 42.1; 960 mg 5.39 / 32.4.
- Note: first extraction's per-dose rows do not record n per dose; independent gives N = 6 / 24 / 11 / 24.

### 3. Per-dose response — AGREE
- **Independent (PDF p.93):** 180 mg 1/3 (33.3%); 360 mg 4/16 (25.0%); 720 mg 3/6 (50.0%); 960 mg 16/34 (47.1%); Phase 2 960 mg 46/123 (37.4%).
- **First:** Same % and responder n: 180 mg 33.3% (n=1); 360 mg 25.0% (n=4); 720 mg 50.0% (n=3); 960 mg 47.1% (n=16); Phase 2 960 mg 37.4% (n=46). Denominators not recorded in first's Phase 1 rows.

### 4. Per-dose DLT counts — AGREE
- **Independent:** NOT FOUND in the review; no per-dose DLT counts, no DLT descriptions, no zero-DLT statement (searched PDF pp.15, 115, 122, 124).
- **First:** DLT count NULL for all rows.

### 5. DLT window — AGREE
- **Independent:** STATED — 21 days. Quote, Figure 9 note, PDF p.115: "The DLT evaluation period was 21 days."
- **First:** DLT window (days): 21.

### 6. MTD — DISAGREE
- **Independent:** NOT STATED. "The review never states an MTD value, never states that the MTD was not reached, and never states that no MTD was identified." "MTD" appears only as a glossary entry and in Figure 9/11 footnotes (PDF pp.15, 115, 117).
- **First:** MTD reached: no.

### 7. FDA dose statements and dose-comparison PMR — AGREE
- **Independent:** FDA "does not consider the 960 mg QD dosage to be optimized" (PDF p.99); PMR 2 is a randomized dose-comparison trial of "sotorasib 960mg daily versus a lower daily dose" (PDF p.215–216).
- **First:** FDA view "Not optimized"; PMR dose study 1; "randomized dose-comparison study of sotorasib 240 mg vs 960 mg QD."
- Note: first names the lower dose as 240 mg; the independent reviewer's quoted PMR text says "a lower daily dose" without naming 240 mg.

### 8. Dose-lock point/date — AGREE
- **Independent:** NOT STATED (no lock date given).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — AGREE
- **Independent:** Category 1 — Dose-comparison requirement (PMR 2, PDF p.215).
- **First:** PMR dose study 1 + "Not optimized" view → Category 1 (inferred).

---

## 2. Pralsetinib

### 1. RP2D — AGREE
- **Independent:** 400 mg orally once daily (QD), fasted. Source: PDF p.2; PDF p.124; PDF p.92. Secondary RP2D: none.
- **First:** 400 mg QD, fasted.

### 2. Per-dose PK — AGREE (trivial)
- **Independent:** No per-dose Cmax/AUC table; values only at 400 mg QD: steady-state geometric mean Cmax 2090 ng/mL (PDF p.100); clinical AUC at the 400 mg dose 43,900 ng·hr/mL (PDF p.43).
- **First:** 400 mg Cmax = 2.09, AUC = 44.0 (0-24h, steady state (C1D15)). Same values in µg units; 44.0 vs 43.9 is rounding.

### 3. Per-dose response — AGREE
- **Independent:** No per-dose ORR; at RP2D 400 mg QD only: ORR 57% (n=87) platinum-pretreated, 70% (n=27) treatment-naïve (PDF p.102).
- **First:** 400 mg QD prior-platinum Phase 2 ORR 57.0% (n=50 responders of 87); treatment-naïve Phase 2 ORR 70.0% (n=19 of 27). Consistent (57% of 87 ≈ 50; 70% of 27 ≈ 19).

### 4. Per-dose DLT counts — AGREE
- **Independent:** NOT FOUND in the review; no DLT counts per dose level, no DLT descriptions, no zero-DLT statement (PDF pp.13, 124–125, 132).
- **First:** DLT count NULL for all rows.

### 5. DLT window — AGREE
- **Independent:** NOT STATED.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** Identified: 400 mg QD. Quote, FDA's Assessment, PDF p.92: "The proposed dosing regimen was the maximum tolerated dose (MTD) in the dose finding phase of Study BLU-667-1101 (n=62)." Repeated PDF p.102.
- **First:** MTD reached: yes.

### 7. FDA dose statements and dose-comparison PMR — AGREE
- **Independent:** "FDA generally agrees with the Applicant's position on the recommended dosing regimen, i.e., the 400 mg QD dosing regimen…" (PDF p.92); no dose-comparison PMR (PMRs PDF p.247–249).
- **First:** FDA view "Agreed"; PMR dose study 0.
- Note: first also lists PMC 3916-9 (randomized vs chemotherapy), which is not mentioned in the independent reviewer's PMR list.

### 8. Dose-lock point/date — DISAGREE
- **Independent:** STATED as to point, no date. Quote, PDF p.121: "Phase 1 ran until the RP2D was determined, at which point Phase 2 was initiated" — i.e. RP2D determined at end of dose escalation, before Phase 2 expansion. No lock date given.
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — AGREE
- **Independent:** Category 3 — Explicit endorsement (PDF p.92).
- **First:** "Agreed" view + PMR dose study 0 → Category 3 (inferred).

---

## 3. Repotrectinib

### 1. RP2D — AGREE
- **Independent:** 160 mg orally once daily for 14 days, then 160 mg twice daily (BID) from Day 15 if tolerated. Source: PDF p.73. Secondary RP2D: none. Note: the Phase 1c titration regimen evaluated was 160 mg QD for 7 days followed by 160 mg BID (PDF p.73) — the RP2D lengthened the QD lead-in to 14 days.
- **First:** 160 mg QD x 14 days then 160 mg BID.

### 2. Per-dose PK — DISAGREE (partial)
- **Agreeing part — steady-state 160 mg values identical.** Independent (PDF p.71): steady state, 160 mg QD modified fasted, Cmax 433 ng/mL, AUC0-24 4,500 ng·h/mL; fed Cmax 747, AUC0-24 6,150; steady state 160 mg BID Cmax 713, AUC0-24 7,210. First: 160 mg QD Cmax 0.433 / AUC 4.5; 160 mg QD fed 0.747 / 6.15; 160 mg BID 0.713 / 7.21. Both agree no per-dose values exist at other dose levels.
- **Disagreeing part — single-dose 160 mg Cmax.** Independent (PDF p.71): single dose 160 mg Cmax 714 ng/mL, AUCinf 10,000 ng·h/mL. First, "160 (QD/BID, RP2D)" row (n=341): Cmax 0.784 (= 784 ng/mL), AUC 7.42 (0-24h, "Single dose (first dose)"). Cmax 714 vs 784 ng/mL; AUC intervals also differ (AUCinf vs AUC0-24).
- Note: first lists 40, 80 and 120 mg QD as separate rows (PK NO); independent states individual intermediate dose levels are not enumerated in the review (range 40–240 mg QD, PDF p.73–74).

### 3. Per-dose response — AGREE (trivial)
- **Independent:** No observed per-dose ORR; at RP2D/proposed dosage: pooled EXP-1 (TKI-naïve, N=71) confirmed ORR 79%; pooled EXP-4 confirmed ORR 38% (3 CR, 18 PR) (PDF p.73–74).
- **First:** EXP1 Phase 2 ORR 79.0% (n=56); EXP4 Phase 2 ORR 37.5% (n=21). 38% vs 37.5% is rounding (21/56 = 37.5%).

### 4. Per-dose DLT counts — AGREE (with note)
- **Independent:** Total 3 DLTs in Phase 1. 160 mg BID: 1 DLT (Grade 3 dizziness); 240 mg QD: 1 DLT (Grade 3 dizziness); the third DLT's type/dose is not described anywhere in the review (PDF p.73–74).
- **First:** 160 mg BID DLT count 1; 240 mg QD DLT count 1; NULL elsewhere.
- Note: per-dose attribution agrees; first's rows sum to 2 and contain no row for the third, undescribed DLT (total 3 per independent).

### 5. DLT window — DISAGREE (classification; days agree) — FLAGGED POINT OF INTEREST
- **Independent:** Classification **DERIVED — 28 days.** Reasoning, quoted exactly: "No sentence in the review explicitly states a DLT window length — a full-text search for 'DLT window', 'DLT observation', 'DLT assessment', 'DLT evaluation' and 'DLT period' returns nothing. Two facts must be combined: (a) 'The primary endpoints for Phase 1 were first cycle DLTs to determine the MTD and the RP2D' (PDF p.106, §8.1.1); and (b) TRIDENT-1 used '28-day cycles' — 'All phases – oral administration; 28-day cycles' (Table 30, PDF p.96) — and 'length of a cycle (28 days)' (PDF p.191, footnote c). First-cycle DLTs + a 28-day cycle ⇒ a 28-day window, inferable only by combining those facts. It is therefore DERIVED, not STATED."
- **First:** "DLT window (days): 28" — the first-extraction file records the 28-day value but gives **no** stated / derived / not stated classification label for it.
- **Verdict:** the 28-day value agrees; the classification does not compare — independent classifies it DERIVED, the first extraction records no classification. Flagged explicitly for the coordinator, per instructions.

### 6. MTD — AGREE
- **Independent:** Not reached / not met. Quote, PDF p.73–74: "Although the MTD was not met in Phase 1 under fasted or fed conditions, 3 DLTs were reported…"
- **First:** MTD reached: no.

### 7. FDA dose statements and dose-comparison PMR — DISAGREE (partial)
- **PMR — agrees:** none for the adult dose. Independent: PMRs are pediatric dose-finding, ocular toxicity, hepatic impairment (PDF p.198–199). First: PMR dose study 0.
- **FDA statements — disagree on attribution.** First labels the FDA view "Optimal", quoting "the cumulative data support the 160 mg QD/BID dose regimen... as the optimal dose" (Sec 6.3.2.2, p84). Independent records that "optimal dose" wording as the **Applicant's** position (PDF p.84), while FDA's own assessment is: "The proposed dose was supported by the efficacy and safety data from the pivotal trial" (PDF p.248), and in §6.2.2.1 (PDF p.73): "FDA generally agrees with the Applicant's position that the proposed dosage of repotrectinib 160 mg QD for 14 days then increase to 160 mg BID, is supported by a favorable efficacy-safety profile in TRIDENT-1 Phase 2…"

### 8. Dose-lock point/date — AGREE
- **Independent:** NOT STATED (no lock date given).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — AGREE
- **Independent:** Category 3 — Explicit endorsement (PDF p.248).
- **First:** "Optimal" view + PMR dose study 0 → Category 3 (inferred).

---

## 4. Revumenib

### 1. RP2D — DISAGREE (partial)
- **Agreeing part — adult RP2Ds identical.** Independent: 163 mg every 12 hours (q12h) with a strong CYP3A4 inhibitor; 276 mg q12h without a strong CYP3A4 inhibitor (PDF p.92, p.29, p.159). First: "163 mg q12h with strong CYP3A4 inhibitor / 276 mg q12h without."
- **Disagreeing part — pediatric secondary RP2D.** Independent additionally records pediatric RP2Ds: 95 mg/m² q12h with a strong CYP3A4 inhibitor, 160 mg/m² q12h without (PDF p.159). First's RP2D field does not record any pediatric secondary RP2D.

### 2. Per-dose PK — DISAGREE (partial)
- **Agreeing part — Cmax at the two RP2Ds.** Independent (PDF p.88, steady state): 276 mg q12h without strong CYP3A4i, Cmax,ss 2,052 ng/mL; 163 mg q12h with strong CYP3A4i, Cmax,ss 3,220 ng/mL. First: 276 mg (ArmA, RP2D) Cmax 2.052; 163 mg (ArmB/C, RP2D) Cmax 3.22.
- **Disagreeing part — AUC.** Independent (PDF p.88): 276 mg AUCtau 10,150 ng·h/mL; 163 mg AUCtau 22,610 ng·h/mL. First records AUC as "?" for both RP2D rows.
- Both agree no per-dose Cmax/AUC values exist for the other dose levels (113, 226, 339 mg q12h; 163 mg TID).

### 3. Per-dose response — DISAGREE
- **Independent:** Per-dose CR/CRh by relative dose level, FDA Table 62 (PDF p.155): L-2 1/1 (100.0%); L-1 7/29 (24.1%); RP2D 22/104 (21.2%); L+1 5/9 (55.6%); L+2 0/1 (0.0%).
- **First:** No relative-level rows. Only one response row: "163 (Phase 2)" ORR 21.0% (n=12), N=125. The % is close to the independent reviewer's RP2D 21.2%, but the responder count (12 vs 22) and denominator (125 vs 104) differ.

### 4. Per-dose DLT counts — AGREE
- **Independent:** NOT FOUND in the review; no DLT counts per dose level, no DLT descriptions, no zero-DLT statement (PDF pp.113, 126–127).
- **First:** DLT count NULL for all rows.

### 5. DLT window — AGREE
- **Independent:** NOT STATED.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** NOT STATED.
- **First:** MTD reached: not stated.

### 7. FDA dose statements and dose-comparison PMR — DISAGREE
- **PMR — agrees:** no dose-comparison PMR. Independent: PMRs #1–#7 cover safety, hepatic/renal impairment PK, mass balance, drug interactions (PDF p.245–246). First: PMR dose study 0.
- **FDA statements — disagree.** Independent quotes FDA's Assessment (PDF p.273): "The proposed dose is acceptable in general, but it is inadequate to claim that the proposed dose met all requirement for an optimal dose considering the limitation of currently available clinical data and the adverse events observed and its association with Cmax." First's FDA view: "Agreed — FDA generally agrees revumenib at the proposed dosages induces clinical responses (p100); no 'dose optimization' language." The optimization-concern language is present in the independent extraction and recorded as absent in the first extraction.

### 8. Dose-lock point/date — AGREE
- **Independent:** NOT STATED (no lock date given).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — DISAGREE
- **Independent:** Category 2 — Explicit optimization concern (PDF p.273 quote above).
- **First:** "Agreed" view + PMR dose study 0 → Category 3 (inferred).

---

## 5. Ripretinib

### 1. RP2D — AGREE
- **Independent:** 150 mg orally once daily (QD), continuous dosing. Source: PDF p.74. Secondary RP2D: none (150 mg BID in the Phase 3 open-label period is intra-patient escalation, not a second RP2D).
- **First:** 150 mg QD.

### 2. Per-dose PK — DISAGREE (partial)
- **Agreeing part — steady-state 150 mg values identical.** Independent (PDF p.78–79): steady state, 150 mg QD, ripretinib AUC0-t 5,678 ng·h/mL, Cmax 761 ng/mL. First: 150 mg QD (RP2D) Cmax 0.761, AUC 5.678 (0-t, steady state, Day 15). Both agree no per-dose values exist at other levels.
- **Disagreeing part — single-dose 150 mg values.** Independent (PDF p.78–79) additionally records single-dose 150 mg values: cancer patients (N=24) AUC0-t 6,634 ng·h/mL, Cmax 502 ng/mL; healthy subjects (N=7) AUC0-t 9,753, Cmax 592. These are not captured in the first extraction's single PK entry for 150 mg.

### 3. Per-dose response — AGREE (with note)
- **Independent:** No per-dose ORR; at RP2D 150 mg QD (N=142) ORR 11.3% by investigator assessment (PDF p.124).
- **First:** 150 mg QD (RP2D) ORR 11.3% (n=16). Matches.
- Note: first additionally records a Phase 3 150 mg row, ORR 9.4%, not reported in the independent extraction.

### 4. Per-dose DLT counts — AGREE (with note)
- **Independent:** Total 3 DLTs in the Phase 1 escalation phase — asymptomatic Grade 3 lipase increased (n=2) and asymptomatic Grade 4 CPK increased (n=1); the dose levels at which they occurred are NOT stated (PDF p.122).
- **First:** DLT count NULL for all rows (no per-dose attribution).
- Note: per-dose counts agree (none in either); the total of 3 DLTs with types is recorded in the independent extraction only.

### 5. DLT window — AGREE
- **Independent:** NOT STATED.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** Not reached. Quote, PDF p.74: "Although MTD was not reached, the RP2D was determined to be 150 mg QD." Also PDF p.72, p.79.
- **First:** MTD reached: no.

### 7. FDA dose statements and dose-comparison PMR — AGREE
- **Independent:** "The FDA agrees with the Applicant's assessment that the exposure-response analyses of efficacy and safety support the effectiveness of the proposed ripretinib dosage regimen of 150 mg once daily" (PDF p.81); no dose-comparison PMR (PDF p.73, p.194).
- **First:** FDA view "Concurred"; PMR dose study 0.

### 8. Dose-lock point/date — AGREE
- **Independent:** NOT STATED (no lock date given).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — AGREE
- **Independent:** Category 3 — Explicit endorsement (PDF p.81).
- **First:** "Concurred" view + PMR dose study 0 → Category 3 (inferred).

---

## 6. Selpercatinib

### 1. RP2D — AGREE
- **Independent:** 160 mg orally twice daily (BID). Secondary RP2D: 120 mg BID for patients weighing <50 kg (PDF p.115, p.329).
- **First:** 160 mg BID (120 mg BID if <50 kg).

### 2. Per-dose PK — AGREE
- **Independent:** 160 mg BID only: steady-state geometric mean Cmax 2,980 ng/mL, AUC0-24h 51,600 ng·h/mL (PDF p.114). No per-dose values at other levels.
- **First:** 160 mg BID Cmax 2.98, AUC 51.6 (0-24h, steady state). Same values in µg units.
- Note: independent also records a 2,890 ng/mL Cmax variant on PDF p.63.

### 3. Per-dose response — AGREE (with notes)
- **Independent:** No per-dose ORR; at RP2D 160 mg BID: RET fusion-positive NSCLC treatment-naïve confirmed ORR 84.6% (n=39); prior platinum chemotherapy 63.8%; RET-mutant MTC cabozantinib/vandetanib-naïve 72.7% (PDF p.20–21, p.32).
- **First:** 160 mg BID NSCLC Phase 2 ORR 63.8% (n=67) — matches the prior-platinum figure; 160 mg BID MTC Phase 2 ORR 69.1% (n=38).
- Notes: the MTC figures refer to different populations (first: all-MTC Phase 2, 69.1%; independent: treatment-naïve MTC subset, 72.7%) and are not treated here as a value conflict. The independent reviewer's treatment-naïve NSCLC figure of 84.6% is not recorded in the first extraction's rows.

### 4. Per-dose DLT counts — AGREE
- **Independent:** NOT FOUND in the review; no DLT counts per dose level, no DLT descriptions, no zero-DLT statement (PDF pp.17, 157, 171, 173).
- **First:** DLT count NULL for all rows.

### 5. DLT window — AGREE
- **Independent:** NOT STATED.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** Not established. Quote, PDF p.119: "A maximum tolerated dose (MTD) was not established in Phase 1/2 study LOXO-RET-17001. The highest assessed dosage in study LOXO-RET-17001 was 240 BID (n = 6)."
- **First:** MTD reached: no.

### 7. FDA dose statements and dose-comparison PMR — AGREE
- **Independent:** "FDA generally agrees with the Applicant's assessment of the 160 mg BID dosage regimen" (PDF p.115); no dose-comparison PMR (PMRs 3829-1 to 3829-9, PDF p.335–337).
- **First:** FDA view "Agreed"; PMR dose study 0.

### 8. Dose-lock point/date — DISAGREE
- **Independent:** Point stated, no lock date. Quote, PDF p.166: "A RP2D of 160 mg BID was selected by the Safety Review Committee (SRC) during Phase 1 of the study and has been used for all patients in the Phase 2 dose expansion phase." Protocol v5.0 (30 May 2018) records "RP2D of 160 mg BID was selected" (PDF p.172).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — AGREE
- **Independent:** Category 3 — Explicit endorsement (PDF p.115).
- **First:** "Agreed" view + PMR dose study 0 → Category 3 (inferred).

---

## 7. Talquetamab

### 1. RP2D — AGREE (with note)
- **Independent:** Two RP2Ds: 0.4 mg/kg subcutaneous (SC) weekly (step-up 0.01 and 0.06 mg/kg); 0.8 mg/kg SC once every 2 weeks (Q2W) (step-up 0.01, 0.06 and 0.3 mg/kg) (PDF p.27, p.112).
- **First:** 0.4 mg/kg weekly SC and 0.8 mg/kg Q2W SC (step-up 0.01/0.06 mg/kg).
- Note: first's step-up parenthetical lists only 0.01/0.06 mg/kg (the weekly regimen's); the Q2W regimen's third step-up dose of 0.3 mg/kg is not listed in first's RP2D field.

### 2. Per-dose PK — AGREE
- **Independent:** No per-dose Cmax/AUC values tabulated (PDF p.70).
- **First:** PK NO for all rows.

### 3. Per-dose response — DISAGREE
- **Independent, Phase 1 SC cohorts (PDF p.82):** 0.135 mg/kg weekly ORR 50%; 0.4 mg/kg weekly (RP2D) ORR 70.0%; 0.8 mg/kg Q2W (RP2D) ORR 63.6%; 0.8 mg/kg weekly ORR 72.7%; 1.2 mg/kg Q2W ORR 75.0%. Pooled Phase 1/2: 0.4 mg/kg weekly ORR 74.1%; 0.8 mg/kg Q2W ORR 73.1%. Registrational pooled (PDF p.27): 0.4 mg/kg weekly 73% (n=100); 0.8 mg/kg Q2W 73.6% (n=87).
- **First:** 0.4 mg/kg (Phase 1) ORR 71.4% (n=15, N=21) vs independent 70.0%; 0.4 mg/kg (RP2D) ORR 72.7% (n=104, N=143) vs independent pooled 74.1% / 73%; 0.8 mg/kg Q2W (Phase 1) ORR 69.4% (n=25, N=36) vs independent 63.6%; 0.8 mg/kg Q2W (RP2D) ORR 55.2% (n=80, N=145) vs independent pooled 73.1% / 73.6%.
- **Agreeing values:** 0.135 mg/kg weekly 50.0% (first n=4; independent gives no denominator); 0.8 mg/kg weekly 72.7%; 1.2 mg/kg Q2W 75.0%.
- Note: independent records responses observed at 0.045 mg/kg weekly (lowest active dose; no % given, PDF p.82); first records ORR NO for 0.045 mg/kg.

### 4. Per-dose DLT counts — AGREE
- **Independent:** One DLT (rash) in the 0.8 mg/kg Q2W SC cohort; 0 DLTs in the 0.4 mg/kg weekly cohort (PDF p.83).
- **First:** 0.4 mg/kg (RP2D) DLT 0; 0.4 mg/kg (Phase 1) DLT 0; 0.8 mg/kg Q2W (Phase 1) DLT 1 (0.8 mg/kg Q2W RP2D row NULL).

### 5. DLT window — AGREE
- **Independent:** NOT STATED.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** NOT STATED. The term "MTD" does not appear anywhere in the review (0 occurrences).
- **First:** MTD reached: not stated.

### 7. FDA dose statements and dose-comparison PMR — AGREE
- **Independent:** "FDA agrees that both proposed SC dosage regimens of talquetamab (i.e., 0.4 mg/kg QW and 0.8 mg/kg Q2W) are appropriate for the general population of adult patients with RRMM…" (PDF p.84); no dose-comparison PMR (PDF p.226).
- **First:** FDA view "Agreed"; PMR dose study 0.

### 8. Dose-lock point/date — AGREE
- **Independent:** NOT STATED (no lock date given).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — AGREE
- **Independent:** Category 3 — Explicit endorsement (PDF p.84).
- **First:** "Agreed" view + PMR dose study 0 → Category 3 (inferred).

---

## 8. Tarlatamab

### 1. RP2D — AGREE
- **Independent:** 10 mg IV Q2W, with a 1 mg IV step dose on Cycle 1 Day 1 (regimen "1/10 mg"). Source: PDF p.2; PDF p.85. Secondary RP2D: none (100 mg Q2W was a randomized comparator, not selected).
- **First:** 1 mg Day 1 -> 10 mg Day 8, Day 15, Q2W thereafter.

### 2. Per-dose PK — DISAGREE
- **Independent:** Steady-state values at the 10 mg regimen (PDF p.94, §6.2.1): "Following the proposed dosing regimen of 1 mg on day 1 and 10 mg on day 8, day 15, and Q2W thereafter, tarlatamab geometric mean trough values at steady state (cycle 2 day 15 predose) and peak serum concentrations at steady state (cycle 2 day 15, end of infusion) were 0.44 and 4.3 mg/mL, respectively" (units as printed). Appendix Tables 63/64/68 are image-only, so no per-dose Cmax/AUC values could be extracted from them.
- **First:** PK NO for all rows, including the 10 mg row.

### 3. Per-dose response — DISAGREE
- **Independent, pivotal Study 20200491 Part 1 prespecified interim analysis, investigator-assessed (PDF p.84):** 10 mg Q2W confirmed ORR 34.4% (95% CI 18.6–53.2), DCR 75.0%; 100 mg Q2W confirmed ORR 35.5% (95% CI 19.2–54.6), DCR 64.5%.
- **First:** 10 mg ORR 33.3% (n=8, N=27); 10 mg (Phase 2) ORR 41.4% (n=41, N=99); 100 mg ORR 19.7% (n=15, N=76); 100 mg (Phase 2) ORR 33.3% (n=29, N=87). 10 mg: 34.4% vs 33.3%; 100 mg: 35.5% vs 19.7% / 33.3%; first's 10 mg Phase 2 figure of 41.4% is not in the independent extraction.

### 4. Per-dose DLT counts — AGREE
- **Independent:** NOT FOUND — the terms "DLT" and "dose-limiting toxicity" occur 0 times in the review; no DLT counts, descriptions, or zero-DLT statement exist for any dose level.
- **First:** DLT count NULL for all rows.

### 5. DLT window — AGREE
- **Independent:** NOT STATED.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** Not achieved (within the evaluated dose range). Quote, PDF p.84: "from a safety and tolerability perspective, a maximal tolerated dose level was not achieved in the ongoing FIH Study 20160323, within the evaluated dose range."
- **First:** MTD reached: no.

### 7. FDA dose statements and dose-comparison PMR — AGREE
- **Independent:** "FDA agrees with the Applicant's position on dose selection of 1/10 mg based on efficacy and safety data from Studies 20200491 and 20160232" (PDF p.85); no dose-comparison PMR (PDF p.262).
- **First:** FDA view "Agreed"; PMR dose study 0.

### 8. Dose-lock point/date — DISAGREE
- **Independent:** STATED (dated). Quote, PDF p.42: "On October 5, 2022, the Applicant submitted a rationale for recommended Phase 2 dose document for FDA review. On November 9, 2022, FDA agreed with the Applicant's rationale/proposal that the tarlatamab 10 mg dose appeared acceptable as the dose to be continued for further evaluation." Selection followed the prespecified interim analysis of Part 1 of Study 20200491 comparing 10 mg vs 100 mg (PDF p.84).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — AGREE
- **Independent:** Category 3 — Explicit endorsement (PDF p.85).
- **First:** "Agreed" view + PMR dose study 0 → Category 3 (inferred).

---

## 9. Trastuzumab deruxtecan

### 1. RP2D — AGREE
- **Independent:** 5.4 mg/kg IV once every 3 weeks (Q3W). Source: PDF p.76; PDF p.111. Secondary RP2D: none (6.4 mg/kg was a tested comparator, not a second RP2D).
- **First:** 5.4 mg/kg IV Q3W.

### 2. Per-dose PK — AGREE
- **Independent:** 5.4 mg/kg Q3W only (steady state, popPK-derived): Cmax 122 µg/mL, AUC0-21days 735 µg·h/mL (PDF p.89). No per-dose values at other levels.
- **First:** 5.4 mg/kg Cmax 122.0, AUC 735.0 (0-21d, steady state).

### 3. Per-dose response — DISAGREE (partial)
- **Agreeing values — all other levels match exactly.** Independent, Table 9 (PDF p.82), HER2-positive pooled dose–response: 0.8 mg/kg 0/2 (0%); 1.6 mg/kg 1/1 (100%); 3.2 mg/kg 0/0 (0%); 6.4 mg/kg 67/100 (67%); 7.4 mg/kg 17/21 (81%); 8.0 mg/kg 1/2 (50%). First's rows match each of these (0.0% n=0; 100.0% n=1; 0.0% n=0; 67.0% n=67; 81.0% n=17; 50.0% n=1).
- **Disagreeing — 5.4 mg/kg only.** Independent, Table 9 (PDF p.82): 5.4 mg/kg 132/211 (63%). First's 5.4 mg/kg rows: 51.0% (n=26); Phase 2 60.3% (n=111); pooled 58.3% (n=137). The 63% (132/211) figure does not appear in the first extraction, and the first extraction's 51.0% / 60.3% figures do not appear in the independent extraction. (First's pooled 58.3% matches the independent reviewer's pivotal 58.3%, PDF p.76.)

### 4. Per-dose DLT counts — AGREE
- **Independent:** NOT FOUND — the terms "DLT" and "dose-limiting toxicity" occur 0 times in the review; no DLT counts, descriptions, or zero-DLT statement exist for any dose level.
- **First:** DLT count NULL for all rows.

### 5. DLT window — AGREE
- **Independent:** NOT STATED.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** Not reached. Quote, PDF p.89: "In Study J101, the MTD of fam-trastuzumab deruxtecan as a single-agent treatment in patients with HER2+ expressing BC was not reached at the dose range of 0.8 to 8.0 mg/kg Q3W."
- **First:** MTD reached: no.

### 7. FDA dose statements and dose-comparison PMR — AGREE
- **Independent:** "The proposed fam-trastuzumab deruxtecan dosing regimen of 5.4 mg/kg given by intravenous infusion over 90 minutes is acceptable for approval from a clinical pharmacology perspective" (PDF p.76); "unclear whether lower doses may maintain efficacy while reducing the risks of fam-trastuzumab deruxtecan" (PDF p.82); no dose-comparison PMR (PDF p.222).
- **First:** FDA view "Not determined", quoting the same "unclear whether lower doses may maintain efficacy while reducing the risks" language; PMR dose study 0.

### 8. Dose-lock point/date — AGREE
- **Independent:** NOT STATED (no lock date given).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — DISAGREE (unmapped — coordinator to adjudicate)
- **Independent:** Category 3 — Explicit endorsement. Reasoning: the "unclear whether lower doses may maintain efficacy" remark (PDF p.82) is an uncertainty about untested lower doses, not a statement that the selected dose may not be optimized; no dose-comparison PMR exists.
- **First:** assigns no D14 category in the file. Its FDA-view label is "Not determined" ("minimal effective dose not determined (only 3 HER2-positive patients below 5.4 mg/kg)"), with PMR dose study 0. That label does not map unambiguously onto the 1–4 scheme, so agreement with Category 3 cannot be confirmed from the first extraction as written.

---

## 10. Vorasidenib

### 1. RP2D — DISAGREE
- **Independent:** RP2D 40 mg orally once daily (QD), formulation F2 (film-coated commercial formulation) (printed p.112). History: 50 mg QD using formulation F1 was selected as the starting dose for the pivotal study; 40 mg QD F2 was substituted on relative bioavailability (printed pp.90, 112). Secondary RP2D: pediatric (12 to <17 years) 40 mg QD for body weight ≥40 kg; 20 mg QD for body weight <40 kg (printed p.136).
- **First:** RP2D "50 mg QD (F1 formulation; approved label dose 40 mg QD F2)" — names 50 mg QD (F1) as the RP2D, with the approved label dose noted parenthetically. The pediatric secondary RP2D is not recorded in the first extraction's RP2D field.

### 2. Per-dose PK — DISAGREE (partial)
- **Agreeing part.** Independent: 10 mg QD AUC0-10hr 230 hr·ng/mL (printed p.111); steady state, 40 mg (F2), Cmax 133 ng/mL, AUCss 1,987.6 hr·ng/mL (printed p.116). First: 10 mg QD AUC 0.23 (0-10h); 40 mg QD (Phase 3) Cmax 0.133, AUC 1.988 (0-24h AUCss, steady state). Same values in µg units.
- **Disagreeing part — 300 mg QD.** First records 300 mg QD PK YES: Cmax 0.493, AUC 3.984 (0-10h, C1D15, steady state by C1D15). Independent states no per-dose values are given for 25, 100, 200 or 300 mg QD (printed p.111: exposures "correspondingly increased for the higher dose groups (up to 300 mg QD)" — no per-dose values).
- **Disagreeing part — 50 mg single-dose values.** Independent (printed p.116) records single-dose 50 mg values: fasted Cmax 75.4 ng/mL, AUC0-t 2,810 hr·ng/mL; fed (low-fat) Cmax 177 ng/mL, AUC0-t 3,800 hr·ng/mL. First's 50 mg QD rows are PK NO.

### 3. Per-dose response — DISAGREE
- **Independent:** "No per-dose ORR is given. Efficacy in glioma is assessed by PFS and by tumor 2-HG suppression, not ORR." Per-dose pharmacodynamic response, perioperative Study AG120-881-C-001 (printed p.112): 10 mg QD median reduction in tumor 2-HG 63.5% (95% CI 22.2–88.4%); 50 mg QD 92.6% (95% CI 76.1–97.6%).
- **First:** per-dose ORR rows: 10 mg QD 0.0% (n=0); 10 mg QD (C001) 37.5%; 25 mg QD 100.0% (n=1); 50 mg QD (RP2D) 0.0% (n=0); 50 mg QD (C001) 50.0%; 100 mg QD 28.6% (n=2); 200 mg QD 16.7% (n=1). The first extraction records per-dose ORR values where the independent extraction records none; the independent extraction's 2-HG values (63.5% at 10 mg, 92.6% at 50 mg) are absent from the first extraction.

### 4. Per-dose DLT counts — DISAGREE
- **Independent:** DLT type identified, but no numerical counts per dose level. "Elevation of liver transaminases was identified as a DLT at dose levels ranging from 100 to 300 mg QD F1" (printed p.111). "Dose limiting toxicities (DLTs); Grade 2 or higher liver transaminase (ALT and AST) elevations observed in the 100 mg QD cohort that required dosage modifications" (printed p.119). "No numerical DLT counts per dose level are given anywhere in the review (no n per level, no total DLT count)."
- **First:** DLT count 1 at 200 mg QD; NULL at 100 and 300 mg QD and all other rows.

### 5. DLT window — AGREE
- **Independent:** NOT STATED.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** Not established. Quote, printed p.119: "The MTD was not established in subjects with advanced hematological malignancies (Study AG881-C-001) or subjects with solid tumors including glioma (Study AG881-C-002)." Also printed p.90: "The maximum tolerated dosage (MTD) was not reached…"
- **First:** MTD reached: no.

### 7. FDA dose statements and dose-comparison PMR — DISAGREE (partial)
- **PMR — agrees:** no dose-comparison PMR. Independent: executive summary (printed p.27) lists safety/carcinogenicity/hepatic-impairment PMRs only. First: PMR dose study 0.
- **FDA statements — disagree (different statements captured).** Independent's §7 centers on: "FDA does not agree with the applicant proposed [REDACTED (b)(4)] dosing [REDACTED (b)(4)]" (printed pp.112, 135) and FDA's agreement with the pediatric body-weight cut-off dosing (printed p.136). First's FDA view centers on the p.120 caveat: "The exposure-response relationship and time course of pharmacodynamic response for the safety and effectiveness of vorasidenib have not been fully characterized" and "E-R for efficacy 'inconclusive given the narrow range and a large variability of exposures at 40 mg QD' and flat at 40 mg QD." Each extraction omits the other's key statement.

### 8. Dose-lock point/date — AGREE
- **Independent:** NOT STATED (no lock date given).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — DISAGREE (unmapped — coordinator to adjudicate)
- **Independent:** Category 4 — No documented concern. Reasoning (documented in the independent extraction): no readable FDA statement affirmatively endorses the 40 mg QD adult dose, and no readable statement says the dose may not be optimized; the one direct statement — "FDA does not agree with the applicant proposed [redacted] dosing" (printed pp.112, 135) — has a redacted subject and cannot be characterized; no dose-comparison PMR exists.
- **First:** assigns no D14 category in the file. Its FDA-view label is "Accepted with caveat", quoting "not been fully characterized" E-R language. That label does not map unambiguously onto the 1–4 scheme: the "not fully characterized" language resembles Category 2's "exposure–response basis not characterized" criterion, while the independent reviewer records Category 4.

---

## 11. Zanubrutinib

### 1. RP2D — AGREE
- **Independent:** 160 mg orally twice daily (BID); 320 mg orally once daily (QD) is an approved alternative starting dose (same 320 mg total daily dose) (PDF p.15, p.47, p.57).
- **First:** 160 mg BID or 320 mg QD.

### 2. Per-dose PK — DISAGREE (partial)
- **Agreeing part — §6.2.1 steady-state values identical.** Independent (PDF p.50): 160 mg BID Cmax 314 ng/mL, AUC 2,295 ng·h/mL; 320 mg QD Cmax 543 ng/mL, AUC 2,180 ng·h/mL. First: 160 mg BID Cmax 0.314, AUC 2.295; 320 mg QD Cmax 0.543, AUC 2.18 (0-24h, steady state).
- **Disagreeing part — Appendix Table 64 per-dose values.** Independent (PDF p.172) additionally records multiple-dose patient values: 40 mg QD Cmax 79 / AUC 339; 80 mg QD 179 / 595; 160 mg QD 390 / 1,277; 320 mg QD 608 / 2,279; 160 mg BID 344 / 1,195 (ng/mL; ng·hr/mL), plus single-dose healthy-volunteer values. The first extraction has no rows for 40/80/160 mg QD and records none of these Table 64 values.

### 3. Per-dose response — AGREE
- **Independent:** 160 mg BID (n=14) ORR 12/14 (85.7%); 320 mg QD (n=18) ORR 15/18 (83.3%) (PDF p.53, Table 3); Study BGB-3111-206, 160 mg BID (n=86), ORR 83.7% (PDF p.46).
- **First:** 160 mg BID ORR 85.7% (n=12); 160 mg (Phase 2) ORR 83.7% (n=72); 320 mg QD ORR 83.3% (n=15). All match.

### 4. Per-dose DLT counts — AGREE
- **Independent:** NOT FOUND in the review; no DLT counts per dose level, no DLT descriptions, no zero-DLT statement (PDF pp.66, 85–87, 89).
- **First:** DLT count NULL for all rows.

### 5. DLT window — AGREE
- **Independent:** NOT STATED. DLTs were assessed "by the end of Cycle 1" (PDF p.85), but the review never states the cycle length for Study AU-003; the only "28-day cycles" statement concerns a different study, BGB-3111-206 (PDF p.69), so no window can be derived.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** Not reached. Quote, PDF p.50: "The MTD was not reached. Zanubrutinib total daily dose of up to 320 mg orally (administered as either 160 mg twice daily or 320 mg once daily) were evaluated in patients with B-cell malignancies…"
- **First:** MTD reached: no.

### 7. FDA dose statements and dose-comparison PMR — AGREE
- **Independent:** "Yes. The proposed zanubrutinib dose of 160 mg BID resulted in a high ORR and durable responses in patients with MCL who have received at least one prior therapy. In addition, a dosing regimen of 320 mg QD is an appropriate alternative starting dose for the general patient population…" (PDF p.57); no dose-comparison PMR (PDF p.134–135).
- **First:** FDA view "Agreed", quoting the same passage; PMR dose study 0.

### 8. Dose-lock point/date — AGREE
- **Independent:** NOT STATED (no lock date given).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — AGREE
- **Independent:** Category 3 — Explicit endorsement (PDF p.57).
- **First:** "Agreed" view + PMR dose study 0 → Category 3 (inferred).

---

## 12. Zenocutuzumab

### 1. RP2D — AGREE
- **Independent:** 750 mg IV every 2 weeks (Q2W). Source: PDF p.91–92; PDF p.119. Secondary RP2D: none.
- **First:** 750 mg IV Q2W.

### 2. Per-dose PK — AGREE
- **Independent:** No per-dose Cmax/AUC table in the review (PDF p.93, p.95, p.100, p.292).
- **First:** PK NO for all rows.

### 3. Per-dose response — DISAGREE (partial)
- **Independent:** No ORR by dose level for the dose-escalation cohorts. At RP2D 750 mg Q2W (eNRGy, BICR-assessed, previously treated): NSCLC ORR 33% (21/64) (PDF p.165); PDAC ORR 40% (12/30) (PDF p.24).
- **First:** 750 mg Q2W NSCLC ORR 33.3% (n=25), N=99; PDAC ORR 41.4% (n=12), N=39.
- PDAC responder count agrees (12) but % differs (41.4% vs 40%) with different denominators; NSCLC responder count differs (25 vs 21) with different denominators (99 vs 64); the % difference there (33.3% vs 33%) is rounding only.

### 4. Per-dose DLT counts — AGREE
- **Independent:** 0 DLTs in all nine Q3W dose-escalation cohorts: 0 at 40 mg (N=1), 80 mg (N=2), 160 mg (N=1), 240 mg (N=3), 360 mg (N=3), 480 mg (N=3), 600 mg (N=6), 750 mg (N=6), 900 mg (N=3) — total 0/28 (PDF p.167). No DLT counts for 400 mg Q1W, 750 mg Q3W expansion, or 750 mg Q2W.
- **First:** DLT 0 at each of the nine Q3W levels (40, 80, 160, 240, 360, 480, 600, 750, 900 mg); NULL for 400 mg Q1W, 750 mg Q3W, and 750 mg Q2W rows. Exact match.

### 5. DLT window — AGREE
- **Independent:** NOT STATED.
- **First:** DLT window (days): NULL.

### 6. MTD — AGREE
- **Independent:** Not reached. Quote, PDF p.91: "Zenocutuzumab monotherapy was studied over a dose range of 40 to 900 mg Q3W, at 400 mg Q1W (with 800 mg loading dose) and 750 mg Q2W, and the maximum tolerated dose (MTD) was not reached." Also PDF p.96.
- **First:** MTD reached: no.

### 7. FDA dose statements and dose-comparison PMR — DISAGREE (partial)
- **PMR — agrees:** no dose-comparison PMR. Independent: PMRs §13 (PDF p.253–254). First: PMR dose study 0.
- **FDA statements — disagree.** Independent quotes PDF p.91: "although there is a lack of dosage optimization in the current proposed patient population, the recommended dosage of zenocutuzumab in the proposed patient population is acceptable based on the review considerations described below." First's FDA view — "The FDA generally agrees with the Applicant's dose selection"; 750 mg Q2W "supported by a clinically meaningful overall response rate, duration of response, and no positive trends in ER relationships for safety"; nonclinical RO caveat — omits the p.91 "lack of dosage optimization" language entirely.

### 8. Dose-lock point/date — AGREE
- **Independent:** NOT STATED (no lock date or end-of-escalation vs after-expansion statement found).
- **First:** Dose-lock point: not stated; date: NULL.

### 9. D14 FDA verdict category — DISAGREE
- **Independent:** Category 2 — Explicit optimization concern. Determining quote, PDF p.91: "although there is a lack of dosage optimization in the current proposed patient population, the recommended dosage of zenocutuzumab in the proposed patient population is acceptable…" Per the priority rule, the explicit optimization concern outranks the accompanying endorsement.
- **First:** "Agreed" view + PMR dose study 0 → Category 3 (inferred).

---

## Cross-cutting observations (for the coordinator; no adjudication)

1. **Repotrectinib DLT window — flagged.** Days agree (28 = 28). Independent classifies the window **DERIVED** (first-cycle DLTs, PDF p.106, + 28-day cycles, PDF p.96/p.191). The first extraction records "DLT window (days): 28" with **no** stated / derived / not stated classification label in the file provided, so the classification cannot be confirmed as agreeing from the files as written.
2. **Field 9 inference limit.** The first-extraction file assigns no D14 category. Categories for 10 programs were inferred from its FDA-view label + PMR flag; for trastuzumab deruxtecan ("Not determined") and vorasidenib ("Accepted with caveat") the labels do not map cleanly onto the 1–4 scheme and were left unmapped.
3. **Most frequent disagreement: per-dose PK and per-dose response (6 each).** The usual pattern is one extraction capturing an additional set of values the other omits (e.g. single-dose PK at ripretinib; Table 64 per-dose PK at zanubrutinib; AUCtau at revumenib; steady-state trough/peak at tarlatamab; 300 mg values at vorasidenib), or different analysis populations/cutoffs for the same dose (talquetamab, tarlatamab, trastuzumab deruxtecan 5.4 mg/kg, zenocutuzumab).
4. **Dose-lock point (field 8) disagrees in 3 programs** (pralsetinib, selpercatinib, tarlatamab): the independent reviewer records the lock point as stated (end of escalation / SRC selection / dated Oct–Nov 2022 FDA agreement) where the first extraction records "not stated". All three concern the *point*, not a date; both extractions agree no lock *date* exists except tarlatamab, where the independent reviewer gives the Oct 5 / Nov 9, 2022 dates (PDF p.42).
5. **FDA optimization-concern language missed in the first extraction in 3 programs** (revumenib PDF p.273; zenocutuzumab PDF p.91; repotrectinib "optimal dose" misattributed to FDA rather than the Applicant, PDF p.84 vs p.248). These drive the field 7 and field 9 disagreements for those programs.
6. **Vorasidenib has the most disagreements (6 of 9 fields)** — RP2D framing (50 mg F1 vs 40 mg F2), PK (300 mg and 50 mg single-dose values), response (per-dose ORR vs 2-HG only), DLT counts (1 at 200 mg vs none given), FDA statements (redacted disagreement vs p.120 E-R caveat), and D14 category (4 vs unmapped "Accepted with caveat").
7. **Cleanest agreement:** DLT counts (11/12), DLT window (11/12), MTD (11/12). The single MTD disagreement is sotorasib (independent: NOT STATED; first: not reached). The single DLT-count disagreement is vorasidenib.
