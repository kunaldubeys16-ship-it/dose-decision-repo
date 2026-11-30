#!/usr/bin/env python3
"""Build fda_case_studies.sqlite from the per-drug Phase 1 extraction CSVs.

Reads the *-phase1-extraction.csv files in this directory (25 programs as of
Nov 30 2026: the original 7 plus the Nov 2026 expansion), normalises them
into programs / cohorts / fda_assessments, and exports CSVs of each table to
csv_exports/.

Provenance: every cohort row keeps its source string from the extraction CSV
(source_table) and the PDF page references parsed out of it (source_page).
Values recorded as NOT_STATED in the extraction CSVs become NULL.
Derived values (arithmetic orr_n, etc.) are flagged in the source text by the
extraction agents and are carried through unchanged; see each drug's
*-extraction-notes.md.

Decision-milestone derivation (see README.md for the full definition and the
per-program basis notes): decision_milestone_dose is the earliest cohort
meeting all three functional criteria (repeat-dose PK reported; prespecified
PD/biomarker assessment with results reported; protocol DLT window elapsed),
or NULL with the reason in decision_milestone_basis.
"""
import csv
import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE / "fda_case_studies.sqlite"
EXPORT_DIR = HERE / "csv_exports"
RETRIEVAL_DATE = "2026-11-29"

PROGRAMS = [
    {
        "program": "sotorasib",
        "drug": "Sotorasib (Lumakras)",
        "application_number": "NDA 214665",
        "application_type": "NDA",
        "trial_nct_id": "NCT03600883",
        "trial_name": "CodeBreaK 100 (Study 20170543)",
        "phase": "Phase 1/2",
        "design": "BLRM with targeted toxicity probability interval (.20, .33)",
        "dlt_window_days": 21,
        "rp2d": "960 mg QD",
        "in_cohort_db": 1,
        "decision_milestone_dose": "180 mg QD",
        "decision_milestone_basis": (
            "Earliest cohort meeting all three functional criteria. Exposure: repeat-dose "
            "(Day 8) steady-state Cmax 6.44 ug/mL and AUC0-24h 31.7 hr*ug/mL reported "
            "(clinical pharmacology review). PD/activity: per-dose ORR reported (1/3, 33.3%) "
            "as early pharmacological activity (prespecified secondary endpoint). CAVEAT: no "
            "molecular target-engagement measure (KRAS G12C occupancy / pERK) is reported per "
            "cohort in the review - all ERK/occupancy data are nonclinical (cell lines, mice, "
            "PDX); the only clinical biomarker analysis is exploratory co-mutation profiling. "
            "The PD criterion is therefore met here via the per-dose response endpoint, not a "
            "molecular PD biomarker. Safety: 21-day DLT evaluation period elapsed (escalation "
            "proceeded to 360 mg; no DLTs in escalation per the published Phase 1 report)."
        ),
        "source_pdf": "sotorasib-NDA214665-multidiscipline-review.pdf",
        "fda_reference_id": "4803204",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/214665Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "amivantamab",
        "drug": "Amivantamab (Rybrevant)",
        "application_number": "BLA 761210",
        "application_type": "BLA",
        "trial_nct_id": "NCT02609776",
        "trial_name": "CHRYSALIS (Study EDI1001)",
        "phase": "Phase 1",
        "design": "3+3 dose escalation",
        "dlt_window_days": None,
        "rp2d": "1050 mg (<80 kg) / 1400 mg (>=80 kg) IV weekly x4 then q2w",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT observation "
            "window is never stated (only 'post-DLT evaluation period' is mentioned), so it "
            "cannot be confirmed elapsed. Exposure criterion fails: no numeric per-dose "
            "repeat-dose PK (Cmax/AUC) is reported - PK only qualitative (dose-proportional "
            ">=350 mg; accumulation ratios 2.88 at 1050 mg, 3.03 at 1400 mg; popPK t1/2 11.3 "
            "days); appendix PK tables are image-only in pdftotext. PD is present (complete "
            "sustained EGFR+MET target saturation >=700 mg; saturation from 350 mg), but 2 of "
            "3 criteria fail."
        ),
        "source_pdf": "amivantamab-761210-multidiscipline-review.pdf",
        "fda_reference_id": "4799000",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/761210Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "adagrasib",
        "drug": "Adagrasib (Krazati)",
        "application_number": "NDA 216340",
        "application_type": "NDA",
        "trial_nct_id": "NCT03785249",
        "trial_name": "KRYSTAL-1 (Study 849-001)",
        "phase": "Phase 1/2",
        "design": "Accelerated titration then mTPI",
        "dlt_window_days": None,
        "rp2d": "600 mg BID",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT evaluation "
            "window is never stated anywhere in the 288-page review. Exposure criterion "
            "fails: no per-dose repeat-dose PK table exists - only pooled steady-state values "
            "(Cmax,ss 2.5 ug/mL; t1/2 23 h); the one steady-state AUC (28,100 ng*h/mL) has no "
            "stated interval. Escalation cohorts were single-patient QD cohorts (n=1 at 150, "
            "300, 600, 1200 mg QD); FDA states dose response cannot be meaningfully analysed."
        ),
        "source_pdf": "adagrasib-216340-multidiscipline-review.pdf",
        "fda_reference_id": "5092534",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/216340Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "asciminib",
        "drug": "Asciminib (Scemblix)",
        "application_number": "NDA 215358",
        "application_type": "NDA",
        "trial_nct_id": "NCT02081378",
        "trial_name": "CABL001X2101",
        "phase": "Phase 1",
        "design": "Adaptive BLRM guided by EWOC",
        "dlt_window_days": 28,
        "rp2d": "40 mg BID (non-T315I) / 200 mg BID (T315I)",
        "in_cohort_db": 0,
        "decision_milestone_dose": "40 mg BID",
        "decision_milestone_basis": (
            "Earliest cohort meeting all three functional criteria. Exposure: steady-state "
            "Cmax 0.793 ug/mL and AUCtau 5.262 hr*ug/mL reported (Table 15). PD: BCR-ABL1 "
            "major molecular response (MMR, BCR-ABL1 <=0.1% IS) by Week 24 reported (4/25, "
            "16.0%, 95% CI 4.5-36) - BCR-ABL1 transcript is the prespecified PD/biomarker in "
            "CML. Safety: Cycle 1 (28-day) DLT window elapsed (escalation proceeded beyond 40 "
            "mg BID). CAVEAT: the PD readout is at Week 24, so the earliest decision point is "
            "~24 weeks after cohort start, not at DLT-window completion. Lower doses (10, 20 "
            "mg BID) have neither steady-state PK nor per-dose MMR reported."
        ),
        "source_pdf": "asciminib-215358-multidiscipline-review.pdf",
        "fda_reference_id": None,  # No Reference ID string in the extracted text of this PDF
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/215358Orig1s000,Orig2s000MultidisciplineR.pdf",
    },
    {
        "program": "mobocertinib",
        "drug": "Mobocertinib (Exkivity)",
        "application_number": "NDA 215310",
        "application_type": "NDA",
        "trial_nct_id": "NCT02716116",
        "trial_name": "AP32788-15-101",
        "phase": "Phase 1/2",
        "design": "3+3 dose escalation",
        "dlt_window_days": None,
        "rp2d": "160 mg QD",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT evaluation "
            "window is never defined in the review (only design-stage DLT-rate estimates: "
            "0.17-0.26 at MTD, 0.33 at 180 mg). Exposure criterion fails: no per-dose AUC and "
            "no per-dose PK table - steady-state Cmax reported only at 120 mg (0.0527 ug/mL) "
            "and 160 mg (0.0704 ug/mL). No per-dose DLT counts. (Approval later withdrawn "
            "after the confirmatory trial failed; recorded as context, not from the review.)"
        ),
        "source_pdf": "mobocertinib-215310-multidiscipline-review.pdf",
        "fda_reference_id": "4857343",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/215310Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "trastuzumab_deruxtecan",
        "drug": "Trastuzumab deruxtecan (Enhertu, T-DXd)",
        "application_number": "BLA 761139",
        "application_type": "BLA",
        "trial_nct_id": "NCT02564900",
        "trial_name": "DS8201-A-J101",
        "phase": "Phase 1",
        "design": None,  # No 3+3/BLRM/mTPI mention anywhere in the 261-page review
        "dlt_window_days": None,
        "rp2d": "5.4 mg/kg IV Q3W",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT evaluation "
            "window is never stated and the escalation design is never stated. Exposure "
            "criterion fails: no per-dose repeat-dose PK - popPK steady-state values exist "
            "only at 5.4 mg/kg (Cmax 122 ug/mL, AUC0-21d 735 ug*h/mL). No per-dose DLT counts "
            "(only the global statement 'no dose-limiting toxicity was observed' up to 8.0 "
            "mg/kg, PDF p206). Per-dose ORR exists only as a pooled J101+U201 analysis "
            "(Table 9), not as J101 Part 1 cohort data."
        ),
        "source_pdf": "trastuzumab-deruxtecan-761139-multidiscipline-review.pdf",
        "fda_reference_id": "4537638",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2019/761139Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "belzutifan",
        "drug": "Belzutifan (Welireg)",
        "application_number": "NDA 215383",
        "application_type": "NDA",
        "trial_nct_id": "NCT02974738",
        "trial_name": "MK-6482-001",
        "phase": "Phase 1/2",
        "design": None,  # No 3+3/BLRM/mTPI anywhere; 'dose-limiting' returns zero hits
        "dlt_window_days": None,
        "rp2d": "120 mg QD",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT evaluation "
            "window is never stated ('dose-limiting' returns zero hits in the review) and the "
            "escalation design is never stated. Exposure and PD are present at 120 mg QD "
            "(steady-state Cmax 1.7 ug/mL, AUC0-tau 18.1 ug*hr/mL; EPO suppression PD effect "
            "vs dose in Figure 3 and ER analysis at Day 1 of Week 3), but the safety criterion "
            "cannot be confirmed, so no milestone can be assigned."
        ),
        "source_pdf": "belzutifan-215383-multidiscipline-review.pdf",
        "fda_reference_id": "4840621",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/215383Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "glofitamab",
        "drug": "Glofitamab (Columvi)",
        "application_number": "BLA 761309",
        "application_type": "BLA",
        "trial_nct_id": "NCT03075696",
        "trial_name": "NP30179",
        "phase": "Phase 1/2",
        "design": None,  # No escalation design named in the review
        "dlt_window_days": None,
        "rp2d": "2.5/10/30 mg step-up Q3W (after obinutuzumab 1000 mg)",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "observation window is never stated ('DLT' appears 4 times in the whole "
            "review). Exposure criterion fails: no per-dose repeat-dose PK table "
            "(pooled popPK only). PD is only modeled CD20 receptor occupancy / "
            "exposure-response, not per-cohort results."
        ),
        "source_pdf": "glofitamab-761309-multidiscipline-review.pdf",
        "fda_reference_id": "5192035",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/761309Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "elranatamab",
        "drug": "Elranatamab (Elrexfio)",
        "application_number": "BLA 761345",
        "application_type": "BLA",
        "trial_nct_id": "NCT03269136",
        "trial_name": "C1071001",
        "phase": "Phase 1",
        "design": None,  # No escalation design named in the review
        "dlt_window_days": None,
        "rp2d": "12 mg Day 1 / 32 mg Day 4 / 76 mg Day 8 QW, then Q2W after >=24 weeks for responders",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "observation window is never stated ('DLT' appears 3 times, never with "
            "counts). Exposure criterion fails: no per-dose repeat-dose PK (only "
            "numeric PK is 76 mg Week-24). PD only as free-sBCMA declines in "
            "responders, not per-cohort results."
        ),
        "source_pdf": "elranatamab-761345-multidiscipline-review.pdf",
        "fda_reference_id": "5226136",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/761345Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "talquetamab",
        "drug": "Talquetamab (Talvey)",
        "application_number": "BLA 761342",
        "application_type": "BLA",
        "trial_nct_id": "NCT03399799",
        "trial_name": "64407564MMY1001 (MonumenTAL-1)",
        "phase": "Phase 1/2",
        "design": None,  # No design named; protocol amendments mention a DLT posterior probability range stopping rule (Bayesian hint, no name given)
        "dlt_window_days": None,
        "rp2d": "0.4 mg/kg weekly SC and 0.8 mg/kg Q2W SC (step-up 0.01/0.06 mg/kg)",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "observation window is never stated. Exposure criterion fails: no "
            "per-dose repeat-dose PK table. PD only as modeled EC90 coverage at "
            "the RP2Ds, not per-cohort results."
        ),
        "source_pdf": "talquetamab-761342-multidiscipline-review.pdf",
        "fda_reference_id": "5222858",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/761342Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "tarlatamab",
        "drug": "Tarlatamab (Imdelltra)",
        "application_number": "BLA 761344",
        "application_type": "BLA",
        "trial_nct_id": "NCT03319940",
        "trial_name": "Study 20160323 (DeLLphi-300)",
        "phase": "Phase 1",
        "design": None,  # No escalation design named in the review
        "dlt_window_days": None,
        "rp2d": "1 mg Day 1 -> 10 mg Day 8, Day 15, Q2W thereafter",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. The DLT concept is absent from the "
            "review entirely ('DLT'/'dose-limiting' occur zero times), so the safety "
            "criterion cannot be assessed. Exposure criterion fails: no per-dose "
            "repeat-dose PK table (PK figures are image-only). PD only as figure "
            "profiles (cytokines, CD69+ CD8+ T-cell activation) without numeric "
            "per-dose values. Note: the review never states any NCT number; trial "
            "identity rests on Study 20160323 = DeLLphi-300."
        ),
        "source_pdf": "tarlatamab-761344-multidiscipline-review.pdf",
        "fda_reference_id": "5382024",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/761344Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "revumenib",
        "drug": "Revumenib (Revuforj)",
        "application_number": "NDA 218944",
        "application_type": "NDA",
        "trial_nct_id": "NCT04065399",
        "trial_name": "SNDX-5613-0700 (AUGMENT-101)",
        "phase": "Phase 1/2",
        "design": "Rolling 6 (changed from accelerated titration -> 3+3 -> Rolling 6 in protocol v9.0, 2020-07-15)",
        "dlt_window_days": None,
        "rp2d": "163 mg q12h with strong CYP3A4 inhibitor / 276 mg q12h without",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "observation window is never stated (DLT definition: any Grade >=3 QTc "
            "prolongation; no window length anywhere) — the binding and only missing "
            "constraint. Exposure IS present (steady-state PK at the RP2D regimens, "
            "Table 33) and PD IS present (gene-expression PD reported at all dose "
            "levels — 'all dose levels explored ... were at the top of the "
            "concentration-response curve'). Closest of the five new programs to an "
            "identifiable milestone."
        ),
        "source_pdf": "revumenib-218944-multidiscipline-review.pdf",
        "fda_reference_id": "5478470",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/218944Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "repotrectinib",
        "drug": "Repotrectinib (Augtyro)",
        "application_number": "NDA 218213",
        "application_type": "NDA",
        "trial_nct_id": "NCT03093116",
        "trial_name": "TRIDENT-1 (TPX-0005-01)",
        "phase": "Phase 1/2",
        "design": "3+3",
        "dlt_window_days": 28,
        "rp2d": "160 mg QD x 14 days then 160 mg BID",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Exposure criterion fails: no "
            "per-dose repeat-dose PK table. PD criterion fails: no per-dose "
            "response/PD reported; only nonclinical PD. (The DLT window, 28 days, "
            "is DERIVED from 'first cycle DLTs' plus 28-day cycles, not stated — "
            "see assessment notes.)"
        ),
        "source_pdf": "repotrectinib-218213-multidiscipline-review.pdf",
        "fda_reference_id": "5277412",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/218213Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "pirtobrutinib",
        "drug": "Pirtobrutinib (Jaypirca)",
        "application_number": "NDA 216059",
        "application_type": "NDA",
        "trial_nct_id": "NCT03740529",
        "trial_name": "BRUIN (LOXO-BTK-18001)",
        "phase": "Phase 1/2",
        "design": "3+3",
        "dlt_window_days": None,
        "rp2d": "200 mg QD",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "observation window is never stated (binding). Exposure criterion "
            "fails: no per-dose steady-state PK. PD is modeled BTK inhibition, "
            "not observed per-cohort occupancy. Note: the trial NCT is NOT_STATED "
            "in the review text; NCT03740529 is from the task brief and confirmed "
            "in the cohort DB."
        ),
        "source_pdf": "pirtobrutinib-216059-multidiscipline-review.pdf",
        "fda_reference_id": "5116352",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/216059Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "selpercatinib",
        "drug": "Selpercatinib (Retevmo)",
        "application_number": "NDA 213246",
        "application_type": "NDA",
        "trial_nct_id": "NCT03157128",
        "trial_name": "LIBRETTO-001 (LOXO-RET-17001)",
        "phase": "Phase 1/2",
        "design": "3+3 (changed from rolling six by protocol v2.0, 27 Mar 2017)",
        "dlt_window_days": None,
        "rp2d": "160 mg BID (120 mg BID if <50 kg)",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: no DLT "
            "window and no DLT counts anywhere. Exposure criterion fails per "
            "dose: steady-state PK only at 160 mg BID. PD pooled only "
            "(calcitonin/CEA biochemical response in MTC, not per dose)."
        ),
        "source_pdf": "selpercatinib-213246-multidiscipline-review.pdf",
        "fda_reference_id": "4604998",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/213246Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "pralsetinib",
        "drug": "Pralsetinib (Gavreto)",
        "application_number": "NDA 213721",
        "application_type": "NDA",
        "trial_nct_id": "NCT03037385",
        "trial_name": "ARROW (BLU-667-1101)",
        "phase": "Phase 1/2",
        "design": "BOIN (Bayesian optimal interval)",
        "dlt_window_days": None,
        "rp2d": "400 mg QD, fasted",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review — all three pillars fail. Safety: "
            "DLT window and DLT counts never stated. PD: prespecified PD was "
            "collected (RET allele in ctDNA, exploratory plasma markers, Phase 1 "
            "tumor biopsy) but no PD results are reported anywhere in the review. "
            "Exposure: per-dose steady-state PK only at 400 mg QD."
        ),
        "source_pdf": "pralsetinib-213721-multidiscipline-review.pdf",
        "fda_reference_id": "4667100",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/213721Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "avapritinib",
        "drug": "Avapritinib (Ayvakit)",
        "application_number": "NDA 212608",
        "application_type": "NDA",
        "trial_nct_id": "NCT02508532",
        "trial_name": "NAVIGATOR (BLU-285-1101)",
        "phase": "Phase 1",
        "design": "Standard 3+3",
        "dlt_window_days": None,
        "rp2d": "300 mg QD",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails outright: "
            "no DLT window/counts, and the term 'DLT'/'dose-limiting' does not "
            "appear anywhere in the review (verified by case-insensitive grep, 0 "
            "hits). Exposure criterion is met per dose (C1D15 steady-state PK at "
            "all 7 levels). PD is met only via per-dose response at 300/400 mg "
            "(sotorasib caveat applies — ORR, not a molecular PD biomarker)."
        ),
        "source_pdf": "avapritinib-212608-multidiscipline-review.pdf",
        "fda_reference_id": "4543562",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/212608Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "dostarlimab",
        "drug": "Dostarlimab (Jemperli)",
        "application_number": "BLA 761174",
        "application_type": "BLA",
        "trial_nct_id": "NCT02715284",
        "trial_name": "GARNET (Study 4010-01-001)",
        "phase": "Phase 1",
        "design": None,  # No escalation scheme named anywhere in the review
        "dlt_window_days": None,
        "rp2d": "500 mg IV Q3W x4 cycles, then 1000 mg IV Q6W (RTD)",
        "in_cohort_db": 0,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "window is never stated (binding constraint), and there is no DLT "
            "reporting at all for Part 1. Exposure criterion fails: no per-dose "
            "repeat-dose PK table. PD is present only qualitatively (sustained, "
            "consistent receptor engagement 'at all dose levels studied', Sec "
            "6.2.1, p58) with no per-dose numbers."
        ),
        "source_pdf": "dostarlimab-761174-multidiscipline-review.pdf",
        "fda_reference_id": "4783598",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/761174Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "epcoritamab",
        "drug": "Epcoritamab (Epkinly)",
        "application_number": "BLA 761324",
        "application_type": "BLA",
        "trial_nct_id": "NCT03625037",
        "trial_name": "EPCORE NHL-1 (GCT3013-01)",
        "phase": "Phase 1/2",
        "design": "Accelerated titration then standard titration (mBOIN per Amendment 5 if MTD not reached)",
        "dlt_window_days": None,
        "rp2d": "0.16 mg priming / 0.8 mg intermediate / 48 mg full, then 48 mg QW C2-3, Q2W C4-9, Q4W C10+",
        "in_cohort_db": 0,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "window is never stated (a 'DLT evaluation period' is mentioned, "
            "length never given). Exposure is present only at the RP2D (48 mg, "
            "Table 22) with no per-dose repeat-dose PK table, and PD is present "
            "only as a qualitative B-cell-depletion / T-cell-activation narrative."
        ),
        "source_pdf": "epcoritamab-761324-multidiscipline-review.pdf",
        "fda_reference_id": "5176690",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/761324Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "zanubrutinib",
        "drug": "Zanubrutinib (Brukinsa)",
        "application_number": "NDA 213217",
        "application_type": "NDA",
        "trial_nct_id": "NCT02343120",
        "trial_name": "BGB-3111-AU-003",
        "phase": "Phase 1/2",
        "design": "Standard 3+3 (Protocol v2: up to 6 patients before DLT assessment)",
        "dlt_window_days": None,
        "rp2d": "160 mg BID or 320 mg QD",
        "in_cohort_db": 0,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "assessment period is stated only as 'the end of Cycle 1' and the "
            "AU-003 cycle length is never stated, so the window in days is "
            "NOT_STATED. Exposure criterion fails: no per-dose repeat-dose PK "
            "below 320 mg/day. PD is present (median 100% BTK occupancy) but "
            "only at the RP2D regimens."
        ),
        "source_pdf": "zanubrutinib-213217-multidiscipline-review.pdf",
        "fda_reference_id": "4519846",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2019/213217Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "zenocutuzumab",
        "drug": "Zenocutuzumab (Bizengri)",
        "application_number": "BLA 761352",
        "application_type": "BLA",
        "trial_nct_id": "NCT02912949",
        "trial_name": "MCLA-128-CL01 (eNRGy)",
        "phase": "Phase 1/2",
        "design": None,  # No escalation scheme named anywhere in the review
        "dlt_window_days": None,
        "rp2d": "750 mg IV Q2W",
        "in_cohort_db": 0,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "window is never stated (binding constraint). Exposure criterion "
            "fails: no per-dose repeat-dose PK table. PD is absent in usable "
            "form: the only human PD data are a cytokine panel with no dose "
            "correlation, and HER3 saturation is a nonclinical expectation, not "
            "a measured per-dose result. No per-dose ORR exists in escalation."
        ),
        "source_pdf": "zenocutuzumab-761352-multidiscipline-review.pdf",
        "fda_reference_id": "5489197",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/761352Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "ripretinib",
        "drug": "Ripretinib (Qinlock)",
        "application_number": "NDA 213973",
        "application_type": "NDA",
        "trial_nct_id": "NCT02571036",
        "trial_name": "DCC-2618-01-001",
        "phase": "Phase 1",
        "design": None,  # No escalation scheme named anywhere in the review
        "dlt_window_days": None,
        "rp2d": "150 mg QD",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "window is never stated (binding constraint). Exposure criterion "
            "fails: no per-dose repeat-dose PK table (only 150 mg QD "
            "steady-state PK reported). PD is absent per cohort: the only PD "
            "is a preclinical exposure target (combined AUC0-24hr 10,000 "
            "ng*h/mL) and PET scans in GIST patients who progressed, with no "
            "per-cohort PD results."
        ),
        "source_pdf": "ripretinib-213973-multidiscipline-review.pdf",
        "fda_reference_id": "4609640",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/213973Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "pemigatinib",
        "drug": "Pemigatinib (Pemazyre)",
        "application_number": "NDA 213736",
        "application_type": "NDA",
        "trial_nct_id": "NCT02393248",
        "trial_name": "INCB 54828-101 (FIGHT-101)",
        "phase": "Phase 1/2",
        "design": None,  # No escalation scheme named anywhere in the review
        "dlt_window_days": None,
        "rp2d": "13.5 mg QD, 14 days on / 7 days off (21-day cycles)",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "window is never stated (binding constraint), and there are no "
            "per-dose DLT counts. Exposure and PD pillars are in fact present "
            "(steady-state PK at 6/9/13.5/20 mg; ex vivo pFGFR2alpha inhibition "
            "at trough and serum phosphate as a prespecified on-target PD "
            "biomarker), but without a stated DLT window the milestone cannot "
            "be identified. If the DLT-window gap were set aside, the earliest "
            "cohort satisfying exposure + PD would be 6 mg QD."
        ),
        "source_pdf": "pemigatinib-213736-multidiscipline-review.pdf",
        "fda_reference_id": "4594191",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/213736Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "vorasidenib",
        "drug": "Vorasidenib (Voranigo)",
        "application_number": "NDA 218784",
        "application_type": "NDA",
        "trial_nct_id": "NCT02481154",
        "trial_name": "AG881-C-002",
        "phase": "Phase 1",
        "design": "BLRM guided by EWOC",
        "dlt_window_days": None,
        "rp2d": "50 mg QD (F1 formulation; approved label dose 40 mg QD F2)",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "window is never stated (binding constraint). Exposure criterion "
            "fails: per-dose repeat-dose PK is reported only at 10 mg and "
            "300 mg, not across the escalation range. PD is met only via "
            "per-dose response (ORR) in C-002; the molecular PD biomarker "
            "(2-HG suppression) comes from the separate perioperative study "
            "C-001, not from the C-002 escalation cohorts."
        ),
        "source_pdf": "vorasidenib-218784-multidiscipline-review.pdf",
        "fda_reference_id": "5425021",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/218784Orig1s000MultidisciplineR.pdf",
    },
    {
        "program": "inavolisib",
        "drug": "Inavolisib (Itovebi)",
        "application_number": "NDA 219249",
        "application_type": "NDA",
        "trial_nct_id": "NCT03006172",
        "trial_name": "GO39374",
        "phase": "Phase 1",
        "design": None,  # No escalation scheme named anywhere in the review
        "dlt_window_days": None,
        "rp2d": "9 mg QD",
        "in_cohort_db": 1,
        "decision_milestone_dose": None,
        "decision_milestone_basis": (
            "Not identifiable from the review. Safety criterion fails: the DLT "
            "window is never stated and no per-dose DLT counts exist at all "
            "(binding constraint). Exposure criterion fails: no per-dose "
            "observed repeat-dose PK table (only popPK-simulated 9 mg exposures "
            "and dose-normalized FTIH values). PD is met only via per-dose "
            "response, and all reported GO39374 response is at 9 mg, so no "
            "earlier cohort can be assessed on response either."
        ),
        "source_pdf": "inavolisib-219249-multidiscipline-review.pdf",
        "fda_reference_id": "5460147",
        "review_url": "https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/219249Orig1s000MultidisciplineR.pdf",
    },
]

ASSESSMENTS = [
    {
        "program": "sotorasib",
        "dose_optimized_fda_view": "Not optimized - similar steady-state exposure across 180-960 mg; no clear dose-response trend for ORR; lower doses may provide acceptable anti-tumor activity; GI adverse events might be alleviated by a lower dose",
        "pmr_dose_study": 1,
        "pmr_details": "PMR: randomized dose-comparison study of sotorasib 240 mg vs 960 mg QD (executive summary; Section 13 Postmarketing Requirements, PDF p.215)",
        "notes": "Applicant's own model predicted a minimal efficacious dose of 30-240 mg QD; nonclinical data suggested target saturation at lower exposures.",
        "source_table": "Clinical pharmacology review, FDA assessment (NDA 214665 multidisciplinary review)",
        "source_page": "93-94; 215",
    },
    {
        "program": "amivantamab",
        "dose_optimized_fda_view": "Concurred with RP2D; numerically higher ORR at non-RP2D 1400 mg in <80 kg patients (42.9% vs 34.1% at RP2D 1050 mg) called inconclusive (small numbers / possibly higher exposure)",
        "pmr_dose_study": 0,
        "pmr_details": "None. Section 14 PMR is a confirmatory randomized Phase 3 (amivantamab + chemo vs chemo); PMCs are final CHRYSALIS report, Black/African American representation, diagnostic validation (PDF pp.209-210)",
        "notes": "No 'dose optimization' or 'Project Optimus' language anywhere in the review.",
        "source_table": "FDA Assessment, Section 6.3.2.1; Section 14 (BLA 761210 multidisciplinary review)",
        "source_page": "77; 209-210",
    },
    {
        "program": "adagrasib",
        "dose_optimized_fda_view": "Not determined optimal - limited evaluation at other doses; 79% Grade >=3 TEAEs and 82% dose reduction/interruption at 600 mg BID",
        "pmr_dose_study": 1,
        "pmr_details": "PMR 2 (Section 13, PDF pp.202-203): randomized 600 mg BID vs an alternative daily dosage (alternative dose NOT_STATED in review); protocol 10/2022, completion 06/2025, report 10/2025; also tests dosing with food",
        "notes": "MTD never declared; RP2D 600 mg BID on totality of efficacy/safety/PK (Cave,ss 2100 ng/mL vs preclinical target 1544 ng/mL).",
        "source_table": "FDA assessment, Section 8.3.2 Dose/Dose Response; Section 13 (NDA 216340 multidisciplinary review)",
        "source_page": "134-135; 202-203",
    },
    {
        "program": "asciminib",
        "dose_optimized_fda_view": "Acceptable but possibly not fully optimized - higher dose 'might achieve higher MMR rate without increasing toxicity'; limited data at higher doses to support a robust benefit/risk assessment",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMRs (Section 13, PDF p.262): #1 96-week ASCEMBL follow-up; #2 redacted (b)(4); #3 PREA pediatric dose study; clinical-pharmacology PMRs are DDI-related only",
        "notes": "For T315I, FDA agreed 200 mg BID is acceptable (MMR at Week 24 42%, 95% CI 28-58%).",
        "source_table": "FDA assessment (NDA 215358 multidisciplinary review)",
        "source_page": "96-97; 262",
    },
    {
        "program": "mobocertinib",
        "dose_optimized_fda_view": "Adequately justified",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMR #1 is the confirmatory randomized PFS trial (final report 03/2024, Section 13.0, PDF p.227); PMRs #2-6 cover QT, cardiac failure, renal, hepatic, BCRP",
        "notes": "RP2D = MTD = 160 mg QD; rationale: numerically higher ORR than all other doses, flat-but-positive exposure-response for efficacy, tolerability/dose intensity. Approval later withdrawn after confirmatory trial failed (context, not from the review).",
        "source_table": "Section 6.1; Section 6.3.2.2; Section 13.0 (NDA 215310 multidisciplinary review)",
        "source_page": "83; 108; 227",
    },
    {
        "program": "trastuzumab_deruxtecan",
        "dose_optimized_fda_view": "Not determined - 'unclear whether lower doses may maintain efficacy while reducing the risks'; minimal effective dose not determined (only 3 HER2-positive patients below 5.4 mg/kg)",
        "pmr_dose_study": 0,
        "pmr_details": "None. Sole PMR (3762-1) is confirmatory Phase 3 PFS; PMCs are immunogenicity only (Section 13, PDF p.221)",
        "notes": "5.4 vs 6.4 mg/kg chosen on safety (adjudicated drug-related ILD 9.4% at 5.4 vs 21.9% at >=6.4 mg/kg); ER-predicted ORR 63% vs 68%.",
        "source_table": "FDA Assessment, Section 6.2.2.1; Table 8; Section 13 (BLA 761139 multidisciplinary review)",
        "source_page": "75; 80-81; 221",
    },
    {
        "program": "belzutifan",
        "dose_optimized_fda_view": "Acceptable balance of safety and efficacy at 120 mg QD; no lower-dose adjustment desirable",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMRs: #1 safety analysis from 004 (anemia/hypoxia/second malignancies), #2 mouse carcinogenicity, #3 rat carcinogenicity; PMCs are efficacy follow-up and a non-RCC VHL tumor trial (Section 16, PDF pp.205-214)",
        "notes": "RP2D rationale: exposure plateau + saturation of EPO/epoetin suppression above 120 mg; FDA agreed.",
        "source_table": "Section 8.3.2.2, FDA Assessment; Section 16 (NDA 215383 multidisciplinary review)",
        "source_page": "84-85, 88; 205-214",
    },
    {
        "program": "glofitamab",
        "dose_optimized_fda_view": "Acceptable - FDA agreed the RP2D is acceptable (p76); no 'dose optimization' / Project Optimus language anywhere in the review",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMRs: confirmatory RCT (glofitamab+GemOx vs rituximab+GemOx, OS) + PREA pediatric study; no dose-comparison PMR",
        "notes": "RP2D chosen on safety/efficacy + preliminary E-R modelling and CRS mitigation. ORR generally increased with full dose (27% at <=0.3 mg to 65% at 16 mg, 80% at 0.5/2.5/10/30 mg). 25 mg as first dose declared to exceed the MTD (MTD value not stated).",
        "source_table": "FDA assessment (BLA 761309 multidisciplinary review)",
        "source_page": "76",
    },
    {
        "program": "elranatamab",
        "dose_optimized_fda_view": "Reasonable - Applicant's proposed 12/32 mg step-up dosing regimen 'appears to be reasonable' (p96); E-R 'appeared to support the 76 mg' (p259); a Type C dose-optimization meeting was held 2022-04-05",
        "pmr_dose_study": 0,
        "pmr_details": "None. Only PMR described: confirmatory Phase 3 MagnetisMM-5 (C1071005); no dose-comparison PMR",
        "notes": "76 mg chosen for highest exposure/ORR probability. Grade 2 CRS 47% with a single 44 mg step-up vs 13.7% with the 12/32 mg step-up. Reference ID: 5226136 (review body); the correction memo on pp1-3 carries 5226341.",
        "source_table": "FDA assessment (BLA 761345 multidisciplinary review)",
        "source_page": "96; 259",
    },
    {
        "program": "talquetamab",
        "dose_optimized_fda_view": "Agreed - FDA generally agrees with the Applicant's summary of pharmacology and clinical pharmacokinetics (p66); E-R supports the RP2Ds; no 'dose optimization' language",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMR 4473-1 confirmatory RCT (PFS); PMR 4473-2 oral-toxicity study; PMC 4473-3 T-cell-redirection-exposed patients; no dose-comparison PMR",
        "notes": "Higher doses less tolerable (dose reductions 26.7% to 54.5% weekly, 18.2% to 31.3% Q2W). Exactly one DLT stated in the whole review: Grade 3 rash in the 0.8 mg/kg Q2W SC Phase 1 cohort.",
        "source_table": "FDA assessment (BLA 761342 multidisciplinary review)",
        "source_page": "66",
    },
    {
        "program": "tarlatamab",
        "dose_optimized_fda_view": "Agreed - FDA generally agrees E-R analyses plus clinical findings support the proposed 1/10 mg regimen (p160); no 'dose optimization' language",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMR 1: confirmatory randomized trial in ES-SCLC; PMR 2: integrated safety analysis (CRS/ICANS/neurotoxicity); no dose-comparison PMR",
        "notes": "10 mg numerically higher efficacy vs lower doses in FIH and comparable to 100 mg in randomized Phase 2 Part 1 (ORR 34.4% vs 35.5%) with better tolerability; E-R at near-maximal efficacy at 10 mg. Apparent units error in the review flagged in notes (1/10 mg steady-state trough/peak 'mg/mL', likely ug/mL) — not entered as a value.",
        "source_table": "FDA assessment (BLA 761344 multidisciplinary review)",
        "source_page": "160",
    },
    {
        "program": "revumenib",
        "dose_optimized_fda_view": "Agreed - FDA generally agrees revumenib at the proposed dosages induces clinical responses (p100); no 'dose optimization' language",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMR #1: safety-characterization trial; PMRs #2-4: PK in severe hepatic/renal impairment; no confirmatory-trial PMR (traditional approval); no dose-comparison PMR",
        "notes": "163 mg q12h met the Phase 2 primary endpoint; 276 mg q12h matched its exposure; t1/2 supports q12h; no TID benefit. No significant E-R relationship for CR+CRh/ORR/EFS/OS.",
        "source_table": "FDA assessment (NDA 218944 multidisciplinary review)",
        "source_page": "100",
    },
    {
        "program": "repotrectinib",
        "dose_optimized_fda_view": "Optimal - 'the cumulative data support the 160 mg QD/BID dose regimen... as the optimal dose' (Sec 6.3.2.2, p84); caveat: >90% of data from a single dose level",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMRs are pediatric dose-finding, ocular, hepatic, DDI; no dose-comparison PMR",
        "notes": "DLT window 28 days is DERIVED ('first cycle DLTs' p106 + 28-day cycles p97), not stated in the review. 3 DLTs overall, 2 located (Grade 3 dizziness at 160 mg BID and 240 mg QD); 3rd dose/description NOT_STATED. Steady-state exposure ~half single-dose (CYP3A4 auto-induction); BID titration compensates; E-R maximal ORR around 160 mg BID.",
        "source_table": "FDA assessment, Section 6.3.2.2 (NDA 218213 multidisciplinary review)",
        "source_page": "84",
    },
    {
        "program": "pirtobrutinib",
        "dose_optimized_fda_view": "NOT determined optimal - 200 mg 'appears to be an appropriate dosing regimen based on overall benefit-risk' BUT E-R analyses 'had significant limitations to determine if 200 mg daily is the optimal dosing regimen' since 89% of non-blastoid MCL patients started at 200 mg (Sec 6.3.2.2, p72)",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMRs: longer-term safety at 200 mg, second primary malignancies, randomized confirmatory BRUIN MCL-321 vs investigator's-choice BTK inhibitor; no dose-comparison PMR",
        "notes": "Trial NCT is NOT_STATED in the review text; NCT03740529 is from the task brief, confirmed in the cohort DB. Intrapatient escalation to 300 mg allowed (39/198, 19.7%). FDA caveat (p84): does NOT agree safety is the same at 300 vs 200 mg.",
        "source_table": "FDA assessment, Section 6.3.2.2 (NDA 216059 multidisciplinary review)",
        "source_page": "72; 84",
    },
    {
        "program": "selpercatinib",
        "dose_optimized_fda_view": "Agreed - FDA generally agrees with the Applicant's assessment of the 160 mg BID dosage regimen (p116); no 'not optimal' language",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMRs: randomized confirmatory trials in MTC/NSCLC/thyroid, adolescent growth, hepatic/renal PK, P-gp DDI, rodent carcinogenicity; no dose-comparison PMR",
        "notes": "E-R modeling: steady-state AUC0-24 giving 50% of max tumor decay rate is approx 30 mg BID; 160 mg BID is ~5x that, 'maximal benefit in terms of tumor shrinkage'; simulated shrinkage similar at 40, 80, 160 mg BID. Intrapatient escalation in 52 patients (9.8%).",
        "source_table": "FDA assessment (NDA 213246 multidisciplinary review)",
        "source_page": "116",
    },
    {
        "program": "pralsetinib",
        "dose_optimized_fda_view": "Agreed - FDA generally agrees with the Applicant's position (p107); 400 mg QD has 'an acceptable safety profile'; no 'not optimal' language",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMRs 3916-1 confirmatory efficacy, 3916-3 to -8 DDI/PBPK/hepatic; PMC 3916-9 randomized vs chemotherapy; no dose-comparison PMR",
        "notes": "400 mg QD was the MTD in the dose-finding phase (n=62). Only 400 mg QD gives high probability (39.8%) of Ctrough above the predicted brain IC90 for RET inhibition (1514 ng/mL). At 400 mg QD steady state: Cmax 2.09 ug/mL, AUC 44.0 hr*ug/mL (derived from CL/F 9.10 L/h, flagged).",
        "source_table": "FDA assessment, Section 6.3.2.2 (NDA 213721 multidisciplinary review)",
        "source_page": "107",
    },
    {
        "program": "avapritinib",
        "dose_optimized_fda_view": "Effective and tolerable - 'The proposed dosage of 300 mg QD is effective and shows to have a manageable safety profile' (p60); FDA agreed with pooling 300/400 mg efficacy data; no 'not optimal' language, and no FDA statement on whether 300 mg is optimal vs merely effective/tolerable",
        "pmr_dose_study": 0,
        "pmr_details": "None. PMR-1 CNS adverse-reaction analysis, PMR-2 intracranial-hemorrhage analysis, PMR-3 severe-hepatic-impairment PK dose trial (special-population dose-finding, not a 300-vs-400 mg comparison); PMC-1 companion diagnostic; no dose-comparison PMR",
        "notes": "MTD was 400 mg QD; expansion starting dose reduced to 300 mg on 13 June 2017 after joint Investigator/Sponsor review, due to a high rate of CNS AEs. ORR 87.5% at 300 mg vs 72.7% at 400 mg (exon 18); Grade 3+ AEs 67% vs 82%. Per-dose PK table (Table 61, p152) is image-only and was read visually from the rendered page. 'DLT'/'dose-limiting' occur zero times in the review.",
        "source_table": "FDA assessment (NDA 212608 multidisciplinary review)",
        "source_page": "60",
    },
    {
        "program": "dostarlimab",
        "dose_optimized_fda_view": "Agreed with RTD, evidence thin - E-R analyses 'limited and inconclusive... not fully characterized' (p59); 'Study 4010-01-001 was not designed to assess efficacy or safety at different dose levels' (p63)",
        "pmr_dose_study": 0,
        "pmr_details": "None. Sole PMR 3909-1 (Section 13, PDF p.158) is a confirmatory trial in dMMR endometrial cancer (final report 07/2022); no dose-comparison PMR",
        "notes": "Review uses RTD (recommended therapeutic dose), not RP2D. RTD rationale: full receptor occupancy expected for the duration of treatment; E-R did not suggest changes at the RTD. Only one dose regimen was evaluated in the intended target population.",
        "source_table": "FDA assessment, Section 6.2.2.1; Section 6.3.2.2; Section 13 (BLA 761174 multidisciplinary review)",
        "source_page": "59; 63; 158",
    },
    {
        "program": "epcoritamab",
        "dose_optimized_fda_view": "Agreed - 'FDA agrees that the proposed dosing regimen of epcoritamab is acceptable for the indicated patient population' (p68); plateau of tumor killing at doses >=48 mg; E-R no longer significant within 48 mg alone",
        "pmr_dose_study": 0,
        "pmr_details": "None. 3 PMRs (Section 13, PDF pp.244-245): randomized confirmatory OS trial in R/R DLBCL; pediatric dose-confirmation trial; long-term safety analysis. Plus 1 PMC (minority PK/PD/safety/efficacy). No adult dose-comparison PMR",
        "notes": "Minimum efficacious full dose stated as 0.12 mg (p68). Full doses above 48 mg 'not expected to add efficacy benefit' given the plateau. No 'dose optimization' / Project Optimus language in the review.",
        "source_table": "FDA assessment, Section 6.3.2.2; Section 13 (BLA 761324 multidisciplinary review)",
        "source_page": "67-68; 244-245",
    },
    {
        "program": "zanubrutinib",
        "dose_optimized_fda_view": "Agreed - 'Yes. The proposed zanubrutinib dose of 160 mg BID resulted in a high ORR and durable responses... 320 mg QD is an appropriate alternative starting dose' (p57)",
        "pmr_dose_study": 0,
        "pmr_details": "None. 3 PMRs (Section 13, PDF pp.134-135): confirmatory randomized Phase 3 BGB-3111-306; in-vitro platelet-function studies; CYP3A-inhibitor PK/safety analysis. Plus 1 PMC (moderate CYP3A-inducer PK trial). No dose-comparison PMR",
        "notes": "Both RP2D regimens give median 100% BTK occupancy in PBMCs; E-R: 'no significant relationship between exposure and ORR'. No 'dose optimization' / Project Optimus language in the review.",
        "source_table": "FDA assessment, Section 6.3.1 (NDA 213217 multidisciplinary review)",
        "source_page": "57; 134-135",
    },
    {
        "program": "zenocutuzumab",
        "dose_optimized_fda_view": "Agreed - 'The FDA generally agrees with the Applicant's dose selection'; 750 mg Q2W 'supported by a clinically meaningful overall response rate, duration of response, and no positive trends in ER relationships for safety' (p96); caveat: nonclinical RO data 'do not significantly contribute to distinguishing between the clinically tested doses for optimization'",
        "pmr_dose_study": 0,
        "pmr_details": "None. 3 PMRs (Section 13, PDF pp.253-255): confirmatory NSCLC trial (>=100 evaluable); confirmatory PDAC trial (>=50 evaluable); integrated safety analysis. Plus 3 PMCs (NAb assay, 2 diagnostic validations). No dose-comparison PMR",
        "notes": "Dose 'not selected based on an MTD approach' (p95); selection on 'the totality of the PK/PD, safety, and efficacy data'. No 'dose optimization' / Project Optimus language in the review.",
        "source_table": "FDA assessment, Section 6.3.1; Section 13 (BLA 761352 multidisciplinary review)",
        "source_page": "96; 253-255",
    },
    {
        "program": "ripretinib",
        "dose_optimized_fda_view": "Concurred - FDA agreed the 150 mg QD regimen 'is supported by the established efficacy/safety data, results of the food effect study and exposure-response analyses' (p74); E-R caveat (small sample, one dosing regimen) is a caution, not a dose-optimization objection",
        "pmr_dose_study": 0,
        "pmr_details": "None. Section 13 (PDF p.194) lists two clinical-pharmacology PMRs (hepatic impairment; CYP2C8 substrates) and two PMCs (rifampin DDI; PBPK of a moderate CYP3A inducer). No dose-comparison PMR",
        "notes": "MTD not reached, so the RP2D was selected on exposure/pharmacology grounds (preclinical combined AUC0-24hr target 10,000 ng*h/mL; popPK simulation: >90% of patients above target at 150 mg QD vs 88% at 100 mg QD), not on tolerability limits. No 'not optimized' / 'dose optimization' / Project Optimus language in the review.",
        "source_table": "FDA assessment, Section 6.2.2.1; Section 6.3.2.1; Section 13 (NDA 213973 multidisciplinary review)",
        "source_page": "74; 81; 194",
    },
    {
        "program": "pemigatinib",
        "dose_optimized_fda_view": "Accepted, with a caveat - 'the proposed dosing regimen ... is acceptable based on the PK, efficacy, and safety data' (p70); E-R model 'suggesting that 13.5 mg is an optimal dose' (App. 19.4, pp192-193) but ORR-vs-exposure 'inconclusive' (p194) and bell-shaped (no monotonic gain above 13.5 mg)",
        "pmr_dose_study": 0,
        "pmr_details": "None. Section 13 (PDF p.162) lists one PMR: a randomized confirmatory trial (PFS/OS); Section 6 (p66) adds hepatic- and renal-impairment PK PMRs. No dose-comparison PMR",
        "notes": "Protocol specified the RP2D would be the MTD or the pharmacologically active dose, whichever was lowest; MTD not reached, so the RP2D is the pharmacologically active dose (76% ex vivo pFGFR2alpha inhibition at trough at 13.5 mg). No 'not optimized' / 'dose optimization' / Project Optimus language in the review.",
        "source_table": "FDA assessment, Section 6; Section 6.3; Appendix 19.4; Section 13 (NDA 213736 multidisciplinary review)",
        "source_page": "66; 70-71; 192-194; 162",
    },
    {
        "program": "vorasidenib",
        "dose_optimized_fda_view": "Accepted with caveat - 'The exposure-response relationship and time course of pharmacodynamic response for the safety and effectiveness of vorasidenib have not been fully characterized' (p120); E-R for efficacy 'inconclusive given the narrow range and a large variability of exposures at 40 mg QD' and flat at 40 mg QD",
        "pmr_dose_study": 0,
        "pmr_details": "None. Section 13 (PDF pp.257-261) lists five PMRs: comprehensive pediatric safety analysis; adult hepatotoxicity safety analysis; mouse carcinogenicity; rat carcinogenicity; severe hepatic impairment PK trial. No dose-comparison PMR",
        "notes": "RP2D 50 mg QD (F1) is one level below 100 mg QD where transaminase DLTs occurred; label dose 40 mg QD (F2) supported by PK comparability. Largest 2-HG suppression (median 92.6%) was at 50 mg QD in the perioperative study C-001. No 'not optimized' / 'dose optimization' / Project Optimus language in the review.",
        "source_table": "FDA assessment, Table 28; Section 6.2.2.1; Section 13 (NDA 218784 multidisciplinary review)",
        "source_page": "120-121; 112; 257-261",
    },
    {
        "program": "inavolisib",
        "dose_optimized_fda_view": "NOT optimized - 'the proposed dosage of inavolisib 9 mg PO QD may not be optimized due to 1) high rates of AEs and dose modifications, 2) positive E-R relationships for safety, 3) limited clinical data at lower dosages, and 4) lack of E-R relationships for efficacy' (p66); 'FDA does not agree that the proposed dosage is optimized' (p70)",
        "pmr_dose_study": 1,
        "pmr_details": "PMR 4718-1 (Section 13, PDF p.172): multicenter randomized trial comparing safety and activity of inavolisib 9 mg daily vs a lower daily dose in PIK3CA-mutant HR+/HER2- LA/mBC; draft protocol 04/2025, final protocol 10/2025, trial completion 10/2028, final report 04/2029",
        "notes": "Strongest 'not optimized' finding in the expansion set. Only 20 patients treated at dosages lower than 9 mg QD across the entire development program; all patients on inavolisib + palbociclib + fulvestrant received 9 mg QD. Grade >=3 AE probability by AUC quartile 20.3%/43.0%/43.0%/60.3% (p=0.000134). RP2D equals the MTD (9 mg QD, Stage 1 Arm A monotherapy).",
        "source_table": "FDA assessment, Section 6.1; Section 6.2.2.1; Section 13 (NDA 219249 multidisciplinary review)",
        "source_page": "66; 70-72; 172",
    },
]

# Derived dose-decision fields, one entry per program. Added Nov 2026 for the
# dose-decision hypothesis test. Values are derived by the assembler from the
# review text / extraction notes / cohorts table — never from journal articles.
# dose_response_shape: flat / rising / inverted / unclear.
# mtd_reached: 'yes' / 'no' / 'not stated'.
# total_dlt_in_escalation: integer count, or None (= not stated in review).
# rp2d_is_highest_dose_tested: 1 / 0.
# rp2d_justified_by_milestone_data: 'yes' / 'no' / 'not assessable'.
# retrieval_date: overrides RETRIEVAL_DATE for programs extracted later.
DERIVED_FIELDS = {
    "sotorasib": {
        "dose_response_shape": "flat",
        "dose_response_basis": "ORR 33.3% (180 mg, n=3), 25.0% (360 mg, n=16), 50.0% (720 mg, n=6), 47.1% (960 mg, n=34); steady-state Cmax 6.44/6.31/5.45/5.39 ug/mL and AUC0-24h 31.7/38.9/42.1/32.4 hr*ug/mL across a 5.3-fold dose range — no exposure or response trend. FDA: no clear dose-response trend for ORR.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": 0,
        "rp2d_is_highest_dose_tested": 1,
        "rp2d_justified_by_milestone_data": "no",
        "rp2d_justified_basis": "Decision milestone is 180 mg QD: flat steady-state exposure and ORR 33.3% already at the lowest dose, with overlapping 95% CIs across doses (0.8-90.6 at 180 mg vs 29.8-64.9 at 960 mg). Nothing in the milestone data distinguishes 960 mg from 180 mg; FDA concluded the dose was not optimized and required a 240 vs 960 mg comparison.",
    },
    "amivantamab": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "Per-dose ORR reported only for RP2D subgroups (1050 mg 34.1%; 1400 mg non-RP2D 42.9%, RP2D 47.6%); no per-dose ORR for the 140, 350, 700 or 1750 mg escalation cohorts, so no dose-response shape can be judged across the escalation range.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": 1,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no numeric per-dose repeat-dose PK), so milestone support for the RP2D cannot be assessed.",
    },
    "adagrasib": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "Per-dose ORR reported only at 400 mg BID (preliminary 67%, 4/6). No per-dose response across the QD 150-1200 mg escalation; FDA states dose response cannot be meaningfully analysed (single-patient QD cohorts).",
        "mtd_reached": "not stated",
        "total_dlt_in_escalation": 3,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no per-dose repeat-dose PK table), so milestone support for the RP2D cannot be assessed. Note: 3 DLTs is the only count stated in the review (3/18 DLT-evaluable at 600 mg BID).",
    },
    "asciminib": {
        "dose_response_shape": "rising",
        "dose_response_basis": "MMR by Week 24: 16.0% (40 mg BID, n=25), 28.6% (80 mg QD, n=14), 42.2% (200 mg BID T315I expansion, n=45); steady-state Cmax 0.793/1.781/5.642 ug/mL and AUCtau 5.262/15.112/37.547 hr*ug/mL rising with dose. Review states a positive exposure-efficacy relationship over 10-200 mg BID. Caveat: the 200 mg BID row is the T315I population, not the same population as the lower doses.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "yes",
        "rp2d_justified_basis": "Decision milestone dose IS the RP2D (40 mg BID): steady-state PK, MMR 16.0% by Week 24, and the 28-day DLT window elapsed at that cohort, supporting 40 mg BID as an effective, tolerable dose. Caveat: FDA noted a higher dose 'might achieve higher MMR rate without increasing toxicity', so the milestone data supported the dose as acceptable, not as optimal.",
    },
    "mobocertinib": {
        "dose_response_shape": "rising",
        "dose_response_basis": "ORR 19.0% at 120 mg (n=21) vs 50.0% at 160 mg (n=28); Phase 2 ORR at the same 160 mg dose was 28.1% (n=114), so the Phase 1 per-dose signal did not replicate at the same dose in the larger population.",
        "mtd_reached": "yes",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never defined; no per-dose AUC; no per-dose DLT counts), so milestone support for the RP2D cannot be assessed. Note: 180 mg was tested (one step above the MTD), so the RP2D 160 mg is not the highest dose tested.",
    },
    "trastuzumab_deruxtecan": {
        "dose_response_shape": "rising",
        "dose_response_basis": "Pooled J101+U201 ORR 63% at 5.4 mg/kg (n=51 J101), 67% at 6.4 mg/kg, 81% at 7.4 mg/kg; low-dose rows have tiny n (0.8 mg/kg n=2, 1.6 mg/kg n=1, 3.2 mg/kg n=0). Caveat: per-dose ORR exists only as a pooled J101+U201 analysis (Table 9), not as J101 Part 1 cohort data.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": 0,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window and escalation design never stated; no per-dose repeat-dose PK; no per-dose DLT counts), so milestone support for the RP2D cannot be assessed. Note: the RP2D 5.4 mg/kg sits below the most efficacious dose (7.4 mg/kg, ORR 81%) and was chosen on safety (ILD 9.4% vs 21.9% at >=6.4 mg/kg).",
    },
    "belzutifan": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No per-dose ORR in the Phase 1 portion of the review, so no dose-response shape can be judged.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window and escalation design never stated; safety criterion cannot be confirmed), so milestone support for the RP2D cannot be assessed. Note: 240 mg QD was tested, RP2D 120 mg QD chosen on exposure plateau + saturation of EPO suppression above 120 mg.",
    },
    "glofitamab": {
        "dose_response_shape": "rising",
        "dose_response_basis": "ORR 27% at <=0.3 mg rising to 65% at 16 mg and 80% at 0.5/2.5/10/30 mg; dips at 1.0 mg (13%) and 25 mg (38%). FDA: 'ORR and CRR generally increased with increases of the full dose'.",
        "mtd_reached": "yes",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 1,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no per-dose repeat-dose PK table), so milestone support for the RP2D cannot be assessed. Note: 25 mg as first dose declared to exceed the MTD (MTD value not stated).",
        "retrieval_date": "2026-11-30",
    },
    "elranatamab": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No observed per-dose ORR in the review; only pooled exposure-response modeling that higher exposure is associated with higher ORR probability.",
        "mtd_reached": "not stated",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 1,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no per-dose repeat-dose PK; PD only as free-sBCMA declines in responders), so milestone support for the RP2D cannot be assessed. Note: per-cohort n_treated is NOT_STATED for all 13 escalation cohorts.",
        "retrieval_date": "2026-11-30",
    },
    "talquetamab": {
        "dose_response_shape": "rising",
        "dose_response_basis": "Phase 1 ORR 50% at 0.135 mg/kg rising to 70.0% at 0.4 mg/kg, 72.7% at 0.8 mg/kg weekly and 75.0% at 1.2 mg/kg Q2W — a plateau at/above the RP2Ds. Denominators NOT_STATED for the 70.0%/63.6%/72.7%/75.0% Phase 1 ORRs; the 0.135 mg/kg orr_n=4 is a flagged derivation.",
        "mtd_reached": "not stated",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no per-dose repeat-dose PK table), so milestone support for the RP2D cannot be assessed. Note: exactly one DLT is stated in the whole review (Grade 3 rash, 0.8 mg/kg Q2W SC Phase 1 cohort); no total DLT count is stated, so total_dlt_in_escalation is recorded as not stated.",
        "retrieval_date": "2026-11-30",
    },
    "tarlatamab": {
        "dose_response_shape": "inverted",
        "dose_response_basis": "10 mg ORR exceeds 100 mg in both the first-in-human study (33.3% vs 19.7%) and Phase 2 (41.4% vs 33.3%).",
        "mtd_reached": "no",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (the DLT concept is absent entirely; no per-dose repeat-dose PK table), so milestone support for the RP2D cannot be assessed. Note: 100 mg Q2W and 200 mg Q3W were tested above the 10 mg RP2D.",
        "retrieval_date": "2026-11-30",
    },
    "revumenib": {
        "dose_response_shape": "flat",
        "dose_response_basis": "No significant exposure-response relationship for CR+CRh/ORR/EFS/OS; all dose levels explored were at the top of the PD concentration-response curve (gene-expression PD reported at all dose levels). Response recorded as CR/CRh in the ORR columns per the asciminib-MMR precedent; no per-dose response anywhere in the review.",
        "mtd_reached": "not stated",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review — DLT window never stated, the binding and only missing constraint (exposure and molecular PD are both present). 339 mg q12h and TID regimens were tested above the RP2Ds.",
        "retrieval_date": "2026-11-30",
    },
    "repotrectinib": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No observed per-dose ORR in the review; exposure-response modeling predicts a rise then a plateau around 160 mg BID.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": 3,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review — no per-dose repeat-dose PK and no per-dose response/PD; only nonclinical PD. Note: 3 DLTs overall, 2 located (Grade 3 dizziness at 160 mg BID and 240 mg QD); the 3rd dose/description is NOT_STATED.",
        "retrieval_date": "2026-11-30",
    },
    "pirtobrutinib": {
        "dose_response_shape": "flat",
        "dose_response_basis": "Observed grouped ORR 50.0% below 200 mg / 58.4% at 200 mg / 57.1% above 200 mg — essentially flat across the dose range; modeled-rise caveat (exposure-response modeling predicts some rise).",
        "mtd_reached": "no",
        "total_dlt_in_escalation": 0,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review — DLT window never stated (binding); no per-dose steady-state PK; PD is modeled BTK inhibition, not observed per-cohort occupancy.",
        "retrieval_date": "2026-11-30",
    },
    "selpercatinib": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No observed per-dose ORR in the review; exposure-response modeling predicts a saturable plateau at 40-160 mg BID (simulated tumor shrinkage similar at 40, 80, 160 mg BID).",
        "mtd_reached": "no",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review — no DLT window and no DLT counts anywhere; steady-state PK only at 160 mg BID; PD pooled only (calcitonin/CEA in MTC, not per dose).",
        "retrieval_date": "2026-11-30",
    },
    "pralsetinib": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No per-dose ORR in the review; exposure-response analysis found no consistent exposure-efficacy relationship.",
        "mtd_reached": "yes",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review — all three pillars fail: DLT window/counts never stated, PD results not reported, per-dose steady-state PK only at 400 mg QD. Note: 600 mg QD was tested above the 400 mg QD RP2D (= MTD).",
        "retrieval_date": "2026-11-30",
    },
    "avapritinib": {
        "dose_response_shape": "inverted",
        "dose_response_basis": "ORR 87.5% at 300 mg vs 72.7% at 400 mg (PDGFRA exon 18); caveats: n=11 at 400 mg, no CIs stated, FDA says 'no apparent difference', and no response data below 300 mg.",
        "mtd_reached": "yes",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review — safety pillar fails outright (the term 'DLT'/'dose-limiting' does not appear anywhere); exposure is met per dose but PD only via per-dose response at 300/400 mg. Note: MTD was 400 mg QD; the RP2D was reduced to 300 mg for CNS tolerability, not for efficacy.",
        "retrieval_date": "2026-11-30",
    },
    "dostarlimab": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No per-dose response data exist in the review; the only ORR (42.3%, 30/71) is at the single RTD regimen. (E-R found no significant Cavg-response relationship at the RTD, Sec 6.3.1, pp61-62 — a within-regimen analysis, not a per-dose comparison.)",
        "mtd_reached": "not stated",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no per-dose repeat-dose PK; PD only qualitative receptor occupancy), so milestone support for the RTD cannot be assessed. Note: the RTD is a two-step fixed-dose regimen, not the top escalation level; the highest Part 1 dose (10 mg/kg Q2W) exceeds the RTD on a per-interval basis.",
        "retrieval_date": "2026-11-30",
    },
    "epcoritamab": {
        "dose_response_shape": "rising",
        "dose_response_basis": "ORR by full dose (Table 12, p68): 25% at 0.12 mg, 28% at 0.76 mg, 50% at 3 mg, 33% at 6 mg, 71% at 12 mg, 50% at 24 mg, 67% at 48 mg, 100% at 60 mg (N=3). Noisy cohort-to-cohort but the overall trend is upward, with a plateau at >=48 mg per the FDA assessment (Sec 6.3.2.2, p65).",
        "mtd_reached": "no",
        "total_dlt_in_escalation": 0,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; per-dose PK only at 48 mg; PD only qualitative B-cell depletion/T-cell activation), so milestone support for the RP2D cannot be assessed. Note: 60 mg was tested above the 48 mg RP2D (ORR 100%, N=3).",
        "retrieval_date": "2026-11-30",
    },
    "zanubrutinib": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "The only per-regimen ORR comparison is between the two 320 mg/day regimens (85.7% at 160 mg BID vs 83.3% at 320 mg QD) — the same total daily dose, essentially identical response — and there is no per-dose ORR below 320 mg/day (n=5 subjects total). No dose-response shape can be judged.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 1,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window in days unstated; no per-dose repeat-dose PK below 320 mg/day; PD only at the RP2D regimens), so milestone support for the RP2D cannot be assessed. Note: both RP2D regimens total 320 mg/day, the top of the 40-320 mg/day escalation range.",
        "retrieval_date": "2026-11-30",
    },
    "zenocutuzumab": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No per-dose ORR exists in escalation; the only ORR values are at the single 750 mg Q2W regimen (NSCLC 33.3%, PDAC 41.4%). The within-regimen E-R trend (Cavg,ss vs ORR/DOR at 750 mg Q2W) is a single-dose-level analysis, confounded, and not a dose-response comparison.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": 0,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no per-dose repeat-dose PK table; PD only a cytokine panel with no dose correlation), so milestone support for the RP2D cannot be assessed. Note: the highest single dose tested was 900 mg Q3W, above the 750 mg Q2W RP2D (schedule-confounded comparison).",
        "retrieval_date": "2026-11-30",
    },
    "ripretinib": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No per-dose response data exist in the review (only the 150 mg QD GIST ORR 11.3%, 16/142, is reported); the shape of response across the 20-250 mg range cannot be judged.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": 3,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no per-dose repeat-dose PK table; no per-cohort PD results), so milestone support for the RP2D cannot be assessed. Note: the RP2D was chosen on a preclinical exposure threshold + popPK simulation, not on per-cohort response data; 3 DLTs total with per-dose attribution NOT_STATED.",
        "retrieval_date": "2026-11-30",
    },
    "pemigatinib": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No per-dose ORR exists for Study -101; the only response figure is the single-dose Phase 2 ORR (35.5% at 13.5 mg). The exposure-response model for ORR was bell-shaped but reviewer-judged 'inconclusive' (Appendix 19.4, p194), so no shape can be assigned from per-dose response data.",
        "mtd_reached": "no",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no per-dose DLT counts), so milestone support for the RP2D cannot be assessed. Note: the RP2D was chosen as the pharmacologically active dose (76% pFGFR2alpha inhibition at trough) with the MTD not reached. If the DLT-window gap were set aside, the earliest exposure+PD cohort would be 6 mg QD.",
        "retrieval_date": "2026-11-30",
    },
    "vorasidenib": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "Per-dose ORR in non-enhancing glioma is 0% (n=3), 100% (n=1), 0% (n=5), 28.6% (n=7), 16.7% (n=6) — Ns of 1-7 with no pattern; no dose-response shape can be judged. (2-HG PD data from C-001 do rise with dose — 63.5% at 10 mg vs 92.6% at 50 mg — but that is a separate study, not the C-002 escalation response.)",
        "mtd_reached": "no",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; per-dose repeat-dose PK only at 10 and 300 mg; molecular PD only from the separate perioperative study C-001), so milestone support for the RP2D cannot be assessed. Note: the RP2D was chosen as one level below the dose where DLTs occurred, with supporting 2-HG PD data from C-001 at the same dose.",
        "retrieval_date": "2026-11-30",
    },
    "inavolisib": {
        "dose_response_shape": "unclear",
        "dose_response_basis": "No per-dose ORR is reported for the escalation cohorts; all GO39374 efficacy is at 9 mg (Arms B/E/F ORRs 52.0%/40.0%/16.7% are arm/regimen differences at the same 9 mg dose, not a dose gradient). The exposure-response analysis for efficacy was flat in both GO39374 and WO41554, but that is exposure, not dose.",
        "mtd_reached": "yes",
        "total_dlt_in_escalation": None,
        "rp2d_is_highest_dose_tested": 0,
        "rp2d_justified_by_milestone_data": "not assessable",
        "rp2d_justified_basis": "Decision milestone not identifiable from the review (DLT window never stated; no per-dose DLT counts; no per-dose observed repeat-dose PK; no prespecified PD biomarker with per-dose results), so milestone support for the RP2D cannot be assessed. Note: FDA judged the 9 mg dose not adequately supported as optimized and required a randomized 9 mg vs lower-dose trial (PMR 4718-1); RP2D equals the MTD.",
        "retrieval_date": "2026-11-30",
    },
}

# Extra program-level fields, added Nov 30 2026 for the dose-decision audit.
# modality: 'small molecule' / 'biologic' / 'antibody-drug conjugate', grounded
#   in the review text (drug description / pharmacologic class / route).
# dose_lock_point: 'end of escalation' / 'after expansion/backfill' / 'not
#   stated' — whether the RP2D was locked at end of escalation or only after
#   expansion/backfill data; dose_lock_date is the stated lock date, if any.
#   Verified Nov 30: NO review in the set states a dose-lock point or date
#   (belzutifan notes explicitly record no backfill description), so all are
#   'not stated' / NULL until a review is found that states one.
# ph1_* / reg_*: paired Phase 1 vs registrational replication fields — patient
#   population, line of therapy, and response-assessment method for the Phase 1
#   dose-escalation cohort and for the registrational (expansion / Phase 2)
#   cohort as described in the review. NULL = not stated in the review.
#   Coverage Nov 30: modality + dose-lock for all 25 programs; replication
#   fields filled for the 8 programs whose notes were re-read in full at load
#   time (dostarlimab, epcoritamab, zanubrutinib, zenocutuzumab, ripretinib,
#   pemigatinib, vorasidenib, inavolisib — the last four only where the notes
#   state the value plainly). Backfilling the other 17 requires reading each
#   review's efficacy sections and is NOT done.
EXTRA_FIELDS = {
    "sotorasib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "amivantamab": {"modality": "biologic", "dose_lock_point": "not stated"},
    "adagrasib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "asciminib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "mobocertinib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "trastuzumab_deruxtecan": {"modality": "antibody-drug conjugate", "dose_lock_point": "not stated"},
    "belzutifan": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "glofitamab": {"modality": "biologic", "dose_lock_point": "not stated"},
    "elranatamab": {"modality": "biologic", "dose_lock_point": "not stated"},
    "talquetamab": {"modality": "biologic", "dose_lock_point": "not stated"},
    "tarlatamab": {"modality": "biologic", "dose_lock_point": "not stated"},
    "revumenib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "repotrectinib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "pirtobrutinib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "selpercatinib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "pralsetinib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "avapritinib": {"modality": "small molecule", "dose_lock_point": "not stated"},
    "dostarlimab": {
        "modality": "biologic",
        "dose_lock_point": "not stated",
        "ph1_population": "Recurrent or advanced solid tumors (Part 1); efficacy population dMMR endometrial cancer (Cohort A1)",
        "ph1_line": "dMMR EC cohort: progressed on or following prior platinum-containing therapy",
        "ph1_response_method": "RECIST v1.1, BICR",
        "reg_population": "dMMR recurrent/advanced endometrial cancer (same GARNET Cohort A1 — accelerated approval rested on the Phase 1/2 expansion)",
        "reg_line": "Progressed on or following prior platinum-containing therapy",
        "reg_response_method": "RECIST v1.1, BICR",
    },
    "epcoritamab": {
        "modality": "biologic",
        "dose_lock_point": "not stated",
        "ph1_population": "Relapsed/refractory B-cell non-Hodgkin lymphoma (dose escalation, N=68)",
        "ph1_line": "Not stated for the escalation part; approved indication requires two or more lines of systemic therapy",
        "ph1_response_method": "Lugano criteria, investigator-assessed (Table 12)",
        "reg_population": "Relapsed/refractory DLBCL, aNHL expansion cohort (N=157)",
        "reg_line": "After two or more lines of systemic therapy",
        "reg_response_method": "IRC-assessed",
    },
    "zanubrutinib": {
        "modality": "small molecule",
        "dose_lock_point": "not stated",
        "ph1_population": "B-cell malignancies (AU-003); efficacy population relapsed/refractory mantle cell lymphoma",
        "ph1_line": "MCL indication: at least one prior therapy",
        "reg_population": "Relapsed/refractory mantle cell lymphoma (Study BGB-3111-206, Phase 2, N=86)",
        "reg_line": "At least one prior therapy",
    },
    "zenocutuzumab": {
        "modality": "biologic",
        "dose_lock_point": "not stated",
        "ph1_population": "Advanced solid tumors, non-NRG1 fusion-positive (Part 1 escalation, N=28)",
        "reg_population": "NRG1 fusion-positive NSCLC and pancreatic adenocarcinoma, advanced/unresectable/metastatic (eNRGy)",
        "reg_line": "Disease progression on or after prior systemic therapy",
        "reg_response_method": "RECIST v1.1, BICR",
    },
    "ripretinib": {
        "modality": "small molecule",
        "dose_lock_point": "not stated",
        "ph1_population": "Advanced malignancies; expansion in KIT/PDGFRA-mutant GIST, systemic mastocytosis, malignant gliomas, other solid tumors",
        "ph1_line": "Advanced GIST after 3 or more prior kinase inhibitors, including imatinib (approved indication)",
        "ph1_response_method": "RECIST 1.1",
        "reg_population": "Advanced GIST after 3 or more prior kinase inhibitors, including imatinib (INVICTUS Phase 3, ripretinib arm N=85)",
        "reg_line": "After 3 or more prior kinase inhibitors, including imatinib",
    },
    "pemigatinib": {
        "modality": "small molecule",
        "dose_lock_point": "not stated",
        "ph1_population": "Advanced malignancies (FIGHT-101, Parts 1-3)",
        "reg_population": "Previously treated, locally advanced or metastatic cholangiocarcinoma with FGFR2 fusion/rearrangement (FIGHT-202)",
        "reg_line": "After at least one prior line of systemic therapy",
    },
    "vorasidenib": {
        "modality": "small molecule",
        "dose_lock_point": "not stated",
        "ph1_population": "Advanced solid tumors including gliomas with IDH1/IDH2 mutation (C-002; 52 glioma, 41 non-glioma)",
        "ph1_response_method": "RANO-LGG (ORR incl. minor response)",
        "reg_population": "Grade 2 astrocytoma or oligodendroglioma with susceptible IDH1 or IDH2 mutation, following surgery (INDIGO Phase 3)",
        "reg_line": "Following surgery including biopsy, sub-total resection or gross total resection",
    },
    "inavolisib": {
        "modality": "small molecule",
        "dose_lock_point": "not stated",
        "ph1_population": "PIK3CA-mutated locally advanced or metastatic solid tumors / HR+, HER2- locally advanced or metastatic breast cancer (GO39374)",
        "ph1_line": "Indication: following recurrence on or after adjuvant endocrine therapy",
        "reg_population": "PIK3CA-mutated, HR-positive, HER2-negative locally advanced or metastatic breast cancer (INAVO120, N=325)",
        "reg_line": "Following recurrence on or after adjuvant endocrine therapy",
    },
}

# (program, dose_label) -> cohort n treated, where the extraction CSV does not
# carry it in a column but the review states it (see each drug's notes file).
N_TREATED = {
    ("adagrasib", "150_QD"): 1,
    ("adagrasib", "300_QD"): 1,
    ("adagrasib", "600_QD"): 1,
    ("adagrasib", "1200_QD"): 1,
    ("adagrasib", "400_BID"): 6,
    ("asciminib", "10_BID"): 1,
    ("asciminib", "20_BID"): 13,
    ("asciminib", "40_BID"): 25,
    ("asciminib", "80_BID"): 8,
    ("asciminib", "150_BID"): 5,
    ("asciminib", "160_BID"): 3,
    ("asciminib", "200_BID"): 10,
    ("asciminib", "80_QD"): 14,
    ("asciminib", "120_QD"): 17,
    ("asciminib", "200_QD"): 11,
    ("asciminib", "200_BID_T315I_expansion"): 48,
    ("asciminib", "20_BID_T315I"): 1,
    ("asciminib", "40_BID_T315I"): 1,
    ("asciminib", "80_BID_T315I"): 4,
    ("asciminib", "150_BID_T315I"): 5,
    ("asciminib", "160_BID_T315I"): 6,
    ("asciminib", "80_QD_T315I"): 1,
    ("asciminib", "120_QD_T315I"): 3,
    ("asciminib", "200_QD_T315I"): 1,
    ("belzutifan", "20"): 6,
    ("belzutifan", "40"): 6,
    ("belzutifan", "80"): 6,
    ("belzutifan", "120"): 58,
    ("belzutifan", "160"): 6,
    ("belzutifan", "240"): 7,
    ("belzutifan", "120_BID"): 27,
    ("belzutifan", "120_Phase2"): 61,
}

# (program, dose_label) -> (dlt_count, dlt_description) overrides where the
# extraction CSV has no DLT column but the review states something citable.
DLT_OVERRIDES = {
    ("adagrasib", "600_BID"): (
        3,
        "3 of 18 DLT-evaluable patients (17%); DLT descriptions NOT_STATED in review",
    ),
}

TDXD_DLT_NOTE = (
    "No per-dose DLT counts in review; global statement: no dose-limiting toxicity "
    "observed at any dose up to 8.0 mg/kg (PDF p206); MTD not reached 0.8-8.0 mg/kg (PDF p88)"
)
SOTORASIB_DLT_NOTE = (
    "No DLT statement located in extracted review text; published Phase 1 report "
    "states no DLTs in dose escalation (see sotorasib README)"
)

CSV_FILES = {
    "sotorasib": "sotorasib-phase1-extraction.csv",
    "amivantamab": "amivantamab-phase1-extraction.csv",
    "adagrasib": "adagrasib-phase1-extraction.csv",
    "asciminib": "asciminib-phase1-extraction.csv",
    "mobocertinib": "mobocertinib-phase1-extraction.csv",
    "trastuzumab_deruxtecan": "trastuzumab-deruxtecan-phase1-extraction.csv",
    "belzutifan": "belzutifan-phase1-extraction.csv",
    "glofitamab": "glofitamab-phase1-extraction.csv",
    "elranatamab": "elranatamab-phase1-extraction.csv",
    "talquetamab": "talquetamab-phase1-extraction.csv",
    "tarlatamab": "tarlatamab-phase1-extraction.csv",
    "revumenib": "revumenib-phase1-extraction.csv",
    "repotrectinib": "repotrectinib-phase1-extraction.csv",
    "pirtobrutinib": "pirtobrutinib-phase1-extraction.csv",
    "selpercatinib": "selpercatinib-phase1-extraction.csv",
    "pralsetinib": "pralsetinib-phase1-extraction.csv",
    "avapritinib": "avapritinib-phase1-extraction.csv",
    "dostarlimab": "dostarlimab-phase1-extraction.csv",
    "epcoritamab": "epcoritamab-phase1-extraction.csv",
    "zanubrutinib": "zanubrutinib-phase1-extraction.csv",
    "zenocutuzumab": "zenocutuzumab-phase1-extraction.csv",
    "ripretinib": "ripretinib-phase1-extraction.csv",
    "pemigatinib": "pemigatinib-phase1-extraction.csv",
    "vorasidenib": "vorasidenib-phase1-extraction.csv",
    "inavolisib": "inavolisib-phase1-extraction.csv",
}


def to_num(v):
    if v is None:
        return None
    v = str(v).strip()
    if v in ("", "NOT_STATED", "NA", "N/A"):
        return None
    try:
        return float(v)
    except ValueError:
        return None


def to_int(v):
    n = to_num(v)
    return int(n) if n is not None else None


def to_text(v):
    if v is None:
        return None
    v = str(v).strip()
    return None if v in ("", "NOT_STATED", "NA", "N/A") else v


def extract_pages(source):
    """Pull PDF page references out of a source string, e.g. 'PDF p.134-135'."""
    pages = []
    for m in re.finditer(r"[Pp]DF\s+p{1,2}\.?\s*([\d,\-\u2013]+)", source or ""):
        pages.append(m.group(1).replace("\u2013", "-"))
    for m in re.finditer(r"\(\s*p{1,2}\.?\s*([\d,\-\u2013]+)\s*\)", source or ""):
        pages.append(m.group(1).replace("\u2013", "-"))
    seen, out = set(), []
    for p in pages:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return "; ".join(out) if out else None


def parse_dose(label):
    """'150_QD' -> (150.0, '150 mg QD'); '200_BID_T315I_expansion' -> (200.0, '200 mg BID (T315I expansion)')."""
    m = re.match(r"^([\d.]+)(.*)$", label)
    if not m:
        return None, label
    num = float(m.group(1))
    rest = m.group(2).strip("_")
    tokens = [t for t in rest.split("_") if t] if rest else []
    regimen_parts, notes = [], []
    for t in tokens:
        if t in ("QD", "BID", "Q3W"):
            regimen_parts.append(t)
        elif t == "RP2D":
            notes.append("RP2D")
        elif t == "nonRP2D":
            notes.append("non-RP2D")
        elif t == "Phase2":
            notes.append("Phase 2")
        elif t == "Pooled":
            notes.append("pooled")
        elif t == "T315I":
            notes.append("T315I")
        elif t == "expansion":
            notes.append("expansion")
        elif t == "expanded":
            notes.append("expanded")
        else:
            notes.append(t)
    regimen = f"{num:g} {' '.join(regimen_parts)}".strip()
    if notes:
        regimen += " (" + ", ".join(notes) + ")"
    return num, regimen


def cohort_type(label):
    if "Phase2" in label:
        return "phase2"
    if "Phase3" in label:
        return "phase3"
    if "Pooled" in label:
        return "pooled"
    if "expansion" in label:
        return "expansion"
    return "phase1_escalation"


# Labels that are expansion (Part 2 / fixed-dose confirmation / RTD) rows but
# do not carry 'Phase2'/'expansion' in the label, so the rule above misses
# them. The extraction CSVs keep the agents' labels verbatim; the override
# lives here so the CSVs stay untouched.
EXPANSION_LABELS = {
    ("dostarlimab", "500_Q3W"),
    ("dostarlimab", "1000_Q6W"),
    ("dostarlimab", "500_RTD"),
    ("zenocutuzumab", "750_Q3W"),
    ("zenocutuzumab", "400_Q1W"),
}


def load_cohorts():
    rows = []
    for program, fname in CSV_FILES.items():
        path = HERE / fname
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                label = (r.get("dose_mg") or "").strip()
                if not label:
                    continue
                dose_num, regimen = parse_dose(label)
                unit = (r.get("dose_unit") or "mg").strip()
                regimen = regimen + f" {unit}" if unit else regimen
                ctype = cohort_type(label)
                if (program, label) in EXPANSION_LABELS:
                    ctype = "expansion"
                dlt_count = to_int(r.get("dlt_n") or r.get("dlt"))
                dlt_desc = (r.get("dlt_description") or "").strip() or None
                if (program, label) in DLT_OVERRIDES:
                    dlt_count, dlt_desc = DLT_OVERRIDES[(program, label)]
                if program == "trastuzumab_deruxtecan" and dlt_desc is None:
                    dlt_desc = TDXD_DLT_NOTE
                if program == "sotorasib" and dlt_desc is None:
                    dlt_desc = SOTORASIB_DLT_NOTE
                n_treated = to_int(r.get("n_treated"))
                if n_treated is None:
                    n_treated = N_TREATED.get((program, label))
                source = (r.get("source") or "").strip()
                # Sotorasib template CSV has no pk_day / auc_interval columns;
                # values are Day 8 steady-state AUC0-24h per the sotorasib README.
                if program == "sotorasib":
                    if to_num(r.get("auc0_24h_hr_ug_ml")) is not None:
                        row_auc_interval = "0-24h"
                        row_pk_day = "Day 8 (steady state)"
                    else:
                        row_auc_interval = None
                        row_pk_day = None
                else:
                    row_auc_interval = to_text(r.get("auc_interval"))
                    row_pk_day = to_text(r.get("pk_day"))
                rows.append(
                    {
                        "program": program,
                        "dose_label": label,
                        "dose_mg": dose_num,
                        "dose_unit": unit,
                        "dose_regimen": regimen,
                        "cohort_type": ctype,
                        "n_treated": n_treated,
                        "n_pk": to_int(r.get("n_pk")),
                        "n_orr": to_int(r.get("n_orr")),
                        "cmax": to_num(r.get("cmax_ug_ml")),
                        "auc": to_num(r.get("auc0_24h_hr_ug_ml")),
                        "auc_interval": row_auc_interval,
                        "pk_day": row_pk_day,
                        "tmax": to_text(r.get("tmax_hr")),
                        "t_half": to_text(r.get("t_half_hr")),
                        "dlt_count": dlt_count,
                        "dlt_description": dlt_desc,
                        "orr_n": to_int(r.get("orr_n")),
                        "orr_pct": to_num(r.get("orr_pct")),
                        "orr_95ci": to_text(r.get("orr_95ci")),
                        "response_endpoint": {"asciminib": "MMR", "revumenib": "CR/CRh", "vorasidenib": "ORR (RANO-LGG, incl. minor response)"}.get(
                            program, "ORR"
                        ),
                        "source_table": source,
                        "source_page": extract_pages(source),
                    }
                )
    return rows


def main():
    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute(
        """CREATE TABLE programs (
        program TEXT PRIMARY KEY,
        drug TEXT, application_number TEXT, application_type TEXT,
        trial_nct_id TEXT, trial_name TEXT, phase TEXT, design TEXT,
        dlt_window_days INTEGER, rp2d TEXT, in_cohort_db INTEGER,
        decision_milestone_dose TEXT, decision_milestone_basis TEXT,
        source_pdf TEXT, fda_reference_id TEXT, review_url TEXT,
        retrieval_date TEXT)"""
    )
    cur.execute(
        """CREATE TABLE cohorts (
        cohort_id INTEGER PRIMARY KEY AUTOINCREMENT,
        program TEXT REFERENCES programs(program),
        dose_label TEXT, dose_mg REAL, dose_unit TEXT, dose_regimen TEXT,
        cohort_type TEXT, n_treated INTEGER, n_pk INTEGER, n_orr INTEGER,
        cmax REAL, auc REAL, auc_interval TEXT, pk_day TEXT,
        tmax TEXT, t_half TEXT, dlt_count INTEGER, dlt_description TEXT,
        orr_n INTEGER, orr_pct REAL, orr_95ci TEXT,
        response_endpoint TEXT, source_table TEXT, source_page TEXT)"""
    )
    cur.execute(
        """CREATE TABLE fda_assessments (
        program TEXT PRIMARY KEY REFERENCES programs(program),
        dose_optimized_fda_view TEXT, pmr_dose_study INTEGER,
        pmr_details TEXT, notes TEXT, source_table TEXT, source_page TEXT)"""
    )
    # Derived dose-decision fields (Nov 2026 expansion; see DERIVED_FIELDS).
    for coldef in (
        "dose_response_shape TEXT",
        "dose_response_basis TEXT",
        "mtd_reached TEXT",
        "total_dlt_in_escalation INTEGER",
        "rp2d_is_highest_dose_tested INTEGER",
        "rp2d_justified_by_milestone_data TEXT",
        "rp2d_justified_basis TEXT",
    ):
        cur.execute(f"ALTER TABLE programs ADD COLUMN {coldef}")
    for p in PROGRAMS:
        cur.execute(
            """INSERT INTO programs (program, drug, application_number,
            application_type, trial_nct_id, trial_name, phase, design,
            dlt_window_days, rp2d, in_cohort_db, decision_milestone_dose,
            decision_milestone_basis, source_pdf, fda_reference_id, review_url,
            retrieval_date)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                p["program"], p["drug"], p["application_number"], p["application_type"],
                p["trial_nct_id"], p["trial_name"], p["phase"], p["design"],
                p["dlt_window_days"], p["rp2d"], p["in_cohort_db"],
                p["decision_milestone_dose"], p["decision_milestone_basis"],
                p["source_pdf"], p["fda_reference_id"], p["review_url"], RETRIEVAL_DATE,
            ),
        )
    for a in ASSESSMENTS:
        cur.execute(
            "INSERT INTO fda_assessments VALUES (?,?,?,?,?,?,?)",
            (a["program"], a["dose_optimized_fda_view"], a["pmr_dose_study"],
             a["pmr_details"], a["notes"], a["source_table"], a["source_page"]),
        )
    for program, d in DERIVED_FIELDS.items():
        cur.execute(
            """UPDATE programs SET dose_response_shape=?, dose_response_basis=?,
            mtd_reached=?, total_dlt_in_escalation=?,
            rp2d_is_highest_dose_tested=?, rp2d_justified_by_milestone_data=?,
            rp2d_justified_basis=?, retrieval_date=COALESCE(?, retrieval_date)
            WHERE program=?""",
            (
                d["dose_response_shape"], d["dose_response_basis"],
                d["mtd_reached"], d["total_dlt_in_escalation"],
                d["rp2d_is_highest_dose_tested"],
                d["rp2d_justified_by_milestone_data"], d["rp2d_justified_basis"],
                d.get("retrieval_date"), program,
            ),
        )
    # Extra fields: modality / dose-lock / Phase 1 vs registrational pairing.
    for coldef in (
        "modality TEXT",
        "dose_lock_point TEXT",
        "dose_lock_date TEXT",
        "ph1_population TEXT",
        "ph1_line TEXT",
        "ph1_response_method TEXT",
        "reg_population TEXT",
        "reg_line TEXT",
        "reg_response_method TEXT",
    ):
        cur.execute(f"ALTER TABLE programs ADD COLUMN {coldef}")
    for program, d in EXTRA_FIELDS.items():
        cur.execute(
            """UPDATE programs SET modality=?, dose_lock_point=?,
            dose_lock_date=?, ph1_population=?, ph1_line=?,
            ph1_response_method=?, reg_population=?, reg_line=?,
            reg_response_method=? WHERE program=?""",
            (
                d.get("modality"), d.get("dose_lock_point"), d.get("dose_lock_date"),
                d.get("ph1_population"), d.get("ph1_line"), d.get("ph1_response_method"),
                d.get("reg_population"), d.get("reg_line"), d.get("reg_response_method"),
                program,
            ),
        )
    cohorts = load_cohorts()
    for c in cohorts:
        cur.execute(
            """INSERT INTO cohorts (program, dose_label, dose_mg, dose_unit,
            dose_regimen, cohort_type, n_treated, n_pk, n_orr, cmax, auc,
            auc_interval, pk_day, tmax, t_half, dlt_count, dlt_description,
            orr_n, orr_pct, orr_95ci, response_endpoint, source_table, source_page)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            (
                c["program"], c["dose_label"], c["dose_mg"], c["dose_unit"],
                c["dose_regimen"], c["cohort_type"], c["n_treated"], c["n_pk"],
                c["n_orr"], c["cmax"], c["auc"], c["auc_interval"], c["pk_day"],
                c["tmax"], c["t_half"], c["dlt_count"], c["dlt_description"],
                c["orr_n"], c["orr_pct"], c["orr_95ci"], c["response_endpoint"],
                c["source_table"], c["source_page"],
            ),
        )
    con.commit()
    print("programs:", cur.execute("SELECT COUNT(*) FROM programs").fetchone()[0])
    print("cohorts:", cur.execute("SELECT COUNT(*) FROM cohorts").fetchone()[0])
    print("assessments:", cur.execute("SELECT COUNT(*) FROM fda_assessments").fetchone()[0])
    print("integrity:", cur.execute("PRAGMA integrity_check").fetchone()[0])
    print("cohorts per program:")
    for row in cur.execute("SELECT program, COUNT(*) FROM cohorts GROUP BY program ORDER BY program"):
        print(" ", row[0], row[1])
    print("milestones:")
    for row in cur.execute("SELECT program, decision_milestone_dose FROM programs ORDER BY program"):
        print(" ", row[0], "->", row[1])
    EXPORT_DIR.mkdir(exist_ok=True)
    for table in ("programs", "cohorts", "fda_assessments"):
        rows = cur.execute(f"SELECT * FROM {table}").fetchall()
        cols = [d[0] for d in cur.description]
        with open(EXPORT_DIR / f"{table}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(cols)
            w.writerows(rows)
        print(f"exported {table}.csv ({len(rows)} rows)")
    con.close()


if __name__ == "__main__":
    main()
