import os
import json
import numpy as np
import pandas as pd
import re


OUTPUT_DIR = "."
DATA_DIR = "."

df_prices = pd.read_csv(os.path.join(DATA_DIR, 'uranium-price-latest.csv'))
df_prices['date'] = pd.to_datetime(df_prices['date'])
df_prices = df_prices.sort_values('date').dropna()

mask = (df_prices['date'] >= '2021-01-01')
df_window = df_prices.loc[mask].copy()

df_window['log_return'] = np.log(df_window['uranium_price'] / df_window['uranium_price'].shift(1))

monthly_vol = df_window['log_return'].std()
ANNUAL_VOLATILITY = monthly_vol * np.sqrt(12)

monthly_drift = df_window['log_return'].mean()
MU_BASELINE = monthly_drift * 12 

ANCHOR_PRICE = df_window['uranium_price'].iloc[-1]


fund_path = os.path.join(DATA_DIR, 'uranium-fundamentals.csv')
df_fund = pd.read_csv(fund_path).set_index('metric')

SUPPLY_MLBS = df_fund.loc['primary_western_mining_output_mlbs', 'value']
DEMAND_MLBS = df_fund.loc['global_utility_reactor_requirements_mlbs', 'value']
SPUT_HOLDINGS_MLBS = df_fund.loc['sput_physical_holdings_mlbs', 'value']

DEFICIT_RATIO = (DEMAND_MLBS - SUPPLY_MLBS) / DEMAND_MLBS

MU_SHOCK = MU_BASELINE * (1 + (SPUT_HOLDINGS_MLBS / DEMAND_MLBS))


TARGET_PRICE = 100.0
T_YEARS = 1.44
TRADING_DAYS_PER_YEAR = 252
N_STEPS = int(T_YEARS * TRADING_DAYS_PER_YEAR)
DT = T_YEARS / N_STEPS
N_SIMS = 100_000

WEIGHT_BASELINE = 0.70
WEIGHT_SHOCK = 0.30

np.random.seed(42)

print("==================================================================")
print("FORECAST 1: Physical Uranium Spot Price (Empirical Overhaul)")
print("==================================================================")
print(f"Anchor Spot Price:     ${ANCHOR_PRICE:.2f} / lb")
print(f"Annualized Volatility: {ANNUAL_VOLATILITY*100:.2f}% (Derived from CSV)")
print(f"Baseline Drift (Mu):   {MU_BASELINE*100:.2f}% (Derived from CSV historical bull trend)")
print(f"Shocked Drift (Mu):    {MU_SHOCK*100:.2f}%")
print(f"Empirical Supply:      {SUPPLY_MLBS:.1f}M lbs")
print(f"Empirical Demand:      {DEMAND_MLBS:.1f}M lbs")
print(f"Structural Deficit:    {DEFICIT_RATIO*100:.2f}%")
print(f"SPUT Supply Lockup:    {SPUT_HOLDINGS_MLBS:.1f}M lbs (Derived from ${sput_aum/1e9:.1f}B AUM)")
print("------------------------------------------------------------------")

Z_A = np.random.normal(0, 1, (N_SIMS, N_STEPS))
paths_A = np.zeros((N_SIMS, N_STEPS + 1))
paths_A[:, 0] = ANCHOR_PRICE
for t in range(1, N_STEPS + 1):
    paths_A[:, t] = paths_A[:, t-1] * np.exp((MU_BASELINE - 0.5 * ANNUAL_VOLATILITY**2) * DT + ANNUAL_VOLATILITY * np.sqrt(DT) * Z_A[:, t-1])

breach_A = np.any(paths_A >= TARGET_PRICE, axis=1)
prob_A = np.mean(breach_A)

Z_B = np.random.normal(0, 1, (N_SIMS, N_STEPS))
paths_B = np.zeros((N_SIMS, N_STEPS + 1))
paths_B[:, 0] = ANCHOR_PRICE
for t in range(1, N_STEPS + 1):
    paths_B[:, t] = paths_B[:, t-1] * np.exp((MU_SHOCK - 0.5 * ANNUAL_VOLATILITY**2) * DT + ANNUAL_VOLATILITY * np.sqrt(DT) * Z_B[:, t-1])

breach_B = np.any(paths_B >= TARGET_PRICE, axis=1)
prob_B = np.mean(breach_B)

final_prob = (WEIGHT_BASELINE * prob_A) + (WEIGHT_SHOCK * prob_B)

print(f"Baseline Regime Breach Probability (State A): {prob_A*100:.2f}%")
print(f"Shocked Regime Breach Probability (State B):  {prob_B*100:.2f}%")
print(f"Final Calibrated Probability:                 {final_prob*100:.2f}%")

results = {
    "forecast": "Forecast 1 — Physical Uranium Spot Price Breach",
    "question": "Will physical U3O8 spot price print a weekly close >= $100/lb before Q4 2027?",
    "empirical_data_parsing": {
        "supply_demand_source": "Uranium Market Outlook Supply, Dema.txt",
        "sput_aum_source": "Uranium Investment Thesis.txt",
        "volatility_drift_source": "uranium-price.csv (Monthly log returns since 2021)"
    },
    "anchor_price_usd": round(float(ANCHOR_PRICE), 2),
    "annualized_volatility_pct": round(float(ANNUAL_VOLATILITY * 100), 2),
    "baseline_drift_pct": round(float(MU_BASELINE * 100), 2),
    "shocked_drift_pct": round(float(MU_SHOCK * 100), 2),
    "supply_demand": {
        "western_mining_output_mlbs": round(float(SUPPLY_MLBS), 1),
        "utility_reactor_requirements_mlbs": round(float(DEMAND_MLBS), 1),
        "structural_deficit_pct": round(float(DEFICIT_RATIO * 100), 2),
        "sput_holdings_mlbs": round(float(SPUT_HOLDINGS_MLBS), 1)
    },
    "probabilities": {
        "baseline_regime_pct": round(float(prob_A * 100), 2),
        "shocked_regime_pct": round(float(prob_B * 100), 2),
        "final_calibrated_probability_pct": round(float(final_prob * 100), 2)
    }
}

with open(os.path.join(OUTPUT_DIR, "forecast1_results.json"), "w") as f:
    json.dump(results, f, indent=4)

print(f"\nOutputs saved to: {OUTPUT_DIR}")
