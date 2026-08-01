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
    B1_GAP = df_param.loc['B1_GAP', 'value']
    B2_AMBITION = df_param.loc['B2_AMBITION', 'value']
    B3_STATE = df_param.loc['B3_STATE', 'value']
    B4_PRIV = df_param.loc['B4_PRIV', 'value']
    B5_TIME = df_param.loc['B5_TIME', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']
    STD_GAP = df_param.loc['STD_GAP', 'value']
    STD_AMBITION = df_param.loc['STD_AMBITION', 'value']
    STD_STATE = df_param.loc['STD_STATE', 'value']
    MC_DECAY = df_param.loc['MC_DECAY', 'value']

X_Gap = 91.22          
X_Ambition = 30.0      
X_State_CapEx = 1.2    
X_Private_Cap = 0.0    
X_Time_Ext = 0.0       

logit_det = B0 + (B1_GAP * X_Gap) + (B2_AMBITION * X_Ambition) + (B3_STATE * X_State_CapEx) + (B4_PRIV * X_Private_Cap) + (B5_TIME * X_Time_Ext)
prob_det = 1 / (1 + np.exp(-logit_det))

np.random.seed(42)
sim_gap = np.random.normal(X_Gap, STD_GAP, N_SIMS)
sim_amb = np.random.normal(X_Ambition, STD_AMBITION, N_SIMS)
sim_state = np.random.normal(X_State_CapEx, STD_STATE, N_SIMS)

sim_logits = B0 + (B1_GAP * sim_gap) + (B2_AMBITION * sim_amb) + (B3_STATE * sim_state) + (B4_PRIV * X_Private_Cap) + (B5_TIME * X_Time_Ext) - MC_DECAY
             
sim_probs = 1 / (1 + np.exp(-sim_logits))
prob_mc = np.mean(sim_probs)
ci_low = np.percentile(sim_probs, 2.5) * 100
ci_high = np.percentile(sim_probs, 97.5) * 100

print("==================================================================")
print("FORECAST 11: India Private Nuclear Generation Contract Model")
print("==================================================================")
print(f"National Capacity Gap:        {X_Gap} GW")
print(f"Corporate Ambition:           {X_Ambition} GW")
print(f"State CapEx Allocated:        ${X_State_CapEx} Billion")
print(f"Private CapEx Deployed:       ${X_Private_Cap} Billion")
print("------------------------------------------------------------------")
print(f"Deterministic Logit:          {logit_det:+.4f}")
print(f"Deterministic Probability:    {prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Prob:  {prob_mc*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")

results = {
    "forecast": "FORECAST 11 — India Private Nuclear Generation Contract Model",
    "target": "Will India award a fully privatized nuclear contract before Dec 31, 2028?",
    "inputs": {
        "capacity_gap_gw": X_Gap,
        "corporate_ambition_gw": X_Ambition,
        "state_capex_billion": X_State_CapEx,
        "private_capex_billion": X_Private_Cap
    },
    "probabilities": {
        "deterministic_prob_pct": round(prob_det * 100, 2),
        "monte_carlo_prob_pct": round(prob_mc * 100, 2),
        "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
    }
}

old_py = os.path.join(OUTPUT_DIR, "forecast14_india_nuclear.py")
old_json = os.path.join(OUTPUT_DIR, "forecast14_india_nuclear_results.json")
if os.path.exists(old_py): os.remove(old_py)
if os.path.exists(old_json): os.remove(old_json)
