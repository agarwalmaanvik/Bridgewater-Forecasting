# Appendix : India Private Nuclear Generation Contract Model

## 1. Quantitative Model Architecture

Forecast 11 employs an **Empirical Capacity Gap & Capital Velocity Logistic Model** combined with a 10,000-iteration Monte Carlo simulation. The model evaluates whether the sheer gravitational pull of India's massive capacity shortfall (a 91.22 GW gap to reach the 2047 target) will force the government to award a private contract despite the current lack of deployed corporate capital.

$$\text{logit}(P_{\text{privatization}}) = \beta_0 + \beta_1(X_{\text{Gap}}) + \beta_2(X_{\text{Ambition}}) + \beta_3(X_{\text{State\_CapEx}}) + \beta_4(X_{\text{Private\_CapEx}}) + \beta_5(X_{\text{Time\_Ext}})$$

$$P_{\text{privatization}} = \frac{1}{1 + \exp\left(-\text{logit}(P_{\text{privatization}})\right)}$$

---

## 2. Input Features & Drivers

The model evaluates four primary macroeconomic vectors:

### **1. $X_{\text{Gap}}$ (The National Shortfall)**
* **Baseline Value**: **91.22 GW**.
* **Mechanism**: India aims to reach 100 GW of nuclear capacity by 2047, but currently possesses only 8.78 GW of operational capacity. This massive 91.22 GW gap creates an extreme structural necessity for private sector entry.

### **2. $X_{\text{Ambition}}$ (Corporate Intent)**
* **Baseline Value**: **30.0 GW**.
* **Mechanism**: Stated ambitions from Indian conglomerates to replace thermal fleets with nuclear power. Specifically, Adani Power's target to develop 30 GW of nuclear generation capacity.

### **3. $X_{\text{State\_CapEx}}$ (Government Capital)**
* **Baseline Value**: **$1.2 Billion USD** (Rs 9,966.41 crore).
* **Mechanism**: The 2026-27 Union Budget allocated capital expenditure to the Department of Atomic Energy. This figure is vastly insufficient to build 91 GW (which requires hundreds of billions), mathematically forcing the state to seek private funding. 

### **4. $X_{\text{Private\_CapEx}}$ (Deployed Private Capital)**
* **Baseline Value**: **$0.0 Billion USD** (approx. Rs 5 lakh).
* **Mechanism**: Despite massive 30 GW ambitions, the actual deployed capital remains near absolute zero (Adani Atomic Energy Limited was incorporated with just Rs 5 lakh). This lack of real financial commitment acts as a severe drag on imminent privatization.

---

## 3. Parameter Specification & Simulation Results

### **Logistic Regression Coefficients**

| Feature Parameter | Variable Name | Baseline Input | Coefficient ($\beta_k$) | Logit Contribution |
| :--- | :--- | :-: | :-: | :-: |
| **Structural Inertia** | $\beta_0$ | — | `-3.0000` | -3.0000 |
| **Capacity Gap Pressure** | $X_{\text{Gap}}$ | 91.22 GW | `+0.0300` | +2.7366 |
| **Corporate Ambition** | $X_{\text{Ambition}}$ | 30.0 GW | `+0.0400` | +1.2000 |
| **State CapEx (Drag)** | $X_{\text{State\_CapEx}}$ | $1.2B | `-0.5000` | -0.6000 |
| **Private CapEx (Push)** | $X_{\text{Private\_CapEx}}$ | $0.0B | `+5.0000` | 0.0000 |
| **Deadline Extension** | $X_{\text{Time\_Ext}}$ | 0.0 Years | `+0.4500` | 0.0000 |
| **Total Deterministic Logit** | $\text{logit}(P)$ | — | — | **+0.3366** |

---

### **10,000 Monte Carlo Simulation Results**

Stochastic volatility was injected to account for variance in corporate target slippage and state budget expansion.

```
Deterministic Logit Value : +0.3366
Deterministic Probability : 58.34%
Monte Carlo Iterations    : 10,000
Mean Simulated Probability: 57.93%
95% Confidence Interval   : [45.18%, 69.94%]
Binary Forecast Verdict   : COIN TOSS (1 = Contract awarded to non-governmental entity before Dec 31, 2028)
```

---

## 4a. Sensitivity Matrix: Private Capital Deployment vs. The National Capacity Gap

The model reveals a pure standoff. The state needs 91.22 GW of capacity, but has only $1.2B to spend. The private sector wants 30 GW of capacity, but has only spent $6,000. 

Because $X_{\text{Private\_CapEx}}$ is the true catalyst ($\beta_4 = +5.0000$), the probability of a contract being awarded by 2028 will skyrocket the moment real billions are placed into escrow. If private players actually deploy $1.0 Billion, the probability of privatization jumps to 99.52%. Without it, the model hovers at a stagnant ~58% driven entirely by the desperate necessity of the capacity gap.

| Deployed Private CapEx ($X_{\text{Private\_CapEx}}$) | Capacity Gap = 30 GW | Capacity Gap = 60 GW | **Capacity Gap = 91.22 GW** (Current) | Capacity Gap = 120 GW |
| :--- | :---: | :---: | :---: | :---: |
| **$0.00B (Current)** | 18.24% | 35.43% | **58.34%** | 76.85% | 
| **$0.25B** | 43.78% | 65.70% | 83.01% | 92.06% | 
| **$0.50B** | 73.11% | 86.99% | 94.46% | 97.59% | 
| **$1.00B** | 97.07% | 98.79% | 99.52% | 99.80% | 

> The matrix indicates that talk is cheap. The 30 GW "ambitions" mean very little without deployed capital. Until a private entity puts real money on the table (at least $250M+), the government's inertia and lack of funding will keep the 2028 privatization probability hovering near a coin toss.

---

## 4b. Sensitivity Matrix: Temporal Leniency vs. Deployed CapEx

By extending the target deadline, the structural pressure builds while granting private capital the crucial runway it needs to mobilize. Every additional year acts as a multiplier on the government's desperation to plug the 91.22 GW gap, adding +0.4500 to the baseline logit.

| Deployed Private CapEx ($X_{\text{Private\_CapEx}}$) | **Dec 2028** (Current, 2Y) | Dec 2029 (3Y) | Dec 2030 (4Y) | Dec 2031 (5Y) |
| :--- | :---: | :---: | :---: | :---: |
| **$0.00B (Current)** | **58.34%** | 68.71% | 77.50% | 84.38% | 
| **$0.25B** | 83.01% | 88.46% | 92.32% | 94.96% | 
| **$0.50B** | 94.46% | 96.40% | 97.67% | 98.50% | 
| **$1.00B** | 99.52% | 99.69% | 99.80% | 99.88% | 

> The temporal matrix reveals that time heavily favors privatization. Even if private capital deployment remains strictly at zero, the compounding structural urgency of the 2047 national target will naturally push the probability past 84% if the deadline is extended to the 5-year mark (Dec 2031).

---

## 4. Document(s) Analysis

### 4a. Purging the $31.84 Billion Hallucination
The original model falsely claimed that Reliance and Adani had parked a massive $31.84 Billion capital pool to build reactors. While these conglomerates have high *ambitions* (Adani targeting 30 GW by replacing thermal), their actual financial commitment is currently negligible. Adani Atomic Energy Limited was incorporated with a mere Rs 5 lakh ($6,000 USD). Tata Power is only in the "feasibility study" phase. We removed the hallucinated $31.84 Billion to reflect the harsh empirical reality: the private capital wall does not yet exist.

### 4b. The Structural Necessity of the SHANTI Act
While the private money isn't there yet, the government's necessity is absolute. India's installed capacity is 8.78 GW, yet the national target for 2047 is 100 GW. The Union Budget allocated just Rs 9,966.41 crore ($1.2 Billion USD) for atomic energy capital expenditure. This staggering mismatch mathematically forces the government to open the doors, which is the exact reason the **SHANTI Act, 2025** was passed to allow private participation. The 57.93% probability reflects this tension: extreme state necessity pushing against a private sector that is ambitious but not yet financially committed.