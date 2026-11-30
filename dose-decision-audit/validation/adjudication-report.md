# Adjudication Report — Dual Independent Extraction Validation
## Dose-Decision Audit ("Was the Dose Justified?")

**Date:** 30 November 2026
**Coordinator:** adjudication of every disagreement against the FDA review text (PDF rendered pages read visually where the text layer was an image table).
**Sources:** `validation/independent-extraction-reviewer-A.md` (13 programs), `validation/independent-extraction-reviewer-B.md` (12 programs), `validation/comparison-reviewer-A.md`, `validation/comparison-reviewer-B.md`, first-extraction values from `fda-reviews/fda_case_studies.sqlite` (via `validation/first-extraction-for-reviewer-A.md` / `-B.md`). The original database was NOT modified. The analysis script was NOT re-run; impacts below are flagged for the re-run.
**Rules applied:** frozen §6, D1–D13, §13 (literal indeterminate (a)), D14 (four-way FDA verdict, priority 1 > 2 > 3; 2 beats 3 even when endorsing language is also present). D14 category 2 requires an FDA statement that the dose may not be optimized, that optimality was not determined, or that the exposure–response basis for the dose is not characterized. "Not fully characterized" E-R language is category 2 only when the FDA leaves the question open; where the FDA affirmatively endorses the dose AND states the E-R gap suggests no change (dostarlimab), it is category 3 — see §4 for the consistent rule and the dostarlimab/vorasidenib distinction.

## 1. Agreement rates

**Overall: 175 agree / 225 fields compared (77.8%); 50 disagreements (22.2%).**
Reviewer A: 95/117 (81.2%). Reviewer B: 80/108 (74.1%).

| Field | Agree | Disagree | Agreement |
|---|---|---|---|
| 1. RP2D (incl. secondary) | 21/25 | 4 | 84.0% |
| 2. Per-dose PK | 11/25 | 14 | 44.0% |
| 3. Per-dose response | 16/25 | 9 | 64.0% |
| 4. Per-dose DLT counts | 22/25 | 3 | 88.0% |
| 5. DLT window | 24/25 | 1 | 96.0% |
| 6. MTD | 22/25 | 3 | 88.0% |
| 7. FDA dose statements + dose-comparison PMR | 20/25 | 5 | 80.0% |
| 8. Dose-lock point/date | 19/25 | 6 | 76.0% |
| 9. D14 FDA verdict category | 20/25 | 5 | 80.0% |

**Resolution of the 50 disagreements:** 24 in favour of the independent extraction, 17 in favour of the first extraction, 9 partial (both extractions partly right — different populations, cutoffs, or complementary values). **33 of 50 disagreements changed or added an adjudicated value relative to the first extraction.**

**Why PK agreement is low (44%):** the pattern is systematic, not random. In 8 cases the first extraction read values from image tables the independent reviewer could not extract from the text layer (avapritinib Table 61, epcoritamab Table 22, adagrasib nonclinical p.42, dostarlimab §6.2.1); in 6 cases the independent reviewer found values the first extraction missed (elranatamab AUCtau 173, glofitamab RP2D exposure, inavolisib Cmax 69, mobocertinib AUC 951, revumenib AUCtau, zanubrutinib Table 64). Visual verification of the rendered PDF pages confirmed the first extraction's image-table values in every case checked (avapritinib Table 61 p.152, epcoritamab Table 22 pp.82–83, T-DXd Table 9 p.82, zanubrutinib Table 64 p.172).

**Caveat on D14 agreement:** the first extraction assigned no D14 category; the comparison agents inferred categories from its FDA-view label + PMR flag (T-DXd and vorasidenib left unmapped). Field-9 "agreement" is therefore independent-vs-inferred, not independent-vs-first. The four-way counts in §3 are the adjudicated values, not an agreement statistic.

## 2. Every disagreement, adjudicated

### Reviewer A set (22)

**Adagrasib — RP2D (secondary).** Independent adds 400 mg BID as a secondary RP2D (lower-dose cohort in Study 849-001). Adjudicated: **first stands.** 400 mg BID is a tested dose level (KRYSTAL-1 cohort, n=6, ORR 66.7%), not a designated secondary RP2D; the alternative-dose evaluation is the post-marketing PMR 2 trial, not an RP2D. No impact.

**Adagrasib — per-dose PK.** Independent: no numeric per-dose PK extractable (Table 51 pp.264–265 is an image). First: Cmax 2.5 µg/mL at 600 mg BID. Adjudicated: **first stands.** The value is in the text (nonclinical section, p.42: "Cmax ... 2500 ng/mL"), not only in Table 51. Still 1 PK level; no impact.

**Amivantamab — per-dose DLT counts.** Independent: no per-dose DLT data (1 DLT at 1050 mg, post-evaluation period). First: 1 at 1050 mg, 0 at 140/350/700/1400/1750 mg. Adjudicated: **first stands.** The review states "only a single adverse event meeting criteria for dose-limiting toxicity (1050 mg cohort in US; post-DLT evaluation period)" with "no identifiable maximum tolerated dose" up to 1750 mg — exactly one DLT in the study, so 0 elsewhere is a valid derivation. Note: the 1050 mg (RP2D) row NULL is a row-split artefact; the count 1 belongs to the 1050 mg cohort (see §5, item 7).

**Amivantamab — dose-lock.** Independent: RP2D agreed 11 Feb 2019 (EOP1). First: not stated. Adjudicated: **independent wins — lock date 11 Feb 2019, point end of Phase 1.** Evidence: "This RP2D was agreed upon with the FDA at the End-of-Phase 1 meeting" + EOP1 date 11 Feb 2019. **Changes a reported number (§5.2).**

**Asciminib — RP2D (80 mg QD).** Independent adds 80 mg QD as an alternative RP2D (FDA: "the recommended dosages of 40 mg BID or 80 mg QD are acceptable", p.95). Adjudicated: **first stands as the RP2D rows; 80 mg QD recorded as an FDA-accepted alternative schedule** of the same 80 mg total daily dose, same population — not a separate RP2D row under D13 (which covers different populations). No impact.

**Asciminib — D14.** Independent: 3 (endorsement, p.95). Inferred first: 2. Adjudicated: **Category 2.** FDA (pp.95–96): "The positive E-R for efficacy and relatively flat E-R for safety indicate that a higher dose compared to the proposed dosage regimens might achieve higher MMR rate without increasing toxicity... However, there is limited data currently at higher doses to support a robust benefit/risk assessment." That is a direct statement that the proposed dose may not be optimal; the D14 priority rule puts 2 above 3. Agrees with the first extraction's D6 bucket ("not optimized / not determined"). **Counts toward §3.**

**Avapritinib — per-dose PK.** Independent: numeric PK only at 300 mg in text (Tables 61–63 are images). First: 7 levels (30–400 mg). Adjudicated: **first stands.** Table 61 (PDF p.152) rendered and read visually: GeoMean Cmax,ss/AUC0-24,ss 30 mg 73.5/1370, 60 mg 154/2980, 90 mg 233/4560, 135 mg 424/7820, 200 mg 503/9550, 300 mg 813/15400, 400 mg 1040/19400 ng/mL — exact match to the first extraction. No impact.

**Avapritinib — per-dose response (400 mg 72.7%).** Independent: Table 65 is an image, 400 mg ORR not in text. First: 72.7% (n=8). Adjudicated: **first stands.** Text: "ORR in the 300 mg starting dose group was slightly higher as compared to the ORR in the 400 mg group (87.5% vs 72.7%)." No impact.

**Dostarlimab — per-dose PK.** Independent: popPK only, no per-dose numeric Cmax/AUC. First: 500 mg Cmax 171.0/AUC 35,730; 1000 mg Cmax 309.0/AUC 95,820 (Cycle 1). Adjudicated: **first stands.** Verified verbatim: "Cycle 1 mean Cmax and AUC0-tau ... are 171 mcg/mL (20%) and 35,730 mcg*h/mL (20%) at the dose of 500 mg once every 3 weeks and 309 mcg/mL (31%) and 95,820 mcg*h/mL (29%) at the dose of 1,000 mg every 6 weeks". No impact.

**Elranatamab — per-dose PK (AUC).** Independent: AUCtau 173 mcg·day/mL at 76 mg Week 24 (Table 72, p.211). First: AUC "?". Adjudicated: **independent wins — add AUCtau 173 mcg·day/mL at 76 mg Week 24.** Verified in text. Still 1 PK level; no count change.

**Elranatamab — Type C dose-optimization meeting (5 Apr 2022).** Independent: cancelled. First: held. Adjudicated: **independent wins — CANCELLED.** Text: "April 5, 2022: Type C Meeting for dose optimization — Sufficient feedback was obtained in the preliminary comments and the meeting was cancelled." Narrative correction only; no reported number turns on it.

**Elranatamab — dose-lock.** Independent: RP2D agreed 22 Jul 2022 (EOP1, p.45). First: not stated. Adjudicated: **independent wins — lock date 22 Jul 2022.** Evidence: "Agreement was reached on the elranatamab monotherapy dosing regimen with the proposed 2-step 12/32 mg priming doses followed by a target dose of 76 mg QW" (EOP1, 22 Jul 2022). Point: post-expansion — the meeting reviewed Phase 2 interim data. **Changes a reported number (§5.2).**

**Epcoritamab — per-dose PK (Cmax 10.8).** Independent: no per-dose table in text. First: Cmax 10.8 at 48 mg, end of Cycle 3. Adjudicated: **first stands.** Table 22 (FDA's Assessment, PDF pp.82–83) rendered and read visually: "End of QW dosing (end of Cycle 3): Cmax 10.8 (41.7)". Still 1 PK level; no impact.

**Epcoritamab — per-dose response (split rows).** Independent: Table 12 (PDF p.68) gives each combined cohort once (c8+c8a N=9 ORR 3; c9+c9a N=7 ORR 5; c10+c10a N=10 ORR 5; c11+c11a N=12 ORR 8). First: repeats the shared responder count in each split row (c8 and c8a each 33.0% n=3, etc.). Adjudicated: **independent wins on structure — combined cohorts are the correct unit; the first extraction's percentages per dose level are right but responder counts must not be summed across split rows.** Percentages per dose level unchanged. **Flag for the re-run: merge split rows by dose level.**

**Epcoritamab — per-dose DLT counts (0s).** Independent: NOT FOUND. First: 0 at all 17 escalation rows. Adjudicated: **first stands.** Table 22: "None of the 29 subjects in the dose-determining set experienced DLTs in any of the dose levels tested (0.0128 to 60 mg)". No impact.

**Epcoritamab — MTD.** Independent: NOT STATED (conditional language only, p.105). First: not reached. Adjudicated: **first stands.** Table 22 states directly: "a MTD was not identified." No impact.

**Glofitamab — per-dose PK.** Independent: RP2D Cmax 9.41 mcg/mL, AUCtau 44.47 day·mcg/mL (Table 25, p.86). First: PK NO everywhere. Adjudicated: **independent wins — add PK YES at RP2D (Cmax 9.41, AUCtau 44.47).** Verified in text. Still 1 PK level; no count change.

**Glofitamab — MTD.** Independent: no numeric MTD value stated (25 mg as first dose exceeded MTD, p.84). First: MTD reached yes. Adjudicated: **first stands — MTD identified (numeric value not stated in the review).** Evidence: "Glofitamab 25 mg was declared to exceed the maximum tolerated dose when given as the first glofitamab dose" — the review asserts an MTD was determined in the trial (a dose exceeded it); its value is not quoted. **Judgment call, documented here.** No count change (stays 5/25 identified).

**Inavolisib — per-dose PK.** Independent: steady-state Cmax 69 ng/mL at 9 mg (PDF p.39). First: PK NO. Adjudicated: **independent wins — add Cmax 69 ng/mL at 9 mg.** Verified in text. Still 1 PK level; no count change.

**Mobocertinib — per-dose PK (AUC).** Independent: human AUC 951 ng·h/mL at 160 mg (p.43). First: AUC "?". Adjudicated: **independent wins — add AUC 951 ng·h/mL at 160 mg.** Verified in text. No count change.

**Pirtobrutinib — per-dose response (200 mg 58.4%).** Independent: observed ORR by dose NOT FOUND; model-predicted 58.5% at 200 mg (Table 86, p.232). First: 58.4% (n=45). Adjudicated: **first stands.** The 58.4% is observed, not model-predicted: "the ORR in the PAS subgroup receiving a starting dose of 200 mg QD was 58.4%" (45/77). The model-predicted 58.5% is a coincidental near-match. No impact.

**Pirtobrutinib — dose-lock.** Independent: RP2D identified 07 May 2020. First: not stated. Adjudicated: **independent wins — lock date 07 May 2020, point end of Phase 1.** Evidence: "On 07 May 2020, the RP2D of pirtobrutinib was identified as 200 mg QD" + "established at the end of the Phase 1 portion of Study 18001". **Changes a reported number (§5.2).**

### Reviewer B set (28)

**Sotorasib — MTD.** Independent: NOT STATED (no MTD statement anywhere; "MTD" appears only as glossary + figure footnotes). First: not reached. Adjudicated: **independent wins — NOT STATED.** The first extraction's "no" is an inference from the absence of an MTD, not a stated fact. **Changes a reported number (§5.3: MTD split).**

**Pralsetinib — dose-lock point.** Independent: point stated, no date — "Phase 1 ran until the RP2D was determined, at which point Phase 2 was initiated" (p.121). First: not stated. Adjudicated: **independent wins — point end of escalation; date not stated.** **Changes a reported number (§5.2).**

**Repotrectinib — per-dose PK (single-dose Cmax).** Independent: single-dose 160 mg Cmax 714 ng/mL, AUCinf 10,000 (Phase 1a, N=18, Table 28). First ("160_QD/BID_RP2D" row): Cmax 784, AUC0-24 7,420. Adjudicated: **both real — different populations.** Phase 1a single-dose: 714 / 10,000; RP2D-population single-dose (N=315): 784 / 12,200 AUCinf, 7,420 AUC0-24 (Table 28). Record both with population labels. No count change.

**Repotrectinib — FDA "optimal" attribution.** Independent: "optimal dose" wording is the Applicant's position (p.84); FDA's own assessment (p.248): "The proposed dose was supported by the efficacy and safety data from the pivotal trial." First: FDA view "Optimal". Adjudicated: **independent wins — correct the FDA-view label from "Optimal" to "Supported".** D14 stays 3 (explicit endorsement, p.248). No count change.

**Repotrectinib — DLT window.** Independent: DERIVED, 28 days (first-cycle DLTs, p.106 + 28-day cycles, Table 30 p.96). First: "DLT window (days): 28" with no classification label. Adjudicated: **DERIVED, 28 days.** Confirmed by the first extraction's own notes ("the 28-day figure is derived from first-cycle + 28-day cycle length and is flagged as derived here"). **Changes a reported number (§5.2: DLT window stated 3→2).**

**Revumenib — RP2D (pediatric secondary).** Independent adds pediatric RP2Ds: 95 mg/m² q12h with strong CYP3A4i, 160 mg/m² q12h without (p.159). First: adult only. Adjudicated: **independent wins — record the pediatric secondary RP2Ds.** Adult primary RP2D unchanged. Manuscript note: the "four programs have a second RP2D" sentence needs a footnote (revumenib has pediatric rows too).

**Revumenib — per-dose PK (AUC).** Independent: AUCtau 10,150 (276 mg) and 22,610 (163 mg) ng·h/mL (p.88). First: AUC "?". Adjudicated: **independent wins — add AUCtau values.** Verified in text. No count change (already 2 PK levels).

**Revumenib — per-dose response.** Independent: Table 62 relative dose levels — L-2 1/1 (100.0%), L-1 7/29 (24.1%), RP2D 22/104 (21.2%), L+1 5/9 (55.6%), L+2 0/1 (0.0%). First: single row "163 (Phase 2)" ORR 21.0% (n=12, N=125). Adjudicated: **independent wins — replace with the Table 62 relative levels.** The first extraction's row is internally inconsistent (12/125 = 9.6%, not 21.0%); the Table 62 values are verified in text ("Total 1/1 100.0% 7/29 24.1% 22/104 21.2% 5/9 55.6% 0/1 0.0%"; "CR/CRh 22/104 (21.2%)"). **Flag for the re-run (§5.5): whether relative levels count toward "per-dose response ≥2 levels" (11→12?) and "both PK and response ≥2" (6→7?) — the PK levels are RP2D variants under different CYP3A4-inhibitor conditions and do not overlap the response levels, so the re-run must decide and document the rule.**

**Revumenib — FDA statements + D14.** Independent: FDA's Assessment (p.273): "The proposed dose is acceptable in general, but it is inadequate to claim that the proposed dose met all requirement for an optimal dose considering the limitation of currently available clinical data and the adverse events observed and its association with Cmax." First: "Agreed ... no 'dose optimization' language." Adjudicated: **independent wins — Category 2.** Verified verbatim in the review text. The FDA explicitly rejected the applicant's claim that the dose met optimal-dose requirements. **Changes a reported number (§5.1).**

**Ripretinib — per-dose PK (single-dose).** Independent adds single-dose 150 mg values (cancer N=24: AUC 6,634, Cmax 502; healthy N=7: AUC 9,753, Cmax 592; pp.78–79). First: steady-state only. Adjudicated: **independent wins — add as additional detail.** Steady-state values agree. No count change.

**Selpercatinib — dose-lock point.** Independent: point stated, no date — "A RP2D of 160 mg BID was selected by the Safety Review Committee (SRC) during Phase 1 of the study and has been used for all patients in the Phase 2 dose expansion phase" (p.166); Protocol v5.0 (30 May 2018) records the selection (p.172). First: not stated. Adjudicated: **independent wins — point end of Phase 1; date not stated** (the protocol v5.0 date is a document date, not a lock date). **Changes a reported number (§5.2).**

**Talquetamab — per-dose response.** Independent (Phase 1 SC cohorts, p.82): 0.4 mg/kg weekly 70.0%, 0.8 mg/kg Q2W 63.6%; pooled updated (Sep 2022 cutoff) 74.1% / 73.1%. First: 0.4 weekly Phase 1 71.4% (15/21), RP2D 72.7% (104/143); 0.8 Q2W Phase 1 69.4% (25/36), RP2D 55.2% (80/145). Adjudicated: **both real — different populations/cutoffs, all verified in text** ("ORR 70.0% and 63.6%" Phase 1 portion, p.82; "15 (71.4%) ... 104 (72.7%)"; "ORR was 55.2% overall"; "25 (69.4%) ... 80 (55.2%)"; pooled "74.1% ... 73.1%"). Record all with population/cutoff labels. No reported-number impact (no replication pair; shape not evaluable).

**Tarlatamab — per-dose PK.** Independent: steady-state trough 0.44, peak 4.3 (units as printed, mg/mL) at 10 mg (p.94, §6.2.1). First: PK NO. Adjudicated: **independent wins — add trough 0.44 / peak 4.3 at 10 mg.** Verified in text ("were 0.44 and 4.3 mg/mL, respectively, based on pooled data across phase 1"). Still 1 PK level; no count change.

**Tarlatamab — per-dose response.** Independent (Study 20200491 Part 1 interim, investigator-assessed): 10 mg 34.4%, 100 mg 35.5%. First (Study 20160323 Phase 1): 10 mg 33.3% (8/24 evaluable), 100 mg 19.7% (15/76); Phase 2 (20200491): 10 mg 41.4% (41/99), 100 mg 33.3% (29/87). Adjudicated: **both real — different studies.** The replication pair correctly uses the Phase 1 (20160323) 33.3% vs registrational (20200491) 41.4%. No reported-number impact.

**Tarlatamab — dose-lock.** Independent: dated — "On October 5, 2022, the Applicant submitted a rationale for RP2D document... On November 9, 2022, FDA agreed with the Applicant's rationale/proposal that the tarlatamab 10 mg dose appeared acceptable as the dose to be continued for further evaluation" (p.42). First: not stated. Adjudicated: **independent wins — lock date 9 Nov 2022; point post-interim-analysis** (selection followed the prespecified Part 1 interim analysis comparing 10 vs 100 mg). **Changes a reported number (§5.2).**

**Trastuzumab deruxtecan — per-dose response (5.4 mg/kg).** Independent: Table 9 (PDF p.82) pooled dose-response: 5.4 mg/kg 132/211 (63%). First: J101 51.0% (26/51), DESTINY-Breast01 60.3% (111/184), pooled J101+U201 58.3% (137/235). Adjudicated: **both real — add the Table 9 pooled dose-response value (132/211, 63%) as a fourth population.** Table 9 rendered and read visually (5.4 mg/kg: 211 HER2+ patients, 132 responders, ORR 63%). The replication pair (51.0% vs 60.3%) is unchanged — it uses the Phase 1 trial vs the registrational trial, not the pooled dose-response population. No reported-number impact.

**Trastuzumab deruxtecan — D14.** Independent: 3 (the "unclear whether lower doses may maintain efficacy" remark is uncertainty about untested lower doses, not a statement that the selected dose may not be optimized). First: no D14 assigned; D6 bucket "not optimized / not determined, no requirement". Adjudicated: **Category 2.** FDA (p.82, highlighted in the review itself): "unclear whether lower doses may maintain efficacy while reducing the risks of fam-trastuzumab deruxtecan" + "minimal effective dose not determined (only 3 HER2-positive patients below 5.4 mg/kg)". If it is unclear whether a lower dose maintains efficacy, whether the selected dose is optimal is undetermined — the mirror image of asciminib (higher dose might be better). The independent reviewer's distinction is rejected. **Counts toward §3.**

**Vorasidenib — RP2D.** Independent: 40 mg QD F2 (printed p.112). First: 50 mg QD F1 (approved label dose 40 mg QD F2 noted). Adjudicated: **both real — audit RP2D stays 50 mg QD F1** (the Phase 1 RP2D designated in Table 28, pp.120–121: "RP2D: 50 mg QD F1, one level below 100 mg QD where DLTs occurred"); **40 mg QD F2 is the FDA-recommended/approved dose and the INDIGO dose** ("the recommended dose of vorasidenib 40 mg orally once daily (or 50 mg equivalent)"). Record both. Classification unchanged under either reading (indeterminate (a) via D4/tolerability-absent in both: 100 mg 28.6% vs RP2D with no tolerability data at the comparator). No impact.

**Vorasidenib — per-dose PK.** Independent: no per-dose values for 25/100/200/300 mg; adds single-dose 50 mg values (fasted Cmax 75.4, AUC0-t 2,810; fed low-fat Cmax 177, AUC0-t 3,800; printed p.116). First: 300 mg QD Cmax 0.493, AUC 3.984 (0-10h, C1D15). Adjudicated: **partial — first stands on 300 mg** (Sec 6.3.1, p.117: "Multiple-dose glioma PK at 300 mg QD: geometric mean Cmax 493 ng/mL; AUC0-10hr 3984.1 hr.ng/mL"); **independent wins on the 50 mg single-dose values — add them.** No count change.

**Vorasidenib — per-dose response.** Independent: "No per-dose ORR is given. Efficacy in glioma is assessed by PFS and by tumor 2-HG suppression, not ORR." First: per-dose ORR rows (10 mg 0.0% N=3; 25 mg 100.0% N=1; 50 mg 0.0% N=5; 100 mg 28.6% N=7; 200 mg 16.7% N=6; 300 mg N=0). Adjudicated: **first stands.** Per-dose ORR exists in Table 48 (PDF p.182, RANO-LGG, non-enhancing glioma FAS) — the independent reviewer missed it. Caveats recorded: denominators are tiny (N=1–7); endpoint is RANO-LGG ORR including minor responses, not standard ORR; perioperative C001 ORRs (10 mg 37.5%, 50 mg 50.0%, denominators not stated) and 2-HG PD (10 mg 63.5%, 50 mg 92.6%) are additional context. No impact on the "unclear" shape.

**Vorasidenib — per-dose DLT counts.** Independent: no numerical counts per dose level (DLT type: transaminase elevation at 100–300 mg). First: DLT count 1 at 200 mg QD. Adjudicated: **first stands.** Case narrative: a 16-year-old subject "started vorasidenib at the 100 mg QD dose level, and the dose was subsequently escalated to 200 mg QD. The serious aspartate aminotransferase increased occurred at the 200 mg QD dose level" (also a DLT and an AESI). That is 1 DLT at 200 mg QD. No impact.

**Vorasidenib — FDA statements.** Independent: "FDA does not agree with the applicant proposed [REDACTED (b)(4)] dosing" (printed pp.112, 135). First: p.120 E-R caveat. Adjudicated: **both real — both belong in the record.** The redacted disagreement's subject cannot be characterized (not classifiable as an optimization concern, not a dose-comparison requirement). The p.120 E-R caveat is verified in the PDF ("The exposure-response relationship and time course of pharmacodynamic response for the safety and effectiveness of vorasidenib have not been fully characterized"; efficacy E-R "remains inconclusive given the narrow range and a large variability of exposures at 40 mg QD").

**Vorasidenib — D14.** Independent: 4 (no readable endorsement, no readable concern; redacted disagreement unclassifiable). First: no D14 assigned; label "Accepted with caveat". Adjudicated: **Category 2.** The p.120 statement — the E-R relationship for the safety and effectiveness of vorasidenib "has not been fully characterized" and efficacy E-R "remains inconclusive" at the 40 mg QD dose — states that the exposure–response basis for the dose is not characterized, and no readable FDA endorsement of the adult dose exists to outweigh it. **Distinguished from dostarlimab (Category 3):** there the FDA added "E-R did not suggest any necessary changes of the recommended therapeutic dose" and affirmatively agreed the regimen is appropriate — an explicit closure the vorasidenib review lacks. The independent reviewer's Category 4 is rejected: category 4 requires no FDA statement questioning the dose, and p.120 questions the dose's E-R basis. **Counts toward §3.**

**Zanubrutinib — per-dose PK (Table 64).** Independent: observed patient multiple-dose values (Table 64, PDF p.172): 40 mg QD Cmax 79 / AUC 339; 80 mg QD 179 / 595; 160 mg QD 390 / 1277; 320 mg QD 608 / 2279; 160 mg BID 344 / 1195 (ng/mL; ng·hr/mL; AUC is AUC8h,ss). First: only 160 mg BID (314 / 2295) and 320 mg QD (543 / 2180) from §6.2.1. Adjudicated: **independent wins — add the Table 64 observed values.** Table 64 rendered and read visually; values match exactly. Note: Table 64 AUC is AUC8h,ss (arithmetic means) vs §6.2.1 AUC0-24h (geometric means) — the two sets are not directly comparable, and the shape conclusion below rests on the Cmax fold, which is interval-independent. **Changes a reported number (§5.4): exposure fold across the tested range becomes 7.7× (Cmax 79→608) instead of 1.05×, so the shape is mixed, not flat.** I3 justification unchanged (RP2D exposure within 2-fold of max: Cmax 608/344 = 1.77×; response maximal at the RP2D, 85.7%).

**Zenocutuzumab — per-dose response.** Independent: NSCLC 21/64 (32.8%, previously-treated subset); PDAC 12/30 (40%, executive-summary figure). First: NSCLC 33.3% (n=25, N=99); PDAC 41.4% (n=12, N=39). Adjudicated: **both partly right — correct denominators are NSCLC 25/75 (33.3%, BICR, PES; previously-treated subset 21/64, 32.8%) and PDAC 12/29 (41.4%, BICR, PES).** Evidence: "All 75 patients in the NSCLC PES were assessed for response by BICR and the ORR was 33.3% ... comparable for the 64 previously-treated patients (32.8%)"; "All 29 patients in the PDAC PES were assessed for response per BICR and the ORR was 41.4%". The first extraction's percentages and responder counts are right; its denominators (99, 39) are wrong. The independent's 40% (12/30) is the executive-summary rounding. No reported-number impact.

**Zenocutuzumab — FDA statements + D14.** Independent: PDF p.91 — "although there is a lack of dosage optimization in the current proposed patient population, the recommended dosage of zenocutuzumab in the proposed patient population is acceptable...". First: "The FDA generally agrees with the Applicant's dose selection" (omits the p.91 language). Adjudicated: **independent wins — Category 2.** Verified verbatim. Explicit "lack of dosage optimization" language; the priority rule puts 2 above the accompanying "acceptable". **Changes a reported number (§5.1).**

## 3. Four-way FDA verdict (D14, adjudicated)

| Category | n / 25 | % (95% CI) | Programs |
|---|---|---|---|
| 1. Dose-comparison requirement | 3 | 12.0% (2.5–31.2) | adagrasib, inavolisib, sotorasib |
| 2. Explicit optimization concern | 6 | 24.0% (9.4–45.1) | asciminib, pirtobrutinib, trastuzumab deruxtecan, revumenib, vorasidenib, zenocutuzumab |
| 3. Explicit endorsement | 16 | 64.0% (42.5–82.0) | amivantamab, avapritinib, belzutifan, dostarlimab, elranatamab, epcoritamab, glofitamab, mobocertinib, pemigatinib, pralsetinib, repotrectinib, ripretinib, selpercatinib, talquetamab, tarlatamab, zanubrutinib |
| 4. No documented concern | 0 | 0.0% (0.0–13.7) | — (empty) |

**Headline (categories 1+2): 9/25 (36.0%, 95% CI 18.0–57.5).** Every review contains at least an endorsement or a concern — category 4 is empty. The three programs that move from D6 "aligned" to D14-2 are revumenib, vorasidenib, and zenocutuzumab (the first extraction missed the concern language in each); asciminib, pirtobrutinib, and trastuzumab deruxtecan were already in the D6 "not optimized / not determined" bucket.

## 4. The "not fully characterized" rule (applied consistently)

Category 2's third trigger is "the exposure–response basis for the dose is not characterized." Three programs carry "not fully characterized" E-R language; they were adjudicated differently, on a documentable distinction, not on the phrase alone:
- **Dostarlimab → 3.** FDA: "The ER relationships ... have not been fully characterized" (pp.59, 61) BUT ALSO "E-R did not suggest any necessary changes of the recommended therapeutic dose" and "The FDA agrees with the Applicant's position" that the regimen is appropriate. The FDA closed the question itself. Both extractions agree on 3.
- **Vorasidenib → 2.** FDA: E-R "has not been fully characterized" and efficacy E-R "remains inconclusive" at the 40 mg QD dose, with no readable endorsement of the adult dose and a redacted FDA disagreement on dosing. The question is left open.
- **Trastuzumab deruxtecan → 2** on different language ("unclear whether lower doses may maintain efficacy"; "minimal effective dose not determined"), not on the phrase.

## 5. Reported numbers that would change

The analysis script must be re-run on the adjudicated values (`validation/adjudicated-values.csv`); the changes below are what the re-run should produce. Items marked CONDITIONAL need a re-run decision noted in the re-run report.

### 5.1 FDA verdict — CHANGES
- Table 4 (D6 buckets) is replaced by the D14 four-way table (§3): 3 / 6 / 16 / 0.
- Headline "FDA not optimized or PMR": **6/25 (24.0%, CI 9.4–45.1) → 9/25 (36.0%, CI 18.0–57.5).**
- Abstract, Results, Discussion, and Conclusion text citing 6/25 and 24.0% must be updated to 9/25 and 36.0%.

### 5.2 Evidence completeness (Table 5) — CHANGES
- DLT window stated: **3/25 (12.0%) → 2/25 (8.0%, CI 1.0–26.0)** — asciminib (28 d, stated) and sotorasib (21 d, stated) only; repotrectinib (28 d) is DERIVED, not stated.
- Dose-lock point recorded: **0/25 → 6/25 (24.0%, CI 9.4–45.1)**; dated 4/25 (amivantamab 11 Feb 2019, elranatamab 22 Jul 2022, pirtobrutinib 07 May 2020, tarlatamab 9 Nov 2022); point-only 2/25 (pralsetinib, selpercatinib). The milestone-only sensitivity REMAINS not computable: the per-cohort evidence itself is not dated in the reviews, so knowing the lock date does not let the test be re-run. The manuscript sentence "no review states when the RP2D was locked" must be corrected to name the 4 dated programs and the 2 point-only programs.

### 5.3 MTD split — CHANGES (headline rate unchanged)
- MTD identified stays 5/25 (20.0%). Not reached **15 → 14**; not stated **5 → 6** (sotorasib). Update the Results sentence reporting the split.

### 5.4 Dose–response shape — CHANGES (pending re-run confirmation)
- Zanubrutinib: **flat → mixed.** Exposure fold across the tested range is 7.7× (Cmax 79→608 ng/mL, Table 64 observed values) with a 2.4-point response range — the exposure component meets the rising threshold while the response component is flat, which is the D2 definition of mixed. Shape counts become **flat 0, rising 0, inverted 0, mixed 4, unclear 2, not evaluable 19.** The I3 sensitivity counts (3/1/21) are unchanged: zanubrutinib remains justified under I3 (RP2D exposure within 2-fold of max; maximal response at the RP2D). Update the shape text, Table 3, and the I3 paragraph (the "1.05-fold exposure change" description of zanubrutinib no longer holds; the 1.05-fold figure described only the 160 BID vs 320 QD pair).

### 5.5 Per-dose response / PK completeness — CONDITIONAL (re-run to decide)
- **Per-dose response ≥2 levels: 11/25 → possibly 12/25** (revumenib Table 62 relative levels L-2/L-1/RP2D/L+1/L+2). Conditional on the re-run's level-counting rule: relative dose levels are real dose levels, but the mapping to absolute doses is not in the extraction, and the PK levels (RP2D variants under different CYP3A4-inhibitor conditions) do not overlap them.
- **Both per-dose PK and per-dose response at ≥2 levels: 6/25 → possibly 7/25** on the same condition. Recommendation: count only levels where PK and response overlap for the "both" figure, or report it with the caveat; do not let the count rise on non-overlapping levels without saying so.
- **Per-dose DLT counts complete (every Phase 1 row): 2/25 → possibly 3/25** (amivantamab, if the re-run merges the split 1050 mg rows — the 1050 (RP2D) row NULL is a row-split artefact; the count 1 belongs to the 1050 mg cohort).

### 5.6 Manuscript text corrections (no number changes)
- "Four programs have a second RP2D" — add a footnote: revumenib also has pediatric secondary RP2Ds (95 mg/m² q12h with strong CYP3A4i; 160 mg/m² q12h without).
- Repotrectinib FDA-view label "Optimal" → "Supported" (the "optimal dose" wording is the Applicant's, p.84; FDA's own words are "supported by the efficacy and safety data", p.248).
- Elranatamab Type C dose-optimization meeting (5 Apr 2022): "held" → "cancelled" (feedback in preliminary comments).
- Epcoritamab: merge split sub-cohort rows (c8/c8a, c9/c9a, c10/c10a, c11/c11a) to combined-cohort values; do not sum responder counts across split rows.
- Zenocutuzumab denominators: NSCLC 25/75 (not N=99); PDAC 12/29 (not N=39).
- Vorasidenib: record both the Phase 1 RP2D (50 mg QD F1) and the FDA-recommended/approved dose (40 mg QD F2).

### 5.7 Confirmed UNCHANGED
- **Primary endpoint: justified 0, not justified 1 (sotorasib), indeterminate 24/25 (96.0%).** No adjudicated value touches the primary classification: zanubrutinib's shape change does not affect its indeterminate (a) status under the literal rule; revumenib's response change does not create a determinate program; the D14 reclassification is a secondary endpoint.
- I3 sensitivity: justified 3, not justified 1, indeterminate 21.
- RP2D is the highest dose tested: 5/24 (20.8%).
- Replication: 8 pairs, median −3.7pp (tarlatamab 33.3% vs 41.4% and T-DXd 51.0% vs 60.3% verified as the correct Phase 1 vs registrational populations).
- Evidence completeness otherwise: per-dose PK ≥2 levels 11/25; per-dose DLT counts complete 2/25 (subject to §5.5); decision milestone identifiable 2/25.
- All 33 references, and the Op 't Hoog differentiation, are unaffected.

## 6. Limitations of this validation
- The independent reviewers worked from the extracted review texts and the PDFs; scanned-image pages with no text layer were flagged per program (inavolisib Table 49, pirtobrutinib Tables 96–97, avapritinib Tables 61–63/65, epcoritamab Table 12/22, adagrasib Table 51). Where the first extraction's values came from those image tables, the coordinator verified them by rendering the PDF pages and reading them visually (avapritinib Table 61, epcoritamab Table 22, T-DXd Table 9, zanubrutinib Table 64); the remaining image-table values were accepted on the strength of that verification pattern plus internal coherence (dose-proportional series, exact match to text-confirmed anchor values), not individually re-rendered.
- Glofitamab MTD ("yes, identified, value not stated") is a judgment call: the review asserts an MTD was exceeded but quotes no value. If a stricter rule (a numeric MTD value must be stated) is adopted, MTD identified becomes 4/25.
- The vorasidenib D14 Category 2 call turns on the "not fully characterized" rule in §4; a reader who applies a stricter reading (only the words "not optimized" / "not determined" trigger category 2) would put vorasidenib in category 4 and the headline at 8/25 instead of 9/25. The reasoning is documented here so the choice is auditable.
- The re-run (analysis script on adjudicated values) has not been performed; §5.4–§5.5 items are flagged, not computed.
