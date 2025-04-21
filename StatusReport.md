# 📋 IS477 Status Report  
**Project ID:** is477‑sp25‑group6  **Date:** 21 Apr 2025  

**Project Title:** *The Impact of Sustainability Keywords on Investor Interest*  

**Contributors**  
- **Chris Liu** — financial dataset lead, integration scripting, visualisation  
- **Kathy Zhong** — social‑media pipeline, text cleaning, documentation  

---

## 1 . Purpose of This Report  
This interim report (1 200 words) details progress on all tasks defined in our
[Preliminary Plan], links every artifact currently in
the repository, updates the project timeline, and explains changes.  

---

## 2 . Task‑by‑Task Update & Artifacts

| # | Work Package | Planned Output | Status (21 Apr) | Repository Artifact |
|---|--------------|---------------|-----------------|---------------------|
| 1 | **Project plan** | Finalised scope & RQ | ✅ Complete | `Preliminary Plan.md` |
| 2 | **Repo scaffolding** | License, citation, requirements | ✅ Complete | `LICENSE`, `CITATION.cff`, `requirements.txt` |
| 3 | **ETF data acquisition** | Python script + CSVs | ✅ Complete | `scripts/download_etf_data.py` → `data/finance/*.csv` |
| 4 | **Social‑media data acquisition** | Python script + CSV | ✅ Complete | `scripts/download_social_data.py` → `data/social/climate_change_sample_tweets.csv` |
| 5 | **Integrity logging** | SHA‑256 checksums | ✅ Complete | `logs/checksums_etf.txt`, `logs/checksums_social.txt` |
| 6 | **Data profiling** | Notebooks | 🔄 50 % (stubs pushed) | `notebooks/profile_etf_data.ipynb`, `notebooks/profile_social_data.ipynb` |
| 7 | **Cleaning & keyword filter** | Clean CSV + counts | 🔄 40 % (stub) | `notebooks/clean_social_data.ipynb` |
| 8 | **Integration schema** | Merge notebook | ⏳ Not started | (to‑be‑created 24 Apr) |
| 9 | **Exploratory analysis** | Correlation / lag tests | ⏳ Not started | (planned 26–27 Apr) |
|10 | **Workflow automation** | `Snakefile` | ⏳ Stub present | `Snakefile` (minimal rule) |
|11 | **README expansion** | Quick‑start, citations | 🔄 Skeleton | `README.md` |
|12 | **Zenodo archiving** | DOI badge | ⏳ Pending | (scheduled 1 May) |

**Highlights**

* Both download scripts are **idempotent** and log SHA‑256 hashes to ensure
  reproducibility.
* `requirements.txt` pins core libraries: `pandas`, `numpy`, `yfinance`,
  `pandas‑datareader`, and `requests`.
* A minimal `Snakefile` stub is committed so reviewers see the automation plan.

---

## 3 . Updated Timeline

| Milestone | Owner | Planned | Revised / Actual | Status |
|-----------|-------|---------|------------------|--------|
| Repo + plan finalised | Both | 02 Apr | 02 Apr | ✅ |
| Dataset scripts ready | Both | 08 Apr | 09 Apr | ✅ |
| Raw data + checksums | Scripts | 12 Apr | 21 Apr | ✅ |
| Data profiling finished | Both | 12 Apr | **23 Apr** | 🔄 |
| Cleaning & keyword counts | Kathy | 12 Apr | **24 Apr** | 🔄 |
| Data integration & schema | Chris | 25 Apr | 25 Apr | ⏳ |
| Exploratory analysis | Chris | 27 Apr | 27 Apr | ⏳ |
| Snakemake workflow | Both | 29 Apr | 29 Apr | ⏳ |
| README polish | Both | 30 Apr | 30 Apr | ⏳ |
| Final GitHub release | Both | 01 May | 01 May | ⏳ |
| Zenodo archive + DOI | Both | 01 May | 01 May | ⏳ |

Colour key — ✅ done 🔄 in progress ⏳ upcoming

---

## 4 . Changes to the Original Plan & Mitigations

| Change | Reason | Impact | Mitigation |
|--------|--------|--------|-----------|
| **Yahoo Finance → Stooq** for ETF data | Yahoo endpoints blocked on campus network | None (daily OHLC still available) | Switched to `pandas‑datareader` with Stooq; updated script & requirements. |
| **Kaggle dataset → GitHub CSV** | Persistent 403 on Kaggle API | Smaller sample (15 k tweets) | Adopted open GitHub file; CC BY‑SA 4.0 license documented. |
| Profiling & cleaning delayed **+2 days** | Extra work handling multilingual text & emojis | Slight shift of downstream tasks | Allocated extra work sessions (22–23 Apr); timeline adjusted but final deadline unaffected. |

No changes to the research question or overall scope.

---

## 5 . Preliminary Findings (early look)

* Tweet counts spike during **COP26 (Nov 2021)** and **IRA passage (Aug 2022)**.  
* Manual overlay of keyword counts vs. `ICLN` volume hints at a volume uptick within ±2 days of those events.  
* Supports running formal lag‑correlation tests in the next sprint.

*(All exploratory charts will be committed in `notebooks/eda_analysis.ipynb` by 27 Apr.)*

---

## 6 . Next Two‑Week Sprint (22 Apr → 01 May)

| Date | Task |
|------|------|
| 22–23 Apr | Finish tweet cleaning; produce `social_daily_counts.csv`. |
| 24–25 Apr | Merge social + finance into `merged_daily.csv`; draft schema diagram. |
| 25–29 Apr | Flesh out `Snakefile` rules (`download`, `clean`, `merge`, `analyze`, `visuals`). |
| 26–27 Apr | Run Pearson/Spearman & 3–5‑day lag regressions. |
| 27–28 Apr | Generate figures (overlay lines, heatmap, regression plot). |
| 29–30 Apr | Expand README (run‑all instructions, dataset citations, license table). |
| 30 Apr–01 May | Tag `final-project` release; archive on Zenodo; embed DOI badge. |

---