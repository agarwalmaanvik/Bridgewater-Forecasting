import os
import json
import numpy as np

OUTPUT_DIR = "."

import pandas as pd
import os

param_path = "model-parameters.csv"
if os.path.exists(param_path):
    df_param = pd.read_csv(param_path).set_index("metric")
    AI_CHIP_MARKET_BILLIONS = df_param.loc['AI_CHIP_MARKET_BILLIONS', 'value']
    HARDWARE_SURGE_BILLIONS = df_param.loc['HARDWARE_SURGE_BILLIONS', 'value']
    IP_LICENSE_DRAG_PCT = df_param.loc['IP_LICENSE_DRAG_PCT', 'value']
    SOFTWARE_EV_EBITDA = df_param.loc['SOFTWARE_EV_EBITDA', 'value']
    B0 = df_param.loc['B0', 'value']
    B1_CHIP = df_param.loc['B1_CHIP', 'value']
    B2_SURGE = df_param.loc['B2_SURGE', 'value']
    B3_IP = df_param.loc['B3_IP', 'value']
    B4_SOFT = df_param.loc['B4_SOFT', 'value']
    HISTORICAL_RHO = df_param.loc['HISTORICAL_RHO', 'value']
    LAMBDA_MEAN = df_param.loc['LAMBDA_MEAN', 'value']
    LAMBDA_STD = df_param.loc['LAMBDA_STD', 'value']
    N_SIMS = int(df_param.loc['N_SIMS', 'value'])
    STD_CHIP = df_param.loc['STD_CHIP', 'value']
    STD_SURGE = df_param.loc['STD_SURGE', 'value']
    STD_IP = df_param.loc['STD_IP', 'value']
    STD_SOFT = df_param.loc['STD_SOFT', 'value']

logit_det = B0 + (B1_CHIP * AI_CHIP_MARKET_BILLIONS) + (B2_SURGE * HARDWARE_SURGE_BILLIONS) + (B3_IP * IP_LICENSE_DRAG_PCT) + (B4_SOFT * SOFTWARE_EV_EBITDA)
prob_divergence_det = 1 / (1 + np.exp(-logit_det))

prob_persistence_det = np.exp(-LAMBDA_MEAN * HISTORICAL_RHO)
joint_prob_det = prob_divergence_det * prob_persistence_det

np.random.seed(42)

sim_chip = np.random.normal(AI_CHIP_MARKET_BILLIONS, STD_CHIP, N_SIMS)
sim_surge = np.random.normal(HARDWARE_SURGE_BILLIONS, STD_SURGE, N_SIMS)
sim_ip = np.random.normal(IP_LICENSE_DRAG_PCT, STD_IP, N_SIMS)
sim_soft = np.random.normal(SOFTWARE_EV_EBITDA, STD_SOFT, N_SIMS)

sim_logits = B0 + (B1_CHIP * sim_chip) + (B2_SURGE * sim_surge) + (B3_IP * sim_ip) + (B4_SOFT * sim_soft)
sim_p_div = 1 / (1 + np.exp(-sim_logits))

sim_lambda = np.random.normal(LAMBDA_MEAN, LAMBDA_STD, N_SIMS)
sim_lambda = np.maximum(sim_lambda, 0.01)
sim_p_pers = np.exp(-sim_lambda * HISTORICAL_RHO)

joint_sim = sim_p_div * sim_p_pers
prob_mc = np.mean(joint_sim)

ci_low = np.percentile(joint_sim, 2.5) * 100
ci_high = np.percentile(joint_sim, 97.5) * 100

print("==================================================================")
print("FORECAST 6: Semiconductor vs Software Correlation Breakdown")
print("==================================================================")
print(f"AI Chip Market:             ${AI_CHIP_MARKET_BILLIONS} Billion")
print(f"Q2 Hardware Surge:          ${HARDWARE_SURGE_BILLIONS} Billion")
print(f"IP License Budget Drag:     {IP_LICENSE_DRAG_PCT}%")
print(f"Software EV/EBITDA:         {SOFTWARE_EV_EBITDA}x")
print("------------------------------------------------------------------")
print(f"Historical Baseline Rho:      {HISTORICAL_RHO:.4f}")
print(f"Deterministic Raw Divergence: {prob_divergence_det*100:.2f}%")
print(f"Deterministic Persistence:    {prob_persistence_det*100:.2f}%")
print(f"Combined Deterministic Prob:  {joint_prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Prob:  {prob_mc*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low:.2f}%, {ci_high:.2f}%]")
