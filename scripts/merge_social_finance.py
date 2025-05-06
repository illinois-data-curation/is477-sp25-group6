import pandas as pd, pathlib, sys
ROOT = pathlib.Path.cwd()

counts_fp = ROOT/"data/processed/social_weekly_counts.csv"
etf_fp    = ROOT/"data/finance/ICLN_prices.csv"
out_fp    = ROOT/"data/processed/merged_daily.csv"
out_fp.parent.mkdir(parents=True, exist_ok=True)

if not counts_fp.exists(): sys.exit("missing weekly tweet counts")
if not etf_fp.exists():    sys.exit("missing ICLN csv")

counts = (pd.read_csv(counts_fp,parse_dates=["date"])
            .groupby("date",as_index=False)["count"].sum()
            .rename(columns={"count":"count_all"}))

etf = (pd.read_csv(etf_fp,parse_dates=["Date"])[["Date","Volume"]]
         .assign(date=lambda d: d["Date"]-
                                pd.to_timedelta(d["Date"].dt.weekday,unit="d"))
         .groupby("date",as_index=False)["Volume"].sum()
         .rename(columns={"Volume":"ICLN_volume"}))

merged = pd.merge(counts, etf, on="date", how="inner")
merged.to_csv(out_fp,index=False)
print("✅ merged_daily.csv written (weekly rows)")
