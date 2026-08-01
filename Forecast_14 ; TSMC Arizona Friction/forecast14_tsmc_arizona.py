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
    B1_GRID = df_param.loc['B1_GRID', 'value']
    B2_POWR = df_param.loc['B2_POWR', 'value']
    B3_LABR = df_param.loc['B3_LABR', 'value']
    B4_WATR = df_param.loc['B4_WATR', 'value']
    B5_YLD = df_param.loc['B5_YLD', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']
    STD_BASE = df_param.loc['STD_BASE', 'value']
    MC_DECAY = df_param.loc['MC_DECAY', 'value']

X_Grid = 48.34      
X_Power = 1200.0    
X_Labor = 10000.0   
X_Water = 71.50     
X_Yield = 100.28    

STD_GRID = STD_BASE * 0.5
STD_LABR = STD_BASE * 100.0
STD_YLD = STD_BASE * 0.1

logit_det = B0 + (B1_GRID * X_Grid) + (B2_POWR * X_Power) + (B3_LABR * X_Labor) + \
            (B4_WATR * X_Water) + (B5_YLD * X_Yield)
prob_det = 1 / (1 + np.exp(-logit_det))

np.random.seed(42)
sim_grid = np.random.normal(X_Grid, STD_GRID, N_SIMS)
sim_labor = np.random.normal(X_Labor, STD_LABR, N_SIMS)
sim_yield = np.random.normal(X_Yield, STD_YLD, N_SIMS)

sim_logits = B0 + (B1_GRID * sim_grid) + (B2_POWR * X_Power) + (B3_LABR * sim_labor) + \
             (B4_WATR * X_Water) + (B5_YLD * sim_yield) - MC_DECAY
             
sim_probs = 1 / (1 + np.exp(-sim_logits))
prob_mc = np.mean(sim_probs)
ci_low = np.percentile(sim_probs, 2.5) * 100
ci_high = np.percentile(sim_probs, 97.5) * 100

print("==================================================================")
print("FORECAST 14: TSMC Arizona Capacity Under-Utilization")
print("==================================================================")
print(f"Utility HV Backlog:           {X_Grid} Months")
print(f"Peak Power Load:              {X_Power} MW")
print(f"Labor Deficit:                {X_Labor:,.0f} Workers/Year")
print(f"Water Scarcity Index:         {X_Water}")
print(f"Wafer Yield Parity:           {X_Yield}%")
print("------------------------------------------------------------------")
print(f"Deterministic Logit:          {logit_det:+.4f}")
print(f"Deterministic Probability:    {prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Prob:  {prob_mc*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")

results = {
    "forecast": "FORECAST 14 — TSMC Arizona Capacity Under-Utilization Model",
    "target": "Will Arizona logic output print <30% (<18,000 wafers/month) of max capacity in 2027?",
    "inputs": {
        "utility_hv_backlog_months": X_Grid,
        "peak_power_load_mw": X_Power,
        "labor_deficit_headcount": X_Labor,
        "water_scarcity_index": X_Water,
        "wafer_yield_parity_pct": X_Yield
    },
    "probabilities": {
        "deterministic_prob_pct": round(prob_det * 100, 2),
        "monte_carlo_prob_pct": round(prob_mc * 100, 2),
        "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
    }
}

