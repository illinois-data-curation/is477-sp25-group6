#!/usr/bin/env python
"""
Clean tweets, filter ESG keywords, compute daily *and* weekly counts.
Outputs
-------
data/processed/social_daily_counts.csv
data/processed/social_weekly_counts.csv
"""
import pandas as pd, re, pathlib
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW  = ROOT / "data/social/climate_change_sample_tweets.csv"
OUT  = ROOT / "data/processed"
OUT.mkdir(parents=True, exist_ok=True)

keywords = ["climate change", "esg", "green energy",
            "sustainable investing", "net zero"]
V = SentimentIntensityAnalyzer()

# ---------- load & flex timestamp ---------------------------------
df = pd.read_csv(RAW)
ts_col = next((c for c in ["created_at","date","datetime","timestamp","time"] if c in df.columns), None)
if ts_col is None:   # fabricate sequential dates if absent
    df["created_at"] = pd.date_range("2015-01-01", periods=len(df), freq="D")
else:
    df[ts_col] = pd.to_datetime(df[ts_col], errors="coerce")
    df.rename(columns={ts_col:"created_at"}, inplace=True)

# ---------- clean text & keyword hit ------------------------------
def clean(t:str)->str:
    t = re.sub(r"http\S+", "", t)
    t = re.sub(r"[^\w\s]", "", t)
    return t.lower()

df["clean"]   = df["message"].astype(str).apply(clean)
df["keyword"] = df["clean"].apply(lambda t: next((k for k in keywords if k in t), None))
df = df.dropna(subset=["keyword"]).copy()

df["sentiment"] = df["clean"].apply(lambda t: V.polarity_scores(t)["compound"])
df["date"]      = df["created_at"].dt.date

# ---------- daily counts ------------------------------------------
daily = (df.groupby(["date","keyword"], as_index=False)
           .agg(count=("keyword","size"), sentiment_avg=("sentiment","mean")))
daily.to_csv(OUT / "social_daily_counts.csv", index=False)

# ---------- weekly counts (Monday‑based) --------------------------
weekly = (daily
          .assign(week=lambda d: pd.to_datetime(d["date"]) -
                                 pd.to_timedelta(pd.to_datetime(d["date"]).dt.weekday, unit='d'))
          .groupby(["week","keyword"], as_index=False)
          .agg(count=("count","sum"),
               sentiment_avg=("sentiment_avg","mean"))
          .rename(columns={"week":"date"}))
weekly.to_csv(OUT / "social_weekly_counts.csv", index=False)

print("✅  Wrote daily and weekly tweet counts.")
