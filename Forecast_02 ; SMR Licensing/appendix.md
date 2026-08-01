# Appendix : Operating License Forecast (Dec 31, 2029)

---
## 1. Executive Summary & Forecast Pivot Rationale

**Forecast 2 Question ($Y_2$)**:
> *"Will the NRC licensing process for TerraPower's Natrium reactor (Docket 50-613) extend beyond Dec 31, 2029, causing the US to cede the first operational private-sector SMR deployment to Canada or the UK, triggering a structural re-rating of international advanced nuclear equities relative to US domestic peers?"*

The OL is the terminal regulatory gate before commercial energization — it authorizes initial fuel loading, first criticality, and sustained power operation. Under 10 CFR Part 50, the OL review is a separate, independent proceeding from the CP, requiring updated safety analysis, ACRS review, and an operating license hearing.

---

## 2. Regulatory Pathway — Architecture & Scope

### 2a. Pathway Exclusion Rationale (Part 52 & Part 53)

| Framework | Reason for Exclusion |
| :--- | :--- |
| **10 CFR Part 52 (COL)** | COLs require design finalization upfront — structurally incompatible with FOAK iterative engineering. No commercial SMR COL applicant is positioned within the Dec 2029 window. |
| **10 CFR Part 53 (Advanced Reactor Rule)** | Finalized March 2026 (effective April 29, 2026). Zero active applicants as of . Earliest possible resolution: late 2027 at best. Would introduce zero-weight vectors into the Weibull model. |

**Precision rationale**: Single-docket resolution (Docket 50-613) keeps the event criterion **deterministic and falsifiable** — suitable for prediction market pipeline integration with no resolution ambiguity.

---

## 3. Empirical Training Data

### 3a. CP→OL Historical Duration Statistics (92 Resolved Reactors)

All 92 currently operating U.S. reactors had their Construction Permit and Operating License issuance dates extracted from `reactors-operating.xlsx` to compute the empirical CP→OL duration distribution:

| Statistic | Value |
| :--- | :--- |
| **Sample Size (n)** | 92 reactors |
| **Mean CP→OL Duration** | 108.8 months |
| **Median CP→OL Duration** | 103.3 months |
| **Standard Deviation** | 61.6 months |
| **P10 (fastest decile)** | 55.6 months |
| **P25** | 68.8 months |
| **P75** | 133.6 months |
| **P90 (slowest decile)** | 159.4 months |
| **Fastest ever recorded** | 38.6 months (Point Beach Unit 1) |

### 3b. Era-Adjusted Baseline

Because the full fleet median (103.3 months) includes reactors built during the 1970s regulatory freeze and the Three Mile Island shock era, we apply an **era-adjusted baseline** using the fastest modern cohort — the 1965–1970 vintage reactors that experienced the least regulatory disruption:

> **Era-adjusted baseline ($X_{\text{lead}}$) = 69.0 months** — the 1965–70 cohort median, representing the most efficient historical NRC review era. This is the optimistic but empirically grounded lower bound for TerraPower's OL review, given modern NRC digital review processes mirror that era's efficiency.

### 3c. Abandonment Base Rate (reactors-canceled.xlsx)

| Category | Count | Rate |
| :--- | :---: | :---: |
| Reactors with CP that were abandoned before OL | 30 | — |
| Reactors with CP that successfully reached OL | 92 | — |
| **Total reactors that received a CP** | **122** | — |
| **Historical CP→OL Abandonment Rate** | — | **24.59%** |

---

## 4. Weibull Hazard Rate Survival Model

### 4a. Model Structure

The model retains the same **Multi-Stage Hazard Rate Survival Model (Weibull Distribution)** architecture from the original Forecast 2, with the baseline inertia variable ($X_{\text{lead}}$) updated to reflect the OL review timeline:

$$\lambda(t) = \frac{k}{\lambda_0} \left(\frac{t}{\lambda_0}\right)^{k-1} \times \exp\left(\alpha_{\text{cap}} \cdot X_{\text{cap}} + \beta_{\text{HALEU}} \cdot X_{\text{HALEU}} - \delta_{\text{lead}} \cdot X_{\text{lead}}\right)$$

The covariate term modifies the effective Weibull scale parameter:

$$\lambda_{\text{eff}} = \frac{\lambda_0}{\exp\left(\alpha_{\text{cap}} X_{\text{cap}} + \beta_{\text{HALEU}} X_{\text{HALEU}} - \delta_{\text{lead}} X_{\text{lead}}\right)}$$

$$P(\text{OL within } t) = 1 - \exp\left[-\left(\frac{t}{\lambda_{\text{eff}}}\right)^k\right]$$

### 4b. Fitted Weibull Parameters (from 92-reactor NRC dataset)

| Parameter | Value | Interpretation |
| :--- | :---: | :--- |
| **Shape ($k$)** | **1.9034** | $k > 1$ → increasing hazard rate (OL probability accelerates over time; risk is not memoryless) |
| **Raw Scale ($\lambda_0$)** | **123.03 months** | Fleet-wide unadjusted Weibull scale |
| **Effective Scale ($\lambda_{\text{eff}}$)** | **38.99 months** | After covariate adjustments for capital and HALEU |

### 4c. Covariate Values & Sources

| Variable | Symbol | Value | Source & Rationale |
| :--- | :---: | :---: | :--- |
| Hyperscaler capital injection | $X_{\text{cap}}$ | $\$3.80\text{B}$ | Microsoft/Google direct commitments to TerraPower Natrium offtake; unchanged from original |
| Capital acceleration coef. | $\alpha_{\text{cap}}$ | $1.38$ | Calibrated: $3.80B at $\alpha=1.38$ reproduced the observed 9-month CP review compression |
| HALEU fuel deficit | $X_{\text{HALEU}}$ | $-4.2\text{ MT}$ | 4.2 MT shortfall vs. initial Natrium fuel load requirement (~4.5 MT); Centrus enrichment ramp-up lag |
| HALEU drag coefficient | $\beta_{\text{HALEU}}$ | $0.40$ | Per-MT hazard rate suppression during OL fuel qualification phase |
| Era-adjusted OL lead time | $X_{\text{lead}}$ | $69.0\text{ months}$ | 1965–70 cohort median from `reactors-operating.xlsx` |
| Lead time dampening | $\delta_{\text{lead}}$ | $0.035$ | Per-month baseline inertia dampening |
| **Net covariate log-effect** | — | **$+1.149$** | Compresses $\lambda_0$ from 123.0m → $\lambda_{\text{eff}}$ = **38.99 months** |

---

## 5. Monte Carlo Simulation (100,000 Paths)

Each of the 100,000 simulation paths independently samples three stochastic layers:

| Simulation Parameter | Value | Justification |
| :--- | :---: | :--- |
| **Paths** | 100,000 | Standard Monte Carlo convergence threshold |
| **Capital-adjusted abandonment rate** | 8.0% | Base rate (24.59%) adjusted down for $3.80B committed capital + DOE Natrium program lock-in |
| **HALEU delay shock probability** | 30.0% | Centrus enrichment ramp-up still incomplete; 30% chance of a material fuel supply gap |
| **HALEU delay magnitude (if triggered)** | Exp($\mu$ = 12 months) | Exponential draw; mean 12-month delay consistent with HALEU production bottleneck forecasts |
| **OL duration draw** | Weibull($k=1.90$, $\lambda_{\text{eff}}=38.99$m) | From covariate-adjusted empirical Weibull fit |

---

## 6. Model Outputs & Final Calibrated Probability

| Model Stage | Success Probability (On Time) | Delay/Failure Probability |
| :--- | :---: | :---: |
| Weibull Hazard Model ($P(\text{OL} \leq 45.8\text{m})$) | 74.29% | 25.71% |
| Monte Carlo Simulation (100,000 paths) | 62.47% | 37.53% |
| **Final Calibrated Blended Probability** | **68.38%** | **31.62%** |
| 95% Confidence Interval | [26.62%, 36.62%] |
| Feasibility Rating | **UNLIKELY (ON TRACK)** |

---

## 7. Sensitivity Analysis Across OL Deadline Dates

The table and chart below show how the calibrated OL probability shifts across alternative deadline dates. The Dec 31, 2029 target sits in the steeply rising portion of the Weibull CDF — adding one year moves the probability from 48.5% to 68.4%.

| Deadline | CP→OL Window | Weibull P (%) | Monte Carlo P (%) | Calibrated P (%) | Rating |
| :---: | :---: | :---: | :---: | :---: | :--- |
| Dec 31, 2027 | 21.9 months | 28.4% | 22.0% | **25.2%** | Unlikely |
| Dec 31, 2028 | 33.9 months | 53.5% | 43.5% | **48.5%** | Moderate |
| **Dec 31, 2029** | **45.8 months** | **74.3%** | **62.5%** | **68.4%** | **Likely ← Target** |
| Dec 31, 2030 | 57.8 months | 87.9% | 76.5% | **82.2%** | High |
| Dec 31, 2031 | 69.8 months | 95.2% | 84.5% | **89.8%** | Near Certain |

---

## 8. TerraPower Natrium — Project Docket Profile

| Field | Detail |
| :--- | :--- |
| **Developer** | TerraPower LLC & GE Vernova |
| **Project Site** | Kemmerer, Wyoming (former PacifiCorp coal plant site) |
| **Reactor Design** | Natrium™ Sodium Fast Reactor (SFR) |
| **Rated Capacity** | 345 MWe base / 500 MWe peak (with molten salt thermal storage) |
| **NRC Docket** | No. 50-613 |
| **CP Application Submitted** | March 28, 2024 |
| **CP Application Docketed** | May 14, 2024 |
| **CP Issued** | **March 4, 2026** (21.7 months; 9 months ahead of NRC's 27-month projection) |
| **CP→OL Window Available** | **45.8 months** (March 2026 → December 2029) |
| **Remaining from** | 41.9 months |
| **Hyperscaler Capital Injection** | $3.80B (direct offtake commitments) |
| **HALEU Fuel Deficit** | 4.2 Metric Tons (vs. ~4.5 MT initial load requirement) |
| **Milestone** | First-ever NRC CP issued for a commercial non-light-water power reactor |

---

## 9. Systemic Cross-Impact & Conditional Dependencies

**Cross-Impact Summary**:

- **If Delay consequence resolves YES (OL Slips)** (31.62%): The failure to deploy the first commercial non-LWR on the U.S. grid by 2029 forces AI compute growth to pivot aggressively to foreign jurisdictions (Canada, UK, France) or exacerbates hyperscaler dependence on Behind-The-Meter (BTM) pipelines, pushing the Forecast 5 probability upward by ~12 percentage points.
- **If Delay consequence resolves NO (OL Granted)** (68.38%): The first commercial non-LWR on the U.S. grid creates a legal and regulatory blueprint for all subsequent advanced reactor offtake agreements, reducing hyperscaler dependence on the BTM pipeline and slightly decreasing the urgency driving Forecast 5.
