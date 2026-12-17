# Codebook: Chief Index SEC CEO Benchmarks (v2026.1)

Canonical research methodology: https://chiefindex.com/methodology
Institutional API and full-panel access: https://chiefindex.com/pricing

## File Schemas

### 1. `ceo_event_base_rates_2026.csv`
- `event_type`: Standardized leadership transition or cohort category.
- `cases_n`: Sample size of SEC-sourced cases.
- `sector_beat_rate_pct`: Share of tenures outperforming matched sector ETF.
- `median_annual_excess_return_pct`: Median annualized total return minus matched sector ETF.
- `headline_base_rate`: Full published benchmark string from `chiefindex.com/research/base-rates`.
- `three_day_market_reaction_pct`: Median 3-day abnormal return around the filing date.

### 2. `gics_sector_ceo_benchmarks_2003_2026.csv`
- `gics_sector`: GICS sector classification.
- `total_ceo_tenures`: Total deduplicated CEO, Co-CEO, and Interim CEO spells (2003 to 2026).
- `active_issuer_tenures`: Spells at currently active public issuers.
- `historical_delisted_tenures`: Spells at delisted, acquired, or historical SEC registrants.
- `delisted_share_pct`: Percentage of sector spells occurring at historical/delisted issuers.
- `sitting_ceos`, `interim_ceos`, `interim_share_pct`, `co_ceos`: Composition counts and shares.
- `median_tenure_years`, `mean_tenure_years`: Tenure distribution in years.
- `mean_appointment_car_pct`: Mean 3-day appointment cumulative abnormal return (%).

### 3. `annual_survivorship_bias_ceo_exits_2006_2026.csv`
- `year`: Calendar year of CEO departure.
- `full_registrant_ceo_exits`: Total SEC-sourced CEO exits across all active and historical registrants.
- `active_public_issuer_exits`: Exits observable if restricting strictly to currently active issuers.
- `delisted_or_historical_exits_omitted_by_active_only`: Exits missed by active-only screens.
- `survivorship_omission_share_pct`: Share of exits missed by active-only screens (%).
- `interim_exits`, `median_exit_tenure_years`, `mean_exit_tenure_years`.

### 4. `long_tenured_megacap_ceos_2026.csv`
- `chief_executive`, `company`, `sector`, `tenure_years`, `annual_vs_sector_pct`, `market_cap`, `chiefindex_ceo_url`, `chiefindex_company_url`.

### 5. `recent_interim_ceos_form8k_2026.csv`
- `start_date`, `executive_and_issuer`, `stint_note`, `filing_label`, `sec_filing_url`, `chiefindex_url`.

### 6. `ceo_say_vs_do_audits_2026.csv`
- `ceo_name`, `company_name`, `audit_verdict` (`Matched`, `Mixed`, or `Diverged`), `audit_excerpt`, `chiefindex_ceo_url`, `chiefindex_company_url`, `source_url`.
