import os
import json
import numpy as np

OUTPUT_DIR = "."

import pandas as pd
import os

param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    B0 = df_param.loc['B0', 'value']
    B1_FISC = df_param.loc['B1_FISC', 'value']
    B2_RESH = df_param.loc['B2_RESH', 'value']
    B3_MOM = df_param.loc['B3_MOM', 'value']
    B4_COV = df_param.loc['B4_COV', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']
    STD_BASE = df_param.loc['STD_BASE', 'value']
    MC_DECAY = df_param.loc['MC_DECAY', 'value']

X_Fiscal = 2.939    
X_Reshoring = 84.50 
X_Momentum = 0.800  
X_Coverage = 2.73   

STD_FISC = STD_BASE * 0.5
STD_RESH = STD_BASE * 50.0
STD_MOM = STD_BASE * 1.5
STD_COV = STD_BASE * 2.0

logit_det = B0 + (B1_FISC * X_Fiscal) + (B2_RESH * X_Reshoring) + (B3_MOM * X_Momentum) + (B4_COV * X_Coverage)
prob_det = 1 / (1 + np.exp(-logit_det))

np.random.seed(42)
sim_fisc = np.random.normal(X_Fiscal, STD_FISC, N_SIMS)
sim_resh = np.random.normal(X_Reshoring, STD_RESH, N_SIMS)
sim_mom = np.random.normal(X_Momentum, STD_MOM, N_SIMS)
sim_cov = np.random.normal(X_Coverage, STD_COV, N_SIMS)

sim_logits = B0 + (B1_FISC * sim_fisc) + (B2_RESH * sim_resh) + (B3_MOM * sim_mom) + (B4_COV * sim_cov) - MC_DECAY
             
sim_probs = 1 / (1 + np.exp(-sim_logits))
prob_mc = np.mean(sim_probs)
ci_low = np.percentile(sim_probs, 2.5) * 100
ci_high = np.percentile(sim_probs, 97.5) * 100

print("==================================================================")
print("FORECAST 15: Sovereign Gold Revaluation")
print("==================================================================")
print(f"Fiscal Drag (Deficit+Interest): ${X_Fiscal} Trillion")
print(f"Reshoring Subsidies:            ${X_Reshoring} Billion")
print(f"CB Net Purchases:               {X_Momentum*1000} Tonnes/Year")
print(f"Gold-to-Debt Coverage Ratio:    {X_Coverage}%")
print("------------------------------------------------------------------")
print(f"Deterministic Logit:          {logit_det:+.4f}")
print(f"Deterministic Probability:    {prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Prob:  {prob_mc*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")

results = {
    "forecast": "FORECAST 15 — Sovereign Gold Revaluation Model",
    "target": "Will physical Gold (XAU/USD) close above $7,000 before Dec 31, 2030?",
    "inputs": {
        "fiscal_drag_trillions": X_Fiscal,
        "reshoring_subsidies_billions": X_Reshoring,
        "cb_net_purchases_tonnes": X_Momentum * 1000,
        "gold_debt_coverage_pct": X_Coverage
    },
    "probabilities": {
        "deterministic_prob_pct": round(prob_det * 100, 2),
        "monte_carlo_prob_pct": round(prob_mc * 100, 2),
        "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
    }
}

