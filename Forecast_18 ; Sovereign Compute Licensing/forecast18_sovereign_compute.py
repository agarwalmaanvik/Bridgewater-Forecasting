import os
import json
import numpy as np

OUTPUT_DIR = "."

import pandas as pd
import os

param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    X1_BIS_FREQ = df_param.loc['X1_BIS_FREQ', 'value']
    X2_NVDA_REV = df_param.loc['X2_NVDA_REV', 'value']
    X3_LEGISLATION = df_param.loc['X3_LEGISLATION', 'value']
    X4_MONTHS_LAST = df_param.loc['X4_MONTHS_LAST', 'value']
    X5_MEETINGS = df_param.loc['X5_MEETINGS', 'value']
    B0 = df_param.loc['B0', 'value']
    B1 = df_param.loc['B1', 'value']
    B2 = df_param.loc['B2', 'value']
    B3 = df_param.loc['B3', 'value']
    B4 = df_param.loc['B4', 'value']
    B5 = df_param.loc['B5', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']

np.random.seed(42)

sim_X1 = np.random.normal(X1_BIS_FREQ, 0.1, N_SIMS)
sim_X2 = np.random.normal(X2_NVDA_REV, 2.0, N_SIMS) 
sim_X3 = np.random.normal(X3_LEGISLATION, 1.0, N_SIMS)
sim_X4 = np.random.normal(X4_MONTHS_LAST, 1.5, N_SIMS)
sim_X5 = np.random.normal(X5_MEETINGS, 0.5, N_SIMS)

sim_logits = B0 + (B1 * sim_X1) - (B2 * sim_X2) + (B3 * sim_X3) - (B4 * sim_X4) - (B5 * sim_X5)
sim_prob = 1 / (1 + np.exp(-sim_logits))

mean_prob = np.mean(sim_prob)
ci_low = np.percentile(sim_prob, 2.5) * 100
ci_high = np.percentile(sim_prob, 97.5) * 100

print("==================================================================")
print("FORECAST 18: US Sovereign Compute Export Licensing Regime")
print("==================================================================")
print("Logistic Covariates:")
print(f"  - BIS AI Rule Freq (X1):    {X1_BIS_FREQ:.2f} actions/qtr")
print(f"  - NVDA China Rev % (X2):    {X2_NVDA_REV:.2f}% (Inverse Effect)")
print(f"  - Active Legislation (X3):  {X3_LEGISLATION:.1f} bills")
print(f"  - Months Since Last (X4):   {X4_MONTHS_LAST:.1f} months (Inverse Effect)")
print(f"  - Tech Meetings (X5):       {X5_MEETINGS:.1f} meetings (Inverse Effect)")
print("------------------------------------------------------------------")
print(f"FINAL PROBABILITY:            {mean_prob*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")
print("==================================================================")

results = {
    "forecast": "FORECAST 18 — US Sovereign Compute Export Licensing Regime",
    "target_question": "Will the US implement a formal AI computational capacity licensing framework by Dec 31, 2029?",
    "logistic_covariates": {
        "bis_rule_freq": X1_BIS_FREQ,
        "nvda_china_rev_pct": X2_NVDA_REV,
        "active_legislation": X3_LEGISLATION,
        "months_since_last_action": X4_MONTHS_LAST,
        "bilateral_tech_meetings": X5_MEETINGS
    },
    "probabilities": {
        "final_prob_pct": round(mean_prob * 100, 2),
        "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
    }
}

