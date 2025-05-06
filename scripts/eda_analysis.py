#!/usr/bin/env python
"""
Overlay plot, lag correlations, OLS on weekly series.
Outputs: overlay_ICLN.png, lag_bar.png, lag_corr.csv, ols_summary.txt
"""
import pandas as pd, numpy as np, matplotlib.pyplot as plt, pathlib
import scipy.stats as st, statsmodels.api as sm

ROOT     = pathlib.Path(__file__).resolve().parents[1]
merged   = pd.read_csv(ROOT / "data/processed/merged_daily.csv", parse_dates=["date"])
plotdir  = ROOT / "results/plots"; plotdir.mkdir(parents=True, exist_ok=True)

# ---------- overlay plot ------------------------------------------
fig, ax1 = plt.subplots(figsize=(9,4))
ax1.plot(merged["date"], merged["ICLN_volume"], label="ICLN volume")
ax2 = ax1.twinx()
ax2.plot(merged["date"], merged["count_all"], color="orange", label="Tweet count")
fig.tight_layout(); plt.savefig(plotdir / "overlay_ICLN.png")

# ---------- lag correlations 0–7 ----------------------------------
corrs = {}
for lag in range(8):
    x = merged["count_all"].shift(lag)
    valid = (x > 0) & merged["ICLN_volume"].notna()
    if valid.sum() > 3 and x[valid].nunique() > 1:
        r = st.pearsonr(x[valid], merged.loc[valid,"ICLN_volume"])[0]
    else:
        r = 0.0
    corrs[f"lag_{lag}"] = r

pd.Series(corrs).to_csv(plotdir / "lag_corr.csv")
(pd.Series(corrs)
   .reindex([f"lag_{i}" for i in range(8)])   # keep order
   .plot.bar())
plt.ylim(-1,1); plt.tight_layout()
plt.savefig(plotdir / "lag_bar.png")

# ---------- OLS on best lag ---------------------------------------
best_lag = max(corrs, key=lambda k: abs(corrs[k])); lag_num = int(best_lag.split("_")[1])
X = sm.add_constant(merged["count_all"].shift(lag_num).dropna())
y = merged["ICLN_volume"][lag_num:]
model = sm.OLS(y, X).fit()
(plotdir / "ols_summary.txt").write_text(model.summary().as_text())
print("✅  Analysis complete – outputs in results/plots/")
