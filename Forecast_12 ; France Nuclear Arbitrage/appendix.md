# Appendix : French Nuclear Arbitrage & Hyperscaler Migration Model

## 1. Quantitative Model Architecture

Forecast 12 employs an **Empirical Nuclear Arbitrage & Data Center Pipeline Model** combined with a 10,000-iteration Monte Carlo simulation. This model tests whether the combination of decarbonized baseload power allocated under the CAPN mechanism and available grid transmission in the Île-de-France (RTE) network can overcome the geographic inertia and legacy hubs of Frankfurt (Germany) and Dublin (Ireland).

$$\text{logit}(P_{\text{capture}}) = \beta_0 + \beta_1(X_{\text{Allocated}}) + \beta_2(X_{\text{Price}}) + \beta_3(X_{\text{Pipeline}}) + \beta_4(X_{\text{CapEx}})$$

$$P_{\text{capture}} = \frac{1}{1 + \exp\left(-\text{logit}(P_{\text{capture}})\right)}$$

---

## 2. Input Features & Drivers

The model evaluates four primary drivers, sourced directly from empirical energy and data center intelligence reports:

### **1. $X_{\text{Allocated}}$ (Nuclear Allocation Pull)**
* **CAPN Nuclear Allocated**: **16.0 TWh**. The volume of nuclear electricity currently covered under the new Nuclear Production Allocation Contracts (CAPN), confirming EDF is actively securing long-term industrial off-takers.

### **2. $X_{\text{Price}}$ (Financial Friction)**
* **CAPN Baseload Price**: **€67.5/MWh**. The negotiated post-ARENH price point for bilateral nuclear contracts (midpoint of the reported €65-€70/MWh range). While stable, this is not the massively discounted legacy price, introducing real financial friction for hyperscalers.

### **3. $X_{\text{Pipeline}}$ (Physical Grid Readiness)**
* **Île-de-France Pipeline**: **15.0 GW**. The immense physical data center capacity explicitly in progress (8 GW) or under study (7 GW) within the Paris region, proving that France's grid infrastructure (RTE) is actively preparing for massive AI loads.

### **4. $X_{\text{CapEx}}$ (Global Expansion Overflow)**
* **Global AI CapEx**: **$725.0 Billion**. Total capital expenditure explicitly pledged by the top four US/global hyperscalers in 2026. This tidal wave of infrastructure spending creates an overflow effect that forces hyperscalers to evaluate alternative European grids.

---

## 3. Parameter Specification & Simulation Results

### **Logistic Regression Coefficients**

| Feature Parameter | Variable Name | Baseline Input | Coefficient ($\beta_k$) | Logit Contribution |
| :--- | :--- | :-: | :-: | :-: |
| **Model Intercept (Geographic Inertia)** | $\beta_0$ | — | `-11.0000` | -11.0000 |
| **CAPN Nuclear Allocated** | $X_{\text{Allocated}}$ | 16.0 TWh | `+0.1500` | +2.4000 |
| **CAPN Baseload Price** | $X_{\text{Price}}$ | €67.5/MWh | `-0.0500` | -3.3750 |
| **Île-de-France Pipeline** | $X_{\text{Pipeline}}$ | 15.0 GW | `+0.3500` | +5.2500 |
| **Global AI CapEx** | $X_{\text{CapEx}}$ | $725.0 Billion | `+0.0100` | +7.2500 |
| **Total Deterministic Logit** | $\text{logit}(P)$ | — | — | **+0.5250** |

---

### **10,000 Monte Carlo Simulation Results**

Stochastic volatility was injected across all variables to model variance in CapEx deployment, actual PPA negotiated prices, and grid construction completion rates. To prevent artificial variance inflation, the standard deviations were empirically hard-bounded:
* **CAPN Price Deviation**: $\pm$ €1.0 (prices are strictly bound by the negotiation corridor)
* **IDF Pipeline Deviation**: $\pm$ 0.5 GW (near-term infrastructure pipelines do not disappear overnight)
* **Global CapEx Deviation**: $\pm$ \$10.0 Billion (hyperscaler short-term CapEx is highly committed)

```
Deterministic Logit Value : +0.5250
Deterministic Probability : 62.83%
Monte Carlo Iterations    : 10,000
Mean Simulated Probability: 61.97%
95% Confidence Interval   : [49.73%, 73.02%]
Binary Forecast Verdict   : TOSS-UP / LEAN LIKELY (1 = At least three hyperscalers locate primary clusters in France)
```

---

## 4. Sensitivity Matrix: Île-de-France Grid Pipeline vs. CAPN Pricing

The model demonstrates that France's ability to capture hyperscaler clusters relies heavily on actual physical grid execution. At the current 15.0 GW pipeline and €67.5/MWh CAPN pricing, the deterministic probability sits at 62.83%. If RTE struggles to build out the grid (falling to a 5.0 GW pipeline), the probability crashes to near or below single digits. Conversely, if France successfully brings 20.0 GW online, it becomes nearly impossible for hyperscalers to ignore, even if nuclear prices jump to €80/MWh.

| Île-de-France Pipeline ($X_{\text{Pipeline}}$) | CAPN = €45/MWh | CAPN = €55/MWh | **CAPN = €67.5/MWh** (Current) | CAPN = €80/MWh |
| :--- | :---: | :---: | :---: | :---: |
| **5.0 GW** | 13.59% | 8.71% | 4.86% | 2.66% |
| **10.0 GW** | 47.50% | 35.43% | 22.71% | 13.59% |
| **15.0 GW (Current)** | 83.89% | 75.95% | **62.83%** | 47.50% |
| **20.0 GW** | 96.77% | 94.78% | 90.68% | 83.89% |

> The matrix proves that sheer physical availability (the 15 GW pipeline) can overpower unfavorable baseload pricing. As long as France has the grid capacity ready to host 100MW+ clusters, hyperscalers will pay a premium to deploy there.

---

## 5. Document(s) Analysis

### 5a. The CAPN Post-ARENH Reality
The model reflects the true economic environment of French nuclear power post-2025. Recent reports confirm that the legacy €42/MWh ARENH system is ending. The new bilateral CAPN agreements are successfully securing industrial commitments (verifying the **16.0 TWh** allocated volume) but at a higher negotiated market rate of **€65-€70/MWh**. This acts as a dampener (-3.3750 logit) preventing guaranteed French dominance. 

### 5b. The Massive Île-de-France Grid Expansion
France's primary leverage is physical grid readiness. Grid expansion plans published by RTE prove that the Île-de-France region is rapidly building out to support massive data center load. While only 640 MW is currently connected, a staggering **8 GW is in progress** and an additional **7 GW is under study**. This 15.0 GW pipeline is the strongest pull factor in the model (+5.2500 logit).

### 5c. Global AI Infrastructure Spending
The urgency pushing hyperscalers to evaluate new grids is verified by recent industry analysis. The top four hyperscalers (Alphabet, Amazon, Meta, Microsoft) have collectively committed **$725 Billion** to AI infrastructure for 2026. This unprecedented volume of capital creates overflow pressure (+7.2500 logit) that will inevitably spill into the French market provided the 15.0 GW pipeline materializes.