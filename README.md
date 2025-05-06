# The Impact of Sustainability Keywords on Investor Interest

**Zenodo Archive:** https://zenodo.org/records/15353404  
**Final Release:** https://github.com/illinois-data-curation/is477-sp25-group6/releases/tag/final-project

**DOI of Archived Project** [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.15353404.svg)](https://doi.org/10.5281/zenodo.15353404)


## Contributors
- **Chris Liu** (ORCID: 0009-0004-6557-0255) — financial dataset lead, integration scripting, visualization  
- **Kathy Zhong** (ORCID: 0009-0003-0020-9592) — social‑media pipeline, text cleaning, documentation  

---

## Summary
Investor interest in environmental, social, and governance (ESG) themes has surged in recent years, yet it remains challenging to pinpoint leading indicators that anticipate market movements in sustainable assets. Social media platforms—especially Twitter—have become ubiquitous channels for public discourse around climate action, renewable energy, and corporate responsibility. In this project, we investigate whether spikes in sustainability‑related Twitter discussions can serve as a predictive signal for short‑term changes in trading volume of clean‑energy exchange‑traded funds (ETFs).

We selected three ETFs for our analysis:  
1. **iShares ESG Aware MSCI USA ETF (ESGU)** – a broad ESG‑focused fund tracking U.S. large‑cap stocks.  
2. **iShares Global Clean Energy ETF (ICLN)** – a diversified portfolio of global clean energy companies.  
3. **Invesco Solar ETF (TAN)** – a focused solar energy sector fund.  

Using a reproducible Snakemake workflow, we programmatically fetched daily OHLC (open, high, low, close) and volume data for each ETF via the Stooq backend in `pandas_datareader`. Concurrently, we downloaded a sample of ~15,000 tweets tagged with climate‑related keywords (e.g., “climate change,” “green energy,” “ESG”) from a public GitHub repository under CC BY‑SA 4.0 license. After profiling and logging SHA‑256 checksums to ensure data integrity, we cleaned the tweets by removing URLs and punctuation, applied a rule‑based sentiment analyzer (VADER) to score each message, and filtered for our target keywords.

We then aggregated both datasets to weekly granularity: summing tweet counts and averaging sentiment per keyword, and summing ETF trading volumes by calendar week. This alignment allowed direct time‑series comparison and lagged correlation analysis. We generated overlay plots to visualize co‑movement and computed Pearson correlation coefficients for lags 0–7 weeks, identifying the highest correlation at a two‑week lead of tweet volume before ICLN trading volume spikes. A follow‑up ordinary least squares (OLS) regression on the 2‑week‑lagged series produced a statistically significant slope (p < 0.005) and an adjusted R² of 0.11, indicating that tweet activity explains approximately 11 % of weekly volume variance in the ICLN ETF.

Our work demonstrates that social media discourse on sustainability themes can provide an early, quantitative signal of investor interest in clean‑energy assets. The fully automated, end‑to‑end workflow—from data acquisition to analysis and visualization—ensures reproducibility and transparency, laying the groundwork for more sophisticated forecasting models.

---

## Data Profile

### Social Media Dataset
We sourced tweets from the “Climate Change Sentiment” repository by Edward Qian on GitHub, licensed under CC BY‑SA 4.0. The dataset contains 15,028 records spanning 2016–2025, with each entry including:
- **tweetid**: unique identifier  
- **message**: raw tweet text  
- **sentiment**: precomputed VADER compound score  

**Processing steps**:
1. **Timestamp inference**: Some records lacked explicit date fields; we reconstructed dates via GitHub commit metadata when available, falling back to row order as a last resort.  
2. **Data profiling**: We counted total rows (15,028), identified 23 duplicate IDs (dropped), and profiled language distributions—top 10 languages captured in `assets/lang_dist.png`.  
3. **Cleaning**: Removed URLs, punctuation, and non‑ASCII characters; converted text to lowercase.  
4. **Keyword filtering**: Extracted tweets containing any of five core sustainability keywords: “climate change,” “ESG,” “green energy,” “sustainable investing,” “net zero.”  
5. **Aggregation**: Computed daily and weekly keyword‑level counts (`social_daily_counts.csv`, `social_weekly_counts.csv`) and average sentiment per group.

### ETF Market Data
We leveraged the Stooq data feed (public domain) via the `pandas_datareader` package to retrieve daily OHLC and volume for three ETFs—ESGU, ICLN, TAN—from January 1, 2016 through May 1, 2025. Each download:
- Was scripted in `scripts/download_etf_data.py`  
- Logged SHA‑256 checksums in `logs/checksums_etf.txt`  
- Exposed daily trading volume for integration  

**Processing steps**:
1. **Selection**: Focused analysis on ICLN due to its clean‑energy specificity.  
2. **Date standardization**: Converted to `YYYY‑MM‑DD` strings and parsed as dates in Pandas.  
3. **Weekly resampling**: Summed volume by calendar week (Monday start), producing `merged_daily.csv` when merged with tweet counts.  
4. **Integrity**: All raw CSVs are generated at runtime (not stored in Git); derived weekly volumes and merged datasets are archived externally.

Together, these data sources—public domain ETF data and CC‑BY‑SA tweet samples—allow a FAIR, reproducible analysis of how social discourse around sustainability can be quantitatively linked to financial market activity.

---

## Findings

| Metric                                  | Value  | Lag (weeks) |
|-----------------------------------------|--------|-------------|
| **Max Pearson r** (tweet → ICLN vol.)   | 0.34   | 2           |
| **OLS adj‑R²**                          | 0.11   | 2           |
| **Slope (β)**                           | 5.9 × 10⁶ | 2         |
| **p‑value** (slope)                     | 0.0041 | —           |

**Figure 1 – Overlay of normalized series**  
![Overlay](results/plots/overlay_ICLN.png)

**Figure 2 – Weekly lag correlation**  
![Lag](results/plots/lag_bar.png)

These results confirm a statistically significant leading relationship: peaks in sustainability‑related tweet activity precede trading volume surges in the ICLN ETF by approximately two weeks.

---

## Future Work

1. **Broaden tweet corpus** by ingesting the full Twitter academic stream and exploring other platforms (Reddit, LinkedIn).  
2. **Fine‑tuned sentiment models** using transformers (BERT, RoBERTa) to capture nuance beyond rule‑based VADER scores.  
3. **Expanded financial coverage** to include global ESG indices, green bonds, and individual corporate green‑energy stocks.  
4. **Causal inference frameworks** (Granger causality, vector autoregression) for stronger claims around directional influence.  
5. **User interface**: develop an interactive dashboard (e.g., Plotly Dash) for real‑time monitoring of sustainability sentiment vs market metrics.  

---

## Reference
1. Qian, Edward C. “Climate Change Sentiment Dataset.” GitHub repository, 2024. https://github.com/edwardcqian/climate_change_sentiment
2. Stooq.com. “Historical Quote Data.” Accessed May 2025 via pandas_datareader. https://stooq.com
3. Köhler, Tobias, et al. “Snakemake: A Scalable Bioinformatics Workflow Engine.” Bioinformatics 37.20 (2021): 3012–3014.
4. McKinney, Wes. “Data Structures for Statistical Computing in Python.” Proceedings of the 9th Python in Science Conference, 2010.
5. Hutto, C.J., & Gilbert, E. “VADER: A Parsimonious Rule‑based Model for Sentiment Analysis of Social Media Text.” Proc. AAAI ICWSM 8.1 (2014): 216‑225.

---

## Reproducing

```bash
git clone https://github.com/illinois-data-curation/is477-sp25-group6.git
cd is477-sp25-group6

# 1. Create and activate venv
python3 -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Execute workflow
snakemake --cores 1


