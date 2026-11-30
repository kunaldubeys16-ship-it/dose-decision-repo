# Independent Extraction — Reviewer B (Second Reviewer)
## Dose-Decision Audit of FDA-Approved Oncology Drugs

**Reviewer:** Reviewer B (independent second reviewer)
**Date:** 2026-11-30
**Method:** Extraction from the FDA multidisciplinary review documents ONLY (PDF + derived .txt in `~/workspace/research_notes/proceed-kill-timing-db/fda-reviews/`). The first extraction, the case-study database, extraction notes, CSVs, analysis and manuscript folders, and the design document were NOT opened. No web searching was done for doses.
**Page convention:** "PDF p." = page number of the PDF file (1 = cover). The review's own printed page number is typically PDF p. − 1. Where a figure/table note is font-garbled in the text extraction, the decoded reading is noted.
**DLT-window classification:** STATED = the review explicitly gives the window length; DERIVED = length only inferable by combining facts (e.g. "first-cycle DLTs" + a stated cycle length); NOT STATED = neither.
**FDA verdict categories (priority order):** 1 = Dose-comparison requirement (PMR/PMC requiring a dose-comparison or dose-optimization study); 2 = Explicit optimization concern (FDA states dose may not be optimized / optimality not determined / exposure–response basis not characterized, no dose-comparison requirement); 3 = Explicit endorsement (FDA affirmatively states dose/regimen acceptable, appropriate, supported, or optimal); 4 = No documented concern.

---

## 1. Sotorasib (LUMAKRAS) — NDA 214665

**Source:** `sotorasib-NDA214665-multidiscipline-review.pdf` (269 pp.) / `sotorasib-review.txt`. Study 20170543 (CodeBreaK 100), Phase 1/2, KRAS G12C-mutated solid tumors; approved indication NSCLC after ≥1 prior systemic therapy. Approved dose 960 mg orally once daily.

### 1. RP2D
- **Value:** 960 mg orally once daily (QD).
- **Source:** PDF p.18 (Summary): "the recommended phase 2 dose (RP2D) of 960 mg daily in the dose expansion portion of the Study 20170543"; PDF p.114: "Subjects in phase 2 were treated with sotorasib monotherapy at 960 mg QD, the recommended phase 2 dose identified in phase 1."
- **Secondary RP2D:** None for a different population/schedule stated in the review. Combination-therapy starting dose was planned at 720 mg with a maximum of 960 mg (PDF p.115, Figure 9 footnote c) — a planned combination dose, not a second RP2D.
- **Dose levels tested (monotherapy, Phase 1):** 180, 360, 720, 960 mg QD (PDF p.114).

### 2. Per-dose PK
Steady-state (Day 8) PK, Phase 1 Part 1A, fasted — geometric mean (arithmetic mean, CV%) — PDF p.93 (Table "Sotorasib Steady-State PK Parameters"):

| Dose (mg QD) | N | tmax median hr (range) | Cmax µg/mL (geom. mean) | AUC0-24h hr·µg/mL (geom. mean) | t1/2,z hr mean (SD) |
|---|---|---|---|---|---|
| 180 | 6 | 0.73 (0.50–1.2) | 6.44 (7.63, 67%) | 31.7 (40.8, 89%) | 5.13 (1.99) |
| 360 | 24 | 1.0 (0.50–4.0) | 6.31 (7.33, 43%) | 38.9 (43.7, 49%) | 5.53 (1.84) |
| 720 | 11 | 1.1 (0.53–4.0) | 5.45 (6.76, 50%) | 42.1 (48.5, 49%) | 4.75 (1.16) |
| 960 | 24 | 1.1 (0.22–6.5) | 5.39 (6.82, 65%) | 32.4 (42.3, 75%) | 5.07 (1.08) |

- **Day/state:** Day 8, fasted (table footnote: "Day 8, Phase 1 Part 1A (fasted)"). Exposures "less than dose proportional in the dose range of 180 to 960 mg. No accumulation was observed" (PDF p.98).
- **Dose levels with PK data:** All four (180, 360, 720, 960 mg). **Dose levels with no PK data:** None among tested monotherapy doses.
- **Single-dose-only PK:** No — the table is steady-state Day 8. Day 1 PK values are not tabulated per dose in the review as extracted; food-effect data are single-dose studies (360 mg in healthy subjects: AUC +38% fed vs fasted, Cmax similar; 960 mg in patients: AUCinf +25% fed; PDF p.90, p.96).
- **Fed/fasted:** Dosing "with or without food" (cover dosing regimen, PDF p.2).

### 3. Per-dose response (ORR, NSCLC, fasted, monotherapy)
PDF p.93 (table under §6.2.2.1):

| Dose | N | ORR n (%) | 95% CI |
|---|---|---|---|
| 180 mg QD, Phase 1 | 3 | 1 (33.3%) | (0.8, 90.6) |
| 360 mg QD, Phase 1 | 16 | 4 (25.0%) | (7.3, 52.4) |
| 720 mg QD, Phase 1 | 6 | 3 (50.0%) | (11.8, 88.2) |
| 960 mg QD, Phase 1 | 34 | 16 (47.1%) | (29.8, 64.9) |
| 960 mg QD, Phase 2 | 123 | 46 (37.4%) | (28.8, 46.6) |

- FDA: "No clear dose-response relationship for ORR was observed across the tested doses (from 180 mg to 960 mg)" (PDF p.99–100). Lower-dose combined N=24 vs 960 mg N=187 in the exposure–response dataset (PDF p.99).
- **Dose levels with response data:** All four. **Without:** None among tested doses.

### 4. Per-dose DLT counts
- **NOT FOUND in the review.** A full-text search for "DLT"/"dose-limiting toxicity" returns only the glossary (PDF p.15), the Figure 9 schema note (PDF p.115), a schedule-of-assessments footnote (PDF p.124), and a protocol-amendment mention (PDF p.122: amendment of "the DLT definitions"). No per-dose DLT counts, no DLT descriptions, and no statement of zero DLTs are given anywhere in the review.
- **Dose levels with DLT data:** None. **Without DLT data:** 180, 360, 720, 960 mg (all).

### 5. DLT window
- **Classification: STATED — 21 days.**
- **Quote:** Figure 9 note, PDF p.115: "Note: The DLT evaluation period was 21 days." (The text extraction renders this sentence in a garbled font encoding — "dŚĞ Ě>d ĞǀĂůƵĂƚŝŽŶ ƉĞƌŝŽĚ ǁĂƐ Ϯϭ ĚĂǇƐ" — which decodes character-for-character to "The DLT evaluation period was 21 days"; the surrounding words "Note:" and "Additional subjects could be enrolled…" decode identically, confirming the reading.)
- No other DLT-window statement found.

### 6. MTD
- **NOT STATED.** The review never states an MTD value, never states that the MTD was not reached, and never states that no MTD was identified. "MTD" appears only as a glossary entry and in Figure 9/11 footnotes ("treated at the MTD or RP2D", PDF p.115; Figure 11 note, PDF p.117).

### 7. FDA dose statements (verbatim)
- PDF p.99–100 (FDA's Assessment, §6.3.2.1): "FDA generally agrees with the Applicant's position that the proposed 960 mg QD dose is a safe and effective dose. However, FDA does not consider the 960 mg QD dosage to be optimized. The exposure-response (E-R) analysis for efficacy is inconclusive due to the confounding factor of baseline disease status impacting both sotorasib PK and efficacy. … No clear dose-response relationship for ORR was observed across the tested doses (from 180 mg to 960 mg). Given the comparable systemic exposure over the sotorasib dose range of 180 mg to 960 mg QD and observed clinical response in lower dose groups, a lower dose than 960 mg could maintain the same anti-tumor activity as that observed at the 960 mg dose while improving drug tolerability … Therefore, a PMR for a dose optimization study that compares the efficacy and safety of a lower dose of sotorasib to the 960 mg dose is warranted."
- PDF p.100 (§6.3.2.2, FDA's Assessment): "FDA generally agrees with the Applicant's position that the proposed dosing regimen is effective and tolerable in the indicated patient population. However, a dose optimization study that compares the safety and efficacy of a lower dose vs. the 960 mg QD dose is required as a PMR."
- PDF p.20 (Executive Summary): "the current dose (960 mg QD) may not be optimized, requiring the conduct of a post-marketing dose optimization study."
- PDF p.88 (§6.2.2.1): "a post-marketing requirement (PMR) will be issued for the Applicant to conduct a dose optimization study to investigate a lower sotorasib dosage that may provide comparable efficacy with improved safety (especially local GI tolerability) as compared to the 960 mg dose."
- **PMR — dose comparison:** **PMR 2** (PDF p.215–216): "Conduct a multicenter, randomized clinical trial to further characterize serious adverse events, including gastro-intestinal toxicity and compare the safety and efficacy of sotorasib 960mg daily versus a lower daily dose in patients with locally advanced or metastatic, KRAS G12C mutated, non-small cell lung cancer who have received at least one prior systemic therapy." Rationale (PDF p.215–216): "a dose optimization study should be conducted as a PMR to investigate a lower dosage that may provide comparable efficacy with improved safety as compared to 960 mg dose." (Final report submission 02/2023.)

### 8. Dose-lock point/date
- **NOT STATED** (no lock date given). The review states the DLRT "was responsible for reviewing data in the dose expansion phase to confirm the RP2D and determine the benefit/risk of proceeding to the phase 2 part of the study" (PDF p.117, Figure 11 note), i.e. the RP2D was confirmed after dose-expansion data were reviewed — but no date or explicit "locked at end of escalation vs after expansion" statement is given.

### D14 FDA verdict category
- **Category 1 — Dose-comparison requirement.**
- **Determining quote:** PMR 2 (PDF p.215): "compare the safety and efficacy of sotorasib 960mg daily versus a lower daily dose" — a randomized dose-comparison trial required as a PMR; reinforced by "FDA does not consider the 960 mg QD dosage to be optimized" (PDF p.99).

---

## 2. Pralsetinib (GAVRETO) — NDA 213721

**Source:** `pralsetinib-213721-multidiscipline-review.pdf` (293 pp.) / `pralsetinib-review.txt`. Study BLU-667-1101 (ARROW), Phase 1/2 first-in-human dose-escalation + multicohort expansion; approved indication RET fusion-positive NSCLC. Approved dose 400 mg orally once daily on an empty stomach.

### 1. RP2D
- **Value:** 400 mg orally once daily (QD), fasted (no food ≥2 h before and ≥1 h after).
- **Source:** PDF p.2 (Dosing Regimen); PDF p.124 (§8.1.1, Dose Selection): "Based on the overall data from Phase 1, a pralsetinib dose of 400 mg QD was determined to be the recommended starting dose for Phase 2." PDF p.92 (§6.2.2.1): "the recommended dose of pralsetinib … is 400 mg QD."
- **Secondary RP2D:** None.
- **Dose levels tested (Phase 1):** QD 30, 60, 100, 200, 300, 400, 600 mg; BID 100/100 mg and 200/100 mg (PDF p.122, Figure 3 footnote a/b; PDF p.124).

### 2. Per-dose PK
- **No per-dose Cmax/AUC table is given in the review.** PK is summarized only at the 400 mg QD dose (PDF p.87–88):
  - Median Tmax 4 h after single-dose administration and at steady state (NSCLC patients).
  - Mean t1/2 14.7 h (single dose) and 22.2 h (steady state, 400 mg QD); geometric mean CL/F 9.10 L/h at steady state; geometric mean Vz/F 228 L (single dose) and 268 L (steady state).
  - Steady-state geometric mean Cmax 2090 ng/mL (QTc subset, PDF p.100).
  - Clinical AUC at the 400 mg human dose: 43,900 ng·hr/mL (PDF p.43, toxicology section; AUC interval not specified there).
  - Steady state reached after 3–5 days; minor accumulation (<2-fold) at steady state.
  - Dose proportionality: "Dose-dependent increases in systemic exposure were observed over the dose range of 60 to 600 mg in patients with NSCLC (Study BLU-667-1101), but dose proportionality could not be concluded due to low numbers of patients receiving doses other than 400 mg" (PDF p.88).
  - Food: high-fat meal increased Cmax by 104% and AUC0–∞ by 122% vs fasted (Study BLU-667-0101; PDF p.92 / p.88).
- **Dose levels with per-dose PK values:** None (no dose level has tabulated Cmax/AUC). **Without:** 30, 60, 100, 200, 300, 400, 600 mg QD and both BID levels.
- **Single-dose vs steady-state:** Both single-dose and steady-state values are given, but only for 400 mg QD.

### 3. Per-dose response
- **No per-dose ORR is given.** Efficacy is reported only at the RP2D (400 mg QD): ORR 57% (95% CI 46–68%; n=87) in platinum-pretreated RET fusion-positive NSCLC and 70% (95% CI 60–86%; n=27) in treatment-naïve patients (PDF p.102, FDA's Assessment §6.3.2.2; also PDF p.18).
- A tumor-kinetics analysis "indicated that the overall relative reduction in tumor size appeared to correlate with the starting dose of pralsetinib and the adherence rate. Patients who started on a 400 mg QD dose with an adherence of ≥ 90% had the greatest and most sustained percentage reduction in tumor size" (PDF p.104) — no per-dose ORR numbers.
- **Dose levels with response data:** 400 mg QD only. **Without:** 30, 60, 100, 200, 300, 600 mg QD and both BID levels.

### 4. Per-dose DLT counts
- **NOT FOUND in the review.** "DLT" appears only in the glossary (PDF p.13), in dose-modification instructions (PDF p.124–125: patients who experienced a DLT interrupted dosing until resolution to Grade ≤1), and in an exclusion criterion (PDF p.132: neutrophil growth factor "throughout Cycle 1 (unless patient experienced DLT of neutropenia)"). No DLT counts per dose level, no DLT descriptions by dose, and no statement of zero DLTs.
- **Dose levels with DLT data:** None. **Without:** All tested levels.

### 5. DLT window
- **Classification: NOT STATED.**
- No sentence in the review states a DLT observation/evaluation window, and no DLT definition is reproduced. The review implies a cycle is 28 days ("SD lasting for ≥ 4 cycles (i.e., 16 weeks if 28 days in [a cycle])", PDF p.154), but no statement ties DLT assessment to Cycle 1 or to any number of days, so the window cannot even be derived from the text — there is no "first-cycle DLT" premise to combine with the cycle length.

### 6. MTD
- **Identified: 400 mg QD.**
- **Quote (FDA's Assessment, PDF p.92, §6.2.2.1):** "The proposed dosing regimen was the maximum tolerated dose (MTD) in the dose finding phase of Study BLU-667-1101 (n=62)." Repeated at PDF p.102 (§6.3.2.2): "The proposed dosing regimen was identified as the MTD in the dose finding phase of Study BLU-667-1101 (n=62)."
- Also PDF p.82: the registrational trial "determined the maximum tolerated dose (MTD) in the dose-escalation phase."

### 7. FDA dose statements (verbatim)
- PDF p.92 (FDA's Assessment, §6.2.2.1): "FDA generally agrees with the Applicant's position on the recommended dosing regimen, i.e., the 400 mg QD dosing regimen administered at least 1 hour before and at least 2 hours after a meal. The proposed dosing regimen was the maximum tolerated dose (MTD) in the dose finding phase of Study BLU-667-1101 (n=62)."
- PDF p.102 (FDA's Assessment, §6.3.2.2): "FDA generally agrees with the Applicant's position. The proposed dosing regimen was identified as the MTD in the dose finding phase of Study BLU-667-1101 (n=62)."
- Applicant's position agreed with (PDF p.107, §6.3.2.2): "Yes, the proposed dosing regimen is appropriate for the general patient population for which the indication is being sought."
- Exposure–response (PDF p.100/102): "Exposure-response analyses in patients with NSCLC revealed no relevant or consistent relationships between increasing pralsetinib exposure and efficacy or safety endpoints" — stated without any dose-optimization concern.
- **PMR — dose comparison:** None. PMRs (PDF p.247–249) are: PMR 3916-1 (confirmatory efficacy trial), PMR 3916-(4)(b) (GI perforation/fistula characterization), and clinical-pharmacology PMRs 3916-3 through 3916-8 (drug-interaction studies, PBPK modeling, hepatic impairment). No dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **STATED as to point, no date:** "Phase 1 ran until the RP2D was determined, at which point Phase 2 was initiated" (PDF p.121). I.e. RP2D determined at end of dose escalation, before Phase 2 expansion. No lock date is given.

### D14 FDA verdict category
- **Category 3 — Explicit endorsement.**
- **Determining quote:** FDA's Assessment, PDF p.92: "FDA generally agrees with the Applicant's position on the recommended dosing regimen, i.e., the 400 mg QD dosing regimen…" (the Applicant's position being that the dose "is expected to provide adequate exposure … accompanied by an acceptable safety profile," PDF p.92). No dose-comparison PMR and no optimization-concern language appear in the review.

---

## 3. Repotrectinib (AUGTYRO) — NDA 218213

**Source:** `repotrectinib-218213-multidiscipline-review.pdf` (253 pp.) / `repotrectinib-review.txt`. Study TPX-0005-01 (TRIDENT-1), Phase 1/2 first-in-human; approved indication ROS1-positive NSCLC. Approved dose 160 mg orally once daily for 14 days, then 160 mg twice daily.

### 1. RP2D
- **Value:** 160 mg orally once daily for 14 days, then increase to 160 mg twice daily (BID) from Day 15 if tolerated, with or without food.
- **Source:** PDF p.73 (§6.2.2.1, Applicant's Position, agreed by FDA): "The RP2D was selected as 160 mg QD for 14 days and with the potential to titrate up to BID on Day 15, if tolerated, since the majority of the CNS-related AEs were reported within the first 14 days." FDA's Assessment (same page): "FDA generally agrees with the Applicant's position that the proposed dosage of repotrectinib 160 mg QD for 14 days then increase to 160 mg BID, is supported by a favorable efficacy-safety profile in TRIDENT-1 Phase 2…"
- **Secondary RP2D:** None. Note the Phase 1c titration regimen evaluated was 160 mg QD for **7 days** followed by 160 mg BID (PDF p.73) — the RP2D lengthened the QD lead-in to 14 days.
- **Dose levels tested (Phase 1):** QD doses ranging from 40 mg to 240 mg QD and BID doses ranging from 160 mg to 200 mg BID (PDF p.73–74). Individual intermediate dose levels are not enumerated in the review. Phase 1a fasted; Phase 1b food-effect substudy; Phase 1c fed dose escalation 120–160 mg QD/BID (Table 30, PDF p.96–97).

### 2. Per-dose PK
- **No per-dose Cmax/AUC table is given.** Values are reported only at 160 mg (PDF p.71, §6.2.1), geometric mean (%CV), modified fasted conditions unless noted:
  - Single dose 160 mg: Cmax 714 ng/mL (46.7%), AUCinf 10,000 ng·h/mL (45.5%).
  - Single-dose range 40–240 mg: "the increases in Cmax and AUClast were approximately dose proportional" — no per-dose values.
  - Steady state, 160 mg QD, modified fasted: Cmax 433 ng/mL (51.1%), AUC0-24 4,500 ng·h/mL (72.7%).
  - Steady state, 160 mg QD, fed: Cmax 747 ng/mL (18.7%), AUC0-24 6,150 ng·h/mL (24.6%).
  - Steady state, 160 mg BID (titrated subjects): Cmax 713 ng/mL (32.5%), AUC0-24 7,210 ng·h/mL (40.1%).
  - Time-dependent PK with CYP3A4 auto-induction: steady-state (Day 15) exposure approximately half of single-dose exposure (PDF p.74).
  - Median Tmax 3.0 h (single 160 mg dose) and 2.0 h (160 mg BID steady state); absolute bioavailability 45.7%; t1/2 single-dose 50.6 h (cancer patients), steady-state 35.4 h (PDF p.71).
- **Dose levels with per-dose PK values:** 160 mg only (QD single-dose and steady-state; BID steady-state). **Without tabulated values:** all other tested levels (40–240 mg QD range, 200 mg BID) — only the qualitative dose-proportionality statement covers them.
- **Single-dose-only PK:** For non-160 mg levels, only single-dose dose-proportionality is described; steady-state PK is reported only at 160 mg.

### 3. Per-dose response
- **No observed per-dose ORR is given.** Efficacy is reported at the RP2D/proposed dosage: pooled EXP-1 (TKI-naïve, N=71) confirmed ORR 79% (4 CR, 52 PR); pooled EXP-4 (1 prior TKI, no chemo/immunotherapy) confirmed ORR 38% (3 CR, 18 PR) (PDF p.73–74). Exposure–response modeling predicted median ORR 81.9% (160 mg QD) vs 86.5% (160 mg BID) in TKI-naïve and 37.8% vs 44.0% in TKI-pretreated patients (PDF p.83–84) — model-predicted, not observed per-dose ORR.
- FDA notes the E-R analysis "was limited as the majority of the data were from only one dose level, i.e., the proposed dosage" (PDF p.74).
- **Dose levels with response data:** RP2D only. **Without:** all other tested levels.

### 4. Per-dose DLT counts
- **Total: 3 DLTs in Phase 1 (fasted and fed).** PDF p.73–74: "Although the MTD was not met in Phase 1 under fasted or fed conditions, 3 DLTs were reported with 2 as Grade 3 dizziness (160 mg BID and 240 mg QD, 1 each) and dosages higher than 160 mg BID were not recommended based on the safety profile observed in Phase 1."
- The nature/dose of the **third DLT is not described** anywhere in the review — the sentence as written does not characterize it. No per-dose DLT table exists.
- **Dose levels with DLT data:** 160 mg BID (1 DLT, Grade 3 dizziness); 240 mg QD (1 DLT, Grade 3 dizziness); 1 additional DLT of undescribed type/dose. **Without DLT data:** all other tested levels (no counts stated for them).

### 5. DLT window
- **Classification: DERIVED — 28 days.**
- **Reasoning (from the text alone):** No sentence in the review explicitly states a DLT window length — a full-text search for "DLT window", "DLT observation", "DLT assessment", "DLT evaluation" and "DLT period" returns nothing. Two facts must be combined: (a) "The primary endpoints for Phase 1 were first cycle DLTs to determine the MTD and the RP2D" (PDF p.106, §8.1.1); and (b) TRIDENT-1 used "28-day cycles" — "All phases – oral administration; 28-day cycles" (Table 30, PDF p.96) — and "length of a cycle (28 days)" (PDF p.191, footnote c). First-cycle DLTs + a 28-day cycle ⇒ a 28-day window, inferable only by combining those facts. It is therefore DERIVED, not STATED.

### 6. MTD
- **Not reached / not met.**
- **Quote:** PDF p.73–74: "Although the MTD was not met in Phase 1 under fasted or fed conditions, 3 DLTs were reported…"

### 7. FDA dose statements (verbatim)
- PDF p.73 (FDA's Assessment, §6.2.2.1): "FDA generally agrees with the Applicant's position that the proposed dosage of repotrectinib 160 mg QD for 14 days then increase to 160 mg BID, is supported by a favorable efficacy-safety profile in TRIDENT-1 Phase 2, as well as additional PK information in the indicated patient population."
- PDF p.248 (FDA's Assessment, dose selection): "The proposed dose was supported by the efficacy and safety data from the pivotal trial. Positive trends were observed for efficacy endpoints (ORR and OS) in patients with ROS1+ NSCLC… However, the positive exposure-efficacy relationship should be interpreted with caution as more than 90% of the data was from a single dose level."
- Applicant's position (PDF p.84, §6.3.2.1): "taking into consideration the overall benefit/risk assessment, the cumulative data support the 160 mg QD/BID dose regimen of repotrectinib as the optimal dose for adult patients with locally advanced or metastatic ROS1-positive NSCLC." (Applicant's wording; FDA's own assessment on the same question is the "supported by" statement above, PDF p.248.)
- **PMR — dose comparison:** None for the adult dose. PMRs (PDF p.198–199): 4547-1 (pediatric dose-finding and safety/PK/efficacy study), 4547-2 (ocular toxicity study), 4547-3 (hepatic impairment PK trial). No adult dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **NOT STATED** (no lock date given). The RP2D was selected after evaluation of the Phase 1c titration regimen (160 mg QD × 7 days → 160 mg BID) and Phase 2 E-R analysis (PDF p.73); the review gives no date or explicit "locked at end of escalation vs after expansion" statement. Note the RP2D's 14-day QD lead-in differs from the 7-day lead-in actually evaluated in Phase 1c.

### D14 FDA verdict category
- **Category 3 — Explicit endorsement.**
- **Determining quote:** FDA's Assessment, PDF p.248: "The proposed dose was supported by the efficacy and safety data from the pivotal trial." No dose-comparison PMR and no optimization-concern language appear in the review.

---

## 4. Revumenib (REVUFORJ) — NDA 218944

**Source:** `revumenib-218944-multidiscipline-review.pdf` (309 pp.) / `revumenib-review.txt`. Study SNDX-5613-0700 (AUGMENT-101), Phase 1/2 in relapsed/refractory acute leukemia with KMT2A rearrangement; approved indication R/R acute leukemia with KMT2A translocation. Two RP2Ds (with vs without a strong CYP3A4 inhibitor).

### 1. RP2D
- **Values (two, by CYP3A4-inhibitor status):**
  - **163 mg every 12 hours (q12h) with a strong CYP3A4 inhibitor** (Arm B RP2D; also Arm C with cobicistat).
  - **276 mg q12h without a strong CYP3A4 inhibitor** (Arm A RP2D).
  - Pediatric (<40 kg): 95 mg/m² q12h with a strong CYP3A4 inhibitor or 160 mg/m² q12h without (PDF p.159).
- **Source:** PDF p.92 (§6.2.2.1): "an RP2D of 163 mg q12h administered with a strong CYP3A4i was determined to be an acceptable dose for evaluation in Phase 2… 276 mg q12h without a strong CYP3A4i was [selected] matching the exposures to 163 mg q12h administered with a strong CYP3A4i." PDF p.29: "Agreed that the available data appear to support RP2Ds of 163 mg q 12 hours with strong CYP3A4 inhibitor and 276 mg q 12 hours without a CYP3A4i." PDF p.159: "The revumenib RP2D from the clinical trials was 163 mg q 12 hr with a strong CYP3Ai or 276 mg q 12 hr without a strong CYP3Ai."
- **Dose levels tested (Phase 1, Study SNDX-5613-0700; FDA Table 67, PDF p.166):** Arm A (no strong CYP3Ai): 113, 226, 276 (RP2D), 339 mg q12h; Arm B (strong CYP3Ai): 113, 163 (RP2D), 226 mg q12h; Arm C (cobicistat): 113, 163 (RP2D), 226, 276 mg q12h; Arm D (moderate CYP3Ai): 163, 226 mg q12h; Arm E (no inhibitor): 163 mg three times daily (TID); Arm F (isavuconazole, moderate): 226 mg q12h. Starting dose 113 mg q12h (PDF p.92).

### 2. Per-dose PK
- **Steady-state PK is reported only at the two adult RP2Ds** (PDF p.88, §6.2.1):
  - 276 mg q12h without a strong CYP3A4i: mean (%CV) Cmax,ss 2,052 ng/mL (78.9%), AUCtau 10,150 ng·h/mL (68.5%).
  - 163 mg q12h with a strong CYP3A4i: mean (%CV) Cmax,ss 3,220 ng/mL (33.8%), AUCtau 22,610 ng·h/mL (50.1%).
  - Pediatric: 95 mg/m² BID with strong CYP3A4 inhibitors — geometric mean (CV%) steady-state Cmax 3,137 ng/mL (39%), AUC0-tau 14,630 ng·h/mL (55%); 160 mg/m² BID without strong CYP3A4 inhibitors — predicted geometric mean Cmax 1,597 ng/mL (70%), AUC0-tau 12,570 ng·h/mL (56%) (PDF p.105).
  - Apparent mean t½ at 276 mg q12h without a strong CYP3A4i: "ranging from approximately" [value truncated in extraction; not recorded] (PDF p.92).
- **No per-dose Cmax/AUC values are given for the other dose levels** (113, 226, 339 mg q12h; 163 mg TID). Exposure–response analyses pooled doses 113–339 mg q12h (PDF p.265).
- **Dose levels with PK values:** 163 mg q12h (+ strong CYP3A4i) and 276 mg q12h (no strong CYP3A4i) only. **Without:** 113, 226, 339 mg q12h; 163 mg TID; Arm D/F levels as separate values.
- **Single-dose-only PK:** No — reported values are steady-state (Cmax,ss / AUCtau). Single-dose PK per level is not tabulated.

### 3. Per-dose response (CR/CRh rate, KMT2A-rearranged acute leukemia)
FDA Table 62 (PDF p.155), by relative dose level (definitions in Table 67):

| Dose level | N | Achieved CR or CRh n (%) |
|---|---|---|
| L-2 | 1 | 1/1 (100.0%) |
| L-1 | 29 | 7/29 (24.1%) |
| RP2D | 104 | 22/104 (21.2%) |
| L+1 | 9 | 5/9 (55.6%) |
| L+2 | 1 | 0/1 (0.0%) |

- By disease (same table): AML — L-1 6/24 (25.0%), RP2D 18/86 (20.9%), L+1 4/6 (66.7%); ALL — L-1 1/4 (25.0%), RP2D 3/16 (18.8%), L+1 0/2 (0.0%).
- Clinical TL comment (PDF p.155): "Although it appears that the CR/CRh rate was higher with doses above the RP2D, the number of patients studied was small, and the 95% CI wide (21-86%)."
- FDA §8.1 (PDF p.163): "The CR/CRh rate appeared higher with higher doses, but the numbers of participants at the higher doses are small, and the toxicity rates are higher, so the doses at the RP2D would appear appropriate."
- Note the levels are relative (L-2/L-1/RP2D/L+1/L+2) and pool across arms with different absolute mg doses and CYP3A4-inhibitor status; absolute-mg response rates are not tabulated.

### 4. Per-dose DLT counts
- **NOT FOUND in the review.** "DLT" appears in the glossary, in the Phase 1 primary-endpoint listing ("Occurrence of DLTs", PDF p.113), in protocol-amendment history (DLT definition changes: QTc threshold raised from any Grade 2 to any Grade 3 QTc prolongation; "Dose modification during the DLT period…", PDF p.126; "Grade 4 differentiation syndrome will not be considered a DLT if it resolves within 7 days", PDF p.127), and in the QTc criterion discussion — but **no DLT counts per dose level, no DLT descriptions by dose, and no statement of zero DLTs** are given.
- **Dose levels with DLT data:** None. **Without:** All tested levels.

### 5. DLT window
- **Classification: NOT STATED.**
- No sentence in the review states a DLT window length, and no DLT definition is reproduced in the review (the DLT definition is referenced as protocol §6.1.2, not given). The review mentions "the DLT period" (PDF p.126, protocol v7.0 amendment) without defining its length, and states revumenib "was administered orally (PO) in 28-day cycles" (PDF p.121) — but, unlike a "first-cycle DLTs" endpoint, nothing in the review ties DLT assessment to Cycle 1 or to any number of days, so the window cannot be derived from the text either.

### 6. MTD
- **NOT STATED.** "MTD" appears only in study-objective listings ("tolerability, MTD, and [RP2D]", PDF p.113) — no MTD value, no statement that the MTD was reached or not reached, is given anywhere in the review.

### 7. FDA dose statements (verbatim)
- PDF p.273 (FDA's Assessment, E-R benefit–risk): "The proposed dose is acceptable in general, but it is inadequate to claim that the proposed dose met all requirement for an optimal dose considering the limitation of currently available clinical data and the adverse events observed and its association with Cmax. In addition, the true effect of mild or moderate CYP3A4 inhibitor on revumenib exposure remains unclear, and the effect of strong CYP3A4 inhibitor on revumenib is inconsistent between PPK and PBPK estimations."
- PDF p.92 (§6.2.2.1): "an RP2D of 163 mg q12h administered with a strong CYP3A4i was determined to be an acceptable dose for evaluation in Phase 2."
- PDF p.163 (§8.1, FDA): "the doses at the RP2D would appear appropriate."
- Applicant's position (PDF p.273): "The proposed dose met all requirements for an optimal dose, including target engagement, safety, and efficacy." — FDA expressly did not accept this claim (see FDA assessment above).
- **PMR — dose comparison:** None. PMRs #1–#7 (PDF p.245–246) cover long-term safety (sudden death, QTc, differentiation syndrome, transaminases), hepatic/renal impairment PK, mass balance, and drug-interaction studies. No dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **NOT STATED** (no lock date given). Protocol v12.0 (24 Sep 2021) "Clarified the patients who will be included in the dose intensity evaluation in Cycle 1 and Cycle 2, for the definition of the RP2D" (PDF p.127) — i.e. the RP2D definition used Cycle 1–2 dose intensity — but no date on which the RP2D was locked is stated, and no explicit "end of escalation vs after expansion" statement is given.

### D14 FDA verdict category
- **Category 2 — Explicit optimization concern.**
- **Determining quote:** FDA's Assessment, PDF p.273: "it is inadequate to claim that the proposed dose met all requirement for an optimal dose considering the limitation of currently available clinical data and the adverse events observed and its association with Cmax." The FDA thus states the dose's optimality is not established. Under the priority rule, this concern (Category 2) outranks the endorsing language also present ("acceptable in general", "would appear appropriate"). No dose-comparison PMR exists, so Category 1 does not apply.

---

## 5. Ripretinib (QINLOCK) — NDA 213973

**Source:** `ripretinib-213973-multidiscipline-review.pdf` (233 pp.) / `ripretinib-review.txt`. Study DCC-2618-01-001 (Phase 1, first-in-human dose escalation + expansion) and DCC-2618-03-001 (INVICTUS, Phase 3); approved indication advanced GIST after ≥3 prior kinase inhibitors. Approved dose 150 mg orally once daily.

### 1. RP2D
- **Value:** 150 mg orally once daily (QD), continuous dosing.
- **Source:** PDF p.74 (§6.2.2.1): "Selection of the recommended Phase 2 dose (RP2D), ripretinib 150 mg daily continuous dosing schedule was based on the results of the first in-human study, DCC-2618-01-001." PDF p.74: "Although MTD was not reached, the RP2D was determined to be 150 mg QD."
- **Secondary RP2D:** None. Note: in the Phase 3 open-label period ripretinib was given at 150 mg BID (PDF p.87) — a protocol-specified intra-patient escalation, not a second RP2D.
- **Dose levels tested (Phase 1):** 20–200 mg BID and 100–250 mg QD (PDF p.72, p.74). Individual intermediate levels are not enumerated in the review. Escalation started at 20 mg BID (PDF p.122).

### 2. Per-dose PK
- **No per-dose Cmax/AUC table is given.** Values are reported only at 150 mg (PDF p.78–79, §6.3.1):
  - Single dose 150 mg, cancer patients (N=24): geometric mean (CV%) AUC0-t 6,634 ng·h/mL (59.8%), Cmax 502 ng/mL (56.8%), median Tmax 4 h (2–24). Healthy subjects (N=7): AUC0-t 9,753 (43.5%), Cmax 592 (31.3%).
  - Steady state, 150 mg QD, patients with advanced cancers incl. GIST: ripretinib (N=11) AUC0-t 5,678 ng·h/mL (32.1%), Cmax 761 ng/mL (31.8%); metabolite DP-5439 (N=12) AUC0-t 7,138 (44.4%), Cmax 804 (45.5%).
  - Dose proportionality: "the exposures of ripretinib and DP-5439 were approximately dose proportional following oral administration at single or multiple doses over the dose range of 20–250 mg" — power-model slopes: single dose AUC0-12h 0.87 (95% CI 0.71–1.02), Cmax 0.83 (0.68–0.98); multiple QD dosing (C1D15) AUC0-12h 0.74 (0.07–1.41), Cmax 0.60 (0.03–1.16) (PDF p.79). No per-dose values.
  - Accumulation at 150 mg QD: 1.7-fold (ripretinib AUC0-12h) and 5.3-fold (DP-5439). Food: ~30% higher exposure with a high-fat meal. T1/2 (single 150 mg, healthy): ripretinib 14.8 h, DP-5439 17.8 h.
- **Dose levels with PK values:** 150 mg only. **Without tabulated values:** all other tested levels (20–200 mg BID; 100, 250 mg QD) — covered only by the dose-proportionality statement.
- **Single-dose-only PK:** For non-150 mg levels, only single- and multiple-dose dose-proportionality is described; steady-state values exist only at 150 mg.

### 3. Per-dose response
- **No per-dose ORR is given.** Response is reported at the RP2D: patients with advanced GIST treated at 150 mg QD (N=142) had an ORR of 11.3% by investigator assessment (RECIST 1.1); by line of therapy, ORR 7.2% in the ≥4th-line subset (PDF p.124).
- **Dose levels with response data:** 150 mg QD only. **Without:** all other tested levels.

### 4. Per-dose DLT counts
- **Total: 3 DLTs in the Phase 1 escalation phase.** PDF p.122 (§8.1.3): "Three dose-limiting toxicities (DLTs) of asymptomatic Grade 3 lipase increased (n = 2) and asymptomatic Grade 4 creatine phosphokinase (CPK) increased (n = 1) were reported. No MTD was reached as there were < 33% of DLTs at each dose level explored."
- **The dose levels at which these 3 DLTs occurred are NOT stated** in the review — no per-dose attribution is given anywhere (a search for "lipase" finds only the DLT sentence and Phase 3 safety tables).
- **Dose levels with DLT data:** None individually attributable. **Without per-dose DLT data:** All tested levels.

### 5. DLT window
- **Classification: NOT STATED.**
- No sentence in the review states a DLT window length, and no DLT definition is reproduced. The escalation phase used "repeated 28-day cycles" (PDF p.122), but nothing in the review ties DLT assessment to Cycle 1 or to any number of days, so the window cannot be derived from the text either.

### 6. MTD
- **Not reached.**
- **Quote:** PDF p.74: "Although MTD was not reached, the RP2D was determined to be 150 mg QD." Also PDF p.72: "In the phase 1 study (DCC-2618-01-001), 20-200 mg BID and 100-250 mg QD were studied and the MTD was not reached." And PDF p.79: "Ripretinib MTD was not reached. The maximum administered dose of ripretinib in patients with advanced malignancies was 200 mg twice daily."

### 7. FDA dose statements (verbatim)
- PDF p.81 (FDA's Assessment, §6.3.2.1): "The FDA agrees with the Applicant's assessment that the exposure-response analyses of efficacy and safety support the effectiveness of the proposed ripretinib dosage regimen of 150 mg once daily."
- PDF p.82: "safety data support administration of 150 mg once daily as a tolerable dose."
- PDF p.82: "FDA agrees with the Applicant's recommendation for dose reduction from 150 mg to 100 mg once daily" (dose-reduction recommendation, not a dose-optimization requirement).
- PDF p.87: "the tolerable overall safety profile of ripretinib observed in the clinical trials … supports a 'no dose adjustment' recommendation for ripretinib when it is co-administered with a strong CYP3A inhibitor."
- **PMR — dose comparison:** None. Clinical pharmacology PMRs (PDF p.73, p.194) are a hepatic impairment study and a drug-interaction study; no dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **NOT STATED** (no lock date given). The RP2D was determined in the escalation phase and patients "started ripretinib at the RP2D (150 mg QD) in the Expansion Phase" (PDF p.124) — i.e. determined at end of escalation, before expansion — but no date is stated.

### D14 FDA verdict category
- **Category 3 — Explicit endorsement.**
- **Determining quote:** FDA's Assessment, PDF p.81: "The FDA agrees with the Applicant's assessment that the exposure-response analyses of efficacy and safety support the effectiveness of the proposed ripretinib dosage regimen of 150 mg once daily." No dose-comparison PMR and no optimization-concern language appear in the review.

---

## 6. Selpercatinib (RETEVMO) — NDA 213246

**Source:** `selpercatinib-213246-multidiscipline-review.pdf` (398 pp.) / `selpercatinib-review.txt`. Study LOXO-RET-17001 (LIBRETTO-001), Phase 1/2 dose escalation + expansion; approved indications RET fusion-positive NSCLC, RET-mutant MTC, RET fusion-positive thyroid cancer. Approved dose 160 mg orally twice daily (120 mg BID if <50 kg).

### 1. RP2D
- **Value:** 160 mg orally twice daily (BID), with or without food.
- **Secondary RP2D:** 120 mg BID for patients weighing <50 kg (weight-based dose; §2.3 revised to include a lower dose for patients <50 kg given concentration-dependent QT prolongation — PDF p.329).
- **Source:** PDF p.115 (§6.2.2.1): "Selpercatinib dosing regimen of 160 mg BID was selected as the recommended Phase 2 dose (RP2D) based on Phase 1 results from study LOXO-RET-17001 (LIBRETTO-001)." PDF p.158: "A RP2D of 160 mg BID was selected by the Safety Review Committee (SRC) during Phase 1 of the study."
- **Dose levels tested (Phase 1):** 20 mg QD; 20, 40, 60, 80, 120, 160, 200, 240 mg BID (PDF p.158). Highest assessed dosage 240 mg BID (n=6) (PDF p.119).

### 2. Per-dose PK
- **No per-dose Cmax/AUC table is given.** Values are reported only at 160 mg BID (PDF p.114, §6.2.1):
  - Steady-state geometric mean (CV%): Cmax 2,980 ng/mL (53%), AUC0-24h 51,600 ng·h/mL (58%). AUC0-12h increases ~3-fold with repeated dosing; accumulation ratio 3.4 (68%) at 160 mg BID (PDF p.119).
  - Human Cmax at 160 mg BID also cited as 2,980 ng/mL (PDF p.89) and 2,890 ng/mL (PDF p.63, "Cmax of 2890 ng/mL" — minor variation between sections; the §6.2.1 value 2,980 ng/mL is the clinical-pharmacology summary value).
  - Dose proportionality: "Selpercatinib doses of 20 mg QD up to 240 mg BID show approximately linear to slightly supra-proportional pharmacokinetics in cancer patients" (PDF p.119). No per-dose values.
  - Food: selpercatinib can be taken with or without food (approved regimen); PPI coadministration reduces exposure substantially (see §6.2.2).
- **Dose levels with PK values:** 160 mg BID only. **Without tabulated values:** 20 mg QD; 20, 40, 60, 80, 120, 200, 240 mg BID.
- **Single-dose-only PK:** No — reported values are steady-state at 160 mg BID. Single-dose PK per level is not tabulated.

### 3. Per-dose response
- **No per-dose ORR is given.** Response is reported at the RP2D (160 mg BID): RET fusion-positive NSCLC, treatment-naïve — confirmed ORR 84.6% (95% CI 69.5–94.1%; n=39); prior platinum chemotherapy — confirmed ORR 63.8% (95% CI 53.9–73.0%); RET-mutant MTC, cabozantinib/vandetanib-naïve — confirmed ORR 72.7% (95% CI 62.2–81.7%) (PDF p.20–21, p.32).
- **Dose levels with response data:** 160 mg BID only. **Without:** all other tested levels.

### 4. Per-dose DLT counts
- **NOT FOUND in the review.** "DLT" appears only in the glossary (PDF p.17), in study-endpoint listings ("DLT; MTD; efficacy…", PDF p.157), and in protocol-amendment history describing changes to the DLT *definition* (Grade 4 fatigue/asthenia/nausea removed; Grade 3 thrombocytopenia without bleeding and Grade 3/4 lymphopenia excluded — PDF p.171, p.173). No DLT counts per dose level, no DLT descriptions by dose, and no statement of zero DLTs are given.
- **Dose levels with DLT data:** None. **Without:** All tested levels.

### 5. DLT window
- **Classification: NOT STATED.**
- No sentence in the review states a DLT window length, and no DLT definition is reproduced. Patients "continued selpercatinib dosing in 28-day cycles" (PDF p.158), but nothing in the review ties DLT assessment to Cycle 1 or to any number of days, so the window cannot be derived from the text either.

### 6. MTD
- **Not established.**
- **Quote:** PDF p.119 (§6.3.1): "A maximum tolerated dose (MTD) was not established in Phase 1/2 study LOXO-RET-17001. The highest assessed dosage in study LOXO-RET-17001 was 240 BID (n = 6)." Also: "9 of the 531 patients (1.7%) received doses higher than the 160 mg BID recommended dose."

### 7. FDA dose statements (verbatim)
- PDF p.115 (FDA's Assessment, §6.2.2.1): "FDA generally agrees with the Applicant's assessment of the 160 mg BID dosage regimen."
- PDF p.114 (§6.2.1, FDA's Assessment): "The FDA generally agrees with the Applicant's assessment of Pharmacology and Clinical Pharmacokinetics." Preceding Applicant text: "Overall the clinical pharmacology profile of selpercatinib is considered supportive of the planned marketed dose of 160 mg BID in adults."
- PDF p.115: modeling "supported the selection of 160 mg BID for further study, as it was a dose approximately five-fold greater than the dose associated with a 50% maximal tumor reduction" (AUC0-24 at steady state giving 50% of maximum tumor decay rate constant corresponded to ~30 mg BID).
- **PMR — dose comparison:** None. PMRs 3829-1 to 3829-9 (PDF p.335–337) are confirmatory efficacy trials, long-term safety, hepatic/renal impairment PK, drug-interaction studies, and rodent carcinogenicity studies. No dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **Point stated, no lock date:** "A RP2D of 160 mg BID was selected by the Safety Review Committee (SRC) during Phase 1 of the study and has been used for all patients in the Phase 2 dose expansion phase" (PDF p.166). Protocol v5.0 (30 May 2018) records "RP2D of 160 mg BID was selected" (PDF p.172). No explicit lock date is stated.

### D14 FDA verdict category
- **Category 3 — Explicit endorsement.**
- **Determining quote:** FDA's Assessment, PDF p.115: "FDA generally agrees with the Applicant's assessment of the 160 mg BID dosage regimen." No dose-comparison PMR and no optimization-concern language appear in the review.

---

## 7. Talquetamab (TALVEY) — BLA 761342

**Source:** `talquetamab-761342-multidiscipline-review.pdf` (350 pp.) / `talquetamab-review.txt`. Study 64407564MMY1001 (MonumenTAL-1), Phase 1/2 in relapsed/refractory multiple myeloma (RRMM). Two RP2Ds (weekly and every-2-weeks subcutaneous regimens, each with step-up dosing).

### 1. RP2D
- **Values (two regimens):**
  - **0.4 mg/kg subcutaneous (SC) weekly**, preceded by step-up doses of 0.01 and 0.06 mg/kg.
  - **0.8 mg/kg SC once every 2 weeks (Q2W)**, preceded by step-up doses of 0.01, 0.06 and 0.3 mg/kg.
- **Source:** PDF p.27: "the RP2D of 0.4 mg/kg subcutaneous weekly following two step-up doses (0.01 and 0.06 mg/kg)"; "the RP2D of 0.8 mg/kg subcutaneous biweekly following three step-up doses (0.01, 0.06 and 0.3 mg/kg)". PDF p.112: "The registrational doses for talquetamab monotherapy are the two RP2Ds confirmed in Part 2, evaluated in Part 3 (Phase 2): 0.4 mg/kg weekly SC (adjusted from 0.405 mg/kg for operational convenience)… and 0.8 mg/kg Q2W SC…"
- **Dose levels tested (Phase 1):** IV dosing initiated at 0.0005 mg/kg Q2W, then 0.0015–0.18 mg/kg weekly; SC dosing initiated at 0.005 mg/kg weekly, then 0.001–0.00338 mg/kg Q2W and from 0.015 to 0.8 mg/kg weekly, 0.8 or 1.2 mg/kg Q2W, or 1.6 mg/kg monthly (PDF p.112). SC treatment doses discussed in efficacy analyses include 0.045, 0.135, 0.4 (0.405), 0.8 mg/kg weekly and 0.8, 1.2 mg/kg Q2W (PDF p.82–83).

### 2. Per-dose PK
- **No per-dose Cmax/AUC values are tabulated.** The review gives only qualitative/aggregate PK (PDF p.70, §6.2.1):
  - "Cmax and AUC appeared to increase in an approximately dose-proportional manner after SC administration of talquetamab weekly or Q2W."
  - Cmax observed between 2 and 7 days for most participants in all SC cohorts; median Tmax generally 3.5 days after SC administration at RP2Ds; terminal half-life 7.56 days at RP2Ds.
  - Accumulation at Cycle 3, weekly schedule: mean accumulation ratio of Cmax 3.0–4.1, AUCtau 4.9–5.8. Q2W schedule: Cmax 1.6–2.7, AUCtau 1.9–3.0. (Interpret with caution: step-up doses were given before Cycle 1 Day 1.)
  - Estimated mean bioavailability following SC weekly administration (dose-normalized AUCtau at Cycle 3): 74%.
  - "Mean talquetamab concentrations throughout treatment for the two RP2Ds, 0.4 mg/kg weekly SC and 0.8 mg/kg Q2W SC, were comparable and were maintained at or above the concentration associated with the EC90 values identified in an ex vivo cytotoxicity assay."
- **Dose levels with PK values:** None (no dose level has tabulated Cmax/AUC). **Without:** All tested levels.
- **Single-dose vs steady-state:** Not separable per dose from the review; accumulation ratios are Cycle 3 values.

### 3. Per-dose response (ORR, investigator-assessed, Phase 1 SC cohorts; PDF p.82)
- 0.045 mg/kg weekly SC: responses observed (lowest active dose; no % given).
- 0.135 mg/kg weekly SC: ORR 50%; only 1 participant (12.5%) achieved VGPR or better; no CR; DOR ≤4 months for all participants in this cohort.
- 0.4 mg/kg weekly SC (RP2D): ORR 70.0% (Phase 1); pooled Phase 1/2 ORR 74.1% (95% CI 66.1–81.1%).
- 0.8 mg/kg Q2W SC (RP2D): ORR 63.6% (Phase 1); pooled Phase 1/2 ORR 73.1% (95% CI 65.1–80.1%).
- 0.8 mg/kg weekly SC: ORR 72.7%.
- 1.2 mg/kg Q2W SC: ORR 75.0%.
- "ORR and DOR generally increased up to the RP2Ds… Continued dose escalation to higher doses resulted in ORRs similar to the RP2Ds…, demonstrating no further improvement in efficacy with dose escalation beyond the RP2Ds." Denominators (n) per Phase 1 cohort are not given in this summary.
- Pooled Phase 1/2 registrational ORR (PDF p.27): 0.4 mg/kg weekly 73% (95% CI 63.2–81.4%; n=100); 0.8 mg/kg Q2W 73.6% (95% CI 63–82.4%; n=87).
- **Dose levels with response data:** 0.045, 0.135, 0.4, 0.8 mg/kg weekly; 0.8, 1.2 mg/kg Q2W (percentages; denominators not stated for Phase 1 cohorts). **Without response data:** IV cohorts and the lowest SC levels (0.005, 0.015 mg/kg weekly; 1.6 mg/kg monthly) — no ORR stated for them.

### 4. Per-dose DLT counts
- **Only one DLT is described in the review:** PDF p.83: "One DLT was observed in either of these cohorts in Phase 1 (rash in the 0.8 mg/kg Q2W SC cohort), but it did not require discontinuation of study drug." (Wording as written: one DLT across the two RP2D cohorts; 0 DLTs in the 0.4 mg/kg weekly cohort.)
- **No DLT counts are given for any other dose level** — no DLT table exists in the review. DLTs are listed as a Part 1 safety endpoint (PDF p.113) and DLT criteria were amended (PDF p.119), but no other DLT events are enumerated.
- **Dose levels with DLT data:** 0.4 mg/kg weekly SC (0 DLTs, as stated); 0.8 mg/kg Q2W SC (1 DLT, rash). **Without DLT data:** All other tested levels.

### 5. DLT window
- **Classification: NOT STATED.**
- No sentence in the review states a DLT window length, no DLT definition is reproduced, and no cycle length is stated for this study (no "28-day cycle" statement found). Nothing ties DLT assessment to a cycle or a number of days, so the window cannot be derived from the text either.

### 6. MTD
- **NOT STATED.** The term "MTD" does not appear anywhere in the review (0 occurrences in the text extraction). No MTD value and no statement that the MTD was or was not reached is given.

### 7. FDA dose statements (verbatim)
- PDF p.84 (FDA's Assessment, §6.3.2.2): "FDA agrees that both proposed SC dosage regimens of talquetamab (i.e., 0.4 mg/kg QW and 0.8 mg/kg Q2W) are appropriate for the general population of adult patients with RRMM who have received at least four prior lines of therapy, including…"
- PDF p.78 (FDA's Assessment, §6.3.2.1): "FDA agrees that the clinical pharmacology program provides supportive evidence of effectiveness. The primary evidence of effectiveness is the ORR and DOR in the primary efficacy…"
- PDF p.66 (FDA's Assessment, §6.2.1): "FDA generally agrees with the Applicant's summary of pharmacology and clinical pharmacokinetics…"
- Applicant's position (PDF p.82): "The decision to evaluate 0.4 mg/kg as the weekly Phase 2 dose and 0.8 mg/kg as the Q2W Phase 2 dose was based on optimal efficacy results in the Phase 1 portion of the study (ORR 70.0% and 63.6%)."
- **PMR — dose comparison:** None. PMR 4473-1 (PDF p.226) is a randomized confirmatory trial vs standard therapy (PFS primary); PMR 4473-2 is a trial characterizing oral toxicity at the two RP2Ds. No dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **NOT STATED** (no lock date given). The RP2Ds were "putative" RP2Ds in Part 2 (Phase 1 dose expansion) and "confirmed in Part 2, evaluated in Part 3 (Phase 2)" (PDF p.112) — i.e. confirmed after expansion — but no date or explicit lock statement is given.

### D14 FDA verdict category
- **Category 3 — Explicit endorsement.**
- **Determining quote:** FDA's Assessment, PDF p.84: "FDA agrees that both proposed SC dosage regimens of talquetamab (i.e., 0.4 mg/kg QW and 0.8 mg/kg Q2W) are appropriate for the general population of adult patients with RRMM…" No dose-comparison PMR and no optimization-concern language appear in the review.

---

## 8. Tarlatamab (IMDELLTRA) — BLA 761344

**Source:** `tarlatamab-761344-multidiscipline-review.pdf` (341 pp.) / `tarlatamab-review.txt`. Study 20160323 (first-in-human Phase 1 dose exploration/expansion) and Study 20200491 (DeLLphi-301, Phase 2, Part 1 randomized 10 mg vs 100 mg); approved indication extensive-stage SCLC after platinum-based chemotherapy. Approved regimen: 1 mg IV on Cycle 1 Day 1 (step dose), then 10 mg IV on Days 8 and 15 and every 2 weeks (Q2W) thereafter.

### 1. RP2D
- **Value:** 10 mg IV Q2W, with a 1 mg IV step dose on Cycle 1 Day 1 (regimen denoted "1/10 mg"). The 10 mg doses are given on Cycle 1 Days 8 and 15, then Q2W.
- **Source:** PDF p.2 (Dosing Regimen): "An initial dose of 1 mg on Day 1 followed by 10 mg on Days 8, 15, and every 2 weeks thereafter." PDF p.85 (FDA's Assessment): "FDA agrees with the Applicant's position on dose selection of 1/10 mg based on efficacy and safety data from Studies 20200491 and 20160232."
- **Secondary RP2D:** None. A 100 mg Q2W regimen (1/100 mg) was carried into Part 1 of Study 20200491 as a randomized comparator and was NOT selected.
- **Dose levels tested (FIH Study 20160323):** dose range 0.003 to 100 mg Q2W and 200 mg Q3W (PDF p.84). Individual intermediate levels are not enumerated in the review text. Pivotal Study 20200491 Part 1 compared 10 mg vs 100 mg Q2W (both with 1 mg step dose).

### 2. Per-dose PK
- **Steady-state values at the RP2D (text, PDF p.94, §6.2.1):** "Following the proposed dosing regimen of 1 mg on day 1 and 10 mg on day 8, day 15, and Q2W thereafter, tarlatamab geometric mean trough values at steady state (cycle 2 day 15 predose) and peak serum concentrations at steady state (cycle 2 day 15, end of infusion) were 0.44 and 4.3 mg/mL, respectively, based on pooled data across phase 1 and phase 2 studies." (Units as printed in the review: "mg/mL". There was "no indication of time dependent kinetics.")
- **Per-dose comparison values (10 mg vs 100 mg) are NOT recoverable from the text:** Appendix Table 63 (PK following IV administration in Cycle 2, Study 20160323), Table 64 (geometric mean peak and trough serum concentration following IV administration of 10 mg or 100 mg Q2W with step-up 1 mg, Study 20200491) and Table 68 (PK parameters of tarlatamab 1/10 mg Q2W, Study 20200491) are image-only in the PDF — `pdftotext` returns no characters for PDF pp.277, 279 and 301 — so no per-dose Cmax/AUC values could be extracted from them. This is a limitation of the source as provided, not a gap in searching.
- **Dose levels with PK values:** 10 mg Q2W regimen only (steady-state trough + peak as above). **Without tabulated values:** 100 mg Q2W and all other FIH levels (0.003–100 mg Q2W, 200 mg Q3W).

### 3. Per-dose response
- Pivotal Study 20200491 Part 1, prespecified interim analysis (investigator-assessed; PDF p.84):
  - **10 mg Q2W:** confirmed ORR 34.4% (95% CI 18.6–53.2); DCR 75.0% (95% CI 56.6–88.5).
  - **100 mg Q2W:** confirmed ORR 35.5% (95% CI 19.2–54.6); DCR 64.5% (95% CI 45.4–80.8).
  - "measures of efficacy response were similar between the 10 and 100 mg groups"; the 10 mg group "experienced fewer treatment-emergent adverse events."
- FIH Study 20160323: "numerically higher efficacy to be associated with 10 mg exposures relative to lower doses (1 or 3 mg)" and "numerical benefit in DCR with exposures associated with the 100 mg Q2W regimen relative to the 10 mg Q2W regimen" (PDF p.84) — no percentages given for 1 mg or 3 mg.
- **Dose levels with response data:** 10 mg and 100 mg Q2W (with % and CI). **Without percentages:** 1 mg, 3 mg and all other FIH levels.

### 4. Per-dose DLT counts
- **NOT FOUND — the concept does not appear in the review at all.** The terms "DLT" and "dose-limiting toxicity" occur **0 times** in the review text. No DLT counts, descriptions, or zero-DLT statement exist for any dose level.
- **Dose levels with DLT data:** None. **Without:** All tested levels.

### 5. DLT window
- **Classification: NOT STATED.** No DLT window (or DLT concept of any kind) appears in the review, so there is nothing from which a window could be stated or derived.

### 6. MTD
- **Not achieved (within the evaluated dose range).**
- **Quote:** PDF p.84 (§6.2.2.1, Data): "from a safety and tolerability perspective, a maximal tolerated dose level was not achieved in the ongoing FIH Study 20160323, within the evaluated dose range." The study objective was "to determine the maximum tolerated dose or recommended phase 2 dose of tarlatamab" (PDF p.164, §8.1.1) — no MTD value is given.

### 7. FDA dose statements (verbatim)
- PDF p.85 (FDA's Assessment, §6.2.2.1): "FDA agrees with the Applicant's position on dose selection of 1/10 mg based on efficacy and safety data from Studies 20200491 and 20160232." And: "The proposed 1 mg step-dose regimen appears to be acceptable based on the following assessment:…"
- PDF p.42 (regulatory history): "On November 9, 2022, FDA agreed with the Applicant's rationale/proposal that the tarlatamab 10 mg dose appeared acceptable as the dose to be continued for further evaluation in patients with relapsed/refractory SCLC."
- PDF p.312 (FDA's Assessment, E-R efficacy): "The E-R efficacy analyses supports the proposed dosage of tarlatamab (10 mg) in patients with advanced SCLC with disease progression on or after platinum-based chemotherapy."
- PDF p.105 (Applicant's Position, agreed in substance): "the proposed dosing regimen of 10 mg Q2W exhibited near maximal efficacy in the intended patient population, and exposures associated with lower doses are estimated to have lower efficacy."
- **PMR — dose comparison:** None. PMR 1 (PDF p.262) is a multicenter randomized confirmatory trial vs standard therapy; PMR 2 is an integrated safety analysis (CRS/ICANS/neurologic toxicity). No dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **STATED (dated):** "On October 5, 2022, the Applicant submitted a rationale for recommended Phase 2 dose document for FDA review. On November 9, 2022, FDA agreed with the Applicant's rationale/proposal that the tarlatamab 10 mg dose appeared acceptable as the dose to be continued for further evaluation" (PDF p.42). Selection followed the prespecified interim analysis of Part 1 of Study 20200491 comparing 10 mg vs 100 mg (PDF p.84) — i.e. the RP2D was selected after randomized dose comparison within the Phase 2 study, not at the end of Phase 1 escalation alone.

### D14 FDA verdict category
- **Category 3 — Explicit endorsement.**
- **Determining quote:** FDA's Assessment, PDF p.85: "FDA agrees with the Applicant's position on dose selection of 1/10 mg based on efficacy and safety data from Studies 20200491 and 20160232." No dose-comparison PMR and no optimization-concern language appear in the review.

---

## 9. Trastuzumab deruxtecan (ENHERTU) — BLA 761139

**Source:** `trastuzumab-deruxtecan-761139-multidiscipline-review.pdf` (261 pp.) / `trastuzumab-deruxtecan-761139-review.txt`. Study DS8201-A-J101 (first-in-human Phase 1 dose escalation) and Study DS8201-A-U201 (Phase 2, DESTINY-Breast01); approved indication HER2-positive unresectable/metastatic breast cancer after ≥2 prior anti-HER2 regimens. Approved dose 5.4 mg/kg IV every 3 weeks (Q3W, 21-day cycle).

### 1. RP2D
- **Value:** 5.4 mg/kg IV once every 3 weeks (Q3W), 90-minute infusion (subsequent infusions 30 min if tolerated).
- **Source:** PDF p.76 (§6, Table 8): "The proposed dosing regimen is 5.4 mg/kg as IV infusion (90 min) once every 3 weeks (21-days cycle)." PDF p.111: "a dose-selection efficacy and safety analysis to justify the dose was conducted to determine the optimal dose of fam-trastuzumab deruxtecan (5.4 mg/kg)." PDF p.111: "Part 2 of the study was not randomized, and all subjects received fam-trastuzumab deruxtecan at the recommended 5.4 mg/kg dose."
- **Secondary RP2D:** None. Note U201 Part 1 PK stage randomized 5.4 vs 6.4 vs 7.4 mg/kg, then Dose Finding stage randomized 5.4 vs 6.4 mg/kg (PDF p.111) — 6.4 mg/kg was a tested comparator, not a second RP2D.
- **Dose levels tested (J101, Phase 1):** 0.8 to 8.0 mg/kg Q3W (PDF p.89). Levels appearing in the pooled dose–response analysis (Table 9, PDF p.82): 0.8, 1.6, 3.2, 5.4, 6.4, 7.4, 8.0 mg/kg.

### 2. Per-dose PK
- **No per-dose Cmax/AUC values are tabulated for humans.** The review gives (PDF p.89, §6.2.1):
  - Steady state at 5.4 mg/kg Q3W (popPK-derived, geometric mean (CV%)): fam-trastuzumab deruxtecan Cmax 122 µg/mL (20%), AUC0-21days 735 µg·h/mL (31%); released payload MAAA-1181a (DXd) Cmax 4.4 ng/mL (40%), AUC0-21days 28 ng·h/mL (37%). (PDF p.43 cites the same AUCtau as "735 µg∙d/mL" — unit as printed there; the §6.2.1 value is "µg*h/mL".)
  - Dose proportionality (power model, Study J101): DS-8201a Cmax dose-proportional across 0.8–8.0 mg/kg; AUClast and AUCtau dose-proportional at doses ≥3.2 mg/kg. Single-dose (Cycle 1) slopes (3.2–8.0 mg/kg): Cmax 1.19 (95% CI 0.903–1.48); AUClast 1.39 (0.882–1.90); AUCtau 1.38 (0.878–1.89). At steady state (Cycle 3): Cmax slope 2.29 (1.29–3.28); AUCtau slope 1.35 (0.700–2.01). For MAAA-1181a, exposure was approximately constant above 5.4 mg/kg (single-dose AUClast slope 0.507).
  - "Noncompartmental pooled PK analysis was not used as there is discrepancies in the PK sampling time points between studies" (PDF p.89).
- **Dose levels with PK values:** 5.4 mg/kg Q3W only (steady-state popPK values). **Without tabulated values:** 0.8, 1.6, 3.2, 6.4, 7.4, 8.0 mg/kg.
- **Single-dose vs steady-state:** Proportionality analyses cover both single-dose (Cycle 1) and steady-state (Cycle 3) but only as model slopes, not per-dose values.

### 3. Per-dose response (ORR, HER2-positive patients, pooled dose–response analysis)
Table 9 (PDF p.82), source E-R report DS8201-PMx003:

| Dose (mg/kg Q3W) | # HER2+ patients | # with response | ORR (%) |
|---|---|---|---|
| 0.8 | 2 | 0 | 0 |
| 1.6 | 1 | 1 | 100 |
| 3.2 | 0 | 0 | 0 |
| 5.4 | 211 | 132 | 63 |
| 6.4 | 100 | 67 | 67 |
| 7.4 | 21 | 17 | 81 |
| 8.0 | 2 | 1 | 50 |

- Pivotal efficacy at 5.4 mg/kg: ORR 58.3% (95% CI 51.7–64.7) in HER2-positive BC with ≥2 prior anti-HER2 therapies (PDF p.76, Table 8) — a different analysis population/cutoff from Table 9's pooled 63%.
- FDA note (PDF p.82): "unclear whether lower doses may maintain efficacy while reducing the risks of fam-trastuzumab deruxtecan." And (PDF p.76): "Lower dose levels not tested: There is insufficient activity and safety information at lower dose levels (< 5.4 mg/kg Q3W)." And: "Minimal effective dose or exposure: Not determined. There is insufficient anticancer activity and safety information at doses < 5.4 mg/kg to determine the minimal effective dose." (PDF p.89.)
- **Dose levels with response data:** All seven levels above (with n and %). **Without:** None among tested levels (3.2 mg/kg had 0 patients).

### 4. Per-dose DLT counts
- **NOT FOUND — the concept does not appear in the review.** The term "DLT" (and "dose-limiting toxicity") occurs **0 times** in the review text. No DLT counts, descriptions, or zero-DLT statement exist for any dose level.
- **Dose levels with DLT data:** None. **Without:** All tested levels.

### 5. DLT window
- **Classification: NOT STATED.** No DLT window (or DLT concept of any kind) appears in the review, so there is nothing from which a window could be stated or derived.

### 6. MTD
- **Not reached.**
- **Quote:** PDF p.89 (§6.2.1): "In Study J101, the MTD of fam-trastuzumab deruxtecan as a single-agent treatment in patients with HER2+ expressing BC was not reached at the dose range of 0.8 to 8.0 mg/kg Q3W."

### 7. FDA dose statements (verbatim)
- PDF p.76 (FDA's Assessment, Table 8, General dosing): "The proposed fam-trastuzumab deruxtecan dosing regimen of 5.4 mg/kg given by intravenous infusion over 90 minutes is acceptable for approval from a clinical pharmacology perspective: • Favorable anti-tumor activity: In pooled analysis, this dosing regimen demonstrated an ORR of 58.3% in patients with HER2-positive BC who have 2 or more prior anti-HER2 therapy. • Lower dose levels not tested: There is insufficient activity and safety information at lower dose levels (< 5.4 mg/kg Q3W). • Positive exposure-response relationships for safety: Higher exposure, higher incidence of adverse events. Interstitial lung disease (ILD) is a significant risk factor, with higher observed incidence at higher dose levels (≥ 6.4 mg/kg)."
- PDF p.82: "unclear whether lower doses may maintain efficacy while reducing the risks of fam-trastuzumab deruxtecan." (Stated as an uncertainty about lower doses, not as a statement that 5.4 mg/kg may not be optimized.)
- **PMR — dose comparison:** None. PMR 3762-1 (PDF p.222) is the confirmatory Phase 3 PFS analysis; other PMRs/PMCs (3762-2 through 3762-17) cover immunogenicity, assays, and CMC/microbiology. No dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **NOT STATED** (no lock date given). Dose selection for U201 was "based on clinical data from the FIH study DS8201-A-J101 and on the prespecified interim ER analysis during the conduct of Study DS8201-A-U201 itself" (PDF p.112) — i.e. the 5.4 mg/kg dose was selected during the Phase 2 study on interim exposure–response analysis, not at the end of Phase 1 escalation alone — but no date is stated.

### D14 FDA verdict category
- **Category 3 — Explicit endorsement.**
- **Determining quote:** FDA's Assessment, PDF p.76: "The proposed fam-trastuzumab deruxtecan dosing regimen of 5.4 mg/kg given by intravenous infusion over 90 minutes is acceptable for approval from a clinical pharmacology perspective." The "unclear whether lower doses may maintain efficacy" remark is an uncertainty about untested lower doses, not a statement that the selected dose may not be optimized, and no dose-comparison PMR exists.

---

## 10. Vorasidenib (VORANIGO) — NDA 218784

**Source:** `vorasidenib-218784-multidiscipline-review.pdf` (336 pp.) / `vorasidenib-review.txt`. Study AG881-C-002 (Phase 1 dose escalation in advanced solid tumors incl. glioma), Study AG120-881-C-001 (perioperative 2-HG study), and Study AG881-C-004 (INDIGO, pivotal Phase 3); approved indication Grade 2 IDH-mutant glioma (astrocytoma/oligodendroglioma) after surgery. Approved dose 40 mg orally once daily (20 mg QD for adolescents <40 kg).
**Page convention for this program:** Several pages of this review (including §6.3.2, printed pp.135–136, and §6.2.2.1 continuation, printed p.112) are image-only in the PDF and were read by rendering the pages to images. Citations below use the review's **printed** page numbers (footer), verified by rendering.

### 1. RP2D
- **Value:** 40 mg orally once daily (QD), formulation F2 (film-coated commercial formulation).
- **History:** 50 mg QD using formulation F1 was selected as the starting dose for the pivotal Study AG881-C-004; 40 mg QD F2 was substituted on the basis of a relative-bioavailability study showing steady-state AUCs of 40 mg F2 comparable to 50 mg F1 (printed p.112).
- **Secondary RP2D:** Pediatric (12 to <17 years): 40 mg QD for body weight ≥40 kg; 20 mg QD for body weight <40 kg (printed p.136, FDA's Assessment §6.3.2.2).
- **Source:** Printed p.112 (§6.2.2.1): "a dose of 50 mg QD using F1 was selected as the starting dose for the pivotal AG881-C-004 study." "These data justified selection of 40 mg QD using F2 for the pivotal study." Printed p.90: "a dose of 50 mg F1 tablets QD was selected for further development. This dosage was initially used in the pivotal Study and switched to 40 mg F2 tablets, supported by establishing the P[rojected comparable exposure]."
- **Dose levels tested (Phase 1, AG881-C-002):** Glioma: 10, 25, 50, 100, 200, 300 mg QD (F1); non-glioma solid tumors: 25, 50, 100, 200 mg QD, 200 mg BID, 400 mg QD; hematologic malignancies (AG881-C-001): up to 1,100 mg QD (printed p.119–120; §8.1). Six dosage levels of 10–300 mg QD (F1) studied in 52 patients with IDH-mutant glioma (printed p.119).

### 2. Per-dose PK
- **No per-dose Cmax/AUC table is given.** Values reported (printed pp.111, 116–117, §6.2.1):
  - 10 mg QD (lowest glioma dose group): AUC0-10hr 230 hr·ng/mL; exposures "correspondingly increased for the higher dose groups (up to 300 mg QD)" — no per-dose values (printed p.111).
  - Steady state, 40 mg (F2) in subjects with glioma (Report AG881-C-004-PK): geometric mean (GeoCV%) Cmax 133 ng/mL (73.4%), AUCss 1,987.6 hr·ng/mL (94.6%) (printed p.116).
  - Single dose 50 mg, healthy subjects (Study PKH-95032-009): fasted Cmax 75.4 ng/mL (43.9%), AUC0-t 2,810 hr·ng/mL (58.5%); fed (low-fat) Cmax 177 ng/mL (27.0%), AUC0-t 3,800 hr·ng/mL (56.7%) (printed p.116).
  - Single-dose exposures at maximum tested doses: advanced hematologic malignancies — Cmax 611.5 ng/mL (96.2%), AUC0-72hr 12,130 hr·ng/mL (98.2%); glioma — Cmax 302 ng/mL (104.0%) [AUC value truncated in extraction; not recorded] (printed p.117).
  - Mean absolute bioavailability 34%; high-fat/high-calorie meal increases Cmax ~3-fold (printed p.119; §6.2.1).
  - Nonclinical efficacious exposure: AUC0-12hr 210 hr·ng/mL for sustained 90% tumor 2-HG inhibition (printed p.111).
- **Dose levels with PK values:** 10 mg QD (AUC0-10hr only), 40 mg F2 steady state, 50 mg single dose. **Without tabulated values:** 25, 100, 200, 300 mg QD (glioma); 200 mg BID, 400 mg QD (non-glioma); hematologic-malignancy doses (other than the maximum-tested-dose summary).
- **Single-dose vs steady-state:** Steady-state values exist only at 40 mg F2; single-dose values at 50 mg and at maximum tested doses.

### 3. Per-dose response
- **No per-dose ORR is given.** Efficacy in glioma is assessed by PFS and by tumor 2-HG suppression, not ORR. Per-dose pharmacodynamic response (perioperative Study AG120-881-C-001, printed p.112):
  - 10 mg QD: median reduction in tumor 2-HG 63.5% (95% CI 22.2–88.4%); mean 2-HG brain tumor tissue-to-plasma ratio 2.94.
  - 50 mg QD: median reduction in tumor 2-HG 92.6% (95% CI 76.1–97.6%); mean tissue-to-plasma ratio 1.69.
  - "Study AG120-881-C-001 showed a dose-dependent reduction in tumor 2-HG following administration of vorasidenib 10 mg QD … and 50 mg QD … compared to untreated control tumors."
- **Dose levels with response data:** 10 mg and 50 mg QD (2-HG reduction only). **Without:** all other tested levels (no ORR or 2-HG data by dose).

### 4. Per-dose DLT counts
- **DLT type identified, but no counts per dose level.** Printed p.111 (§6.2.2.1): "Elevation of liver transaminases was identified as a DLT at dose levels ranging from 100 to 300 mg QD F1." Printed p.119 (§6.3.1): "Dose limiting toxicities (DLTs); Grade 2 or higher liver transaminase (ALT and AST) elevations observed in the 100 mg QD cohort that required dosage modifications. Hence, 50 mg QD F1 which is one dosage level lower than the 100 mg QD was selected for the pivotal Phase 3 Study AG881-C-004." Printed p.175 (§8.1): "Following evaluation of safety and DLTs of liver transaminase increases observed at dose levels of 100 mg QD and higher in subjects with glioma, an additional 6 subjects were enrolled into the 50-mg QD cohort, and an additional cohort at dose level -1 of 10 mg QD was evaluated."
- **No numerical DLT counts per dose level are given** anywhere in the review (no n per level, no total DLT count).
- **Dose levels with DLT data:** 100, 200, 300 mg QD (DLT type: Grade ≥2 ALT/AST elevation; counts not stated). **Without DLT data/counts:** 10, 25, 50 mg QD and all non-glioma levels.

### 5. DLT window
- **Classification: NOT STATED.**
- No sentence in the review states a DLT window length, and no DLT definition is reproduced. Subjects "received continuous daily doses of vorasidenib in 28-day cycles" (printed p.175), but nothing in the review ties DLT assessment to Cycle 1 or to any number of days, so the window cannot be derived from the text either.

### 6. MTD
- **Not established.**
- **Quote:** Printed p.119 (§6.3.1): "The MTD was not established in subjects with advanced hematological malignancies (Study AG881-C-001) or subjects with solid tumors including glioma (Study AG881-C-002)." Also printed p.90: "The maximum tolerated dosage (MTD) was not reached and a dose of 50 mg F1 tablets QD was selected for further development." Maximum doses tested: 1,100 mg QD (hematologic malignancies), 300 mg QD (glioma), 400 mg QD (non-glioma solid tumors) (printed p.120).

### 7. FDA dose statements (verbatim)
- Printed p.112 (FDA's Assessment, §6.2.2.1): "Based on NCA analysis (Study AG881-C-004 and Study Ag881-C-007) and PopPK analysis, there is no clinically meaningful difference in vorasidenib systemic exposures (AUC and Cmax) when vorasidenib is administered either as F1 vs. F2 tablets or F2-A2 vs. F2-A3 tablets (Refer to Section 6.2.1.1)."
- Printed p.112 (FDA's Assessment, §6.2.2.1): "Recommended dosage in adults (≥ 17 years): FDA does not agree with the applicant proposed [REDACTED (b)(4)] dosing [REDACTED (b)(4)]." — The subject of this disagreement is redacted in the review and cannot be determined from the text. The same redacted disagreement is repeated at printed p.135 (§6.3.2.2).
- Printed p.136 (FDA's Assessment, §6.3.2.2): "FDA agrees with the Applicant's proposed body weight cut-off dosing recommendations for pediatric patients (12 to < 17 years old) at 40 mg QD for BW ≥ 40 kg and 20 mg QD for BW < 40 kg."
- Printed p.135 (FDA's Assessment, §6.3.2.1): "The clinical pharmacology review team generally agrees with the Applicant that vorasidenib was investigated in dose escalation and pivotal studies in patients with non-enhancing gliomas with IDH1 and 2 mutations."
- **PMR — dose comparison:** None. Per the executive summary (printed p.27): "Three post-marketing requirements (PMRs) will be issued to address safety in adolescents and adults under [FDAAA]. PMRs will also be issued to assess carcinogenicity in mice and rats and to assess the safety of vorasidenib in patients with severe hepatic impairment." No dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **NOT STATED** (no lock date given). The 50 mg F1 dose was selected after the perioperative 2-HG study and used as the starting dose for the pivotal study; 40 mg F2 was substituted on relative-bioavailability grounds (printed p.112). No date or explicit "end of escalation vs after expansion" statement is given. Note no dose-expansion phase was conducted in AG881-C-002 ("Therefore, no dose expansion as part of this study was conducted", printed p.175).

### D14 FDA verdict category
- **Category 4 — No documented concern.**
- **Reasoning (documented because the call is not straightforward):** No readable FDA statement in the review affirmatively endorses the 40 mg QD adult dose as acceptable/appropriate/supported/optimal, and no readable statement says the dose may not be optimized or that optimality was not determined. The one FDA statement that directly addresses the adult dosing proposal — "FDA does not agree with the applicant proposed [redacted] dosing" (printed pp.112, 135) — is a disagreement whose subject is redacted (b)(4) and therefore cannot be characterized from the text; it is not classifiable as an optimization concern, and it is not a dose-comparison requirement. The readable endorsements concern only formulation equivalence (F1 vs F2) and pediatric weight cut-offs. No dose-comparison PMR exists. I therefore record Category 4, with the redaction flagged so the classification can be revisited if the redacted text becomes available.

---

## 11. Zanubrutinib (BRUKINSA) — NDA 213217

**Source:** `zanubrutinib-213217-multidiscipline-review.pdf` (187 pp.) / `zanubrutinib-review.txt`. Study BGB-3111-AU-003 (Phase 1 dose escalation + expansion, first-in-human) and Study BGB-3111-206 (Phase 2, MCL); approved indication relapsed/refractory mantle cell lymphoma after ≥1 prior therapy. Approved dose 160 mg orally twice daily (BID) or 320 mg orally once daily (QD).

### 1. RP2D
- **Value:** 160 mg orally twice daily (BID); 320 mg orally once daily (QD) is an approved alternative starting dose (same 320 mg total daily dose).
- **Source:** PDF p.15: "The recommended dose of zanubrutinib is 160 mg orally twice daily (BID) or 320mg orally once daily … until disease progression…". PDF p.47: "The recommended dose of zanubrutinib is 160 mg taken orally twice daily or 320 mg taken orally once daily with or without food." PDF p.57 (§6.3.2.2): "a dosing regimen of 320 mg QD is an appropriate alternative starting dose for the general patient population."
- **Dose levels tested (Phase 1, AU-003):** Total daily doses up to 320 mg; regimens in the exposure–response dataset were 40, 80, 160, 320 mg QD or 160 mg BID (PDF p.151). The §6.2.1 summary states "Zanubrutinib total daily dose of up to 320 mg orally (administered as either 160 mg twice daily or 320 mg once daily) were evaluated in patients with B-cell malignancies" (PDF p.50). Individual escalation cohorts below 160 mg BID/320 mg QD are not enumerated by cohort in the review text beyond the 40/80/160/320 mg QD and 160 mg BID regimens in the E-R analysis.

### 2. Per-dose PK
Two sources in the review (values differ slightly by analysis population/method; both recorded):
- **§6.2.1 summary (PDF p.50), geometric mean (%CV), steady state:** 160 mg PO BID (n=55): Cmax 314 ng/mL (46.3%), AUC 2,295 ng·h/mL (36.6%). 320 mg PO QD (n=29): Cmax 543 ng/mL (50.5%), AUC 2,180 ng·h/mL (41.0%). (The AUC column is the 24-hour steady-state AUC — cf. PDF p.180: "AUCss, 24 hr: 2296.0 ng.hr/ml" for 160 mg BID.) Single dose 480 mg in healthy volunteers: Cmax 406 ng/mL (31%), AUC0-inf 3,060 h·ng/mL (26%). Range of linear PK: 40–320 mg orally once daily. Median tmax 2 h; terminal half-life 2–4 h; CL/F 182 L/h (37%).
- **Appendix Table 64 (PDF p.172, printed p.171), observed mean Cmax / AUC by dose** (multiple dosing AUC is AUC8h,ss per footnote; single-dose AUC is AUC0-24):
  - Single dose, healthy volunteers: 80 mg — Cmax 163, AUC 683; 160 mg — 216, 1,230; 320 mg — 532, 3,431; 160 mg BID — 231, 1,088.
  - Multiple dose, patients: 40 mg QD — Cmax 79, AUC 339; 80 mg QD — 179, 595; 160 mg QD — 390, 1,277; 320 mg QD — 608, 2,279; 160 mg BID — 344, 1,195. (Units ng/mL and ng·hr/mL.)
- **Dose levels with PK values:** 40, 80, 160, 320 mg QD and 160 mg BID (multiple-dose, patients); 80, 160, 320 mg single-dose (healthy volunteers). **Without:** None among the regimens in the E-R dataset.
- **Fed/fasted:** No clinically significant food effect; high-fat meal: Cmax +3%, AUC0-inf −7%; low-fat meal: Cmax +51%, AUC0-inf +12% (PDF p.50).
- **Steady-state daily AUC:** 160 mg BID AUCss,24hr 2,296.0 ng·hr/mL vs 80 mg BID 1,269.4 ng·hr/mL (PDF p.180).

### 3. Per-dose response (ORR, MCL)
- Table 3 (PDF p.53, AU-003, MCL): 160 mg BID (n=14): ORR 12/14 (85.7%) — CR 4 (28.6%), PR 8 (57.1%); 320 mg QD (n=18): ORR 15/18 (83.3%) — CR 4 (22.2%), PR 11 (61.1%); overall (n=32): 27 (84.4%). "There was no clinically meaningful difference in response between the two regimens."
- Study BGB-3111-206 (160 mg BID, n=86): ORR 83.7%, median DOR 19.5 months (PDF p.46).
- E-R: "There was no significant relationship between zanubrutinib exposure and overall response rate" (PDF p.52).
- **Dose levels with response data:** 160 mg BID and 320 mg QD only. **Without:** 40, 80, 160 mg QD (no ORR by dose for these levels).

### 4. Per-dose DLT counts
- **NOT FOUND in the review.** "DLT" appears in the AU-003 endpoint listing ("Part 1 320mg … DLTs", PDF p.66), in the dose-escalation/DLT rules (PDF p.85–87: 3+3 design, "If 0 of the patients in the cohort experience a DLT by the end of Cycle 1…", "If 1 out of 6 patients experience a DLT during DLT assessment period…"), and in a protocol-amendment note (DLT definition change for non-hematologic Grade 3 events, PDF p.89). **No DLT counts per dose level, no DLT descriptions, and no statement of zero DLTs are given.**
- **Dose levels with DLT data:** None. **Without:** All tested levels.

### 5. DLT window
- **Classification: NOT STATED.**
- **Reasoning:** The review states DLTs were assessed "by the end of Cycle 1" (PDF p.85, AU-003 schema: "If 0 of the patients in the cohort experience a DLT by the end of Cycle 1, the dose to be administered in the next cohort will be increased…") and refers to a "DLT assessment period" (PDF p.86) — but it never states the length of a cycle for Study AU-003, the dose-escalation study. The only "28-day cycles" statement in the review concerns a different study, BGB-3111-206 ("All patients received zanubrutinib 160 mg … twice daily in repeated 28-day cycles", PDF p.69). Deriving a 28-day DLT window for AU-003 would require assuming the cycle length carries across studies, which the text does not state. The window length therefore cannot be stated or derived from the text alone.

### 6. MTD
- **Not reached.**
- **Quote:** PDF p.50 (§6.2.1): "The MTD was not reached. Zanubrutinib total daily dose of up to 320 mg orally (administered as either 160 mg twice daily or 320 mg once daily) were evaluated in patients with B-cell malignancies, including relapsed or refractory MCL."

### 7. FDA dose statements (verbatim)
- PDF p.57 (§6.3.2.2): "Yes. The proposed zanubrutinib dose of 160 mg BID resulted in a high ORR and durable responses in patients with MCL who have received at least one prior therapy. In addition, a dosing regimen of 320 mg QD is an appropriate alternative starting dose for the general patient population based on the PK, PD, safety, and efficacy data as described above."
- PDF p.47: "In addition to the Applicant's proposed starting dose of 160 mg twice daily, the starting dose of 320 mg once daily was included as a starting dose option, supported by safety a[nd efficacy data]."
- PDF p.52 (E-R): "There was no significant relationship between zanubrutinib exposure and overall response rate."
- **PMR — dose comparison:** None. PMRs (§13, PDF p.134–135) are: (1) accelerated-approval confirmatory trial (zanubrutinib + rituximab vs bendamustine + rituximab in MCL), (2) hepatic-impairment-related and (3) CYP3A drug-interaction PK analyses. No dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **NOT STATED** (no lock date given). The review states only prospectively that "The RP2D and regimen of zanubrutinib will be determined based on PK, BTK inhibition in PBMCs, safety and tolerability and preliminary efficacy" (PDF p.89). No date or explicit "end of escalation vs after expansion" statement is given.

### D14 FDA verdict category
- **Category 3 — Explicit endorsement.**
- **Determining quote:** PDF p.57: "Yes. The proposed zanubrutinib dose of 160 mg BID resulted in a high ORR and durable responses in patients with MCL… In addition, a dosing regimen of 320 mg QD is an appropriate alternative starting dose for the general patient population…" No dose-comparison PMR and no optimization-concern language appear in the review.

---

## 12. Zenocutuzumab (BIZENGRI) — BLA 761352

**Source:** `zenocutuzumab-761352-multidiscipline-review.pdf` (305 pp.) / `zenocutuzumab-review.txt`. Study MCLA-128-CL01 (Part 1 dose escalation in non-NRG1+ solid tumors; Part 2 expansion / eNRGy trial in NRG1 fusion-positive NSCLC, PDAC and other solid tumors); approved indication advanced unresectable/metastatic NRG1 fusion-positive NSCLC and PDAC after prior systemic therapy.

### 1. RP2D
- **Value:** 750 mg IV every 2 weeks (Q2W); initial infusion over 4 hours, subsequent infusions over 2 hours.
- **Source:** PDF p.91–92 (§6.2.1): "The recommended dosage of zenocutuzumab is 750 mg every 2 weeks (750 mg Q2W), administered by intravenous infusion (initial infusion over 4 hours." PDF p.119: "Dose selection: The recommended phase 2 dose chosen for zenocutuzumab monotherapy in the eNRGy study was 750 mg IV Q2W." No secondary RP2D.
- **Dose levels tested:** 40, 80, 160, 240, 360, 480, 600, 750 and 900 mg Q3W (dose escalation, n=28); 400 mg Q1W (with 800 mg loading dose); 750 mg Q3W (expansion, n=101); 750 mg Q2W (PDF p.167, p.269).

### 2. Per-dose PK
- **No per-dose Cmax/AUC table is given in the review.** PK is described qualitatively and via population PK exposure metrics pooled across regimens:
  - Concentration–time profiles after the first dose showed a clear increase of half-life with increasing dose; in the 480–900 mg Q3W range curves run more or less in parallel, "suggesting linear PK at dose levels of 480 mg and above" (PDF p.100). "This dose-dependent change in half-life is consistent with target mediated drug disposition typically observed for monoclonal antibodies."
  - Steady-state geometric mean half-life 8.0 days (PDF p.93).
  - At 750 mg Q2W: "The observed trough concentrations after the first dose of 750 mg Q2W was higher than 10 μg/mL in almost all patients" (PDF p.95).
  - Population PK exposure metrics, pooled across regimens (PDF p.292, §19.4.2): Cavg,ss median 74.1 µg/mL (range 1.05–174); Cmax after first dose median 223 µg/mL (range 13.1–456); Cmax at steady state median 243 µg/mL (range 13.1–554).
- **Dose levels with per-dose Cmax/AUC values:** None (no per-dose values tabulated). **Without:** All tested levels (40–900 mg Q3W, 400 mg Q1W, 750 mg Q2W/Q3W).
- No fed/fasted considerations (IV infusion).

### 3. Per-dose response (ORR)
- **No ORR by dose level is reported for the dose-escalation cohorts.** The review states activity in the initial dose-finding cohorts "was only observed in the narrow sub-group of patients with NSCLC and PDAC harboring an NRG1 gene fusion (NRG1+), and not in broader patient groups with solid tumors" (PDF p.91), without per-dose response counts.
- At the RP2D (750 mg Q2W, eNRGy, BICR-assessed, previously treated): NSCLC ORR 33% (21/64; 95% CI 22–46), median DOR 7.4 months (PDF p.165); PDAC ORR 40% (12/30; 95% CI 23–59) (PDF p.24). Treatment-naïve NSCLC ORR 36% (4/11) (PDF p.157).
- E-R (single dose level, 750 mg Q2W, n=129 eNRGy patients): "A positive trend for exposure-response (ER) relationships was observed between exposure (Cave,ss) and response (overall response rate and duration of response)" (PDF p.91) — FDA cautions interpretation "due to potential confounding factors and data limitations, as only one dose level was tested" (PDF p.96).
- **Dose levels with response data:** 750 mg Q2W only. **Without:** All other dose levels/regimens.

### 4. Per-dose DLT counts
- **0 DLTs in all nine Q3W dose-escalation cohorts:** Table (Applicant, MCLA-128-CL01 dose escalation, Safety Set; PDF p.167): "Patients with at least one DLT" = 0 at 40 mg (N=1), 80 mg (N=2), 160 mg (N=1), 240 mg (N=3), 360 mg (N=3), 480 mg (N=3), 600 mg (N=6), 750 mg (N=6), 900 mg (N=3) — total 0/28 (0.0%). No DLT descriptions are given (none occurred).
- **Dose levels with DLT data:** All nine Q3W escalation levels. **Without:** 400 mg Q1W, 750 mg Q3W expansion, 750 mg Q2W (no DLT counts reported for these regimens).

### 5. DLT window
- **Classification: NOT STATED.**
- **Reasoning:** No DLT window, DLT observation period, DLT evaluation period, or "first-cycle DLT" statement appears anywhere in the review. A 4-week cycle is stated only for the eNRGy study ("Zenocutuzumab was administered intravenously (IV) over 2 hours (h), with a 4-week cycle", PDF p.119) — i.e., for the expansion/RP2D regimen, not for the dose-escalation study in which DLTs were assessed — and no statement links DLT assessment to Cycle 1 in that study. The window length in days therefore cannot be stated or derived from the text alone.

### 6. MTD
- **Not reached.**
- **Quote:** PDF p.91 (§6.1): "Zenocutuzumab monotherapy was studied over a dose range of 40 to 900 mg Q3W, at 400 mg Q1W (with 800 mg loading dose) and 750 mg Q2W, and the maximum tolerated dose (MTD) was not reached." Also PDF p.96: "No maximum tolerated dose was achieved up to 900 mg Q3W dose of zenocutuzumab." The Applicant notes "The dosing regimen of zenocutuzumab was not selected based on an maximum tolerated dose (MTD) approach" (PDF p.95).

### 7. FDA dose statements (verbatim)
- PDF p.91 (§6.1, FDA's Assessment): "Based on the clinical pharmacology review, although there is a lack of dosage optimization in the current proposed patient population, the recommended dosage of zenocutuzumab in the proposed patient population is acceptable based on the review considerations described below."
- PDF p.96 (§6.2.2.1, FDA's Assessment): "The proposed dosage of 750 mg Q2W, through IV infusion (infusion duration 4 hours) is supported by a clinically meaningful overall response rate, duration of response, and no positive trends in ER relationships for safety."
- PDF p.96: "FDA generally agrees with the Applicant's position on PK studies and exposure-response analyses for dose selection." And: "The nonclinical data/information on receptor occupancy (saturation of HER3 target) provided by the Applicant can only be considered supportive; the nonclinical data would also likely be supportive of the other dosing regimens tested (based on trough concentrations). While the nonclinical data provide supportive information, they do not significantly contribute to distinguishing between the clinically tested doses for optimization."
- PDF p.91: "A positive trend for efficacy-exposure relationship between exposure (Cavg,ss) and response (overall response rate & duration of response) at one dose level at 750 mg was observed; however, the interpretation of the efficacy-exposure relationship should be approached with caution due to potential confounding factors and data limitations, as only one dose level was tested."
- **PMR — dose comparison:** None. PMRs (§13, PDF p.253–254): PMR 1 — confirmatory trial of zenocutuzumab 750 mg Q2W in ≥100 evaluable NRG1+ NSCLC patients; PMR 2 — confirmatory trial of 750 mg Q2W in ≥50 evaluable NRG1+ PDAC patients; PMR 3 — comprehensive integrated safety analysis (IRR/hypersensitivity/anaphylaxis, ILD/pneumonitis, left ventricular dysfunction). PMCs 1–3: neutralizing-antibody assay validation and in vitro diagnostic device validation. No dose-comparison or dose-optimization study is required.

### 8. Dose-lock point/date
- **NOT STATED** (no lock date or end-of-escalation vs after-expansion statement found in the review).

### D14 FDA verdict category
- **Category 2 — Explicit optimization concern.**
- **Determining quote:** PDF p.91: "although there is a lack of dosage optimization in the current proposed patient population, the recommended dosage of zenocutuzumab in the proposed patient population is acceptable…" Per the priority rule, the explicit optimization concern (Category 2) outranks the accompanying endorsement ("acceptable") and the "supported by…" statement on PDF p.96. There is no dose-comparison PMR (Category 1 does not apply).
