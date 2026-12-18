---
license: cc-by-4.0
task_categories:
  - tabular-classification
  - tabular-regression
language:
  - en
pretty_name: Chief Index SEC Public-Company CEO Performance, Succession, and Say-vs-Do Benchmarks (2003 to 2026)
size_categories:
  - n<1K
tags:
  - finance
  - corporate-governance
  - sec-edgar
  - ceo-turnover
  - executive-compensation
  - roic
  - quantitative-finance
  - public-companies
---

# Chief Index SEC CEO Performance, Succession, and Say-vs-Do Benchmarks (v2026.2)

Primary-SEC-filing empirical benchmark tables measuring public-company CEO leadership event returns, sector-level turnover and survivorship bias (2003 to 2026), mega-cap founder vs non-founder tenure performance, recent Form 8-K Interim CEO transitions, and audited Say-vs-Do executive claim alignment. Published under **CC BY 4.0** by [Chief Index](https://chiefindex.com).

- **Executed Python Notebook (SEC CEO Tenure vs Shareholder Returns)**: [notebooks/sec_ceo_tenure_vs_shareholder_returns.ipynb](https://github.com/amosWeiskopf/chiefindex-ceo-benchmarks/blob/main/notebooks/sec_ceo_tenure_vs_shareholder_returns.ipynb)

## Canonical Research Hub and Live Access

- Open research portal & methodology: [https://chiefindex.com/research](https://chiefindex.com/research) and [https://chiefindex.com/methodology](https://chiefindex.com/methodology)
- Empirical leadership event base rates: [https://chiefindex.com/research/base-rates](https://chiefindex.com/research/base-rates)
- Live Say vs Do CEO claim audit index (`760+` claims): [https://chiefindex.com/say-vs-do](https://chiefindex.com/say-vs-do)
- Live Form 8-K CEO succession watch: [https://chiefindex.com/succession-watch](https://chiefindex.com/succession-watch)
- Free embeddable live CEO scorecard iframe widget (no API key or login): [https://chiefindex.com/tools/ceo-scorecard-embed/](https://chiefindex.com/tools/ceo-scorecard-embed/)
- Full 37,784-tenure companion panel: [https://github.com/amosWeiskopf/chiefindex-open-panel](https://github.com/amosWeiskopf/chiefindex-open-panel) (`DOI 10.5281/zenodo.24875417`, `DOI 10.7910/DVN/IXAFRL`)
- Bulk CSV exports, Form 8-K alerts, Recruiter Pro, Executive Dossiers, and Institutional API plans: [https://chiefindex.com/pricing](https://chiefindex.com/pricing)

## Included Tables (`v2026.1`)

1. `ceo_event_base_rates_2026.csv` (`21` rows): Empirical sector-excess return distributions, sector beat rates, and 3-day event reactions by leadership event type (planned succession, insider promotion, founder-CEO, retirement, resignation, interim appointment, M&A exit).
2. `gics_sector_ceo_benchmarks_2003_2026.csv` (`12` GICS sectors): Sector-by-sector breakdown across 37,784 SEC-sourced CEO tenures and 45,722 active plus historical issuers, reporting delisted share, interim share, co-CEO count, median/mean tenure, and mean appointment 3-day CAR.
3. `annual_survivorship_bias_ceo_exits_2006_2026.csv` (`21` annual cohorts): Full-registrant vs active-only CEO exits per year quantifying survivorship-bias omission rates and departing tenure medians.
4. `long_tenured_megacap_ceos_2026.csv` (`60` sitting mega-cap CEOs): Sitting long-tenured CEOs with tenure length, annualized total return vs matched sector ETF, market cap, and canonical profile links.
5. `recent_interim_ceos_form8k_2026.csv` (`24` transitions): Recent Form 8-K Item 5.02 Interim CEO appointments with effective dates, stint notes, and direct SEC EDGAR filing URLs.
6. `ceo_say_vs_do_audits_2026.csv` (`100` public audit records): Public executive statements audited against primary SEC filings (`Matched`, `Mixed`, or `Diverged`).
7. `starter_benchmarks.py` (MIT): Standalone Python script to load and summarize all 6 tables cleanly.

## Headline Empirical Benchmarks

- Across 5,748 insider CEO promotions in the SEC filings panel, `46.0%` outpaced their matched sector ETF (`-0.9%/yr` median excess return), compared with `66.7%` for founder-CEOs.
- Across 3,579 non-financial public issuers, founder-CEOs post `14.9%` median trailing GAAP ROIC versus `2.6%` for non-founder successors.
- Across 760+ public CEO claims audited against primary SEC filings on Chief Index, roughly 1 in 5 diverged outright from audited filing numbers.
- Active-only issuer screens omit the majority of historical SEC CEO exits due to delistings, acquisitions, and bankruptcies; full-registrant cohorts in `annual_survivorship_bias_ceo_exits_2006_2026.csv` quantify this survivorship gap year by year.

## Citation

```bibtex
@dataset{weiskopf_2026_chiefindex_benchmarks,
  author       = {Weiskopf, Amos},
  title        = {Chief Index SEC CEO Performance, Succession, and Say-vs-Do Benchmarks (2003 to 2026)},
  year         = 2026,
  publisher    = {Chief Index},
  version      = {2026.2},
  url          = {https://chiefindex.com/research}
}
```

## License

Data files (`*.csv`) and documentation are licensed under **CC BY 4.0** (attribution to Chief Index, `https://chiefindex.com/research`). Starter code (`starter_benchmarks.py`) is licensed under the **MIT License**.

## Archival Mirrors and Persistent Identifiers

- Zenodo archival DOI (CC BY 4.0): [10.5281/zenodo.25333744](https://doi.org/10.5281/zenodo.25333744)
- Figshare archival DOI (CC BY 4.0): [10.6084/m9.figshare.35362396](https://doi.org/10.6084/m9.figshare.35362396)
- Harvard Dataverse DOI (submitted for curation review): [10.7910/DVN/F4QLQM](https://doi.org/10.7910/DVN/F4QLQM)
- Kaggle public dataset: [kaggle.com/datasets/weiskopf/chief-index-sec-ceo-benchmarks-2026](https://www.kaggle.com/datasets/weiskopf/chief-index-sec-ceo-benchmarks-2026)
- Hugging Face dataset: [huggingface.co/datasets/amoswskpf/chiefindex-ceo-benchmarks](https://huggingface.co/datasets/amoswskpf/chiefindex-ceo-benchmarks)
- Wikidata entity: [Q142689320](https://www.wikidata.org/wiki/Q142689320)
- LibHunt open-source index: [libhunt.com/r/chiefindex-ceo-benchmarks](https://www.libhunt.com/r/chiefindex-ceo-benchmarks)

## 2026 Interim CEO Turnover and Scheduled 2027 Handovers (v2026.2)

- `chiefindex_scheduled_2027_handovers.csv` (`24` scheduled transitions): Upcoming public-company CEO handovers from December 2026 through April 2027 (`$349.3B` combined market cap) with SEC Form 8-K references.
- `annual_ceo_exits_and_interim_turnover_2006_2026.csv` (`21` annual cohorts): Full-registrant panel of `27,706` SEC CEO exits (`2006 to 2026 YTD`) and interim turnover rates.
- `gics_sector_interim_ceo_shares_2003_2026.csv` (`11` GICS sectors): Sector-level sitting, historical, and interim CEO shares across `37,784` tenures.
- Live interim CEO tracker: [chiefindex.com/lists/current-interim-ceos](https://chiefindex.com/lists/current-interim-ceos)
- Free embeddable CEO scorecard widget (zero login): [chiefindex.com/tools/ceo-scorecard-embed/](https://chiefindex.com/tools/ceo-scorecard-embed/)
- Kaggle interim CEO dataset: [kaggle.com/datasets/weiskopf/chief-index-2026-interim-ceos-and-ceo-turnover](https://www.kaggle.com/datasets/weiskopf/chief-index-2026-interim-ceos-and-ceo-turnover)
- Hugging Face interim CEO dataset: [huggingface.co/datasets/amoswskpf/chiefindex-2026-interim-ceo-turnover](https://huggingface.co/datasets/amoswskpf/chiefindex-2026-interim-ceo-turnover)
- Harvard Dataverse DOI (v2026.2 interim panel): [10.7910/DVN/KPT9NS](https://doi.org/10.7910/DVN/KPT9NS)
- Mendeley Data DOI (v2026.2 interim panel): [10.17632/zwcyw5z9kr.1](https://doi.org/10.17632/zwcyw5z9kr.1)
- Zenodo v2026.2 archival DOI: [10.5281/zenodo.25340360](https://doi.org/10.5281/zenodo.25340360)
- Mendeley Data DOI (v2026.1 benchmarks, published): [10.17632/npb26prt4x.1](https://doi.org/10.17632/npb26prt4x.1)
- Executed Python notebook (2026 interim CEOs and scheduled 2027 handovers): [notebooks/sec_2026_interim_ceos_and_2027_handovers.ipynb](notebooks/sec_2026_interim_ceos_and_2027_handovers.ipynb)
- Zenodo standalone interim CEO DOI (v2026.1): [10.5281/zenodo.25364282](https://doi.org/10.5281/zenodo.25364282)
- EUDAT B2SHARE DOI: [10.23728/b2share.r21g5-vs017](https://doi.org/10.23728/b2share.r21g5-vs017)
- Wikidata entity: [Q142736291](https://www.wikidata.org/wiki/Q142736291)

## Live Statistics Hub and Executed Notebooks (Updated December 2026)

- Full public-company CEO and leadership statistics hub (24 empirical series, CSV/PNG exports): https://chiefindex.com/statistics
- Live public-company interim CEO tracker (SEC Form 8-K Item 5.02): https://chiefindex.com/lists/current-interim-ceos
- Free embeddable CEO scorecard widget (zero login): https://chiefindex.com/tools/ceo-scorecard-embed/
- Executed Kaggle Notebook (2026 Interim CEOs and Scheduled 2027 Handovers, Apache 2.0): https://www.kaggle.com/code/weiskopf/sec-2026-interim-ceos-and-2027-handovers
- Permanent Zenodo DOI (2026 Interim CEOs and Handovers): https://doi.org/10.5281/zenodo.25364282
- Institutional pricing ($49 board dossiers, $99/mo 8-K alerts, $299/mo Recruiter Pro CSV): https://chiefindex.com/pricing
