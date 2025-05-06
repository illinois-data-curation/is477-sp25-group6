#!/usr/bin/env python
"""
Merge daily tweet counts with ICLN ETF volume.

Output
------
data/processed/merged_daily.csv
"""
import pandas as pd, pathlib, sys

ROOT = pathlib.Path.cwd()          # <- use workflow cwd (repo root)

counts_fp = ROOT / "data/processed/social_daily_counts.csv"
etf_fp    = ROOT / "data/finance/ICLN_prices.csv"
out_fp    = ROOT / "data/processed/merged_daily.csv"
out_fp.parent.mkdir(parents=True, exist_ok=True)

if not counts_fp.exists():
    sys.exit(f"❌  {counts_fp} not found – run clean_social_data.py first")
if not etf_fp.exists():
    sys.exit(f"❌  {etf_fp} not found – download ETF data first")

counts = pd.read_csv(ROOT / "data/processed/social_daily_counts.csv",
                     parse_dates=["date"])

# ► NEW: aggregate across all keywords so each day has one total count
counts_total = (counts
                .groupby("date", as_index=False)["count"]
                .sum()
                .rename(columns={"count": "count_all"}))

etf = pd.read_csv(etf_fp, parse_dates=["Date"])[["Date", "Volume"]]
etf.rename(columns={"Date": "date", "Volume": "ICLN_volume"}, inplace=True)

merged = pd.merge(counts_total, etf, on="date", how="inner")
