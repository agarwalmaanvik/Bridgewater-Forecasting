import os
import json
import numpy as np

OUTPUT_DIR = "."

import pandas as pd
import os

param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    MU_D = df_param.loc['MU_D', 'value']
    SIGMA_D = df_param.loc['SIGMA_D', 'value']
    THETA = df_param.loc['THETA', 'value']
    KAPPA = df_param.loc['KAPPA', 'value']
    SIGMA_R = df_param.loc['SIGMA_R', 'value']
    REPRICE_RATE_ANNUAL = df_param.loc['REPRICE_RATE_ANNUAL', 'value']
    MU_GDP = df_param.loc['MU_GDP', 'value']
    SIGMA_GDP = df_param.loc['SIGMA_GDP', 'value']
    ALPHA = df_param.loc['ALPHA', 'value']
    D_0 = df_param.loc['D_0', 'value']
    GDP_0 = df_param.loc['GDP_0', 'value']
    I_0 = df_param.loc['I_0', 'value']
    N_PATHS = df_param.loc['N_PATHS', 'value']
    QUARTERS = df_param.loc['QUARTERS', 'value']
    DT = df_param.loc['DT', 'value']
    THRESHOLD = df_param.loc['THRESHOLD', 'value']

R_0 = GDP_0 * ALPHA     

R_WEIGHTED_0 = I_0 / D_0

np.random.seed(42)

debt = np.full(N_PATHS, D_0)
gdp = np.full(N_PATHS, GDP_0)
r_spot = np.full(N_PATHS, 0.0323) 
r_weighted = np.full(N_PATHS, R_WEIGHTED_0)

breach_flag = np.zeros(N_PATHS, dtype=bool)

f17_breach_flag = np.zeros(N_PATHS, dtype=bool)

reprice_per_step = REPRICE_RATE_ANNUAL * DT

for t in range(1, QUARTERS + 1):
    dW_D = np.random.normal(0, np.sqrt(DT), N_PATHS)
    dW_r = np.random.normal(0, np.sqrt(DT), N_PATHS)
    dW_GDP = np.random.normal(0, np.sqrt(DT), N_PATHS)
    
    debt = debt * np.exp((MU_D - 0.5 * SIGMA_D**2) * DT + SIGMA_D * dW_D)
    
    r_spot = r_spot + KAPPA * (THETA - r_spot) * DT + SIGMA_R * dW_r
    r_spot = np.maximum(r_spot, 0.0)
    
    gdp = gdp * np.exp((MU_GDP - 0.5 * SIGMA_GDP**2) * DT + SIGMA_GDP * dW_GDP)
    revenue = gdp * ALPHA
    
    interest = debt * r_spot
    ratio = interest / revenue
    
    breach_flag = breach_flag | (ratio > THRESHOLD)
    
    if t <= 10:
        f17_breach_flag = f17_breach_flag | (interest > 1.5)

marginal_prob = np.mean(breach_flag)

batches = np.array_split(breach_flag, 1000)
batch_probs = [np.mean(b) for b in batches]
ci_low = np.percentile(batch_probs, 2.5)
ci_high = np.percentile(batch_probs, 97.5)

f17_yes_paths = breach_flag[f17_breach_flag]
prob_f20_given_f17_yes = np.mean(f17_yes_paths) if len(f17_yes_paths) > 0 else 0

f17_no_paths = breach_flag[~f17_breach_flag]
prob_f20_given_f17_no = np.mean(f17_no_paths) if len(f17_no_paths) > 0 else 0

print("==================================================================")
print("FORECAST 19: Fiscal Dominance Crowding-Out Model")
print("==================================================================")
print(f"Marginal P(F20):                   {marginal_prob*100:.2f}%")
print(f"95% Confidence Interval:           [{ci_low*100:.2f}%, {ci_high*100:.2f}%]")
print(f"P(F20 | F17=YES):                  {prob_f20_given_f17_yes*100:.2f}%")
print(f"P(F20 | F17=NO):                   {prob_f20_given_f17_no*100:.2f}%")
print(f"Triangulation Delta:               +{(prob_f20_given_f17_yes - prob_f20_given_f17_no)*100:.2f} points")
print("==================================================================")

results = {
    "forecast": "FORECAST 19 — Fiscal Dominance Crowding-Out",
    "target_question": "Will the US federal net interest-to-revenue ratio exceed 30% before Dec 31, 2031?",
    "probabilities": {
        "marginal_prob_pct": round(marginal_prob * 100, 2),
        "p_f20_given_f17_yes_pct": round(prob_f20_given_f17_yes * 100, 2),
        "p_f20_given_f17_no_pct": round(prob_f20_given_f17_no * 100, 2)
    },
    "parameters": {
        "mu_debt": MU_D,
        "sigma_debt": SIGMA_D,
        "mu_gdp": MU_GDP,
        "sigma_gdp": SIGMA_GDP,
        "theta_rate": THETA,
        "kappa_rate": KAPPA,
        "sigma_rate": SIGMA_R
    }
}

