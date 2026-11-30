# First-extraction values — for Reviewer A comparison ONLY (13 programs)
These are the FIRST extraction's values, from fda_case_studies.sqlite. Compare each field against your independent extraction and list AGREE / DISAGREE per field. Do not change your independent extraction file; write the comparison separately.

## adagrasib
RP2D: 600 mg BID
DLT window (days): NULL
MTD reached: not stated
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## adagrasib — FDA assessment
FDA view: Not determined optimal - limited evaluation at other doses; 79% Grade >=3 TEAEs and 82% dose reduction/interruption at 600 mg BID
PMR dose study: 1
PMR details: PMR 2 (Section 13, PDF pp.202-203): randomized 600 mg BID vs an alternative daily dosage (alternative dose NOT_STATED in review); protocol 10/2022, completion 06/2025, report 10/2025; also tests dosing with food

### Per-dose rows (first extraction):
adagrasib | dose 150_QD (150 QD mg) n=1 | PK: NO | ORR: NO | DLT count: NULL
adagrasib | dose 300_QD (300 QD mg) n=1 | PK: NO | ORR: NO | DLT count: NULL
adagrasib | dose 400_BID (400 BID mg) n=6 | PK: NO | ORR: 66.7% (n=4) | DLT count: NULL
adagrasib | dose 600_QD (600 QD mg) n=1 | PK: NO | ORR: NO | DLT count: NULL
adagrasib | dose 600_BID (600 BID mg) n=? | PK: YES Cmax=2.5 AUC=? (?, steady state) | ORR: NO | DLT count: 3
adagrasib | dose 600_Phase2 (600 (Phase 2) mg) n=? | PK: NO | ORR: 42.9% (n=48) | DLT count: NULL
adagrasib | dose 1200_QD (1200 QD mg) n=1 | PK: NO | ORR: NO | DLT count: NULL

## amivantamab
RP2D: 1050 mg (<80 kg) / 1400 mg (>=80 kg) IV weekly x4 then q2w
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: biologic
Decision milestone dose: NULL

## amivantamab — FDA assessment
FDA view: Concurred with RP2D; numerically higher ORR at non-RP2D 1400 mg in <80 kg patients (42.9% vs 34.1% at RP2D 1050 mg) called inconclusive (small numbers / possibly higher exposure)
PMR dose study: 0
PMR details: None. Section 14 PMR is a confirmatory randomized Phase 3 (amivantamab + chemo vs chemo); PMCs are final CHRYSALIS report, Black/African American representation, diagnostic validation (PDF pp.209-210)

### Per-dose rows (first extraction):
amivantamab | dose 140 (140 mg) n=3 | PK: NO | ORR: NO | DLT count: 0
amivantamab | dose 350 (350 mg) n=3 | PK: NO | ORR: NO | DLT count: 0
amivantamab | dose 700 (700 mg) n=17 | PK: NO | ORR: NO | DLT count: 0
amivantamab | dose 1050 (1050 mg) n=? | PK: NO | ORR: NO | DLT count: 1
amivantamab | dose 1050_RP2D (1050 (RP2D) mg) n=? | PK: NO | ORR: 34.1% (n=?) | DLT count: NULL
amivantamab | dose 1050_Phase2 (1050 (Phase 2) mg) n=81 | PK: NO | ORR: 39.5% (n=32) | DLT count: NULL
amivantamab | dose 1050_Phase2_expanded (1050 (Phase 2, expanded) mg) n=114 | PK: NO | ORR: 39.5% (n=45) | DLT count: NULL
amivantamab | dose 1400_nonRP2D (1400 (non-RP2D) mg) n=70 | PK: NO | ORR: 42.3% (n=11) | DLT count: 0
amivantamab | dose 1400_RP2D (1400 (RP2D) mg) n=? | PK: NO | ORR: 47.6% (n=10) | DLT count: 0
amivantamab | dose 1750 (1750 mg) n=6 | PK: NO | ORR: NO | DLT count: 0

## asciminib
RP2D: 40 mg BID (non-T315I) / 200 mg BID (T315I)
DLT window (days): 28
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: 40 mg BID

## asciminib — FDA assessment
FDA view: Acceptable but possibly not fully optimized - higher dose 'might achieve higher MMR rate without increasing toxicity'; limited data at higher doses to support a robust benefit/risk assessment
PMR dose study: 0
PMR details: None. PMRs (Section 13, PDF p.262): #1 96-week ASCEMBL follow-up; #2 redacted (b)(4); #3 PREA pediatric dose study; clinical-pharmacology PMRs are DDI-related only

### Per-dose rows (first extraction):
asciminib | dose 10_BID (10 BID mg) n=1 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 20_BID (20 BID mg) n=13 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 20_BID_T315I (20 BID (T315I) mg) n=1 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 40_BID (40 BID mg) n=25 | PK: YES Cmax=0.793 AUC=5.262 (0-12h (tau), steady state) | ORR: 16.0% (n=4) | DLT count: NULL
asciminib | dose 40_BID_T315I (40 BID (T315I) mg) n=1 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 80_BID (80 BID mg) n=8 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 80_QD (80 QD mg) n=14 | PK: YES Cmax=1.781 AUC=15.112 (0-24h (tau), steady state) | ORR: 28.6% (n=4) | DLT count: NULL
asciminib | dose 80_BID_T315I (80 BID (T315I) mg) n=4 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 80_QD_T315I (80 QD (T315I) mg) n=1 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 120_QD (120 QD mg) n=17 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 120_QD_T315I (120 QD (T315I) mg) n=3 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 150_BID (150 BID mg) n=5 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 150_BID_T315I (150 BID (T315I) mg) n=5 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 160_BID (160 BID mg) n=3 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 160_BID_T315I (160 BID (T315I) mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 200_BID (200 BID mg) n=10 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 200_QD (200 QD mg) n=11 | PK: NO | ORR: NO | DLT count: NULL
asciminib | dose 200_BID_T315I_expansion (200 BID (T315I, expansion) mg) n=48 | PK: YES Cmax=5.642 AUC=37.547 (0-12h (tau), steady state) | ORR: 42.2% (n=19) | DLT count: NULL
asciminib | dose 200_QD_T315I (200 QD (T315I) mg) n=1 | PK: NO | ORR: NO | DLT count: NULL

## avapritinib
RP2D: 300 mg QD
DLT window (days): NULL
MTD reached: yes
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## avapritinib — FDA assessment
FDA view: Effective and tolerable - 'The proposed dosage of 300 mg QD is effective and shows to have a manageable safety profile' (p60); FDA agreed with pooling 300/400 mg efficacy data; no 'not optimal' language, and no FDA statement on whether 300 mg is optimal vs merely effective/tolerable
PMR dose study: 0
PMR details: None. PMR-1 CNS adverse-reaction analysis, PMR-2 intracranial-hemorrhage analysis, PMR-3 severe-hepatic-impairment PK dose trial (special-population dose-finding, not a 300-vs-400 mg comparison); PMC-1 companion diagnostic; no dose-comparison PMR

### Per-dose rows (first extraction):
avapritinib | dose 30 (30 mg) n=? | PK: YES Cmax=0.074 AUC=1.37 (0-24h, C1D15 (steady state)) | ORR: NO | DLT count: NULL
avapritinib | dose 60 (60 mg) n=? | PK: YES Cmax=0.154 AUC=2.98 (0-24h, C1D15 (steady state)) | ORR: NO | DLT count: NULL
avapritinib | dose 90 (90 mg) n=? | PK: YES Cmax=0.233 AUC=4.56 (0-24h, C1D15 (steady state)) | ORR: NO | DLT count: NULL
avapritinib | dose 135 (135 mg) n=? | PK: YES Cmax=0.424 AUC=7.82 (0-24h, C1D15 (steady state)) | ORR: NO | DLT count: NULL
avapritinib | dose 200 (200 mg) n=? | PK: YES Cmax=0.503 AUC=9.55 (0-24h, C1D15 (steady state)) | ORR: NO | DLT count: NULL
avapritinib | dose 300 (300 mg) n=? | PK: YES Cmax=0.813 AUC=15.4 (0-24h, C1D15 (steady state)) | ORR: 87.5% (n=28) | DLT count: NULL
avapritinib | dose 300/400_Phase2_exon18 (300 (/400, Phase 2, exon18) mg) n=43 | PK: NO | ORR: 84.0% (n=36) | DLT count: NULL
avapritinib | dose 400 (400 mg) n=? | PK: YES Cmax=1.04 AUC=19.4 (0-24h, C1D15 (steady state)) | ORR: 72.7% (n=8) | DLT count: NULL

## belzutifan
RP2D: 120 mg QD
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## belzutifan — FDA assessment
FDA view: Acceptable balance of safety and efficacy at 120 mg QD; no lower-dose adjustment desirable
PMR dose study: 0
PMR details: None. PMRs: #1 safety analysis from 004 (anemia/hypoxia/second malignancies), #2 mouse carcinogenicity, #3 rat carcinogenicity; PMCs are efficacy follow-up and a non-RCC VHL tumor trial (Section 16, PDF pp.205-214)

### Per-dose rows (first extraction):
belzutifan | dose 20 (20 mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
belzutifan | dose 40 (40 mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
belzutifan | dose 80 (80 mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
belzutifan | dose 120 (120 mg) n=58 | PK: YES Cmax=1.7 AUC=18.1 (0-tau (0-24h), steady state) | ORR: NO | DLT count: NULL
belzutifan | dose 120_BID (120 BID mg) n=27 | PK: YES Cmax=? AUC=42.4 (0-24h, steady state) | ORR: NO | DLT count: NULL
belzutifan | dose 120_Phase2 (120 (Phase 2) mg) n=61 | PK: NO | ORR: 49.2% (n=30) | DLT count: NULL
belzutifan | dose 160 (160 mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
belzutifan | dose 240 (240 mg) n=7 | PK: NO | ORR: NO | DLT count: NULL

## dostarlimab
RP2D: 500 mg IV Q3W x4 cycles, then 1000 mg IV Q6W (RTD)
DLT window (days): NULL
MTD reached: not stated
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: biologic
Decision milestone dose: NULL

## dostarlimab — FDA assessment
FDA view: Agreed with RTD, evidence thin - E-R analyses 'limited and inconclusive... not fully characterized' (p59); 'Study 4010-01-001 was not designed to assess efficacy or safety at different dose levels' (p63)
PMR dose study: 0
PMR details: None. Sole PMR 3909-1 (Section 13, PDF p.158) is a confirmatory trial in dMMR endometrial cancer (final report 07/2022); no dose-comparison PMR

### Per-dose rows (first extraction):
dostarlimab | dose 1 (1 mg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
dostarlimab | dose 3 (3 mg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
dostarlimab | dose 10 (10 mg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
dostarlimab | dose 500_Q3W (500 Q3W mg) n=? | PK: YES Cmax=171.0 AUC=35730.0 (0-tau (504h), Cycle 1) | ORR: NO | DLT count: NULL
dostarlimab | dose 500_RTD (500 (RTD) mg) n=104 | PK: NO | ORR: 42.3% (n=30) | DLT count: NULL
dostarlimab | dose 1000_Q6W (1000 (Q6W) mg) n=? | PK: YES Cmax=309.0 AUC=95820.0 (0-tau (1008h), Cycle 1) | ORR: NO | DLT count: NULL

## elranatamab
RP2D: 12 mg Day 1 / 32 mg Day 4 / 76 mg Day 8 QW, then Q2W after >=24 weeks for responders
DLT window (days): NULL
MTD reached: not stated
RP2D is highest dose tested: 1
Dose-lock point: not stated | date: NULL
Modality: biologic
Decision milestone dose: NULL

## elranatamab — FDA assessment
FDA view: Reasonable - Applicant's proposed 12/32 mg step-up dosing regimen 'appears to be reasonable' (p96); E-R 'appeared to support the 76 mg' (p259); a Type C dose-optimization meeting was held 2022-04-05
PMR dose study: 0
PMR details: None. Only PMR described: confirmatory Phase 3 MagnetisMM-5 (C1071005); no dose-comparison PMR

### Per-dose rows (first extraction):
elranatamab | dose 0.1 (0.1 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 0.3 (0.3 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 1 (1 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 3 (3 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 10 (10 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 30 (30 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 44_priming_76 (44 (priming, 76) mg) n=15 | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 50 (50 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 76_RP2D (76 (RP2D) mg) n=187 | PK: YES Cmax=25.8 AUC=? (tau (168h), Week 24 (steady state)) | ORR: NO | DLT count: NULL
elranatamab | dose 76_Phase2 (76 (Phase 2) mg) n=187 | PK: NO | ORR: 57.7% (n=71) | DLT count: NULL
elranatamab | dose 80 (80 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 130 (130 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 215 (215 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 360 (360 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 600 (600 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 600_priming_1000 (600 (priming, 1000) µg/kg) n=20 | PK: NO | ORR: NO | DLT count: NULL
elranatamab | dose 1000 (1000 µg/kg) n=? | PK: NO | ORR: NO | DLT count: NULL

## epcoritamab
RP2D: 0.16 mg priming / 0.8 mg intermediate / 48 mg full, then 48 mg QW C2-3, Q2W C4-9, Q4W C10+
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: biologic
Decision milestone dose: NULL

## epcoritamab — FDA assessment
FDA view: Agreed - 'FDA agrees that the proposed dosing regimen of epcoritamab is acceptable for the indicated patient population' (p68); plateau of tumor killing at doses >=48 mg; E-R no longer significant within 48 mg alone
PMR dose study: 0
PMR details: None. 3 PMRs (Section 13, PDF pp.244-245): randomized confirmatory OS trial in R/R DLBCL; pediatric dose-confirmation trial; long-term safety analysis. Plus 1 PMC (minority PK/PD/safety/efficacy). No adult dose-comparison PMR

### Per-dose rows (first extraction):
epcoritamab | dose 0.0128_c1 (0.0128 (c1) mg) n=1 | PK: NO | ORR: NO | DLT count: 0
epcoritamab | dose 0.04_c2 (0.04 (c2) mg) n=2 | PK: NO | ORR: NO | DLT count: 0
epcoritamab | dose 0.12_c3 (0.12 (c3) mg) n=4 | PK: NO | ORR: 25.0% (n=1) | DLT count: 0
epcoritamab | dose 0.38_c3a (0.38 (c3a) mg) n=1 | PK: NO | ORR: NO | DLT count: 0
epcoritamab | dose 0.38_c4 (0.38 (c4) mg) n=1 | PK: NO | ORR: NO | DLT count: 0
epcoritamab | dose 0.76_c5 (0.76 (c5) mg) n=7 | PK: NO | ORR: 28.0% (n=2) | DLT count: 0
epcoritamab | dose 1.5_c6 (1.5 (c6) mg) n=5 | PK: NO | ORR: NO | DLT count: 0
epcoritamab | dose 3_c7 (3 (c7) mg) n=6 | PK: NO | ORR: 50.0% (n=3) | DLT count: 0
epcoritamab | dose 6_c8 (6 (c8) mg) n=7 | PK: NO | ORR: 33.0% (n=3) | DLT count: 0
epcoritamab | dose 6_c8a (6 (c8a) mg) n=2 | PK: NO | ORR: 33.0% (n=3) | DLT count: 0
epcoritamab | dose 12_c9 (12 (c9) mg) n=3 | PK: NO | ORR: 71.0% (n=5) | DLT count: 0
epcoritamab | dose 12_c9a (12 (c9a) mg) n=4 | PK: NO | ORR: 71.0% (n=5) | DLT count: 0
epcoritamab | dose 24_c10 (24 (c10) mg) n=6 | PK: NO | ORR: 50.0% (n=5) | DLT count: 0
epcoritamab | dose 24_c10a (24 (c10a) mg) n=4 | PK: NO | ORR: 50.0% (n=5) | DLT count: 0
epcoritamab | dose 48_c11 (48 (c11) mg) n=3 | PK: NO | ORR: 67.0% (n=8) | DLT count: 0
epcoritamab | dose 48_c11a_RP2D (48 (c11a, RP2D) mg) n=9 | PK: YES Cmax=10.8 AUC=? (?, End of Cycle 3 (end of QW dosing)) | ORR: 67.0% (n=8) | DLT count: 0
epcoritamab | dose 48_Phase2 (48 (Phase 2) mg) n=157 | PK: NO | ORR: 63.1% (n=99) | DLT count: NULL
epcoritamab | dose 60_c12 (60 (c12) mg) n=3 | PK: NO | ORR: 100.0% (n=3) | DLT count: 0

## glofitamab
RP2D: 2.5/10/30 mg step-up Q3W (after obinutuzumab 1000 mg)
DLT window (days): NULL
MTD reached: yes
RP2D is highest dose tested: 1
Dose-lock point: not stated | date: NULL
Modality: biologic
Decision milestone dose: NULL

## glofitamab — FDA assessment
FDA view: Acceptable - FDA agreed the RP2D is acceptable (p76); no 'dose optimization' / Project Optimus language anywhere in the review
PMR dose study: 0
PMR details: None. PMRs: confirmatory RCT (glofitamab+GemOx vs rituximab+GemOx, OS) + PREA pediatric study; no dose-comparison PMR

### Per-dose rows (first extraction):
glofitamab | dose 0.005 (0.005 mg) n=1 | PK: NO | ORR: NO | DLT count: NULL
glofitamab | dose 0.015 (0.015 mg) n=5 | PK: NO | ORR: NO | DLT count: NULL
glofitamab | dose 0.045 (0.045 mg) n=4 | PK: NO | ORR: NO | DLT count: NULL
glofitamab | dose 0.07 (0.07 mg) n=5 | PK: NO | ORR: NO | DLT count: NULL
glofitamab | dose 0.1 (0.1 mg) n=5 | PK: NO | ORR: NO | DLT count: NULL
glofitamab | dose 0.22 (0.22 mg) n=8 | PK: NO | ORR: NO | DLT count: NULL
glofitamab | dose 0.3 (0.3 mg) n=6 | PK: NO | ORR: NO | DLT count: NULL
glofitamab | dose 0.3_combined (0.3 (combined) mg) n=34 | PK: NO | ORR: 27.0% (n=9) | DLT count: NULL
glofitamab | dose 0.5_2.5_10_30_stepup (0.5 (2.5, 10, 30, stepup) mg) n=30 | PK: NO | ORR: 80.0% (n=24) | DLT count: NULL
glofitamab | dose 0.6 (0.6 mg) n=15 | PK: NO | ORR: 33.0% (n=5) | DLT count: NULL
glofitamab | dose 1.0 (1 mg) n=8 | PK: NO | ORR: 13.0% (n=1) | DLT count: NULL
glofitamab | dose 1.8 (1.8 mg) n=9 | PK: NO | ORR: 67.0% (n=6) | DLT count: NULL
glofitamab | dose 2.5_10_16_stepup (2.5 (10, 16, stepup) mg) n=17 | PK: NO | ORR: 59.0% (n=10) | DLT count: NULL
glofitamab | dose 2.5_10_30_stepup_RP2D (2.5 (10, 30, stepup, RP2D) mg) n=145 | PK: NO | ORR: 56.0% (n=74) | DLT count: NULL
glofitamab | dose 4 (4 mg) n=10 | PK: NO | ORR: 40.0% (n=4) | DLT count: NULL
glofitamab | dose 10 (10 mg) n=15 | PK: NO | ORR: 60.0% (n=9) | DLT count: NULL
glofitamab | dose 10_16_stepup_DLBC (10 (16, stepup, DLBC) mg) n=55 | PK: NO | ORR: 48.0% (n=27) | DLT count: NULL
glofitamab | dose 10_16_stepup_FL (10 (16, stepup, FL) mg) n=12 | PK: NO | ORR: 71.0% (n=10) | DLT count: NULL
glofitamab | dose 16 (16 mg) n=23 | PK: NO | ORR: 65.0% (n=15) | DLT count: NULL
glofitamab | dose 25 (25 mg) n=8 | PK: NO | ORR: 38.0% (n=3) | DLT count: NULL

## inavolisib
RP2D: 9 mg QD
DLT window (days): NULL
MTD reached: yes
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## inavolisib — FDA assessment
FDA view: NOT optimized - 'the proposed dosage of inavolisib 9 mg PO QD may not be optimized due to 1) high rates of AEs and dose modifications, 2) positive E-R relationships for safety, 3) limited clinical data at lower dosages, and 4) lack of E-R relationships for efficacy' (p66); 'FDA does not agree that the proposed dosage is optimized' (p70)
PMR dose study: 1
PMR details: PMR 4718-1 (Section 13, PDF p.172): multicenter randomized trial comparing safety and activity of inavolisib 9 mg daily vs a lower daily dose in PIK3CA-mutant HR+/HER2- LA/mBC; draft protocol 04/2025, final protocol 10/2025, trial completion 10/2028, final report 04/2029

### Per-dose rows (first extraction):
inavolisib | dose 3_QD (3 QD mg) n=? | PK: NO | ORR: NO | DLT count: NULL
inavolisib | dose 6_QD (6 QD mg) n=? | PK: NO | ORR: NO | DLT count: NULL
inavolisib | dose 9_QD_RP2D (9 QD (RP2D) mg) n=? | PK: NO | ORR: NO | DLT count: NULL
inavolisib | dose 9_QD_ArmB (9 QD (ArmB) mg) n=33 | PK: NO | ORR: 52.0% (n=13) | DLT count: NULL
inavolisib | dose 9_QD_ArmE (9 QD (ArmE) mg) n=20 | PK: NO | ORR: 40.0% (n=6) | DLT count: NULL
inavolisib | dose 9_QD_ArmF (9 QD (ArmF) mg) n=20 | PK: NO | ORR: 16.7% (n=3) | DLT count: NULL
inavolisib | dose 9_Phase3 (9 (Phase3) mg) n=161 | PK: NO | ORR: 58.4% (n=94) | DLT count: NULL
inavolisib | dose 12_QD (12 QD mg) n=? | PK: NO | ORR: NO | DLT count: NULL

## mobocertinib
RP2D: 160 mg QD
DLT window (days): NULL
MTD reached: yes
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## mobocertinib — FDA assessment
FDA view: Adequately justified
PMR dose study: 0
PMR details: None. PMR #1 is the confirmatory randomized PFS trial (final report 03/2024, Section 13.0, PDF p.227); PMRs #2-6 cover QT, cardiac failure, renal, hepatic, BCRP

### Per-dose rows (first extraction):
mobocertinib | dose 5 (5 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
mobocertinib | dose 10 (10 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
mobocertinib | dose 20 (20 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
mobocertinib | dose 40 (40 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
mobocertinib | dose 40_BID (40 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
mobocertinib | dose 60_BID (60 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
mobocertinib | dose 80 (80 mg) n=? | PK: NO | ORR: NO | DLT count: NULL
mobocertinib | dose 120 (120 mg) n=? | PK: YES Cmax=0.0527 AUC=? (?, steady state) | ORR: 19.0% (n=4) | DLT count: NULL
mobocertinib | dose 160 (160 mg) n=? | PK: YES Cmax=0.0704 AUC=? (?, steady state) | ORR: 50.0% (n=14) | DLT count: NULL
mobocertinib | dose 160_BID (160 BID mg) n=? | PK: NO | ORR: NO | DLT count: NULL
mobocertinib | dose 160_Phase2 (160 (Phase 2) mg) n=? | PK: NO | ORR: 28.1% (n=32) | DLT count: NULL
mobocertinib | dose 180 (180 mg) n=? | PK: NO | ORR: NO | DLT count: NULL

## pemigatinib
RP2D: 13.5 mg QD, 14 days on / 7 days off (21-day cycles)
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## pemigatinib — FDA assessment
FDA view: Accepted, with a caveat - 'the proposed dosing regimen ... is acceptable based on the PK, efficacy, and safety data' (p70); E-R model 'suggesting that 13.5 mg is an optimal dose' (App. 19.4, pp192-193) but ORR-vs-exposure 'inconclusive' (p194) and bell-shaped (no monotonic gain above 13.5 mg)
PMR dose study: 0
PMR details: None. Section 13 (PDF p.162) lists one PMR: a randomized confirmatory trial (PFS/OS); Section 6 (p66) adds hepatic- and renal-impairment PK PMRs. No dose-comparison PMR

### Per-dose rows (first extraction):
pemigatinib | dose 6_QD (6 QD mg) n=? | PK: YES Cmax=0.0385 AUC=0.512 (0-24h (AUCss,0-24), Steady state (within 4 days)) | ORR: NO | DLT count: NULL
pemigatinib | dose 9_QD (9 QD mg) n=? | PK: YES Cmax=0.079 AUC=0.814 (0-24h (AUCss,0-24), Steady state (within 4 days)) | ORR: NO | DLT count: NULL
pemigatinib | dose 13.5_QD_RP2D (13.5 QD (RP2D) mg) n=69 | PK: YES Cmax=0.115 AUC=1.277 (0-24h (AUCss,0-24), Steady state (within 4 days)) | ORR: NO | DLT count: NULL
pemigatinib | dose 13.5_Phase2 (13.5 (Phase 2) mg) n=107 | PK: NO | ORR: 35.5% (n=38) | DLT count: NULL
pemigatinib | dose 20_QD (20 QD mg) n=? | PK: YES Cmax=0.205 AUC=2.023 (0-24h (AUCss,0-24), Steady state (within 4 days)) | ORR: NO | DLT count: 0

## pirtobrutinib
RP2D: 200 mg QD
DLT window (days): NULL
MTD reached: no
RP2D is highest dose tested: 0
Dose-lock point: not stated | date: NULL
Modality: small molecule
Decision milestone dose: NULL

## pirtobrutinib — FDA assessment
FDA view: NOT determined optimal - 200 mg 'appears to be an appropriate dosing regimen based on overall benefit-risk' BUT E-R analyses 'had significant limitations to determine if 200 mg daily is the optimal dosing regimen' since 89% of non-blastoid MCL patients started at 200 mg (Sec 6.3.2.2, p72)
PMR dose study: 0
PMR details: None. PMRs: longer-term safety at 200 mg, second primary malignancies, randomized confirmatory BRUIN MCL-321 vs investigator's-choice BTK inhibitor; no dose-comparison PMR

### Per-dose rows (first extraction):
pirtobrutinib | dose 25 (25 mg) n=5 | PK: NO | ORR: NO | DLT count: 0
pirtobrutinib | dose 50 (50 mg) n=6 | PK: NO | ORR: NO | DLT count: 0
pirtobrutinib | dose 100 (100 mg) n=9 | PK: NO | ORR: NO | DLT count: 0
pirtobrutinib | dose 150 (150 mg) n=20 | PK: NO | ORR: NO | DLT count: 0
pirtobrutinib | dose 200 (200 mg) n=113 | PK: YES Cmax=6.46 AUC=91.3 (0-24h (tau), Steady state (approx. Day 5)) | ORR: 58.4% (n=45) | DLT count: 0
pirtobrutinib | dose 200_Phase2 (200 (Phase 2) mg) n=? | PK: YES Cmax=6.46 AUC=91.3 (0-24h (tau), Steady state (approx. Day 5)) | ORR: 50.0% (n=60) | DLT count: NULL
pirtobrutinib | dose 250 (250 mg) n=25 | PK: NO | ORR: NO | DLT count: 0
pirtobrutinib | dose 300 (300 mg) n=20 | PK: NO | ORR: NO | DLT count: 0
