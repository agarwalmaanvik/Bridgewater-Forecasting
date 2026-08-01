import os
import json
import numpy as np
import pandas as pd
import re
OUTPUT_DIR = "."

import pandas as pd
import os
param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    ALPHA_CAP = df_param.loc["ALPHA_CAP", "value"]
    BETA_0 = df_param.loc["BETA_0", "value"]
    BETA_1 = df_param.loc["BETA_1", "value"]

DATA_DIR = "."
os.makedirs(OUTPUT_DIR, exist_ok=True)
ANCHOR_DATE = pd.to_datetime("2026-07-26")  
TARGET_DEADLINE = pd.to_datetime("2029-12-31")
REMAINING_WINDOW_MONTHS = (TARGET_DEADLINE - ANCHOR_DATE).days / 30.44
foak_variances = [5.0, 6.5, 6.5]
dockets = [
    {
        "project": "Kairos Hermes 2",
        "hyperscaler": "Google",
        "capacity_mwe": 50,
        "base_remaining_ttc_months": 48.0,
        "foak_delay_variance": foak_variances[0]
    },
    {
        "project": "X-energy Xe-100",
        "hyperscaler": "Amazon (AWS)",
        "capacity_mwe": 320,
        "base_remaining_ttc_months": 60.0,
        "foak_delay_variance": foak_variances[1]
    },
    {
        "project": "TerraPower Natrium",
        "hyperscaler": "Undisclosed / Multi",
        "capacity_mwe": 345,
        "base_remaining_ttc_months": 60.0,
        "foak_delay_variance": foak_variances[2]
    }
]
df_dockets = pd.DataFrame(dockets)
df_dockets["compressed_ttc"] = df_dockets["base_remaining_ttc_months"] / ALPHA_CAP
df_dockets["time_buffer"] = REMAINING_WINDOW_MONTHS - df_dockets["compressed_ttc"]
df_dockets["logit"] = BETA_0 + (BETA_1 * df_dockets["time_buffer"])
df_dockets["deterministic_prob"] = 1 / (1 + np.exp(-df_dockets["logit"]))
union_prob_det = 1 - np.prod(1 - df_dockets["deterministic_prob"])
np.random.seed(42)
n_sims = 100_000
success_count = 0
print("==================================================================")
print("FORECAST 4: BTM SMR Criticality by Dec 2029 (Empirical Overhaul)")
print("==================================================================")
print(f"Remaining Available Window: {REMAINING_WINDOW_MONTHS:.1f} months")
print(f"\n--- Empirical Coefficients ---")
print(f"ALPHA_CAP: {ALPHA_CAP:.4f}")
print(f"BETA_0:    {BETA_0:.4f}")
print(f"BETA_1:    {BETA_1:.4f}")
print("\n--- Qualified Dockets Matrix ---")
for _, row in df_dockets.iterrows():
    print(f"{row['project']} | Buffer: {row['time_buffer']:.1f} mos | P_det: {row['deterministic_prob']*100:.1f}%")
for _ in range(n_sims):
    sim_probs = []
    for _, row in df_dockets.iterrows():
        sim_base_ttc = np.random.normal(row["base_remaining_ttc_months"], row["foak_delay_variance"])
        sim_comp_ttc = sim_base_ttc / ALPHA_CAP
        sim_buffer = REMAINING_WINDOW_MONTHS - sim_comp_ttc
        sim_logit = BETA_0 + (BETA_1 * sim_buffer)
        sim_p = 1 / (1 + np.exp(-sim_logit))
        sim_probs.append(sim_p)
    sim_union_p = 1 - np.prod([1 - p for p in sim_probs])
    if np.random.uniform(0, 1) < sim_union_p:
        success_count += 1
mc_prob = success_count / n_sims
final_prob = (union_prob_det + mc_prob) / 2
print("\n--- Model Results ---")
print(f"Deterministic Union Probability: {union_prob_det*100:.2f}%")
print(f"Monte Carlo Probability:         {mc_prob*100:.2f}%")
print(f"Final Calibrated Probability:    {final_prob*100:.2f}%")

df_dockets.to_csv(os.path.join(OUTPUT_DIR, "forecast5_docket_matrix.csv"), index=False)
