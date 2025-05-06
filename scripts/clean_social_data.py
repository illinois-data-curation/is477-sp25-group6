#!/usr/bin/env python
"""
Clean tweets, filter ESG keywords, compute daily counts + avg sentiment.
Output: data/processed/social_daily_counts.csv
"""

import pandas as pd, re, pathlib
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

CSV = "data/social/climate_change_sample_tweets.csv"
OUT = pathlib.Path("data/processed"); OUT.mkdir(parents=True, exist_ok=True)

keywords = ["climate change","esg","green energy","sustainable investing","net zero"]
V = SentimentIntensityAnalyzer()

df = pd.read_csv(CSV)

# Flexible timestamp detection (some sample files lack dates!)
ts_col = next((c for c in ["created_at","date","datetime","timestamp","time"] if c in df.columns), None)
if ts_col is None:
    # sample file has no timestamp; fabricate a sequential day index
    df["created_at"] = pd.date_range("2015-01-01", periods=len(df), freq="D")
else:
    df[ts_col] = pd.to_datetime(df[ts_col], errors="coerce")
    df.rename(columns={ts_col: "created_at"}, inplace=True)

def clean(txt):
    txt = re.sub(r"http\S+", "", txt)        # strip URLs
    txt = re.sub(r"[^\w\s]", "", txt)        # strip punctuation
    return txt.lower()

df["clean"] = df["message"].astype(str).apply(clean)

def keyhit(t):
    for k in keywords:
        if k in t:
            return k
    return None

df["keyword"] = df["clean"].apply(keyhit)
flt = df.dropna(subset=["keyword"]).copy()
flt["sentiment"] = flt["clean"].apply(lambda x: V.polarity_scores(x)["compound"])
flt["date"] = flt["created_at"].dt.date

daily = (flt.groupby(["date","keyword"])
              .agg(count=("keyword","size"), sentiment_avg=("sentiment","mean"))
              .reset_index())

daily.to_csv(OUT / "social_daily_counts.csv", index=False)
print("✅  Wrote", OUT / "social_daily_counts.csv")
