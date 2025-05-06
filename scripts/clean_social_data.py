import pandas as pd, re, pathlib
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

ROOT = pathlib.Path(__file__).resolve().parents[1]
RAW  = ROOT / "data/social/climate_change_sample_tweets.csv"
OUT  = ROOT / "data/processed"; OUT.mkdir(parents=True, exist_ok=True)

keywords = ["climate change","esg","green energy",
            "sustainable investing","net zero"]
V = SentimentIntensityAnalyzer()

df = pd.read_csv(RAW)
ts = next((c for c in ["created_at","date","datetime","timestamp","time"] if c in df.columns), None)
df[ts or "created_at"] = pd.to_datetime(df[ts] if ts else pd.date_range("2015-01-01", periods=len(df)))
df.rename(columns={ts or "created_at":"created_at"}, inplace=True)

clean = lambda t: re.sub(r"[^\w\s]|http\S+","",str(t)).lower()
df["clean"]   = df["message"].apply(clean)
df["keyword"] = df["clean"].apply(lambda t: next((k for k in keywords if k in t), None))
df.dropna(subset=["keyword"], inplace=True)

df["sentiment"] = df["clean"].apply(lambda t: V.polarity_scores(t)["compound"])
df["date"]      = df["created_at"].dt.date

daily = (df.groupby(["date","keyword"],as_index=False)
           .agg(count=("keyword","size"), sentiment_avg=("sentiment","mean")))
daily.to_csv(OUT/"social_daily_counts.csv",index=False)

weekly = (daily
          .assign(week=lambda d: pd.to_datetime(d.date) -
                                 pd.to_timedelta(pd.to_datetime(d.date).dt.weekday, unit="d"))
          .groupby(["week","keyword"],as_index=False)
          .agg(count=("count","sum"), sentiment_avg=("sentiment_avg","mean"))
          .rename(columns={"week":"date"}))
weekly.to_csv(OUT/"social_weekly_counts.csv",index=False)
print("✅ daily & weekly tweet counts written")
