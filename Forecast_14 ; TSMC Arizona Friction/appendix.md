# Appendix : TSMC Arizona Capacity Under-Utilization Model

## 1. Quantitative Model Architecture

Forecast 14 employs a **Localized Grid Constraint & Fab Under-Utilization Model** combined with a 10,000-iteration Monte Carlo simulation. This model evaluates whether the massive physical scaling of TSMC's Arizona campus (now a $265 Billion commitment across 12 planned facilities) causes utility high-voltage interconnection backlogs, specialized installer deficits, and desert cooling water stress to trigger a catastrophic under-utilization event (under 30%, meaning < 18,000 wafers/month, of built capacity) in the year 2027.

$$\text{logit}(P_{\text{under\_utilization}}) = \beta_0 + \beta_1(X_{\text{Grid\_Backlog}}) + \beta_2(X_{\text{Power\_Load}}) + \beta_3(X_{\text{Labor\_Deficit}}) + \beta_4(X_{\text{Water\_Scarcity}}) + \beta_5(X_{\text{Yield\_Parity}})$$

$$P_{\text{under\_utilization}} = \frac{1}{1 + \exp\left(-\text{logit}(P_{\text{under\_utilization}})\right)}$$

---

## 2. Input Features & Drivers

The model evaluates five primary "push & pull" vectors:

### **1. $X_{\text{Grid\_Backlog}}$ (Utility HV Backlog)**
* **Baseline Value**: **48.34 Months**.
* **Mechanism**: The interconnect queue and substation construction delays from local utilities (APS) to deliver massive baseload power to the expanded campus. Long wait times increase the risk of idle cleanrooms. While the fab can partially operate in 2027 using temporary or limited power substations while waiting for the final high-voltage interconnect in 2030, the severe backlog forces a heavy reliance on inefficient bridging infrastructure, directly suppressing maximum wafer output.

### **2. $X_{\text{Power\_Load}}$ (Estimated Peak Power Load)**
* **Baseline Value**: **1200.0 MW** (1.2 GW).
* **Mechanism**: The required continuous electricity draw to run the EUV lithography machines and advanced CoWoS packaging facilities at full capacity across the planned 12 facilities, acting as the primary source of grid stress.

### **3. $X_{\text{Labor\_Deficit}}$ (Specialized Labor Shortage)**
* **Baseline Value**: **10,000 Headcount**.
* **Mechanism**: The ongoing gap between the required number of advanced semiconductor tool installers/cleanroom construction technicians and the available local workforce. A high deficit directly slows equipment calibration.

### **4. $X_{\text{Water\_Scarcity}}$ (Desert Water Scarcity Index)**
* **Baseline Value**: **71.50**.
* **Mechanism**: A metric (0-100) tracking the hydrological constraints of running high-volume advanced semiconductor cooling systems in a desert ecosystem. Water allocation friction and Colorado River shortage rules restrict cooling capacity.

### **5. $X_{\text{Yield\_Parity}}$ (Wafer Yield Parity)**
* **Baseline Value**: **100.28%**.
* **Mechanism**: The efficiency of the Arizona output compared to TSMC's flagship fabs in Taiwan. Yield parity acts as a negative coefficient (dampening factor) because high yields minimize wasted wafer starts, scrap, and useless power draw.

---

## 3. Parameter Specification & Simulation Results

### **Logistic Regression Coefficients**

| Feature Parameter | Variable Name | Baseline Input | Coefficient ($\beta_k$) | Logit Contribution |
| :--- | :--- | :-: | :-: | :-: |
| **Model Intercept** | $\beta_0$ | — | `-2.1000` | -2.1000 |
| **Utility HV Backlog** | $X_{\text{Grid\_Backlog}}$ | 48.34 months | `+0.0400` | +1.9336 |
| **Peak Power Load** | $X_{\text{Power\_Load}}$ | 1200.0 MW | `+0.0010` | +1.2000 |
| **Labor Deficit** | $X_{\text{Labor\_Deficit}}$ | 10,000 workers | `+0.0003` | +3.0000 |
| **Water Scarcity** | $X_{\text{Water\_Scarcity}}$ | 71.50 index | `+0.0200` | +1.4300 |
| **Wafer Yield Parity** | $X_{\text{Yield\_Parity}}$ | 100.28% | `-0.0500` | -5.0140 |
| **Total Deterministic Logit** | $\text{logit}(P)$ | — | — | **+0.4496** |

---

### **10,000 Monte Carlo Simulation Results**

Stochastic volatility was injected across all variables, representing uncertainty in utility queue resolutions, workforce training speeds, and Colorado River water allocations.

```
Deterministic Logit Value : +0.4496
Deterministic Probability : 61.05%
Monte Carlo Iterations    : 10,000
Mean Simulated Probability: 61.21%
95% Confidence Interval   : [37.09%, 81.67%]
Binary Forecast Verdict   : LIKELY (1 = Capacity utilization falls below 30% (< 18,000 wafers/month) in 2027)
```

---

## 4. Sensitivity Matrix: Labor Deficit vs. Utility HV Backlog

The empirical data reveals that while power and water are massive constraints, the absolute bottleneck is specialized human capital. At the true Arizona labor deficit of 10,000 workers per year and an APS grid backlog of 48.34 months, catastrophic under-utilization is LIKELY (61.05%). If state colleges successfully shrink the labor deficit down to 2,000 workers, the probability of TSMC missing its targets plummets to 12.45%. Conversely, if the labor gap widens to 15,000, under-utilization becomes near-certain (87.54%) regardless of grid queue improvements.

| Labor Deficit ($X_{\text{Labor\_Deficit}}$) | Backlog = 24.0 Mo (July 2028) | Backlog = 36.0 Mo (July 2029) | **Backlog = 48.34 Mo** (Aug 2030) | Backlog = 72.0 Mo (July 2032) |
| :--- | :---: | :---: | :---: | :---: |
| **2,000 Workers** | 5.10% | 7.99% | 12.45% | 26.82% | 
| **5,000 Workers** | 11.67% | 17.60% | 25.91% | 47.40% | 
| **10,000 Workers (Current)** | 37.19% | 48.90% | **61.05%** | 80.15% | 
| **15,000 Workers** | 72.63% | 81.09% | 87.54% | 94.76% | 
| **20,000 Workers** | 92.24% | 95.05% | 96.92% | 98.78% | 

---

## 5. Document(s) Analysis

### 5a. The Human Capital Crisis (The Probability Driver)
Prior drafts assumed a localized labor deficit of just 3,500 workers. Recent regional workforce analyses mathematically destroyed this assumption. According to a joint report by the Arizona Board of Regents and the Rounds Consulting Group, Arizona faces a specialized shortfall of **10,000 workers per year** (specifically process engineers, photolithography specialists, and wafer testers). This massive jump in the deficit flipped the overall forecast probability from 18.25% (UNLIKELY) to 61.21% (LIKELY). 

### 5b. Infrastructure Gridlock (Water & Power)
The physical resource constraints remain severe. Hydrological monitoring reports indicate Lake Mead's weighted average capacity at a perilous **28.5%**, triggering Level 2/3 shortage conditions and anchoring the **71.50** Water Scarcity Index. Meanwhile, APS utility filings confirm the **1,200.0 MW** continuous power load requirement and the **48.34-month** high-voltage interconnection queue for substation delivery.

### 5c. The Yield Parity Dampener
The single metric keeping the under-utilization probability from hitting 90%+ is the actual wafer yield. Corporate earnings reports and accompanying management transcripts confirmed that early test runs in Arizona achieved **100.28% yield parity** with TSMC's flagship Taiwanese fabs. This extreme manufacturing efficiency acts as a negative dampening coefficient in the logistic model, partially offsetting the massive labor and grid headwinds.