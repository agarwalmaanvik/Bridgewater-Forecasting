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
    N_SIMS = df_param.loc['N_SIMS', 'value']
    STD_TRANSFORMER = df_param.loc['STD_TRANSFORMER', 'value']
    STD_PERMIT = df_param.loc['STD_PERMIT', 'value']
    STD_GRID = df_param.loc['STD_GRID', 'value']

X_CapEx = 100.0         
X_Water = 10.0          

X_Transformer = 128.0 - 52.0 
X_Permit = 72.0 - 12.0       

X_Labor = 439.0         
X_Grid_Deficit = 27.0   

B_CapEx = +0.035         
B_Water = +0.080         
B_Transformer = -0.012   
B_Permit = -0.020        
B_Labor = -0.003         
B_Grid = -0.040          

logit_det = (B0 + (B_CapEx * X_CapEx) + (B_Water * X_Water) 
             + (B_Transformer * X_Transformer) + (B_Permit * X_Permit) 
             + (B_Labor * X_Labor) + (B_Grid * X_Grid_Deficit))
prob_det_success = 1 / (1 + np.exp(-logit_det))
prob_det_fail = 1.0 - prob_det_success

np.random.seed(42)

sim_transformer = np.random.normal(X_Transformer, STD_TRANSFORMER, N_SIMS)
sim_permit = np.random.normal(X_Permit, STD_PERMIT, N_SIMS)
sim_grid = np.random.normal(X_Grid_Deficit, STD_GRID, N_SIMS)

sim_logits = (B0 + (B_CapEx * X_CapEx) + (B_Water * X_Water) 
              + (B_Transformer * sim_transformer) + (B_Permit * sim_permit) 
              + (B_Labor * X_Labor) + (B_Grid * sim_grid))
             
sim_probs = 1 / (1 + np.exp(-sim_logits))
prob_mc_success = np.mean(sim_probs)
prob_mc_fail = 1.0 - prob_mc_success

sim_fails = 1.0 - sim_probs
ci_low = np.percentile(sim_fails, 2.5)
ci_high = np.percentile(sim_fails, 97.5)

print("==================================================================")
print("FORECAST 9: US AI Megacluster Energization")
print("==================================================================")
print(f"Hyperscaler CapEx:            ${X_CapEx}B")
print(f"Cooling Water Storage:        {X_Water}M Gallons")
print(f"Transformer Lead Time:        {X_Transformer} Weeks")
print(f"Substation Lead Time:         {X_Permit} Months")
print(f"Construction Labor Shortage:  {X_Labor}k Workers")
print(f"Peak Grid Shortfall:          {X_Grid_Deficit}%")
print("------------------------------------------------------------------")
print(f"Deterministic Logit:          {logit_det:+.4f}")
print(f"Deterministic Failure Prob:   {prob_det_fail*100:.2f}%")
print(f"MC Calibrated Failure Prob:   {prob_mc_fail*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low*100:.2f}%, {ci_high*100:.2f}%]")

results = {
    "forecast": "FORECAST 9 — US AI Megacluster Energization",
    "target": "Will no hyperscaler-backed US AI campus achieve continuous 1GW power deployment by Dec 31, 2029, confirming a structural physical infrastructure ceiling?",
    "inputs": {
        "hyperscaler_capex_b": X_CapEx,
        "cooling_water_m_gallons": X_Water,
        "transformer_lead_time_weeks": X_Transformer,
        "permit_lead_time_months": X_Permit,
        "labor_shortage_k": X_Labor,
        "grid_shortfall_pct": X_Grid_Deficit
    },
    "probabilities": {
        "deterministic_fail_prob_pct": round(prob_det_fail * 100, 2),
        "monte_carlo_fail_prob_pct": round(prob_mc_fail * 100, 2),
        "confidence_interval_95_pct": [round(ci_low * 100, 2), round(ci_high * 100, 2)]
    }
}

