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
    N_SIMS = int(df_param.loc['N_SIMS', 'value'])
    STD_BIS = df_param.loc['STD_BIS', 'value']
    STD_DC = df_param.loc['STD_DC', 'value']

    X_BIS_Delay = df_param.loc['X_BIS_Delay', 'value']
    X_SWF_Capital = df_param.loc['X_SWF_Capital', 'value']
    X_mBridge_Trade = df_param.loc['X_mBridge_Trade', 'value']
    X_DC_Delay = df_param.loc['X_DC_Delay', 'value']
    X_Density = df_param.loc['X_Density', 'value']
    B_BIS = df_param.loc['B_BIS', 'value']
    B_SWF = df_param.loc['B_SWF', 'value']
    B_mBridge = df_param.loc['B_mBridge', 'value']
    B_DC = df_param.loc['B_DC', 'value']
    B_Density = df_param.loc['B_Density', 'value']
    X_friction = df_param.loc['X_friction', 'value']
    STD_Density = df_param.loc['STD_Density', 'value']

logit_det = (B0 + (B_BIS * X_BIS_Delay) + (B_SWF * X_SWF_Capital) + 
             (B_mBridge * X_mBridge_Trade) + (B_DC * X_DC_Delay) + 
             (B_Density * X_Density) + X_friction)
prob_det = 1 / (1 + np.exp(-logit_det))

np.random.seed(42)

sim_bis = np.random.normal(X_BIS_Delay, STD_BIS, N_SIMS)
sim_dc = np.random.normal(X_DC_Delay, STD_DC, N_SIMS)
sim_density = np.random.normal(X_Density, STD_Density, N_SIMS)

sim_logits = (B0 + (B_BIS * sim_bis) + (B_SWF * X_SWF_Capital) + 
              (B_mBridge * X_mBridge_Trade) + (B_DC * sim_dc) + 
              (B_Density * sim_density) + X_friction)
             
sim_probs = 1 / (1 + np.exp(-sim_logits))
prob_mc = np.mean(sim_probs)
ci_low = np.percentile(sim_probs, 2.5)
ci_high = np.percentile(sim_probs, 97.5)

print("==================================================================")
print("FORECAST 7: Non-Western AI Silicon CapEx Composition Shift")
print("==================================================================")
print(f"BIS >180d Licensing Delay:    {X_BIS_Delay}%")
print(f"Gulf 7 SWF Deployments:       ${X_SWF_Capital} Billion")
print(f"mBridge Trade Volume:         ${X_mBridge_Trade} Billion")
print(f"Global Data Center Delays:    {X_DC_Delay}%")
print(f"SMIC N+3 Logic Density:       {X_Density} MTr/mm^2")
print("------------------------------------------------------------------")
print(f"Deterministic Logit:          {logit_det:+.4f}")
print(f"Deterministic Probability:    {prob_det*100:.2f}%")
print(f"Monte Carlo Calibrated Prob:  {prob_mc*100:.2f}%")
print(f"95% Confidence Interval:      [{ci_low*100:.2f}%, {ci_high*100:.2f}%]")
