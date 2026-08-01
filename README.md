# Bridgewater-Forecasting

This github repo contains a detailed documentation of all the individual forecasts. 

Inside each forecast folder, there is a:

1) **python file**: The core simulation script containing the mathematical architecture (e.g., Monte Carlo simulations, Geometric Brownian Motion, or conditional Logistic Regressions) used to derive the final probability for that specific forecast.
2) **data (model_params and others)**: The raw empirical `.csv` datasets (such as `model-parameters.csv`, CBO projections, and market datasets) that anchor the simulation parameters to real-world, falsifiable metrics.
3) **signals_data.csv**: A dense, highly standardized, machine-readable dataset that extracts the primary macroeconomic friction and driver variables from the model and explicitly categorizes them by their structural geopolitical impact.
4) **appendix.md**: Technical documentation outlining the model architecture, empirical covariates, and the compound probability calculations for the forecast.
