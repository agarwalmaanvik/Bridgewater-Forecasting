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
    B1_VEL = df_param.loc['B1_VEL', 'value']
    B2_GAP = df_param.loc['B2_GAP', 'value']
    B3_PREM = df_param.loc['B3_PREM', 'value']
    B4_REST = df_param.loc['B4_REST', 'value']
    B5_TREAS = df_param.loc['B5_TREAS', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']
    STD_VEL = df_param.loc['STD_VEL', 'value']
    MC_DECAY = df_param.loc['MC_DECAY', 'value']

X_Velocity = 185.0    
X_Gap = 1.15          
X_Premium = 38.45     
X_Restrictions = 88.54
X_Treasuries = 859.05 

STD_GAP = STD_VEL * 0.01
STD_PREM = STD_VEL * 0.5

logit_det = B0 + (B1_VEL * X_Velocity) + (B2_GAP * X_Gap) + (B3_PREM * X_Premium) + \
            (B4_REST * X_Restrictions) + (B5_TREAS * X_Treasuries)
prob_det = 1 / (1 + np.exp(-logit_det))

np.random.seed(42)
sim_vel = np.random.normal(X_Velocity, STD_VEL, N_SIMS)
sim_gap = np.random.normal(X_Gap, STD_GAP, N_SIMS)
sim_prem = np.random.normal(X_Premium, STD_PREM, N_SIMS)

sim_logits = B0 + (B1_VEL * sim_vel) + (B2_GAP * sim_gap) + (B3_PREM * sim_prem) + \
             (B4_REST * X_Restrictions) + (B5_TREAS * X_Treasuries) - MC_DECAY
             
sim_probs = 1 / (1 + np.exp(-sim_logits))
prob_mc = np.mean(sim_probs)
ci_low = np.percentile(sim_probs, 2.5) * 100
ci_high = np.percentile(sim_probs, 97.5) * 100

print("==================================================================")
print("FORECAST 13: People's Bank of China Gold Reserve Hoarding")
print("==================================================================")
print(f"Accumulation Velocity:        {X_Velocity} Tonnes/Year")
print(f"Sovereign Safety Gap:         {X_Gap}%")
print(f"Shanghai Physical Premium:    ${X_Premium}/oz")
print(f"Retail Restrictions Index:    {X_Restrictions}")
print(f"US Treasury Holdings:         ${X_Treasuries} Billion")
print("------------------------------------------------------------------")
print(f"Deterministic Logit:          {logit_det:+.4f}")
print(f"Deterministic Probability:    {prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Prob:  {prob_mc*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")

results = {
    "forecast": "FORECAST 13 — People's Bank of China Gold Reserve Hoarding Model",
    "target": "Will PBOC expand official physical gold reserves by >15% (>2,681.23 tonnes) before Dec 31, 2027?",
    "inputs": {
        "accumulation_velocity_tonnes": X_Velocity,
        "sovereign_safety_gap_pct": X_Gap,
        "shanghai_premium_usd": X_Premium,
        "retail_restrictions_index": X_Restrictions,
        "us_treasuries_billion": X_Treasuries
    },
    "probabilities": {
        "deterministic_prob_pct": round(prob_det * 100, 2),
        "monte_carlo_prob_pct": round(prob_mc * 100, 2),
        "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
    }
}

