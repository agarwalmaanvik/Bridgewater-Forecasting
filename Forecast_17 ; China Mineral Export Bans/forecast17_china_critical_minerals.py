import os
import json
import math
import numpy as np

OUTPUT_DIR = "."

import pandas as pd
import os

param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    LAMBDA_RATE = df_param.loc['LAMBDA_RATE', 'value']
    TIME_YEARS = df_param.loc['TIME_YEARS', 'value']
    X1_IMPORT_DEP = df_param.loc['X1_IMPORT_DEP', 'value']
    X2_PRIOR_MAG = df_param.loc['X2_PRIOR_MAG', 'value']
    X3_FRICTION = df_param.loc['X3_FRICTION', 'value']
    X4_SALIENCE = df_param.loc['X4_SALIENCE', 'value']
    B0 = df_param.loc['B0', 'value']
    B1 = df_param.loc['B1', 'value']
    B2 = df_param.loc['B2', 'value']
    B3 = df_param.loc['B3', 'value']
    B4 = df_param.loc['B4', 'value']
    N_SIMS = df_param.loc['N_SIMS', 'value']

prob_stage1_event = 1 - math.exp(-LAMBDA_RATE * TIME_YEARS)

np.random.seed(42)

sim_X1 = np.random.normal(X1_IMPORT_DEP, 2.0, N_SIMS)
sim_X2 = np.random.normal(X2_PRIOR_MAG, 5.0, N_SIMS)
sim_X3 = np.random.normal(X3_FRICTION, 2.0, N_SIMS)
sim_X4 = np.full(N_SIMS, X4_SALIENCE)

sim_logits = B0 + (B1 * sim_X1) + (B2 * sim_X2) + (B3 * sim_X3) + (B4 * sim_X4)
sim_prob_stage2 = 1 / (1 + np.exp(-sim_logits))

sim_compound_prob = prob_stage1_event * sim_prob_stage2

mean_prob_stage2 = np.mean(sim_prob_stage2)
mean_compound_prob = np.mean(sim_compound_prob)
ci_low = np.percentile(sim_compound_prob, 2.5) * 100
ci_high = np.percentile(sim_compound_prob, 97.5) * 100

print("==================================================================")
print("FORECAST 17: China Critical Minerals Restriction Model")
print("==================================================================")
print(f"Stage 1 (Poisson Rate):       {LAMBDA_RATE} events/yr over {TIME_YEARS} yrs")
print(f"Stage 1 Probability:          {prob_stage1_event*100:.2f}%")
print("------------------------------------------------------------------")
print(f"Stage 2 (Logistic Features):")
print(f"  - US Import Dependency:     {X1_IMPORT_DEP}%")
print(f"  - Prior Magnitude:          {X2_PRIOR_MAG}%")
print(f"  - Friction Index:           {X3_FRICTION}")
print(f"  - Strategic Salience:       {bool(X4_SALIENCE)}")
print(f"Stage 2 Conditional Prob:     {mean_prob_stage2*100:.2f}%")
print("------------------------------------------------------------------")
print(f"FINAL COMPOUND PROBABILITY:   {mean_compound_prob*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")
print("==================================================================")

results = {
    "forecast": "FORECAST 17 — China Critical Minerals Restriction Model",
    "target_question": "Will China implement formal export controls on GOES/silicon steel reducing available export volume to the US by >20% before Dec 31, 2028?",
    "stage1_poisson": {
        "lambda_rate": LAMBDA_RATE,
        "time_horizon": TIME_YEARS,
        "probability_pct": round(prob_stage1_event * 100, 2)
    },
    "stage2_logistic_covariates": {
        "import_dependency_pct": X1_IMPORT_DEP,
        "prior_magnitude_pct": X2_PRIOR_MAG,
        "friction_index": X3_FRICTION,
        "strategic_salience": bool(X4_SALIENCE)
    },
    "probabilities": {
        "stage2_conditional_pct": round(mean_prob_stage2 * 100, 2),
        "final_compound_prob_pct": round(mean_compound_prob * 100, 2),
        "confidence_interval_95_pct": [round(ci_low, 2), round(ci_high, 2)]
    }
}

