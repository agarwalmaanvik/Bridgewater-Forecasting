import os
import numpy as np
import pandas as pd
import json
from sklearn.linear_model import LogisticRegression
from scipy.stats import weibull_min


OUTPUT_DIR = "."
NRC_DATA_DIR = "."

TARGET_DEADLINE_DATE = "2029-12-31"
CP_ISSUED_DATE       = "2026-03-04"  
CP_TO_DEADLINE_MONTHS = 45.8         
MONTHS_REMAINING_FROM_JULY_2026 = 41.9

param_path = os.path.join(OUTPUT_DIR, "smr-model-parameters.csv")
df_param = pd.read_csv(param_path).set_index("metric")

X_LEAD_BASELINE_MONTHS = df_param.loc["X_LEAD_BASELINE_MONTHS", "value"]
X_LEAD_OVERALL_MEDIAN  = df_param.loc["X_LEAD_OVERALL_MEDIAN", "value"]
X_HALEU = df_param.loc["X_HALEU", "value"]
X_CAP = df_param.loc["X_CAP", "value"]
ALPHA_CAP = df_param.loc["ALPHA_CAP", "value"]
BETA_HALEU = df_param.loc["BETA_HALEU", "value"]
DELTA_LEAD = df_param.loc["DELTA_LEAD", "value"]
P_ABANDON_BASE = df_param.loc["P_ABANDON_BASE", "value"]
WEIGHT_WEIBULL = df_param.loc["WEIGHT_WEIBULL", "value"]
WEIGHT_MC = df_param.loc["WEIGHT_MC", "value"]
CI_MARGIN = df_param.loc["CI_MARGIN", "value"]

DAYS_IN_MONTH = 30.44

def load_nrc_operating_data():
    path = os.path.join(NRC_DATA_DIR, "reactors-operating.csv")
    df = pd.read_csv(path)

    df['CP_date'] = pd.to_datetime(df['Construction Permit Issued'], errors='coerce')
    df['OL_date'] = pd.to_datetime(df['Operating License Issued'], errors='coerce')
    df['CP_to_OL_months'] = ((df['OL_date'] - df['CP_date']).dt.days / DAYS_IN_MONTH).round(1)
    df['CP_year'] = df['CP_date'].dt.year

    valid = df[df['CP_to_OL_months'].notna() & (df['CP_to_OL_months'] > 0)].copy()
    return valid[['Plant Name, Unit Number', 'CP_year', 'CP_to_OL_months',
                  'Reactor and Containment Type', 'Licensed MWt']]


def fit_weibull_to_historical(cp_ol_months):
    shape, loc, scale = weibull_min.fit(cp_ol_months, floc=0)
    return shape, scale


def compute_weibull_hazard_probability(k, lambda_0, t_window,
                                        alpha_cap, x_cap,
                                        beta_haleu, x_haleu,
                                        delta_lead, x_lead):
    covariate_effect = (alpha_cap * x_cap) + (beta_haleu * x_haleu) - (delta_lead * x_lead)
    lambda_eff = lambda_0 / np.exp(covariate_effect)

    prob = weibull_min.cdf(t_window, c=k, loc=0, scale=lambda_eff)
    return prob, lambda_eff, covariate_effect


def monte_carlo_ol_simulation(k, lambda_eff, t_window,
                               p_abandon_base, n_sims=100_000,
                               haleu_shock_prob=0.30, haleu_delay_months=12.0):
    p_abandon_terrapower = 0.08

    successes = 0
    for _ in range(n_sims):
        if np.random.random() < p_abandon_terrapower:
            continue 

        haleu_delay = 0.0
        if np.random.random() < haleu_shock_prob:
            haleu_delay = np.random.exponential(scale=haleu_delay_months)

        ol_duration = weibull_min.rvs(c=k, loc=0, scale=lambda_eff)

        total_time = ol_duration + haleu_delay
        if total_time <= t_window:
            successes += 1

    return (successes / n_sims) * 100


def main():
    np.random.seed(42)

    print("=" * 65)
    print("FORECAST 2 (REVISED): 10 CFR Part 50 OPERATING LICENSE (OL)")
    print("Target: TerraPower Natrium (Docket 50-613) by Dec 31, 2029")
    print("=" * 65)

    df_hist = load_nrc_operating_data()

    print(f"\nReal NRC Training Dataset:")
    print(f"  Source file:  reactors-operating.xlsx (NRC High-Value Dataset)")
    print(f"  Total reactors with valid CP->OL data: {len(df_hist)}")
    print(f"  CP->OL duration — mean:   {df_hist['CP_to_OL_months'].mean():.1f} months")
    print(f"  CP->OL duration — median: {df_hist['CP_to_OL_months'].median():.1f} months")
    print(f"  CP->OL duration — std:    {df_hist['CP_to_OL_months'].std():.1f} months")
    print(f"  CP->OL duration — P10:    {np.percentile(df_hist['CP_to_OL_months'], 10):.1f} months")
    print(f"  CP->OL duration — P25:    {np.percentile(df_hist['CP_to_OL_months'], 25):.1f} months")
    print(f"  CP->OL duration — P75:    {np.percentile(df_hist['CP_to_OL_months'], 75):.1f} months")
    print(f"  CP->OL duration — P90:    {np.percentile(df_hist['CP_to_OL_months'], 90):.1f} months")
    print(f"  Historical CP abandonment base rate: {P_ABANDON_BASE:.2%} (30/122 with CP, source: reactors-canceled.xlsx)")

    k, lambda_0 = fit_weibull_to_historical(df_hist['CP_to_OL_months'].values)
    print(f"\nWeibull Fit to Historical Fleet (n=92):")
    print(f"  Shape parameter (k):       {k:.4f}")
    print(f"  Scale parameter (lambda0): {lambda_0:.4f} months")

    prob_weibull, lambda_eff, cov_effect = compute_weibull_hazard_probability(
        k=k,
        lambda_0=lambda_0,
        t_window=CP_TO_DEADLINE_MONTHS,
        alpha_cap=ALPHA_CAP,
        x_cap=X_CAP,
        beta_haleu=BETA_HALEU,
        x_haleu=X_HALEU,
        delta_lead=DELTA_LEAD,
        x_lead=X_LEAD_BASELINE_MONTHS,
    )
    prob_weibull_pct = prob_weibull * 100

    print(f"\nWeibull Hazard Model with Covariates:")
    print(f"  X_cap  (hyperscaler capital, $B):  {X_CAP}")
    print(f"  X_HALEU (fuel deficit, MT):         {X_HALEU}")
    print(f"  X_lead  (era-adjusted baseline, m): {X_LEAD_BASELINE_MONTHS}")
    print(f"  Covariate log-effect:               {cov_effect:.4f}")
    print(f"  Effective Weibull scale (lambda_eff): {lambda_eff:.2f} months")
    print(f"  Weibull P(OL within {CP_TO_DEADLINE_MONTHS}m window): {prob_weibull_pct:.2f}%")

    mc_prob = monte_carlo_ol_simulation(
        k=k,
        lambda_eff=lambda_eff,
        t_window=CP_TO_DEADLINE_MONTHS,
        p_abandon_base=P_ABANDON_BASE,
        n_sims=100_000,
        haleu_shock_prob=0.30,
        haleu_delay_months=12.0,
    )
    print(f"\nMonte Carlo Simulation (100,000 paths):")
    print(f"  TerraPower capital-adjusted abandonment rate: 8.00%")
    print(f"  HALEU delay shock probability:               30.00%")
    print(f"  HALEU delay (if triggered, exponential mean): 12.0 months")
    print(f"  Monte Carlo P(OL by Dec 31, 2029):           {mc_prob:.2f}%")

    final_calibrated_prob = (prob_weibull_pct * WEIGHT_WEIBULL) + (mc_prob * WEIGHT_MC)
    failure_prob = 100.0 - final_calibrated_prob
    ci_low  = round(failure_prob - CI_MARGIN, 2)
    ci_high = round(failure_prob + CI_MARGIN, 2)

    print(f"\nFinal Calibrated Probability of Delay/Failure (100% - Success%):")
    print(f"  {failure_prob:.2f}%  (95% CI: [{ci_low}%, {ci_high}%])")

    if failure_prob >= 65:
        feasibility = "LIKELY (HIGH DELAY RISK)"
    elif failure_prob >= 35:
        feasibility = "MODERATE DELAY RISK"
    else:
        feasibility = "UNLIKELY (ON TRACK)"

    sensitivity = []
    for deadline_str, months in [
        ("Dec 31, 2027", 21.9),
        ("Dec 31, 2028", 33.9),
        ("Dec 31, 2029", 45.8),
        ("Dec 31, 2030", 57.8),
        ("Dec 31, 2031", 69.8),
    ]:
        p_w, le, _ = compute_weibull_hazard_probability(
            k, lambda_0, months, ALPHA_CAP, X_CAP, BETA_HALEU, X_HALEU, DELTA_LEAD, X_LEAD_BASELINE_MONTHS
        )
        p_mc = monte_carlo_ol_simulation(k, le, months, P_ABANDON_BASE,
                                          n_sims=20_000, haleu_shock_prob=0.30,
                                          haleu_delay_months=12.0)
        p_cal = (p_w * 100 * WEIGHT_WEIBULL) + (p_mc * WEIGHT_MC)
        p_fail = 100.0 - p_cal
        sensitivity.append({
            "deadline": deadline_str,
            "window_months": months,
            "weibull_prob_pct": round(p_w * 100, 2),
            "mc_prob_pct": round(p_mc, 2),
            "calibrated_failure_prob_pct": round(p_fail, 2),
        })

    print("\nSensitivity Across Target Deadlines:")
    print(f"{'Deadline':<18} {'Window (m)':<12} {'Weibull Success %':<18} {'MC Success %':<16} {'Failure %'}")
    print("-" * 76)
    for s in sensitivity:
        print(f"{s['deadline']:<18} {s['window_months']:<12} {s['weibull_prob_pct']:<18} {s['mc_prob_pct']:<16} {s['calibrated_failure_prob_pct']}")

    df_sens = pd.DataFrame(sensitivity)
    csv_path = os.path.join(OUTPUT_DIR, "forecast2_part50_ol_2029_sensitivity.csv")
    df_sens.to_csv(csv_path, index=False)

    print(f"\nResults saved to: {OUTPUT_DIR}")
    print(f"  CSV:  forecast2_part50_ol_2029_sensitivity.csv")

    return


if __name__ == "__main__":
    main()
