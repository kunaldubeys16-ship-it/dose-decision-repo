#!/usr/bin/env python3
"""Build validation/adjudicated-values.csv from the first-extraction DB,
applying the adjudicated overrides documented in adjudication-report.md.

Sources: fda-reviews/fda_case_studies.sqlite (first extraction).
Output: dose-decision-audit/validation/adjudicated-values.csv
Does NOT modify the DB.
"""
import csv
import sqlite3
import os

BASE = os.path.expanduser("~/workspace/research_notes/proceed-kill-timing-db")
DB = os.path.join(BASE, "fda-reviews", "fda_case_studies.sqlite")
OUT = os.path.join(BASE, "dose-decision-audit", "validation", "adjudicated-values.csv")

# --- Adjudicated overrides (per adjudication-report.md) ---
# dlt_window_status: stated / derived / not stated
DLT_WINDOW = {
    "asciminib": ("28", "stated"),
    "sotorasib": ("21", "stated"),
    "repotrectinib": ("28", "derived"),
}
# mtd: identified value / "not reached" / "not stated"
MTD = {
    "sotorasib": "not stated",
    "glofitamab": "identified (value not stated in review)",
    "epcoritamab": "not reached",
}
# dose_lock: (point, date)
DOSE_LOCK = {
    "amivantamab": ("end of Phase 1 (EOP1 agreement)", "2019-02-11"),
    "elranatamab": ("post-expansion (EOP1 agreement)", "2022-07-22"),
    "pirtobrutinib": ("end of Phase 1", "2020-05-07"),
    "tarlatamab": ("post-interim-analysis (FDA agreement)", "2022-11-09"),
    "pralsetinib": ("end of escalation", ""),
    "selpercatinib": ("end of Phase 1 (SRC selection)", ""),
}
# D14: 1 dose-comparison requirement / 2 explicit optimization concern /
#      3 explicit endorsement / 4 no documented concern
D14 = {
    "adagrasib": 1, "inavolisib": 1, "sotorasib": 1,
    "asciminib": 2, "pirtobrutinib": 2, "trastuzumab_deruxtecan": 2,
    "revumenib": 2, "vorasidenib": 2, "zenocutuzumab": 2,
    "amivantamab": 3, "avapritinib": 3, "belzutifan": 3, "dostarlimab": 3,
    "elranatamab": 3, "epcoritamab": 3, "glofitamab": 3, "mobocertinib": 3,
    "pemigatinib": 3, "pralsetinib": 3, "repotrectinib": 3, "ripretinib": 3,
    "selpercatinib": 3, "talquetamab": 3, "tarlatamab": 3, "zanubrutinib": 3,}
D14_LABEL = {
    1: "1 - dose-comparison requirement",
    2: "2 - explicit optimization concern",
    3: "3 - explicit endorsement",
    4: "4 - no documented concern",
}
# Notes appended to fields where the adjudication added or corrected values
NOTES = {
    "adagrasib": "400 mg BID is a tested dose level, not a secondary RP2D. D14-1: PMR 2 (dose-comparison).",
    "amivantamab": "DLT 1 at 1050 mg (single DLT in study); 0 at other levels (derived). Dose-lock 2019-02-11 (EOP1 agreement). 1050 mg RP2D-row NULL is a row-split artefact.",
    "asciminib": "80 mg QD is an FDA-accepted alternative schedule (same 80 mg total daily dose), not a separate RP2D row. D14-2: FDA 'higher dose might achieve higher MMR without increasing toxicity' + limited data (pp.95-96).",
    "avapritinib": "PK Table 61 (p.152) verified visually from rendered PDF page.",
    "dostarlimab": "D14-3: E-R 'not fully characterized' but FDA states it 'did not suggest any necessary changes' and agrees the regimen is appropriate.",
    "elranatamab": "ADD AUCtau 173 mcg.day/mL at 76 mg Week 24 (Table 72). Type C dose-optimization meeting 5 Apr 2022 was CANCELLED. Dose-lock 2022-07-22 (EOP1 agreement).",
    "epcoritamab": "PK Table 22 verified visually (Cmax 10.8 end of QW dosing). DLT 0 at all levels (Table 22: none of 29 subjects in dose-determining set had DLTs). Merge split rows c8/c8a, c9/c9a, c10/c10a, c11/c11a to combined-cohort values.",
    "glofitamab": "ADD PK at RP2D: Cmax 9.41 mcg/mL, AUCtau 44.47 day.mcg/mL (Table 25). MTD identified (25 mg as first dose exceeded MTD; numeric value not stated).",
    "inavolisib": "ADD steady-state Cmax 69 ng/mL at 9 mg (p.39). D14-1: PMR 4718-1 (dose-comparison).",
    "mobocertinib": "ADD AUC 951 ng.h/mL at 160 mg (p.43).",
    "pirtobrutinib": "ORR 58.4% is observed (45/77 PAS subgroup at 200 mg starting dose), not the model-predicted 58.5%. Dose-lock 2020-05-07. D14-2: FDA 'dose may not be optimized' (D6 bucket).",
    "pralsetinib": "Dose-lock point end of escalation (p.121); date not stated.",
    "repotrectinib": "DLT window DERIVED 28 d (first-cycle DLTs + 28-day cycles; no explicit statement). Single-dose Cmax 714 (Phase 1a, N=18) vs 784 (RP2D population, N=315) - both recorded. FDA view 'Supported' (Applicant's wording was 'optimal').",
    "revumenib": "ADD AUCtau 10150 (276 mg) / 22610 (163 mg) ng.h/mL. ADD pediatric secondary RP2Ds: 95 mg/m2 q12h with strong CYP3A4i; 160 mg/m2 q12h without. Response replaced by Table 62 relative levels (L-2 1/1, L-1 7/29, RP2D 22/104, L+1 5/9, L+2 0/1). D14-2: FDA 'inadequate to claim that the proposed dose met all requirement for an optimal dose' (p.273).",
    "ripretinib": "ADD single-dose 150 mg: cancer N=24 AUC 6634/Cmax 502; healthy N=7 AUC 9753/Cmax 592.",
    "selpercatinib": "Dose-lock point end of Phase 1 (SRC selection, p.166); date not stated (Protocol v5.0 date 2018-05-30 is a document date).",
    "sotorasib": "MTD NOT STATED (no MTD statement in review). D14-1: PMR 2 (dose-comparison).",
    "talquetamab": "Response values from different populations/cutoffs all verified (Phase 1 SC 0.4 weekly 70.0%, 0.8 Q2W 63.6%; efficacy tables 71.4%/69.4%/72.7%/55.2%; pooled updated 74.1%/73.1%).",
    "tarlatamab": "ADD steady-state trough 0.44 / peak 4.3 at 10 mg (units as printed, mg/mL; p.94). Dose-lock 2022-11-09 (FDA agreement; rationale submitted 2022-10-05). Phase 1 (20160323) 10 mg 33.3% (8/24 evaluable) / 100 mg 19.7%; Part 1 interim (20200491) 34.4%/35.5% - different studies.",
    "trastuzumab_deruxtecan": "ADD Table 9 pooled dose-response 5.4 mg/kg 132/211 (63%). Replication pair uses J101 51.0% (26/51) vs DESTINY-Breast01 60.3% (111/184). D14-2: FDA 'unclear whether lower doses may maintain efficacy while reducing the risks' + minimal effective dose not determined (p.82).",
    "vorasidenib": "RP2D for audit: 50 mg QD F1 (Phase 1 RP2D, Table 28); 40 mg QD F2 is the FDA-recommended/approved dose and INDIGO dose. ADD single-dose 50 mg: fasted Cmax 75.4/AUC 2810; fed Cmax 177/AUC 3800 (p.116). Per-dose ORR from Table 48 (RANO-LGG): 10 mg 0.0% (N=3), 25 mg 100% (N=1), 50 mg 0.0% (N=5), 100 mg 28.6% (N=7), 200 mg 16.7% (N=6), 300 mg N=0. DLT 1 at 200 mg QD (case narrative). D14-2: E-R 'not fully characterized' + efficacy E-R 'inconclusive' (p.120); no readable endorsement.",
    "zanubrutinib": "ADD Table 64 observed patient multiple-dose PK (verified visually): 40 mg QD Cmax 79/AUC 339; 80 mg QD 179/595; 160 mg QD 390/1277; 320 mg QD 608/2279; 160 mg BID 344/1195 (AUC is AUC8h,ss). Exposure fold 7.7x (Cmax 79->608): shape flat -> mixed (pending re-run confirmation). I3 justification unchanged.",
    "zenocutuzumab": "Response denominators corrected: NSCLC 25/75 (33.3%; previously-treated subset 21/64, 32.8%); PDAC 12/29 (41.4%). D14-2: FDA 'lack of dosage optimization in the current proposed patient population' (p.91).",
}

# Per-dose value additions / corrections from adjudication (appended to, or
# replacing, the DB cohort rows in the CSV; units labelled where they differ
# from the DB's stored units).
PK_ADD = {
    "zanubrutinib": "40_QD: Cmax 79 ng/mL, AUC 339 ng.h/mL; 80_QD: Cmax 179, AUC 595; 160_QD: Cmax 390, AUC 1277; 320_QD: Cmax 608, AUC 2279; 160_BID: Cmax 344, AUC 1195 (Table 64 observed patient multiple-dose values; AUC is AUC8h,ss - DB rows above are geometric-mean AUC0-24h from 6.2.1)",
    "glofitamab": "30_RP2D: Cmax 9.41 mcg/mL, AUCtau 44.47 day.mcg/mL (Table 25)",
    "inavolisib": "9_RP2D: Cmax 69 ng/mL steady state (p.39)",
    "revumenib": "276_ArmA_RP2D: AUCtau 10150 ng.h/mL; 163_ArmB/C_RP2D: AUCtau 22610 ng.h/mL (p.88)",
    "tarlatamab": "10_RP2D: steady-state trough 0.44 / peak 4.3 (units as printed, mg/mL; p.94)",
    "ripretinib": "150 single-dose: cancer N=24 AUC 6634 / Cmax 502; healthy N=7 AUC 9753 / Cmax 592 (pp.78-79)",
    "elranatamab": "76_RP2D: AUCtau 173 mcg.day/mL Week 24 (Table 72)",
    "mobocertinib": "160: AUC 951 ng.h/mL (p.43)",
    "vorasidenib": "50 single-dose: fasted Cmax 75.4 ng/mL, AUC0-t 2810; fed (low-fat) Cmax 177, AUC0-t 3800 (p.116)",
}
RESP_REPLACE = {
    "revumenib": "L-2: 100.0% (1/1); L-1: 24.1% (7/29); RP2D: 21.2% (22/104); L+1: 55.6% (5/9); L+2: 0.0% (0/1) [Table 62 relative dose levels; replaces the internally inconsistent DB row '163_Phase2 21.0% (n=12, N=125)']",
    "zenocutuzumab": "750_Q2W_NSCLC: 33.3% (25/75 BICR PES; previously-treated subset 21/64, 32.8%); 750_Q2W_PDAC: 41.4% (12/29 BICR PES) [denominators corrected: DB had N=99 / N=39]",
    "epcoritamab": "0.12_c3: 25.0% (n=1); 0.76_c5: 28.0% (n=2); 3_c7: 50.0% (n=3); 6_c8+c8a: 33.0% (n=3, N=9); 12_c9+c9a: 71.0% (n=5, N=7); 24_c10+c10a: 50.0% (n=5, N=10); 48_c11+c11a: 67.0% (n=8, N=12); 60_c12: 100.0% (n=3); 48_Phase2: 63.1% (n=99) [split rows merged to combined-cohort values]",
}
DLT_ADD = {
    "amivantamab": "[ADJUDICATED NOTE] Row-split artefact: the DB has two 1050 mg rows - one with DLT 1 and one (RP2D) with NULL; the 1 belongs to the 1050 mg cohort; merge on re-run",
}

con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
cur = con.cursor()
progs = cur.execute(
    "SELECT program, rp2d, modality, dlt_window_days, mtd_reached "
    "FROM programs ORDER BY program"
).fetchall()

rows = []
for program, rp2d, modality, dlt_w, mtd_reached in progs:
    # cohorts
    cohorts = cur.execute(
        "SELECT dose_label, cmax, auc, dlt_count, orr_pct, orr_n "
        "FROM cohorts WHERE program = ? ORDER BY rowid", (program,)
    ).fetchall()
    pk = [f"{c[0]}: Cmax {c[1]}{(' AUC ' + str(c[2])) if c[2] is not None else ''}"
          for c in cohorts if c[1] is not None or c[2] is not None]
    resp = [f"{c[0]}: {c[4]}% (n={c[5]})" if c[4] is not None else f"{c[0]}: NR"
            for c in cohorts if c[4] is not None or c[5] is not None]
    if program in RESP_REPLACE:
        resp = [RESP_REPLACE[program]]
    dlt = [f"{c[0]}: {c[3]}" for c in cohorts if c[3] is not None]
    if program in DLT_ADD:
        dlt.append(DLT_ADD[program])
    if program in PK_ADD:
        pk.append("[ADJUDICATED ADDITION] " + PK_ADD[program])
    # DLT window
    wdays, wstatus = DLT_WINDOW.get(program, (dlt_w, "not stated"))
    # MTD
    mtd = MTD.get(program)
    if mtd is None:
        mtd = {"yes": "identified", "no": "not reached"}.get(mtd_reached, "not stated")
    # dose lock
    lock_point, lock_date = DOSE_LOCK.get(program, ("not stated", ""))
    # D14
    d14 = D14_LABEL[D14[program]]
    rows.append({
        "program": program,
        "rp2d": rp2d,
        "per_dose_pk": "; ".join(pk),
        "per_dose_response": "; ".join(resp),
        "per_dose_dlt_counts": "; ".join(dlt),
        "dlt_window_days": wdays if wdays is not None else "",
        "dlt_window_status": wstatus,
        "mtd": mtd,
        "fda_d14_category": d14,
        "dose_lock_point": lock_point,
        "dose_lock_date": lock_date,
        "adjudication_notes": NOTES.get(program, ""),
    })

with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=[
        "program", "rp2d", "per_dose_pk", "per_dose_response",
        "per_dose_dlt_counts", "dlt_window_days", "dlt_window_status",
        "mtd", "fda_d14_category", "dose_lock_point", "dose_lock_date",
        "adjudication_notes",
    ])
    w.writeheader()
    w.writerows(rows)
print(f"Wrote {len(rows)} rows to {OUT}")
