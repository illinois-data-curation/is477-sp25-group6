import requests, pathlib, hashlib, datetime, sys

URL      = "https://raw.githubusercontent.com/edwardcqian/climate_change_sentiment/master/data/sample_data.csv"
FILENAME = "climate_change_sample_tweets.csv"

OUTDIR = pathlib.Path("data/social"); OUTDIR.mkdir(parents=True, exist_ok=True)
LOGDIR = pathlib.Path("logs"); LOGDIR.mkdir(exist_ok=True)
csv_path = OUTDIR / FILENAME

def sha256(fp: pathlib.Path) -> str:
    return hashlib.sha256(fp.read_bytes()).hexdigest()

print(f"Downloading {URL} …")
try:
    r = requests.get(URL, stream=True, timeout=120)
    r.raise_for_status()
except requests.exceptions.RequestException as e:
    sys.exit(f"❌  Download failed: {e}")

with open(csv_path, "wb") as f:
    for chunk in r.iter_content(8192):
        f.write(chunk)

checksum = sha256(csv_path)
print(f"✅  Saved to {csv_path}")
print(f"🔑  SHA256 = {checksum}")

ts = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
with (LOGDIR / "checksums_social.txt").open("a") as log:
    log.write(f"# run {ts} UTC\n{FILENAME},{checksum},{csv_path}\n")
