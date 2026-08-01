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
    B1_DEF = df_param.loc['B1_DEF', 'value']
    B2_ROLL = df_param.loc['B2_ROLL', 'value']
    B3_RESH = df_param.loc['B3_RESH', 'value']
    B4_GRID = df_param.loc['B4_GRID', 'value']
    B5_MAND = df_param.loc['B5_MAND', 'value']
    B6_FED = df_param.loc['B6_FED', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']
    STD_BASE = df_param.loc['STD_BASE', 'value']
    MC_DECAY = df_param.loc['MC_DECAY', 'value']

X_Deficit = 1.90     
X_Rollover = 16.0    
X_Reshoring = 52.70  
X_Grid = 31.80       
X_Mandatory = 6.24   
X_Fed = 0.00         

STD_DEF = STD_BASE * 0.1
STD_ROLL = STD_BASE * 2.0
STD_RESH = STD_BASE * 10.0
STD_GRID = STD_BASE * 5.0
STD_MAND = STD_BASE * 0.5
STD_FED = STD_BASE * 1.0

logit_det = B0 + (B1_DEF * X_Deficit) + (B2_ROLL * X_Rollover) + (B3_RESH * X_Reshoring) + \
            (B4_GRID * X_Grid) + (B5_MAND * X_Mandatory) + (B6_FED * X_Fed)
prob_det = 1 / (1 + np.exp(-logit_det))

np.random.seed(82)
sim_def = np.random.normal(X_Deficit, STD_DEF, N_SIMS)
sim_roll = np.random.normal(X_Rollover, STD_ROLL, N_SIMS)
sim_resh = np.random.normal(X_Reshoring, STD_RESH, N_SIMS)
sim_grid = np.random.normal(X_Grid, STD_GRID, N_SIMS)
sim_mand = np.random.normal(X_Mandatory, STD_MAND, N_SIMS)
sim_fed = np.random.normal(X_Fed, STD_FED, N_SIMS)

sim_logits = B0 + (B1_DEF * sim_def) + (B2_ROLL * sim_roll) + (B3_RESH * sim_resh) + \
             (B4_GRID * sim_grid) + (B5_MAND * sim_mand) + (B6_FED * sim_fed) - MC_DECAY
             
sim_probs = 1 / (1 + np.exp(-sim_logits))
prob_mc = np.mean(sim_probs)
ci_low = np.percentile(sim_probs, 2.5) * 100
ci_high = np.percentile(sim_probs, 97.5) * 100

print("==================================================================")
print("FORECAST 16: Definitive Capital Identity Lock")
print("==================================================================")
print(f"Deficit Floor:                ${X_Deficit} Trillion")
print(f"Rollover Velocity:            ${X_Rollover} Trillion/Year")
print(f"Reshoring Subsidies:          ${X_Reshoring} Billion")
print(f"Grid Support Outlays:         ${X_Grid} Billion")
print(f"Mandatory Spending Growth:    {X_Mandatory}%")
print(f"Fed Rate Cuts Expected:       {X_Fed} (bps/100)")
print("------------------------------------------------------------------")
print(f"Deterministic Logit:          {logit_det:+.4f}")
print(f"Deterministic Probability:    {prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Prob:  {prob_mc*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")

results = {
    "forecast": "FORECAST 16 — Definitive Capital Identity Lock Model",
    "target": "Will annualized US Federal net interest outlays officially breach $1.50 Trillion before Dec 31, 2028?",
    "inputs": {
        "deficit_floor_trillions": X_Deficit,
        "rollover_velocity_trillions": X_Rollover,
        "reshoring_subsidies_billions": X_Reshoring,
        "grid_support_outlays_billions": X_Grid,
        "mandatory_spending_growth_pct": X_Mandatory,
        "fed_rate_cuts_expected": X_Fed
    },
    "probabilities": {
        "deterministic_prob_pct": round(prob_det * 100, 2),
        "monte_carlo_prob_pct": round(prob_mc * 100, 2),
        "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
    }
}

