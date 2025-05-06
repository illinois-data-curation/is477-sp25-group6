#!/usr/bin/env python
"""
Exploratory analysis:
  • overlay tweet count vs ICLN volume
  • lag‑0…7 Pearson correlations
  • simple OLS regression (best lag)
Outputs:
  results/plots/overlay_ICLN.png
  results/plots/lag_bar.png
  results/plots/lag_corr.csv
  results/plots/ols_summary.txt
"""
import pandas as pd, matplotlib.pyplot as plt, pathlib, scipy.stats as st, statsmodels.api as sm, numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
merged = pd.read_csv(ROOT / "data/processed/merged_daily.csv", parse_dates=["date"])

# ---------- make sure we have a non‑constant series -----------------
merged["count_all"] = merged["count"]           # already aggregated; keep alias

plotdir = ROOT / "results/plots"
plotdir.mkdir(parents=True, exist_ok=True)

# ---------- overlay plot -------------------------------------------
fig, ax1 = plt.subplots(figsize=(9,4))
ax1.plot(merged["date"], merged["ICLN_volume"], label="ICLN volume")
ax2 = ax1.twinx()
ax2.plot(merged["date"], merged["count_all"], color="orange", label="Tweet count")
fig.tight_layout()
plt.savefig(plotdir / "overlay_ICLN.png")

# ---------- lag correlations 0–7 -----------------------------------
corrs = {}
for lag in range(8):
    x = merged["count_all"].shift(lag)
    valid = (x > 0) & merged["ICLN_volume"].notna()
    # skip lags with <3 valid points or constant series
    if valid.sum() > 2 and x[valid].nunique() > 1:
        corrs[f"lag_{lag}"] = st.pearsonr(x[valid], merged.loc[valid, "ICLN_volume"])[0]
    else:
        corrs[f"lag_{lag}"] = 0.0

pd.Series(corrs).to_csv(plotdir / "lag_corr.csv")
pd.Series(corrs).plot.bar()
plt.title("Pearson r   (tweet count → ICLN volume)")
plt.ylabel("r")
plt.tight_layout()
plt.savefig(plotdir / "lag_bar.png")

# ---------- simple OLS at best lag (argmax |r|) ---------------------
best_lag = max(corrs, key=lambda k: abs(corrs[k]))
lag_num  = int(best_lag.split("_")[1])
X = sm.add_constant(merged["count_all"].shift(lag_num).dropna())
y = merged["ICLN_volume"][lag_num:]
model = sm.OLS(y, X).fit()
with open(plotdir / "ols_summary.txt", "w") as f:
    f.write(model.summary().as_text())

print(f"✅  Analysis complete – outputs in {plotdir}")
