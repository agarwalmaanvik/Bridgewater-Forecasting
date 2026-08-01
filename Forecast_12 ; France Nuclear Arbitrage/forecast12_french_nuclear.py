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
    B1_ALLOC = df_param.loc['B1_ALLOC', 'value']
    B2_PRICE = df_param.loc['B2_PRICE', 'value']
    B3_PIPELINE = df_param.loc['B3_PIPELINE', 'value']
    B4_CAPEX = df_param.loc['B4_CAPEX', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']
    STD_ALLOC = df_param.loc['STD_ALLOC', 'value']
    STD_PRICE = df_param.loc['STD_PRICE', 'value']
    STD_PIPELINE = df_param.loc['STD_PIPELINE', 'value']
    STD_CAPEX = df_param.loc['STD_CAPEX', 'value']
    MC_DECAY = df_param.loc['MC_DECAY', 'value']

X_Allocated = 16.0      
X_Price = 67.5          
X_Pipeline = 15.0       
X_CapEx = 725.0         

logit_det = B0 + (B1_ALLOC * X_Allocated) + (B2_PRICE * X_Price) + (B3_PIPELINE * X_Pipeline) + (B4_CAPEX * X_CapEx)
prob_det = 1 / (1 + np.exp(-logit_det))

np.random.seed(42)
sim_alloc = np.random.normal(X_Allocated, STD_ALLOC, N_SIMS)
sim_price = np.random.normal(X_Price, STD_PRICE, N_SIMS)
sim_pipeline = np.random.normal(X_Pipeline, STD_PIPELINE, N_SIMS)
sim_capex = np.random.normal(X_CapEx, STD_CAPEX, N_SIMS)

sim_logits = B0 + (B1_ALLOC * sim_alloc) + (B2_PRICE * sim_price) + (B3_PIPELINE * sim_pipeline) + (B4_CAPEX * sim_capex) - MC_DECAY
             
sim_probs = 1 / (1 + np.exp(-sim_logits))
prob_mc = np.mean(sim_probs)
ci_low = np.percentile(sim_probs, 2.5) * 100
ci_high = np.percentile(sim_probs, 97.5) * 100

print("==================================================================")
print("FORECAST 12: French Nuclear Arbitrage & Hyperscaler Migration")
print("==================================================================")
print(f"CAPN Nuclear Allocated:       {X_Allocated} TWh")
print(f"CAPN Baseload Price:          €{X_Price}/MWh")
print(f"Île-de-France Pipeline:       {X_Pipeline} GW")
print(f"Global AI CapEx:              ${X_CapEx} Billion")
print("------------------------------------------------------------------")
print(f"Deterministic Logit:          {logit_det:+.4f}")
print(f"Deterministic Probability:    {prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Prob:  {prob_mc*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")

results = {
    "forecast": "FORECAST 12 — French Nuclear Arbitrage & Hyperscaler Migration Model",
    "target": "Will France's explicit domestic nuclear arbitrage strategy result in at least 3 non-French cloud hyperscalers locating primary European AI clusters inside French borders before Q4 2029?",
    "inputs": {
        "capn_allocated_twh": X_Allocated,
        "capn_price_eur": X_Price,
        "idf_pipeline_gw": X_Pipeline,
        "global_capex_billion": X_CapEx
    },
    "probabilities": {
        "deterministic_prob_pct": round(prob_det * 100, 2),
        "monte_carlo_prob_pct": round(prob_mc * 100, 2),
        "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
    }
}

