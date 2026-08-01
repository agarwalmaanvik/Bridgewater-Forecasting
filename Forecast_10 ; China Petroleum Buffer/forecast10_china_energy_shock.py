import os
import json
import numpy as np
import pandas as pd

OUTPUT_DIR = "."

import pandas as pd
import os

param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    TARGET_BUFFER_THRESHOLD_MBBL = df_param.loc['TARGET_BUFFER_THRESHOLD_MBBL', 'value']
    BASE_INVENTORY_MBBL = df_param.loc['BASE_INVENTORY_MBBL', 'value']
    NEW_CAPACITY_FILLED_MEAN = df_param.loc['NEW_CAPACITY_FILLED_MEAN', 'value']
    NEW_CAPACITY_FILLED_STD = df_param.loc['NEW_CAPACITY_FILLED_STD', 'value']
    EV_SUBSTITUTION_MEAN = df_param.loc['EV_SUBSTITUTION_MEAN', 'value']
    EV_SUBSTITUTION_STD = df_param.loc['EV_SUBSTITUTION_STD', 'value']
    FRICTION_MEAN = df_param.loc['FRICTION_MEAN', 'value']
    FRICTION_STD = df_param.loc['FRICTION_STD', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']

np.random.seed(42)

sim_new_cap = np.random.normal(NEW_CAPACITY_FILLED_MEAN, NEW_CAPACITY_FILLED_STD, N_SIMS)
sim_ev_sub = np.random.normal(EV_SUBSTITUTION_MEAN, EV_SUBSTITUTION_STD, N_SIMS)
sim_friction = np.random.normal(FRICTION_MEAN, FRICTION_STD, N_SIMS)

sim_total_buffer = BASE_INVENTORY_MBBL + sim_new_cap + sim_ev_sub + sim_friction

success_array = sim_total_buffer >= TARGET_BUFFER_THRESHOLD_MBBL

calibrated_prob = np.mean(success_array)

bootstrap_probs = []
for _ in range(1000):
    sample = np.random.choice(success_array, size=N_SIMS, replace=True)
    bootstrap_probs.append(np.mean(sample))

ci_low = np.percentile(bootstrap_probs, 2.5) * 100
ci_high = np.percentile(bootstrap_probs, 97.5) * 100

mean_simulated_buffer = np.mean(sim_total_buffer)
std_simulated_buffer = np.std(sim_total_buffer)

print("==================================================================")
print("FORECAST 10: China Energy Buffer Resilience Model")
print("==================================================================")
print(f"Target 150-Day Threshold:     {TARGET_BUFFER_THRESHOLD_MBBL:.1f} M bbl")
print(f"Base Verified Inventory:      {BASE_INVENTORY_MBBL:.1f} M bbl")
print("------------------------------------------------------------------")
print(f"Mean Simulated Total Buffer:  {mean_simulated_buffer:.1f} M bbl (StdDev = {std_simulated_buffer:.1f})")
print(f"Final Calibrated Probability: {calibrated_prob*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")
print("==================================================================")

results = {
    "forecast_version": "FORECAST 10 (Unconditional Physical Buffer Rebuild)",
    "question": "Will China's total combined physical crude oil inventory plus its EV fuel-substitution displacement mathematically exceed the equivalent of 150 days of its net seaborne crude import volume (1.59 Billion barrels) before December 31, 2028?",
    "deadline_date": "2028-12-31",
    "empirical_inputs": {
        "base_inventory_mbbl": BASE_INVENTORY_MBBL,
        "target_threshold_mbbl": TARGET_BUFFER_THRESHOLD_MBBL
    },
    "monte_carlo_distribution": {
        "n_simulations": N_SIMS,
        "mean_simulated_buffer_mbbl": round(mean_simulated_buffer, 1),
        "std_simulated_buffer_mbbl": round(std_simulated_buffer, 1)
    },
    "final_calibrated_probability_pct": round(calibrated_prob * 100, 2),
    "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
}

