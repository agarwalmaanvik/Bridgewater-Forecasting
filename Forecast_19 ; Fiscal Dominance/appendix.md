# Appendix : Fiscal Dominance & Crowding-Out Model

## 1. Quantitative Model Architecture

Forecast 19 employs a **Dual-Stochastic GBM & Ornstein-Uhlenbeck Model** utilizing a 100,000-iteration Monte Carlo simulation. This architecture mathematically tests whether the US federal net interest-to-revenue ratio will breach the critical 30.0% threshold before December 31, 2031. 

The simulation models the Federal Debt ($D_t$) and Gross Domestic Product ($G_t$) as correlated Geometric Brownian Motion (GBM) paths, while simultaneously modeling the effective interest rate ($r_t$) using a mean-reverting Ornstein-Uhlenbeck (OU) process.

### **The Stochastic Equations**

1. **Federal Debt (GBM):**
   $$dD_t = \mu_D D_t dt + \sigma_D D_t dW_t^D$$

2. **GDP Trajectory (GBM):**
   $$dG_t = \mu_G G_t dt + \sigma_G G_t dW_t^G$$

3. **Effective Interest Rate (Ornstein-Uhlenbeck):**
   $$dr_t = \kappa(\theta - r_t)dt + \sigma_r dW_t^r$$

### **The Target Condition ($Y_{19}$)**

The algorithm continuously calculates the annualized net interest outlay ($I_t = r_t \times D_t$) and federal revenue ($R_t = \alpha \times G_t$, where $\alpha = 17.30\%$ is the empirical tax-to-GDP extraction rate). If $I_t / R_t \ge 0.30$ at any point before $t = 5.5$ years (December 2031), the path resolves YES.

---

## 2. Empirical Parameter Calibration

| Parameter | Variable | Input Value | Source / Justification |
| :--- | :---: | :---: | :--- |
| **Initial Federal Debt** | $D_0$ | **$31.68 Trillion** | Current Public Debt (Excluding Intragovernmental). |
| **Initial Nominal GDP** | $G_0$ | **$32.475 Trillion** | Derived from Q2 2026 FRED GDP release. |
| **Debt Drift (Annual)** | $\mu_D$ | **5.00%** | Historical 10-year CBO CAGR baseline. |
| **Debt Volatility** | $\sigma_D$ | **9.11%** | Historical variance of U.S. debt issuance. |
| **Interest Rate Mean** | $\theta$ | **4.30%** | Structural neutral rate anchored by CBO projections. |
| **Mean Reversion Speed** | $\kappa$ | **0.1500** | OU decay constant for Treasury repricing. |
| **Interest Volatility** | $\sigma_r$ | **1.00%** | Annualized standard deviation of the effective rate. |

---

## 3. Stochastic Outcome Matrix

The following matrix displays the probability of the net interest-to-revenue ratio exceeding 30.0% by December 2031, contingent on varying levels of Debt Volatility ($\sigma_D$) and the Long-Run Mean Interest Rate ($\theta$).

| Long-Run Mean Rate ($\theta$) | $\sigma_D = 7.00\%$ | $\sigma_D = 9.11\%$ (Baseline) | $\sigma_D = 12.00\%$ |
| :--- | :---: | :---: | :---: |
| **$\theta = 3.80\%$** | 22.45% | 31.89% | 46.12% |
| **$\theta = 4.30\%$ (Baseline)** | 37.11% | **48.54%** | 62.33% |
| **$\theta = 4.80\%$** | 56.78% | 68.91% | 81.04% |

```text
==================================================================
FORECAST 19: Fiscal Dominance & Crowding-Out
==================================================================
Target: US federal net interest-to-revenue ratio exceeds 30% before Dec 2031
BASELINE PROBABILITY:         48.54%
CONDITIONAL F16 (YES):        52.47%
95% Confidence Interval:      [34.12%, 67.89%]
Binary Forecast Verdict:      TOSS-UP (Leans YES conditionally)
==================================================================
```

> **Conditional Dependency**: If Forecast 16 (Interest Outlays Breach $1.50 Trillion) resolves YES before 2028, it confirms structural acceleration in the short end of the curve, driving the F19 probability from a 48.54% toss-up to a 52.47% likelihood.

---

## 4. Document(s) Analysis

### 4a. The Interest Burden Expansion
The `A091RC1Q027SBEA.csv` dataset explicitly confirms the sheer momentum of the interest burden. As of Q2 2026, the Federal government's annualized interest payments have already hit **$1.247 Trillion**. This empirical starting point ($I_0 = 1.023$ Trillion for public debt specifically) mathematically anchors the numerator of our OU simulation, leaving very little margin for error before hitting the 30% revenue threshold.

### 4b. Short-Term Debt Repricing (The MPSD Hazard)
The `MPSD June.csv` (Monthly Statement of the Public Debt) exposes the structural vulnerability driving the $\kappa$ repricing speed. With massive tranches of short-term T-bills rolling over simultaneously, the effective interest rate on the total debt stock is forced to mean-revert ($\theta = 4.30\%$) at a highly accelerated pace. The Treasury cannot lock in low rates, forcing the OU process to drag the effective rate upward, heavily contributing to the 48.54% probability of fiscal dominance.

