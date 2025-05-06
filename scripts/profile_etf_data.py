import pandas as pd, seaborn as sns, matplotlib.pyplot as plt, pathlib

src = pathlib.Path("data/finance")
assets = pathlib.Path("assets"); assets.mkdir(exist_ok=True)

dfs = []
for fp in src.glob("*_prices.csv"):
    tkr = fp.stem.split("_")[0]
    df = pd.read_csv(fp, parse_dates=["Date"])
    df["ticker"] = tkr
    dfs.append(df)
raw = pd.concat(dfs, ignore_index=True)

summary = raw.groupby("ticker")["Volume"].describe()
summary.to_csv(assets / "etf_profile.csv")

sns.boxplot(x="ticker", y="Volume", data=raw)
plt.tight_layout()
plt.savefig(assets / "etf_volume_box.png")
print("ETF profiling done.")
