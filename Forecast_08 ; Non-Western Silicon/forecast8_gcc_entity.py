import os
import json
import numpy as np

OUTPUT_DIR = "."

import pandas as pd
import os

param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    X_MTBF = df_param.loc['X_MTBF', 'value']
    B0 = df_param.loc['B0', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']
    STD_COMPUTE = df_param.loc['STD_COMPUTE', 'value']
    STD_SCARCITY = df_param.loc['STD_SCARCITY', 'value']
    STD_MTBF = df_param.loc['STD_MTBF', 'value']

X_Compute = 10.0            
X_CANN_Speedup = 62.5       
X_Distributed_Boost = 30.0  
X_Data_Scarcity = 88.0      

B_Compute = +0.150
B_CANN = +0.050
B_Distributed = +0.040
B_Scarcity = +0.020

def get_mtbf_penalty(mtbf):
    return 2.0 * ((100.0 - mtbf) / 100.0)

mtbf_penalty_det = get_mtbf_penalty(X_MTBF)
logit_det = (B0 + (B_Compute * X_Compute) + (B_CANN * X_CANN_Speedup) + 
             (B_Distributed * X_Distributed_Boost) - (B_Scarcity * X_Data_Scarcity) - 
             mtbf_penalty_det)
prob_det = 1 / (1 + np.exp(-logit_det))

np.random.seed(42)

sim_compute = np.random.normal(X_Compute, STD_COMPUTE, N_SIMS)
sim_scarcity = np.random.normal(X_Data_Scarcity, STD_SCARCITY, N_SIMS)
sim_mtbf = np.random.normal(X_MTBF, STD_MTBF, N_SIMS)
sim_mtbf_penalty = get_mtbf_penalty(sim_mtbf)

sim_logits = (B0 + (B_Compute * sim_compute) + (B_CANN * X_CANN_Speedup) + 
              (B_Distributed * X_Distributed_Boost) - (B_Scarcity * sim_scarcity) - 
              sim_mtbf_penalty)
             
sim_probs = 1 / (1 + np.exp(-sim_logits))
prob_mc = np.mean(sim_probs)
ci_low = np.percentile(sim_probs, 2.5)
ci_high = np.percentile(sim_probs, 97.5)

print("==================================================================")
print("FORECAST 8: GCC Sovereign Frontier Model")
print("==================================================================")
print(f"Compute Hardware Scale:       {X_Compute}k NPUs")
print(f"CANN Software Acceleration:   {X_CANN_Speedup}%")
print(f"TorchTitan Dist. Boost:       {X_Distributed_Boost}%")
print(f"Data Scarcity Blocking Rate:  {X_Data_Scarcity}%")
print(f"Hardware Cluster MTBF:        {X_MTBF} Hours")
print("------------------------------------------------------------------")
print(f"Deterministic Logit:          {logit_det:+.4f}")
print(f"Deterministic Probability:    {prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Prob:  {prob_mc*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low*100:.2f}%, {ci_high*100:.2f}%]")

results = {
    "forecast": "FORECAST 8 — GCC Sovereign Frontier Model",
    "target": "Will a GCC sovereign-backed entity release a frontier-class foundation model trained entirely on non-Western silicon before Dec 31, 2027?",
    "inputs": {
        "compute_scale_k_npus": X_Compute,
        "cann_acceleration_pct": X_CANN_Speedup,
        "distributed_boost_pct": X_Distributed_Boost,
        "data_scarcity_blocking_pct": X_Data_Scarcity,
        "cluster_mtbf_hours": X_MTBF
    },
    "probabilities": {
        "deterministic_prob_pct": round(prob_det * 100, 2),
        "monte_carlo_prob_pct": round(prob_mc * 100, 2),
        "confidence_interval_95_pct": [round(ci_low * 100, 2), round(ci_high * 100, 2)]
    }
}

