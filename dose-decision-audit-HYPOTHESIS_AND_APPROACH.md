# Was the Dose Justified?

## Hypothesis and Approach — A Per-Cohort Audit of Dose Selection in FDA Reviews of Approved Oncology Drugs

**Working title:** *Was the dose justified? A per-cohort audit of dose
selection in FDA reviews of approved oncology drugs*

**Status:** Draft, 29 November 2026 (revised — primary claim reframed to
evidentiary justification; three-way classification; freeze added;
decision-milestone, shape, FDA-verdict, and replication edge cases
locked)

---

## 1. Hypothesis

**Primary hypothesis.** In approved oncology drugs, the recommended Phase 2
dose (RP2D) carried into registrational trials is frequently not justified
by the per-cohort Phase 1 evidence available at the decision milestone.
The claim is about evidentiary justification, not about the direction of
the dose. A dose selection can be scientifically unjustified, poorly
documented, or simply uncertain — those are three different findings, and
the analysis does not collapse them.

Where the dose is not justified, it is commonly the highest dose tested
or the highest tolerated dose rather than the lowest dose achieving
maximal activity — but that pattern is a finding to be measured, not an
assumption of the study. The study tests whether the evidence supported
the dose; it does not assume sponsors systematically chose doses that
were too high.

**Secondary hypotheses.**

- **H2 — FDA agrees.** The FDA's own assessment concludes the dose is not
  demonstrably optimized, or requires a dose-comparison study, in a
  substantial fraction of programs.
- **H3 — The decision cannot be audited from the record.** Per-cohort
  evidence sufficient to justify the RP2D is frequently absent from the
  regulatory review itself — the dose-limiting toxicity window is not
  stated, or no per-dose pharmacokinetic table exists — so the decision
  cannot be reconstructed from the documents that approved the drug.
- **H4 — The escalation signal does not replicate.** The Phase 1
  per-dose response at the RP2D overestimates the registrational
  response at the same dose: small-n escalation signals do not survive
  larger, less selected populations.

## 2. Central question

*Was the dose carried into registrational trials justified by the
per-cohort Phase 1 evidence available when it was chosen — and if not,
what decided it?*

The paper is organized around four questions:

1. **Was the selected dose supported by Phase 1 evidence?** — Primary.
   The three-way classification in §6 (justified / not justified /
   indeterminate).
2. **Was the dose actually optimized, or was it simply the highest dose
   tested?** — Supporting analysis. Dose-response shape, whether the
   RP2D is the highest dose tested, whether an MTD was identified.
3. **Could an independent reviewer reconstruct and audit the
   dose-selection rationale?** — Evidence-quality analysis. Evidence
   completeness, and the indeterminate category split by reason (H3).
4. **Did regulatory feedback and subsequent clinical evidence support or
   challenge the original decision?** — External corroboration. The
   FDA's verdict and dose-comparison requirements (H2), and the Phase 1
   vs registrational replication (H4).

## 3. Why this question

Oncology dose-finding inherited the maximum-tolerated-dose (MTD)
paradigm from cytotoxic chemotherapy, where more drug meant more tumor
kill up to the limit of tolerability. For targeted agents and
immunotherapies, effects plateau at lower exposures while chronic,
low-grade toxicity accumulates — so the MTD is frequently not the
optimal dose. The FDA's Project Optimus (launched 2021) and its August
2024 final guidance on oncology dosage were created for exactly this
reason, and the FDA oncology leadership's NEJM perspective made the case
with sotorasib: approved at 960 mg daily although early data showed
similar exposure and activity at 240 mg, with a randomised post-marketing
comparison required as a condition of approval.

What has not been done is a systematic audit of the dose decision itself,
drug by drug, from the per-cohort evidence. The closest published work
counts regulatory actions without examining the evidence behind them: a
2025 audit of 218 new molecular entities approved 2018–2022 found 28
(13%) had dose modifications or post-marketing assessments, 20 of them
downward — but across all therapeutic areas, and without extracting any
per-dose data. An ASCO abstract on 22 oncology biologics found 17 of 22
(77%) never identified an MTD in first-in-human trials, and that dose
justification rested on receptor occupancy, biomarkers, and early activity
— but it is an abstract, biologics only, and descriptive. A 2024 review
of exposure-response analyses covers 12 antibody-drug conjugates only.

The nearest competitor is Op 't Hoog et al., *Lancet Oncology* 2024: a
review of dose-selection rationale for 31 anticancer drugs approved
January 2020–June 2023, which found dose selection adequately justified
for only 9/31 (29%) and 20/31 (65%) candidates for dose optimization. It
judges justification from the published record. This audit differs in four
ways: per-cohort extraction from the FDA reviews rather than the published
record; dose-response shape classification with pre-specified rules; the
decision-milestone justification test; and the FDA's own verdict as an
endpoint. The introduction states this distinction explicitly.

This audit does that, across small molecules, biologics, and
antibody-drug conjugates, using the regulatory record — because the
published literature rarely reports per-cohort Phase 1 data, the FDA
multidisciplinary review is the primary source in which the per-dose
evidence exists at all.

## 4. The decision milestone

The dose decision is judged against the evidence available at the
**decision milestone**, defined functionally, not by a cohort label:
*completion of the earliest protocol-defined repeat-dose cohort that
provides sufficient exposure, pharmacodynamic, and safety observation to
assess whether the investigational drug has a scientifically credible path
toward its intended pharmacological effect.* In most programs this is the
first multiple-ascending-dose (MAD) cohort — but the definition does not
depend on a cohort being called "MAD".

"Sufficient" is operationalised per pillar: exposure = repeat-dose
pharmacokinetics adequate to characterise exposure (Cmax/AUC at or near
steady state, or after at least three half-lives of repeat dosing)
reported; pharmacodynamics = a prespecified pharmacodynamic or biomarker
assessment with results reported; safety = the protocol's
dose-limiting-toxicity observation window elapsed. The milestone is the
earliest cohort where all three are present. The question asked at the
milestone is: did the evidence then available support the dose that was
chosen?

**Dose lock.** The justification test uses the evidence available when
the RP2D was locked for the registrational trial — including expansion or
backfill cohorts reported by that point — not only the earliest escalation
cohort. The decision milestone defined above is the earliest point at
which a sufficient evidence package existed; the dose-lock point may be
later. For each program the dose-lock point is recorded (locked at end of
escalation vs locked after expansion/backfill), and the evidence base for
the justification test is everything per-cohort available at lock. A
sensitivity analysis (§7) re-runs the justification test using only the
evidence available at the earliest decision milestone.

## 5. Study design

**Population.** Approximately 20 FDA-approved oncology drugs (new
molecular entities and biologics, approvals roughly 2019–2024), each with
an FDA multidisciplinary review carrying Phase 1 dose-escalation data.
Sampling frame: the FDA's list of approved oncology drugs in the window.
Inclusion: a multidisciplinary review is available and contains
per-dose or per-cohort Phase 1 data. Exclusion: no multidisciplinary
review exists (e.g., approvals before the format was adopted, where only
separate discipline reviews exist), or the review contains no
per-cohort data.

**Data source.** FDA multidisciplinary reviews (Drugs@FDA), including
the clinical pharmacology review, the clinical review, and the
applicant's and FDA's positions on dose. For each program the review is
the unit of record; every extracted value carries its table or section
and page.

**Extraction (per program).** Dose levels tested with subjects per
cohort; pharmacokinetics per dose (Cmax, AUC, day, fed/fasted state);
dose-limiting toxicities per dose (count and description); response per
dose (objective response rate with n and 95% confidence interval where
reported); the RP2D and the rationale as stated; the FDA's assessment of
dose optimisation and any post-marketing requirement for a
dose-comparison study; trial design (3+3, Bayesian logistic regression,
BOIN, or other); the DLT observation window; whether an MTD was
identified; the dose-lock point and whether expansion/backfill data were
available at lock; for the paired replication, the patient population,
line of therapy, and response-assessment method for both the Phase 1 and
registrational cohorts.

**Quality control.** Two independent extractors for the key fields
(per-dose PK, per-dose response, per-dose DLTs, RP2D, FDA verdict),
disagreements adjudicated, agreement reported. Endpoints and
shape-classification rules are frozen before analysis begins (§11).

**Completeness first.** Before any conclusions are drafted, the audit
reports which fields are populated vs missing across all ~20 programs.
Missing per-dose PK tables, unstated DLT windows, and <5-subject cohorts
are reported as structured audit findings, not filled in with estimates.

## 6. Endpoints (pre-specified)

**Primary endpoint.** The three-way classification of each program's RP2D
against the per-cohort evidence available at the decision milestone:

- *Justified* — the RP2D is the lowest dose achieving maximal activity
  and exposure within the tested range, or a higher dose is supported by
  a rising exposure-response with acceptable tolerability.
- *Not justified* — the evidence present in the record shows the dose
  was not supported: the exposure-response is flat and the RP2D sits
  above the plateau, or the RP2D is the highest dose tested without a
  rising exposure-response.
- *Indeterminate* — the record does not contain the per-dose evidence
  needed to judge, split by reason: (a) evidence absent from the review
  (no per-dose pharmacokinetic table, no per-dose response, or no DLT
  window stated); (b) evidence too sparse to classify (per-dose cells
  too small under the n<5 rule).

The three categories are reported as proportions with exact 95%
confidence intervals. The primary result is the proportion *not
justified*; the proportion *indeterminate* is reported alongside it,
never folded into either of the other two categories. A dose is never
called unjustified because its evidence is missing — absence of evidence
is indeterminate, not a finding against the dose.

**Secondary endpoints.**

- **Dose-response shape, per program** — flat / rising / inverted /
  unclear, classified by pre-specified rules:
  - *Flat:* less than a 2-fold change in steady-state exposure (AUC or
    Cmax) and less than a 10-percentage-point change in response rate
    across the tested dose range.
  - *Rising:* exposure increases at least 2-fold and response rate
    increases at least 10 points from the lowest dose to the RP2D.
  - *Inverted:* the highest response rate occurs at a dose below the
    RP2D, by at least 10 points.
  - *Unclear:* insufficient per-dose data to classify.
  - Doses with fewer than 5 subjects for response are excluded from the
    response-change component only; the exposure-change component uses
    all dose levels with pharmacokinetic data. A program is Not
    Evaluable for shape if fewer than two dose levels have evaluable
    response (n≥5) or fewer than two dose levels have pharmacokinetic
    data. The classification is reported with and without the small
    cells (sensitivity).
- **RP2D is the highest dose tested** (proportion).
- **MTD identified in escalation** (proportion).
- **FDA verdict** (mutually exclusive buckets): Aligned / no dose issue;
  PMR/PMC or dose-comparison/optimization requirement; dose
  reduction/modification required; no FDA record / not applicable.
- **Evidence completeness** (proportions): DLT window stated; per-dose
  pharmacokinetic table present; per-dose DLT counts present.
- **Replication** (paired, where both available): Phase 1 response rate
  at the RP2D vs registrational response rate at the same dose, with the
  patient population, line of therapy, and response-assessment method
  logged for both cohorts so a shift is not misattributed solely to dose
  selection.

## 7. Analysis plan

This is a descriptive audit. Proportions are reported with exact
(Clopper–Pearson) confidence intervals; no superiority testing is
performed — the audit estimates rates. Shape classification is performed
by two independent reviewers with adjudication, and agreement is
reported. Sensitivity analyses: excluding programs with fewer than three
dose levels; subgroup by modality (small molecule, biologic,
antibody-drug conjugate); the justification test re-run using only
evidence available at the earliest decision milestone (stricter test) vs
at dose lock (primary). The 2025 all-NME benchmark (13% of approvals
with dose actions, 9.2% downward) is reported as external context, not
as a comparator. No multivariable modelling — the sample is approximately
20 programs. All limitations are stated alongside the results, not
after them. The study is framed throughout as a pre-specified ~20-program
audit with explicit selection and publication-bias caveats, not as a
population-wide prevalence estimate.

## 8. What would falsify it

- The RP2D is justified by the decision-milestone data in most
  programs.
- The dose-response is rising in most programs, with the RP2D at the
  point where exposure and activity are still increasing.
- An MTD is identified in most escalations, and the RP2D sits at or
  below it with exposure-response support.
- The FDA's verdict is that the dose is optimized in most programs,
  with no dose-comparison requirements.
- Phase 1 per-dose response replicates the registrational response at
  the same dose.

Any of these would weaken or refute the hypothesis — and would itself be
a publishable result, since it would show the current paradigm works
from the per-cohort record.

## 9. Limitations (owned, not hidden)

- **Approved drugs only.** Failed programs' dose decisions are invisible
  in this record — the audit describes winners, and survivorship bias
  is stated wherever a rate is reported.
- **Approximately 20 programs.** Proportions carry wide confidence
  intervals; the audit estimates rates, it does not prove them.
- **Reviews vary.** Per-cohort detail differs by drug, era, and review
  format. Absence of a table in the review is not proof the data were
  never collected.
- **Small per-dose cells.** Low doses frequently have 1–6 subjects, so
  shape classification is noisy; the small-n rule is applied and the
  classification is reported with and without small cells.
- **The record, not the sponsor's data.** The audit judges the decision
  from the review record. The sponsor may have held data the review
  does not show.
- **Descriptive.** The audit establishes the pattern of dose decisions;
  it does not establish why sponsors chose as they did.

## 10. What it contributes

- The first per-cohort audit of dose decisions across drug classes,
  from the regulatory record rather than the published literature.
- A dose-response shape classification per drug, with pre-specified
  rules and the per-dose numbers behind each classification.
- A milestone-justification test: was the chosen dose supported by the
  evidence available when it was chosen?
- The FDA's own verdict as an endpoint — an independent assessment,
  not the authors' judgement.
- An evidence-completeness audit: whether the decision can even be
  reconstructed from the documents that approved the drug.

**Target journals.** Clinical Pharmacology & Therapeutics (which
published the 2025 dose-determinations audit); Therapeutic Innovation &
Regulatory Science; Clinical Cancer Research.

## 11. Freeze — definitions set before results

The definitions and classification rules in this document were frozen on
29 November 2026, before any expanded-dataset results were examined. The
thresholds for flat, rising, and inverted dose-response (§6) were set from
first principles, not from any observed pattern. Data collection on
additional programs was already in progress when this document was
written; the per-program classifications produced during that collection
are a first pass only. Before any analysis, every classification is
re-derived from the raw per-dose values using the rules in §6, and the
first-pass labels are compared against the re-derived labels as a check,
not used as results. No threshold is set or adjusted after seeing a
dose-response pattern.

## 12. Pre-analysis decisions — 30 November 2026

Decisions recorded before the real analysis on the completed database.
They resolve cases the frozen design left undefined. They follow from the
logic of the frozen definitions; they were not chosen to favor any outcome.
The pipeline test on the incomplete 17-program database identified the
undefined cases — it is not a result and played no role in choosing any
threshold.

- **D1 — Shape anchors.** Flat is evaluated across the full tested dose
  range; rising is evaluated from the lowest evaluable dose to the RP2D.
  If the RP2D is the lowest evaluable dose, rising is Not Applicable
  (cannot be rising by construction); the program can still be flat,
  inverted, or mixed.
- **D2 — Mixed patterns.** A new shape label, *mixed*: exposure and
  response disagree (one meets its rising threshold, the other is flat).
  Mixed is neither flat nor rising. For justification, mixed is judged on
  the activity component: if activity is flat across the range and the
  RP2D is above the lowest dose achieving maximal activity, the RP2D is
  not justified; if activity rises to the RP2D, the rising justification
  applies. The script's provisional indeterminate reason (c) is retired —
  mixed patterns get a shape label, and indeterminate keeps its two
  reasons: (a) evidence absent, (b) evidence too sparse.

  *Clarification, 30 November 2026 — wording only; no classification
  changes, and the analysis is unchanged.* D2 as implemented judges a
  mixed pattern on the activity component as follows. The RP2D is not
  justified if it sits above the lowest dose achieving maximal
  activity — that is, if any lower dose achieved a higher response than
  the RP2D — whether activity across the range is flat or peaked below
  the RP2D. The rising justification applies only when the RP2D is the
  lowest dose achieving maximal activity and the exposure–response
  rises to it. Sotorasib (best response 50.0% at 720 mg, above the
  RP2D's 47.1% at 960 mg) is not justified on this reading; a rise
  from the lowest dose to the RP2D alone (25.0% at 360 mg to 47.1% at
  960 mg) does not satisfy it.
- **D3 — Frozen definition governs.** The re-derived classification
  follows the frozen §1/§6 definition. First-pass labels are a comparison
  only; disagreements are reported as an agreement rate, never reconciled
  by loosening the definition.
- **D4 — RP2D below the most efficacious dose.** If a higher tested dose
  had materially higher response (≥10 points) and the RP2D sits below it,
  the RP2D is justified if the higher dose carried materially worse
  tolerability (D5); otherwise not justified. If tolerability data are
  absent, indeterminate (a).
- **D5 — Acceptable tolerability.** Tolerability at a dose is acceptable
  if no dose-limiting toxicities occurred at that dose level and the review
  does not state the dose was not tolerated. Materially worse tolerability
  at a comparator dose means DLTs present there, or a Grade ≥3
  treatment-emergent adverse event rate ≥20 points higher, or a
  dose-reduction/interruption rate ≥20 points higher, than at the RP2D.
  These thresholds are pre-specified here, before the real analysis.
- **D6 — FDA verdict, fifth bucket.** Add "Dose not optimized / not
  determined, no requirement issued". Priority order for mutual
  exclusivity: PMR/PMC or dose-comparison requirement, then dose
  reduction/modification required, then not optimized with no requirement,
  then aligned/no dose issue, then no FDA record/not applicable.
- **D7 — Dose ordering.** Order dose levels by total daily dose
  (dose_mg × administrations per day; QD ×1, BID ×2, QW ÷7, Q2W/Q3W as
  average daily dose). If regimen is missing, use dose_mg as-is and flag.
- **D8 — Steady state.** Prefer steady-state pharmacokinetics
  (repeat-dose, Day ≥8 or labeled steady-state) per level when available;
  if only single-dose pharmacokinetics exist, use them and flag
  "single-dose PK only".
- **D9 — Expansion cohorts.** Include expansion/backfill rows in the
  tested range, consistent with the dose-lock evidence base. Report the
  shape classification both with and without expansion rows as a
  sensitivity.
- **D10 — Mixed populations.** Use the primary/intended population as
  stated in the review. If per-dose response is reported separately by
  population, use the primary and note the other; if pooled only, use
  pooled and flag "mixed population".
- **D11 — Milestone sensitivity and modality.** Add per-program fields:
  modality (small molecule / biologic / antibody-drug conjugate) and
  dose-lock point (escalation-end vs post-expansion) plus dose-lock date
  if stated. If absent at analysis, the milestone-only sensitivity is
  reported as not computable — a limitation, not an estimate.
- **D12 — Replication confounders.** Capture per program, for both the
  Phase 1 and registrational cohorts: patient population, line of therapy,
  and response-assessment method. If absent, the paired comparison is
  reported without confounder adjustment and flagged.
- **D13 — Multiple RP2Ds.** Analyze the primary RP2D (the dose carried
  into the registrational trial for the approved indication). If multiple
  RP2Ds exist for different populations, analyze each as a separate row
  with a shared program note; the primary classification uses the main
  indication's RP2D. For step-up regimens, the RP2D is the
  maintenance/target dose; step-up titration doses are not separate dose
  levels for shape purposes — flag.

## 13. Post-analysis adjudication — 30 November 2026

During the final analysis the analyst applied a narrower reading (I3) of
indeterminate (a): a missing DLT window alone does not force
indeterminate, because the window is not an input to the shape or the
activity/exposure comparison. That reading produced 4 determinate programs
(3 justified, 1 not justified). The frozen §6 text explicitly lists "no
DLT window stated" among the triggers for indeterminate (a). The study
team adjudicates that the literal frozen reading governs the primary
endpoint: a program with no DLT window stated is indeterminate (a). I3 is
retained as a sensitivity analysis, not the primary. Rationale: the frozen
text is the pre-registered rule; changing it after seeing that it flips 3
of the 4 determinate programs would be outcome-driven — the exact failure
the freeze exists to prevent. The literal primary is: justified 0/25, not
justified 1/25 (sotorasib), indeterminate 24/25. The I3 sensitivity
(justified 3, not justified 1, indeterminate 21) is reported alongside it
in the analysis and the manuscript. All other interpretations I1, I2,
I4–I9 stand as documented.

## 14. Post-analysis validation — 30 November 2026

Four changes, specified here before they are executed.

**D14 — FDA verdict, four-way classification (replaces the D6 buckets
for reporting).** The D6 "aligned / no dose issue" bucket conflates two
different FDA positions: an explicit endorsement of the dose and silence
on the dose. The verdict is re-classified into four mutually exclusive
categories, in priority order:

1. **Dose-comparison requirement** — a PMR/PMC requiring a
   dose-comparison or dose-optimization study.
2. **Explicit optimization concern** — the FDA states the dose may not
   be optimized, optimality was not determined, or the
   exposure–response basis for the dose is not characterized, with no
   dose-comparison requirement.
3. **Explicit endorsement** — the FDA affirmatively states the proposed
   dose/regimen is acceptable, appropriate, supported, or optimal.
   Caveats are noted, not counted as concern unless they state the dose
   may not be optimized.
4. **No documented concern** — the review contains no FDA statement
   endorsing the dose and no FDA statement questioning it.

Priority: a program meeting (1) is counted there even if it also meets
(2); a program meeting (2) is counted there even if it also contains
endorsing language. The D6 "dose reduction required" bucket was empty
(0/25) and is retired. The re-classification is applied independently
by the second reviewer (below) and adjudicated; agreement is reported.
The headline "FDA not optimized or PMR" (categories 1+2) is unchanged
by the split.

**Dual independent extraction.** A second reviewer independently
re-extracts the critical fields (RP2D, per-dose PK, per-dose response,
per-dose DLT counts, DLT window, MTD, FDA dose statements, dose-lock
point) for all 25 programs from the FDA multidisciplinary reviews,
without access to the first extraction or the database until the
independent extraction is complete. Agreement with the first extraction
is reported per field; disagreements are adjudicated against the review
text and the adjudicated values recorded. The re-derived classifications
are then re-run; any change to a reported number is reported.

**Classification rules.** The prespecified primary rules (frozen §6,
D1–D13, §13 adjudication) are retained unchanged. The manuscript's
sensitivity explanation is strengthened to state explicitly how missing
DLT information affects classification: the DLT window (stated 2/25 —
repotrectinib's 28 days is derived, not stated; corrected from 3/25 in
§15) and the per-dose DLT counts (complete 3/25 — amivantamab joins
epcoritamab and pirtobrutinib after the row-split merge; corrected
from 2/25 in §15) are different gaps — the window gates the
justification test under the literal rule (its absence alone forces
indeterminate (a); the I3 sensitivity shows 3 programs flip back when
that gate is relaxed), while the counts gate only the tolerability leg
of the justification rule (D5 partial — only the DLT leg is testable).

**Novelty.** The manuscript's differentiation from Op 't Hoog et al.
(Lancet Oncol 2024) is strengthened: a direct comparison (data source,
judgment basis, classification, question asked) and foregrounding of
the FDA review-level auditability question — whether the justification
can be audited from the regulatory record at all — as distinct from
Op 't Hoog's question of whether the dose was justified from the
published record.

## 15. Validation outcome — 30 November 2026

The §14 validation was executed as specified. The full record is
`dose-decision-audit/validation/adjudication-report.md`; the adjudicated
values are `validation/adjudicated-values.csv`. The analysis was re-run
on the adjudicated values (`analysis/analyze.py --adjudicated-csv
validation/adjudicated-values.csv`), applied to a temp copy of the
database by `apply_adjudicated_overrides()`; the original database
(`fda-reviews/fda_case_studies.sqlite`, 263 cohort rows) was not
modified. The re-run analyses 273 cohort rows (263 extracted plus 10
adjudicated inserts: five zanubrutinib Table 64 pharmacokinetic rows,
one glofitamab RP2D pharmacokinetic row, four single-dose
pharmacokinetic rows).

**Two independent extraction passes.** The first extraction (25 programs) was
frozen before the second pass began. Two assignments independently
extracted 13 and 12 programs, blinded to the first
extraction until complete, from the same extraction form and the same
review documents. The passes establish independent extraction; they do
not establish independent human verification of every field. Overall agreement 175/225 (77.8%). Per-field
agreement: RP2D 21/25, per-dose pharmacokinetics 11/25, per-dose
response 16/25, per-dose DLT counts 22/25, DLT window 24/25, MTD
22/25, FDA dose statements 20/25, dose-lock point and date 19/25, D14
category 20/25 (D14 agreement is independent-vs-inferred: the first
extraction assigned no D14 category). Of 50 disagreements, 24 were
resolved in favour of the independent extraction, 17 in favour of the
first extraction, 9 partial; 33 changed or added an adjudicated value.

**Numbers changed by the re-run (vs the pre-validation output,
`analysis/output-pre-validation.md`).** Primary endpoint: unchanged —
justified 0, not justified 1 (sotorasib), indeterminate 24/25 (96.0%,
95% CI 79.6–99.9). I3 sensitivity: unchanged — 3/1/21. Shape: flat
1→0, mixed 3→4 (zanubrutinib; Table 64 observed Cmax range 79→608
ng/mL is a 7.7-fold exposure change with a 2.4-point response range),
unclear 2, not evaluable 19. FDA verdict: D6 buckets replaced by the
D14 four-way — dose-comparison requirement 3 (12.0%), explicit
optimization concern 6 (24.0%), explicit endorsement 16 (64.0%), no
documented concern 0; headline (categories 1+2) 9/25 (36.0%, 95% CI
18.0–57.5), up from 6/25 under D6. DLT window stated 3→2 (8.0%, 95%
CI 1.0–26.0): repotrectinib's 28 days is derived, not stated; only
asciminib (28 days) and sotorasib (21 days) state a window. Dose-lock
point recorded 0→6 (24.0%, 95% CI 9.4–45.1), dated 4/25 (amivantamab
11 Feb 2019, elranatamab 22 Jul 2022, pirtobrutinib 7 May 2020,
tarlatamab 9 Nov 2022; point-only pralsetinib, selpercatinib). MTD:
identified 5, not reached 15→14, not stated 5→6 (sotorasib's review
contains no MTD statement). Per-dose response ≥2 levels 11→12
(48.0%, 95% CI 27.8–68.7; revumenib Table 62 relative levels). Per-dose
DLT counts complete 2→3 (12.0%, 95% CI 2.5–31.2; amivantamab joins
epcoritamab and pirtobrutinib after the 1050 mg row-split merge).
RP2D-is-highest 5/24 (20.8%) and replication (8 pairs, median −3.7
percentage points) unchanged. Shape agreement with stored labels
unchanged at 13/25 (zanubrutinib disagreed in both runs — re-derived
flat vs stored "unclear" before, mixed vs "unclear" now).

**Conditional items resolved (adjudication §5.4–§5.5).**
Zanubrutinib shape flat→mixed: confirmed. Per-dose response ≥2 levels
11→12: confirmed. Both PK and response ≥2 levels: stays 6 (24.0%,
95% CI 9.4–45.1) — level-counting rule: "both" uses the
shape-evaluability rule's independent level counts (≥2 dose levels
with per-dose PK AND ≥2 with per-dose evaluable response); revumenib
does not count, because its Table 62 response levels are relative
levels that cannot be placed on the dose axis alongside its PK levels
(RP2D variants under different CYP3A4-inhibitor conditions); the count
does not rise on non-overlapping levels. Caveat: vorasidenib's PK and
response levels overlap at only one level (50 mg). Per-dose DLT counts
complete 2→3: confirmed. Epcoritamab split-row merge: no numerical
impact — the combined-cohort values were already what the analysis
used (I11); no rows deleted.

**"Not fully characterized" rule (adjudication §4).** An FDA statement
that the exposure–response is not fully characterized counts as D14
category 2 unless the same review closes the question — an explicit
statement that the exposure–response does not suggest any necessary
dose changes moves it to category 3. Applied: dostarlimab → category
3 (FDA closed the question); vorasidenib → category 2 (E-R "not fully
characterized" and efficacy E-R "inconclusive", no readable
endorsement); trastuzumab deruxtecan → category 2 on different
language. Under a stricter reading of vorasidenib, the D14 headline
is 8/25 (32.0%, 95% CI 14.9–53.5), not 9/25; the manuscript reports
both. Glofitamab's MTD ("identified, value not stated") is a judgement
call; under a stricter rule MTD identified would be 4/25.

**Milestone-only sensitivity still not computable.** The dose-lock
date is now known for 4 programs, but the per-cohort evidence itself
is not dated in the reviews, so the justification test cannot be
re-run using only the evidence available at the earliest decision
milestone.

**Manuscript.** `dose-decision-audit/manuscript/manuscript-draft.md`
was revised in one consistent pass from the re-run output: two
independent extraction passes in Methods, the D14 four-way FDA verdict
(Table 4), all changed numbers (abstract, Results Tables 2/3/5,
secondary-endpoints text, Discussion, Conclusion), the strengthened
DLT sensitivity explanation (window vs counts as different gaps), the
direct Op 't Hoog comparison and the foregrounding of the FDA
review-level auditability question, the §5.6 text corrections
(revumenib paediatric secondary RP2Ds; vorasidenib dual dose already
recorded in Table 1), and the title-page word count recounted.

## 16. Post-validation manuscript merge — 30 November 2026

An independent GPT draft of the paper ("Can Phase 2 Dose Selection Be
Reconstructed from Public FDA Reviews?") was compared against the
manuscript. All of its numbers matched the adjudicated re-run. Four
changes were merged into the manuscript, none of which changes any
number, classification, or threshold:

1. **Title and framing.** The title now asks whether the dose
   comparison can be reconstructed from the public record, which is
   what the findings support; "Was the Dose Justified?" was the
   original framing and is retained in the design title (§1) only.
2. **Rule-choice chronology stated plainly.** The manuscript now states
   in Methods that the literal §6 reading was adopted as the primary
   endpoint after the first analysis run (see §13), and that the
   narrower I3 reading is a sensitivity. The §13 reasoning is
   unchanged.
3. **Extraction passes described as passes.** "Dual independent
   extraction" and "two reviewers" are replaced throughout by "two
   independent extraction passes", with the explicit statement that
   the passes establish independent extraction but do not establish
   independent human verification of every field.
4. **D2 clarification (see §12).** The mixed-pattern justification
   wording is clarified so the sotorasib classification cannot be
   reversed by reading "activity rises to the RP2D" as a rise from the
   lowest dose alone. Wording only; no classification changes.

The GPT draft's thinner reference list (13), its Figure 1 caption
without a figure, and its cited supplements were not adopted; the
manuscript keeps its 33 verified references, Tables 1–6, and
Supplementary Table S4.

## 17. GPT-verified corrections — 30 November 2026

GPT reviewed the manuscript and the repo and found three missed
image-only pharmacokinetic tables plus an overstated timing
limitation. All four claims were verified against the source FDA
review PDFs by direct page reads. The full record is
`dose-decision-audit/validation/gpt-corrections-report.md`; the re-run
outputs are `analysis/output-gpt-corrections.md` (literal primary)
and `analysis/output-gpt-corrections-i3.md` (I3 as primary); the
combined overrides are
`validation/adjudicated-values-gpt-corrections.csv`.

**The three corrections.**
1. **Talquetamab** (BLA 761342) — "Accumulation and Drug Exposure"
   table, PDF p.74: steady-state (16 weeks, 90%) Cmax 2.94 µg/mL at
   0.4 mg/kg QW and 3.41 µg/mL at 0.8 mg/kg Q2W, set on existing
   cohorts 111 and 113. PK levels 0 → 2; shape not evaluable →
   mixed (Cmax fold 1.16; response range 22.5pp); indeterminate (a)
   under the literal rule, justified under I3 via clause (i). The
   secondary RP2D row (0.8 mg/kg Q2W) becomes classifiable: inverted;
   indeterminate (a) literal, not justified under I3 (I7 — no
   tolerability escape for this direction).
2. **Selpercatinib** (NDA 213246) — Table 19.11, PDF pp.384–385:
   observed C1D8 PK at 8 dose levels (20 mg QD through 240 mg BID;
   160 mg BID already matched and untouched), set on existing cohorts
   162–167, 169, 170. PK levels 0 → 9; still 0 evaluable response
   levels, so shape stays not evaluable and justification
   indeterminate (a). Contributes to completeness only.
3. **Vorasidenib** (NDA 218784) — Table 20, PDF p.105: repeat-dose
   (C2D1) PK at 25/50/100/200 mg QD, set on existing cohorts 248–251;
   the 10 mg QD AUC set to the Table 20 value 0.277 (superseding 0.23
   from §6.2.2.1). PK levels 3 → 6; exposure fold 17.32 → 14.38;
   shape stays unclear; justification indeterminate (a) under both
   readings.

**Numbers changed by the re-run (vs the validated output,
`analysis/output.md` / `analysis/output-i3-sensitivity.md`).**
Primary endpoint: unchanged — justified 0, not justified 1
(sotorasib), indeterminate 24/25 (96.0%, 95% CI 79.6–99.9). I3
sensitivity: justified 3→4 (16.0%, 95% CI 4.5–36.1; talquetamab joins
avapritinib, mobocertinib, zanubrutinib), not justified 1,
indeterminate 21→20 (80.0%, 95% CI 59.3–93.2); determinate set 4→5.
Shape: mixed 4→5 (20.0%, 95% CI 6.8–40.7), not evaluable 19→18
(72.0%, 95% CI 50.6–87.9); flat/rising/inverted 0, unclear 2.
Classifiable programs 6→7. Per-dose PK ≥2 levels 11→13 (52.0%, 95% CI
31.3–72.2); both PK and response ≥2 levels 6→7 (28.0%, 95% CI
12.1–49.4); binding constraint 14 of 19 → 12 of 18. Talquetamab is
the first classifiable biologic and the first determinate biologic
under I3. FDA verdict 3/6/16/0, headline 9/25 (36.0%) unchanged; MTD
5/14/6, RP2D-highest 5/24, replication 8 pairs median −3.7pp
unchanged; per-dose response ≥2 levels 12, DLT window 2/25, DLT
counts complete 3/25, dose-lock 6/25 (dated 4), decision milestone
2/25 unchanged.

**Table 14 sensitivity (talquetamab).** FDA Table 14 response values
(PDF p.93; reviewer's Phase 1 analysis, investigator-assessed IMWG
2011) were NOT added to the primary analysis: they use a different
response assessment from the database rows (IRC-assessed IMWG 2016,
Applicant Tables 8/9), and talquetamab already has 3 evaluable
response levels. Computed through the real analysis code on a temp
copy: shape stays mixed; literal primary unchanged (indeterminate
(a)); I3 would flip justified → indeterminate (a) — D4 fires at
exactly the threshold (0.8 mg/kg weekly 73% vs RP2D 63%, +10.0pp)
with DLT data absent at that level. Under Table 14 the I3 counts
revert to 3/1/21. The I3 talquetamab call is therefore sensitive to
which response cut is used; the database values were retained because
they are the IRC-assessed RP2D cohort values.

**Timing wording corrected.** The blanket "the per-cohort evidence
itself is not dated" is overstated: dated efficacy cutoffs exist in
some programs (mobocertinib June 2019; vorasidenib 17 October 2022)
but per-dose pharmacokinetics generally do not, and the dose-lock
date is stated in only 4 of 25 reviews. The manuscript now states
that we could not consistently establish which results were available
when the registrational dose was chosen; the milestone-only
sensitivity remains not computable. (The generated output files
retain the script's stock phrasing in the §1 D11 row and §7; the
wording correction belongs to the manuscript.)

**Pre-existing inconsistency fixed in the manuscript.** §4.8 said
trastuzumab deruxtecan has "one PK level"; its Phase 1 record has 0
PK levels (the 5.4 mg/kg Cmax/AUC row is not a Phase 1 escalation
row). The manuscript's modality paragraph now states the correct
basis.

**Implementation.** The original database was not modified (SHA-256
unchanged, 263 rows). The corrections were applied through the
adjudicated-overrides mechanism to a temp copy
(`analysis/analyze.py --adjudicated-csv
validation/adjudicated-values-gpt-corrections.csv`, both modes); the
combined CSV is the validation CSV with only the three programs'
`per_dose_pk` and `adjudication_notes` changed. In all three programs
the database already held placeholder rows at the corrected dose
levels with NULL PK, so the corrections SET PK fields on existing
rows — no duplicate rows, cohort-row count stays 273. The script's
§4.8 modality paragraph was made computed (per-reading biologics
sentence; talquetamab's exposure-response assessable) and the §9 I7
paragraph corrected (no *primary* program is inverted; the
talquetamab secondary row is).

**Manuscript.** `dose-decision-audit/manuscript/manuscript-draft.md`
revised to Version 2 in one consistent pass from the re-run outputs:
title page Version 2 with version history; header note; Abstract (I3
flip count 4 of 5, shape 5/2/18, both PK+response 7/25, corrected
timing wording, V2 note); Methods (timing wording in the
decision-milestone, analysis-plan, and freeze sections; I3 flip
count); Tables 2 (I3 counts 4/1/20, timing note), 3 (mixed 5, not
evaluable 18), 5 (PK ≥2 levels 13, both ≥2 levels 7, vorasidenib
overlap three levels); Results text (primary detail 18/24 not
evaluable, binding constraint 12 of 18, six classifiable-for-shape,
four I3-justified; shape paragraph with talquetamab; completeness
paragraph with correction accounting and corrected timing sentence;
modality paragraph qualified by reading with the T-DXd basis
corrected; I3 section with talquetamab detail and the new Table 14
sensitivity; secondary RP2D rows with talquetamab Q2W inverted);
Discussion (sponsors: 7 of 25, corrected timing wording);
Limitations (milestone bullet, corrected timing wording); Conclusion
(7 of 25, corrected timing wording). Word count recounted: 7,230
(main text, Introduction through Limitations, excluding abstract,
tables, and references; plain whitespace split, excluding headings,
blockquotes, and table rows). The Version 1 figure 6,847 was produced
by a script whose exact tokenization could not be recovered; the same
plain-split method gives 6,650 for Version 1, so the Version 2 figure
is on the stated method.

## 18. Wording corrections — 30 November 2026

Two wording corrections from external review (GPT), applied to the manuscript as Version 3; no numbers, classifications, or thresholds change:

1. Asciminib 80 mg once daily is described as an alternative schedule at the same daily dose (40 mg twice daily), not as a higher dose. The vorasidenib comparison in the same sentence (100 mg once daily versus the RP2D 50 mg once daily) is unchanged — that is a higher dose.
2. Sotorasib is described in the prose as not meeting the study's prespecified justification criteria, rather than as "not justified". The primary-endpoint classification (not justified, 1 of 25) and all counts using the category label are unchanged; the change is wording only, to avoid implying a dose recommendation.

Word count recounted: 7,261 (same plain-split method as §17).

## 19. Gemini reconciliation — 30 November 2026

An independent revision (Gemini, "Dose-selection-audit-V2-FINAL", 5,483 words)
re-extracted all 25 FDA reviews from the rendered pages and reported different
completeness numbers (primary 7/25, inclusive 10/25). Every Gemini claim used
below was checked against the source FDA review PDF by reading the rendered page
and checking the table's provenance (observed vs simulated, study, population,
units). The reconciliation is data-level only: no frozen rule (§6, §12, §13)
changes. Full per-program detail, source page citations, and sensitivities are
in `dose-decision-audit/validation/gemini-reconciliation-report.md`. The
adjudicated-values source is
`dose-decision-audit/validation/adjudicated-values-gemini-reconciliation.csv`
(the GPT-corrections CSV with the Gemini changes); outputs are
`dose-decision-audit/analysis/output-gemini-reconciliation.md` (literal) and
`output-gemini-reconciliation-i3.md` (I3). Cohort rows analysed: 283
(273 + 10 tarlatamab inserts). The original sqlite was never modified
(SHA-256 unchanged).

### New numbers (Version 4)

- Primary, literal frozen rule: justified 0, not justified 1 (sotorasib),
  indeterminate 24 (96.0%), all reason (a) — **unchanged**. The primary is
  driven by the DLT-window rule (§13), not by PK counts, so it is robust to
  these data corrections.
- I3 sensitivity: justified 2 (avapritinib, zanubrutinib), not justified 2
  (sotorasib, tarlatamab), indeterminate 21. Programs flipping literal → I3:
  3 of 4 determinate (was 4 of 5).
- Shape: flat 0, rising 0, **inverted 1 (tarlatamab)**, mixed 3 (asciminib,
  sotorasib, zanubrutinib), unclear 2 (avapritinib, vorasidenib), not evaluable
  19. Classifiable programs: 6.
- Completeness: per-dose PK ≥2 levels 12/25 (48.0%); per-dose response ≥2
  levels 12/25 (48.0%); both ≥2 levels 6/25 (24.0%). DLT window stated 2/25;
  per-dose DLT counts complete 3/25; decision milestone identifiable 2/25;
  dose-lock recorded 6/25 (dated 4). Binding constraint: 13 of the 19
  not-evaluable programs have ≤1 PK level.
- FDA verdict 3/6/16/0, headline 9/25 — unchanged. MTD 5/14/6 — unchanged.
  RP2D highest 5/24 — unchanged. Replication 8 pairs, median −3.7 pp —
  unchanged. Shape agreement with stored labels 14/25 (was 13/25).

### Adjudication decisions (each with reasoning and sensitivity)

1. **Talquetamab — GPT correction withdrawn.** The p.74 Cmax values (2,940 /
   3,410 ng/mL) match FDA Tables 34–35 (PDF pp.273–274) exactly, and those
   tables state "Exposure simulated in 392 MonumenTAL-1 patients" — the p.74
   table reproduces PopPK-simulated exposures, not observed PK. Both values
   voided. PK levels 2 → 0; shape mixed → not evaluable; I3 justified →
   indeterminate. The "first classifiable biologic" claim transfers to
   tarlatamab. Sensitivity: none — there is no observed PK in the review at
   any maintenance regimen.
2. **Tarlatamab — Table 63 PK and Table 14 response added.** Table 63
   (PDF p.277) is observed Cycle 2 PK (geometric means, no simulated-data
   footnote): 10 dose rows, 6 with N≥4 added (0.3 mg N=5 Cmax 0.056 µg/mL
   AUCtau 8.9 µg·day/mL; 1 mg N=7 0.23/23.8; 1/3 N=5 0.98/106; 1/10 N=19
   2.80/242; 1/30 N=4 9.3/879; 1/100 N=40 25.1/2830). Q2W tau 336 h; AUCtau
   stored ×24 with interval "0-336h (tau, Q2W)". Step-up regimens inserted at
   target doses per D13. Table 14 (PDF p.86) response added at 0.3/1/3/30 mg
   (10 and 100 mg already in the DB and matched exactly). The 10 mg row's
   adjudicated Cmax 4.3 (peak, p.94) was voided — Table 63's geometric-mean
   Cmax 2.80 (N=19) supersedes it. Shape inverted; I3 not justified (3 mg
   44.4% vs RP2D 33.3%, +11.1 pp; no tolerability escape per §12/I7).
   Sensitivity: the inverted call rests on a 9-patient cohort (3 mg, 4/9) and
   the +11.1 pp difference is just above the frozen 10 pp threshold — one
   fewer responder (3/9 = 33.3%) would remove the inversion. The N=1 Table 63
   rows (0.003–0.1 mg) were NOT added; the review itself excludes them from
   its dose-proportionality assessment, and adding them would not change any
   count (they carry no evaluable response and no usable PK). Caveat: p.86
   does not label Table 14's population as SCLC.
3. **Pemigatinib — verified, no correction (unit trap).** Table 40 (PDF p.182,
   printed p.181) is observed steady-state PK in cancer patients (Study 101)
   at 4 regimens — but the values are in **nM**, not ng/mL (Cmax 79/162/236/421
   nM). The DB's converted ng/mL values (38.5/79/115/205; AUC
   512/814/1277/2023) are correct at MW 487.5 g/mol. Gemini mislabelled the
   units; superseding with the nM numbers as ng/mL would have doubled the true
   Cmax. No change; pemigatinib stays PK-only (4 PK, 0 response).
4. **Adagrasib — response corrected to confirmed ORR; no PK to remove.**
   Table 51 (PDF p.264): the 200 mg SD and 400 mg BID columns are healthy
   subjects (study 849-006); only 600 mg is cancer patients (849-001). The DB
   holds no 400 mg BID PK value, so nothing was removed. FDA assessment p.93
   (printed p.92): 400 mg BID preliminary ORR 67% (4/6) vs confirmed ORR 50%
   (2/4). The response was set to confirmed 50.0% (2/4, N=4 → ineligible under
   N≥5), consistent with the manuscript's use of confirmed ORR elsewhere.
   Sensitivity: if preliminary 4/6 were used, the cohort would qualify at
   66.7% and adagrasib would have 1 evaluable response level — still not
   classifiable (0 PK levels). No count changes.
5. **Mobocertinib — 120 mg Cmax voided.** The 120 mg Cmax,ss 52.7 ng/mL is
   stated "in patients" in narrative text (PDF p.91, printed p.90) with no N
   and no observed-vs-PopPK label; the 160 mg value (70.4) is tabled
   (Table 67, N=70). The 120 mg value was voided. PK levels 2 → 1 → not
   classifiable; I3 justified withdrawn to indeterminate. Sensitivity: if the
   120 mg value were counted as observed, mobocertinib would have 2 PK and 2
   response levels (19.0% → 50.0%, +31.0 pp; exposure fold 1.34) — shape
   mixed, and under I3 the RP2D (160 mg, maximal response and maximal
   exposure) would meet clause (i) → I3-justified. The primary is unaffected
   either way.
6. **Asciminib — no value change; Week 24 MMR retained.** Table 15 (PDF p.102)
   is a formal steady-state exposure table at 3 regimens with no simulated
   label; the DB already matches it exactly (40 BID Cmax 0.793, AUC 5.262;
   80 QD Cmax 1.781, AUC 15.112). Accepted as observed steady-state PK, with
   the missing-N caveat recorded (Table 15 gives no N per regimen). Table 32
   (PDF p.174, printed p.173) confirms the DB's 16.0% (4/25) and 28.6% (4/14)
   are MMR by Week 24; Overall MMR is 60.0% and 50.0%. The Week 24 values are
   retained — a fixed timepoint and the pre-existing extraction choice;
   changing the timepoint after seeing the consequence would be outcome-driven.
   Sensitivity: under Overall MMR, D4 would not fire (best above RP2D 50.0%
   vs RP2D 60.0%) and clause (i) would fail on exposure (RP2D AUC 5.262 vs max
   15.112, 2.87-fold, outside the 2-fold tolerance), yielding not justified
   under the literal reading (the asciminib DLT window IS stated, so the
   literal rule would not force indeterminate). The T315I 200 mg BID response
   42.2% (19/45) is not in Table 32 — different table; secondary row only.
7. **Avapritinib — no value change.** Table 67 (PDF p.174, printed p.173)
   observed Day 15 values are arithmetic means ("Data are presented as Mean"),
   2.6–10% higher than the DB's Table 61 values at 90–400 mg, with no N per
   regimen and no 30/60 mg rows. Table 61 (the primary PK summary) is retained;
   shape stays unclear either way. Table 65 (PDF p.166), image-only, matches
   the DB exactly (300 mg 87.5% N=32; 400 mg 72.7% N=11).
8. **Amivantamab — no change.** Table 10 (PDF p.65) is cynomolgus monkey TK;
   the DB holds no human PK from it (rows 6–13 all NULL PK). Correction to
   Gemini's text: Table 10 is NOT the only numeric Cmax/AUC display — two
   further monkey TK displays exist (PDF pp.56, 60). No human cross-dose PK
   table exists.
9. **Belzutifan — no change.** Single dose 120 mg QD. Note: row 69 (120 BID)
   carries AUC 42.4 as an "up to" maximum with no Cmax and no N; the analysis
   counts 2 PK levels for belzutifan. Left as is (pre-existing V1 behaviour);
   recorded here as an open minor question.
10. **Revumenib — no change.** Table 62 values match the DB exactly (L-1 7/29,
    RP2D 22/104, L+1 5/9). Table 67 pooling confirmed; scope note: Arm B spans
    113–226 mg (not 113–163 mg as Gemini's text states in one place) and Arm C
    (cobicistat) also feeds the same relative labels. The DB does not impute
    pooled relative-dose values to absolute regimens (I11).
11. **Inavolisib — no change.** Table 52 (PDF p.225) is pooled dose-normalized
    geometric means only; no other dose-specific PK table exists (Table 49 is
    9 mg by formulation; p.39 steady-state Cmax 69 ng/mL at 9 mg confirmed).
    Only row 258 (9 mg) carries PK, via adjudication.
12. **Elranatamab — rules difference, not an error.** Table 68 (PDF p.189) is
    Week 1 single-dose PK (4 IV + 6 SC cohorts); Table 72 (PDF p.210) is
    Week 24 PK only at 76 mg. Gemini counts elranatamab (flagged) under its
    Rule 2 (single-dose substitution). Single-dose PK substitution is NOT
    adopted into the frozen rules — that would change the frozen rules
    post-hoc. Under my frozen rules elranatamab stays as the analysis has it
    (0 PK levels, not evaluable). Also noted: Table 68 prints 50 µg/kg IV
    AUCtau 0.121, out of sequence vs 0.780 at 30 µg/kg — likely a source typo,
    not used.
13. **Epcoritamab — no change.** Table 86 (PDF p.255) is PopPK model-predicted
    ("Dose Proportionality Assessment Using Final Population Pharmacokinetics
    Model"; Week 4: 6 regimens; Week 12: 7 regimens, 1.5–60 mg). Not counted
    (observed PK required). Open minor question: the DB holds one Cmax value
    at 48 mg (Table 22, steady-state Cmax 10.8 µg/mL at end of Cycle 3,
    row 213); the analysis counts 0 PK levels because the PK metric requires
    ≥2 levels carrying it. Gemini also counts 0. No count changes either way.
14. **Selpercatinib, vorasidenib, sotorasib, zanubrutinib — GPT corrections
    stand.** Gemini confirms all four; values match Gemini's Table 3 (sotorasib
    4 PK, vorasidenib 6 PK, selpercatinib 9 PK). Zanubrutinib counting note:
    Gemini's Table 3 lists "2 obs repeat (160 BID, 320 QD)" — the
    matched-regimen count (levels with both PK and evaluable response, the ones
    plotted in its Figure 3). The DB carries 5 Table 64 PK levels (40/80/160
    QD, 320 QD, 160 BID). The shape (mixed, Cmax fold 7.7×) is computed from
    the evaluable levels and is the same under either count. No change.

### What Gemini's headline is and is not

Gemini's "primary completeness" (7/25, or 6/25 repeat-dose only) is a different
endpoint from my primary justification classification (0/25 justified under the
literal frozen rule, which additionally requires a stated DLT window). The two
numbers answer different questions. My completeness table's "both ≥2 levels"
(6/25) is the closest analogue to Gemini's 7/25; the difference is elranatamab
(single-dose substitution, which my frozen rules do not admit) and the
mobocertinib 120 mg value (which I void and Gemini leaves unresolved, bounding
its primary at 7–8/25). Gemini's V1 baseline uses pre-correction numbers (11/25
PK, 6/25 both, I3 3/1/21); the corrected V1 baseline is 13/25 PK, 7/25 both, I3
4/1/20 (GPT-corrected V2). Gemini's cited V2 verification files
(extraction_all25.csv, coverage_all25.csv, SHA manifest, figure code) were not
in my possession, and its Data Availability statement links to the deleted
`proceed-kill-timing` repo; the current repo is `dose-decision-repo` and the
manuscript is not on GitHub.

### Unresolved minor discrepancy

Inter-pass agreement: my validation reports 175/225 fields (77.8%, 9 fields);
Gemini reports 155/200 (77.5%, 8 fields). The difference is one field per
program (200 vs 225); which field Gemini omitted is not established from its
text. My reported number is unchanged.

### Code changes (minimal additions to `analyze.py`)

The overrides mechanism was extended with three helpers — `_clear_pk`
(voids cmax/auc on a cohort row, keeping response/DLT data), `_set_response`
(sets orr_pct/n_orr/orr_n), `_insert_row` (inserts a new cohort row) — and a
`[GEMINI RECONCILIATION]` block that runs after the GPT block, so the
talquetamab reversal undoes the GPT correction on the same rows.
`apply_adjudicated_overrides` now returns `(log, gpt_mode, gemini_mode)`.
The tarlatamab inserts initially used auc_interval `"tau (336h, Q2W)"`, which
`auc_interval_hours()` does not parse; fixed to `"0-336h (tau, Q2W)"` and
re-run (exposure fold unchanged, 317.98). The glofitamab interval
`"504h (tau, Q3W)"` has the same parse problem (pre-existing, V3) and was not
changed. A stale hardcoded narrative string said vorasidenib's PK and response
levels "overlap at only one level (50 mg)"; checked against the analysed temp
DB the overlap is three levels (50, 100, and 200 mg), as the manuscript's
Table 5 note already says — both strings were corrected and the analysis
re-run, with no number changing (pre-existing V1-era error, not a Gemini
finding).

### Manuscript

Version 4. All changed numbers updated (Abstract, Results, Tables 2/3/5,
Discussion, Limitations); the talquetamab "first classifiable biologic" claim
removed and transferred to tarlatamab; the ASC4OPT sentence preserved exactly
as drafted in Version 3 (Discussion, ref [31] Hochhaus 2026). Word count
recounted: 7,681 (same plain-split method as §17/§18 — plain whitespace split
excluding headings, blockquotes, and table rows, Introduction through
Limitations; the 7,261 recorded for Version 3 was counted before the ASC4OPT
sentence was added to the draft, so the Version 3 draft as it stands with
that sentence would count 7,324).

## 20. Version 5 follow-up (Q4) addition — 30 November 2026

At the user's direction ("Ok update it"), the manuscript was updated from
Version 4 to Version 5 by adding the post-approval follow-up evidence to
the Discussion (Q4 passage), immediately after the ASC4OPT sentence. No
numbers, classifications, tables, or analysis code changed.

### What was added

Three follow-up cases plus a framing sentence, all in the Discussion
follow-up passage:

1. **LITESPARK-013 (belzutifan):** randomised phase 2 dose comparison
   (n=154) of 120 mg vs 200 mg once daily in previously treated
   clear-cell RCC — ORR 23.7% vs 23.1%, PFS HR 0.94 (95% CI 0.63–1.40),
   OS HR 1.11 (0.65–1.90); authors concluded the results "further
   support 120 mg QD as the preferred dose" — the higher dose added
   nothing. Ref [32] Agarwal et al., *Ann Oncol* 2024;35(12):1148–1156.
2. **DESTINY-Lung02 (trastuzumab deruxtecan):** randomised phase 2
   dose-optimisation trial (n=152) of 5.4 vs 6.4 mg/kg every 3 weeks in
   HER2-mutant NSCLC — confirmed ORR 49.0% vs 56.0%, adjudicated
   drug-related interstitial lung disease 12.9% vs 28.0%; FDA approved
   the 5.4 mg/kg dose "in the setting of similar efficacy and reduced
   toxicity." Ref [33] Goto et al., *J Clin Oncol* 2023;41(31):4852–4863,
   and ref [34] Mehta et al., FDA approval summary, *Oncologist*
   2024;29(8):667–676 (source of the approval language).
3. **Elranatamab:** responders on 76 mg weekly who maintained response
   were stepped down to every 2 weeks and then every 4 weeks; 26 of 28
   patients (92.9%) maintained or improved response ≥6 months after the
   switch to every 4 weeks, and the every-4-week schedule entered the US
   label on 10 July 2025. Same 76 mg amount, less frequent — not a lower
   starting dose. Ref [35] Prince et al., *Clin Hematol Int*
   2026;8(4):21–27.
4. **Framing sentence:** these are the strongest follow-up evidence in
   the series — when doses were compared after approval, the higher dose
   added nothing or added toxicity — but no starting milligram dose was
   lowered after approval for any of the 25 programs, and the two
   outstanding dose-comparison trials (adagrasib KRYSTAL-21, 600 vs
   400 mg twice daily; inavolisib PMR 4718-1, 9 mg vs a lower dose,
   completing October 2028) have no results yet.

### Framing decision

Only the two randomised comparisons and the labelled elranatamab
schedule change were added. The weaker follow-up signals were
deliberately excluded: talquetamab de-escalation (single-arm,
responder-only, unlabelled), the sotorasib meta-analysis and VA cohort
(confounded, non-randomised), the avapritinib NAVIGATOR post-hoc
analysis (confounded), the selpercatinib and pemigatinib single cases,
and the mobocertinib withdrawal (dose implicated in failure, not a
lower-dose win). Including them would have weakened the section. The
ASC4OPT sentence was preserved exactly as drafted.

### Correction found during this update

The brief for this update gave the DESTINY-Lung02 citation as "Goto Y
et al." That is wrong: the first author is **Koichi Goto (Goto K)**;
Yasushi Goto is second author (verified against the JCO article page
and PubMed, PMID 37694347). The reference list uses "Goto K, Goto Y,
Kubo T, Ninomiya K, Kim SW, Planchard D, et al."

### Renumbering

Four new references inserted in citation order after [31] Hochhaus:
[32] Agarwal, [33] Goto, [34] Mehta, [35] Prince. The existing
[32]–[34] shifted to [36] Kitagaki, [37] Ananthakrishnan, [38]
Glasmacher; the three in-text citations to those entries (PMR risk
factor, Project Optimus industry evidence, multi-stakeholder consensus)
were renumbered accordingly. Verified by script: all in-text citation
numbers 1–38 have a matching reference-list entry, and the [30]–[38]
mapping was checked entry by entry. `references.md` was updated with
the four new entries (numbered 35–38 there, topically organised; the
correspondence to manuscript refs [32]–[35] is recorded in each
entry's support note and in the verification log).

### Manuscript

Version 5. Word count recounted with the validated method (reproduced
7,681 on the Version 4 draft before editing): **7,953** (+272 words,
all in the new Discussion passage). No numbers or classifications
changed. The ASC4OPT decision (keep as drafted / reframe / leave out)
remains open with the user; the sentence is preserved exactly as
drafted.
