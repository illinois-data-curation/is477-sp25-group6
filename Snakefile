
rule all:
    input: "results/plots/overlay_ICLN.png"

rule download_etf:
    output:
        expand("data/finance/{t}_prices.csv", t=["ESGU","ICLN","TAN"])
    script: "scripts/download_etf_data.py"

rule download_social:
    output: "data/social/climate_change_sample_tweets.csv"
    script: "scripts/download_social_data.py"

rule profile_etf:
    input: expand("data/finance/{t}_prices.csv", t=["ESGU","ICLN","TAN"])
    output: ["assets/etf_profile.csv", "assets/etf_volume_box.png"]
    script: "scripts/profile_etf_data.py"

rule profile_social:
    input: "data/social/climate_change_sample_tweets.csv"
    output: ["assets/social_profile.csv", "assets/keyword_dist.png"]
    script: "scripts/profile_social_data.py"

rule clean_social:
    input: "data/social/climate_change_sample_tweets.csv"
    output: "data/processed/social_daily_counts.csv"
    script: "scripts/clean_social_data.py"


rule merge:
    input:
        social="data/processed/social_weekly_counts.csv",
        etf="data/finance/ICLN_prices.csv"
    output: "data/processed/merged_daily.csv"
    script: "scripts/merge_social_finance.py"

rule analyze:
    input: "data/processed/merged_daily.csv"
    output: "results/plots/overlay_ICLN.png"
    script: "scripts/eda_analysis.py"

