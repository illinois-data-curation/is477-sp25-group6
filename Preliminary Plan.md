# Project Plan: The Impact of Sustainability Keywords on Investor Interest

## Overview

Our project examines how the presence of sustainability-oriented keywords within social media dialogues affects investor interest in financial products that focus on sustainability. We want to examine if social media trends regarding topics like "climate change" and "green energy" alongside "ESG" indicators can forecast shifts in investment patterns or price movements of sustainability-focused ETFs as ESG investing grows in popularity.

We plan to investigate potential predictive relationships by merging structured financial market data with unstructured social media data. Our project will involve complete data curation steps: We will perform data acquisition, cleaning, integration, profiling, analysis, and visualization using Python while adhering to reproducible research standards and workflows.

## Research Question

**Are certain keywords or themes ("climate change", "ESG", "green energy") more predictive of investor interest?**

## Team

- **Chris Liu** – Responsible for financial data collection and analysis, Snakemake workflow development, visualization of ETF trends.
- **Kathy Zhong** – Responsible for social media data acquisition and keyword/sentiment analysis, documentation, and automation.

We will collaborate on GitHub using version control and shared issue tracking. Contributions will be tagged and tracked per team member.

## Datasets

### 1. Financial Dataset

- **Source:** Yahoo Finance API (accessed via `yfinance` in Python)
- **Content:** Historical daily closing prices and volume for three sustainability-related ETFs:
  - iShares ESG Aware MSCI USA ETF (`ESGU`)
  - iShares Global Clean Energy ETF (`ICLN`)
  - Invesco Solar ETF (`TAN`)
- **Format:** JSON (fetched via API and converted to CSV for processing)
- **License:** Publicly available for academic use; adheres to Yahoo Finance terms of service
- **Acquisition:** Programmatic via Python script using the `yfinance` package. Ticker-based querying by date.
- **Integrity Check:** We will calculate and store SHA-256 checksums of downloaded CSVs to verify consistency.
- **Rationale:** ETF price and volume data serve as quantitative proxies for investor behavior and interest in sustainable investing themes. By aligning ETF movement with trends in social media discussions, we aim to evaluate potential leading indicators.

### 2. Social Media Dataset

- **Source:** Kaggle (specific dataset TBA)
- **Example Candidates:**
  - *Tweets about Climate Change*
  - *Sustainable Investing Social Media Sentiment Dataset*
- **Content:** Posts or tweets tagged with sustainability-related keywords such as:
  - “climate change”
  - “ESG”
  - “green energy”
  - “sustainable investing”
  - “net zero”
- **Format:** CSV or JSON (varies by dataset)
- **Original Source Traceability:** We will identify the original data source (Twitter API) and cite it in our final report. We will ensure the dataset meets academic/research redistribution licenses (Creative Commons).
- **License:** As defined on the Kaggle dataset page. We will adhere to any restrictions (non-commercial use) and not redistribute the dataset itself—only analysis and summary results.
- **Acquisition:** Programmatic using the Kaggle CLI
- **Integrity Check:** We will generate SHA-256 hash values after downloading and log them with each file to ensure data integrity.
- **Rationale:** This dataset captures public sentiment and attention around sustainability. By analyzing keyword frequency, co-occurrence, and sentiment over time, we aim to determine whether certain terms are more predictive of ESG investment behavior.


## Timeline

| Date         | Task                                                             | Assigned To    |
|--------------|------------------------------------------------------------------|----------------|
| Mar 30–Apr 2 | Finalize plan, set up repo, confirm data sources                | Chris & Kathy  |
| Apr 3–8      | Write Python scripts for ETF and social media data collection   | Chris (finance), Kathy (social) |
| Apr 9–12     | Clean and integrate datasets; perform profiling                 | Chris & Kathy  |
| Apr 13–14    | Draft and submit status report                                  | Chris & Kathy  |
| Apr 15–22    | Perform keyword trend analysis and sentiment modeling           | Kathy          |
| Apr 20–24    | Analyze correlation with ETF movement and visualize findings    | Chris          |
| Apr 25–28    | Develop Snakemake end-to-end workflow                           | Chris & Kathy  |
| Apr 29–30    | Finalize README, documentation, and GitHub release              | Chris & Kathy  |
| May 1        | Submit final project and archive to Zenodo                      | Chris & Kathy  |


