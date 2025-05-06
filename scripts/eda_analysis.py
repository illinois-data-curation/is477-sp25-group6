import pandas as pd, numpy as np, matplotlib.pyplot as plt, pathlib, scipy.stats as st, statsmodels.api as sm

ROOT = pathlib.Path(__file__).resolve().parents[1]
df   = pd.read_csv(ROOT/"data/processed/merged_daily.csv",parse_dates=["date"])
plotd= ROOT/"results/plots"; plotd.mkdir(parents=True,exist_ok=True)

vol_norm = (df.ICLN_volume-df.ICLN_volume.min())/(df.ICLN_volume.max()-df.ICLN_volume.min())
cnt_norm = (df.count_all -df.count_all.min()) /(df.count_all.max() -df.count_all.min())

plt.figure(figsize=(9,4))
plt.plot(df.date, vol_norm, label="ICLN vol (norm)")
plt.plot(df.date, cnt_norm, color="orange", label="Tweet count (norm)")
plt.legend(); plt.tight_layout()
plt.savefig(plotd/"overlay_ICLN.png")

corrs={}
for lag in range(8):
    x = df.count_all.shift(lag)
    valid = (x>0) & df.ICLN_volume.notna()
    corrs[f"lag_{lag}"] = st.pearsonr(x[valid], df.ICLN_volume[valid])[0] if valid.sum()>3 else 0
pd.Series(corrs).to_csv(plotd/"lag_corr.csv")
pd.Series(corrs).plot.bar(); plt.ylim(-1,1); plt.tight_layout()
plt.savefig(plotd/"lag_bar.png")

best = max(corrs,key=lambda k:abs(corrs[k])); lag=int(best.split("_")[1])
X = sm.add_constant(df.count_all.shift(lag).dropna()); y=df.ICLN_volume[lag:]
sm.OLS(y,X).fit().summary().as_text()
(plotd/"ols_summary.txt").write_text(sm.OLS(y,X).fit().summary().as_text())
print("✅ analysis complete → results/plots")
