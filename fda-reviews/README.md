# FDA approval-review case studies — Phase 1 dose-escalation data

Phase 1 dose-escalation data extracted from FDA multidisciplinary reviews
(Drugs@FDA, accessdata.fda.gov), as real per-cohort data for the
dose-decision audit paper ("Was the dose justified?"). Sotorasib was
extracted first as the template; six further programs were added in the same
pattern (Nov 2026), then the set was expanded to 25 programs (Nov 30 2026)
to test the hypothesis that the RP2D carried into registrational trials is
frequently not justified by the per-cohort Phase 1 evidence at the decision
milestone. Venetoclax was attempted and failed (see below). No program in
the expansion failed: all 18 new reviews contained a multidisciplinary
review with usable per-cohort data.

Retrieval dates: original 7 on **2026-11-29**; expansion 18 on
**2026-11-30**. All files are public FDA PDFs; no account, no payment, no
paywall bypass.

## Contents

| File | What it is |
|---|---|
| `fda_case_studies.sqlite` | Programs (25), cohorts (263), FDA assessments (25). `PRAGMA integrity_check` = ok. |
| `csv_exports/programs.csv`, `cohorts.csv`, `fda_assessments.csv` | CSV exports of each table. |
| `build_db.py` | Loader that builds the database from the per-drug extraction CSVs. Re-run: `python3 build_db.py`. |
| `<drug>-<application>-multidiscipline-review.pdf` | The FDA review PDF (25 drugs). |
| `<drug>-review.txt` | `pdftotext -layout` output of the PDF (form-feed separates PDF pages). Some reviews have image-only pages; where values were recovered visually/OCR, the notes file says so. |
| `<drug>-phase1-extraction.csv` | Per-dose extraction, sotorasib template columns + extras (see Schema). |
| `<drug>-extraction-notes.md` | Full provenance: source table/section + PDF page for every value, per-field gaps. |
| `sotorasib-NDA214665-multidiscipline-review.pdf` / `sotorasib-review.txt` | Sotorasib review (269 pp) and text (naming predates the `<drug>-<application>-` convention). |

## Sources (per drug)

| Drug | Application | Trial (NCT) | FDA Reference ID | Review URL |
|---|---|---|---|---|
| Sotorasib (Lumakras) | NDA 214665 | CodeBreaK 100, NCT03600883 | 4803204 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/214665Orig1s000MultidisciplineR.pdf |
| Amivantamab (Rybrevant) | BLA 761210 | CHRYSALIS, NCT02609776 | 4799000 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/761210Orig1s000MultidisciplineR.pdf |
| Adagrasib (Krazati) | NDA 216340 | KRYSTAL-1, NCT03785249 | 5092534 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/216340Orig1s000MultidisciplineR.pdf |
| Asciminib (Scemblix) | NDA 215358 | CABL001X2101, NCT02081378 | not stated in extracted text | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/215358Orig1s000,Orig2s000MultidisciplineR.pdf |
| Mobocertinib (Exkivity) | NDA 215310 | AP32788-15-101, NCT02716116 | 4857343 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/215310Orig1s000MultidisciplineR.pdf |
| Trastuzumab deruxtecan (Enhertu) | BLA 761139 | DS8201-A-J101, NCT02564900 | 4537638 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2019/761139Orig1s000MultidisciplineR.pdf |
| Belzutifan (Welireg) | NDA 215383 | MK-6482-001, NCT02974738 | 4840621 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/215383Orig1s000MultidisciplineR.pdf |
| Repotrectinib (Augtyro) | NDA 218213 | TRIDENT-1, NCT03093116 | 5277412 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/218213Orig1s000MultidisciplineR.pdf |
| Pirtobrutinib (Jaypirca) | NDA 216059 | BRUIN, NCT03740529 | 5116352 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/216059Orig1s000MultidisciplineR.pdf |
| Selpercatinib (Retevmo) | NDA 213246 | LIBRETTO-001, NCT03157128 | 4604998 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/213246Orig1s000MultidisciplineR.pdf |
| Pralsetinib (Gavreto) | NDA 213721 | ARROW, NCT03037385 | 4667100 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/213721Orig1s000MultidisciplineR.pdf |
| Avapritinib (Ayvakit) | NDA 212608 | NAVIGATOR, NCT02508532 | 4543562 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/212608Orig1s000MultidisciplineR.pdf |
| Ripretinib (Qinlock) | NDA 213973 | DCC-2618-01-001, NCT02571036 | 4609640 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/213973Orig1s000MultidisciplineR.pdf |
| Pemigatinib (Pemazyre) | NDA 213736 | FIGHT-101, NCT02393248 | 4594191 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2020/213736Orig1s000MultidisciplineR.pdf |
| Vorasidenib (Voranigo) | NDA 218784 | AG881-C-002, NCT02481154 | 5425021 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/218784Orig1s000MultidisciplineR.pdf |
| Inavolisib (Itovebi) | NDA 219249 | GO39374, NCT03006172 | 5460147 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/219249Orig1s000MultidisciplineR.pdf |
| Glofitamab (Columvi) | BLA 761309 | NP30179, NCT03075696 | 5192035 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/761309Orig1s000MultidisciplineR.pdf |
| Elranatamab (Elrexfio) | BLA 761345 | C1071001, NCT03269136 | 5226136 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/761345Orig1s000MultidisciplineR.pdf |
| Talquetamab (Talvey) | BLA 761342 | MonumenTAL-1, NCT03399799 | 5222858 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/761342Orig1s000MultidisciplineR.pdf |
| Tarlatamab (Imdelltra) | BLA 761344 | DeLLphi-300, NCT03319940 | 5382024 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/761344Orig1s000MultidisciplineR.pdf |
| Revumenib (Revuforj) | NDA 218944 | AUGMENT-101, NCT04065399 | 5478470 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/218944Orig1s000MultidisciplineR.pdf |
| Dostarlimab (Jemperli) | BLA 761174 | GARNET, NCT02715284 | 4783598 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2021/761174Orig1s000MultidisciplineR.pdf |
| Epcoritamab (Epkinly) | BLA 761324 | EPCORE NHL-1, NCT03625037 | 5176690 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/761324Orig1s000MultidisciplineR.pdf |
| Zanubrutinib (Brukinsa) | NDA 213217 | BGB-3111-AU-003, NCT02343120 | 4519846 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2019/213217Orig1s000MultidisciplineR.pdf |
| Zenocutuzumab (Bizengri) | BLA 761352 | eNRGy, NCT02912949 | 5489197 | https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/761352Orig1s000MultidisciplineR.pdf |

Corrections to the original task brief, verified against the reviews:
- Adagrasib's NDA is **216340**, not 215492 as briefed. The review itself
  (and the REMS review and approval letter) confirm 216340.
- Adagrasib escalation was **QD 150–1200 mg, then BID 400/600 mg**; the
  briefed "150–800 mg BID" is unsupported — "800 mg" never occurs in the review.
- Asciminib's multidisciplinary review carries **no Reference ID string** in
  its extracted text (the electronic-signature stamp was not captured); the
  number is recorded as not stated rather than borrowed from another document.
- Pemigatinib: the review does **not** print an NCT number for Study -101
  (FIGHT-101); **NCT02393248 comes from the task brief** and is used only
  for the cohort-DB identity check, as with pirtobrutinib (whose NCT
  NCT03740529 is likewise not stated in its review). Both trials are
  present in the cohort DB.
- Ripretinib and inavolisib review URLs were verified live (HTTP 200,
  byte-identical md5 to the downloaded PDFs) after search returned only
  the approval letters; vorasidenib and pemigatinib URLs are verbatim
  search results. Zenocutuzumab's URL was likewise verified live (HTTP 200)
  after search returned only a mirror of the same file.
- Elranatamab's Reference ID is **5226136** (review body); the correction
  memo on pp1–3 carries 5226341.

## Schema

`programs`: program, drug, application_number, application_type, trial_nct_id,
trial_name, phase, design (NULL = not stated in review), dlt_window_days
(NULL = not stated in review; repotrectinib's 28 days is DERIVED from
"first cycle DLTs" + 28-day cycles, not stated — see its notes), rp2d,
in_cohort_db (1/0 = trial NCT present in `proceed_kill_cohort.sqlite`),
decision_milestone_dose, decision_milestone_basis, source_pdf,
fda_reference_id, review_url, retrieval_date, plus the derived fields below
and the extra fields in "New fields (Nov 30)".

`cohorts`: program, dose_label (as in the extraction CSV, e.g. `150_QD`,
`1050_RP2D`, `5.4_Phase2`), dose_mg (leading numeric value), dose_unit
(mg or mg/kg), dose_regimen, cohort_type (phase1_escalation / phase2 /
phase3 / expansion / pooled), n_treated, n_pk, n_orr, cmax (µg/mL), auc,
auc_interval, pk_day, tmax, t_half, dlt_count, dlt_description, orr_n,
orr_pct, orr_95ci, response_endpoint (ORR, except asciminib where it is
MMR, revumenib where it is CR/CRh, and vorasidenib where it is ORR
(RANO-LGG, incl. minor response)), source_table (full source string from
the extraction CSV), source_page (PDF pages parsed from it).

`fda_assessments`: program, dose_optimized_fda_view, pmr_dose_study (1/0),
pmr_details, notes, source_table, source_page.

Rules applied in the loader (`build_db.py`): values recorded as NOT_STATED
in the extraction CSVs become NULL; `NA` likewise. Two orr_n values in
mobocertinib (120 mg: 4; 160 mg: 14) and two in amivantamab (1400 mg
non-RP2D: 11; 1400 mg RP2D: 10; expanded Phase 2: 45) are arithmetic
derivations (% × N), flagged as derived in their source strings. The
sotorasib template CSV has no `pk_day`/`auc_interval` columns; the loader
fills them as Day 8 (steady state) / 0-24h, per the sotorasib extraction.
T-DXd `auc` is AUC0-21d (see `auc_interval`); asciminib `auc` is AUCtau
(0-12h or 0-24h); do not compare AUCs across programs without the interval.
Labels that are expansion rows but carry no 'Phase2'/'expansion' token
(dostarlimab 500_Q3W, 1000_Q6W, 500_RTD; zenocutuzumab 750_Q3W, 400_Q1W)
are mapped to cohort_type `expansion` by an explicit override in
`build_db.py` (`EXPANSION_LABELS`); the CSVs keep the agents' labels
verbatim. Vorasidenib's two C-001 rows (10_QD_C001, 50_QD_C001) are a
separate perioperative Phase 1 study, not C-002 escalation cohorts; they
load as `phase1_escalation` and are flagged here and in the notes.

### Derived dose-decision fields (one entry per program, `DERIVED_FIELDS`)

- `dose_response_shape`: flat / rising / inverted / unclear, with the
  per-dose numbers in `dose_response_basis`.
- `mtd_reached`: yes / no / not stated.
- `total_dlt_in_escalation`: count, or NULL (= not stated in review).
- `rp2d_is_highest_dose_tested`: 1 / 0.
- `rp2d_justified_by_milestone_data`: yes / no / not assessable, with a
  one-line basis in `rp2d_justified_basis`. Missing evidence counts as
  not assessable, never as not justified.

### New fields (Nov 30) — modality, dose-lock, Phase 1 vs registrational pairing (`EXTRA_FIELDS`)

- `modality`: small molecule / biologic / antibody-drug conjugate,
  grounded in the review text (drug description / pharmacologic class /
  route). Filled for all 25 programs: 16 small molecule, 8 biologic,
  1 antibody-drug conjugate (trastuzumab deruxtecan).
- `dose_lock_point`: whether the RP2D was locked at end of escalation or
  after expansion/backfill; `dose_lock_date` is the stated lock date, if
  any. **Filled as "not stated" for all 25 programs, date NULL for all
  25** — no review in the set states a dose-lock point or date
  (belzutifan's notes explicitly record that no backfill description
  exists). This is a finding, not a gap in extraction.
- `ph1_population`, `ph1_line`, `ph1_response_method`: patient
  population, line of therapy, and response-assessment method for the
  Phase 1 dose-escalation cohort.
- `reg_population`, `reg_line`, `reg_response_method`: the same three
  fields for the registrational (expansion / Phase 2 / Phase 3) cohort as
  described in the review.
- Coverage: replication fields are filled for 8 programs (dostarlimab,
  epcoritamab, zanubrutinib, zenocutuzumab, ripretinib, pemigatinib,
  vorasidenib, inavolisib — the last four only where the notes state the
  value plainly); NULL for the other 17. Backfilling the other 17
  requires reading each review's efficacy sections and was not done in
  this pass.

## What was extracted — per drug

### Original 7

- **Sotorasib** (5 rows): the only complete per-dose table in the set — all
  four escalation doses (180/360/720/960 mg) with steady-state Cmax and
  AUC0-24h and per-dose ORR. BLRM/TPI design, 21-day DLT window, RP2D
  960 mg QD. FDA: dose **not optimized**; PMR dose-comparison study
  (240 vs 960 mg). Flat exposure-response is the headline: Cmax 6.44 → 5.39
  µg/mL and AUC 31.7 → 32.4 hr·µg/mL across a 5.3-fold dose range.
- **Amivantamab** (10 rows): doses 140–1750 mg; 3+3 design; RP2D 1050 mg
  (<80 kg) / 1400 mg (≥80 kg). Exactly one DLT overall (Grade 3 myalgia,
  1050 mg cohort, post-DLT window). No numeric per-dose Cmax/AUC (PK only
  qualitative; appendix PK tables image-only in pdftotext). Per-dose ORR
  only for the RP2D subgroups (1050 mg 34.1%; 1400 mg non-RP2D 42.3%,
  RP2D 47.6%). FDA concurred with RP2D; no dose-comparison PMR.
- **Adagrasib** (7 rows): accelerated-titration → mTPI design; RP2D 600 mg
  BID; 3/18 DLT-evaluable at 600 mg BID (descriptions not stated). No
  per-dose PK table; only pooled steady-state Cmax 2.5 µg/mL. Per-dose ORR
  only at 400 mg BID (preliminary 67%, 4/6). FDA: 600 mg BID **not
  determined optimal**; PMR 2 is a randomized dose-comparison study.
- **Asciminib** (19 rows): adaptive BLRM/EWOC; 28-day DLT window; RP2D
  40 mg BID (non-T315I) / 200 mg BID (T315I). Steady-state PK and MMR by
  Week 24 for the three recommended regimens only (40 mg BID MMR 16.0%;
  80 mg QD 28.6%; 200 mg BID T315I 42.2%). No per-dose DLT counts anywhere.
  FDA: doses acceptable but a higher dose "might achieve higher MMR rate
  without increasing toxicity"; no dose-comparison PMR. Efficacy endpoint is
  MMR (BCR-ABL1 ≤0.1%), not ORR — recorded in `response_endpoint`.
- **Mobocertinib** (12 rows): 3+3 design; RP2D = MTD = 160 mg QD.
  Steady-state Cmax only at 120 mg (0.0527 µg/mL) and 160 mg
  (0.0704 µg/mL); no per-dose AUC. ORR 19% at 120 mg vs 50% at 160 mg
  (no CIs). No per-dose DLT counts; DLT window never defined. FDA: dose
  "adequately justified"; no dose-comparison PMR. (Approval later withdrawn
  after the confirmatory trial failed — context, not from the review.)
- **Trastuzumab deruxtecan** (9 rows): doses 0.8–8.0 mg/kg; MTD not
  reached; global statement "no DLT observed up to 8.0 mg/kg" but no
  per-dose DLT counts; escalation design and DLT window never stated.
  PopPK steady-state PK only at 5.4 mg/kg (Cmax 122 µg/mL, AUC0-21d
  735 µg·h/mL). Per-dose ORR exists only as a pooled J101+U201 analysis
  (Table 9): 5.4 mg/kg 63%, 6.4 mg/kg 67%, 7.4 mg/kg 81% — a real
  dose-response signal, unlike sotorasib. RP2D 5.4 mg/kg chosen over 6.4
  on safety (drug-related ILD 9.4% vs 21.9%). FDA: "unclear whether lower
  doses may maintain efficacy while reducing the risks"; no
  dose-comparison PMR.
- **Belzutifan** (8 rows): doses 20–240 mg QD + 120 mg BID; MTD not
  reached; RP2D 120 mg QD (exposure plateau + saturation of EPO
  suppression above 120 mg). Real cohort sizes (n=6 per dose 20–160 mg,
  n=7 at 240 mg) but **no per-dose Cmax/AUC table, no per-dose ORR, no
  per-dose DLT reporting** — fails for the paper's core purpose. PK only at
  120 mg (Cmax 1.7 µg/mL, AUC0-tau 18.1 µg·hr/mL). FDA: "acceptable
  balance of safety and efficacy"; no dose-comparison PMR.

### Expansion — batch A (Nov 30)

- **Repotrectinib** (12 rows): 3+3; RP2D 160 mg QD/BID. No observed
  per-dose ORR; E-R modelling predicts a rise then a plateau around
  160 mg BID. 3 DLTs overall (2 located: Grade 3 dizziness at 160 mg BID
  and 240 mg QD). MTD not reached. FDA: 160 mg QD/BID "the optimal dose"
  — caveat: >90% of data from a single dose level. No dose-comparison PMR.
- **Pirtobrutinib** (8 rows): 3+3; RP2D 200 mg QD. Grouped ORR 50.0%
  below 200 mg / 58.4% at 200 mg / 57.1% above 200 mg — essentially flat.
  0 DLTs. MTD not reached. FDA: **NOT determined optimal** — E-R analyses
  "had significant limitations" since 89% of non-blastoid MCL patients
  started at 200 mg. No dose-comparison PMR. (NCT from the task brief, not
  the review.)
- **Selpercatinib** (11 rows): 3+3 (changed from rolling six); RP2D 160 mg
  BID. No observed per-dose ORR; E-R modelling predicts a saturable
  plateau at 40–160 mg BID (simulated tumour shrinkage similar at 40, 80,
  160 mg BID) — 160 mg BID is ~5× the 30 mg BID giving 50% of max tumour
  decay rate. MTD not reached. FDA agreed with the dose. No
  dose-comparison PMR.
- **Pralsetinib** (11 rows): BOIN; RP2D = MTD = 400 mg QD. No per-dose ORR;
  no consistent exposure-efficacy relationship. Only 400 mg QD gives high
  probability (39.8%) of Ctrough above the predicted brain IC90 for RET
  inhibition. FDA agreed. No dose-comparison PMR.
- **Avapritinib** (8 rows): 3+3; MTD 400 mg QD; RP2D reduced to 300 mg QD
  on 13 June 2017 for CNS tolerability, not efficacy. ORR 87.5% at 300 mg
  vs 72.7% at 400 mg (PDGFRA exon 18) — inverted; Grade 3+ AEs 67% vs 82%.
  Per-dose PK table (Table 61, p152) is image-only and was read visually.
  The word "DLT" occurs zero times in the review. FDA: 300 mg "effective
  and shows to have a manageable safety profile"; no dose-comparison PMR.

### Expansion — batch B (Nov 30)

- **Ripretinib** (10 rows): design not stated; RP2D 150 mg QD. No per-dose
  response except the 150 mg QD GIST ORR 11.3% (16/142, RECIST 1.1). 3 DLTs
  total (Grade 3 lipase ×2, Grade 4 CPK ×1), per-dose attribution not
  stated. MTD not reached (max administered dose 200 mg BID). RP2D chosen
  on a preclinical exposure threshold + popPK simulation (>90% of patients
  above target at 150 mg vs 88% at 100 mg), not on per-cohort response.
  FDA concurred. No dose-comparison PMR. In the cohort DB (NCT02571036).
- **Pemigatinib** (5 rows): design not stated; RP2D 13.5 mg QD 14 days on /
  7 days off. Only the four levels with reported steady-state PK (6, 9,
  13.5, 20 mg) appear as rows — the review does not list the individual
  escalation levels (range 1–20 mg only). PK in the review is in nM; CSV
  values are µg/mL converted with MW 487.5 g/mol stated in the review
  (p14), flagged as converted in each source string. No per-dose ORR in -101 (only the
  Phase 2 ORR 35.5% at 13.5 mg). MTD not reached; "no DLTs at 20 mg" is
  the only DLT statement. RP2D is the pharmacologically active dose (76%
  ex vivo pFGFR2α inhibition at trough), protocol-defined as MTD-or-active,
  whichever was lowest. FDA accepted the dose; E-R model called 13.5 mg
  "optimal" but ORR-vs-exposure "inconclusive" and bell-shaped. No
  dose-comparison PMR. In the cohort DB (NCT02393248, from the brief).
- **Vorasidenib** (9 rows): BLRM/EWOC; RP2D 50 mg QD (F1) — one level
  below 100 mg QD where transaminase DLTs occurred; label dose 40 mg QD
  (F2) by PK comparability. Per-dose ORR in non-enhancing glioma (RANO-LGG,
  incl. minor response) is 0/100/0/28.6/16.7% at 10/25/50/100/200 mg
  (Ns 1–7) — no pattern. 2-HG suppression (63.5% at 10 mg vs 92.6% at
  50 mg) comes from the separate perioperative study C-001, whose two rows
  are in the CSV. MTD not established. FDA accepted 40 mg QD but E-R "not
  fully characterized" and "inconclusive", flat at 40 mg QD. No
  dose-comparison PMR. In the cohort DB (NCT02481154).
- **Inavolisib** (8 rows): design not stated; RP2D = MTD = 9 mg QD. No
  per-dose ORR in escalation (all GO39374 efficacy at 9 mg: Arms B/E/F
  ORRs 52.0/40.0/16.7% are regimen differences at the same dose). The word
  "DLT" appears once in the review (a glossary footnote); 12 mg
  monotherapy had "intolerable toxicity". Much of the review is image-only
  in pdftotext output; 27 pages were OCR'd (RapidOCR) and the OCR text is
  saved as supplementary `inavolisib-review-ocr.txt`, with every OCR-sourced
  value flagged "(OCR)" in the notes. FDA: 9 mg **may not be
  optimized** — "FDA does not agree that the proposed dosage is
  optimized" — and required **PMR 4718-1, a randomized 9 mg vs lower-dose
  trial** (completion 10/2028). Only 20 patients in the whole programme
  received <9 mg. In the cohort DB (NCT03006172).

### Expansion — batch C (Nov 30)

- **Glofitamab** (20 rows): RP2D 30 mg (2.5/10/30 mg step-up Q3W, after
  obinutuzumab 1000 mg; 25 mg as first dose declared to exceed the MTD,
  MTD value not stated). ORR
  generally rising with full dose (27% at ≤0.3 mg to 65% at 16 mg, 80% at
  0.5/2.5/10/30 mg; dips at 1.0 mg 13% and 25 mg 38%). MTD reached
  (value not stated). RP2D is the highest dose tested. FDA agreed the RP2D
  is acceptable. No dose-comparison PMR.
- **Elranatamab** (17 rows): RP2D 76 mg (12/32 mg step-up). No observed
  per-dose ORR; only pooled E-R modelling (higher exposure → higher ORR
  probability). MTD not stated; per-cohort n_treated NOT_STATED for all 13
  escalation cohorts. RP2D is the highest dose tested. FDA: 12/32 mg
  step-up "appears to be reasonable"; a Type C dose-optimization meeting
  was held 2022-04-05. No dose-comparison PMR.
- **Talquetamab** (10 rows): RP2Ds 0.4 mg/kg weekly and 0.8 mg/kg Q2W.
  Phase 1 ORR rising 50% at 0.135 mg/kg to 70.0% at 0.4 mg/kg, 72.7% at
  0.8 mg/kg weekly, 75.0% at 1.2 mg/kg Q2W — a plateau at/above the RP2Ds.
  Exactly one DLT stated in the whole review (Grade 3 rash, 0.8 mg/kg Q2W
  SC). MTD not stated. FDA agreed; E-R supports the RP2Ds. No
  dose-comparison PMR.
- **Tarlatamab** (8 rows): RP2D 1/10 mg. Inverted: 10 mg ORR exceeds
  100 mg in both the first-in-human study (33.3% vs 19.7%) and Phase 2
  (41.4% vs 33.3%). 100 mg Q2W and 200 mg Q3W tested above the 10 mg RP2D.
  MTD not reached. FDA agreed E-R plus clinical findings support 1/10 mg.
  No dose-comparison PMR.
- **Revumenib** (16 rows): RP2Ds 163 mg q12h with a strong CYP3A4
  inhibitor / 276 mg q12h without. Flat: no
  significant E-R relationship for CR+CRh/ORR/EFS/OS; all dose levels at
  the top of the PD concentration-response curve (gene-expression PD at all
  dose levels). Response recorded as CR/CRh in the ORR columns. MTD not
  stated. 339 mg q12h and TID regimens tested above the RP2Ds. FDA agreed.
  No dose-comparison PMR.

### Expansion — batch D (Nov 30)

- **Dostarlimab** (6 rows): design not stated; RTD (not RP2D) 500 mg Q3W
  ×4 then 1,000 mg Q6W. No per-dose cohort sizes, PK, ORR or DLT reporting
  at all for Part 1 (N=21 total across 1/3/10 mg/kg). Only ORR is at the
  RTD (42.3%, 30/71, RECIST v1.1 BICR, dMMR EC). FDA agreed with the RTD
  but called the E-R analyses "limited and inconclusive... not fully
  characterized"; the study "was not designed to assess efficacy or safety
  at different dose levels". No dose-comparison PMR (sole PMR 3909-1 is a
  confirmatory efficacy trial). Not in the cohort DB.
- **Epcoritamab** (18 rows): accelerated titration → standard titration
  (mBOIN per Amendment 5); RP2D 0.16/0.8/48 mg step-up. All 17 step-up
  cohorts with N and schedules (Tables 11/12/22 are image-only pages,
  recovered visually + OCR). 0 DLTs in the dose-determining set (n=29);
  MTD not identified. ORR rising by full dose (25% at 0.12 mg → 71% at
  12 mg → 67% at 48 mg → 100% at 60 mg, N=3), plateau ≥48 mg per FDA.
  60 mg tested above the 48 mg RP2D. PK only at 48 mg. FDA agreed the
  regimen is acceptable. No adult dose-comparison PMR. Not in the cohort DB.
- **Zanubrutinib** (3 rows): 3+3; RP2D 160 mg BID or 320 mg QD (320
  mg/day either way). Individual dose levels below 320 mg/day are never
  enumerated (only n=5 subjects below 320 mg/day), so no rows exist for
  them. Steady-state PK and ORR only at the two 320 mg/day regimens
  (85.7% vs 83.3% — the same total daily dose). MTD not reached. RP2D is
  the highest dose tested. FDA agreed ("high ORR and durable responses").
  No dose-comparison PMR. Not in the cohort DB (trial started 2014).
- **Zenocutuzumab** (13 rows): design not stated; RP2D 750 mg Q2W. Cleanest
  per-cohort DLT table in the set (0 DLTs in every cohort, 0/28, Table 55)
  but no per-dose PK and no per-dose ORR in escalation. MTD not reached up
  to 900 mg Q3W; dose "not selected based on an MTD approach". ORR only at
  750 mg Q2W (NSCLC 33.3%, PDAC 41.4%, RECIST v1.1 BICR). FDA generally
  agreed, but nonclinical RO data "do not significantly contribute to
  distinguishing between the clinically tested doses for optimization". No
  dose-comparison PMR. Not in the cohort DB.

### Failed extraction

- **Venetoclax (Venclexta, NDA 208573) — failed.** No multidisciplinary
  review exists for the original 2016 NDA (pre-multidiscipline format —
  separate Summary, Cross-Discipline Team Leader, Pharmacology and
  Proprietary Name reviews only), and a targeted search did not locate a
  standalone FDA clinical pharmacology review PDF. The Phase 1 data are
  published (Roberts et al., NEJM 2016, trial M12-175, NCT01328626), but
  that is outside the FDA-review scope of this task and was not substituted.

## The decision milestone (functional definition)

The paper's milestone is no longer "first MAD cohort" by label. It is
defined functionally: **completion of the earliest protocol-defined
repeat-dose cohort that provides sufficient exposure, pharmacodynamic, and
safety observation to assess whether the drug has a scientifically credible
path toward its intended pharmacological effect.** "Sufficient" per pillar:
exposure = repeat-dose PK adequate to characterise exposure (Cmax/AUC at
or near steady state, or after ≥3 half-lives of repeat dosing) reported;
pharmacodynamics = a prespecified PD/biomarker assessment with results
reported; safety = the protocol's DLT observation window elapsed. The
milestone is the earliest cohort where all three are present.
`programs.decision_milestone_dose` holds that dose/regimen, with the basis
in `decision_milestone_basis`, or NULL with the reason it is not
identifiable from the review.

### Worked example — sotorasib, 180 mg QD

The lowest escalation cohort already qualifies. Exposure: Day 8
steady-state Cmax 6.44 µg/mL and AUC0-24h 31.7 hr·µg/mL reported.
PD/activity: per-dose ORR reported (1/3, 33.3%) as early pharmacological
activity. Safety: the 21-day DLT evaluation period had elapsed (escalation
proceeded to 360 mg; no DLTs in escalation). **Caveat, recorded in the
basis note:** no molecular target-engagement measure (KRAS G12C occupancy
/ pERK) is reported per cohort in the review — all ERK/occupancy data are
nonclinical — so the PD criterion is met here via the prespecified
per-dose response endpoint, not a molecular PD biomarker. If the paper's
definition is tightened to require a molecular PD measure, sotorasib would
not qualify either and the identifiable count would be 1/25 (asciminib only).

### Milestone results (2 of 25 identifiable)

| Program | decision_milestone_dose | Basis in one line |
|---|---|---|
| Sotorasib | 180 mg QD | Day 8 steady-state PK + per-dose ORR + 21-day DLT window elapsed (PD via ORR; see caveat above) |
| Asciminib | 40 mg BID | Steady-state PK + MMR by Week 24 (BCR-ABL1) + 28-day DLT window elapsed. Caveat: the PD readout is at Week 24, so the earliest decision point is ~24 weeks, not DLT-window completion |
| All other 23 | not identifiable | DLT window never stated — the binding constraint in every case (see per-program basis notes; pemigatinib is the closest miss: exposure + PD both present, safety pillar fails) |

The binding constraint is the **DLT window**: it is stated in only 2 of 25
reviews (sotorasib 21 days, asciminib 28 days). A third (repotrectinib)
has a 28-day window that is DERIVED ("first cycle DLTs" + 28-day cycles),
not stated, and its milestone is still not identifiable (no per-dose
repeat-dose PK, no per-dose response/PD). Per-dose repeat-dose PK is the
second constraint — full per-dose tables exist only for sotorasib.

## Dose-response shape table (all 25 programs)

| Program | Shape | Per-dose numbers (basis) |
|---|---|---|
| Sotorasib | flat | ORR 33.3/25.0/50.0/47.1% at 180/360/720/960 mg; Cmax 6.44/6.31/5.45/5.39 µg/mL, AUC 31.7/38.9/42.1/32.4 hr·µg/mL |
| Amivantamab | unclear | Per-dose ORR only for RP2D subgroups; no ORR for 140/350/700/1750 mg cohorts |
| Adagrasib | unclear | Per-dose ORR only at 400 mg BID (67%, 4/6); FDA: dose response cannot be meaningfully analysed |
| Asciminib | rising | MMR 16.0% (40 mg BID) / 28.6% (80 mg QD) / 42.2% (200 mg BID T315I); Cmax/AUC rising with dose |
| Mobocertinib | rising | ORR 19.0% at 120 mg vs 50.0% at 160 mg (Phase 1); Phase 2 ORR at same 160 mg was 28.1% |
| Trastuzumab deruxtecan | rising | Pooled ORR 63% / 67% / 81% at 5.4 / 6.4 / 7.4 mg/kg |
| Belzutifan | unclear | No per-dose ORR in Phase 1 |
| Repotrectinib | unclear | No observed per-dose ORR; E-R model predicts rise then plateau ~160 mg BID |
| Pirtobrutinib | flat | Grouped ORR 50.0% <200 mg / 58.4% at 200 mg / 57.1% >200 mg |
| Selpercatinib | unclear | No observed per-dose ORR; E-R model predicts saturable plateau 40–160 mg BID |
| Pralsetinib | unclear | No per-dose ORR; no consistent exposure-efficacy relationship |
| Avapritinib | inverted | ORR 87.5% at 300 mg vs 72.7% at 400 mg (exon 18) |
| Ripretinib | unclear | No per-dose response (only 150 mg QD GIST ORR 11.3%) |
| Pemigatinib | unclear | No per-dose ORR in -101 (only Phase 2 ORR 35.5% at 13.5 mg); E-R bell-shaped, "inconclusive" |
| Vorasidenib | unclear | Per-dose ORR 0/100/0/28.6/16.7% (Ns 1–7); no pattern |
| Inavolisib | unclear | No per-dose ORR in escalation (all efficacy at 9 mg) |
| Glofitamab | rising | ORR 27% at ≤0.3 mg → 65% at 16 mg, 80% at 0.5/2.5/10/30 mg (dips at 1.0 mg 13%, 25 mg 38%) |
| Elranatamab | unclear | No observed per-dose ORR; only pooled E-R modelling |
| Talquetamab | rising | ORR 50% at 0.135 mg/kg → 70.0% at 0.4 mg/kg, 72.7% at 0.8 mg/kg weekly, 75.0% at 1.2 mg/kg Q2W (plateau) |
| Tarlatamab | inverted | 10 mg ORR exceeds 100 mg in FIH (33.3% vs 19.7%) and Phase 2 (41.4% vs 33.3%) |
| Revumenib | flat | No significant E-R for CR+CRh/ORR/EFS/OS; all doses at top of PD curve |
| Dostarlimab | unclear | No per-dose response (only RTD ORR 42.3%) |
| Epcoritamab | rising | ORR 25% at 0.12 mg → 71% at 12 mg → 67% at 48 mg → 100% at 60 mg (N=3); plateau ≥48 mg |
| Zanubrutinib | unclear | Only comparison is 85.7% vs 83.3% between the two 320 mg/day regimens |
| Zenocutuzumab | unclear | No per-dose ORR in escalation (only 750 mg Q2W ORRs) |

## Cross-drug summary (from `fda_case_studies.sqlite`, n=25)

- Programs: **25** (7 original + 18 expansion; 0 failures in the expansion).
  Cohort rows: **263** (231 Phase 1 escalation, 22 Phase 2, 6 expansion,
  3 Phase 3, 1 pooled).
- In the cohort DB (`proceed_kill_cohort.sqlite` trials table): **20 of 25**
  (absent: asciminib, dostarlimab, epcoritamab, zanubrutinib,
  zenocutuzumab).
- Modality: **16 small molecule, 8 biologic, 1 antibody-drug conjugate**.
- Dose-response shape: **flat 3 / rising 6 / inverted 2 / unclear 14**.
  A classifiable shape exists for 11 of 25; where classifiable, flat or
  inverted (dose above the plateau, or lower dose better) in 5 of 11.
- RP2D is the highest dose tested: **4 of 25** (sotorasib, glofitamab,
  elranatamab, zanubrutinib). In the other 21, a higher dose (or a
  higher-exposure regimen) was tested and not selected.
- MTD reached: **5 of 25** (glofitamab, mobocertinib, pralsetinib,
  avapritinib, inavolisib); not reached 15; not stated 5. In 15 of 25 the
  RP2D was set without an MTD ever being reached.
- Total DLTs in escalation: stated for 9 of 25 (0 in 5, 1 in 1 —
  amivantamab, 3 in 3 — adagrasib, repotrectinib, ripretinib); not stated
  for 16. Vorasidenib has 1 individually documented DLT (Grade 3 AST at
  200 mg QD) with the total not stated.
- Per-dose PK (numeric Cmax or AUC in a Phase 1 escalation row): **18 of 25**.
  Per-dose response (ORR/MMR with a denominator): **17 of 25**. Per-dose
  DLT counts: **9 of 25**.
- DLT window stated: **2 of 25** (sotorasib, asciminib). Escalation design
  stated: **14 of 25**.
- FDA dose-optimization view: **not optimized / not determined optimal in
  5 of 25** (sotorasib, adagrasib, trastuzumab deruxtecan, pirtobrutinib,
  inavolisib). A further group is "acceptable/agreed but with a caveat"
  (asciminib — higher dose "might achieve higher MMR"; vorasidenib and
  dostarlimab — E-R "not fully characterized"/"limited and inconclusive";
  pemigatinib — E-R "inconclusive"; repotrectinib — "optimal" but >90% of
  data from one dose level).
- Dose-comparison PMR issued: **3 of 25** (sotorasib 240 vs 960 mg;
  adagrasib 600 mg BID vs an alternative daily dosage; inavolisib 9 mg vs
  a lower dose, PMR 4718-1). In the other 22, FDA either concurred with
  the dose or flagged the gap without requiring a dose study — notably
  T-DXd, where FDA said it was "unclear whether lower doses may maintain
  efficacy" yet issued no dose-comparison PMR.
- RP2D justified by milestone data: **yes 1** (asciminib), **no 1**
  (sotorasib), **not assessable 23** — because the functional decision
  milestone is identifiable in only 2 of 25 programs.
- Functional decision milestone identifiable: **2 of 25**.
- Dose-lock point: **stated in 0 of 25** — no review says when the RP2D
  was locked (end of escalation vs after expansion/backfill), and no
  lock date is stated anywhere.

## What this means for the paper

The FDA reviews do contain real per-cohort data — enough to run the audit
as **case studies**, not as a cohort estimate. What the database supports:

- **Dose-response shape per program:** 11 of 25 programs have a
  classifiable shape; 5 of those 11 are flat or inverted (sotorasib,
  pirtobrutinib, revumenib flat; avapritinib, tarlatamab inverted). The
  flat-vs-rising contrast is directly testable from the `cohorts` table,
  and the inverted cases are the sharpest evidence that the RP2D can sit
  above the most efficacious dose.
- **The decision-milestone test:** only 2 of 25 programs have an
  identifiable functional milestone, and in both the milestone is the
  *lowest* dose with reported data — the same reporting-gap finding as
  Part A, now in FDA reviews rather than publications. The binding
  constraint is the DLT window (stated in 2 of 25). The primary endpoint
  (justified / not justified / indeterminate) is therefore dominated by
  "indeterminate" (23 of 25) — which is itself the finding: the per-cohort
  evidence needed to audit the dose decision is usually not in the review.
- **FDA as a second reviewer of dose:** in 5 of 25 programs FDA itself said
  the dose was not (or not demonstrably) optimized, and in 3 of 25 it
  required a dose-comparison PMR (inavolisib's PMR 4718-1 is the third,
  and the strongest-worded). That is an independent, citable corroboration
  that early dose decisions are frequently made on incomplete per-cohort
  evidence.
- **The dose-lock gap:** no review states when the RP2D was locked. The
  paper cannot distinguish "locked at end of escalation" from "locked
  after expansion/backfill" from these reviews alone — a stated
  limitation, and a reason the registrational replication (Phase 1 vs
  registrational population/line/response method, captured for 8 programs)
  matters: in several programs the registrational evidence is the same
  trial's expansion, not a separate study.

## Limitations

- **Approved drugs only = survivorship bias.** Every program here advanced
  to approval (mobocertinib's approval was later withdrawn, which is the
  closest thing to a negative case in the set). Killed programs leave no
  FDA review, so this database cannot estimate the false-kill rate or the
  predictive value of an early Kill call — it can only show, for programs
  that advanced, what the early evidence looked like and whether FDA
  thought the dose was optimized.
- **Reviews vary in how much per-cohort detail they carry.** Sotorasib is
  the only complete per-dose table; the rest are partial (see per-drug
  section). Absence in the review is not absence in the trial — the
  underlying CSRs contain the per-cohort data; the review is a summary.
- **PK values are summary statistics** (geometric means, medians), not
  patient-level data. No per-patient PK/PD/safety linkage is possible from
  these reviews.
- **AUC intervals differ by program** (0-24h, 0-12h tau, 0-21d, tau 336h,
  0-tau 504h/1008h) and Cmax is sometimes pooled rather than dose-specific
  (adagrasib, belzutifan tmax/t½). Compare within program, not across,
  without adjusting for interval and analyte (T-DXd values are for the
  intact ADC).
- **Asciminib's endpoint is MMR**, not ORR; **revumenib's is CR/CRh**;
  **vorasidenib's ORR includes minor responses (RANO-LGG)**. None is
  interchangeable with ORR in cross-program comparisons.
- **Derived values** (a few orr_n) are arithmetic, flagged in their source
  strings. **Amivantamab's per-dose DLT zeros** are inferred from the
  review's "only a single DLT overall" statement, flagged in the source.
  **Epcoritamab's paired cohorts share pooled ORR** (Table 12 pools
  cohorts 8/8a, 9/9a, 10/10a, 11/11a); summing orr_n across rows would
  double-count. **Vorasidenib's C-001 rows** are a separate perioperative
  study, not C-002 escalation. **Repotrectinib's 28-day DLT window** is
  derived, not stated.
- **Image-only pages:** some PK/DLT tables exist only as scanned images in
  the PDF (amivantamab appendix tables; avapritinib Table 61; epcoritamab
  Tables 11/12/22; inavolisib review largely OCR). Values from those pages
  were read visually and/or by OCR and are flagged as such in the notes.
- **Venetoclax** could not be added in this pass (no multidisciplinary
  review); its Phase 1 data exist only in the published literature.
- **Dose-lock and replication fields are incomplete by design** (see "New
  fields"): dose-lock is unstated in all 25 reviews; replication fields
  cover 8 of 25 programs.
