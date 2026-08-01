import os
import json
import numpy as np

OUTPUT_DIR = "."

import pandas as pd
import os

param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    NUM_REGIONS = df_param.loc['NUM_REGIONS', 'value']
    B0 = df_param.loc['B0', 'value']
    B1 = df_param.loc['B1', 'value']
    B2 = df_param.loc['B2', 'value']

miso_deficit_pct = 8.8 
pjm_deficit_pct = 6.2  

avg_grid_deficit = (miso_deficit_pct + pjm_deficit_pct) / NUM_REGIONS 

gsu_lead_time_weeks = 144.0 
critical_threshold_weeks = 100.0

logit_intervention = B0 + (B1 * avg_grid_deficit) + (B2 * (gsu_lead_time_weeks - critical_threshold_weeks))
prob_intervention = 1 / (1 + np.exp(-logit_intervention))

judicial_stay_hazard = 0.134

final_prob = prob_intervention * (1 - judicial_stay_hazard)

print("==================================================================")
print("FORECAST 3: Sovereign Grid Enclosure (Empirical Logistic Model)")
print("==================================================================")
print(f"Average PJM/MISO Deficit:  -{avg_grid_deficit}%")
print(f"GSU Transformer Lead Time: {gsu_lead_time_weeks} weeks")
print("------------------------------------------------------------------")
print(f"Stage 1: P(Federal Emergency Intervention) = {prob_intervention*100:.2f}%")
print(f"Stage 2: Judicial Stay Hazard Factor =       {judicial_stay_hazard*100:.2f}%")
print(f"Final Calibrated Probability =               {final_prob*100:.2f}%")

results = {
    "forecast": "Forecast 3 — Sovereign Grid Enclosure",
    "target": "Federal Emergency Power Allocation (Section 202c / DPA III) for AI before Dec 31, 2028",
    "inputs": {
        "miso_deficit_pct": -miso_deficit_pct,
        "pjm_deficit_pct": -pjm_deficit_pct,
        "gsu_lead_time_weeks": gsu_lead_time_weeks
    },
    "probabilities": {
        "prob_federal_intervention_pct": round(prob_intervention * 100, 2),
        "judicial_stay_hazard_pct": round(judicial_stay_hazard * 100, 2),
        "final_calibrated_probability_pct": round(final_prob * 100, 2)
    }
}

