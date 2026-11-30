# First-extraction values — for Reviewer B comparison ONLY (12 programs)
These are the FIRST extraction's values, from fda_case_studies.sqlite. Compare each field against your independent extraction and list AGREE / DISAGREE per field. Do not change your independent extraction file; write the comparison separately.

## pralsetinib
RP2D: 400 mg QD, fasted
DLT window (days): NULL
MTD reached: yes
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## pralsetinib — FDA assessment
FDA view: Agreed - FDA generally agrees with the Applicant's position (p107); 400 mg QD has 'an acceptable safety profile'; no 'not optimal' language
PMR dose study: 0
PMR details: None. PMRs 3916-1 confirmatory efficacy, 3916-3 to -8 DDI/PBPK/hepatic; PMC 3916-9 randomized vs chemotherapy; no dose-comparison PMR

### Per-dose rows (first extraction):
pralsetinib | dose 30 (30 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
pralsetinib | dose 60 (60 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
pralsetinib | dose 100 (100 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
pralsetinib | dose 100/100_BID (100 BID (/100) mg) n=? | PK: NO | ORR: NO | DLT count: NULL
pralsetinib | dose 200 (200 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
pralsetinib | dose 200/100_BID (200 BID (/100) mg) n=? | PK: NO | ORR: NO | DLT count: NULL
pralsetinib | dose 300 (300 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
pralsetinib | dose 400 (400 mg) n=? | PK: YES Cmax=2.09 AUC=44.0 (0-24h, steady state (C1D15)) | ORR: NO | DLT count: NULL
pralsetinib | dose 400_QD_prior_platinum_Phase2 (400 QD (prior, platinum, Phase 2) mg) n=87 | PK: YES Cmax=2.09 AUC=44.0 (0-24h, steady state (C1D15)) | ORR: 57.0% (n=50) | DLT count: NULL
pralsetinib | dose 400_QD_treatment_naive_Phase2 (400 QD (treatment, naive, Phase 2) mg) n=27 | PK: YES Cmax=2.09 AUC=44.0 (0-24h, steady state (C1D15)) | ORR: 70.0% (n=19) | DLT count: NULL
pralsetinib | dose 600 (600 mg) n=? | PK: NO | ORR: NO | DLT count: NULL

## repotrectinib
RP2D: 160 mg QD x 14 days then 160 mg BID
DLT window (days): 28
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## repotrectinib — FDA assessment
FDA view: Optimal - 'the cumulative data support the 160 mg QD/BID dose regimen... as the optimal dose' (Sec 6.3.2.2, p84); caveat: >90% of data from a single dose level
PMR dose study: 0
PMR details: None. PMRs are pediatric dose-finding, ocular, hepatic, DDI; no dose-comparison PMR

### Per-dose rows (first extraction):
repotrectinib | dose 40_QD (40 QD mg) n=? | PK: NO | ORR: NO | DLT count: NULL
repotrectinib | dose 80_QD (80 QD mg) n=? | PK: NO | ORR: NO | DLT count: NULL
repotrectinib | dose 120_QD (120 QD mg) n=? | PK: NO | ORR: NO | DLT count: NULL
repotrectinib | dose 160_QD (160 QD mg) n=23 | PK: YES Cmax=0.433 AUC=4.5 (0-24h, Steady state (Day 15, QD dosing)) | ORR: NO | DLT count: NULL
repotrectinib | dose 160_BID (160 BID mg) n=12 | PK: YES Cmax=0.713 AUC=7.21 (0-24h, Steady state (160 mg BID)) | ORR: NO | DLT count: 1
repotrectinib | dose 160_QD_fed (160 QD (fed) mg) n=6 | PK: YES Cmax=0.747 AUC=6.15 (0-24h, Steady state (Day 15, QD dosing, fed/Phase 1c)) | ORR: NO | DLT count: NULL
repotrectinib | dose 160_QD/BID_fed (160 (QD/BID, fed) mg) n=12 | PK: NO | ORR: NO | DLT count: NULL
repotrectinib | dose 160_QD/BID_RP2D (160 (QD/BID, RP2D) mg) n=341 | PK: YES Cmax=0.784 AUC=7.42 (0-24h, Single dose (first dose)) | ORR: NO | DLT count: NULL
repotrectinib | dose 160_EXP1_Phase2 (160 (EXP1, Phase 2) mg) n=71 | PK: NO | ORR: 79.0% (n=56) | DLT count: NULL
repotrectinib | dose 160_EXP4_Phase2 (160 (EXP4, Phase 2) mg) n=56 | PK: NO | ORR: 37.5% (n=21) | DLT count: NULL
repotrectinib | dose 200_BID (200 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
repotrectinib | dose 240_QD (240 QD mg) n=? | PK: NO | ORR: NO | DLT count: 1

## revumenib
RP2D: 163 mg q12h with strong CYP3A4 inhibitor / 276 mg q12h without
DLT window (days): NULL
MTD reached: not stated
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## revumenib — FDA assessment
FDA view: Agreed - FDA generally agrees revumenib at the proposed dosages induces clinical responses (p100); no 'dose optimization' language
PMR dose study: 0
PMR details: None. PMR #1: safety-characterization trial; PMRs #2-4: PK in severe hepatic/renal impairment; no confirmatory-trial PMR (traditional approval); no dose-comparison PMR

### Per-dose rows (first extraction):
revumenib | dose 113_ArmA (113 (ArmA) mg) n=1 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 113_ArmB (113 (ArmB) mg) n=16 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 113_ArmC (113 (ArmC) mg) n=13 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 163_ArmB_RP2D (163 (ArmB, RP2D) mg) n=8 | PK: YES Cmax=3.22 AUC=? (0-12h (tau), steady state (2-3 days to steady state)) | ORR: NO | DLT count: NULL
revumenib | dose 163_ArmC_RP2D (163 (ArmC, RP2D) mg) n=13 | PK: YES Cmax=3.22 AUC=? (0-12h (tau), steady state (2-3 days to steady state)) | ORR: NO | DLT count: NULL
revumenib | dose 163_ArmD (163 (ArmD) mg) n=7 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 163_TID_ArmE (163 (TID, ArmE) mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 163_Phase2 (163 (Phase 2) mg) n=125 | PK: NO | ORR: 21.0% (n=12) | DLT count: NULL
revumenib | dose 226_ArmA (226 (ArmA) mg) n=12 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 226_ArmB (226 (ArmB) mg) n=7 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 226_ArmC (226 (ArmC) mg) n=7 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 226_ArmD (226 (ArmD) mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 226_ArmF (226 (ArmF) mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 276_ArmA_RP2D (276 (ArmA, RP2D) mg) n=16 | PK: YES Cmax=2.052 AUC=? (0-12h (tau), steady state (2-3 days to steady state)) | ORR: NO | DLT count: NULL
revumenib | dose 276_ArmC (276 (ArmC) mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
revumenib | dose 339_ArmA (339 (ArmA) mg) n=8 | PK: NO | ORR: NO | DLT count: NULL

## ripretinib
RP2D: 150 mg QD
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## ripretinib — FDA assessment
FDA view: Concurred - FDA agreed the 150 mg QD regimen 'is supported by the established efficacy/safety data, results of the food effect study and exposure-response analyses' (p74); E-R caveat (small sample, one dosing regimen) is a caution, not a dose-optimization objection
PMR dose study: 0
PMR details: None. Section 13 (PDF p.194) lists two clinical-pharmacology PMRs (hepatic impairment; CYP2C8 substrates) and two PMCs (rifampin DDI; PBPK of a moderate CYP3A inducer). No dose-comparison PMR

### Per-dose rows (first extraction):
ripretinib | dose 20_BID (20 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
ripretinib | dose 30_BID (30 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
ripretinib | dose 50_BID (50 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
ripretinib | dose 100_BID (100 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
ripretinib | dose 100_QD (100 QD mg) n=? | PK: NO | ORR: NO | DLT count: NULL
ripretinib | dose 150_BID (150 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
ripretinib | dose 150_QD_RP2D (150 QD (RP2D) mg) n=142 | PK: YES Cmax=0.761 AUC=5.678 (0-t (steady state), Day 15 (steady state by Day 15)) | ORR: 11.3% (n=16) | DLT count: NULL
ripretinib | dose 150_Phase3 (150 (Phase3) mg) n=85 | PK: NO | ORR: 9.4% (n=?) | DLT count: NULL
ripretinib | dose 200_BID (200 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
ripretinib | dose 250_QD (250 QD mg) n=? | PK: NO | ORR: NO | DLT count: NULL

## selpercatinib
RP2D: 160 mg BID (120 mg BID if <50 kg)
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## selpercatinib — FDA assessment
FDA view: Agreed - FDA generally agrees with the Applicant's assessment of the 160 mg BID dosage regimen (p116); no 'not optimal' language
PMR dose study: 0
PMR details: None. PMRs: randomized confirmatory trials in MTC/NSCLC/thyroid, adolescent growth, hepatic/renal PK, P-gp DDI, rodent carcinogenicity; no dose-comparison PMR

### Per-dose rows (first extraction):
selpercatinib | dose 20_QD (20 QD mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
selpercatinib | dose 20_BID (20 BID mg) n=10 | PK: NO | ORR: NO | DLT count: NULL
selpercatinib | dose 40_BID (40 BID mg) n=16 | PK: NO | ORR: NO | DLT count: NULL
selpercatinib | dose 60_BID (60 BID mg) n=12 | PK: NO | ORR: NO | DLT count: NULL
selpercatinib | dose 80_BID (80 BID mg) n=20 | PK: NO | ORR: NO | DLT count: NULL
selpercatinib | dose 120_BID (120 BID mg) n=19 | PK: NO | ORR: NO | DLT count: NULL
selpercatinib | dose 160_BID (160 BID mg) n=439 | PK: YES Cmax=2.98 AUC=51.6 (0-24h, Steady state) | ORR: NO | DLT count: NULL
selpercatinib | dose 160_BID_NSCLC_Phase2 (160 BID (NSCLC, Phase 2) mg) n=105 | PK: YES Cmax=2.98 AUC=51.6 (0-24h, Steady state) | ORR: 63.8% (n=67) | DLT count: NULL
selpercatinib | dose 160_BID_MTC_Phase2 (160 BID (MTC, Phase 2) mg) n=55 | PK: YES Cmax=2.98 AUC=51.6 (0-24h, Steady state) | ORR: 69.1% (n=38) | DLT count: NULL
selpercatinib | dose 200_BID (200 BID mg) n=3 | PK: NO | ORR: NO | DLT count: NULL
selpercatinib | dose 240_BID (240 BID mg) n=6 | PK: NO | ORR: NO | DLT count: NULL

## sotorasib
RP2D: 960 mg QD
DLT window (days): 21
MTD reached: no
RP2D is highest dose tested: 1
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: 180 mg QD

## sotorasib — FDA assessment
FDA view: Not optimized - similar steady-state exposure across 180-960 mg; no clear dose-response trend for ORR; lower doses may provide acceptable anti-tumor activity; GI adverse events might be alleviated by a lower dose
PMR dose study: 1
PMR details: PMR: randomized dose-comparison study of sotorasib 240 mg vs 960 mg QD (executive summary; Section 13 Postmarketing Requirements, PDF p.215)

### Per-dose rows (first extraction):
sotorasib | dose 180 (180 mg) n=? | PK: YES Cmax=6.44 AUC=31.7 (0-24h, Day 8 (steady state)) | ORR: 33.3% (n=1) | DLT count: NULL
sotorasib | dose 360 (360 mg) n=? | PK: YES Cmax=6.31 AUC=38.9 (0-24h, Day 8 (steady state)) | ORR: 25.0% (n=4) | DLT count: NULL
sotorasib | dose 720 (720 mg) n=? | PK: YES Cmax=5.45 AUC=42.1 (0-24h, Day 8 (steady state)) | ORR: 50.0% (n=3) | DLT count: NULL
sotorasib | dose 960 (960 mg) n=? | PK: YES Cmax=5.39 AUC=32.4 (0-24h, Day 8 (steady state)) | ORR: 47.1% (n=16) | DLT count: NULL
sotorasib | dose 960_Phase2 (960 (Phase 2) mg) n=? | PK: NO | ORR: 37.4% (n=46) | DLT count: NULL

## talquetamab
RP2D: 0.4 mg/kg weekly SC and 0.8 mg/kg Q2W SC (step-up 0.01/0.06 mg/kg)
DLT window (days): NULL
MTD reached: not stated
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: biologic
Decision milestone dose: NULL

## talquetamab — FDA assessment
FDA view: Agreed - FDA generally agrees with the Applicant's summary of pharmacology and clinical pharmacokinetics (p66); E-R supports the RP2Ds; no 'dose optimization' language
PMR dose study: 0
PMR details: None. PMR 4473-1 confirmatory RCT (PFS); PMR 4473-2 oral-toxicity study; PMC 4473-3 T-cell-redirection-exposed patients; no dose-comparison PMR

### Per-dose rows (first extraction):
talquetamab | dose IV_0.0005_to_0.18 (IV_0.0005_to_0.18 mg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
talquetamab | dose 0.045 (0.045 mg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
talquetamab | dose 0.135 (0.135 mg/kg) n=? | PK: NO | ORR: 50.0% (n=4) | DLT count: NULL
talquetamab | dose 0.4_RP2D (0.4 (RP2D) mg/kg) n=143 | PK: NO | ORR: 72.7% (n=104) | DLT count: 0
talquetamab | dose 0.4_Phase1 (0.4 (Phase1) mg/kg) n=21 | PK: NO | ORR: 71.4% (n=15) | DLT count: 0
talquetamab | dose 0.8_Q2W_RP2D (0.8 (Q2W, RP2D) mg/kg) n=145 | PK: NO | ORR: 55.2% (n=80) | DLT count: NULL
talquetamab | dose 0.8_Q2W_Phase1 (0.8 (Q2W, Phase1) mg/kg) n=36 | PK: NO | ORR: 69.4% (n=25) | DLT count: 1
talquetamab | dose 0.8_weekly (0.8 (weekly) mg/kg) n=? | PK: NO | ORR: 72.7% (n=?) | DLT count: NULL
talquetamab | dose 1.2_Q2W (1.2 (Q2W) mg/kg) n=? | PK: NO | ORR: 75.0% (n=?) | DLT count: NULL
talquetamab | dose 1.6_monthly (1.6 (monthly) mg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL

## tarlatamab
RP2D: 1 mg Day 1 -> 10 mg Day 8, Day 15, Q2W thereafter
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: biologic
Decision milestone dose: NULL

## tarlatamab — FDA assessment
FDA view: Agreed - FDA generally agrees E-R analyses plus clinical findings support the proposed 1/10 mg regimen (p160); no 'dose optimization' language
PMR dose study: 0
PMR details: None. PMR 1: confirmatory randomized trial in ES-SCLC; PMR 2: integrated safety analysis (CRS/ICANS/neurotoxicity); no dose-comparison PMR

### Per-dose rows (first extraction):
tarlatamab | dose 3_or_less (3 (or, less) mg) n=35 | PK: NO | ORR: NO | DLT count: NULL
tarlatamab | dose 10 (10 mg) n=27 | PK: NO | ORR: 33.3% (n=8) | DLT count: NULL
tarlatamab | dose 10_Phase2 (10 (Phase 2) mg) n=99 | PK: NO | ORR: 41.4% (n=41) | DLT count: NULL
tarlatamab | dose 30 (30 mg) n=8 | PK: NO | ORR: NO | DLT count: NULL
tarlatamab | dose 100 (100 mg) n=76 | PK: NO | ORR: 19.7% (n=15) | DLT count: NULL
tarlatamab | dose 100_eIV (100 (eIV) mg) n=32 | PK: NO | ORR: NO | DLT count: NULL
tarlatamab | dose 100_200_alt (100 (200, alt) mg) n=19 | PK: NO | ORR: NO | DLT count: NULL
tarlatamab | dose 100_Phase2 (100 (Phase 2) mg) n=87 | PK: NO | ORR: 33.3% (n=29) | DLT count: NULL

## trastuzumab_deruxtecan
RP2D: 5.4 mg/kg IV Q3W
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: antibody-drug conjugate
Decision milestone dose: NULL

## trastuzumab_deruxtecan — FDA assessment
FDA view: Not determined - 'unclear whether lower doses may maintain efficacy while reducing the risks'; minimal effective dose not determined (only 3 HER2-positive patients below 5.4 mg/kg)
PMR dose study: 0
PMR details: None. Sole PMR (3762-1) is confirmatory Phase 3 PFS; PMCs are immunogenicity only (Section 13, PDF p.221)

### Per-dose rows (first extraction):
trastuzumab_deruxtecan | dose 0.8 (0.8 mg/kg) n=? | PK: NO | ORR: 0.0% (n=0) | DLT count: NULL
trastuzumab_deruxtecan | dose 1.6 (1.6 mg/kg) n=? | PK: NO | ORR: 100.0% (n=1) | DLT count: NULL
trastuzumab_deruxtecan | dose 3.2 (3.2 mg/kg) n=? | PK: NO | ORR: 0.0% (n=0) | DLT count: NULL
trastuzumab_deruxtecan | dose 5.4 (5.4 mg/kg) n=? | PK: YES Cmax=122.0 AUC=735.0 (0-21d, steady state) | ORR: 51.0% (n=26) | DLT count: NULL
trastuzumab_deruxtecan | dose 5.4_Phase2 (5.4 (Phase 2) mg/kg) n=? | PK: NO | ORR: 60.3% (n=111) | DLT count: NULL
trastuzumab_deruxtecan | dose 5.4_Pooled (5.4 (pooled) mg/kg) n=? | PK: NO | ORR: 58.3% (n=137) | DLT count: NULL
trastuzumab_deruxtecan | dose 6.4 (6.4 mg/kg) n=? | PK: NO | ORR: 67.0% (n=67) | DLT count: NULL
trastuzumab_deruxtecan | dose 7.4 (7.4 mg/kg) n=? | PK: NO | ORR: 81.0% (n=17) | DLT count: NULL
trastuzumab_deruxtecan | dose 8.0 (8 mg/kg) n=? | PK: NO | ORR: 50.0% (n=1) | DLT count: NULL

## vorasidenib
RP2D: 50 mg QD (F1 formulation; approved label dose 40 mg QD F2)
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## vorasidenib — FDA assessment
FDA view: Accepted with caveat - 'The exposure-response relationship and time course of pharmacodynamic response for the safety and effectiveness of vorasidenib have not been fully characterized' (p120); E-R for efficacy 'inconclusive given the narrow range and a large variability of exposures at 40 mg QD' and flat at 40 mg QD
PMR dose study: 0
PMR details: None. Section 13 (PDF pp.257-261) lists five PMRs: comprehensive pediatric safety analysis; adult hepatotoxicity safety analysis; mouse carcinogenicity; rat carcinogenicity; severe hepatic impairment PK trial. No dose-comparison PMR

### Per-dose rows (first extraction):
vorasidenib | dose 10_QD (10 QD mg) n=? | PK: YES Cmax=? AUC=0.23 (0-10h, ?) | ORR: 0.0% (n=0) | DLT count: NULL
vorasidenib | dose 10_QD_C001 (10 QD (C001) mg) n=10 | PK: NO | ORR: 37.5% (n=?) | DLT count: NULL
vorasidenib | dose 25_QD (25 QD mg) n=? | PK: NO | ORR: 100.0% (n=1) | DLT count: NULL
vorasidenib | dose 40_QD_Phase3 (40 QD (Phase3) mg) n=168 | PK: YES Cmax=0.133 AUC=1.988 (0-24h (AUCss), Steady state (Study AG881-C-004)) | ORR: NO | DLT count: NULL
vorasidenib | dose 50_QD_RP2D (50 QD (RP2D) mg) n=? | PK: NO | ORR: 0.0% (n=0) | DLT count: NULL
vorasidenib | dose 50_QD_C001 (50 QD (C001) mg) n=14 | PK: NO | ORR: 50.0% (n=?) | DLT count: NULL
vorasidenib | dose 100_QD (100 QD mg) n=? | PK: NO | ORR: 28.6% (n=2) | DLT count: NULL
vorasidenib | dose 200_QD (200 QD mg) n=? | PK: NO | ORR: 16.7% (n=1) | DLT count: 1
vorasidenib | dose 300_QD (300 QD mg) n=? | PK: YES Cmax=0.493 AUC=3.984 (0-10h, C1D15 (steady state by C1D15)) | ORR: NO | DLT count: NULL

## zanubrutinib
RP2D: 160 mg BID or 320 mg QD
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 1
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## zanubrutinib — FDA assessment
FDA view: Agreed - 'Yes. The proposed zanubrutinib dose of 160 mg BID resulted in a high ORR and durable responses... 320 mg QD is an appropriate alternative starting dose' (p57)
PMR dose study: 0
PMR details: None. 3 PMRs (Section 13, PDF pp.134-135): confirmatory randomized Phase 3 BGB-3111-306; in-vitro platelet-function studies; CYP3A-inhibitor PK/safety analysis. Plus 1 PMC (moderate CYP3A-inducer PK trial). No dose-comparison PMR

### Per-dose rows (first extraction):
zanubrutinib | dose 160_BID (160 BID mg) n=14 | PK: YES Cmax=0.314 AUC=2.295 (0-24h, Steady state) | ORR: 85.7% (n=12) | DLT count: NULL
zanubrutinib | dose 160_Phase2 (160 (Phase 2) mg) n=86 | PK: NO | ORR: 83.7% (n=72) | DLT count: NULL
zanubrutinib | dose 320_QD (320 QD mg) n=18 | PK: YES Cmax=0.543 AUC=2.18 (0-24h, Steady state) | ORR: 83.3% (n=15) | DLT count: NULL

## zenocutuzumab
RP2D: 750 mg IV Q2W
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: biologic
Decision milestone dose: NULL

## zenocutuzumab — FDA assessment
FDA view: Agreed - 'The FDA generally agrees with the Applicant's dose selection'; 750 mg Q2W 'supported by a clinically meaningful overall response rate, duration of response, and no positive trends in ER relationships for safety' (p96); caveat: nonclinical RO data 'do not significantly contribute to distinguishing between the clinically tested doses for optimization'
PMR dose study: 0
PMR details: None. 3 PMRs (Section 13, PDF pp.253-255): confirmatory NSCLC trial (>=100 evaluable); confirmatory PDAC trial (>=50 evaluable); integrated safety analysis. Plus 3 PMCs (NAb assay, 2 diagnostic validations). No dose-comparison PMR

### Per-dose rows (first extraction):
zenocutuzumab | dose 40 (40 mg) n=1 | PK: NO | ORR: NO | DLT count: 0
zenocutuzumab | dose 80 (80 mg) n=2 | PK: NO | ORR: NO | DLT count: 0
zenocutuzumab | dose 160 (160 mg) n=1 | PK: NO | ORR: NO | DLT count: 0
zenocutuzumab | dose 240 (240 mg) n=3 | PK: NO | ORR: NO | DLT count: 0
zenocutuzumab | dose 360 (360 mg) n=3 | PK: NO | ORR: NO | DLT count: 0
zenocutuzumab | dose 400_Q1W (400 (Q1W) mg) n=26 | PK: NO | ORR: NO | DLT count: NULL
zenocutuzumab | dose 480 (480 mg) n=3 | PK: NO | ORR: NO | DLT count: 0
zenocutuzumab | dose 600 (600 mg) n=6 | PK: NO | ORR: NO | DLT count: 0
zenocutuzumab | dose 750 (750 mg) n=6 | PK: NO | ORR: NO | DLT count: 0
zenocutuzumab | dose 750_Q3W (750 Q3W mg) n=101 | PK: NO | ORR: NO | DLT count: NULL
zenocutuzumab | dose 750_Q2W_NSCLC (750 (Q2W, NSCLC) mg) n=99 | PK: NO | ORR: 33.3% (n=25) | DLT count: NULL
zenocutuzumab | dose 750_Q2W_PDAC (750 (Q2W, PDAC) mg) n=39 | PK: NO | ORR: 41.4% (n=12) | DLT count: NULL
zenocutuzumab | dose 900 (900 mg) n=3 | PK: NO | ORR: NO | DLT count: 0
