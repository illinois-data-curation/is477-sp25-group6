#!/usr/bin/env python
"""
Merge daily tweet counts with ICLN ETF volume.

Output
------
data/processed/merged_daily.csv
"""
import pandas as pd, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]        # repo root

counts_fp = ROOT / "data/processed/social_daily_counts.csv"
etf_fp    = ROOT / "data/finance/ICLN_prices.csv"
out_dir   = ROOT / "data/processed"
out_dir.mkdir(parents=True, exist_ok=True)

if not counts_fp.exists():
    sys.exit(f"❌  {counts_fp} not found – run clean_social_data.py first")
if not etf_fp.exists():
    sys.exit(f"❌  {etf_fp} not found – download ETF data first")

counts = pd.read_csv(counts_fp, parse_dates=["date"])
etf    = pd.read_csv(etf_fp,    parse_dates=["Date"])[["Date", "Volume"]]
etf.rename(columns={"Date": "date", "Volume": "ICLN_volume"}, inplace=True)

merged = pd.merge(counts, etf, on="date", how="inner")
merged.to_csv(out_dir / "merged_daily.csv", index=False)
print("✅  merged_daily.csv written.")
