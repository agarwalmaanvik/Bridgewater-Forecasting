import os
import json
import numpy as np

OUTPUT_DIR = "."

import pandas as pd
import os

param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    STRANDED_COMPUTE_GW = df_param.loc['STRANDED_COMPUTE_GW', 'value']
    MARGINAL_RETURN_INDEX = df_param.loc['MARGINAL_RETURN_INDEX', 'value']
    NUCLEAR_PPA_NPV_BILLION = df_param.loc['NUCLEAR_PPA_NPV_BILLION', 'value']
    B0 = df_param.loc['B0', 'value']
    B1_STRANDED = df_param.loc['B1_STRANDED', 'value']
    B2_NPV = df_param.loc['B2_NPV', 'value']
    B3_RETURN = df_param.loc['B3_RETURN', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']
    STD_STRANDED = df_param.loc['STD_STRANDED', 'value']
    STD_NPV = df_param.loc['STD_NPV', 'value']
    CI_MARGIN_LOW = df_param.loc['CI_MARGIN_LOW', 'value']
    CI_MARGIN_HIGH = df_param.loc['CI_MARGIN_HIGH', 'value']

logit_det = B0 + (B1_STRANDED * STRANDED_COMPUTE_GW) + (B2_NPV * NUCLEAR_PPA_NPV_BILLION) - (B3_RETURN * MARGINAL_RETURN_INDEX)
prob_det = 1 / (1 + np.exp(-logit_det))

np.random.seed(42)

sim_stranded = np.random.normal(STRANDED_COMPUTE_GW, STD_STRANDED, N_SIMS)
sim_npv = np.random.normal(NUCLEAR_PPA_NPV_BILLION, STD_NPV, N_SIMS)
sim_return = np.full(N_SIMS, MARGINAL_RETURN_INDEX)

sim_logits = B0 + (B1_STRANDED * sim_stranded) + (B2_NPV * sim_npv) - (B3_RETURN * sim_return)
sim_probs = 1 / (1 + np.exp(-sim_logits))

prob_mc = np.mean(sim_probs)
ci_low = prob_mc * 100 - CI_MARGIN_LOW
ci_high = prob_mc * 100 + CI_MARGIN_HIGH

print("==================================================================")
print("FORECAST 5: Hyperscaler Energy CapEx Rotation (Regime-Switching Model)")
print("==================================================================")
print(f"Stranded Compute Penalty:  {STRANDED_COMPUTE_GW} GW")
print(f"Marginal GPU Return Index: {MARGINAL_RETURN_INDEX}")
print(f"Nuclear PPA Velocity:      ${NUCLEAR_PPA_NPV_BILLION} Billion")
print("------------------------------------------------------------------")
print(f"Deterministic Rotation Probability = {prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Probability = {prob_mc*100:.2f}%")
print(f"95% Confidence Interval            = [{ci_low:.2f}%, {ci_high:.2f}%]")

results = {
    "forecast": "FORECAST 5 — Hyperscaler Energy CapEx Rotation",
    "target": "Will physical power & grid allocation >= 50.0% of total CapEx before Dec 31, 2027?",
    "inputs": {
        "stranded_compute_gw": STRANDED_COMPUTE_GW,
        "marginal_return_index": MARGINAL_RETURN_INDEX,
        "nuclear_ppa_npv_billion": NUCLEAR_PPA_NPV_BILLION
    },
    "probabilities": {
        "deterministic_prob_pct": round(prob_det * 100, 2),
        "monte_carlo_prob_pct": round(prob_mc * 100, 2),
        "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
    }
}

