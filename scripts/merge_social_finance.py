#!/usr/bin/env python
"""
Merge weekly tweet counts (total across keywords) with weekly ICLN volume.
Output → data/processed/merged_daily.csv  (weekly granularity)
"""
import pandas as pd, pathlib, sys

ROOT = pathlib.Path.cwd()                     # repo root when Snakemake runs
counts_fp = ROOT / "data/processed/social_weekly_counts.csv"
etf_fp    = ROOT / "data/finance/ICLN_prices.csv"
out_fp    = ROOT / "data/processed/merged_daily.csv"
out_fp.parent.mkdir(parents=True, exist_ok=True)

if not counts_fp.exists():
    sys.exit("❌  Missing social_weekly_counts.csv – run clean_social_data.py")
if not etf_fp.exists():
    sys.exit("❌  Missing ICLN CSV – run download_etf_data.py")

# tweet counts (sum across keywords)
counts = (pd.read_csv(counts_fp, parse_dates=["date"])
            .groupby("date", as_index=False)["count"].sum()
            .rename(columns={"count":"count_all"}))

# weekly ETF volume
etf_weekly = (pd.read_csv(etf_fp, parse_dates=["Date"])[["Date","Volume"]]
                .assign(date=lambda d: d["Date"] -
                                       pd.to_timedelta(d["Date"].dt.weekday, unit='d'))
                .groupby("date", as_index=False)["Volume"].sum()
                .rename(columns={"Volume":"ICLN_volume"}))

merged = pd.merge(counts, etf_weekly, on="date", how="inner")
merged.to_csv(out_fp, index=False)
print("✅  merged_daily.csv written (weekly rows).")
