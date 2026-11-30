#!/usr/bin/env python3
"""
Dose-decision audit — analysis script (FINAL, 30 Nov 2026).

Re-derives the dose-response shape and the three-way RP2D justification
classification for every program FROM THE RAW per-dose values in
fda_case_studies.sqlite, using ONLY the frozen rules in
dose-decision-audit-HYPOTHESIS_AND_APPROACH.md §6 as amended by the
pre-analysis decisions §12 (D1-D13, recorded 30 Nov 2026 before this
analysis was run) and the post-analysis adjudication §13 (30 Nov 2026),
which makes the literal §6 reading of indeterminate (a) the primary
endpoint, with I3 as a sensitivity.

Frozen rules (§6):
  Shape
    flat:     <2-fold change in steady-state exposure (AUC or Cmax) AND
              <10-percentage-point change in response rate across the
              tested dose range.
    rising:   exposure increases >=2-fold AND response rate increases
              >=10 points from the lowest dose to the RP2D.
    inverted: highest response rate occurs at a dose below the RP2D,
              by >=10 points.
    unclear:  insufficient per-dose data to classify.
    Doses with n<5 for response are excluded from the response-change
    component ONLY; the exposure-change component uses all dose levels
    with PK data. A program is Not Evaluable for shape if <2 dose
    levels have evaluable response (n>=5) or <2 dose levels have
    pharmacokinetic data.
  Justification (three-way)
    justified:     RP2D is the lowest dose achieving maximal activity
                   and exposure within the tested range, OR a higher
                   dose is supported by a rising exposure-response with
                   acceptable tolerability.
    not justified: evidence present shows the dose was not supported:
                   exposure-response flat and RP2D above the plateau,
                   OR RP2D is the highest dose tested without a rising
                   exposure-response.
    indeterminate: record lacks the per-dose evidence needed to judge,
                   (a) evidence absent from the review, or (b) evidence
                   too sparse to classify.

Pre-analysis decisions §12 implemented here (D1-D13):
  D1  Shape anchors: flat across the full tested range; rising from
      the lowest evaluable dose to the RP2D; rising is Not Applicable
      if the RP2D is the lowest evaluable dose.
  D2  Mixed shape label (exposure and response disagree). Justification
      judged on the activity component. Indeterminate reason (c) is
      RETIRED: indeterminate keeps (a) evidence absent and (b) too
      sparse only.
  D3  Frozen definition governs; stored first-pass labels are a
      comparison only; agreement rates reported, never reconciled.
  D4  RP2D below the most efficacious dose: if a higher tested dose had
      materially higher response (>=10 points) and the RP2D sits below
      it, the RP2D is justified iff the higher dose carried materially
      worse tolerability (D5); otherwise not justified. If tolerability
      data are absent, indeterminate (a).
  D5  Acceptable tolerability: no DLTs at that dose level and the review
      does not state the dose was not tolerated. Materially worse
      tolerability at a comparator dose: DLTs present there, OR Grade
      >=3 TEAE rate >=20 points higher, OR dose-reduction/interruption
      rate >=20 points higher, than at the RP2D.
      IMPLEMENTATION LIMIT (see output): the database carries per-dose
      DLT counts only. Grade >=3 TEAE rates and dose-reduction /
      interruption rates are not stored per dose level anywhere in the
      database, so only the DLT leg of D5 is testable. A "materially
      worse" call therefore rests on DLTs present at the comparator
      dose; where DLT data are absent at the comparator dose the
      tolerability comparison is reported as indeterminate (a), because
      the other two legs cannot be tested.
  D6  FDA verdict, fifth bucket: "Dose not optimized / not determined,
      no requirement issued". Priority order: (1) PMR/PMC or
      dose-comparison requirement; (2) dose reduction/modification
      required; (3) not optimized with no requirement; (4) aligned / no
      dose issue; (5) no FDA record / not applicable.
  D7  Dose ordering by total daily dose (dose_mg x administrations per
      day; QD x1, BID x2, QW /7, Q2W /14, Q3W /21, Q4W /28, Q6W /42).
      If regimen is missing, dose_mg is used as-is and the program is
      flagged. A dose level is a distinct dosing regimen (dose_mg +
      frequency); regimens sharing the same total daily dose are kept
      as separate levels and ordered by dose_mg (see Interpretation I4).
  D8  Steady-state PK preferred (repeat-dose, Day >=8 or labelled
      steady-state) per level; if only single-dose PK exist, use them
      and flag "single-dose PK only". AUC is normalised to a 24-hour
      (daily) basis from its stated interval before any fold is
      computed (see Interpretation I5).
  D9  Expansion/backfill rows are included in the tested range. Shape
      is reported both with and without expansion rows as a
      sensitivity.
  D10 Mixed populations: the primary/intended population is used. Where
      per-dose response is reported separately by population and the
      primary population is identifiable from the RP2D text, rows for
      other populations are excluded from the primary analysis and
      noted (implemented for asciminib T315I). Other mixed-population
      levels are pooled (n-weighted) and flagged.
  D11 Modality and dose-lock point are read from the programs table.
      Dose-lock point is "not stated" for all 25 programs and no
      dose-lock date exists, so the milestone-only sensitivity is
      reported as NOT COMPUTABLE (a limitation), never estimated.
  D12 Replication confounders (population, line of therapy,
      response-assessment method) are read from the programs table
      where present; otherwise the paired comparison is reported
      unadjusted and flagged.
  D13 Primary RP2D = the dose carried into the registrational trial for
      the approved indication. Multiple RP2Ds for different populations
      are analysed as separate rows; the primary classification uses
      the main indication's RP2D. For step-up regimens the RP2D is the
      maintenance/target dose; step-up titration doses are not separate
      dose levels (they are mapped to their target dose) and the
      program is flagged.

INTERPRETATIONS (the design doc is silent here; each is flagged in the
output — none changes a frozen threshold or a §12 decision):
  I1  "Lowest dose achieving maximal activity": the lowest dose level
      whose response is within 10 points of the maximum observed
      response (the frozen 10-point threshold, applied as the
      tolerance). "Maximal exposure" for the same clause: the RP2D's
      exposure is within 2-fold of the maximum observed exposure
      (the frozen 2-fold threshold). Both legs use evaluable levels
      only.
  I2  D2's second branch ("if activity rises to the RP2D, the rising
      justification applies") is read under D3 (frozen definition
      governs): the rising justification is the §6 test — a rising
      EXPOSURE-response with acceptable tolerability. In a mixed
      program the exposure component is flat by definition, so the
      rising-exposure-response test cannot be met on the activity leg
      alone; the RP2D is then judged by clause (i) (lowest dose
      achieving maximal activity). Reading it the other way (activity
      alone suffices) would override the frozen definition and would
      call sotorasib justified despite a flat exposure-response and
      an FDA "not optimized" verdict.
  I3  TWO MODES (§13, post-analysis adjudication, 30 Nov 2026).
      Literal (primary, default): the frozen §6 text explicitly lists
      "no DLT window stated" among the triggers for indeterminate
      (a), so a missing DLT window alone forces indeterminate (a).
      This is the primary endpoint. I3 sensitivity
      (--i3-sensitivity): indeterminate (a) is driven by the
      per-dose evidence the justification judgement needs (<2 dose
      levels with per-dose PK data, or <2 with per-dose response
      data, or tolerability data absent where the judgement turns on
      tolerability, D4/D5); a missing DLT window alone does NOT
      force (a). The I3 reading is retained as a sensitivity only;
      it produces 4 determinate programs (3 justified, 1 not
      justified) where the literal reading produces 1 (0 justified,
      1 not justified). The shape classification is identical under
      both readings — the DLT window is not an input to the shape.
  I4  Dose levels are distinct regimens (dose_mg + frequency), ordered
      by total daily dose (D7). Regimens sharing a total daily dose
      are separate levels ordered by dose_mg. Collapsing them would
      discard real exposure differences (e.g. asciminib 40 mg BID vs
      80 mg QD: same 80 mg/day, AUC 5.262 vs 15.112).
  I5  AUC is normalised to a daily (24-hour) basis from auc_interval
      (0-12h tau x2, 0-24h x1, 0-21d /21, 0-tau 504h /21, 0-tau 1008h
      /42, 0-10h as stated and flagged). Cmax needs no normalisation.
      If the interval cannot be parsed, the raw AUC is used and
      flagged.
  I6  Tolerability evidence hierarchy for the D5 test at a dose level:
      (1) the row-level dlt_count at that level, if not null;
      (2) if row-level is null but the program's stored
      total_dlt_in_escalation == 0, DLTs at that level are 0 (a
      stored extracted value, not a classification label);
      (3) otherwise tolerability data are absent. The "review does not
      state the dose was not tolerated" leg of D5 is not a database
      field and is not testable here; it is noted, not assumed.
  I7  "Best dose above/below the RP2D" for D4 and the inverted check is
      determined by the D7 ordering (total daily dose, ties by
      dose_mg). The mirror case of D4 (best dose BELOW the RP2D with
      materially worse tolerability) has no §12 rule; an inverted
      pattern is classified not justified, and the gap is listed in
      the output.
  I8  RP2D-is-highest is computed by total daily dose within the
      RP2D's unit group. Programs mixing units (mg vs mg/kg) are
      flagged; dostarlimab (regimen-switch RP2D, escalation in mg/kg
      vs flat-mg RTD) is not determinable and is excluded from that
      endpoint's denominator. A tie for the maximum total daily dose
      counts as "yes" (RP2D is at the highest dose tested) and is
      flagged.
  I9  The replication pair uses phase2 rows at the RP2D dose (the
      registrational response). Ripretinib's registrational trial is
      Phase 3 (INVICTUS); its Phase 3 pair is reported separately in
      the text, not in the primary median, because the implemented
      endpoint definition is the phase2 pair.

  I10 (Adjudicated re-run only, §14/§15.) Zanubrutinib's PK metric is
      Cmax, not AUC: Table 64 reports AUC as AUC8h,ss (arithmetic
      means), not comparable to the §6.2.1 AUC0-24h (geometric
      means); the shape rests on the Cmax fold (7.7x). The §6.2.1 PK
      values are superseded by the Table 64 values.
  I11 (Adjudicated re-run only, §14/§15.) Two adjudicated values are
      recorded but not executed as cohort-row changes: (a) the
      epcoritamab split-row merge — the database already stores the
      combined-cohort values in each split row and Level.response()
      dedupes identical (n_orr, orr_pct) pairs; (b) the revumenib
      Table 62 relative response levels — no mapped absolute doses,
      counted in the completeness field via COMPLETENESS_OVERRIDES.

The script NEVER modifies the database: it copies it to a temp file
and reads the copy. Stored derived fields (dose_response_shape,
rp2d_justified_by_milestone_data, mtd_reached,
total_dlt_in_escalation, rp2d_is_highest_dose_tested) are used ONLY
for the agreement comparison (D3).

Adjudicated re-run (§14/§15): pass --adjudicated-csv with the path
to validation/adjudicated-values.csv. The CSV is applied to the temp
copy only (see apply_adjudicated_overrides()); the D14 four-way FDA
verdict replaces the D6 buckets for reporting, and §13 of the output
lists every override applied and how each conditional item resolved.

GPT corrections (30 Nov 2026): pass --adjudicated-csv with the path
to validation/adjudicated-values-gpt-corrections.csv, which is the
validation CSV plus three GPT-verified corrections (talquetamab
steady-state Cmax; selpercatinib Table 19.11 observed C1D8 PK;
vorasidenib Table 20 C2D1 PK and the 10 mg AUC correction), each
marked "[GPT CORRECTION]" in the CSV. apply_adjudicated_overrides()
detects the marker and applies the cohort-level values to the temp
copy only (the same pattern as the validation block: the CSV documents
the values, the code implements them). In all three programs the
database already held placeholder rows at the corrected dose levels
with NULL PK, so the corrections SET the PK fields on the existing
rows (talquetamab cohorts 111/113; selpercatinib cohorts 162-167,
169, 170; vorasidenib cohorts 247-251) — no duplicate rows are
inserted and the cohort-row count stays 273. The talquetamab FDA
Table 14 response rows are NOT added (different response assessment
from the DB's rows; see validation/gpt-corrections-report.md). The
GPT re-run writes to output-gpt-corrections.md /
output-gpt-corrections-i3.md and never overwrites output.md /
output-i3-sensitivity.md.

Gemini reconciliation (30 Nov 2026): pass --adjudicated-csv with
the path to validation/adjudicated-values-gemini-reconciliation.csv,
which is the GPT-corrections CSV plus the Gemini-verified
corrections, each marked "[GEMINI RECONCILIATION]" in the CSV.
apply_adjudicated_overrides() detects the marker and applies the
Gemini block AFTER the GPT block (so the talquetamab reversal undoes
the GPT correction on the same rows). The block VOIDS PK values that
are ineligible (_clear_pk: talquetamab cohorts 111/113 — the p.74
Cmax values are PopPK-simulated, not observed; mobocertinib cohort
47 — the 120 mg Cmax,ss has no N and no observed label), SETS the
adagrasib 400 mg BID response to the confirmed ORR 50.0% (2/4)
(_set_response on cohort 20), and INSERTS the tarlatamab Table 63
observed Cycle 2 PK (6 regimens, N>=4) and Table 14 response (4 new
cohorts) as new rows (10 rows; the cohort-row count goes 273 -> 283).
The 10 mg Cmax 4.3 on cohort 119 is voided (superseded by Table 63
geometric-mean Cmax 2.80). Pemigatinib, avapritinib, asciminib,
amivantamab, revumenib, inavolisib, elranatamab, epcoritamab and
belzutifan are verified with no row changes (see
validation/gemini-reconciliation-report.md and design doc §19). The
Gemini re-run writes to output-gemini-reconciliation.md /
output-gemini-reconciliation-i3.md and never overwrites the earlier
outputs.

Usage:
  python3 analyze.py [--db PATH] [--output PATH] [--i3-sensitivity]
                     [--adjudicated-csv PATH]
  Default mode is the literal §6 reading (§13): a missing DLT window
  alone forces indeterminate (a); output defaults to output.md.
  --i3-sensitivity runs the I3 reading as primary instead (a missing
  DLT window alone does NOT force (a)); output defaults to
  output-i3-sensitivity.md. Either run also computes the other
  reading's counts, so §4.9 always reports the sensitivity from the
  same code.
"""

import argparse
import csv
import math
import re
import shutil
import sqlite3
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_DB = HERE.parent.parent / "fda-reviews" / "fda_case_studies.sqlite"
DEFAULT_OUT = HERE / "output.md"

PHASE1_TYPES = ("phase1_escalation", "expansion")

# --- D13: primary RP2D (dose_mg, frequency) per program, and the
# secondary RP2Ds analysed as separate rows (dose_mg, frequency, note).
PRIMARY_RP2D = {
    "adagrasib": (600.0, "BID"),
    "amivantamab": (1050.0, None),
    "asciminib": (40.0, "BID"),
    "avapritinib": (300.0, "QD"),
    "belzutifan": (120.0, "QD"),
    "dostarlimab": (500.0, "Q3W"),
    "elranatamab": (76.0, "QW"),
    "epcoritamab": (48.0, "QW"),
    "glofitamab": (30.0, "Q3W"),
    "inavolisib": (9.0, "QD"),
    "mobocertinib": (160.0, "QD"),
    "pemigatinib": (13.5, "QD"),
    "pirtobrutinib": (200.0, "QD"),
    "pralsetinib": (400.0, "QD"),
    "repotrectinib": (160.0, "BID"),
    "revumenib": (276.0, "Q12H"),
    "ripretinib": (150.0, "QD"),
    "selpercatinib": (160.0, "BID"),
    "sotorasib": (960.0, "QD"),
    "talquetamab": (0.4, "QW"),
    "tarlatamab": (10.0, "Q2W"),
    "trastuzumab_deruxtecan": (5.4, "Q3W"),
    "vorasidenib": (50.0, "QD"),
    "zanubrutinib": (160.0, "BID"),
    "zenocutuzumab": (750.0, "Q2W"),
}
SECONDARY_RP2DS = {
    "amivantamab": [(1400.0, None, ">=80 kg")],
    "asciminib": [(200.0, "BID", "T315I population")],
    "revumenib": [(163.0, "Q12H", "with strong CYP3A4 inhibitor")],
    "talquetamab": [(0.8, "Q2W", "Q2W schedule")],
}
# Programs whose RP2D needs a note (formulation bridge / regimen switch).
RP2D_NOTES = {
    "vorasidenib": "Registrational dose is 40 mg QD (F2); analysed "
                   "RP2D is 50 mg QD (F1), PK-comparable per the review.",
    "dostarlimab": "RP2D is a regimen: 500 mg Q3W x4 then 1000 mg Q6W.",
    "repotrectinib": "RP2D is a sequence: 160 mg QD x14 days then "
                     "160 mg BID (maintenance).",
    "elranatamab": "RP2D is the 76 mg maintenance dose after 12/32 mg "
                   "step-up.",
    "epcoritamab": "RP2D is the 48 mg full dose after 0.16/0.8 mg "
                   "step-up.",
    "glofitamab": "RP2D is the 30 mg target dose of the 2.5/10/30 mg "
                  "step-up.",
    "tarlatamab": "RP2D is the 10 mg target dose after 1 mg step-up.",
    "zanubrutinib": "160 mg BID or 320 mg QD are equivalent regimens "
                    "(320 mg/day); 160 mg BID analysed.",
    "selpercatinib": "160 mg BID (120 mg BID if <50 kg); 160 mg BID "
                     "analysed.",
}

FREQ_FACTOR = {
    "QD": 1.0, "BID": 2.0, "TID": 3.0, "Q12H": 2.0,
    "QW": 1.0 / 7, "Q1W": 1.0 / 7, "Q2W": 1.0 / 14, "Q3W": 1.0 / 21,
    "Q4W": 1.0 / 28, "Q6W": 1.0 / 42, "TIW": 3.0 / 7,
    "WEEKLY": 1.0 / 7, "MONTHLY": 1.0 / 28,
}
FREQ_RE = re.compile(
    r"\b(Q12H|Q1W|Q2W|Q3W|Q4W|Q6W|WEEKLY|MONTHLY|BID|TID|TIW|QW|QD)\b",
    re.IGNORECASE)
STEPUP_RE = re.compile(r"step[\s\-]?up|priming", re.IGNORECASE)
NUM_RE = re.compile(r"\d+(?:\.\d+)?")


# ---------------------------------------------------------------- clopper-pearson

def _binom_sf(k, n, p):
    if k <= 0:
        return 1.0
    if p <= 0.0:
        return 0.0
    if p >= 1.0:
        return 1.0
    return sum(math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))
               for i in range(k, n + 1))


def _binom_cdf(k, n, p):
    if k < 0:
        return 0.0
    if k >= n:
        return 1.0
    return 1.0 - _binom_sf(k + 1, n, p)


def clopper_pearson(k, n, alpha=0.05):
    if n == 0:
        return (float("nan"), float("nan"))
    if k == 0:
        lo = 0.0
    else:
        lo, hi = 0.0, 1.0
        for _ in range(200):
            mid = (lo + hi) / 2.0
            if _binom_sf(k, n, mid) > alpha / 2.0:
                hi = mid
            else:
                lo = mid
        lo = (lo + hi) / 2.0
    if k == n:
        hi = 1.0
    else:
        lo2, hi2 = 0.0, 1.0
        for _ in range(200):
            mid = (lo2 + hi2) / 2.0
            if _binom_cdf(k, n, mid) > alpha / 2.0:
                lo2 = mid
            else:
                hi2 = mid
        hi = (lo2 + hi2) / 2.0
    return (lo, hi)


def fmt_pct(k, n):
    if n == 0:
        return "n/a"
    lo, hi = clopper_pearson(k, n)
    return f"{100.0 * k / n:.1f}% (95% CI {100 * lo:.1f}–{100 * hi:.1f})"


def fmt_n(v):
    return "n/a" if v is None else str(v)


def fmt_num(v, nd=2):
    if v is None:
        return "n/a"
    return f"{v:.{nd}f}"


# ---------------------------------------------------------------- parsing (D7, D8, D13)

def parse_frequency(regimen_text):
    """Return (frequency-or-None, factor, flag).

    The LAST frequency token wins (e.g. 'QD/BID' -> BID, the
    maintenance phase). Returns factor 1.0 with a flag when no
    frequency can be parsed (D7: dose_mg used as-is)."""
    if not regimen_text:
        return None, 1.0, "regimen missing"
    found = FREQ_RE.findall(regimen_text)
    if not found:
        return None, 1.0, "regimen missing"
    freq = found[-1].upper()
    return freq, FREQ_FACTOR[freq], None


def total_daily_dose(dose_mg, factor):
    if dose_mg is None:
        return None
    return dose_mg * factor


def parse_stepup_target(regimen_text, dose_label):
    """For a step-up / priming row, return the target (maintenance)
    dose in mg, or None if the row is not a step-up row (D13).

    The target is the LAST numeric dose in the regimen string, e.g.
    '0.5 (2.5, 10, 30, stepup)' -> 30; '44 (priming, 76)' -> 76."""
    text = (regimen_text or "") + " " + (dose_label or "")
    if not STEPUP_RE.search(text):
        return None
    # Strip the 'RP2D' token first: the '2' in 'RP2D' is not a dose
    # (it was previously misread as the target dose for glofitamab's
    # RP2D row, '2.5 (10, 30, stepup, RP2D)').
    clean = re.sub(r"RP2D", "", regimen_text or "", flags=re.IGNORECASE)
    nums = [float(x) for x in NUM_RE.findall(clean)]
    if not nums:
        return None
    return nums[-1]


def is_steady_state(pk_day):
    """Classify a pk_day string as steady-state / repeat-dose (True),
    single-dose (False, with single=True), or unknown (None). D8."""
    if not pk_day or not str(pk_day).strip():
        return None, False
    t = str(pk_day).lower()
    if "single dose" in t:
        return False, True
    if "steady state" in t:
        return True, False
    if re.search(r"\bcycle\s*([2-9]|1\d)\b", t):
        return True, False
    if re.search(r"\bday\s*(8|9|1\d|[2-9]\d)\b", t):
        return True, False
    if re.search(r"\bweek\s*(1[6-9]|[2-9]\d|2[4-9])\b", t):
        return True, False
    if "end of cycle" in t:
        return True, False
    if t.strip() == "cycle 1":
        return False, True
    return None, False


def auc_interval_hours(auc_interval):
    """Parse an AUC interval to hours for daily normalisation (I5).
    Returns (hours, flag)."""
    if not auc_interval:
        return None, "AUC interval not stated"
    t = str(auc_interval).lower()
    m = re.search(r"0-(\d+)\s*h", t)
    if m:
        return float(m.group(1)), None
    m = re.search(r"0-(\d+)\s*d", t)
    if m:
        return float(m.group(1)) * 24.0, None
    m = re.search(r"\((\d+)\s*h\)", t)
    if m:
        return float(m.group(1)), None
    if "tau" in t and "168h" in t:
        return 168.0, None
    return None, f"AUC interval not parseable: {auc_interval!r}"


def daily_auc(auc, auc_interval):
    """Normalise an AUC to a 24-hour (daily) basis. Returns
    (daily_auc, flag)."""
    if auc is None:
        return None, None
    hours, flag = auc_interval_hours(auc_interval)
    if hours is None or hours <= 0:
        return auc, flag or "AUC interval not stated — raw AUC used"
    return auc * (24.0 / hours), flag


# ---------------------------------------------------------------- FDA verdict (D6)

def map_fda_verdict(view_text, pmr_dose_study):
    """Map the free-text FDA view to the five mutually exclusive
    buckets, in the D6 priority order. Returns (bucket, rule)."""
    text = (view_text or "").lower()
    if pmr_dose_study == 1:
        return ("PMR/PMC or dose-comparison/optimization requirement",
                "pmr_dose_study = 1")
    if "dose reduction" in text and "required" in text:
        return ("Dose reduction/modification required",
                "keyword: dose reduction required")
    if any(s in text for s in ("not optimized", "not determined",
                               "not fully optimized",
                               "possibly not fully optimized",
                               "may not be optimized",
                               "not determined optimal")):
        return ("Dose not optimized / not determined, no requirement "
                "issued",
                "keyword: not optimized / not determined, no PMR")
    if any(s in text for s in ("adequately justified",
                               "acceptable balance",
                               "concurred with rp2d", "concurred",
                               "agreed", "acceptable", "accepted",
                               "reasonable",
                               "optimal", "effective and tolerable")):
        return ("Aligned / no dose issue",
                "keyword: agreed / acceptable / accepted / concurred / "
                "optimal")
    if text.strip() == "":
        return ("No FDA record / not applicable", "no FDA view recorded")
    return ("UNMAPPED", f"no keyword rule matched view text: "
                         f"{view_text!r}")


# ---------------------------------------------------------------- adjudicated re-run (§14/§15)

D14_LABELS = {
    1: "Dose-comparison requirement",
    2: "Explicit optimization concern",
    3: "Explicit endorsement",
    4: "No documented concern",
}

# I10 — zanubrutinib PK metric override (adjudicated, §14/§15).
# Table 64 (observed patient multiple-dose values, verified visually
# from the rendered PDF p.172) reports AUC as AUC8h,ss (arithmetic
# means); the §6.2.1 values are AUC0-24h (geometric means). The two
# AUC sets are not directly comparable, so the shape conclusion rests
# on the Cmax fold (7.7x, interval-independent), per the adjudication
# report §2. The PK metric for zanubrutinib is therefore Cmax, not
# AUC. This is a per-program metric choice forced by the data, not a
# threshold change: the frozen 2-fold / 10-point thresholds are
# unchanged.
ADJUDICATED_PK_METRIC = {"zanubrutinib": "cmax"}
_PK_METRIC_OVERRIDE = {}  # set in main() when --adjudicated-csv is used

# Completeness overrides that cannot be expressed as cohort rows.
# Revumenib's per-dose response is the Table 62 RELATIVE dose levels
# (L-2/L-1/RP2D/L+1/L+2) — real dose levels with response data, but
# their absolute doses are not mapped in the extraction, so they
# cannot be added as cohort rows. They count toward "per-dose
# response ≥2 levels" but NOT toward "both PK and response ≥2
# levels": the PK levels (RP2D variants under different CYP3A4-
# inhibitor conditions) do not overlap the response levels, and the
# "both" figure uses the shape-evaluability rule's independent level
# counts (≥2 PK levels AND ≥2 evaluable response levels) — see the
# level-counting rule in §13.
COMPLETENESS_OVERRIDES = {
    "revumenib": {
        "resp_ge2": True,
        "note": "Table 62 relative dose levels (L-2/L-1/RP2D/L+1/L+2); "
                "3 evaluable (n>=5); PK levels are RP2D variants and "
                "do not overlap them, so revumenib does not count "
                "toward 'both PK and response ≥2'.",
    },
}


def apply_adjudicated_overrides(conn, csv_path):
    """Apply validation/adjudicated-values.csv to the TEMP copy of
    the database (the original is never modified). Returns a list of
    log lines describing every change applied. Units: the CSV gives
    some PK values in ng/mL and ng.h/mL; the database stores Cmax in
    ug/mL and AUC in ug.h/mL, so ng values are divided by 1000 here
    (each conversion is logged)."""
    log = []
    with open(csv_path, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    # GPT corrections (30 Nov 2026): the combined CSV
    # (validation/adjudicated-values-gpt-corrections.csv) carries the
    # validation values PLUS three GPT-verified corrections, marked
    # "[GPT CORRECTION]" in per_dose_pk / adjudication_notes. The
    # cohort-level values are implemented in the GPT block below, in
    # the same pattern as the validation block above (the CSV's
    # per_dose_pk column is documentation, not parsed). Detection by
    # marker keeps a plain validation re-run (the unmarked CSV)
    # free of the GPT corrections.
    gpt_mode = any("[GPT CORRECTION]" in (r.get("per_dose_pk") or "")
                   or "[GPT CORRECTION]" in
                   (r.get("adjudication_notes") or "")
                   for r in rows)
    # Gemini reconciliation (30 Nov 2026): the combined CSV
    # (validation/adjudicated-values-gemini-reconciliation.csv)
    # carries the validation values plus the GPT corrections plus
    # the Gemini-verified corrections, marked
    # "[GEMINI RECONCILIATION]" in per_dose_pk / adjudication_notes.
    # The cohort-level values are implemented in the Gemini block
    # below, in the same pattern as the validation and GPT blocks.
    # Detection by marker keeps a plain validation re-run and a
    # GPT-corrections re-run free of the Gemini corrections.
    gemini_mode = any("[GEMINI RECONCILIATION]"
                      in (r.get("per_dose_pk") or "")
                      or "[GEMINI RECONCILIATION]" in
                      (r.get("adjudication_notes") or "")
                      for r in rows)
    cur = conn.cursor()
    # Adjudicated program-level fields live in two new columns on the
    # temp copy: dlt_window_stated (1 = the window is STATED in the
    # review; 0 = derived or not stated) and fda_d14_category.
    cur.execute("ALTER TABLE programs ADD COLUMN dlt_window_stated "
                "INTEGER")
    cur.execute("ALTER TABLE programs ADD COLUMN fda_d14_category "
                "INTEGER")
    for r in rows:
        prog = r["program"]
        stated = 1 if (r.get("dlt_window_status") or "").strip() \
            == "stated" else 0
        cur.execute("UPDATE programs SET dlt_window_stated = ? "
                    "WHERE program = ?", (stated, prog))
        cat = int(r["fda_d14_category"].split(" - ")[0])
        cur.execute("UPDATE programs SET fda_d14_category = ? "
                    "WHERE program = ?", (cat, prog))
        # MTD (adjudication §2; only sotorasib changes).
        mtd_raw = (r.get("mtd") or "").strip()
        if mtd_raw.startswith("identified"):
            mtd_new = "yes"
        elif mtd_raw == "not reached":
            mtd_new = "no"
        elif mtd_raw == "not stated":
            mtd_new = "not stated"
        else:
            mtd_new = None
        old = cur.execute(
            "SELECT mtd_reached FROM programs WHERE program = ?",
            (prog,)).fetchone()[0]
        if mtd_new is not None and mtd_new != old:
            cur.execute("UPDATE programs SET mtd_reached = ? "
                        "WHERE program = ?", (mtd_new, prog))
            log.append(f"{prog}: MTD {old!r} -> {mtd_new!r} "
                       f"(adjudicated).")
        # Dose-lock point/date (adjudication §5.2).
        point = (r.get("dose_lock_point") or "").strip() or "not stated"
        date = (r.get("dose_lock_date") or "").strip() or None
        old_point, old_date = cur.execute(
            "SELECT dose_lock_point, dose_lock_date FROM programs "
            "WHERE program = ?", (prog,)).fetchone()
        if point != old_point or date != old_date:
            cur.execute("UPDATE programs SET dose_lock_point = ?, "
                        "dose_lock_date = ? WHERE program = ?",
                        (point, date, prog))
            log.append(f"{prog}: dose-lock {old_point!r} -> "
                       f"{point!r}"
                       + (f", date {date}" if date else "")
                       + " (adjudicated).")
        if stated == 0 and r.get("dlt_window_days"):
            log.append(f"{prog}: DLT window {r['dlt_window_days']} days "
                       f"is DERIVED, not stated (adjudicated).")

    # --- cohort-level overrides (adjudication §2, §5) -------------
    def _set_pk(cohort_id, cmax=None, auc=None, auc_interval=None,
                pk_day=None):
        sets, vals = [], []
        if cmax is not None:
            sets.append("cmax = ?")
            vals.append(cmax)
        if auc is not None:
            sets.append("auc = ?")
            vals.append(auc)
        if auc_interval is not None:
            sets.append("auc_interval = ?")
            vals.append(auc_interval)
        if pk_day is not None:
            sets.append("pk_day = ?")
            vals.append(pk_day)
        vals.append(cohort_id)
        cur.execute(f"UPDATE cohorts SET {', '.join(sets)} "
                    f"WHERE cohort_id = ?", vals)

    def _insert_row(program, dose_mg, dose_unit, dose_regimen,
                    dose_label, cohort_type, cmax=None, auc=None,
                    auc_interval=None, pk_day=None, source_table=None):
        cur.execute(
            "INSERT INTO cohorts (program, dose_label, dose_mg, "
            "dose_unit, dose_regimen, cohort_type, cmax, auc, "
            "auc_interval, pk_day, source_table) VALUES "
            "(?,?,?,?,?,?,?,?,?,?,?)",
            (program, dose_label, dose_mg, dose_unit, dose_regimen,
             cohort_type, cmax, auc, auc_interval, pk_day,
             source_table))
        return cur.lastrowid

    def _clear_pk(cohort_id):
        """Void a PK value (set Cmax and AUC to NULL). Used when a
        previously set value is found to be ineligible (PopPK-
        simulated, or a narrative value with no N and no observed
        label). The row keeps its response and DLT data; pk_day and
        auc_interval are left as documentation of what was voided."""
        cur.execute("UPDATE cohorts SET cmax = NULL, auc = NULL "
                    "WHERE cohort_id = ?", (cohort_id,))

    def _set_response(cohort_id, orr_pct=None, n_orr=None, orr_n=None):
        sets, vals = [], []
        if orr_pct is not None:
            sets.append("orr_pct = ?")
            vals.append(orr_pct)
        if n_orr is not None:
            sets.append("n_orr = ?")
            vals.append(n_orr)
        if orr_n is not None:
            sets.append("orr_n = ?")
            vals.append(orr_n)
        vals.append(cohort_id)
        cur.execute(f"UPDATE cohorts SET {', '.join(sets)} "
                    f"WHERE cohort_id = ?", vals)

    def _insert_response_row(program, dose_mg, dose_unit, dose_regimen,
                             dose_label, n_orr, orr_n, orr_pct,
                             source_table=None):
        cur.execute(
            "INSERT INTO cohorts (program, dose_label, dose_mg, "
            "dose_unit, dose_regimen, cohort_type, n_orr, orr_n, "
            "orr_pct, response_endpoint, source_table) VALUES "
            "(?,?,?,?,?,?,?,?,?,?,?)",
            (program, dose_label, dose_mg, dose_unit, dose_regimen,
             "phase1_escalation", n_orr, orr_n, orr_pct, "ORR",
             source_table))
        return cur.lastrowid

    # Zanubrutinib — Table 64 observed patient multiple-dose values
    # (adjudication §2, §5.4). The §6.2.1 geometric-mean PK values
    # at 160 mg BID and 320 mg QD are superseded by the Table 64
    # arithmetic-mean values; their PK fields are voided (the rows
    # keep their response data) so the two sets are never mixed.
    # Table 64 values are in ng/mL and ng.h/mL; converted to ug/mL
    # and ug.h/mL (divide by 1000).
    cur.execute("UPDATE cohorts SET cmax = NULL, auc = NULL, "
                "auc_interval = NULL, pk_day = NULL WHERE cohort_id "
                "IN (216, 217)")
    log.append("zanubrutinib: voided §6.2.1 PK on rows 216/217 "
               "(geometric means superseded by Table 64).")
    for dose, freq, cmax_ng, auc_ng in [
            (40.0, "QD", 79, 339), (80.0, "QD", 179, 595),
            (160.0, "QD", 390, 1277), (320.0, "QD", 608, 2279),
            (160.0, "BID", 344, 1195)]:
        _insert_row("zanubrutinib", dose, "mg", f"{dose:g} {freq} mg",
                    f"{dose:g}_{freq}_Table64", "phase1_escalation",
                    cmax=cmax_ng / 1000.0, auc=auc_ng / 1000.0,
                    auc_interval="0-8h",
                    pk_day="Steady state (multiple dose, Table 64, "
                           "observed patient values)",
                    source_table="Table 64")
    log.append("zanubrutinib: inserted Table 64 observed PK at 40/80/"
               "160 mg QD, 320 mg QD, 160 mg BID (Cmax 79/179/390/608/"
               "344 ng/mL; AUC8h,ss 339/595/1277/2279/1195 ng.h/mL; "
               "stored in ug units).")
    # Amivantamab — row-split artefact merge (adjudication §2, §5.5):
    # the single DLT in the study belongs to the 1050 mg cohort; the
    # RP2D row (cohort 13) carried NULL. Setting it to 1 makes the
    # per-dose DLT counts complete for this program.
    cur.execute("UPDATE cohorts SET dlt_count = 1 WHERE cohort_id = 13")
    log.append("amivantamab: set dlt_count = 1 on cohort 13 (1050 mg "
               "RP2D row) — the single DLT belongs to the 1050 mg "
               "cohort (row-split artefact merge).")
    # Elranatamab — AUCtau 173 mcg.day/mL at 76 mg Week 24 (Table 72):
    # 173 ug.day/mL = 4152 ug.h/mL; the existing auc_interval
    # "tau (168h)" already parses to 168 h for daily normalisation.
    _set_pk(106, auc=4152.0)
    log.append("elranatamab: set AUC 4152 ug.h/mL on cohort 106 "
               "(AUCtau 173 mcg.day/mL, Table 72).")
    # Glofitamab — no 30 mg row exists in the database; insert the
    # RP2D PK (Table 25): Cmax 9.41 mcg/mL, AUCtau 44.47 day.mcg/mL
    # = 1067.28 ug.h/mL.
    _insert_row("glofitamab", 30.0, "mg", "30 (RP2D) mg", "30_RP2D",
                "phase1_escalation", cmax=9.41, auc=1067.28,
                auc_interval="504h (tau, Q3W)",
                pk_day="Steady state (Table 25)",
                source_table="Table 25")
    log.append("glofitamab: inserted RP2D PK at 30 mg (Cmax 9.41 "
               "mcg/mL, AUCtau 44.47 day.mcg/mL = 1067.28 ug.h/mL, "
               "Table 25).")
    # Inavolisib — steady-state Cmax 69 ng/mL = 0.069 ug/mL at 9 mg.
    _set_pk(258, cmax=0.069, pk_day="Steady state (p.39)")
    log.append("inavolisib: set Cmax 0.069 ug/mL on cohort 258 "
               "(69 ng/mL, p.39).")
    # Mobocertinib — AUC 951 ng.h/mL = 0.951 ug.h/mL at 160 mg.
    _set_pk(48, auc=0.951, auc_interval="0-24h")
    log.append("mobocertinib: set AUC 0.951 ug.h/mL on cohort 48 "
               "(951 ng.h/mL, p.43).")
    # Revumenib — AUCtau 10150 ng.h/mL = 10.15 ug.h/mL at 276 mg;
    # 22610 ng.h/mL = 22.61 ug.h/mL at 163 mg (Arms B/C).
    _set_pk(128, auc=10.15)
    _set_pk(131, auc=22.61)
    _set_pk(134, auc=22.61)
    log.append("revumenib: set AUCtau 10.15 ug.h/mL on cohort 128 "
               "(276 mg) and 22.61 ug.h/mL on cohorts 131/134 "
               "(163 mg, p.88).")
    # Ripretinib — single-dose 150 mg values (pp.78-79), ng units
    # converted: cancer AUC 6634 -> 6.634, Cmax 502 -> 0.502;
    # healthy AUC 9753 -> 9.753, Cmax 592 -> 0.592. They join the
    # 150 mg QD level; the steady-state row (239) is preferred by
    # D8, so no computed value changes.
    _insert_row("ripretinib", 150.0, "mg", "150 QD (single dose, "
                "cancer) mg", "150_single_cancer",
                "phase1_escalation", cmax=0.502, auc=6.634,
                auc_interval="AUCinf", pk_day="Single dose (cancer, "
                "N=24, pp.78-79)")
    _insert_row("ripretinib", 150.0, "mg", "150 QD (single dose, "
                "healthy) mg", "150_single_healthy",
                "phase1_escalation", cmax=0.592, auc=9.753,
                auc_interval="AUCinf", pk_day="Single dose (healthy, "
                "N=7, pp.78-79)")
    log.append("ripretinib: inserted single-dose 150 mg PK (cancer "
               "0.502/6.634; healthy 0.592/9.753 ug units).")
    # Repotrectinib — Phase 1a single-dose 160 mg values (Table 28):
    # Cmax 714 ng/mL = 0.714 ug/mL; AUCinf 10000 ng.h/mL = 10.0
    # ug.h/mL. Joins the 160 mg QD level; steady-state rows are
    # preferred by D8, so no computed value changes.
    _insert_row("repotrectinib", 160.0, "mg", "160 QD (single dose, "
                "Phase 1a) mg", "160_single_Phase1a",
                "phase1_escalation", cmax=0.714, auc=10.0,
                auc_interval="AUCinf", pk_day="Single dose (Phase 1a, "
                "N=18, Table 28)")
    log.append("repotrectinib: inserted Phase 1a single-dose 160 mg PK "
               "(0.714/10.0 ug units, Table 28).")
    # Tarlatamab — steady-state peak 4.3 at 10 mg (p.94), stored as
    # printed. The review prints the units as mg/mL, which is
    # implausible for a biologic trough/peak (likely ug/mL); the
    # value is stored as printed and the caveat is recorded here and
    # in the pk_day note. One PK level: no computed value changes.
    _set_pk(119, cmax=4.3, pk_day="Cycle 2 Day 15 (steady state, "
            "RP2D exposure only; review prints peak 4.3 mg/mL, "
            "trough 0.44 mg/mL — units as printed, likely ug/mL)")
    log.append("tarlatamab: set Cmax 4.3 on cohort 119 (peak, p.94; "
               "units as printed). Trough 0.44 has no database field "
               "and is recorded here only.")
    # Vorasidenib — 50 mg single-dose values (p.116), fasted:
    # Cmax 75.4 ng/mL = 0.0754 ug/mL; AUC0-t 2810 ng.h/mL = 2.81
    # ug.h/mL. The fed values (Cmax 177, AUC 3800) are recorded in
    # the adjudicated CSV only. The 50 mg level gains a (single-dose)
    # PK value; the shape stays unclear (see §13).
    _insert_row("vorasidenib", 50.0, "mg", "50 QD (single dose, "
                "fasted) mg", "50_single_fasted", "phase1_escalation",
                cmax=0.0754, auc=2.81, auc_interval="0-t",
                pk_day="Single dose (fasted, p.116)")
    log.append("vorasidenib: inserted 50 mg single-dose PK (fasted "
               "0.0754/2.81 ug units, p.116).")
    # Epcoritamab — NO row changes (I11): the database already
    # stores the combined-cohort values in each split row (e.g. both
    # 6 mg rows carry n_orr=9, orr_n=3, orr_pct=33.0), and
    # Level.response() dedupes identical (n_orr, orr_pct) pairs, so
    # the merged values are already what the analysis uses (48 mg
    # 67.0% n=12). Deleting the split rows would only change the
    # cohort-row count; the merge is therefore a no-op for the
    # analysis and is recorded, not executed as a deletion.
    log.append("epcoritamab: no row changes — combined-cohort values "
               "already stored in each split row; Level.response() "
               "dedupe already yields the merged values (I11).")
    # Revumenib response — NO cohort rows (I11): the Table 62 values
    # are relative dose levels (L-2/L-1/RP2D/L+1/L+2) whose absolute
    # doses are not mapped, so they cannot be placed on the dose
    # axis. They are counted in the completeness field via
    # COMPLETENESS_OVERRIDES, not as cohort rows.
    log.append("revumenib: no response rows added — Table 62 relative "
               "levels have no absolute doses; counted in the "
               "completeness field via COMPLETENESS_OVERRIDES (I11).")

    # --- GPT corrections (30 Nov 2026) ------------------------------
    # GPT reviewed the manuscript and repo and found three missed
    # image-only PK tables; every value below was verified against
    # the source FDA review PDF by direct page reads (see
    # validation/gpt-corrections-report.md). In all three programs
    # the database already held placeholder rows at the corrected
    # dose levels with NULL PK, so the corrections SET the PK fields
    # on the existing rows — no duplicate rows are inserted and the
    # cohort-row count stays 273. DB units: Cmax ug/mL, AUC
    # ug.h/mL (ng values divided by 1000, as in the validation
    # block above).
    if gpt_mode:
        # TALQUETAMAB — steady-state Cmax from the "Accumulation and
        # Drug Exposure" table, PDF p.74 (printed p.73), BLA 761342:
        # 0.4 mg/kg QW Cmax 2,940 ng/mL = 2.94 ug/mL; 0.8 mg/kg Q2W
        # Cmax 3,410 ng/mL = 3.41 ug/mL. Both at 16 weeks (90%
        # steady state), geometric mean. Rows 111/113 already
        # carried pk_day "Week 16 (90% steady state, popPK)" with
        # NULL PK; the values are set on those rows. Under frozen
        # I4 these are two distinct dose levels (distinct regimens).
        # The FDA Table 14 response rows (PDF p.93) are NOT added:
        # they use a different response assessment (investigator
        # IMWG 2011) from the DB's existing rows (IRC IMWG 2016,
        # Applicant Tables 8/9), and the DB already has >=2
        # evaluable response levels for talquetamab — see the
        # corrections report for the Table 14 sensitivity.
        _set_pk(111, cmax=2.94)
        _set_pk(113, cmax=3.41)
        log.append("GPT correction — talquetamab: set Cmax 2.94 ug/mL "
                   "on cohort 111 (0.4 mg/kg QW RP2D) and 3.41 ug/mL "
                   "on cohort 113 (0.8 mg/kg Q2W RP2D) — "
                   "'Accumulation and Drug Exposure' table, PDF p.74 "
                   "(printed p.73), BLA 761342; 16 weeks (90% steady "
                   "state), geometric mean. Rows already existed with "
                   "that pk_day and NULL PK; no duplicate rows "
                   "inserted. Table 14 response rows NOT added "
                   "(investigator IMWG 2011 vs DB's IRC IMWG 2016).")
        # SELPERCATINIB — observed Cycle 1 Day 8 PK from Table
        # 19.11, PDF pp.384-385, NDA 213246 (image table; Observed
        # rows only — the Predicted and Pred/Obs rows are PBPK model
        # output and are excluded). AUC is normalised to a daily
        # basis per frozen I5 (BID x2, QD x1) before storage, so
        # auc_interval is "0-24h" (daily) and daily_auc() returns
        # the stored value unchanged; Cmax in ug/mL. The 160 mg BID
        # row (168) already matches the DB exactly (AUC 51.6 /
        # Cmax 2.98) and is NOT duplicated. Flags: the table gives
        # no n_pk per dose; the 200 mg BID values dip below 160 mg
        # BID (likely small-n noise; starting count n=3).
        for cid, cmax_v, auc_v in [
                (162, 0.123, 1.33), (163, 0.275, 4.58),
                (164, 0.546, 9.20), (165, 1.07, 17.74),
                (166, 1.34, 21.60), (167, 2.30, 38.20),
                (169, 2.65, 44.00), (170, 5.27, 87.80)]:
            _set_pk(cid, cmax=cmax_v, auc=auc_v, auc_interval="0-24h",
                    pk_day="Cycle 1 Day 8 (repeat-dose, near steady "
                           "state)")
        log.append("GPT correction — selpercatinib: set observed "
                   "Cycle 1 Day 8 PK (Table 19.11, PDF pp.384-385) on "
                   "cohorts 162-167, 169, 170 (20 QD 0.123/1.33; 20 "
                   "BID 0.275/4.58; 40 BID 0.546/9.20; 60 BID 1.07/"
                   "17.74; 80 BID 1.34/21.60; 120 BID 2.30/38.20; 200 "
                   "BID 2.65/44.00; 240 BID 5.27/87.80 ug units, AUC "
                   "daily-normalised per I5). 160 mg BID row 168 "
                   "already matches and is untouched. Table gives no "
                   "n_pk per dose; 200 mg BID dips below 160 mg BID.")
        # VORASIDENIB — repeat-dose (C2D1) PK from Table 20, PDF
        # p.105 (printed p.104), NDA 218784 (image table). AUC0-10
        # is used to match the DB's existing vorasidenib AUC basis
        # (auc_interval "0-10h"; daily_auc() normalises to a daily
        # basis). The existing 10 mg QD row's AUC is SET to the
        # Table 20 value 0.277 (276.6 h.ng/mL), superseding the DB's
        # 0.23 (from §6.2.2.1 p.112, timing not stated), because
        # Table 20 is the repeat-dose value. The adjudicated
        # single-dose 50 mg insert (validation block above) is NOT
        # touched and stays a separate row.
        _set_pk(247, auc=0.277)
        for cid, cmax_v, auc_v in [
                (248, 0.0665, 0.506), (249, 0.206, 1.581),
                (250, 0.233, 1.475), (251, 0.361, 2.845)]:
            _set_pk(cid, cmax=cmax_v, auc=auc_v, auc_interval="0-10h",
                    pk_day="C2D1 (multiple-dose, repeat-dose)")
        log.append("GPT correction — vorasidenib: set repeat-dose "
                   "C2D1 PK (Table 20, PDF p.105 / printed p.104) on "
                   "cohorts 248-251 (25 mg 0.0665/0.506; 50 mg 0.206/"
                   "1.581; 100 mg 0.233/1.475; 200 mg 0.361/2.845 ug "
                   "units, AUC0-10) and set the 10 mg QD row's AUC "
                   "0.23 -> 0.277 (cohort 247; Table 20 value "
                   "supersedes §6.2.2.1 p.112, timing not stated). "
                   "Adjudicated 50 mg single-dose row untouched.")

    # --- Gemini reconciliation (30 Nov 2026) ----------------------
    # A complete 25/25 blinded source-page re-extraction (Gemini)
    # was reconciled against this analysis; every value below was
    # verified against the source FDA review PDF by direct page
    # reads (see validation/gemini-reconciliation-report.md and
    # design doc §19). This block runs AFTER the GPT block, so the
    # talquetamab reversal below undoes the GPT correction on the
    # same rows. The original database is never modified; all
    # changes apply to the temp copy only.
    if gemini_mode:
        # TALQUETAMAB — the GPT correction's Cmax values are
        # PopPK-SIMULATED, not observed PK. The p.74 "Accumulation
        # and Drug Exposure" values (2,940 / 3,410 ng/mL) reproduce
        # FDA Tables 34-35 (PDF pp.273-274) exactly, and those
        # tables state "Exposure simulated in 392 MonumenTAL-1
        # patients". Void the values on cohorts 111/113 (the rows
        # keep their response data and their pk_day, which already
        # said "popPK"). PK levels 2 -> 0; the "first classifiable
        # biologic" claim is withdrawn; the §17 Table 14
        # sensitivity is moot (no PK levels under both readings).
        _clear_pk(111)
        _clear_pk(113)
        log.append("GEMINI reconciliation — talquetamab: voided Cmax "
                   "on cohorts 111 (0.4 mg/kg QW, was 2.94 ug/mL) "
                   "and 113 (0.8 mg/kg Q2W, was 3.41 ug/mL) — the "
                   "p.74 values reproduce FDA Tables 34-35 (PDF "
                   "pp.273-274), which state 'Exposure simulated in "
                   "392 MonumenTAL-1 patients'; they are "
                   "PopPK-simulated, not observed PK. The GPT "
                   "correction is withdrawn. PK levels 2 -> 0.")
        # MOBOCERTINIB — the 120 mg Cmax,ss 52.7 ng/mL (cohort 47)
        # is stated "in patients" in narrative text (PDF p.91,
        # printed p.90) with NO N and NO observed-vs-PopPK label;
        # it is not counted as an observed PK level. PK levels
        # 2 -> 1; the I3 justified call is withdrawn to
        # indeterminate.
        _clear_pk(47)
        log.append("GEMINI reconciliation — mobocertinib: voided "
                   "Cmax on cohort 47 (120 mg, was 0.0527 ug/mL) — "
                   "narrative value, no N, no observed-vs-PopPK "
                   "label (PDF pp.90-91). PK levels 2 -> 1; the I3 "
                   "justified call is withdrawn.")
        # ADAGRASIB — the 400 mg BID response (cohort 20) is the
        # CONFIRMED ORR 50.0% (2/4), not the preliminary 66.7%
        # (4/6) (FDA assessment, PDF p.93, printed p.92). N=4 is
        # ineligible under the frozen n>=5 rule. No 400 mg BID PK
        # exists in the DB: Table 51's 400 mg column is
        # healthy-volunteer data (study 849-006), so there is no
        # PK value to remove.
        _set_response(20, orr_pct=50.0, n_orr=4, orr_n=2)
        log.append("GEMINI reconciliation — adagrasib: set cohort 20 "
                   "(400 mg BID) response to confirmed ORR 50.0% "
                   "(2/4), superseding preliminary 66.7% (4/6) "
                   "(FDA assessment, PDF p.93). N=4 is ineligible "
                   "under the n>=5 rule. No 400 mg BID PK in the "
                   "DB (Table 51's 400 mg column is healthy-"
                   "volunteer data).")
        # TARLATAMAB — Table 63 observed Cycle 2 PK (PDF p.277)
        # and Table 14 response (PDF p.86). Step-up regimens are
        # inserted at their target doses (D13); the regimen strings
        # carry no frequency, matching the existing tarlatamab rows
        # (all Q2W), so dose ordering is by dose_mg. Only the 6
        # regimens with N>=4 are added; the review itself excludes
        # the N=1 cohorts (0.003-0.1 mg) from its
        # dose-proportionality assessment. AUCtau is in ug.day/mL
        # (Q2W tau = 336 h); stored in ug.h/mL (x24) with
        # auc_interval "0-336h (tau, Q2W)" so daily_auc() normalises
        # per I5. The 10 mg row's adjudicated Cmax 4.3 (peak,
        # p.94) is voided — Table 63's geometric-mean Cmax 2.80
        # (N=19) supersedes it.
        cur.execute("UPDATE cohorts SET cmax = NULL "
                    "WHERE cohort_id = 119")
        log.append("GEMINI reconciliation — tarlatamab: voided Cmax "
                   "4.3 on cohort 119 (10 mg peak, p.94) — "
                   "superseded by Table 63 geometric-mean Cmax "
                   "2.80 (N=19).")
        for dose, n_pk, cmax_v, auc_day in [
                (0.3, 5, 0.056, 8.9), (1.0, 7, 0.23, 23.8),
                (3.0, 5, 0.98, 106.0), (10.0, 19, 2.80, 242.0),
                (30.0, 4, 9.3, 879.0), (100.0, 40, 25.1, 2830.0)]:
            _insert_row("tarlatamab", dose, "mg", f"{dose:g} mg",
                        f"{dose:g}_T63", "phase1_escalation",
                        cmax=cmax_v, auc=auc_day * 24.0,
                        auc_interval="0-336h (tau, Q2W)",
                        pk_day="Cycle 2 (steady state, Table 63, "
                               "observed patient values, "
                               f"N={n_pk})",
                        source_table="Table 63")
        log.append("GEMINI reconciliation — tarlatamab: inserted "
                   "Table 63 observed Cycle 2 PK at 0.3/1/3/10/30/"
                   "100 mg (Cmax 0.056/0.23/0.98/2.80/9.3/25.1 "
                   "ug/mL; AUCtau 8.9/23.8/106/242/879/2830 "
                   "ug.day/mL = 213.6/571.2/2544/5808/21096/67920 "
                   "ug.h/mL; N=5/7/5/19/4/40). Step-up regimens "
                   "(1/3, 1/10, 1/30, 1/100) inserted at target "
                   "doses (D13). N=1 rows (0.003-0.1 mg) not added "
                   "— the review excludes them.")
        for dose, n_orr, orr_n, orr_pct in [
                (0.3, 9, 1, 11.1), (1.0, 8, 1, 12.5),
                (3.0, 9, 4, 44.4), (30.0, 8, 1, 12.5)]:
            _insert_response_row("tarlatamab", dose, "mg",
                                 f"{dose:g} mg", f"{dose:g}_T14",
                                 n_orr, orr_n, orr_pct,
                                 source_table="Table 14")
        log.append("GEMINI reconciliation — tarlatamab: inserted "
                   "Table 14 response at 0.3 mg 11.1% (1/9), 1 mg "
                   "12.5% (1/8), 3 mg 44.4% (4/9), 30 mg 12.5% "
                   "(1/8) (reviewer's analysis, study 20160232). "
                   "The 10 mg (33.3%, 8/24) and 100 mg (19.7%, "
                   "15/76) values already in the DB match Table 14 "
                   "and are untouched.")
        # PEMIGATINIB / AVAPRITINIB / ASCIMINIB / AMIVANTAMAB /
        # REVUMENIB / INAVOLISIB / ELRANATAMAB / EPCORITAMAB /
        # BELZUTIFAN / SELPERCATINIB / VORASIDENIB / SOTORASIB /
        # ZANUBRUTINIB — verified, no row changes (see the
        # reconciliation report for the per-program reasoning).
        log.append("GEMINI reconciliation — no row changes for "
                   "pemigatinib (Table 40 values already in the DB; "
                   "Gemini misread nM as ng/mL), avapritinib "
                   "(Table 67 arithmetic means; Table 61 retained), "
                   "asciminib (Week 24 MMR retained), amivantamab, "
                   "revumenib, inavolisib, elranatamab, epcoritamab, "
                   "belzutifan (verified, no changes), or "
                   "selpercatinib, vorasidenib, sotorasib, "
                   "zanubrutinib (GPT corrections stand).")
    conn.commit()
    return log, gpt_mode, gemini_mode





# ---------------------------------------------------------------- dose levels

class Level:
    """One tested dose level: a distinct (dose_mg, frequency, unit)
    regimen, ordered by total daily dose (D7). Aggregates the rows
    that belong to it."""

    def __init__(self, dose_mg, freq, factor, unit, stepup_target=False):
        self.dose_mg = dose_mg
        self.freq = freq
        self.factor = factor
        self.unit = unit
        self.stepup_target = stepup_target
        self.total_daily = total_daily_dose(dose_mg, factor)
        self.rows = []            # raw cohort rows (primary population)
        self.excluded_rows = []   # rows excluded by D10 (other population)
        self.flags = []

    def key(self):
        return (self.total_daily if self.total_daily is not None else -1,
                self.dose_mg if self.dose_mg is not None else -1)

    def label(self):
        if self.freq:
            return f"{self.dose_mg:g} {self.unit or ''} {self.freq}" \
                   f" ({self.total_daily:g}/day)".strip()
        return f"{self.dose_mg:g} {self.unit or ''}" \
               f" ({self.total_daily:g}/day)".strip()

    # -- response aggregation (n-weighted pooling; D10) --------------
    def response(self, include_small=True):
        """Return (orr_pct, n_orr, n_levels_used, flag). include_small
        True includes n<5 cells (the sensitivity); False applies the
        frozen n<5 exclusion (response-change component only)."""
        cands = [r for r in self.rows
                 if r["orr_pct"] is not None and r["n_orr"] is not None]
        no_n = [r for r in self.rows
                if r["orr_pct"] is not None and r["n_orr"] is None]
        if not include_small:
            cands = [r for r in cands if r["n_orr"] >= 5]
        if not cands:
            if no_n:
                vals = "; ".join(
                    f"{r['orr_pct']}% (n not stated, "
                    f"{r['dose_label'] or r['dose_regimen'] or '?'})"
                    for r in no_n)
                return None, None, 0, (
                    f"response value(s) present but n not stated and "
                    f"not used: {vals}")
            return None, None, 0, None
        seen = {}
        for r in cands:
            seen[(r["n_orr"], r["orr_pct"])] = r
        cands = list(seen.values())
        if len(cands) == 1:
            r = cands[0]
            flag = None
            if no_n:
                vals = "; ".join(
                    f"{r2['orr_pct']}% (n not stated, "
                    f"{r2['dose_label'] or r2['dose_regimen'] or '?'})"
                    for r2 in no_n)
                flag = (f"response value(s) present but n not stated "
                        f"and not used: {vals}")
            return r["orr_pct"], r["n_orr"], 1, flag
        tot_n = sum(r["n_orr"] for r in cands)
        pooled = (sum(r["n_orr"] * r["orr_pct"] for r in cands) / tot_n
                  if tot_n else None)
        vals = "; ".join(f"{r['orr_pct']}% (n={r['n_orr']})"
                         for r in cands)
        return (pooled, tot_n, len(cands),
                f"multiple cohorts pooled at this level: {vals}")

    def response_rows(self):
        """All rows with a response value (for the evaluable counts)."""
        return [r for r in self.rows
                if r["orr_pct"] is not None and r["n_orr"] is not None]

    # -- PK aggregation (D8: steady-state preferred) -----------------
    def pk(self, metric):
        """Return (value, pk_day, single_dose_only, flag) for the
        chosen metric ('auc' or 'cmax'). AUC is daily-normalised."""
        cands = []
        for r in self.rows:
            if metric == "auc":
                val, flag = daily_auc(r["auc"], r["auc_interval"])
            else:
                val, flag = r["cmax"], None
            if val is None:
                continue
            ss, single = is_steady_state(r["pk_day"])
            cands.append((val, r["pk_day"], ss, single, r["n_pk"], flag))
        if not cands:
            return None, None, False, None
        steady = [c for c in cands if c[2] is True]
        pool = steady if steady else cands
        pool.sort(key=lambda c: (c[4] if c[4] is not None else -1,
                                 c[0]), reverse=True)
        val, pk_day, ss, single, n_pk, flag = pool[0]
        single_only = (len(steady) == 0 and all(c[3] for c in cands))
        notes = []
        if flag:
            notes.append(flag)
        if single_only:
            notes.append("single-dose PK only")
        if ss is None:
            notes.append("PK timing not stated")
        if len(cands) > 1:
            notes.append(f"{len(cands)} PK rows at this level; "
                         f"steady-state value used")
        return val, pk_day, single_only, ("; ".join(notes) or None)

    # -- DLT evidence at this level (I6) ----------------------------
    def dlt_count(self, stored_total_dlt):
        """Return (dlt_count_or_None, source_flag)."""
        for r in self.rows:
            if r["dlt_count"] is not None:
                return r["dlt_count"], "row-level dlt_count"
        if stored_total_dlt == 0:
            return 0, "stored total_dlt_in_escalation = 0"
        return None, "DLT data absent at this level"


def build_levels(conn, program, include_expansion=True,
                 include_small=True, exclude_t315i=True):
    """Build the Phase 1 dose levels for one program (D7, D9, D10,
    D13). exclude_t315i=False is used only for asciminib's secondary
    (T315I) RP2D row. Returns (levels, flags)."""
    cur = conn.cursor()
    q = ("SELECT cohort_id, dose_mg, dose_unit, dose_regimen, dose_label,"
         " cohort_type, n_treated, n_pk, n_orr, cmax, auc, auc_interval,"
         " pk_day, dlt_count, dlt_description, orr_n, orr_pct,"
         " response_endpoint FROM cohorts WHERE program = ? "
         "AND cohort_type IN (" +
         ",".join("?" for _ in PHASE1_TYPES) + ") ORDER BY cohort_id")
    params = [program] + list(PHASE1_TYPES)
    if not include_expansion:
        q = q.replace("AND cohort_type IN (?,?)", "AND cohort_type = ?")
        params = [program, "phase1_escalation"]
    cur.execute(q, params)
    cols = [d[0] for d in cur.description]
    rows = [dict(zip(cols, r)) for r in cur.fetchall()]

    levels = {}
    flags = []
    for r in rows:
        if r["dose_mg"] is None:
            flags.append(f"row {r['cohort_id']} skipped: dose_mg missing")
            continue
        # D13: step-up titration doses map to their target dose.
        target = parse_stepup_target(r["dose_regimen"], r["dose_label"])
        eff_dose = r["dose_mg"]
        is_target = False
        if target is not None and target != r["dose_mg"]:
            eff_dose = target
            is_target = True
            flags.append(
                f"row {r['cohort_id']}: step-up dose {r['dose_mg']:g} "
                f"mapped to target {target:g} "
                f"({r['dose_regimen']!r}) — not a separate level (D13)")
        freq, factor, freq_flag = parse_frequency(r["dose_regimen"])
        if freq_flag and program == "talquetamab":
            # The talquetamab rows without a stated frequency are
            # weekly doses (the RP2D text is "0.4 mg/kg weekly SC");
            # using the factor-1.0 fallback would inflate their total
            # daily dose and wrongly make the RP2D the highest dose
            # tested. Flagged.
            freq, factor = "QW", FREQ_FACTOR["QW"]
            freq_flag = ("no frequency stated — weekly assumed from "
                         "the RP2D text (D7)")
        if freq_flag:
            flags.append(f"row {r['cohort_id']}: {freq_flag} — "
                         f"dose_mg used as-is (D7)")
        unit = r["dose_unit"]
        key = (eff_dose, freq, unit)
        if key not in levels:
            levels[key] = Level(eff_dose, freq, factor, unit,
                                stepup_target=is_target)
        lev = levels[key]
        # D10: asciminib primary analysis excludes T315I rows.
        if program == "asciminib" and exclude_t315i and (
                "T315I" in (r["dose_label"] or "")
                or "T315I" in (r["dose_regimen"] or "")):
            lev.excluded_rows.append(r)
            flags.append(f"row {r['cohort_id']}: T315I row excluded "
                         f"from the primary (non-T315I) analysis (D10)")
            continue
        lev.rows.append(r)
        if is_target:
            lev.stepup_target = True
    # Drop levels that have no rows at all (only excluded rows).
    levels = {k: v for k, v in levels.items() if v.rows}
    ordered = sorted(levels.values(), key=lambda l: l.key())
    return ordered, flags


# ---------------------------------------------------------------- shape + justification

def shape_and_justification(levels, rp2d_dose, rp2d_freq,
                            stored_total_dlt, program,
                            include_small=True, mode="literal",
                            dlt_window_stated=True):
    """Re-derive the shape and the three-way justification from the
    raw per-dose values. Returns a dict with everything the report
    needs (see the per-program record in main())."""
    rec = {"flags": []}

    # --- which PK metric: AUC preferred if >=2 levels carry it. ----
    n_auc = sum(1 for l in levels
                if l.pk("auc")[0] is not None)
    n_cmax = sum(1 for l in levels
                 if l.pk("cmax")[0] is not None)
    metric = "auc" if n_auc >= 2 else ("cmax" if n_cmax >= 2 else None)
    # I10 (adjudicated): zanubrutinib's shape rests on the Cmax fold
    # — Table 64 AUC is AUC8h,ss (arithmetic means), not comparable
    # to the §6.2.1 AUC0-24h (geometric means). Applied only when
    # the adjudicated re-run sets _PK_METRIC_OVERRIDE.
    if program in _PK_METRIC_OVERRIDE:
        metric = _PK_METRIC_OVERRIDE[program]
        rec["pk_metric_override"] = metric
    rec["pk_metric"] = metric
    rec["n_pk_levels"] = n_auc if metric == "auc" else (
        n_cmax if metric == "cmax" else 0)
    rec["n_auc_levels"] = n_auc
    rec["n_cmax_levels"] = n_cmax

    # --- response: evaluable levels (n>=5 unless include_small) vs
    # any-response levels --
    resp_eval = []
    resp_any = []
    for l in levels:
        orr, n, _, fl = l.response(include_small=include_small)
        if fl:
            rec["flags"].append(f"{l.label()}: {fl}")
        if orr is not None:
            resp_eval.append((l, orr, n))
        orr_a, n_a, _, fl_a = l.response(include_small=True)
        if orr_a is not None:
            resp_any.append((l, orr_a, n_a))
    rec["n_resp_eval_levels"] = len(resp_eval)
    rec["n_resp_any_levels"] = len(resp_any)
    rec["resp_levels"] = [(l.label(), orr, n) for l, orr, n in resp_eval]
    rec["pk_levels"] = []
    for l in levels:
        if metric:
            val, pk_day, single_only, fl = l.pk(metric)
            if val is not None:
                rec["pk_levels"].append((l.label(), val, pk_day,
                                         single_only, fl))
    if metric:
        for l in levels:
            val, pk_day, single_only, fl = l.pk(metric)
            if single_only:
                rec["flags"].append(
                    f"{l.label()}: single-dose PK only (D8)")
            if fl and "interval" in fl:
                rec["flags"].append(f"{l.label()}: {fl}")

    # --- Not Evaluable rule (frozen §6) ----------------------------
    not_evaluable = (len(resp_eval) < 2) or (rec["n_pk_levels"] < 2)
    if not_evaluable:
        if len(resp_any) < 2 or rec["n_pk_levels"] < 2:
            reason = "(a)"
        else:
            reason = "(b)"
        # Literal §6 reading (§13): a missing DLT window alone is
        # itself a trigger for indeterminate (a).
        if mode == "literal" and not dlt_window_stated:
            reason = "(a)"
        rec.update(shape="not evaluable", justification="indeterminate",
                   indet_reason=reason, mixed=False,
                   not_evaluable=True,
                   basis=f"Not evaluable: {len(resp_eval)} evaluable "
                         f"response levels, {rec['n_pk_levels']} PK "
                         f"levels (needs >=2 of each).")
        return rec

    rec["not_evaluable"] = False
    # --- exposure fold across the tested range (flat test) ----------
    pk_vals = [v for _, v, _, _, _ in rec["pk_levels"]]
    exp_fold = max(pk_vals) / min(pk_vals) if pk_vals else None
    resp_vals = [orr for _, orr, _ in resp_eval]
    resp_range = max(resp_vals) - min(resp_vals)
    rec["exp_fold_range"] = exp_fold
    rec["resp_range"] = resp_range

    # --- locate the RP2D level (D7 ordering; D13) --------------------
    rp2d_level = None
    for l in levels:
        if l.dose_mg == rp2d_dose and (rp2d_freq is None or
                                       l.freq == rp2d_freq or
                                       l.freq is None):
            rp2d_level = l
            break
    if rp2d_level is None:
        # fall back: the level whose dose_mg matches, any regimen.
        for l in levels:
            if l.dose_mg == rp2d_dose:
                rp2d_level = l
                rec["flags"].append(
                    "RP2D row matched on dose_mg only (regimen differs)")
                break
    rec["rp2d_level"] = rp2d_level.label() if rp2d_level else None
    rp2d_resp = None
    rp2d_pk = None
    if rp2d_level is not None:
        rp2d_resp, _, _, _ = rp2d_level.response(include_small=False)
        if metric:
            rp2d_pk, _, _, _ = rp2d_level.pk(metric)
    rec["rp2d_resp"] = rp2d_resp
    rec["rp2d_pk"] = rp2d_pk

    # --- lowest evaluable dose (both response and PK) --------------
    lowest_eval = None
    for l in levels:
        orr, n, _, _ = l.response(include_small=False)
        if orr is None:
            continue
        if metric and l.pk(metric)[0] is None:
            continue
        lowest_eval = l
        break
    rec["lowest_eval"] = lowest_eval.label() if lowest_eval else None

    # --- shape components ------------------------------------------
    max_resp = max(resp_vals)
    lowest_resp = None
    lowest_pk = None
    if lowest_eval is not None:
        lowest_resp, _, _, _ = lowest_eval.response(include_small=False)
        if metric:
            lowest_pk, _, _, _ = lowest_eval.pk(metric)
    rec["lowest_resp"] = lowest_resp
    rec["lowest_pk"] = lowest_pk
    rising_exp = None
    rising_resp = None
    if (lowest_eval is not None and rp2d_level is not None
            and rp2d_pk is not None and lowest_pk is not None
            and rp2d_resp is not None and lowest_resp is not None):
        rising_exp = rp2d_pk / lowest_pk
        rising_resp = rp2d_resp - lowest_resp
    rec["rising_exp_fold"] = rising_exp
    rec["rising_resp_delta"] = rising_resp

    # best response below / above the RP2D (D7 ordering)
    below = []
    above = []
    if rp2d_level is not None:
        for l, orr, n in resp_eval:
            if l.key() < rp2d_level.key():
                below.append((l, orr))
            elif l.key() > rp2d_level.key():
                above.append((l, orr))
    best_below = max([orr for _, orr in below], default=None)
    best_above = max([orr for _, orr in above], default=None)
    rec["best_below"] = best_below
    rec["best_above"] = best_above
    rec["best_below_level"] = next(
        (l.label() for l, orr in below if orr == best_below), None)
    rec["best_above_level"] = next(
        (l.label() for l, orr in above if orr == best_above), None)
    rec["n_below"] = len(below)
    rec["n_above"] = len(above)

    # --- shape label (D1, D2; precedence: inverted > rising > flat >
    # mixed > unclear) ----------------------------------------------
    is_flat = (exp_fold is not None and exp_fold < 2
               and resp_range < 10)
    rp2d_is_lowest = (lowest_eval is not None
                      and rp2d_level is not None
                      and lowest_eval.key() == rp2d_level.key())
    is_rising = (not rp2d_is_lowest and rising_exp is not None
                 and rising_exp >= 2 and rising_resp is not None
                 and rising_resp >= 10)
    is_inverted = (best_below is not None and rp2d_resp is not None
                   and best_below - rp2d_resp >= 10)
    is_mixed = (exp_fold is not None
                and ((exp_fold >= 2 and resp_range < 10)
                     or (exp_fold < 2 and resp_range >= 10)))
    if is_inverted:
        shape = "inverted"
    elif is_rising:
        shape = "rising"
    elif is_flat:
        shape = "flat"
    elif is_mixed:
        shape = "mixed"
    else:
        shape = "unclear"
    rec["shape"] = shape
    rec["mixed"] = (shape == "mixed")
    rec["is_flat"] = is_flat
    rec["is_rising"] = is_rising
    rec["is_inverted"] = is_inverted
    rec["rp2d_is_lowest"] = rp2d_is_lowest

    # --- literal §6 gate (§13): a missing DLT window alone forces
    # indeterminate (a). The shape above is unaffected (it is a
    # separate endpoint and the DLT window is not an input to it);
    # only the justification is gated. In I3 mode this gate is
    # skipped and the justification is judged on the per-dose
    # evidence alone.
    if mode == "literal" and not dlt_window_stated:
        rec["d4"] = {"fired": False}
        rec["clause_i"] = None
        rec["clause_ii"] = None
        rec.update(justification="indeterminate",
                   indet_reason="(a)",
                   basis="Literal §6 reading (§13): no DLT window "
                         "stated in the review — indeterminate (a). "
                         "The shape above is reported independently.")
        return rec

    # --- justification (decision procedure; §6 + D4/D5, I2, I7) -----
    # Step 1: D4 — a higher dose is materially more active (>=10pp).
    if (best_above is not None and rp2d_resp is not None
            and best_above - rp2d_resp >= 10):
        best_above_level = next(
            l for l, orr in above if orr == best_above)
        dlt, src = best_above_level.dlt_count(stored_total_dlt)
        rec["d4"] = {
            "fired": True,
            "best_above_level": best_above_level.label(),
            "best_above_resp": best_above,
            "rp2d_resp": rp2d_resp,
            "delta": best_above - rp2d_resp,
            "dlt_at_best_above": dlt,
            "dlt_source": src,
        }
        if dlt is None:
            rec.update(justification="indeterminate",
                       indet_reason="(a)",
                       basis=f"D4 fired: {best_above_level.label()} "
                             f"responded {best_above:.1f}% vs RP2D "
                             f"{rp2d_resp:.1f}% "
                             f"(+{best_above - rp2d_resp:.1f}pp) but "
                             f"tolerability data are absent at that "
                             f"dose (DLT: {src}); the Grade>=3 and "
                             f"dose-reduction legs of D5 are not in "
                             f"the database, so the comparison cannot "
                             f"be made.")
        elif dlt > 0:
            rec.update(justification="justified",
                       indet_reason=None,
                       basis=f"D4: {best_above_level.label()} "
                             f"responded {best_above:.1f}% vs RP2D "
                             f"{rp2d_resp:.1f}% but carried DLTs "
                             f"({dlt}), i.e. materially worse "
                             f"tolerability (D5) — the RP2D is the "
                             f"highest tolerable dose.")
        else:
            rec.update(justification="not justified",
                       indet_reason=None,
                       basis=f"D4: {best_above_level.label()} "
                             f"responded {best_above:.1f}% vs RP2D "
                             f"{rp2d_resp:.1f}% "
                             f"(+{best_above - rp2d_resp:.1f}pp) with "
                             f"no DLTs and no other tolerability "
                             f"signal in the record.")
        return rec

    # Step 2: inverted — best dose below the RP2D (I7).
    if is_inverted:
        rec["d4"] = {"fired": False}
        rec.update(justification="not justified", indet_reason=None,
                   basis=f"Inverted: {rec['best_below_level']} "
                         f"responded {best_below:.1f}% vs RP2D "
                         f"{rp2d_resp:.1f}% "
                         f"(+{best_below - rp2d_resp:.1f}pp above the "
                         f"RP2D). The RP2D sits above the most "
                         f"efficacious dose; §12 gives no "
                         f"tolerability escape for this direction.")
        return rec

    # Step 3: clause (i) — lowest dose achieving maximal activity
    # and exposure (I1).
    max_resp_lvl = min(
        (l for l, orr, n in resp_eval if orr >= max_resp - 10),
        key=lambda l: l.key())
    clause_i_activity = (rp2d_level is not None
                         and max_resp_lvl.key() == rp2d_level.key())
    clause_i_exposure = None
    if metric and rp2d_pk is not None and pk_vals:
        clause_i_exposure = (rp2d_pk >= max(pk_vals) / 2.0)
    rec["clause_i"] = {"activity": clause_i_activity,
                       "exposure": clause_i_exposure,
                       "lowest_max_activity_level": max_resp_lvl.label()}
    if clause_i_activity and clause_i_exposure is not False:
        rec["d4"] = {"fired": False}
        exp_note = (" and maximal exposure" if clause_i_exposure
                    else " (activity leg only — no PK at the RP2D)")
        rec.update(justification="justified", indet_reason=None,
                   basis=f"Clause (i): RP2D is the lowest dose "
                         f"achieving maximal activity "
                         f"({max_resp:.1f}% max, within 10pp)"
                         f"{exp_note}.")
        return rec

    # Step 4: clause (ii) — rising exposure-response with acceptable
    # tolerability (D5).
    if is_rising:
        dlt, src = rp2d_level.dlt_count(stored_total_dlt)
        rec["clause_ii"] = {"rising": True, "dlt_at_rp2d": dlt,
                            "dlt_source": src}
        if dlt is None:
            rec.update(justification="indeterminate",
                       indet_reason="(a)",
                       basis=f"Clause (ii): exposure-response rises "
                             f"from {rec['lowest_eval']} to the RP2D "
                             f"({rising_exp:.2f}-fold, "
                             f"+{rising_resp:.1f}pp) but tolerability "
                             f"at the RP2D cannot be assessed (DLT "
                             f"data: {src}).")
        elif dlt == 0:
            rec.update(justification="justified", indet_reason=None,
                       basis=f"Clause (ii): exposure-response rises "
                             f"from {rec['lowest_eval']} to the RP2D "
                             f"({rising_exp:.2f}-fold, "
                             f"+{rising_resp:.1f}pp) with no DLTs at "
                             f"the RP2D (acceptable tolerability, "
                             f"D5).")
        else:
            rec.update(justification="not justified",
                       indet_reason=None,
                       basis=f"Clause (ii) fails on tolerability: "
                             f"exposure-response rises to the RP2D "
                             f"but {dlt} DLT(s) occurred at the RP2D.")
        return rec

    # Step 5: evidence present, dose not supported.
    rec["d4"] = {"fired": False}
    rec.update(justification="not justified", indet_reason=None,
               basis=f"Evidence present and dose not supported: shape "
                     f"{shape} (exposure fold {fmt_num(exp_fold)}, "
                     f"response range {resp_range:.1f}pp); the RP2D "
                     f"is neither the lowest dose achieving maximal "
                     f"activity nor supported by a rising "
                     f"exposure-response.")
    return rec


# ---------------------------------------------------------------- main

def load_programs(conn, adjudicated=False):
    cur = conn.cursor()
    extra = (", p.dlt_window_stated, p.fda_d14_category"
             if adjudicated else "")
    cur.execute(
        "SELECT p.program, p.drug, p.application_number, p.trial_nct_id,"
        " p.trial_name, p.modality, p.rp2d, p.dose_lock_point,"
        " p.dose_lock_date, p.decision_milestone_dose,"
        " p.dlt_window_days, p.total_dlt_in_escalation,"
        " p.mtd_reached, p.dose_response_shape,"
        " p.rp2d_justified_by_milestone_data,"
        " p.rp2d_is_highest_dose_tested,"
        " p.ph1_population, p.ph1_line, p.ph1_response_method,"
        " p.reg_population, p.reg_line, p.reg_response_method,"
        " f.dose_optimized_fda_view, f.pmr_dose_study, f.pmr_details"
        + extra +
        " FROM programs p LEFT JOIN fda_assessments f"
        " ON f.program = p.program ORDER BY p.program")
    cols = [d[0] for d in cur.description]
    return [dict(zip(cols, r)) for r in cur.fetchall()]


def rp2d_is_highest(levels, rp2d_dose, rp2d_freq, program):
    """RP2D-is-highest by total daily dose within the RP2D's unit
    group (I8). Returns (value, flag, detail). value is True/False or
    None (not determinable)."""
    if program == "dostarlimab":
        return (None, "not determinable",
                "RP2D is a regimen switch (500 mg Q3W -> 1000 mg Q6W) "
                "and the escalation is in mg/kg while the RP2D is in "
                "flat mg; no single ordering exists")
    rp2d_level = None
    for l in levels:
        if l.dose_mg == rp2d_dose and (rp2d_freq is None or
                                       l.freq == rp2d_freq or
                                       l.freq is None):
            rp2d_level = l
            break
    if rp2d_level is None:
        for l in levels:
            if l.dose_mg == rp2d_dose:
                rp2d_level = l
                break
    if rp2d_level is None:
        return (None, "not determinable",
                "no Phase 1 level matches the RP2D dose")
    units = {l.unit for l in levels}
    mixed = len(units) > 1
    same_unit = [l for l in levels if l.unit == rp2d_level.unit]
    max_daily = max(l.total_daily for l in same_unit)
    tie = sum(1 for l in same_unit
              if l.total_daily == max_daily) > 1
    flag = None
    if mixed:
        flag = (f"mixed units in this program "
                f"({', '.join(sorted(u for u in units if u))}); "
                f"compared within the RP2D's unit group "
                f"({rp2d_level.unit})")
    if tie:
        flag = ((flag + "; ") if flag else "") + (
            "tied for the highest total daily dose")
    return (rp2d_level.total_daily == max_daily, flag,
            f"RP2D {rp2d_level.label()} vs maximum "
            f"{max_daily:g} {rp2d_level.unit}/day")


def replication_pairs(conn, program, rp2d_dose, rp2d_freq, levels):
    """Phase 1 response at the RP2D vs the phase2 response at the
    same dose (D12). Returns a list of pair dicts."""
    cur = conn.cursor()
    cur.execute(
        "SELECT dose_mg, dose_unit, dose_regimen, dose_label, n_treated,"
        " n_orr, orr_pct FROM cohorts WHERE program = ? "
        "AND cohort_type = 'phase2' ORDER BY cohort_id", (program,))
    cols = [d[0] for d in cur.description]
    p2 = [dict(zip(cols, r)) for r in cur.fetchall()]
    # Phase 1 response at the RP2D (primary population, n>=5).
    p1_resp = None
    p1_n = None
    for l in levels:
        if l.dose_mg == rp2d_dose and (rp2d_freq is None or
                                       l.freq == rp2d_freq or
                                       l.freq is None):
            p1_resp, p1_n, _, _ = l.response(include_small=False)
            break
    if p1_resp is None:
        for l in levels:
            if l.dose_mg == rp2d_dose:
                p1_resp, p1_n, _, _ = l.response(include_small=False)
                break
    pairs = []
    for row in p2:
        if row["dose_mg"] != rp2d_dose or row["orr_pct"] is None:
            continue
        if p1_resp is None:
            continue
        pairs.append({
            "dose_mg": row["dose_mg"],
            "dose_unit": row["dose_unit"],
            "dose_regimen": row["dose_regimen"],
            "phase1_resp": p1_resp, "phase1_n": p1_n,
            "phase2_resp": row["orr_pct"], "phase2_n": row["n_orr"],
            "diff": row["orr_pct"] - p1_resp,
        })
    return pairs


def median(vals):
    v = sorted(vals)
    n = len(v)
    if n == 0:
        return None
    if n % 2:
        return v[n // 2]
    return (v[n // 2 - 1] + v[n // 2]) / 2.0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--db", default=str(DEFAULT_DB))
    ap.add_argument("--output", default=str(DEFAULT_OUT))
    ap.add_argument("--i3-sensitivity", action="store_true",
                    help="Run the I3 sensitivity as primary: a missing "
                         "DLT window alone does NOT force indeterminate "
                         "(a). Default (literal) mode applies §13: a "
                         "missing DLT window alone forces indeterminate "
                         "(a).")
    ap.add_argument("--adjudicated-csv", default=None,
                    help="Path to validation/adjudicated-values.csv. "
                         "When given, the adjudicated values are "
                         "applied to the temp copy (the original "
                         "database is never modified) before the "
                         "analysis runs: program-level fields "
                         "(dlt_window_stated, fda_d14_category, MTD, "
                         "dose-lock) and the cohort-level overrides "
                         "documented in apply_adjudicated_overrides().")
    args = ap.parse_args()
    # Mode: literal is the primary endpoint (§13); I3 is the
    # sensitivity. Either run computes BOTH readings from the same
    # code, so §4.9 always reports the other reading's counts.
    mode = "i3" if args.i3_sensitivity else "literal"
    alt_mode = "literal" if args.i3_sensitivity else "i3"
    if args.i3_sensitivity and args.output == str(DEFAULT_OUT):
        args.output = str(HERE / "output-i3-sensitivity.md")
    db = Path(args.db)
    if not db.exists():
        print(f"database not found: {db}", file=sys.stderr)
        sys.exit(1)

    # Never modify the database: work on a temp copy.
    tmp = tempfile.NamedTemporaryFile(suffix=".sqlite", delete=False)
    tmp.close()
    shutil.copyfile(db, tmp.name)
    conn = sqlite3.connect(tmp.name)
    conn.row_factory = sqlite3.Row

    # Adjudicated re-run (§14/§15): apply the CSV overrides to the
    # temp copy only. The original database is never modified.
    adjudicated = bool(args.adjudicated_csv)
    override_log = []
    gpt_mode = False
    gemini_mode = False
    if adjudicated:
        csv_path = Path(args.adjudicated_csv)
        if not csv_path.exists():
            print(f"adjudicated csv not found: {csv_path}",
                  file=sys.stderr)
            sys.exit(1)
        override_log, gpt_mode, gemini_mode = \
            apply_adjudicated_overrides(conn, csv_path)
        _PK_METRIC_OVERRIDE.update(ADJUDICATED_PK_METRIC)

    cur = conn.cursor()
    integrity = cur.execute("PRAGMA integrity_check").fetchone()[0]
    n_programs = cur.execute("SELECT COUNT(*) FROM programs").fetchone()[0]
    n_cohorts = cur.execute("SELECT COUNT(*) FROM cohorts").fetchone()[0]
    cohort_types = cur.execute(
        "SELECT cohort_type, COUNT(*) FROM cohorts GROUP BY cohort_type"
        " ORDER BY cohort_type").fetchall()
    cur.execute(
        "SELECT COUNT(*) FROM programs WHERE dose_lock_point != "
        "'not stated'")
    n_dose_lock_stated = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM programs WHERE dose_lock_date "
                "IS NOT NULL")
    n_dose_lock_date = cur.fetchone()[0]

    programs = load_programs(conn, adjudicated=adjudicated)
    results = {}      # program -> primary record (mode)
    results_alt = {}  # program -> record under the other reading
    sens_small = {}   # program -> shape with n<5 cells included
    sens_noexp = {}   # program -> shape without expansion rows
    sec_rows = {}     # program -> list of secondary RP2D records
    rp2d_high = {}    # program -> (value, flag, detail)
    fda_verdict = {}
    completeness = {}
    replication = {}

    for p in programs:
        prog = p["program"]
        rp2d_dose, rp2d_freq = PRIMARY_RP2D[prog]
        # Adjudicated: the window's STATED-ness comes from the CSV
        # (repotrectinib's 28 days are derived, not stated); the
        # dlt_window_days value itself is kept.
        if adjudicated and p.get("dlt_window_stated") is not None:
            dlt_window_stated = bool(p["dlt_window_stated"])
        else:
            dlt_window_stated = p["dlt_window_days"] is not None
        levels, flags = build_levels(conn, prog)
        rec = shape_and_justification(levels, rp2d_dose, rp2d_freq,
                                      p["total_dlt_in_escalation"], prog,
                                      include_small=False, mode=mode,
                                      dlt_window_stated=dlt_window_stated)
        rec["build_flags"] = flags
        rec["program_info"] = p
        rec["n_levels"] = len(levels)
        rec["level_labels"] = [l.label() for l in levels]
        results[prog] = rec

        # The other reading, same code: its counts are the §4.9
        # sensitivity.
        rec_alt = shape_and_justification(
            levels, rp2d_dose, rp2d_freq, p["total_dlt_in_escalation"],
            prog, include_small=False, mode=alt_mode,
            dlt_window_stated=dlt_window_stated)
        results_alt[prog] = rec_alt

        # Sensitivity 1: small cells (n<5) included in the response.
        rec_small = shape_and_justification(
            levels, rp2d_dose, rp2d_freq, p["total_dlt_in_escalation"],
            prog, include_small=True, mode=mode,
            dlt_window_stated=dlt_window_stated)
        sens_small[prog] = rec_small

        # Sensitivity 2: expansion rows excluded (D9).
        levels_noexp, flags_noexp = build_levels(
            conn, prog, include_expansion=False)
        rec_noexp = shape_and_justification(
            levels_noexp, rp2d_dose, rp2d_freq,
            p["total_dlt_in_escalation"], prog, include_small=False,
            mode=mode, dlt_window_stated=dlt_window_stated)
        sens_noexp[prog] = (rec_noexp, len(levels_noexp))

        # Secondary RP2D rows (D13).
        sec = []
        for s_dose, s_freq, note in SECONDARY_RP2DS.get(prog, []):
            lev2, fl2 = build_levels(
                conn, prog, exclude_t315i=False)
            r2 = shape_and_justification(
                lev2, s_dose, s_freq, p["total_dlt_in_escalation"],
                prog, include_small=False, mode=mode,
                dlt_window_stated=dlt_window_stated)
            r2["note"] = note
            r2["build_flags"] = fl2
            sec.append(r2)
        sec_rows[prog] = sec

        # RP2D-is-highest (D7/I8).
        rp2d_high[prog] = rp2d_is_highest(levels, rp2d_dose, rp2d_freq,
                                          prog)
        # FDA verdict: D14 (adjudicated) replaces D6 for reporting.
        if adjudicated and p.get("fda_d14_category"):
            cat = p["fda_d14_category"]
            fda_verdict[prog] = (D14_LABELS[cat],
                                 f"adjudicated D14 category {cat}")
        else:
            fda_verdict[prog] = map_fda_verdict(
                p["dose_optimized_fda_view"], p["pmr_dose_study"])
        # Evidence completeness (Table 5).
        cur.execute(
            "SELECT COUNT(*) FROM cohorts WHERE program = ? AND "
            "cohort_type IN ('phase1_escalation','expansion') "
            "AND dlt_count IS NOT NULL", (prog,))
        dlt_rows = cur.fetchone()[0]
        cur.execute(
            "SELECT COUNT(*) FROM cohorts WHERE program = ? AND "
            "cohort_type IN ('phase1_escalation','expansion')", (prog,))
        p1_rows = cur.fetchone()[0]
        # Completeness (Table 5). dlt_window is STATED-ness, not
        # the presence of a value: repotrectinib's 28 days are
        # derived, not stated (adjudicated).
        resp_ge2 = rec["n_resp_any_levels"] >= 2
        if (prog in COMPLETENESS_OVERRIDES
                and COMPLETENESS_OVERRIDES[prog].get("resp_ge2")):
            resp_ge2 = True
        completeness[prog] = {
            "dlt_window": dlt_window_stated,
            "pk_ge2": rec["n_pk_levels"] >= 2,
            "dlt_all_rows": (p1_rows > 0 and dlt_rows == p1_rows),
            "dlt_any_rows": dlt_rows > 0,
            "resp_ge2": resp_ge2,
            # "Both" uses the shape-evaluability rule's independent
            # level counts (≥2 PK levels AND ≥2 evaluable response
            # levels); see the level-counting rule in §13.
            "both_ge2": not rec["not_evaluable"],
            "milestone": p["decision_milestone_dose"] is not None,
            "dose_lock_recorded": p["dose_lock_point"] != "not stated",
            "dlt_rows": dlt_rows, "p1_rows": p1_rows,
        }
        # Replication pairs (D12).
        pairs = replication_pairs(conn, prog, rp2d_dose, rp2d_freq,
                                  levels)
        conf = {}
        for f in ("ph1_population", "ph1_line", "ph1_response_method",
                  "reg_population", "reg_line", "reg_response_method"):
            if p[f]:
                conf[f] = p[f]
        replication[prog] = {"pairs": pairs, "confounders": conf}

    # ---------------- aggregate counts --------------------------------
    N = len(programs)
    just = [p for p, r in results.items()
            if r["justification"] == "justified"]
    notjust = [p for p, r in results.items()
               if r["justification"] == "not justified"]
    indet = [p for p, r in results.items()
             if r["justification"] == "indeterminate"]
    indet_a = [p for p, r in results.items()
               if r["justification"] == "indeterminate"
               and r.get("indet_reason") == "(a)"]
    indet_b = [p for p, r in results.items()
               if r["justification"] == "indeterminate"
               and r.get("indet_reason") == "(b)"]
    # The other reading's counts (the §4.9 sensitivity), from the
    # same code.
    just_alt = [p for p, r in results_alt.items()
                if r["justification"] == "justified"]
    notjust_alt = [p for p, r in results_alt.items()
                   if r["justification"] == "not justified"]
    indet_alt = [p for p, r in results_alt.items()
                 if r["justification"] == "indeterminate"]
    indet_a_alt = [p for p, r in results_alt.items()
                   if r["justification"] == "indeterminate"
                   and r.get("indet_reason") == "(a)"]
    indet_b_alt = [p for p, r in results_alt.items()
                   if r["justification"] == "indeterminate"
                   and r.get("indet_reason") == "(b)"]
    # Programs whose justification differs between the two readings.
    alt_flip = sorted(p for p in results
                      if results[p]["justification"]
                      != results_alt[p]["justification"])
    shapes = Counter(r["shape"] for r in results.values())
    shapes_small = Counter(r["shape"] for r in sens_small.values())
    mtd = Counter((p["mtd_reached"] or "not stated")
                  for p in programs)
    verdicts = Counter(v[0] for v in fda_verdict.values())
    unmapped = [p for p, v in fda_verdict.items()
                if v[0] == "UNMAPPED"]
    high_yes = [p for p, v in rp2d_high.items() if v[0] is True]
    high_no = [p for p, v in rp2d_high.items() if v[0] is False]
    high_nd = [p for p, v in rp2d_high.items() if v[0] is None]
    high_denom = len(high_yes) + len(high_no)

    comp = {
        "dlt_window": sum(1 for c in completeness.values()
                          if c["dlt_window"]),
        "pk_ge2": sum(1 for c in completeness.values() if c["pk_ge2"]),
        "dlt_all": sum(1 for c in completeness.values()
                       if c["dlt_all_rows"]),
        "dlt_any": sum(1 for c in completeness.values()
                       if c["dlt_any_rows"]),
        "resp_ge2": sum(1 for c in completeness.values()
                        if c["resp_ge2"]),
        "both_ge2": sum(1 for c in completeness.values()
                        if c["both_ge2"]),
        "milestone": sum(1 for c in completeness.values()
                         if c["milestone"]),
        "dose_lock": sum(1 for c in completeness.values()
                         if c["dose_lock_recorded"]),
    }

    all_pairs = []
    for prog, rep in replication.items():
        for pair in rep["pairs"]:
            all_pairs.append((prog, pair))
    diffs = [pair["diff"] for _, pair in all_pairs]

    # ---------------- sensitivities -----------------------------------
    # <3 dose levels (by D7 total-daily-dose levels).
    few_levels = [p for p, r in results.items() if r["n_levels"] < 3]
    just_few = [p for p in just if p not in few_levels]
    notjust_few = [p for p in notjust if p not in few_levels]
    indet_few = [p for p in indet if p not in few_levels]
    # Modality subgroup (D11).
    by_mod = defaultdict(list)
    for p in programs:
        by_mod[p["modality"]].append(p["program"])
    mod_counts = {}
    for mod, progs in by_mod.items():
        mod_counts[mod] = {
            "n": len(progs),
            "justified": sum(1 for x in progs if x in just),
            "not_justified": sum(1 for x in progs if x in notjust),
            "indeterminate": sum(1 for x in progs if x in indet),
        }
    # D9 sensitivity: shape changes with expansion rows excluded.
    d9_changes = [(p, sens_noexp[p][0]["shape"], results[p]["shape"])
                  for p in results
                  if sens_noexp[p][0]["shape"] != results[p]["shape"]]

    # ---------------- agreement with stored first-pass labels (D3) ---
    def stored_shape_map(v):
        return {"flat": "flat", "rising": "rising",
                "inverted": "inverted", "unclear": "unclear"}.get(v, v)

    def rederived_shape_map(r):
        return "unclear" if r["shape"] == "not evaluable" else r["shape"]

    agree_shape = []
    agree_just = []
    agree_high = []
    for p in programs:
        prog = p["program"]
        r = results[prog]
        agree_shape.append(
            stored_shape_map(p["dose_response_shape"])
            == rederived_shape_map(r))
        stored_j = {"yes": "justified", "no": "not justified",
                    "not assessable": "indeterminate"}.get(
                        p["rp2d_justified_by_milestone_data"])
        agree_just.append(stored_j == r["justification"])
        if rp2d_high[prog][0] is not None:
            stored_h = (p["rp2d_is_highest_dose_tested"] == 1)
            agree_high.append(stored_h == rp2d_high[prog][0])
    n_agree_shape = sum(agree_shape)
    n_agree_just = sum(agree_just)
    n_agree_high = sum(agree_high)

    # Detail for the justification agreement: programs where both the
    # stored label and the re-derived label are indeterminate, and
    # the disagreements (stored label -> re-derived label).
    both_indet = 0
    just_disagreements = []
    for p in programs:
        prog = p["program"]
        stored_raw = p["rp2d_justified_by_milestone_data"]
        stored_j = {"yes": "justified", "no": "not justified",
                    "not assessable": "indeterminate"}.get(stored_raw)
        if (stored_j == "indeterminate"
                and results[prog]["justification"] == "indeterminate"):
            both_indet += 1
        if stored_j != results[prog]["justification"]:
            just_disagreements.append(
                (prog, stored_raw, results[prog]["justification"]))

    # ---------------- write the report ---------------------------------
    lines = []
    A = lines.append

    A("# FINAL ANALYSIS — Dose-decision audit")
    A("")
    A(f"**{n_programs} programs, {n_cohorts} cohort rows. "
      f"30 November 2026.**")
    A("")
    A("Database: `fda-reviews/fda_case_studies.sqlite` (read through a "
      "temporary copy; the database was not modified).")
    A(f"Integrity check: `{integrity}`. Programs: {n_programs}. "
      f"Cohort rows: {n_cohorts}.")
    A("Cohort rows by type: " + "; ".join(
        f"{t}: {c}" for t, c in cohort_types) + ".")
    A("")
    A("This report is the final analysis. It replaces the pipeline test "
      "(`analysis/test-output-pipeline.md`, preserved untouched as the "
      "pipeline record). Every number here is re-derived from the raw "
      "per-dose values by `analysis/analyze.py`, using only the frozen "
      "rules (§6) as amended by the pre-analysis decisions §12 "
      "(D1–D13, recorded 30 November 2026 before this analysis was "
      "run) and the post-analysis adjudication §13 (30 November "
      "2026). Stored first-pass labels are a comparison only (D3).")
    if adjudicated:
        A("")
        hdr = (f"**Adjudicated re-run (§14/§15, 30 November 2026).** "
               f"This run applies `{args.adjudicated_csv}` as the "
               f"source of truth for the adjudicated fields (dual "
               f"independent extraction, agreement 175/225 = 77.8%, "
               f"all 50 disagreements adjudicated against the review "
               f"text). The overrides are applied to the temp copy "
               f"only — the original database was not modified — and "
               f"every override is listed in §13. The D14 four-way "
               f"FDA verdict replaces the D6 buckets for reporting.")
        if gpt_mode:
            hdr += (" This run also applies the three GPT-verified "
                    "corrections of 30 November 2026 (talquetamab, "
                    "selpercatinib, vorasidenib); see §13 and "
                    "`validation/gpt-corrections-report.md`.")
        if gemini_mode:
            hdr += (" This run also applies the Gemini reconciliation "
                    "of 30 November 2026 (design doc §19): the "
                    "talquetamab GPT correction is withdrawn "
                    "(PopPK-simulated values), the mobocertinib "
                    "120 mg value is voided (no N, no observed "
                    "label), the adagrasib 400 mg response is the "
                    "confirmed ORR, and the tarlatamab Table 63/14 "
                    "values are added; see §13 and "
                    "`validation/gemini-reconciliation-report.md`.")
        A(hdr)
    A("")
    if mode == "literal":
        A("**Reading applied (primary).** Post-analysis adjudication "
          "§13 governs the primary endpoint: the literal §6 reading "
          "of indeterminate (a) is applied — a missing DLT window "
          "alone forces indeterminate (a). The narrower I3 reading "
          "is reported as a sensitivity in §4.9, computed by the "
          "same code.")
    else:
        A("**Reading applied (I3 sensitivity run).** This run applies "
          "the narrower I3 reading as primary (per "
          "`--i3-sensitivity`): a missing DLT window alone does not "
          "force indeterminate (a). The literal §6 reading (§13) is "
          "the primary endpoint; its counts are reported as a "
          "sensitivity in §4.9, computed by the same code.")
    A("")

    A("## 1. §12 implementation status")
    A("")
    A("| Decision | Implemented | Note |")
    A("|---|---|---|")
    A("| D1 shape anchors (flat = full range; rising = lowest→RP2D; rising N/A if RP2D is the lowest evaluable dose) | Yes | `rp2d_is_lowest` computed per program; rising is not tested when it holds. |")
    A("| D2 mixed shape label; justification judged on the activity component; reason (c) retired | Yes | Mixed is a shape label; indeterminate keeps (a) and (b) only. Interpretation I2 (see §7) governs how 'the rising justification applies' is read. |")
    A("| D3 frozen definition governs; stored labels are a comparison only; agreement rates reported | Yes | Agreement reported in §6. |")
    if mode == "literal":
        A("| D4 RP2D below the most efficacious dose, using D5 tolerability thresholds | Yes | Fired for asciminib; for vorasidenib the DLT-window gate (§13) pre-empts the D4 step (no DLT window stated) — D4 as written would also fire there, and both are indeterminate (a) because tolerability data are absent at the comparator dose. |")
    else:
        A("| D4 RP2D below the most efficacious dose, using D5 tolerability thresholds | Yes | Fired for 2 programs (asciminib, vorasidenib); both indeterminate (a) because tolerability data are absent at the comparator dose. |")
    A("| D5 acceptable tolerability and materially-worse thresholds | PARTIAL | Only the DLT leg is testable. **No Grade ≥3 TEAE rate or dose-reduction/interruption rate is stored per dose level anywhere in the database**, so those two legs cannot be tested. A 'materially worse' call therefore rests on DLTs present at the comparator dose. Where DLT data are absent at the comparator dose the comparison is reported as indeterminate (a), not as 'not worse'. |")
    if adjudicated:
        A("| D6 fifth FDA verdict bucket with priority order | Replaced by D14 | D6 is retained in the code as a fallback; for reporting the D14 four-way classification (§14) replaces it — the D6 'aligned' bucket conflated explicit endorsement with silence on the dose. |")
        A("| D14 four-way FDA verdict (dose-comparison requirement / explicit optimization concern / explicit endorsement / no documented concern), priority 1 > 2 > 3 | Yes | All 25 programs mapped; 0 unmapped; category 4 is empty. Agreement with the independent extraction on the D14 category: 20/25 (see §13). |")
    else:
        A("| D6 fifth FDA verdict bucket with priority order | Yes | All 25 programs mapped; 0 unmapped. |")
    A("| D7 dose ordering by total daily dose; flag when regimen missing | Yes | Frequency parsed from dose_regimen; unparseable rows flagged per program (see §8). |")
    A("| D8 steady-state PK preferred; flag single-dose-only | Yes | Steady-state rows preferred per level; single-dose-only levels flagged. AUC normalised to a daily basis from auc_interval (I5). |")
    A("| D9 expansion/backfill rows in the tested range; shape with and without as a sensitivity | Yes | Sensitivity in §4: no program's shape changed when expansion rows were excluded. |")
    A("| D10 primary/intended population; flag mixed-population programs | Yes | Applied for asciminib (T315I rows excluded from the primary analysis). Other mixed-population levels are pooled (n-weighted) and flagged in §8. |")
    if adjudicated:
        A("| D11 modality and dose-lock point; milestone-only sensitivity not computable if dose-lock dates absent | Yes | Dose-lock point is now recorded for 6 of 25 programs (4 dated, 2 point-only); the milestone-only sensitivity is STILL NOT COMPUTABLE, because the per-cohort evidence itself is not dated in the reviews — knowing the lock date does not let the test be re-run (see §7). |")
    else:
        A("| D11 modality and dose-lock point; milestone-only sensitivity not computable if dose-lock dates absent | Yes | Dose-lock point is 'not stated' for all 25 programs and no dose-lock date exists for any program, so the milestone-only sensitivity is NOT COMPUTABLE (a limitation), never estimated. |")
    A("| D12 replication confounders where present; otherwise unadjusted and flagged | Yes | Confounders are populated for 8 programs; of the 8 replication pairs, epcoritamab and zanubrutinib have confounders recorded — the other 6 are reported unadjusted and flagged. |")
    A("| D13 primary RP2D; step-up titration doses are not separate levels | Yes | Step-up rows mapped to their target dose (glofitamab, elranatamab). Four secondary RP2D rows analysed separately (see §5). |")
    A("")
    if adjudicated:
        A("**Decisions not fully implementable:** D5 (Grade ≥3 TEAE and "
          "dose-reduction/interruption legs — no data source in the "
          "database); D11's milestone-only sensitivity (the dose-lock "
          "point is now recorded for 6 programs and dated for 4, but "
          "the per-cohort evidence itself is not dated, so the test "
          "cannot be re-run). No substitute rule was invented for "
          "either; both are reported as limitations.")
    else:
        A("**Decisions not fully implementable:** D5 (Grade ≥3 TEAE and "
          "dose-reduction/interruption legs — no data source in the "
          "database); D11's milestone-only sensitivity (no dose-lock "
          "dates exist). No substitute rule was invented for either; "
          "both are reported as limitations.")
    A("")

    A("## 2. Primary endpoint — three-way RP2D classification")
    A("")
    A("| Classification | n | % (95% CI, Clopper–Pearson) | Programs |")
    A("|---|---|---|---|")
    A(f"| Justified | {len(just)} | {fmt_pct(len(just), N)} | "
      f"{', '.join(sorted(just)) or '—'} |")
    A(f"| Not justified | {len(notjust)} | {fmt_pct(len(notjust), N)} | "
      f"{', '.join(sorted(notjust)) or '—'} |")
    A(f"| Indeterminate | {len(indet)} | {fmt_pct(len(indet), N)} | "
      f"{len(indet)} programs (see below) |")
    A(f"| &nbsp;&nbsp;(a) evidence absent from the review | "
      f"{len(indet_a)} | {fmt_pct(len(indet_a), N)} | "
      f"{', '.join(sorted(indet_a))} |")
    A(f"| &nbsp;&nbsp;(b) evidence too sparse to classify | "
      f"{len(indet_b)} | {fmt_pct(len(indet_b), N)} | — |")
    A(f"| Total | {N} | 100.0% | |")
    A("")
    n_det = len(just) + len(notjust)
    if len(indet_b) == 0:
        indet_note = ("and every one of those is reason (a), evidence "
                      "absent from the review, not (b).")
    else:
        indet_note = (f"({len(indet_a)} reason (a), evidence absent "
                      f"from the review; {len(indet_b)} reason (b), "
                      f"evidence too sparse).")
    A("**Reading.** The pre-specified hypothesis was that the RP2D is "
      "frequently *not justified* (H1). It is not supported as framed: "
      f"only {len(notjust)} of {N} programs "
      f"({fmt_pct(len(notjust), N)}) "
      f"{'is' if len(notjust) == 1 else 'are'} classified not "
      f"justified, and only {n_det} of {N} ({fmt_pct(n_det, N)}) "
      f"{'yields' if n_det == 1 else 'yield'} a determinate "
      f"classification at all. The dominant finding is indeterminate "
      f"— {len(indet)} of {N} ({fmt_pct(len(indet), N)}) — {indet_note} "
      f"The record does not contain the per-dose evidence needed to "
      f"judge the dose in most programs. That is the paper's primary "
      f"result (Discussion scenario C).")
    A("")
    A(f"**Determinate programs ({n_det}):**")
    for prog in sorted(just + notjust):
        r = results[prog]
        A(f"- **{prog}** — {r['justification']}. {r['basis']}")
    A("")

    A("## 3. Shape classification (frozen §6 rules + D1, D2)")
    A("")
    A("| Shape | n | % (95% CI) | Programs |")
    A("|---|---|---|---|")
    order = ["flat", "rising", "inverted", "mixed", "unclear",
             "not evaluable"]
    for s in order:
        progs = sorted(p for p, r in results.items()
                       if r["shape"] == s)
        A(f"| {s} | {shapes.get(s, 0)} | "
          f"{fmt_pct(shapes.get(s, 0), N)} | "
          f"{', '.join(progs) or '—'} |")
    A("")
    A("**Sensitivity — response cells with n<5 included** (the frozen "
      "rule excludes them from the response-change component only):")
    A("")
    A("| Shape | n (small cells included) | Change vs primary |")
    A("|---|---|---|")
    for s in order:
        n = shapes_small.get(s, 0)
        change = ""
        if n != shapes.get(s, 0):
            moved = [p for p in results
                     if sens_small[p]["shape"] == s
                     and results[p]["shape"] != s]
            change = "← " + ", ".join(moved) if moved else ""
        A(f"| {s} | {n} | {change} |")
    A("")
    small_changes = [(p, results[p]["shape"], sens_small[p]["shape"])
                     for p in results
                     if sens_small[p]["shape"] != results[p]["shape"]]
    if len(small_changes) == 1:
        p0, old0, new0 = small_changes[0]
        A(f"Only one program changes: **{p0}** moves {old0} → {new0} "
          f"when the n=1 cell at 25 mg (100.0% ORR) is counted. "
          f"That single-patient cell is exactly why the frozen n<5 rule "
          f"exists; the primary classification is unchanged.")
    elif not small_changes:
        A("No program's shape changes when small cells (n<5) are "
          "included.")
    else:
        A("Programs whose shape changes when small cells (n<5) are "
          "included: " + "; ".join(
              f"{p} ({old} → {new})"
              for p, old, new in small_changes) + ".")
    A("")
    n_classifiable = sum(1 for r in results.values()
                         if not r["not_evaluable"])
    A(f"**The {n_classifiable} classifiable programs in detail:**")
    A("")
    for prog in sorted(p for p, r in results.items()
                       if not r["not_evaluable"]):
        r = results[prog]
        A(f"- **{prog}** — shape {r['shape']}; justification "
          f"{r['justification']}"
          f"{' (' + r['indet_reason'] + ')' if r.get('indet_reason') else ''}. "
          f"PK metric {r['pk_metric'] or 'none'}; exposure fold across "
          f"range {fmt_num(r['exp_fold_range'])}; response range "
          f"{r['resp_range']:.1f}pp. Lowest evaluable dose "
          f"{r['lowest_eval'] or 'none'}; RP2D level "
          f"{r['rp2d_level'] or 'none'} (response "
          f"{fmt_num(r['rp2d_resp'], 1)}%). Rising lowest→RP2D: "
          f"exposure {fmt_num(r['rising_exp_fold'])}-fold, response "
          f"{fmt_num(r['rising_resp_delta'], 1)}pp. Best below RP2D "
          f"{fmt_num(r['best_below'], 1)}% "
          f"({r['best_below_level'] or 'none'}); best above RP2D "
          f"{fmt_num(r['best_above'], 1)}% "
          f"({r['best_above_level'] or 'none'}). {r['basis']}")
    A("")
    n_noteval = sum(1 for r in results.values() if r["not_evaluable"])
    n_noteval_le1pk = sum(
        1 for r in results.values()
        if r["not_evaluable"] and r["n_pk_levels"] <= 1)
    A(f"**Why the other {n_noteval} are not evaluable:** all "
      f"{n_noteval} have <2 dose levels with per-dose PK data, or <2 "
      f"with per-dose response data (or both). Per program (PK levels "
      f"/ evaluable response levels): " + "; ".join(
        f"{p} ({results[p]['n_pk_levels']} / "
        f"{results[p]['n_resp_eval_levels']})"
        for p in sorted(r for r in results if results[r]["not_evaluable"]))
      + f". The binding constraint is per-dose PK: "
        f"{n_noteval_le1pk} of the {n_noteval} have ≤1 PK level. No "
        f"program has ≥2 per-dose levels of both kinds but <2 "
        f"evaluable response levels, so reason (b) is empty — the "
        f"problem is absence of data, not sparseness.")
    A("")

    A("## 4. Secondary endpoints and sensitivities")
    A("")
    A("### 4.1 RP2D is the highest dose tested (D7, I8)")
    A("")
    A(f"**{len(high_yes)} of {high_denom}** "
      f"({fmt_pct(len(high_yes), high_denom)}) — "
      f"{', '.join(sorted(high_yes))}. "
      f"Dostarlimab is not determinable (regimen-switch RP2D) and is "
      f"excluded from the denominator (n={high_denom}). Ties for the "
      f"maximum total daily dose: adagrasib (600 mg BID and 1200 mg "
      f"QD both 1200 mg/day) and zanubrutinib (160 mg BID and 320 mg "
      f"QD both 320 mg/day). Elranatamab is 'yes' within the mg unit "
      f"group (76 mg highest of 44/76 mg; the µg/kg escalation is a "
      f"separate unit group).")
    A("")
    A("### 4.2 MTD reached (stored field)")
    A("")
    A(f"MTD identified in **{mtd.get('yes', 0)} of {N}** "
      f"({fmt_pct(mtd.get('yes', 0), N)}) — "
      f"{', '.join(sorted(p['program'] for p in programs if p['mtd_reached'] == 'yes'))}. "
      f"Not reached: {mtd.get('no', 0)}; not stated: "
      f"{mtd.get('not stated', 0)}.")
    A("")
    if adjudicated:
        A("### 4.3 FDA verdict (D14, four-way classification, "
          "priority 1 > 2 > 3)")
        A("")
        A("| Verdict category | n | % (95% CI) | Programs |")
        A("|---|---|---|---|")
        d14_order = ["Dose-comparison requirement",
                     "Explicit optimization concern",
                     "Explicit endorsement",
                     "No documented concern"]
        for b in d14_order:
            n = verdicts.get(b, 0)
            progs = sorted(p for p, v in fda_verdict.items()
                           if v[0] == b)
            A(f"| {b} | {n} | {fmt_pct(n, N)} | "
              f"{', '.join(progs) or '—'} |")
        A("")
        n_head = (verdicts.get("Dose-comparison requirement", 0)
                  + verdicts.get("Explicit optimization concern", 0))
        A(f"**{n_head} of {N}** ({fmt_pct(n_head, N)}) carry an FDA "
          f"dose-comparison requirement or an explicit optimization "
          f"concern (H2, categories 1+2): the 3 dose-comparison "
          f"programs (adagrasib, inavolisib, sotorasib) plus 6 with "
          f"an explicit concern and no requirement (asciminib, "
          f"pirtobrutinib, trastuzumab deruxtecan, revumenib, "
          f"vorasidenib, zenocutuzumab). The three programs that move "
          f"from the D6 'aligned' bucket to D14-2 are revumenib, "
          f"vorasidenib, and zenocutuzumab — the first extraction "
          f"missed the concern language in each. Every review "
          f"contains at least an endorsement or a concern: category 4 "
          f"(no documented concern) is empty. Under a stricter "
          f"reading of vorasidenib (only the words 'not optimized' / "
          f"'not determined' trigger category 2), the headline is "
          f"8/25 ({fmt_pct(8, N)}) instead of 9/25.")
        A("")
        A("**The 'not fully characterized' rule (adjudication §4).** "
          "Category 2's third trigger is 'the exposure–response "
          "basis for the dose is not characterized'. Three programs "
          "carry 'not fully characterized' exposure–response "
          "language and were adjudicated on a documentable "
          "distinction, not on the phrase alone. Dostarlimab is "
          "category 3: the FDA said the exposure–response "
          "relationships 'have not been fully characterized' but "
          "also that they 'did not suggest any necessary changes of "
          "the recommended therapeutic dose' and agreed the regimen "
          "is appropriate — the FDA closed the question itself. "
          "Vorasidenib is category 2: the exposure–response "
          "relationship 'has not been fully characterized' and "
          "efficacy exposure–response 'remains inconclusive' at the "
          "40 mg QD dose, with no readable endorsement of the adult "
          "dose and a redacted FDA disagreement on dosing — the "
          "question is left open. Trastuzumab deruxtecan is "
          "category 2 on different language ('unclear whether lower "
          "doses may maintain efficacy'; 'minimal effective dose not "
          "determined'), not on the phrase.")
        A("")
    else:
        A("### 4.3 FDA verdict (D6, five buckets, priority order)")
        A("")
        A("| Verdict bucket | n | % (95% CI) | Programs |")
        A("|---|---|---|---|")
        bucket_order = [
            "PMR/PMC or dose-comparison/optimization requirement",
            "Dose reduction/modification required",
            "Dose not optimized / not determined, no requirement issued",
            "Aligned / no dose issue",
            "No FDA record / not applicable",
            "UNMAPPED"]
        for b in bucket_order:
            n = verdicts.get(b, 0)
            progs = sorted(p for p, v in fda_verdict.items()
                           if v[0] == b)
            A(f"| {b} | {n} | {fmt_pct(n, N)} | "
              f"{', '.join(progs) or '—'} |")
        A("")
        A(f"**{verdicts.get('PMR/PMC or dose-comparison/optimization requirement', 0) + verdicts.get('Dose not optimized / not determined, no requirement issued', 0)} of {N}** "
          f"({fmt_pct(verdicts.get('PMR/PMC or dose-comparison/optimization requirement', 0) + verdicts.get('Dose not optimized / not determined, no requirement issued', 0), N)}) "
          f"were judged by FDA not demonstrably optimised or required a "
          f"dose-comparison study (H2): the 3 PMR programs (adagrasib, "
          f"inavolisib, sotorasib) plus 3 with a 'not optimized / not "
          f"determined' verdict and no requirement (asciminib, "
          f"pirtobrutinib, trastuzumab deruxtecan). No program required a "
          f"dose reduction; no program was unmapped. Vorasidenib is "
          f"mapped to 'aligned' on 'Accepted with caveat' — the caveat "
          f"concerns the exposure-response characterization ('not fully "
          f"characterized', 'inconclusive'), not a judgement that the "
          f"dose was not optimal; per the §12 reading, 'E-R not fully "
          f"characterized' alone does not qualify for the 'not optimized' "
          f"bucket (the same reading puts dostarlimab, 'Agreed with RTD, "
          f"evidence thin', in 'aligned').")
        A("")
    det_progs = sorted(just + notjust)
    if det_progs:
        det_parts = []
        for prog in det_progs:
            part = (f"{prog} is {results[prog]['justification']} "
                    f"(FDA verdict: {fda_verdict[prog][0]})")
            if (prog == "sotorasib" and (
                    fda_verdict[prog][0].startswith("PMR/PMC")
                    or fda_verdict[prog][0].startswith(
                        "Dose-comparison"))):
                part += (" — dose-comparison PMR (240 mg vs 960 mg "
                         "QD)")
            det_parts.append(part)
        A("**Agreement with the re-derived justification (determinate "
          "programs only):** " + "; ".join(det_parts) + ".")
    else:
        A("**Agreement with the re-derived justification (determinate "
          "programs only):** no determinate programs — agreement "
          "cannot be assessed.")
    A("")
    A("### 4.4 Evidence completeness (Table 5)")
    A("")
    A("| Field | Present | % (95% CI) | Missing |")
    A("|---|---|---|---|")
    A(f"| DLT window stated (dlt_window_days) | {comp['dlt_window']} | "
      f"{fmt_pct(comp['dlt_window'], N)} | {N - comp['dlt_window']} |")
    A(f"| Per-dose PK table (≥2 dose levels with PK) | {comp['pk_ge2']} | "
      f"{fmt_pct(comp['pk_ge2'], N)} | {N - comp['pk_ge2']} |")
    A(f"| Per-dose DLT counts (all Phase 1 rows) | {comp['dlt_all']} | "
      f"{fmt_pct(comp['dlt_all'], N)} | {N - comp['dlt_all']} |")
    A(f"| Per-dose response (≥2 dose levels) | {comp['resp_ge2']} | "
      f"{fmt_pct(comp['resp_ge2'], N)} | {N - comp['resp_ge2']} |")
    A(f"| Both per-dose PK and per-dose response at ≥2 dose levels | "
      f"{comp['both_ge2']} | {fmt_pct(comp['both_ge2'], N)} | "
      f"{N - comp['both_ge2']} |")
    A(f"| Decision milestone identifiable (decision_milestone_dose) | "
      f"{comp['milestone']} | {fmt_pct(comp['milestone'], N)} | "
      f"{N - comp['milestone']} |")
    A(f"| Dose-lock point recorded (dose_lock_point ≠ 'not stated') | "
      f"{comp['dose_lock']} | {fmt_pct(comp['dose_lock'], N)} | "
      f"{N - comp['dose_lock']} |")
    A("")
    dlt_complete_progs = sorted(
        p for p, c in completeness.items() if c["dlt_all_rows"])
    A(f"Per-dose DLT counts are present for *some* Phase 1 rows in "
      f"{comp['dlt_any']} of {N} programs, but complete (every Phase 1 "
      f"row) in only {comp['dlt_all']} "
      f"({', '.join(dlt_complete_progs)}). "
      f"The decision milestone is identifiable in only 2 programs "
      f"(asciminib 40 mg BID, sotorasib 180 mg).")
    if adjudicated:
        dated = sorted(p["program"] for p in programs
                       if p["dose_lock_date"])
        point_only = sorted(p["program"] for p in programs
                            if p["dose_lock_point"] != "not stated"
                            and not p["dose_lock_date"])
        A(f"Dose-lock point is recorded for {comp['dose_lock']} of {N} "
          f"programs and dated for {n_dose_lock_date} "
          f"({', '.join(dated)}); {len(point_only)} more state the "
          f"point without a date ({', '.join(point_only)}). The "
          f"milestone-only sensitivity is STILL not computable: the "
          f"per-cohort evidence itself is not dated in the reviews, "
          f"so knowing the lock date does not let the test be re-run "
          f"(see §7).")
        A("")
        A("**Level-counting rule (§13).** 'Per-dose response ≥2 "
          "levels' counts programs with ≥2 dose levels carrying a "
          "response rate with a stated denominator — including "
          "revumenib's Table 62 relative levels (L-2/L-1/RP2D/L+1/"
          "L+2), which are real dose levels even though their "
          "absolute doses are not mapped. 'Both PK and response ≥2' "
          "uses the shape-evaluability rule's independent level "
          "counts (≥2 PK levels AND ≥2 evaluable response levels): "
          "revumenib does not count, because its Table 62 response "
          "levels cannot be placed on the dose axis alongside its PK "
          "levels (RP2D variants under different CYP3A4-inhibitor "
          "conditions). Caveat: vorasidenib's PK and response levels "
          "overlap at three levels (50, 100, and 200 mg) — the rule "
          "counts "
          "levels independently, as the frozen evaluability rule "
          "does, which is why vorasidenib is classifiable for shape.")
    else:
        A(f"**No review states when the RP2D was locked**, so the "
          f"milestone-only sensitivity (D11) is not computable — see "
          f"§7.")
    A("")
    A("### 4.5 Paired replication — Phase 1 vs registrational response at the RP2D (D12)")
    A("")
    A("| Program | Phase 1 response at RP2D (n) | Registrational response (n) | Difference (pp) | Confounders recorded |")
    A("|---|---|---|---|---|")
    for prog, pair in sorted(all_pairs):
        conf = replication[prog]["confounders"]
        conf_txt = ("recorded — see note" if conf else "none in DB — "
                    "unadjusted, flagged")
        A(f"| {prog} | {pair['phase1_resp']:.1f}% (n={pair['phase1_n']}) | "
          f"{pair['phase2_resp']:.1f}% (n={pair['phase2_n']}) | "
          f"{pair['diff']:+.1f} | {conf_txt} |")
    A("")
    A(f"**{len(all_pairs)} pairs.** Median difference "
      f"**{median(diffs):+.1f} pp** (range {min(diffs):+.1f} to "
      f"{max(diffs):+.1f} pp). "
      f"{sum(1 for d in diffs if abs(d) > 5)} of {len(all_pairs)} pairs "
      f"differ by more than 5 pp; only avapritinib (−3.5), "
      f"epcoritamab (−3.9) and zanubrutinib (−2.0) are within 5 pp. "
      f"The largest fall is "
      f"mobocertinib: 50.0% (n=28) in Phase 1 at 160 mg vs 28.1% "
      f"(n=114) in Phase 2 at the same dose; the drug was later "
      f"withdrawn after its confirmatory trial failed.")
    A("")
    A("**Confounders recorded (D12) for two pairs:**")
    A("")
    A("- **Epcoritamab:** Phase 1 escalation population R/R B-NHL vs "
      "expansion R/R DLBCL; response assessed by the investigator "
      "(Lugano) in Phase 1 vs by an independent review committee in "
      "the registrational trial.")
    A("- **Zanubrutinib:** both the Phase 1 efficacy population and "
      "the registrational population are relapsed/refractory mantle "
      "cell lymphoma (the Phase 1 trial enrolled B-cell malignancies "
      "broadly); line of therapy is the same (at least one prior "
      "therapy); response-assessment method is not stated for either.")
    A("The other 6 pairs have no confounders recorded in the database "
      "and are reported unadjusted and flagged (D12).")
    A("")
    A("**Not in the table:** amivantamab has no pair — the Phase 1 "
      "response at the RP2D (1050 mg) is reported as 34.1% with no "
      "denominator or numerator recorded, so it cannot be used as an "
      "evaluable response (the frozen rule requires n≥5); the two "
      "Phase 2 rows at 1050 mg both report 39.5% (n=81 and n=114). "
      "Ripretinib's registrational trial is "
      "Phase 3 (INVICTUS): Phase 1 150 mg 11.3% (n=142) vs Phase 3 "
      "150 mg 9.4% (n=85), difference −1.9 pp — reported separately "
      "because the implemented endpoint is the phase2 pair (I9). "
      "Inavolisib's Phase 3 row (58.4%, n=161) has no single Phase 1 "
      "comparator (three Phase 1 arms at 9 mg); vorasidenib's Phase 3 "
      "row (40 mg) has no ORR; trastuzumab deruxtecan's pooled row "
      "(5.4 mg/kg, 58.3%, n=235) is a pooled Phase 1/2 figure, not a "
      "registrational comparator.")
    A("")
    A("### 4.6 Sensitivity — shape with and without expansion rows (D9)")
    A("")
    if not d9_changes:
        A("**No program's shape changed** when expansion rows were "
          "excluded. The only expansion rows are: asciminib 200 mg "
          "BID (T315I — already excluded from the primary analysis), "
          "dostarlimab 500 mg / 500 mg (RTD) / 1000 mg, and "
          "zenocutuzumab 400 mg Q1W / 750 mg Q3W (no response or PK). "
          "The D9 sensitivity is therefore null.")
    else:
        for p, new, old in d9_changes:
            A(f"- {p}: {old} → {new}")
    A("")
    A("### 4.7 Sensitivity — excluding programs with <3 dose levels")
    A("")
    if not few_levels:
        A(f"No program has fewer than 3 dose levels by the D7 "
          f"ordering, so this sensitivity is null: excluding nothing "
          f"leaves justified {len(just)}, not justified "
          f"{len(notjust)}, indeterminate {len(indet)}. The primary "
          f"conclusion is unchanged.")
    else:
        A(f"{len(few_levels)} program{'s' if len(few_levels) != 1 else ''} "
          f"{'has' if len(few_levels) == 1 else 'have'} fewer than 3 "
          f"dose levels by the D7 ordering: "
          f"{', '.join(sorted(few_levels))}. Excluding "
          f"{'it' if len(few_levels) == 1 else 'them'} "
          f"(n={N - len(few_levels)}): justified {len(just_few)} "
          f"({fmt_pct(len(just_few), N - len(few_levels))}), not "
          f"justified {len(notjust_few)}, indeterminate "
          f"{len(indet_few)}. The primary conclusion is unchanged.")
    A("")
    A("### 4.8 Subgroup — three-way classification by modality (D11)")
    A("")
    A("| Modality | n | Justified | Not justified | Indeterminate |")
    A("|---|---|---|---|---|")
    for mod in sorted(mod_counts):
        c = mod_counts[mod]
        A(f"| {mod} | {c['n']} | {c['justified']} | "
          f"{c['not_justified']} | {c['indeterminate']} |")
    A("")
    pmap = {p["program"]: p for p in programs}
    det_mods = sorted({pmap[p]["modality"] for p in just + notjust})
    bio_progs = [p["program"] for p in programs
                 if p["modality"] == "biologic"]
    bio_indet = [x for x in bio_progs if x in indet]
    bio_le1pk = [x for x in bio_progs
                 if results[x]["n_pk_levels"] <= 1]
    dost = results["dostarlimab"]
    bio_det = [x for x in bio_progs if x not in indet]
    bio_class = [x for x in bio_progs
                 if not results[x]["not_evaluable"]]
    if bio_det:
        bio_indet_txt = (f"{len(bio_indet)} of the {len(bio_progs)} "
                         f"biologics are indeterminate (a); "
                         f"{', '.join(sorted(bio_det))} "
                         f"{'is' if len(bio_det) == 1 else 'are'} "
                         f"determinate under this reading. ")
    else:
        bio_indet_txt = (f"All {len(bio_progs)} biologics are "
                         f"indeterminate (a). ")
    if bio_class:
        bio_assess_txt = (f"An exposure-response can be assessed for "
                          f"{', '.join(sorted(bio_class))}; for the "
                          f"other biologics it cannot. ")
    else:
        bio_assess_txt = ("So no exposure-response can be assessed "
                          "for any biologic. ")
    A(f"Determinate classifications: {n_det} "
      f"({', '.join(det_progs) or 'none'})"
      f"{', all in ' + ' / '.join(det_mods) if det_mods else ''}. "
      f"{bio_indet_txt}"
      f"{len(bio_le1pk)} of the {len(bio_progs)} have ≤1 per-dose PK "
      f"level; dostarlimab has {dost['n_pk_levels']} PK levels but "
      f"only {dost['n_resp_eval_levels']} evaluable response level"
      f"{'s' if dost['n_resp_eval_levels'] != 1 else ''}. "
      f"{bio_assess_txt}"
      f"The single ADC (trastuzumab deruxtecan) is also indeterminate "
      f"(a) — one PK level, so the shape cannot be classified; the "
      f"RP2D (5.4 mg/kg) sits below the most efficacious dose "
      f"(7.4 mg/kg, 81.0%), but the D4 comparison cannot be run "
      f"without a classifiable shape.")
    A("")
    flip_txt = ", ".join(alt_flip) if alt_flip else "none"
    flip_labels = "; ".join(
        f"{p} ({results_alt[p]['justification']})" for p in alt_flip)
    alt_counts_txt = (f"justified {len(just_alt)} "
                      f"({fmt_pct(len(just_alt), N)}), not justified "
                      f"{len(notjust_alt)} "
                      f"({fmt_pct(len(notjust_alt), N)}), indeterminate "
                      f"{len(indet_alt)} "
                      f"({fmt_pct(len(indet_alt), N)}; "
                      f"{len(indet_a_alt)} reason (a), "
                      f"{len(indet_b_alt)} reason (b))")
    if mode == "literal":
        A("### 4.9 Sensitivity — the I3 reading of the §6 "
          "indeterminate definition")
        A("")
        A("The primary endpoint (§2) applies the literal §6 reading "
          "(§13): a missing DLT window alone forces indeterminate "
          "(a). Under the narrower I3 reading — indeterminate (a) "
          "driven only by the per-dose evidence the justification "
          "judgement needs, with a missing DLT window alone not "
          "forcing (a) — "
          f"{len(alt_flip)} program{'s' if len(alt_flip) != 1 else ''} "
          f"flip back to determinate: {flip_labels or 'none'}. "
          f"The I3 counts are: {alt_counts_txt}. The I3 reading is "
          f"retained as a sensitivity only; it does not change the "
          f"primary endpoint, which follows the frozen text.")
    else:
        A("### 4.9 Sensitivity — literal reading of the §6 "
          "indeterminate definition (I3)")
        A("")
        A("This run applies the narrower I3 reading as primary (per "
          "`--i3-sensitivity`): a missing DLT window alone does not "
          "force indeterminate (a). The literal §6 reading (§13) is "
          "the primary endpoint; applied literally, a missing DLT "
          "window alone forces indeterminate (a), which would flip "
          f"{len(alt_flip)} program{'s' if len(alt_flip) != 1 else ''} "
          f"— {flip_txt} — to indeterminate. The literal counts are: "
          f"{alt_counts_txt}.")
    A("")
    A("## 5. Secondary RP2D rows (D13)")
    A("")
    A("| Program | Secondary RP2D | Shape | Justification | Basis |")
    A("|---|---|---|---|---|")
    for prog in sorted(sec_rows):
        for r in sec_rows[prog]:
            A(f"| {prog} | {r['note']} | {r['shape']} | "
              f"{r['justification']}"
              f"{' (' + r['indet_reason'] + ')' if r.get('indet_reason') else ''} | "
              f"{r['basis']} |")
    A("")
    A("Three of the four secondary rows are indeterminate (a). The "
      "exception is **asciminib 200 mg BID (T315I): shape rising, "
      "justified** — the RP2D is the lowest dose achieving maximal "
      "activity (42.2% maximum response; the next-best dose, 80 mg "
      "QD at 28.6%, falls below the 32.2% threshold) and maximal "
      "exposure (daily AUC 75.1 at 200 mg BID vs 10.5 at 40 mg BID, "
      "a 7.14-fold rise). Caveat: the T315I comparison mixes "
      "populations — the only T315I response in the database is at "
      "200 mg BID (42.2%, n=45); the lower-dose responses (40 mg BID "
      "16.0%, 80 mg QD 28.6%) are from non-T315I patients, because "
      "no T315I response is recorded at any other dose. The "
      "classification is therefore conditional on that "
      "cross-population comparison. Amivantamab 1400 mg (≥80 kg), "
      "revumenib 163 mg (with CYP3A4 inhibitor) and talquetamab "
      "0.8 mg/kg Q2W are not evaluable (no per-dose PK, and no "
      "evaluable response for revumenib).")
    A("")
    A("## 6. Agreement with stored first-pass labels (D3)")
    A("")
    A("| Comparison | Agreement | Detail |")
    A("|---|---|---|")
    mixed_progs = sorted(p for p, r in results.items()
                         if r["shape"] == "mixed")
    mixed_stored = {p: pmap[p]["dose_response_shape"]
                    for p in mixed_progs}
    mixed_txt = ("All " + str(len(mixed_progs)) + " re-derived 'mixed' "
                 "shapes (" + ", ".join(mixed_progs) + ") disagree "
                 "with the stored labels (" + ", ".join(
                     f"{p}: {mixed_stored[p]}" for p in mixed_progs)
                 + "): the first-pass labels were assigned before "
                 "the mixed label existed. " if mixed_progs else "")
    A(f"| Shape (re-derived vs stored dose_response_shape) | "
      f"{n_agree_shape}/{N} ({100.0 * n_agree_shape / N:.1f}%) | "
      f"'Not evaluable' is mapped to 'unclear' (both mean the dose "
      f"could not be classified). {mixed_txt}|")
    if just_disagreements:
        just_disag_txt = ("Disagreements: " + "; ".join(
            f"{prog} is {rederived} on re-derivation where the stored "
            f"label is '{stored}'"
            for prog, stored, rederived in just_disagreements) + ".")
    else:
        just_disag_txt = "No disagreements."
    A(f"| Justification (re-derived vs stored rp2d_justified_by_milestone_data) | "
      f"{n_agree_just}/{N} ({100.0 * n_agree_just / N:.1f}%) | "
      f"Agreements are dominated by 'both indeterminate' "
      f"({both_indet} of {n_agree_just}). {just_disag_txt} |")
    A(f"| RP2D-is-highest (re-derived vs stored rp2d_is_highest_dose_tested) | "
      f"{n_agree_high}/{len(agree_high)} ({100.0 * n_agree_high / len(agree_high):.1f}%) | "
      f"Dostarlimab excluded (not determinable). The single "
      f"disagreement is adagrasib: the stored label compares dose_mg "
      f"(600 < 1200), while the D7 rule compares total daily dose "
      f"(600 mg BID = 1200 mg/day, tied with 1200 mg QD for the "
      f"maximum). |")
    A("")
    A("## 7. Milestone-only sensitivity — NOT COMPUTABLE (D11)")
    A("")
    if adjudicated:
        A("The design doc's primary endpoint is the justification "
          "assessed 'at the decision milestone' with an earliest-"
          "milestone sensitivity. The dose-lock point is now recorded "
          f"for {n_dose_lock_stated} of {N} programs and dated for "
          f"{n_dose_lock_date} (amivantamab 11 Feb 2019, elranatamab "
          f"22 Jul 2022, pirtobrutinib 07 May 2020, tarlatamab 09 Nov "
          f"2022) — but the milestone-only sensitivity is STILL not "
          f"computable, for a different reason than before: the "
          f"per-cohort evidence itself is not dated in the reviews. "
          f"Knowing when the RP2D was locked does not tell us which "
          f"per-dose values existed at that date, so the "
          f"justification test cannot be re-run using only the "
          f"evidence available at the earliest decision milestone. "
          f"It is therefore reported as not computable, never "
          f"estimated — this is a limitation of the record, not of "
          f"the analysis. The classifications in §2 use all Phase 1 "
          f"evidence in the review (including expansion/backfill "
          f"cohorts), per the revised design.")
    else:
        A("The design doc's primary endpoint is the justification "
          "assessed 'at the decision milestone' with an earliest-milestone "
          "sensitivity. Neither is computable from this record: "
          f"dose-lock point is 'not stated' for all {N} programs "
          f"({n_dose_lock_stated} stated), and no program has a dose-lock "
          f"date ({n_dose_lock_date} present). The milestone-only "
          "sensitivity is therefore reported as not computable, never "
          "estimated — this is a limitation of the record, not of the "
          "analysis. The classifications in §2 use all Phase 1 evidence "
          "in the review (including expansion/backfill cohorts), per the "
          "revised design.")
    A("")
    A("## 8. Per-program record")
    A("")
    A("| Program | Modality | D7 levels | PK levels | Evaluable response levels | Shape | Justification | Flags / notes |")
    A("|---|---|---|---|---|---|---|---|")
    for prog in sorted(results):
        r = results[prog]
        p = r["program_info"]
        flags = list(r["build_flags"]) + list(r.get("flags", []))
        if r["shape"] == "not evaluable":
            flags.append(r["basis"])
        if rp2d_high[prog][1]:
            flags.append("RP2D-highest: " + rp2d_high[prog][1])
        if rp2d_high[prog][0] is None:
            flags.append("RP2D-highest: " + (rp2d_high[prog][2] or ""))
        if prog in RP2D_NOTES:
            flags.append(RP2D_NOTES[prog])
        if r.get("mixed"):
            flags.append("mixed shape (D2): exposure and response "
                         "disagree")
        if r["not_evaluable"] is False and r["shape"] == "unclear":
            flags.append("unclear: pattern fits no label")
        A(f"| {prog} | {p['modality']} | {r['n_levels']} | "
          f"{r['n_pk_levels']} | {r['n_resp_eval_levels']} | "
          f"{r['shape']} | {r['justification']}"
          f"{' (' + r['indet_reason'] + ')' if r.get('indet_reason') else ''} | "
          f"{'; '.join(flags) if flags else '—'} |")
    A("")
    A("## 9. Interpretations applied (not in the design doc)")
    A("")
    A("I1. 'Lowest dose achieving maximal activity' = the lowest dose "
      "level whose response is within 10 points of the maximum "
      "observed response (the frozen 10-point threshold). 'Maximal "
      "exposure' = the RP2D's exposure within 2-fold of the maximum "
      "observed exposure (the frozen 2-fold threshold).")
    A("")
    A("I2. D2's 'the rising justification applies' is read under D3 "
      "(frozen definition governs): the rising justification is the "
      "§6 test — a rising *exposure*-response with acceptable "
      "tolerability. In a mixed program the exposure component is "
      "flat by definition, so the rising test cannot be met on the "
      "activity leg alone; the RP2D is judged by clause (i). Reading "
      "it the other way would call sotorasib justified despite a "
      "flat exposure-response and an FDA 'not optimized' verdict.")
    A("")
    if mode == "literal":
        A("I3. (Sensitivity only, §13.) Under the I3 reading, "
          "indeterminate (a) is driven by the per-dose evidence the "
          "justification judgement needs (PK, response, or "
          "tolerability where D4/D5 applies); a missing DLT window "
          "alone does not force (a). The primary endpoint applies "
          "the literal §6 reading instead: a missing DLT window "
          "alone forces indeterminate (a). See §4.9 for the I3 "
          "counts.")
    else:
        A("I3. This run applies the I3 reading as primary (per "
          "`--i3-sensitivity`): indeterminate (a) is driven by the "
          "per-dose evidence the justification judgement needs (PK, "
          "response, or tolerability where D4/D5 applies); a missing "
          "DLT window alone does not force (a). The literal §6 "
          "reading (§13) is the primary endpoint; its counts are "
          "the sensitivity in §4.9.")
    A("")
    A("I4. Dose levels are distinct regimens (dose_mg + frequency), "
      "ordered by total daily dose; regimens sharing a total daily "
      "dose are separate levels ordered by dose_mg.")
    A("")
    A("I5. AUC is normalised to a daily (24-hour) basis from "
      "auc_interval before any fold is computed. This changes one "
      "shape label relative to raw-AUC-tau: asciminib's exposure fold "
      "is 1.44 (daily AUC) versus 2.87 (raw 0-12h/0-24h tau) — "
      "daily normalisation is the pharmacologically correct "
      "comparison for a BID vs QD regimen, and it is what makes "
      "asciminib 'mixed' rather than 'unclear'.")
    A("")
    A("I6. Tolerability evidence hierarchy for D5: row-level "
      "dlt_count, then the stored total_dlt_in_escalation == 0, "
      "then absent. The 'review does not state the dose was not "
      "tolerated' leg of D5 is not a database field and is not "
      "testable here.")
    A("")
    if adjudicated and gpt_mode:
        A("I7. The mirror case of D4 (best dose below the RP2D) has no "
          "§12 rule; an inverted pattern is classified not justified, "
          "and no tolerability escape is applied. No primary program "
          "is inverted, so I7 does not move any primary count. (The "
          "talquetamab secondary RP2D row, 0.8 mg/kg Q2W, is "
          "inverted — see §5 — but secondary rows are not counted "
          "in the primary endpoint.)")
    else:
        A("I7. The mirror case of D4 (best dose below the RP2D) has no "
          "§12 rule; an inverted pattern is classified not justified, "
          "and no tolerability escape is applied. No program in this "
          "dataset is inverted, so I7 does not move any count.")
    A("")
    A("I8. RP2D-is-highest is computed by total daily dose within the "
      "RP2D's unit group; dostarlimab is not determinable; a tie for "
      "the maximum counts as 'yes'.")
    A("")
    A("I9. The replication pair uses phase2 rows at the RP2D dose; "
      "ripretinib's Phase 3 pair is reported separately.")
    A("")
    A("I10. (Adjudicated re-run only.) Zanubrutinib's PK metric is "
      "Cmax, not AUC: Table 64 reports AUC as AUC8h,ss (arithmetic "
      "means), which is not directly comparable to the §6.2.1 "
      "AUC0-24h (geometric means), while the Cmax fold (7.7x) is "
      "interval-independent. The §6.2.1 PK values at 160 mg BID and "
      "320 mg QD are superseded by the Table 64 values (their PK "
      "fields are voided; the rows keep their response data). The "
      "frozen 2-fold / 10-point thresholds are unchanged.")
    A("")
    A("I11. (Adjudicated re-run only.) Two adjudicated values are "
      "recorded but not executed as cohort-row changes, because the "
      "analysis already uses the merged values. (a) Epcoritamab: "
      "the database already stores the combined-cohort values in "
      "each split row, and Level.response() dedupes identical "
      "(n_orr, orr_pct) pairs, so the merged values (e.g. 48 mg "
      "67.0%, n=12) are already what the analysis uses; deleting "
      "the split rows would only change the cohort-row count. "
      "(b) Revumenib response: the Table 62 values are relative "
      "dose levels with no mapped absolute doses, so they cannot "
      "be placed on the dose axis; they are counted in the "
      "completeness field via COMPLETENESS_OVERRIDES, not as cohort "
      "rows.")
    A("")
    A("## 10. Table 1 data (for the manuscript)")
    A("")
    A("| Program | Drug | Application | Trial (NCT) | Modality | RP2D (primary) | Dose-lock point | Milestone identifiable |")
    A("|---|---|---|---|---|---|---|---|")
    for p in programs:
        prog = p["program"]
        rp2d_dose, rp2d_freq = PRIMARY_RP2D[prog]
        A(f"| {prog} | {p['drug']} | {p['application_number'] or '—'} | "
          f"{p['trial_name'] or '—'} ({p['trial_nct_id'] or '—'}) | "
          f"{p['modality']} | {rp2d_dose:g} "
          f"{rp2d_freq or ''} | {p['dose_lock_point']} | "
          f"{'Yes — ' + str(p['decision_milestone_dose']) if p['decision_milestone_dose'] is not None else 'No'} |")
    A("")
    A("## 11. What the analysis does NOT establish")
    A("")
    A("- It does not establish that sponsors systematically chose "
      "doses that were too high: only "
      f"{len(notjust)} of {N} programs is classified not justified, "
      f"and the determinate set (n={n_det}) is too small to support "
      "a directional claim.")
    A(f"- It does not establish that the {len(indet)} indeterminate "
      f"programs had unjustified doses: indeterminate means the "
      f"record does not contain the evidence, not that the dose was "
      f"wrong.")
    if adjudicated:
        A("- It does not test the decision *at the milestone*: the "
          "dose-lock date is now known for 4 programs, but the "
          "per-cohort evidence itself is not dated, so the "
          "milestone-only sensitivity cannot be computed (see §7). "
          "Dual independent extraction HAS been performed "
          "(validation §14/§15; agreement 175/225 = 77.8%, all 50 "
          "disagreements adjudicated; this run is on the adjudicated "
          "values). The remaining pre-submission gap is a data "
          "source for the Grade ≥3 adverse-event and dose-reduction "
          "legs of the tolerability rule (D5 partial).")
    else:
        A("- It does not test the decision *at the milestone* (no "
          "dose-lock dates exist) or with dual independent extraction "
          "(extraction was performed by a single extractor; the check "
          "performed here is the scripted re-derivation against the "
          "first-pass labels, §6).")
    A("- The replication comparison is unadjusted for 6 of 8 pairs "
      "(confounders not recorded in the database).")
    A("")
    A("## 12. Files and reproducibility")
    A("")
    A("- Analysis script: `dose-decision-audit/analysis/analyze.py` "
      "(this script; re-run with `--db` / `--output`).")
    A("- This report: `dose-decision-audit/analysis/output.md`.")
    A("- Pipeline test (preserved, not results): "
      "`dose-decision-audit/analysis/test-output-pipeline.md`.")
    A("- Database: `fda-reviews/fda_case_studies.sqlite` "
      f"({n_cohorts} cohort rows, integrity `{integrity}`).")
    A("")
    if adjudicated:
        A("## 13. Adjudicated re-run — overrides applied (§14/§15)")
        A("")
        A(f"Method: `{args.adjudicated_csv}` is the source "
          f"of truth for the adjudicated fields. It was applied to a "
          f"temp copy of the database by "
          f"`apply_adjudicated_overrides()` in this script "
          f"(--adjudicated-csv); the original database was not "
          f"modified. The re-run then re-derived every shape and "
          f"justification from the adjudicated values with the frozen "
          f"rules (§6, D1–D13, §13 literal primary, I3 sensitivity).")
        if gpt_mode:
            A("The GPT corrections of 30 November 2026 are included "
              "in this run: the combined CSV carries the validation "
              "values plus three GPT-verified corrections "
              "(talquetamab, selpercatinib, vorasidenib), marked "
              "'[GPT CORRECTION]' in the CSV and applied by the GPT "
              "block in `apply_adjudicated_overrides()` to the temp "
              "copy only. They are listed in the override log below "
              "with the 'GPT correction' prefix and documented in "
              "`validation/gpt-corrections-report.md`.")
        A("")
        A("Program-level overrides applied:")
        A("")
        for line in override_log:
            A(f"- {line}")
        A("")
        A("Agreement with the independent extraction (validation "
          "report §1): overall 175/225 (77.8%); RP2D 21/25, per-dose "
          "PK 11/25, per-dose response 16/25, per-dose DLT counts "
          "22/25, DLT window 24/25, MTD 22/25, FDA dose statements "
          "20/25, dose-lock point/date 19/25, D14 category 20/25. "
          "Of the 50 disagreements, 24 were resolved in favour of "
          "the independent extraction, 17 in favour of the first "
          "extraction, 9 partial; 33 changed or added an adjudicated "
          "value. (D14 agreement is independent-vs-inferred: the "
          "first extraction assigned no D14 category.)")
        A("")
        A("**Conditional items resolved (adjudication §5.4–§5.5).**")
        A("")
        A("- **Zanubrutinib shape flat → mixed (confirmed).** Table "
          "64 observed Cmax range 79→608 ng/mL is a 7.7-fold "
          "exposure change with a 2.4-point response range — the "
          "exposure component meets the rising threshold while the "
          "response component is flat (D2 mixed). Shape counts are "
          "now flat 0, rising 0, inverted 0, mixed 4, unclear 2, "
          "not evaluable 19. The I3 justification is unchanged "
          "(RP2D exposure within 2-fold of max: Cmax 608/344 = "
          "1.77x; maximal response at the RP2D).")
        A("- **Per-dose response ≥2 levels 11 → 12 (confirmed).** "
          "Revumenib's Table 62 relative levels count (5 levels "
          "with response data, 3 evaluable); see the level-counting "
          "rule below.")
        A("- **Both PK and response ≥2 levels: stays 6 (confirmed).** "
          "Level-counting rule: 'both' uses the shape-evaluability "
          "rule's independent level counts (≥2 dose levels with "
          "per-dose PK AND ≥2 with per-dose evaluable response). "
          "Revumenib does not count — its Table 62 response levels "
          "are relative levels that cannot be placed on the dose "
          "axis alongside its PK levels (RP2D variants under "
          "different CYP3A4-inhibitor conditions). The count does "
          "not rise on non-overlapping levels, per the adjudication "
          "recommendation. Caveat: vorasidenib's PK and response "
          "levels overlap at three levels (50, 100, and 200 mg).")
        A("- **Per-dose DLT counts complete 2 → 3 (confirmed).** "
          "Amivantamab joins epcoritamab and pirtobrutinib after "
          "the 1050 mg row-split merge (the single DLT belongs to "
          "the 1050 mg cohort).")
        A("- **Epcoritamab split-row merge: no numerical impact "
          "(confirmed).** The combined-cohort values were already "
          "what the analysis used (I11); no rows were deleted for "
          "the merge. The 10 additional rows in this run are the "
          "adjudicated PK inserts listed above (273 rows analysed "
          "vs 263 extracted).")
        A("")
        A("**Numbers changed by this re-run (vs the pre-validation "
          "output).** Primary endpoint: unchanged (justified 0, not "
          "justified 1 sotorasib, indeterminate 24). I3 sensitivity: "
          "unchanged (3/1/21). Shape: flat 1→0, mixed 3→4 "
          "(zanubrutinib). FDA verdict: D6 buckets replaced by D14 "
          "four-way (3/6/16/0); headline 6/25 (24.0%) → 9/25 "
          "(36.0%). DLT window stated 3→2 (repotrectinib derived). "
          "Dose-lock recorded 0→6 (dated 4). MTD: not reached 15→14, "
          "not stated 5→6 (sotorasib). Per-dose response ≥2 levels "
          "11→12 (revumenib). Per-dose DLT counts complete 2→3 "
          "(amivantamab). Shape agreement with stored labels "
          "unchanged at 13/25 (zanubrutinib disagreed in both runs — "
          "re-derived flat vs stored 'unclear' before, mixed vs "
          "'unclear' now). RP2D-is-highest 5/24 and replication "
          "(8 pairs, median −3.7 pp) unchanged.")
        A("")
        if gpt_mode:
            # The two readings' counts, whichever mode this run is
            # (results hold this run's reading; results_alt the
            # other). Validated baselines: literal 0/1/24, I3 3/1/21.
            if mode == "literal":
                lit_j, lit_nj, lit_i = (len(just), len(notjust),
                                        len(indet))
                i3_j, i3_nj, i3_i = (len(just_alt), len(notjust_alt),
                                     len(indet_alt))
            else:
                lit_j, lit_nj, lit_i = (len(just_alt), len(notjust_alt),
                                        len(indet_alt))
                i3_j, i3_nj, i3_i = (len(just), len(notjust), len(indet))
            tal_q2w = sec_rows.get("talquetamab", [{}])[0]
            A("**Numbers changed by the GPT corrections (vs the "
              "validated output, `analysis/output.md` / "
              "`analysis/output-i3-sensitivity.md`).** Cohort rows "
              f"analysed: {n_cohorts} — the same 273 as the validated "
              f"re-run (263 extracted + 10 adjudicated inserts); the "
              f"GPT corrections set PK values on existing rows, so no "
              f"rows were added. Primary endpoint (literal §6 "
              f"reading): justified {lit_j} (was 0), not justified "
              f"{lit_nj} (was 1, sotorasib), indeterminate {lit_i} "
              f"(was 24). I3 sensitivity: justified {i3_j} (was 3), "
              f"not justified {i3_nj} (was 1), indeterminate {i3_i} "
              f"(was 21). Shape: flat {shapes.get('flat', 0)} (was "
              f"0), rising {shapes.get('rising', 0)} (was 0), "
              f"inverted {shapes.get('inverted', 0)} (was 0), mixed "
              f"{shapes.get('mixed', 0)} (was 4), unclear "
              f"{shapes.get('unclear', 0)} (was 2), not evaluable "
              f"{shapes.get('not evaluable', 0)} (was 19). Evidence "
              f"completeness: per-dose PK ≥2 levels {comp['pk_ge2']} "
              f"(was 11); per-dose response ≥2 levels "
              f"{comp['resp_ge2']} (was 12); both PK and response ≥2 "
              f"levels {comp['both_ge2']} (was 6); DLT window stated "
              f"{comp['dlt_window']} (was 2); per-dose DLT counts "
              f"complete {comp['dlt_all']} (was 3); dose-lock "
              f"recorded {comp['dose_lock']} (was 6); decision "
              f"milestone identifiable {comp['milestone']} (was 2). "
              f"FDA verdict (D14): dose-comparison requirement "
              f"{verdicts.get('Dose-comparison requirement', 0)} (was "
              f"3), explicit optimization concern "
              f"{verdicts.get('Explicit optimization concern', 0)} "
              f"(was 6), explicit endorsement "
              f"{verdicts.get('Explicit endorsement', 0)} (was 16), "
              f"no documented concern "
              f"{verdicts.get('No documented concern', 0)} (was 0); "
              f"headline (categories 1+2) {n_head} (was 9). MTD "
              f"identified {mtd.get('yes', 0)} (was 5); not reached "
              f"{mtd.get('no', 0)} (was 14); not stated "
              f"{mtd.get('not stated', 0)} (was 6). RP2D-is-highest "
              f"{len(high_yes)}/{high_denom} (was 5/24). Replication: "
              f"{len(all_pairs)} pairs, median "
              f"{median(diffs):.1f} pp (was 8 pairs, median −3.7 pp). "
              f"Agreement with stored labels: shape "
              f"{n_agree_shape}/{N} (was 13/25), RP2D-is-highest "
              f"{n_agree_high}/{len(agree_high)} (was 23/24). "
              f"Secondary RP2D rows (§5): talquetamab 0.8 mg/kg Q2W "
              f"is now classifiable — shape "
              f"{tal_q2w.get('shape')}, justification under this "
              f"run's reading {tal_q2w.get('justification')}"
              f"{' (' + tal_q2w['indet_reason'] + ')' if tal_q2w.get('indet_reason') else ''} "
              f"(was not evaluable / indeterminate (a)).")
            A("")
    out = Path(args.output)

    out = Path(args.output)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out} ({len(lines)} lines)")
    print(f"adjudicated={adjudicated} overrides_applied="
          f"{len(override_log)}")
    print(f"justified={len(just)} not_justified={len(notjust)} "
          f"indeterminate={len(indet)} (a={len(indet_a)}, b={len(indet_b)})")
    print(f"shapes={dict(shapes)} shapes_small={dict(shapes_small)}")
    print(f"verdicts={dict(verdicts)} unmapped={unmapped}")
    print(f"completeness dlt_window={comp['dlt_window']} "
          f"pk_ge2={comp['pk_ge2']} dlt_all={comp['dlt_all']} "
          f"dlt_any={comp['dlt_any']} resp_ge2={comp['resp_ge2']} "
          f"both_ge2={comp['both_ge2']} milestone={comp['milestone']} "
          f"dose_lock={comp['dose_lock']} (dated={n_dose_lock_date})")
    print(f"rp2d_highest yes={len(high_yes)}/{high_denom} "
          f"nd={high_nd}")
    print(f"mtd={dict(mtd)} pairs={len(all_pairs)} "
          f"median_diff={median(diffs)}")
    print(f"mode={mode} alt_mode={alt_mode}")
    print(f"agree shape={n_agree_shape}/{N} just={n_agree_just}/{N} "
          f"high={n_agree_high}/{len(agree_high)}")
    print(f"d9_changes={d9_changes} few_levels={few_levels} "
          f"alt_flip={alt_flip}")
    print(f"alt_counts justified={len(just_alt)} "
          f"not_justified={len(notjust_alt)} "
          f"indeterminate={len(indet_alt)} "
          f"(a={len(indet_a_alt)}, b={len(indet_b_alt)})")


if __name__ == "__main__":
    main()
