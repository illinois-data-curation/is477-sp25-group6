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
- **Source:** Yahoo Finance or Alpha Vantage API
- **Content:** Historical daily price and volume data for ESG-related ETFs, including:
  - iShares ESG Aware MSCI USA ETF (`ESGU`)
  - iShares Global Clean Energy ETF (`ICLN`)
  - Invesco Solar ETF (`TAN`)
- **Format:** CSV or JSON (via Python API)
- **License:** Complies with Yahoo Finance/Alpha Vantage terms
- **Integrity Check:** Use SHA-256 checksums of retrieved files
- **Rationale:** Measures investor activity through price and volume

### 2. Social Media Dataset
- **Source:** Twitter API v2 (or Reddit API)
- **Content:** Posts using sustainability-related keywords such as:
  - "ESG", "green investing", "climate change", "sustainable finance", "clean energy"
- **Format:** JSON (raw API data)
- **License:** Complies with API terms of service; data will not be redistributed
- **Integrity Check:** Logs of API queries and sample hash checks
- **Rationale:** Captures shifts in public discussion that may relate to investor behavior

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


