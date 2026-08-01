# Appendix : China Energy Buffer Resilience Model

## 1. Quantitative Model Architecture

Forecast 10 employs a **Physical Buffer-Capacity Monte Carlo Simulation (100,000 iterations)**. Instead of simulating a hypothetical war, the model strictly calculates the structural trajectory of China's aggregate oil resilience stack against a mathematically fixed geopolitical threshold (150 days of net seaborne imports).

The system buffer is defined as:
$$\text{Total Buffer} = X_{\text{Base\_Inventory}} + \Delta X_{\text{New\_CapEx}} + \Delta X_{\text{EV\_Agility}} - X_{\text{Friction}}$$

The forecast resolves **YES** if:
$$\text{Total Buffer} \ge \text{Target Threshold (1,590.0 M bbl)}$$

---

## 2. Input Features & Empirical Drivers

The model evaluates four core structural elements:

### **1. Target Threshold (The Resolvable Metric)**
* **Value**: **1,590.0 Million Barrels**
* **Mechanism**: Columbia SIPA data confirms China's 2025 net crude imports hit a record 11.6M bpd, with seaborne representing >90% (~10.6M bpd). A 150-day strategic buffer against a 10.6M bpd seaborne blockade equates precisely to 1.59 Billion barrels.

### **2. $X_{\text{Base\_Inventory}}$ (The Verified Foundation)**
* **Baseline Value**: **1,400.0 Million Barrels**
* **Mechanism**: Based on US EIA analysis and satellite tracking published in May 2026, China exited 2025 with ~1.4 Billion barrels of crude across its Strategic Petroleum Reserve (SPR) and commercial storage tank farms.

### **3. $\Delta X_{\text{New\_CapEx}}$ (Physical Expansion)**
* **Stochastic Value**: $\mu = 150.0 \text{ M bbl}, \sigma = 25.0 \text{ M bbl}$
* **Mechanism**: Reuters confirmed China is building 11 new storage sites adding 169 Million barrels of capacity by 2026. The Monte Carlo models how much of this new capacity is successfully constructed and physically *filled* (running at a ~430,000 bpd stockpiling rate).

### **4. $\Delta X_{\text{EV\_Agility}}$ (The Structural Substitution Advantage)**
* **Stochastic Value**: $\mu = 85.0 \text{ M bbl eq.}, \sigma = 15.0 \text{ M bbl}$
* **Mechanism**: Megacity Vehicle-to-Grid (V2G) elasticity. Tsinghua University research mapped 2,300 MW of V2G peak-shaving capacity in Shenzhen alone from 480,000 P-PEVs. Scaled nationally, EV penetration permanently displaces transport fuel demand, providing an equivalent "virtual" strategic reserve modeled here as 85 Million barrels of slack.

---

## 3. Simulation Results & Confidence Stability

The 100,000-iteration Monte Carlo injects variance into the construction timelines ($\sigma = 25.0$ M bbl) and the pace of EV grid integration ($\sigma = 15.0$ M bbl), alongside a generic friction penalty ($\mu = -20.0, \sigma = 10.0$) representing spot market price spikes that could temporarily halt China's 430k bpd filling rate.

```
------------------------------------------------------------------
Target 150-Day Threshold:     1590.0 M bbl
Base Verified Inventory:      1400.0 M bbl
------------------------------------------------------------------
Mean Simulated Total Buffer:  1615.0 M bbl (StdDev = 30.9)
Final Calibrated Probability: 79.14%
95% Confidence Interval:      [78.89%, 79.40%]
------------------------------------------------------------------
```

---

## 4. Systemic Cross-Impact & Conditional Dependencies

* **The Blockade Shield**: A 79.14% probability that China crosses the 150-day import threshold by 2028 indicates a structural neutralization of the Strait of Malacca "chokepoint" strategy historically favored by Western navies.
* **Autarky Catalyst**: Attaining absolute energy security acts as a permissive catalyst for broader geopolitical autonomy, which has downstream effects on technology bifurcation (Forecast 8).

---
