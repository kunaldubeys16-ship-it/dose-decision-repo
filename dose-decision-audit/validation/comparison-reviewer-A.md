# Comparison — Reviewer A independent extraction vs first extraction
## Dose-Decision Audit validation (13 programs)

**Date:** 2026-11-30
**Comparison agent — no new extraction performed; no analysis re-run; no adjudication.**
**Sources compared:**
- Independent extraction: `independent-extraction-reviewer-A.md` (Reviewer A)
- First extraction: `first-extraction-for-reviewer-A.md` (values from `fda_case_studies.sqlite`, as given in that file)

**Method notes (read before adjudicating):**
- 9 fields per program × 13 programs = **117 fields compared**.
- Verdicts: **AGREE** (including "AGREE (trivial)" for formatting/rounding/unit differences, e.g. 16.0% vs 16%, ng/mL vs µg/mL, nM vs µg/mL) or **DISAGREE**. Where a field is NOT STATED / NOT FOUND in one extraction and given in the other, that is marked DISAGREE, per instructions.
- **D14 (field 9):** the first-extraction file does **not** state an explicit D14 category number for any program. It gives `PMR dose study: 0/1` plus an FDA-view summary. The D14 value shown for the first extraction below is therefore **inferred by this comparison agent** from those two items (PMR dose study = 1 → category 1; PMR = 0 plus "not determined optimal / not optimal" language → category 2; PMR = 0 plus endorsement language → category 3). Inferred D14 verdicts are labelled "(inferred)" and the coordinator should treat them as provisional.
- **Per-dose response "n":** in the first-extraction file each per-dose row has a cohort `n=` and an ORR `ORR: X% (n=Y)` where Y is responders. In the independent extraction, "n" is usually the ORR denominator (evaluable N). Where % and responder count agree but the row cohort n differs from the independent reviewer's ORR denominator, that is noted but **not** counted as a disagreement, because the two "n"s are different quantities (cohort size vs evaluable subset). A disagreement is recorded only where % / responder count conflict, or a per-dose value is present in one extraction and absent (NOT FOUND / not extractable) in the other for the same dose level.
- **Per-dose PK "n":** same logic — availability (which dose levels have numeric Cmax/AUC) and the values themselves are compared; summary PK (e.g. accumulation, half-life) that is not a per-dose Cmax/AUC value is noted but does not by itself flip a verdict.
- For every DISAGREE, the independent reviewer's source page is quoted where the independent file gives one; where the independent file gives no page for that item, that is stated explicitly ("no page cited in independent file").
- "First extraction" values are reproduced exactly as given in `first-extraction-for-reviewer-A.md`, including its `NULL` / `?` markers and its row splits (e.g. separate RP2D / Phase 2 rows for the same dose).

## Summary counts

| | Agree | Disagree | Total |
|---|---:|---:|---:|
| **All fields** | **95** | **22** | **117** |

**Per field (13 programs each):**

| Field | Agree | Disagree |
|---|---:|---:|
| 1. RP2D (incl. secondary RP2D) | 11 | 2 |
| 2. Per-dose PK | 5 | 8 |
| 3. Per-dose response | 10 | 3 |
| 4. Per-dose DLT counts | 11 | 2 |
| 5. DLT window | 13 | 0 |
| 6. MTD | 11 | 2 |
| 7. FDA dose statements and dose-comparison PMR | 12 | 1 |
| 8. Dose-lock point/date | 10 | 3 |
| 9. D14 FDA verdict category (1–4) | 12 | 1 |

**Per program:**

| Program | Agree | Disagree |
|---|---:|---:|
| Adagrasib | 7 | 2 |
| Amivantamab | 7 | 2 |
| Asciminib | 7 | 2 |
| Avapritinib | 7 | 2 |
| Belzutifan | 9 | 0 |
| Dostarlimab | 8 | 1 |
| Elranatamab | 6 | 3 |
| Epcoritamab | 5 | 4 |
| Glofitamab | 7 | 2 |
| Inavolisib | 8 | 1 |
| Mobocertinib | 8 | 1 |
| Pemigatinib | 9 | 0 |
| Pirtobrutinib | 7 | 2 |

---

## 1. Adagrasib

### 1. RP2D — **DISAGREE**
- Independent: **600 mg BID oral, without regard to food**; Phase 2 starting dose. Secondary RP2D: **400 mg BID** lower-dose cohort being evaluated in Study 849-001 (ongoing at time of review). (No page cited in independent file for the secondary RP2D.)
- First: **600 mg BID** only; no secondary RP2D, no food note.
- Reason: secondary RP2D 400 mg BID is given in the independent extraction and absent in the first extraction.

### 2. Per-dose PK — **DISAGREE**
- Independent: **No numeric per-dose Cmax/AUC table in extractable text; Table 51 (pp. 264–265) is an image.** Dose levels with numeric per-dose PK data: none extractable. Summary values only: Cave,ss 2100 ng/mL at 600 mg BID; Cmax,ss exposure–response range 282–12600 ng/mL; steady state within 8 days, ~6-fold accumulation.
- First: 600 mg BID **PK: YES, Cmax = 2.5, AUC = ? (?, steady state)**; PK: NO at 150 QD, 300 QD, 400 BID, 600 QD, 1200 QD.
- Reason: first extraction records a numeric per-dose Cmax (2.5) at 600 mg BID; independent extraction records no numeric per-dose PK as extractable (Table 51, pp. 264–265, is an image).

### 3. Per-dose response — **AGREE (trivial)**
- Independent: 600 mg BID Cohort A ORR **42.9% (48/112)** BICR; 400 mg BID preliminary ORR **67% (4/6, all PRs)**, confirmed 50% (2/4). Escalation QD cohorts (150, 300, 600, 1200 mg QD, n = 1 each): no per-dose ORR.
- First: 400 BID ORR **66.7% (n = 4)**; 600 (Phase 2) ORR **42.9% (n = 48)**; ORR: NO at 150 QD, 300 QD, 600 QD, 1200 QD, and at the 600 BID row itself.
- Note: 66.7% vs 67% is rounding (trivial). The 42.9% value agrees; the first extraction places it on a separate "600 (Phase 2)" row rather than the 600 BID row.

### 4. Per-dose DLT counts — **AGREE**
- Independent: **3/18 at 600 mg BID** (17% probability); descriptions NOT STATED. Other dose levels: no DLT data stated.
- First: 600 BID DLT count **3**; all other dose rows DLT count NULL.
- Note: count (3) agrees; denominator (18) is given only in the independent extraction.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.** No explicit window; schedule of assessments (p. 140) shows Cycle 1 Days 1/8/15 but no DLT window.
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **NOT STATED.** No MTD value; no statement that MTD was reached or not reached.
- First: MTD reached: **not stated**.

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "the 600 mg BID dosage may not be optimized from a PK, safety, and efficacy standpoint" (p. 22); "has not been determined whether 600 mg BID represents an optimal dose …" (pp. 87, 91); "Dose optimization is undetermined …" (pp. 134–135). **PMR 2 (pp. 202–203):** randomized trial, 600 mg BID vs an alternative daily dosage; final protocol 10/2022, study completion 06/2025, final report 10/2025.
- First: FDA view: Not determined optimal — limited evaluation at other doses; 79% Grade ≥3 TEAEs and 82% dose reduction/interruption at 600 mg BID. PMR dose study: **1**. PMR 2 (Section 13, PDF pp. 202–203): randomized 600 mg BID vs an alternative daily dosage; protocol 10/2022, completion 06/2025, report 10/2025; also tests dosing with food.
- Note: PMR presence, content and dates agree. The first extraction adds the 79% / 82% toxicity figures and the food-testing detail, which are not in the independent extraction §7.

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.** No date; Amendment 3 "Implemented the Phase 2 dosing regimen", no date given.
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **AGREE**
- Independent: **1 — Dose-comparison requirement** (PMR 2, pp. 202–203).
- First: **1 (inferred)** — PMR dose study = 1.

---

## 2. Amivantamab

### 1. RP2D — **AGREE**
- Independent: **1050 mg (<80 kg) / 1400 mg (≥80 kg) IV once weekly × 4 weeks then every 2 weeks**, 28-day cycles; first dose split over 2 days (350 mg Day 1 + remainder Day 2). Agreed at End-of-Phase 1 meeting 11 Feb 2019. No secondary RP2D.
- First: **1050 mg (<80 kg) / 1400 mg (≥80 kg) IV weekly × 4 then q2w**.
- Note: dose/schedule agree; split-dose and cycle detail are given only in the independent extraction.

### 2. Per-dose PK — **AGREE**
- Independent: **No numeric per-dose Cmax/AUC table in extractable text.** Dose-proportional AUC0–168h ≥350 mg after first dose; accumulation ratios 2.88 (SD 0.68) at 1050 mg, 3.03 (0.82) at 1400 mg after weekly induction; 2.44 (0.54) at steady state.
- First: PK: **NO** at every dose row (140, 350, 700, 1050, 1400, 1750 mg).
- Note: both record no numeric per-dose Cmax/AUC; the independent extraction's summary PK (accumulation ratios etc.) is not a per-dose table.

### 3. Per-dose response — **AGREE**
- Independent: RP2D 1050 mg ORR **34.1% (95% CI 24.8–44.9)**; RP2D 1400 mg ORR **45.5%**; non-RP2D 1400 mg (<80 kg) ORR **42.9% (95% CI 28.0–59.1)** in the clinical pharmacology section, and **42.3% (n = 26) vs 47.6% (n = 21)** at RP2D ≥80 kg in the dose-response section (different cutoffs — both recorded). Primary efficacy population ORR 40%; BICR 39.5% (95% CI 30.4–49.1), N = 114.
- First: 1050 (RP2D) ORR **34.1% (n = ?)**; 1050 (Phase 2) ORR **39.5% (n = 32)**; 1050 (Phase 2, expanded) ORR **39.5% (n = 45)**; 1400 (non-RP2D) ORR **42.3% (n = 11)**; 1400 (RP2D) ORR **47.6% (n = 10)**.
- Note: each first-extraction value matches one of the independent extraction's recorded values/cutoffs (34.1%; 39.5% = 45/114 BICR; 42.3% = 11/26 responders; 47.6% = 10/21 responders). The independent extraction additionally records 45.5% for RP2D 1400 mg and 42.9% for non-RP2D 1400 mg from another section/cutoff, which are not in the first extraction. No per-dose ORR at 140/350/700 mg in either extraction.

### 4. Per-dose DLT counts — **DISAGREE**
- Independent: **1 AE meeting DLT criteria** — Grade 3 myalgia, single subject, 1050 mg cohort (US), during the post-DLT evaluation period. No DLTs during the DLT evaluation period stated. **Other doses: no per-dose DLT data.** (No page cited in independent file for this item.)
- First: DLT count **1 at 1050 mg**; DLT count **0 at 140, 350, 700, 1400 (non-RP2D), 1400 (RP2D) and 1750 mg**; NULL at 1050 (RP2D).
- Reason: the count of 1 at 1050 mg agrees, but the first extraction gives explicit 0 counts at five other dose levels where the independent extraction records no per-dose DLT data.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.** Only "DLT evaluation period" / "post-DLT evaluation period" mentioned, no day length; cycle is 28 days but the review never states DLTs were assessed in Cycle 1 nor that the evaluation period = one cycle.
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **NOT REACHED** — "no identifiable maximum tolerated dose" up to 1750 mg (FDA concurs, pp. 68–69, 77).
- First: MTD reached: **no**.

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "FDA agrees with the Applicant's position regarding the proposed amivantamab dosing regimen" (p. 75); dose "is appropriate for patients with metastatic NSCLC with Exon 20ins mutation …" (p. 77, FDA concurs). PMR: confirmatory randomized Phase 3, not dose-comparison; PMCs: CHRYSALIS final results, Black/African American representation, tissue-based IVD validation.
- First: FDA view: Concurred with RP2D; numerically higher ORR at non-RP2D 1400 mg in <80 kg patients (42.9% vs 34.1% at RP2D 1050 mg) called inconclusive (small numbers / possibly higher exposure). PMR dose study: **0**. PMR is a confirmatory randomized Phase 3; PMCs as in independent extraction (PDF pp. 209–210).
- Note: PMR absence and FDA concurrence agree; the first extraction adds the "inconclusive" comment on the non-RP2D ORR comparison.

### 8. Dose-lock point/date — **DISAGREE**
- Independent: RP2D determined/agreed **11 Feb 2019** EOP1 meeting; "no explicit 'locked' date beyond that." (No page cited in independent file for this item.)
- First: Dose-lock point: **not stated** | date: NULL.
- Reason: the independent extraction gives an RP2D agreement date (11 Feb 2019); the first extraction records dose-lock as not stated. Flag for adjudicator: the independent extraction itself qualifies this as an agreement date, not an explicit "lock" date.

### 9. D14 category — **AGREE**
- Independent: **3 — Explicit endorsement** ("FDA agrees with the Applicant's position regarding the proposed amivantamab dosing regimen", p. 75).
- First: **3 (inferred)** — PMR dose study = 0, FDA concurred with RP2D.

---

## 3. Asciminib

### 1. RP2D — **DISAGREE**
- Independent: **40 mg BID** (non-T315I CML-CP); alternative **80 mg QD** (same 80 mg total daily); **200 mg BID** for T315I mutation. RP2D 40 mg BID selected "based on available safety, efficacy and PK data at time point of decision". FDA: "the recommended dosages of 40 mg BID or 80 mg QD are acceptable" (p. 95).
- First: **40 mg BID (non-T315I) / 200 mg BID (T315I)**; no 80 mg QD alternative listed.
- Reason: the 80 mg QD alternative RP2D is given in the independent extraction (p. 95) and absent in the first extraction.

### 2. Per-dose PK — **AGREE (trivial)**
- Independent: Table 15 steady-state (p. 102): 80 mg QD Cmax **1781 ng/mL**, AUCtau **15112 ng·h/mL**; 40 mg BID Cmax **793**, AUCtau **5262**; 200 mg BID Cmax **5642**, AUCtau **37547**. Dose levels with numeric PK data: 40 mg BID, 80 mg QD, 200 mg BID only (Tables 15, 56).
- First: 40 BID PK YES Cmax **0.793**, AUC **5.262** (0–12h tau, steady state); 80 QD PK YES Cmax **1.781**, AUC **15.112** (0–24h tau, steady state); 200 BID (T315I, expansion) PK YES Cmax **5.642**, AUC **37.547** (0–12h tau, steady state); PK: NO at all other dose rows.
- Note: values agree exactly after unit conversion (ng/mL → µg/mL; e.g. 793 ng/mL = 0.793 µg/mL). Row-split note: the first extraction assigns the 200 mg BID PK to the T315I-expansion row only (200 BID non-T315I row PK: NO); the independent extraction does not split the 200 mg BID PK by T315I status.

### 3. Per-dose response — **AGREE**
- Independent: endpoint is **MMR, not ORR**. X2101 non-T315I: 40 mg BID overall MMR **15/25 (60.0%)**, by Week 24 **4/25 (16.0%)**; 80 mg QD overall **7/14 (50.0%)**, by Week 24 **4/14 (28.6%)**. T315I 200 mg BID: MMR **22/45 (48.9%)** any time; cumulative by Week 24 **42.2%**.
- First: 40 BID ORR **16.0% (n = 4)**; 80 QD ORR **28.6% (n = 4)**; 200 BID (T315I, expansion) ORR **42.2% (n = 19)**; ORR: NO at all other dose rows.
- Note: the first extraction's values are the Week 24 / cumulative-by-Week-24 MMR values (4/25 = 16.0%; 4/14 = 28.6%; 19/45 = 42.2%), labelled "ORR". They agree exactly with the independent extraction's Week 24 figures. The independent extraction additionally records overall MMR (60.0%, 50.0%, 48.9%), which is not in the first extraction.

### 4. Per-dose DLT counts — **AGREE**
- Independent: **NOT FOUND** in review text (only endpoint definition + "DLTs in the DDS" summaries; 8 DLT matches total). No per-dose DLT counts.
- First: DLT count **NULL** at every dose row.

### 5. DLT window — **AGREE**
- Independent: **STATED — 28 days.** "The primary endpoint was the incidence of DLTs in Cycle 1 (each cycle was defined as 28 days)" (p. 162); "period for DLT observation/assessment added (within the first 28 days (Cycle 1) of study treatment)" (Amendment 6, p. 167).
- First: DLT window (days) **28**.

### 6. MTD — **AGREE**
- Independent: **NOT REACHED** up to 280 mg BID.
- First: MTD reached: **no**.

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "the recommended dosages of 40 mg BID or 80 mg QD are acceptable" (p. 95); "the recommended dosage of 200 mg BID is acceptable" (p. 95). FDA caveat (pp. 95–96): "The positive E-R for efficacy and relatively flat E-R for safety indicate that a higher dose … might achieve higher MMR rate without increasing toxicity … However, there is limited data currently at higher doses to support a robust benefit/risk assessment." PMR #3 (p. 262): pediatric dose-finding PMR (PREA) — NOT an adult dose-comparison PMR. PMR #1: ASCEMBL 24-month follow-up.
- First: FDA view: Acceptable but possibly not fully optimized — higher dose "might achieve higher MMR rate without increasing toxicity"; limited data at higher doses. PMR dose study: **0**. PMRs (Section 13, PDF p. 262): #1 96-week ASCEMBL follow-up; #2 redacted (b)(4); #3 PREA pediatric dose study; clinical-pharmacology PMRs DDI-related only.
- Note: PMR absence (adult dose-comparison) and the caveat content agree.

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.** No lock date; "at time point of decision" — no date.
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **DISAGREE (inferred first-extraction value)**
- Independent: **3 — Explicit endorsement** (borderline — flagged for adjudicator). Determining quote: "the recommended dosages of 40 mg BID or 80 mg QD are acceptable" (p. 95). The FDA caveat about a higher dose possibly achieving higher MMR "does not state the dose 'may not be optimized'"; no adult dose-optimization PMR.
- First: **no explicit D14 category in the file; inferred 2** — PMR dose study = 0, but FDA view is worded "Acceptable but possibly not fully optimized", which on the independent file's category-2 definition ("FDA states dose may not be optimized, optimality not determined …") reads as a category-2 trigger.
- Reason: the two extractions agree on the underlying FDA words and on PMR absence, but they point to different D14 categories once the first extraction's "possibly not fully optimized" wording is mapped to a category. The independent reviewer explicitly judged this caveat as not meeting category 2. Coordinator to adjudicate; the first extraction itself assigns no D14 number.

---

## 4. Avapritinib

### 1. RP2D — **AGREE**
- Independent: **300 mg QD oral on an empty stomach.** MTD 400 mg QD initially determined; Part 2 initiated at MTD 400 mg; starting dose reduced to 300 mg due to high rate of CNS AEs. "The 400 mg QD dose is the maximum tolerated dose in the target patient population" (p. 126).
- First: **300 mg QD**.
- Note: RP2D agrees; the MTD/history detail is given only in the independent extraction (see also field 6).

### 2. Per-dose PK — **DISAGREE**
- Independent: 300 mg QD: single dose C1D1 geometric mean AUC0–24h **4140 ng·h/mL**, Cmax **264 ng/mL**; steady state C1D15 AUC0–24h **15,400**, Cmax **813 ng/mL**. "Tables 61–63 per-dose PK are images (not extractable). Numeric per-dose Cmax/AUC available only for 300 mg QD in extractable text." (No page cited in independent file for the Tables 61–63 statement.)
- First: PK YES at **30, 60, 90, 135, 200, 300 and 400 mg**, all at 0–24h, C1D15 (steady state) — e.g. 30 mg Cmax 0.074 / AUC 1.37; 60 mg 0.154 / 2.98; 90 mg 0.233 / 4.56; 135 mg 0.424 / 7.82; 200 mg 0.503 / 9.55; 300 mg **0.813 / 15.4**; 400 mg 1.04 / 19.4.
- Reason: the 300 mg values agree exactly after unit conversion (813 ng/mL = 0.813 µg/mL; 15,400 ng·h/mL = 15.4), but the first extraction gives numeric per-dose PK for six additional dose levels (30, 60, 90, 135, 200, 400 mg) where the independent extraction records numeric per-dose PK as available only for 300 mg QD in extractable text.

### 3. Per-dose response — **DISAGREE**
- Independent: Exon 18 (mostly D842V): ORR **84% / 89%** (p. 86 table, 300 vs 400 mg columns — exact attribution uncertain in text); 300 mg starting dose ORR **87.5% (95% CI 71–96.5)** vs 400 mg (Table 65 is an image — **400 mg ORR value not in text**). 4L+ GIST without D842V: 300 mg ORR **15.4%** vs 400 mg **14.3%**.
- First: 300 mg ORR **87.5% (n = 28)**; 300 (/400, Phase 2, exon 18) ORR **84.0% (n = 36)**; 400 mg ORR **72.7% (n = 8)**.
- Reason: the 87.5% (300 mg) and 84.0% values agree, but the first extraction gives a 400 mg ORR of **72.7% (n = 8)**, which the independent extraction records as not in the review text (Table 65 is an image). The independent extraction's 89% column value and the 4L+ GIST values (15.4% / 14.3%) are not in the first extraction.

### 4. Per-dose DLT counts — **AGREE**
- Independent: **NOT FOUND** — "DLT" / "dose-limiting" appears 0 times in avapritinib-review.txt (verified by grep). Counts and window both NOT FOUND / NOT STATED.
- First: DLT count **NULL** at every dose row.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED** (no DLT mention at all in the review text).
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **Identified — 400 mg QD.** "The 400 mg QD dose is the maximum tolerated dose in the target patient population" (p. 126).
- First: MTD reached: **yes** (no value stated in the first-extraction header).

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "The proposed avapritinib dosing regimen of 300 mg orally once daily on an empty stomach is effective and appears to have a manageable safety profile" (p. 53); "The proposed dosage is effective and has a manageable safety profile" (p. 55). PMR-3: PK trial to determine appropriate dose in severe hepatic impairment (not dose-comparison). PMR-1/2: CNS AEs and intracranial hemorrhage characterization. PMC-1: companion diagnostic.
- First: FDA view: Effective and tolerable — "The proposed dosage of 300 mg QD is effective and shows to have a manageable safety profile" (p. 60); FDA agreed with pooling 300/400 mg efficacy data; no "not optimal" language. PMR dose study: **0**. PMR-1 CNS adverse-reaction analysis, PMR-2 intracranial-hemorrhage analysis, PMR-3 severe-hepatic-impairment PK dose trial (special-population dose-finding, not a 300-vs-400 mg comparison); PMC-1 companion diagnostic.
- Note: PMR absence (dose-comparison) and the endorsement content agree.

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.** No lock date.
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **AGREE**
- Independent: **3 — Explicit endorsement** (p. 53 quote above).
- First: **3 (inferred)** — PMR dose study = 0, effective / manageable safety profile, no "not optimal" language.

---

## 5. Belzutifan

### 1. RP2D — **AGREE**
- Independent: **120 mg QD.** Selected from PK/PD/safety in study 001; erythropoietin suppression saturated at 120 mg; exposure plateau above. No secondary RP2D.
- First: **120 mg QD**.

### 2. Per-dose PK — **AGREE**
- Independent: Dose-proportional Cmax/AUC 20–240 mg QD, single and multiple doses. Steady-state geometric mean at 120 mg QD: advanced RCC Cmax **1.7 µg/mL**, AUC0-tau **18.1 µg·hr/mL**; VHL-RCC predicted Cmax 1.4 µg/mL, AUC 16.7 µg·hr/mL. 120 mg BID steady-state geometric mean AUC0–24 up to **42.4 µg·hr/mL**. "No numeric per-dose Cmax/AUC table in text — only the 120 mg QD values above."
- First: 120 mg PK YES Cmax **1.7**, AUC **18.1** (0-tau (0–24h), steady state); 120 BID PK YES Cmax **?**, AUC **42.4** (0–24h, steady state); PK: NO at 20, 40, 80, 160, 240 mg.
- Note: the 120 mg QD values agree exactly; the 120 BID AUC (42.4) agrees. The independent extraction's VHL-RCC predicted values (1.4 / 16.7) are not in the first extraction.

### 3. Per-dose response — **AGREE**
- Independent: Only 120 mg QD reported; other dose levels no ORR. VHL-RCC ORR **49.2% (95% CI 36.1–62.3)** at ~22-month follow-up; confirmed ORR **36.1% (22/61; 95% CI 24.2–49.4)** at 01-JUN-2020 cutoff. pNET ORR 83% (n = 12 evaluable); CNS hemangioblastoma 32.0%.
- First: 120 (Phase 2) ORR **49.2% (n = 30)**; ORR: NO at all other dose rows.
- Note: 49.2% (30/61) agrees. The independent extraction additionally records the earlier-cutoff confirmed ORR 36.1% (22/61), which is not in the first extraction.

### 4. Per-dose DLT counts — **AGREE**
- Independent: **NOT FOUND.** "No DLTs were identified in patients with VHL-RCC in MK-6482-004" (p. 86) — the only DLT mention in the whole review (1 match). Per-dose DLT counts in study 001: NOT FOUND.
- First: DLT count **NULL** at every dose row.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.**
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **NOT REACHED** at any investigated cohort; "no MTD for belzutifan has been established with dosing up to 120 mg BID" (p. 86).
- First: MTD reached: **no**.

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "FDA agrees with the Applicant" (p. 74); Applicant: "The 120-mg dose of belzutifan is recommended … and is supported by both efficacy and safety results from MK-6482-004 …" (p. 74, FDA agrees). "The proposed 120 mg QD dose achieves [an] acceptable balance of safety and efficacy in the VHL population" (p. 84, FDA assessment). PMRs: carcinogenicity studies (mice PMR #2, rats PMR #3) + MK-6482-004 follow-up (PMR #1); PMCs incl. efficacy in non-RCC tumors. No dose-comparison PMR. Note: FDA also said "a different dosing regimen may be required to balance safety and efficacy in a patient population that is heavily pre-treated and has low levels of baseline hemoglobin" (p. 84) — about a different population, not the VHL indication.
- First: FDA view: Acceptable balance of safety and efficacy at 120 mg QD; no lower-dose adjustment desirable. PMR dose study: **0**. PMRs: #1 safety analysis from 004 (anemia/hypoxia/second malignancies), #2 mouse carcinogenicity, #3 rat carcinogenicity; PMCs are efficacy follow-up and a non-RCC VHL tumor trial (Section 16, PDF pp. 205–214).
- Note: PMR absence (dose-comparison) and endorsement agree. The first extraction adds "no lower-dose adjustment desirable" (not in independent §7); the independent extraction adds the different-population caveat (p. 84, not in first).

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.**
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **AGREE**
- Independent: **3 — Explicit endorsement** ("The proposed 120 mg QD dose achieves [an] acceptable balance of safety and efficacy in the VHL population", p. 84).
- First: **3 (inferred)** — PMR dose study = 0, acceptable balance at 120 mg QD.

---

## 6. Dostarlimab

### 1. RP2D — **AGREE**
- Independent: **500 mg Q3W for first 4 cycles, then 1000 mg Q6W IV over ~30 minutes.** No secondary RP2D.
- First: **500 mg IV Q3W × 4 cycles, then 1000 mg IV Q6W (RTD)**.

### 2. Per-dose PK — **DISAGREE**
- Independent: Dose levels Part 1: 1, 3, 10 mg/kg Q2W (n = 21). Part 2A fixed doses 500 mg Q3W / 1000 mg Q6W. "**No per-dose numeric Cmax/AUC in review text (popPK only).** CLss 0.00742 L/hr; t½ 25.4 days; Vd 5.34 L …" (No page cited in independent file for this item.)
- First: 1, 3, 10 mg/kg PK: **NO**; 500 Q3W PK **YES, Cmax = 171.0, AUC = 35730.0 (0-tau (504h), Cycle 1)**; 1000 Q6W PK **YES, Cmax = 309.0, AUC = 95820.0 (0-tau (1008h), Cycle 1)**.
- Reason: the first extraction gives numeric per-dose Cmax/AUC for the 500 mg Q3W and 1000 mg Q6W regimens; the independent extraction records no per-dose numeric Cmax/AUC in the review text (popPK only).

### 3. Per-dose response — **AGREE**
- Independent: ORR **42.3% (30/71)** BICR-confirmed, 95% CI 30.6–54.6; CR 12.7% (9/71), PR 29.6%; immune-related ORR 44.0%. RTD only. "Study 4010-01-001 was not designed to assess efficacy or safety at different dose levels" (p. 62). Per-dose ORR not reported.
- First: 500 (RTD) ORR **42.3% (n = 30)**; ORR: NO at 1, 3, 10 mg/kg, 500 Q3W and 1000 Q6W rows.
- Note: ORR % (42.3%) and responder count (30) agree. Population-size note: the first extraction's RTD row cohort n is 104, while the independent extraction's ORR denominator is N = 71 (30/71 = 42.3%); the two "n"s are different quantities (see method notes) and do not change the % / responder agreement.

### 4. Per-dose DLT counts — **AGREE**
- Independent: **NOT FOUND** — only abbreviation/table-header mentions (3 matches). Part 1 evaluated ascending weight-based doses based on DLTs, safety, PK/PDy, but no counts given.
- First: DLT count **NULL** at every dose row.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.**
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **NOT STATED.** No MTD value or reached/not-reached statement found.
- First: MTD reached: **not stated**.

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "The FDA agrees with the Applicant's position" that the regimen is appropriate (p. 62). But also: "The ER relationships for dostarlimab-gxly have not been fully characterized" (p. 59) and "The ER analysis for efficacy and safety have not been fully characterized" (p. 61); E-R "did not suggest any necessary changes of the recommend therapeutic dose" (pp. 61–62). PMR 3909-1: confirmatory ORR/DOR trial (not dose-comparison).
- First: FDA view: Agreed with RTD, evidence thin — E-R analyses "limited and inconclusive … not fully characterized" (p. 59); "Study 4010-01-001 was not designed to assess efficacy or safety at different dose levels" (p. 63). PMR dose study: **0**. Sole PMR 3909-1 (Section 13, PDF p. 158) is a confirmatory trial in dMMR endometrial cancer (final report 07/2022); no dose-comparison PMR.
- Note: PMR absence and the "not fully characterized" language agree in both extractions.

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.**
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **AGREE**
- Independent: **3 — Explicit endorsement** (borderline — flagged for adjudicator). Determining quote: "The FDA agrees with the Applicant's position" that the regimen is appropriate (p. 62). Borderline note: E-R "not fully characterized" language vs the category-2 trigger "exposure–response basis for the dose is not characterized" — judged NOT to meet category 2 ("not fully characterized" ≠ "not characterized"; FDA affirmatively agreed the regimen is appropriate and no change suggested).
- First: **3 (inferred)** — PMR dose study = 0, FDA agreed with RTD, evidence thin.
- Note: both extractions record the same "not fully characterized" language; the independent reviewer explicitly reasoned it does not meet category 2, and the inferred first-extraction category is also 3.

---

## 7. Elranatamab

### 1. RP2D — **AGREE**
- Independent: **12 mg (Day 1) / 32 mg (Day 4) step-up priming, then 76 mg QW full dose SC**; switch to Q2W after ≥24 weeks for responders. Agreed at EOP1 meeting 22 Jul 2022 (p. 45).
- First: **12 mg Day 1 / 32 mg Day 4 / 76 mg Day 8 QW, then Q2W after ≥24 weeks for responders**.
- Note: dose/schedule agree; SC route and EOP1 date are given only in the independent extraction.

### 2. Per-dose PK — **DISAGREE**
- Independent: 76 mg Week 24 (Table 72, p. 211): Cmax **25.8 mcg/mL** (67%), Ctrough 23.9 (72%), **AUCtau 173 mcg·day/mL** (69%). After priming dose: Cmax 25,784 ng/mL, AUCtau 138,309 ng·h/mL (p. 55). "Per-dose numeric PK: only simulated AUCtau vs dose figures — no numeric table per dose in text."
- First: 76 (RP2D) PK **YES, Cmax = 25.8, AUC = ? (tau (168h), Week 24 (steady state))**; PK: NO at all other dose rows.
- Reason: Cmax (25.8) agrees, but the independent extraction gives AUCtau **173 mcg·day/mL at Week 24 (Table 72, p. 211)** where the first extraction records AUC as **?** (not stated). Availability of a numeric per-dose AUC at 76 mg therefore differs.

### 3. Per-dose response — **AGREE**
- Independent: Cohort A (BCMA-naive) ORR **57.7% (95% CI 47.3–67.7)**; Cohort B (prior BCMA) ORR **34.4% (95% CI 22.9–47.3)**, n = 64. Per-dose-level ORR in escalation: NOT FOUND.
- First: 76 (Phase 2) ORR **57.7% (n = 71)**; ORR: NO at all other dose rows.
- Note: the 57.7% value agrees. The independent extraction additionally records Cohort B ORR 34.4% (n = 64), which is not in the first extraction.

### 4. Per-dose DLT counts — **AGREE**
- Independent: **NOT FOUND** (only table headers). Window NOT STATED (study 1009: "C2 is DLT period" — no day length; study 1001 DLTs primary endpoint with no window stated in extractable text).
- First: DLT count **NULL** at every dose row.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.**
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **NOT STATED.** No MTD value/statement; "MTD/RP2D determined" in study 1009 Part 2A but no result stated.
- First: MTD reached: **not stated**.

### 7. FDA dose statements and dose-comparison PMR — **DISAGREE**
- Independent: "FDA agrees with Applicant's position that the proposed dose and schedule of 12/32/76 mg of elranatamab is appropriate for the general patient population for which the indication is being sought" (FDA's Assessment §6.3.2.2, PDF p. 97 = printed p. 94 — scanned image, read visually). "Agreement was reached on the elranatamab monotherapy dosing regimen …" (p. 45, EOP1). PMR: confirmatory randomized Phase 3 MagnetisMM-5 (C1071005) (p. 31); PMC: integrated analysis in US racial/ethnic minority patients (p. 119). No dose-comparison requirement. Type C meeting for dose optimization **5 Apr 2022 (meeting cancelled; feedback in preliminary comments)** — §1, no page cited in independent file for the cancellation.
- First: FDA view: Reasonable — Applicant's proposed 12/32 mg step-up dosing regimen "appears to be reasonable" (p. 96); E-R "appeared to support the 76 mg" (p. 259); **a Type C dose-optimization meeting was held 2022-04-05**. PMR dose study: **0**. Only PMR described: confirmatory Phase 3 MagnetisMM-5 (C1071005); no dose-comparison PMR.
- Reason: PMR absence (dose-comparison) agrees, but the two extractions conflict on the Type C dose-optimization meeting of 5 Apr 2022 — independent: meeting **cancelled**; first: meeting **was held**. The FDA-statement quotes also differ in wording/page (independent: "appropriate", PDF p. 97; first: "appears to be reasonable", p. 96, plus E-R support p. 259), though both are positive.

### 8. Dose-lock point/date — **DISAGREE**
- Independent: RP2D agreed **22 Jul 2022** EOP1; "no explicit 'lock' date." (p. 45).
- First: Dose-lock point: **not stated** | date: NULL.
- Reason: the independent extraction gives an RP2D agreement date (22 Jul 2022, p. 45); the first extraction records dose-lock as not stated. Flag for adjudicator: the independent extraction itself qualifies this as an agreement date, not an explicit "lock" date.

### 9. D14 category — **AGREE**
- Independent: **3 — Explicit endorsement** ("FDA agrees with Applicant's position that the proposed dose and schedule of 12/32/76 mg … is appropriate …", PDF p. 97 / printed p. 94).
- First: **3 (inferred)** — PMR dose study = 0, proposed regimen "appears to be reasonable".

---

## 8. Epcoritamab

### 1. RP2D — **AGREE**
- Independent: **0.16 mg priming (C1D1) / 0.8 mg intermediate (C1D8) / 48 mg full dose (C1D15, C1D22), then 48 mg weekly Cycles 2–3, every 2 weeks Cycles 4–9, every 4 weeks Cycle 10+**; 28-day cycles (Table 9, PDF p. 61 = printed p. 60). No secondary RP2D.
- First: **0.16 mg priming / 0.8 mg intermediate / 48 mg full, then 48 mg QW C2–3, Q2W C4–9, Q4W C10+**.

### 2. Per-dose PK — **DISAGREE**
- Independent: "**No numeric per-dose Cmax/AUC table in extractable text.**" Only: geometric mean Cmax/AUC0-inf after first full dose of 60 mg (C1D22) referenced in nonclinical comparison (p. 51, values not given in text excerpt); Cycle 1 AUC exposure tertiles 0.0021–28, 28–47.5, 48–101 µg/mL·day (Table 23, p. 88).
- First: 48 (c11a, RP2D) PK **YES, Cmax = 10.8, AUC = ? (?, End of Cycle 3 (end of QW dosing))**; PK: NO at all other dose rows.
- Reason: the first extraction gives a numeric per-dose Cmax (10.8) at 48 mg RP2D; the independent extraction records no numeric per-dose Cmax/AUC table in extractable text.

### 3. Per-dose response — **DISAGREE**
- Independent: Table 12 (PDF p. 68 = printed p. 67, scanned image read visually) — efficacy by full-dose cohort in R/R B-cell NHL: Cohort 3: 0.04/0.12 mg, N = 4, ORR **1 (25%)**; Cohort 5: 0.04/0.76, N = 7, ORR **2 (28%)**; Cohort 7: 0.04/0.5/3, N = 6, ORR **3 (50%)**; Cohort 8 + 8a: 0.04/0.5/6 and 0.08/0.5/6, **N = 9 shared, ORR 3 (33%)**; Cohort 9 + 9a: **N = 7 shared, ORR 5 (71%)**; Cohort 10 + 10a: **N = 10 shared, ORR 5 (50%)**; Cohort 11 + 11a: **N = 12 shared, ORR 8 (67%)**; Cohort 12: 0.16/0.8/60, N = 3, ORR **3 (100%)**. Expansion LBCL at RP2D: ORR **63.1% (99/157)**.
- First: 0.12 (c3) ORR **25.0% (n = 1)**; 0.76 (c5) **28.0% (n = 2)**; 3 (c7) **50.0% (n = 3)**; 6 (c8) **33.0% (n = 3)** and 6 (c8a) **33.0% (n = 3)**; 12 (c9) **71.0% (n = 5)** and 12 (c9a) **71.0% (n = 5)**; 24 (c10) **50.0% (n = 5)** and 24 (c10a) **50.0% (n = 5)**; 48 (c11) **67.0% (n = 8)** and 48 (c11a, RP2D) **67.0% (n = 8)**; 48 (Phase 2) **63.1% (n = 99)**; 60 (c12) **100.0% (n = 3)**.
- Reason: the ORR percentages agree for each combined cohort, and the expansion (63.1%, 99/157) and 60 mg (100%, 3/3) values agree — but the first extraction repeats the shared cohort's responder count in **each** split sub-cohort row (e.g. c8 and c8a each 33.0% (n = 3), implying 6 responders, vs the independent extraction's shared N = 9, ORR 3 (33%) total — Table 12, PDF p. 68). The same duplication occurs for c9/c9a (5 + 5 vs 5 total), c10/c10a (5 + 5 vs 5 total) and c11/c11a (8 + 8 vs 8 total).

### 4. Per-dose DLT counts — **DISAGREE**
- Independent: **NOT FOUND** (only endpoints + amendment mentions, 7 matches). (No page cited in independent file for this item.)
- First: DLT count **0** at every escalation cohort row (0.0128 through 60 mg, 17 rows); NULL at 48 (Phase 2).
- Reason: the first extraction gives explicit 0 DLT counts at 17 dose rows where the independent extraction records no per-dose DLT counts found.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED** (only "DLT evaluation period" mentioned; no day length).
- First: DLT window (days) **NULL**.

### 6. MTD — **DISAGREE**
- Independent: **NOT STATED.** No MTD value; only conditional amendment language "dose escalation could continue … if a MTD was not reached" (Amendment 5, p. 105).
- First: MTD reached: **no**.
- Reason: the first extraction asserts MTD was not reached; the independent extraction records MTD as NOT STATED, citing only the conditional amendment language (p. 105) — no statement that MTD was or was not reached.

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "FDA agrees that the proposed dosing regimen of epcoritamab is acceptable for the indicated patient population" (FDA's Assessment, PDF p. 68 / printed p. 67). "This BLA is approvable from a clinical pharmacology perspective" (p. 61). Type C clinical pharmacology meeting to discuss dose optimization 09 May 2022 (p. 39). PMRs (p. 244): (1) randomized trial vs investigator's-choice standard therapies, OS primary; (2) pediatric trial "to confirm the appropriate dose of epcoritamab" — pediatric only, not adult dose-comparison; (3) integrated long-term safety analysis. PMC: integrated analysis in US racial/ethnic minority patients. No adult dose-comparison requirement.
- First: FDA view: Agreed — "FDA agrees that the proposed dosing regimen of epcoritamab is acceptable for the indicated patient population" (p. 68); plateau of tumor killing at doses ≥48 mg; E-R no longer significant within 48 mg alone. PMR dose study: **0**. 3 PMRs (Section 13, PDF pp. 244–245): randomized confirmatory OS trial; pediatric dose-confirmation trial; long-term safety analysis. Plus 1 PMC (minority PK/PD/safety/efficacy). No adult dose-comparison PMR.
- Note: FDA agreement quote, PMR content and PMR absence agree.

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.**
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **AGREE**
- Independent: **3 — Explicit endorsement** ("FDA agrees that the proposed dosing regimen of epcoritamab is acceptable …", PDF p. 68 / printed p. 67).
- First: **3 (inferred)** — PMR dose study = 0, FDA agrees regimen acceptable.

---

## 9. Glofitamab

### 1. RP2D — **AGREE**
- Independent: **2.5 mg (Cycle 1 Day 8) / 10 mg (Cycle 1 Day 15) / 30 mg (Cycle 2 Day 1 onward), 21-day cycles**, after pre-treatment with obinutuzumab 1000 mg on Cycle 1 Day 1; maximum 12 cycles (Table 18, PDF p. 70).
- First: **2.5/10/30 mg step-up Q3W (after obinutuzumab 1000 mg)**.

### 2. Per-dose PK — **DISAGREE**
- Independent: Table 25 (p. 86) exposure following proposed dosage: first full 30 mg dose (Cycle 2 Day 1) **AUCtau 44.47 day·mcg/mL (54.6%), Cmax 9.41 mcg/mL (26.8%), Ctrough 0.52 mcg/mL (82.9%)**; steady state AUCtau 48.64, Cmax 9.44, Ctrough 0.59. "**Per-dose numeric Cmax/AUC: NOT FOUND** — only the RP2D values above plus the dose-proportionality statement."
- First: PK: **NO** at every dose row, including 2.5/10/30 (RP2D).
- Reason: the independent extraction gives numeric RP2D exposure values (Cmax 9.41 mcg/mL, AUCtau 44.47 day·mcg/mL, Table 25, p. 86); the first extraction records PK: NO for the RP2D row (and every row).

### 3. Per-dose response — **AGREE**
- Independent: Table 21 (p. 78): fixed doses — ≤0.3 Q2W combined N = 34, ORR **9 (27%)**; 0.6 N = 15, ORR **5 (33%)**; 1.0 N = 8, ORR **1 (13%)**; 1.8 N = 9, ORR **6 (67%)**; 4 N = 10, ORR **4 (40%)**; 10 N = 15, ORR **9 (60%)**; 16 N = 23, ORR **15 (65%)**; 25 N = 8, ORR **3 (38%)**. Step-up: 10/16 DLBCL N = 56/55, ORR **27 (48%)**; 10/16 FL N = 14/12, ORR **10 (71%)**; 0.5/2.5/10/30 N = 30, ORR **24 (80%)**; 2.5/10/16 N = 17, ORR **10 (59%)**; 2.5/10/30 N = 132/145, ORR **74 (56%)**. FDA efficacy population ORR 56% (95% CI 47–65), CR 43%.
- First: 0.3 (combined) ORR **27.0% (n = 9)**; 0.6 **33.0% (n = 5)**; 1.0 **13.0% (n = 1)**; 1.8 **67.0% (n = 6)**; 4 **40.0% (n = 4)**; 10 **60.0% (n = 9)**; 16 **65.0% (n = 15)**; 25 **38.0% (n = 3)**; 10/16 DLBCL **48.0% (n = 27)**; 10/16 FL **71.0% (n = 10)**; 0.5/2.5/10/30 step-up **80.0% (n = 24)**; 2.5/10/16 step-up **59.0% (n = 10)**; 2.5/10/30 (RP2D) **56.0% (n = 74)**. ORR: NO at the individual low fixed doses (0.005–0.3 mg).
- Note: every percentage and responder count agrees; individual low fixed doses are N/A in the independent extraction's Table 21 and ORR: NO in the first extraction.

### 4. Per-dose DLT counts — **AGREE**
- Independent: **NOT FOUND.** Only DLT mentions: abbreviation list (p. 19), study-design table (Part III "Determine MTD/RP2D", p. 110), protocol-deviation listing (p. 122), and "no dose-limiting toxicity in the primary safety population has been observed" (p. 191). No per-dose DLT counts.
- First: DLT count **NULL** at every dose row.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.** No DLT window or DLT observation period length stated in the review text.
- First: DLT window (days) **NULL**.

### 6. MTD — **DISAGREE**
- Independent: **No numeric MTD value stated.** "Glofitamab 25 mg was declared to exceed the maximum tolerated dose when given as the first glofitamab dose" (p. 84, Highlights of Clinical Pharmacology). The highest dose administered was 30 mg (as step-up full dose), with "no dose-limiting toxicity in the primary safety population" (p. 191).
- First: MTD reached: **yes**.
- Reason: the first extraction asserts MTD was reached; the independent extraction records no numeric MTD value stated, and only that 25 mg as a first dose exceeded the MTD (p. 84) — which is not an identified MTD value.

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "The full dose of 30 mg is acceptable given the following data: • Both ORR and CRR generally increased with increases of the full dose (Table 21). The highest response rates were observed at the 30 mg full dose." (p. 79). "The proposed dosage regimen … is supported by an ORR of 56% and CR of 43% …" (Table 19, p. 70). "Overall the integrated ER analyses … provide strong support for the recommended Phase II dose (RP2D)/proposed registration dose …" (p. 85). "The FDA generally agrees with the Applicant's position" (p. 85). PMR/PMC (pp. 71–72, 204): two PMRs and two PMCs — accelerated-approval PMR to verify clinical benefit and a PREA PMR, plus PMCs for (a) a pediatric trial "to confirm the appropriate dose of glofitamab …" (pediatric only) and (b) PK/PD, safety and efficacy in a US-representative racial/ethnic minority population. **No adult dose-comparison requirement.**
- First: FDA view: Acceptable — FDA agreed the RP2D is acceptable (p. 76); no "dose optimization" / Project Optimus language anywhere in the review. PMR dose study: **0**. PMRs: confirmatory RCT (glofitamab+GemOx vs rituximab+GemOx, OS) + PREA pediatric study; no dose-comparison PMR.
- Note: endorsement and PMR absence agree (the independent extraction cites pp. 79/85, the first p. 76, for the same endorsement).

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.** No lock date or lock point stated.
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **AGREE**
- Independent: **3 — Explicit endorsement** ("The full dose of 30 mg is acceptable … The highest response rates were observed at the 30 mg full dose", p. 79).
- First: **3 (inferred)** — PMR dose study = 0, FDA agreed RP2D acceptable.

---

## 10. Inavolisib

### 1. RP2D — **AGREE**
- Independent: **9 mg PO QD in combination with palbociclib and fulvestrant** for PIK3CA-mutated, HR-positive, HER2-negative locally advanced / metastatic breast cancer. No secondary RP2D.
- First: **9 mg QD**.
- Note: dose agrees; combination/indication context is given only in the independent extraction.

### 2. Per-dose PK — **DISAGREE**
- Independent: Steady-state Cmax for inavolisib at 9 mg: **69 ng/mL (169 nM or ~107 nM unbound)** (PDF p. 39). Mean half-life following a single 9 mg dose ~16.4 hours; ~2-fold accumulation (Day 15 vs Day 1 AUC0-24hr) (PDF p. 83). "**Per-dose numeric Cmax/AUC table: NOT FOUND in extractable text.** Table 49 (summary of PK exposure parameters after single and multiple doses of 9 mg PO QD, PDF p. 203) is a scanned image — blank in pdftotext and not legible from the OCR text."
- First: PK: **NO** at every dose row, including 9 QD (RP2D).
- Reason: the independent extraction gives a numeric steady-state Cmax at 9 mg (69 ng/mL, PDF p. 39) where the first extraction records PK: NO for the 9 mg row. (The independent extraction itself records no per-dose Cmax/AUC *table* as extractable; the disagreement is on the summary Cmax value at the RP2D.)

### 3. Per-dose response — **AGREE**
- Independent: **Per-dose-level ORR: NOT FOUND.** By treatment arm (measurable disease, confirmed ORR, FDA assessment, PDF p. 118): Arm B (inavolisib + palbociclib + letrozole) **52% (95% CI 31%, 72%), N = 25**; Arm E (inavolisib 9 mg + palbociclib + fulvestrant) **40% (95% CI 16%, 68%), N = 15**; Arm F (inavolisib + palbociclib + fulvestrant + metformin) **17% (95% CI 0%, 41%), N = 18**.
- First: 9 QD (Arm B) ORR **52.0% (n = 13)**; 9 QD (Arm E) ORR **40.0% (n = 6)**; 9 QD (Arm F) ORR **16.7% (n = 3)**; ORR: NO at 3, 6, 9 (RP2D) and 12 QD rows.
- Note: % and responder counts agree (13/25 = 52%; 6/15 = 40%; 3/18 = 16.7% vs 17% — rounding, trivial). Row-n note: the first extraction's arm-row cohort n's (33 / 20 / 20) differ from the independent extraction's measurable-disease ORR denominators (25 / 15 / 18); see method notes. The first extraction additionally gives a 9 mg (Phase 3) ORR of 58.4% (n = 94), which is not recorded in the independent extraction §3 (which gives INAVO120 PFS only: HR 0.43, median PFS 15.0 vs 7.3 months, PDF p. 71).

### 4. Per-dose DLT counts — **AGREE**
- Independent: **NOT FOUND.** "DLT" appears only as an abbreviation-list entry in both the plain text (PDF p. 152) and the OCR text. No DLT counts, no DLT descriptions.
- First: DLT count **NULL** at every dose row.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.** No DLT window or DLT observation period stated. Note: "Cycle 1 in the dose-escalation cohorts of Arm A was 35 days in length; all other cycles were 28 days in length" (printed p. 100, OCR) — but the review does not state that DLTs were assessed in Cycle 1, so no window can be derived from this alone.
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **Identified — 9 mg QD.** "9 mg QD was the MTD of inavolisib as identified during dose escalation (3 – 12 mg QD) in the dose escalation and expansion Phase 1b Study G039374 (Stage 1 Arm A)." (PDF p. 70 / printed p. 69, OCR).
- First: MTD reached: **yes** (no value stated in the first-extraction header).

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "FDA agrees that the proposed dosage of inavolisib 9 mg PO QD in combination with palbociclib and fulvestrant is approvable for the granted indication; however, FDA does not agree that the proposed dosage is optimized. …" (PDF p. 70 / printed p. 69, OCR). Table 7, Outstanding Clinical Pharmacology Issues (PDF p. 68 / printed p. 67, OCR): PMR — "Dosage optimization — Dosage not optimized due to 1) High rates of AEs and dosage modifications 2) Positive E-R relationships for safety 3) Limited clinical data at lower dosages 4) Lack of E-R relationships for efficacy". **PMR 4718-1** (PDF p. 172 / printed p. 171, OCR): "Conduct a multicenter, randomized clinical trial to further characterize known serious risks … and compare the safety and activity of inavolisib 9 mg daily versus a lower daily dose …" Milestones: draft protocol 04/2025, final protocol 10/2025, trial completion 10/2028, final report 04/2029.
- First: FDA view: NOT optimized — "the proposed dosage of inavolisib 9 mg PO QD may not be optimized due to 1) high rates of AEs and dose modifications, 2) positive E-R relationships for safety, 3) limited clinical data at lower dosages, and 4) lack of E-R relationships for efficacy" (p. 66); "FDA does not agree that the proposed dosage is optimized" (p. 70). PMR dose study: **1**. PMR 4718-1 (Section 13, PDF p. 172): multicenter randomized trial comparing safety and activity of inavolisib 9 mg daily vs a lower daily dose; draft protocol 04/2025, final protocol 10/2025, trial completion 10/2028, final report 04/2029.
- Note: PMR presence, content and dates agree exactly.

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.** No lock date or lock point stated.
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **AGREE**
- Independent: **1 — Dose-comparison requirement** (PMR 4718-1, PDF p. 172 / printed p. 171).
- First: **1 (inferred)** — PMR dose study = 1.

---

## 11. Mobocertinib

### 1. RP2D — **AGREE**
- Independent: **160 mg QD orally, without regard to food.**
- First: **160 mg QD**.

### 2. Per-dose PK — **DISAGREE**
- Independent: Dose levels Part 1 (Table 16, p. 120): 5, 10, 20, 40, 80, 120, 180 mg QD; 40, 60, 160 mg BID. "**No numeric per-dose Cmax/AUC table in extractable text.**" Values available: total Cmax,ss **70.4 ng/mL at 160 mg QD** and **52.7 ng/mL at 120 mg QD** (p. 91); human AUC **951 ng·h/mL at the 160 mg** once-daily dose (p. 43, used for nonclinical toxicity comparisons).
- First: 120 mg PK **YES, Cmax = 0.0527, AUC = ? (?, steady state)**; 160 mg PK **YES, Cmax = 0.0704, AUC = ? (?, steady state)**; PK: NO at all other dose rows.
- Reason: Cmax,ss values agree exactly after unit conversion (52.7 ng/mL = 0.0527 µg/mL; 70.4 ng/mL = 0.0704 µg/mL), and availability (120 and 160 mg only) agrees — but the independent extraction gives a human AUC of **951 ng·h/mL at 160 mg (p. 43)** where the first extraction records AUC as **?** (not stated) for 160 mg. (The independent extraction itself records no per-dose Cmax/AUC *table* as extractable; the disagreement is on that AUC value.)

### 3. Per-dose response — **AGREE**
- Independent: 160 mg QD best ORR **50% (N = 28)** at June 2019 data cutoff; 120 mg QD **19% (N = 21)**. Earlier August 2018 cutoff: 160 mg QD **47.6% (N = 21)** vs 120 mg QD **33.3% (N = 9)** (p. 90). Registrational (Part 3 / primary efficacy population, n = 114): confirmed ORR by BICR **28% (95% CI 20, 37)**.
- First: 120 mg ORR **19.0% (n = 4)**; 160 mg ORR **50.0% (n = 14)**; 160 (Phase 2) ORR **28.1% (n = 32)**; ORR: NO at all other dose rows.
- Note: 4/21 = 19.0%, 14/28 = 50.0% and 32/114 = 28.1% (vs 28% — rounding, trivial) all agree. The independent extraction additionally records the August 2018 cutoff (47.6% / 33.3%), which is not in the first extraction.

### 4. Per-dose DLT counts — **AGREE**
- Independent: **NOT FOUND.** Only design estimates: "the estimate of the rate of DLT at the MTD was in the range of 0.17 to 0.26. The estimate of the rate of DLT at the highest dose, which was 1 step above the MTD, was 0.33." (p. 120). No observed per-dose DLT counts or descriptions.
- First: DLT count **NULL** at every dose row.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.** No DLT window, DLT evaluation period length, or first-cycle DLT statement found in the review text.
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **Identified — 160 mg QD.** "The proposed dosage was the maximum tolerated dose of 160 mg QD and was selected from the dose finding portion of study AP32788-15-101." (p. 83). "160 mg QD was the maximum tolerated dose (MTD)" (p. 90).
- First: MTD reached: **yes** (no value stated in the first-extraction header).

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "The proposed dosage was the maximum tolerated dose of 160 mg QD and was selected from the dose finding portion of study AP32788-15-101. FDA deems the proposed dose adequately justified." (p. 83). "FDA generally agrees with the Applicant's position that the clinical pharmacology program supports use of mobocertinib … at the Applicant-proposed dosage of 160 mg once daily (QD), without regard to food." (p. 87). PMRs (Table 10, pp. 85–86; §13, pp. 227–230): PMR #1 randomized confirmatory PFS trial; PMR #2 QT / ventricular arrhythmia; PMR #3 cardiac failure; PMR #4 renal impairment; PMR #5 hepatic impairment; PMR #6 BCRP substrate DDI; PMC #1 minority analysis. **No dose-comparison PMR.**
- First: FDA view: Adequately justified. PMR dose study: **0**. PMR #1 is the confirmatory randomized PFS trial (final report 03/2024, Section 13.0, PDF p. 227); PMRs #2–6 cover QT, cardiac failure, renal, hepatic, BCRP.
- Note: endorsement and PMR absence agree.

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.** No lock date or lock point stated. Study 101 first patient dosed 16 June 2016; primary analysis data cutoff 29 May 2020 (p. 121) — neither is a dose-lock statement.
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **AGREE**
- Independent: **3 — Explicit endorsement** ("FDA deems the proposed dose adequately justified.", p. 83).
- First: **3 (inferred)** — PMR dose study = 0, adequately justified.

---

## 12. Pemigatinib

### 1. RP2D — **AGREE**
- Independent: **13.5 mg orally once daily for 14 days followed by 7 days off therapy** (21-day cycle), without regard to food. Dose reduction to 9 mg orally daily recommended for hyperphosphatemia management (p. 75).
- First: **13.5 mg QD, 14 days on / 7 days off (21-day cycles)**.

### 2. Per-dose PK — **AGREE (trivial)**
- Independent: Observed steady-state (multiple dose, cancer patients, Study 101; Table 40, p. 182; Table 8, p. 68): 6 mg QD (n = 4): Cmax,ss **79 nM**, AUCss,24 **1050 nM·h**; 9 mg QD (n = 18): **162 nM / 1670 nM·h**; 13.5 mg QD (n = 57): **236 nM / 2620 nM·h**; 20 mg QD (n = 13): **421 nM / 4150 nM·h**. Single dose (healthy volunteers): 4.5 mg SD Cmax 55 nM, AUC 672 nM·h; 13.5 mg SD Cmax 176 / 178 / 128 nM, AUC 1960 / 1580 / 1560 nM·h (three cohorts). "Pemigatinib showed dose-proportional increase in both Cmax and AUC across the dose range of 1 to 20 mg at steady state." (p. 68).
- First: 6 mg QD PK YES Cmax **0.0385**, AUC **0.512** (0–24h AUCss,0-24, steady state within 4 days); 9 mg QD **0.079 / 0.814**; 13.5 QD (RP2D) **0.115 / 1.277**; 20 mg QD **0.205 / 2.023**.
- Note: values agree exactly after unit conversion (nM → µg/mL at MW ~487.5: e.g. 79 nM = 0.0385 µg/mL; 1050 nM·h = 0.512 µg·h/mL). Dose levels with steady-state PK (6, 9, 13.5, 20 mg) agree. The first extraction has no single-dose rows; the independent extraction's single-dose values (4.5 mg, 13.5 mg healthy volunteers) are additional detail, not a conflict on the listed steady-state doses.

### 3. Per-dose response — **AGREE**
- Independent: 13.5 mg intermittent (Study 202, Cohort A, n = 107): ORR **35.5% (95% CI 26.50, 45.35)** IRC-assessed confirmed (p. 69); also stated as 36% (95% CI 27, 45) (pp. 15, 18). **Per-dose observed ORR: NOT FOUND** — only 13.5 mg was investigated in Study 202 ("No other dosing regimens were investigated in the study", p. 69).
- First: 13.5 (Phase 2) ORR **35.5% (n = 38)**; ORR: NO at 6, 9, 13.5 (RP2D) and 20 mg rows.
- Note: 38/107 = 35.5% agrees.

### 4. Per-dose DLT counts — **AGREE**
- Independent: "The highest total daily dose of pemigatinib tested in clinical studies was 20 mg daily in Study INCB 54828-101. No DLTs occurred at this dose level." (p. 150). Per-dose DLT counts for other dose levels: **NOT FOUND** (only 1 DLT match in the whole review).
- First: 20 mg DLT count **0**; DLT count NULL at 6, 9 and 13.5 mg rows.
- Note: 0 at 20 mg matches "No DLTs occurred at this dose level" (p. 150); NULL elsewhere matches NOT FOUND.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.** No DLT window or DLT observation period stated in the review text.
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **NOT REACHED.** "Dosages up to 20 mg daily were assessed and the maximum tolerated dose (MTD) was not reached." (p. 71). The 13.5 mg daily dose "was identified as the pharmacologically active dose … and was selected as the recommended phase 2 dose (RP2D) per the protocol, which stated that the RP2D would [be] the MTD or the pharmacologically active dose, whichever was the lowest." (p. 71).
- First: MTD reached: **no**.

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "The Applicant's proposed dosing regimen of 13.5 mg taken orally once daily for 14 days followed by 7 days off therapy is acceptable based on the PK, efficacy, and safety data in the proposed indicated population …" (p. 70). "The proposed dosage is effective and has a manageable safety profile." (p. 67). PMRs (p. 66): (1) hepatic impairment trial; (2) renal impairment trial. Clinical PMR (p. 162): randomized trial demonstrating improvement of PFS or OS to confirm clinical benefit. **No dose-comparison PMR.**
- First: FDA view: Accepted, with a caveat — "the proposed dosing regimen … is acceptable based on the PK, efficacy, and safety data" (p. 70); E-R model "suggesting that 13.5 mg is an optimal dose" (App. 19.4, pp. 192–193) but ORR-vs-exposure "inconclusive" (p. 194) and bell-shaped. PMR dose study: **0**. Section 13 (PDF p. 162) lists one PMR: a randomized confirmatory trial (PFS/OS); Section 6 (p. 66) adds hepatic- and renal-impairment PK PMRs. No dose-comparison PMR.
- Note: endorsement, PMR content and PMR absence agree.

### 8. Dose-lock point/date — **AGREE**
- Independent: **NOT STATED.** No lock date or lock point stated.
- First: Dose-lock point: **not stated** | date: NULL.

### 9. D14 category — **AGREE**
- Independent: **3 — Explicit endorsement** (p. 70 quote above).
- First: **3 (inferred)** — PMR dose study = 0, regimen acceptable.

---

## 13. Pirtobrutinib

### 1. RP2D — **AGREE**
- Independent: **200 mg QD** (oral, without regard to food). Dose reductions in labeling: 100 mg QD (severe renal impairment), 50 mg QD steps with CYP3A modulators — not a second RP2D.
- First: **200 mg QD**.

### 2. Per-dose PK — **AGREE**
- Independent: At 200 mg QD, popPK model-estimated mean Cmax,ss **6460 ng/mL (26% CV)**, Cmin,ss 2260 ng/mL (65% CV), AUC0-24,ss **91300 ng·h/mL (41% CV)** (pp. 65, 68). Mean AUC 91.3 µg/mL·h at 200 mg QD (p. 30). "**Per-dose numeric Cmax/AUC: NOT FOUND in extractable text** (only the 200 mg QD values above)."
- First: 200 mg PK **YES, Cmax = 6.46, AUC = 91.3 (0–24h (tau), steady state (approx. Day 5))**; 200 (Phase 2) PK YES, same values; PK: NO at 25, 50, 100, 150, 250, 300 mg.
- Note: values agree exactly after unit conversion (6460 ng/mL = 6.46 µg/mL; 91,300 ng·h/mL = 91.3 µg·h/mL). The first extraction duplicates the 200 mg PK across its 200 mg and 200 (Phase 2) rows; the independent extraction gives only the 200 mg values.

### 3. Per-dose response — **DISAGREE**
- Independent: "**Observed ORR by dose level: NOT FOUND.**" Overall at 200 mg starting dose: primary efficacy population (MCL, n = 120) Lugano-based ORR by IRC **50% (95% CI 41, 59)**, CR rate 13%; PAS (n = 90) ORR **57.8% (52/90)** (p. 104). Model-predicted proportion of response at each dose (FDA reviewer, Table 86, p. 232, based on Cavg,ss): 25 mg 33.7%, 50 mg 33.7%, 100 mg 34.6%, 150 mg 39.8%, 200 mg **58.5%** (95% CI 35.6–72.7), 250 mg 66.4%, 300 mg 67.5%. "These are **model-predicted, not observed** response rates."
- First: 200 mg ORR **58.4% (n = 45)** (row n = 113); 200 (Phase 2) ORR **50.0% (n = 60)**; ORR: NO at 25, 50, 100, 150, 250, 300 mg.
- Reason: the first extraction's 200 (Phase 2) value, 50.0% (n = 60), matches the independent extraction's primary efficacy population ORR (50%, 60/120). But the first extraction's 200 mg dose-row ORR, **58.4% (n = 45)**, matches no observed ORR in the independent extraction — the independent extraction records observed ORR by dose level as NOT FOUND, and its observed 200 mg values are 50% (n = 120), 57.8% (52/90) and 57% (n = 74). The 58.4% figure coincides (within rounding) with the **model-predicted** 58.5% at 200 mg (Table 86, p. 232), which the independent extraction explicitly flags as model-predicted, not observed.

### 4. Per-dose DLT counts — **AGREE**
- Independent: **None — zero DLTs reported overall.** "no DLTs were reported and no MTD was established" (p. 84). No per-dose DLT counts (there were no DLTs to count).
- First: DLT count **0** at 25, 50, 100, 150, 200, 250 and 300 mg; NULL at 200 (Phase 2).
- Note: zero DLTs overall agrees with 0 at each dose level.

### 5. DLT window — **AGREE**
- Independent: **NOT STATED.** No DLT window or DLT observation period length stated in the review text.
- First: DLT window (days) **NULL**.

### 6. MTD — **AGREE**
- Independent: **NOT ESTABLISHED.** "Based on FDA feedback from December 2020, the Sponsor and the FDA agreed that the proposed dosing regimen of 200 mg QD was reasonable and based upon review of clinical efficacy, PK, and safety data, it was decided that further dose escalation above 300 mg QD was not medically justified and therefore, no MTD was established for pirtobrutinib." (p. 84).
- First: MTD reached: **no**.

### 7. FDA dose statements and dose-comparison PMR — **AGREE**
- Independent: "Although FDA agrees that pirtobrutinib 200 mg daily appears to be an appropriate dosing regimen based on overall benefit-risk profile in patients with MCL, the Applicant's exposure-response analyses had significant limitations to determine if 200 mg daily is the optimal dosing regimen given that a large majority of patients with MCL received a starting dose of 200 mg." (§6.3.2.2, p. 72). "there are limited data and unknown efficacy and safety profiles at doses below 200 mg (n=6) or above 200 mg (n=7) to determine if 200 mg daily is the optimal dosing regimen." (PDF p. 67 = printed p. 66, scanned image). PMRs (p. 194): PMR #1 longer-term safety at 200 mg, minimum 24 months follow-up; PMR #2 second primary malignancies, 5 years minimum; PMR #3 randomized BRUIN MCL-321 (pirtobrutinib vs investigator's choice of BTK inhibitor) to verify clinical benefit. **No dose-comparison PMR.**
- First: FDA view: NOT determined optimal — 200 mg "appears to be an appropriate dosing regimen based on overall benefit-risk" BUT E-R analyses "had significant limitations to determine if 200 mg daily is the optimal dosing regimen" since 89% of non-blastoid MCL patients started at 200 mg (Sec 6.3.2.2, p. 72). PMR dose study: **0**. PMRs: longer-term safety at 200 mg, second primary malignancies, randomized confirmatory BRUIN MCL-321 vs investigator's-choice BTK inhibitor; no dose-comparison PMR.
- Note: the "not determined optimal" language, PMR content and PMR absence agree.

### 8. Dose-lock point/date — **DISAGREE**
- Independent: **STATED — RP2D identified 07 May 2020, at the end of the Phase 1 portion.** "The RP2D of 200 mg QD was established at the end of the Phase 1 portion of Study 18001 based on the PK, safety, and antitumor activity data available at the time." (pp. 66, 68). "On 07 May 2020, the RP2D of pirtobrutinib was identified as 200 mg QD." (p. 84).
- First: Dose-lock point: **not stated** | date: NULL.
- Reason: the independent extraction gives a stated RP2D identification date (07 May 2020, p. 84); the first extraction records dose-lock as not stated.

### 9. D14 category — **AGREE**
- Independent: **2 — Explicit optimization concern.** Determining quote: "the Applicant's exposure-response analyses had significant limitations to determine if 200 mg daily is the optimal dosing regimen given that a large majority of patients with MCL received a starting dose of 200 mg" (§6.3.2.2, p. 72). No dose-comparison requirement was issued, so category 1 does not apply.
- First: **2 (inferred)** — PMR dose study = 0, FDA view "NOT determined optimal" with the same E-R limitation language (p. 72).

---

## Notes for the coordinator (adjudication flags, not adjudication)

- **Per-dose PK is the largest source of disagreement (8 of 13 programs).** The pattern is systematic and one-directional in most cases: the first extraction records numeric per-dose Cmax/AUC where the independent extraction records the relevant table as an image / not extractable in text (adagrasib Table 51 pp. 264–265; avapritinib Tables 61–63; dostarlimab popPK only; epcoritamab no per-dose table), or records a summary value the first extraction omits (elranatamab AUCtau 173, Table 72 p. 211; glofitamab RP2D Cmax 9.41 / AUCtau 44.47, Table 25 p. 86; inavolisib Cmax 69 ng/mL at 9 mg, PDF p. 39; mobocertinib AUC 951 ng·h/mL at 160 mg, p. 43). Whether the first extraction's values came from image pages the independent reviewer did not read, or from a different source, is for the coordinator to determine — this comparison did not open any review PDF to re-extract.
- **Explicit 0 DLT counts vs NOT FOUND (amivantamab, epcoritamab):** the first extraction assigns 0 to dose levels where the independent extraction found no per-dose DLT data. The 1050 mg (amivantamab, count 1) and 20 mg (pemigatinib, count 0) values agree where a count is actually stated.
- **MTD classification (epcoritamab, glofitamab):** the first extraction asserts a reached/not-reached outcome where the independent extraction records MTD as NOT STATED (epcoritamab, conditional language only, p. 105) or as no numeric value stated (glofitamab, 25 mg as first dose exceeded MTD, p. 84).
- **Dose-lock dates:** the independent extraction gives RP2D agreement/identification dates for amivantamab (11 Feb 2019 EOP1), elranatamab (22 Jul 2022 EOP1, p. 45) and pirtobrutinib (07 May 2020, p. 84) where the first extraction records dose-lock as not stated. The independent extraction itself qualifies the first two as agreement dates, not explicit "lock" dates; pirtobrutinib's is stated as the RP2D identification date.
- **Elranatamab Type C meeting (5 Apr 2022):** direct conflict — independent: meeting cancelled; first: meeting was held.
- **Epcoritamab Table 12 split rows:** the first extraction repeats a shared cohort's responder count in each split sub-cohort row (c8/c8a, c9/c9a, c10/c10a, c11/c11a); the independent extraction records each combined cohort once (Table 12, PDF p. 68).
- **D14:** only asciminib differs, and only on the inferred first-extraction value — the first-extraction file assigns no explicit D14 number for any program, so all field-9 first-extraction values in this file are inferences (see method notes). The underlying FDA wording and PMR status agree for asciminib; the disagreement is whether "possibly not fully optimized" meets the category-2 trigger. Dostarlimab's borderline "not fully characterized" language was judged category 3 by the independent reviewer and is also inferred 3 here.
- **No review text/PDF was opened for this comparison** (no cited-page verification was needed to complete the field-by-field comparison as instructed; the only sources used were the two comparison files). No other first-extraction source was opened. The independent extraction file was not modified.
