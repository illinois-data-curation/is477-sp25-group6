import setuptools                      # already present
import pandas_datareader.data as web
import pandas as pd, pathlib, hashlib, datetime, sys
import time                            # <-- ADD THIS LINE



ETFS = ["ESGU", "ICLN", "TAN"]
START = datetime.date(2017, 1, 1)          
END   = datetime.date(2024, 12, 31)

OUTDIR = pathlib.Path("data/finance"); OUTDIR.mkdir(parents=True, exist_ok=True)
LOGDIR = pathlib.Path("logs"); LOGDIR.mkdir(exist_ok=True)

def sha256(fp):
    return hashlib.sha256(fp.read_bytes()).hexdigest()

log_lines = []
for ticker in ETFS:
    df = web.DataReader(ticker, "stooq", START, END)
    csv_path = OUTDIR / f"{ticker}_prices.csv"
    df.to_csv(csv_path)
    checksum = sha256(csv_path)
    log_lines.append(f"{ticker},{checksum},{csv_path}\n")
    print(f"{ticker} ✔  rows={len(df)}  SHA256={checksum}")
    time.sleep(1)    # polite pause

timestamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
with (LOGDIR / "checksums_etf.txt").open("a") as f:
    f.write(f"# run {timestamp} UTC\n")
    f.writelines(log_lines)

