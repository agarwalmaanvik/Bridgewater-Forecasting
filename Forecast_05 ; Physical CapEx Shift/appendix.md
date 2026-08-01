# Appendix : Hyperscaler Energy CapEx Retention Model ($\ge 50.0\%$ Allocation before Dec 31, 2027)

## 1. Executive Summary & Forecast 6 Target

**Forecast 6 Question ($Y_6$)**:
> *"Will the combined physical power and grid infrastructure allocation of the four major hyperscalers strictly equal or exceed 50.0% of their total annual CapEx before Dec 31, 2027?"*

### The CapEx Retention Thesis

The AI arms race has entered a new phase. In 2023-2024, the overwhelming majority of hyperscaler capital expenditures (CapEx) was allocated to purchasing silicon (GPUs/TPUs). However, as cluster sizes scale toward the gigawatt level, the bottleneck has shifted from acquiring chips to powering them. 

Because the physical infrastructure required to power these clusters is so capital intensive, we are modeling a **CapEx Retention / Survival** scenario. The question is not whether the threshold will be broken for the first time, but whether stochastic volatility in server/chip procurement pulls the trailing full-year average back *below* the 50.0% mark before the resolution deadline.

---

## 2. Empirical Proxy Baseline Extraction (The Truth)

A forensic audit of the Q1 2026 financial data reveals the true state of hyperscaler CapEx. To avoid accounting errors (such as conflating Income Statement operating expenses with Balance Sheet capital deployment), we extracted the exact gross additions to Property and Equipment (PP&E).

**Microsoft Balance Sheet Extraction:**
Quarter-over-quarter gross additions (June 30, 2025 to Sept 30, 2025):
*   **Total Gross PP&E Growth (Total CapEx Additions)**: $329,741M - $298,619M = **$31,122M**
*   **Physical Infrastructure Additions (Land + Buildings + Leaseholds)**:
    *   Land: +$112M
    *   Buildings: +$14,512M
    *   Leaseholds: +$1,493M
    *   **Total Physical CapEx**: **$16,117M**

**Empirical Proxy Anchor ($P_0$)**: Based on the verified balance sheet additions, Microsoft's physical infrastructure CapEx ratio was exactly **51.78%** ($16,117M / $31,122M). 
*(Note: We utilize Microsoft's 51.78% as the industry's proxy baseline. While Microsoft's sheer capital weight dominates the combined four-entity pool, Alphabet and Amazon operate with slightly higher silicon-to-shell ratios. Microsoft serves as the leading indicator.)*

---

## 3. Stochastic Retention Model (GBM)

To calculate the probability that the CapEx allocation *survives* strictly above the 50.0% threshold at the December 31, 2027 resolution date, we deploy a **Hierarchical Geometric Brownian Motion (GBM)** Monte Carlo simulation. 

Crucially, corporate capital expenditures are planned annually and reported quarterly. Modeling CapEx as a continuous daily process introduces artificial micro-variance. Therefore, we utilize **6 discrete quarterly steps** to properly model the rolling trailing-twelve-month (TTM) lumpy commitments.

To properly capture macroeconomic uncertainty, we run 1,000 "scenarios" (with 5,000 paths each). For each scenario, drift ($\mu$) and volatility ($\sigma$) are drawn from normal distributions to reflect uncertainty in the exact structural shift velocity.

### Model Parameters

| Parameter | Value | Justification |
| :--- | :--- | :--- |
| **$P_0$ (Current Proxy Baseline)** | **51.78%** | Extracted strictly from Q1 2026 MSFT PP&E gross additions. |
| **Target Threshold** | **50.0%** | The strict resolution criteria for the forecast. |
| **Drift ($\mu$)** | **+8.0% ($\pm$ 2.0%)** | Annualized expected growth rate of the infrastructure *share* of the budget. |
| **Volatility ($\sigma$)** | **15.0% ($\pm$ 3.0%)** | Represents the "lumpiness" of physical infrastructure spending. |
| **Time Horizon ($t$)** | **6 Quarters** | Mid-2026 to Dec 31, 2027 (Discrete quarterly steps). |

### The GBM Equation

$$P_t = P_0 \exp\left(\left(\mu - \frac{\sigma^2}{2}\right)t + \sigma W_t\right)$$

Where $W_t$ is a Wiener process tracking the stochastic quarterly variance of hyperscaler balance sheets over 6 discrete quarters. 

---

## 4. Hierarchical Monte Carlo Results

Running the two-tier stochastic retention model across **1,000 scenarios (x 5,000 paths)** across the 6 remaining quarters yields the following distribution:

*   **Scenarios Executed**: 1,000 (representing macroeconomic variance)
*   **Time Steps**: 6 Discrete Quarters
*   **Probability of Retention ($\ge 50.0\%$ at Resolution)**: **77.41%**
*   **95% Confidence Interval**: **[63.32%, 92.82%]**

---

## 5. Sensitivity Matrix: Volatility vs Drift Projection

To validate the robustness of the CapEx retention thesis, the model was tested across multiple combinations of physical infrastructure CapEx growth (Drift) and quarter-over-quarter spending lumpiness (Volatility).

| Annualized Volatility ($\sigma$) | Low Drift ($\mu=4.0\%$) | Base Drift ($\mu=8.0\%$) | High Drift ($\mu=12.0\%$) |
| :--- | :---: | :---: | :---: |
| Volatility = 10.0% | 76.22% | 88.46% | 95.47% |
| Volatility = 15.0% | 66.69% | **77.41%** | 85.93% |
| Volatility = 20.0% | 60.28% | 69.41% | 77.42% |
| Volatility = 25.0% | 55.93% | 63.94% | 70.88% |

> Even in a highly conservative scenario with extreme lumpiness (Volatility of 25.0%) and minimal growth (Low Drift of 4.0%), the mathematical momentum of the baseline implies a 55.93% chance that physical CapEx outpaces hardware CapEx at the resolution date.

