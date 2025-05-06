#!/usr/bin/env python
"""
Profile the climate‑tweet sample.

Outputs
-------
assets/social_profile.csv   – keyword frequency table
assets/keyword_dist.png     – bar chart of those counts
"""

import pandas as pd, seaborn as sns, matplotlib.pyplot as plt, pathlib, re

CSV = "data/social/climate_change_sample_tweets.csv"
assets = pathlib.Path("assets"); assets.mkdir(exist_ok=True)

df = pd.read_csv(CSV)
print("Rows:", len(df))
print("Duplicate IDs:", df["tweetid"].duplicated().sum())

keywords = [
    "climate change", "esg",
    "green energy", "sustainable investing",
    "net zero"
]

def hit(text: str):
    text = text.lower()
    for k in keywords:
        if k in text:
            return k
    return None

df["keyword"] = df["message"].astype(str).apply(hit)
kw_counts = df["keyword"].value_counts().reindex(keywords, fill_value=0)
kw_counts.to_csv(assets / "social_profile.csv")

kw_counts.plot.bar(color="steelblue")
plt.title("Keyword Frequency in Tweet Sample")
plt.ylabel("n tweets")
plt.tight_layout()
plt.savefig(assets / "keyword_dist.png")
print("✅  Social profiling done – outputs written to assets/")
