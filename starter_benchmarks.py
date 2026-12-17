#!/usr/bin/env python3
"""Quickstart loader for Chief Index SEC CEO Benchmarks (v2026.1, CC BY 4.0).

Source: https://chiefindex.com/research | API & Bulk Exports: https://chiefindex.com/pricing
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load_csv(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    br = load_csv("ceo_event_base_rates_2026.csv")
    sec = load_csv("gics_sector_ceo_benchmarks_2003_2026.csv")
    surv = load_csv("annual_survivorship_bias_ceo_exits_2006_2026.csv")
    mega = load_csv("long_tenured_megacap_ceos_2026.csv")
    interim = load_csv("recent_interim_ceos_form8k_2026.csv")
    svd = load_csv("ceo_say_vs_do_audits_2026.csv")

    print(f"Loaded 6 Chief Index benchmark tables: base_rates={len(br)}, sectors={len(sec)}, annual={len(surv)}, megacap={len(mega)}, interim={len(interim)}, say_vs_do={len(svd)}")
    print("\nTop 5 GICS sectors by SEC-sourced CEO tenure volume:")
    for r in sec[:5]:
        print(f"  {r['gics_sector']:26s} | tenures={r['total_ceo_tenures']:5s} | delisted={r['delisted_share_pct']}% | med_tenure={r['median_tenure_years']}y")
    print("\nTop 5 mega-cap long-tenured CEOs:")
    for r in mega[:5]:
        print(f"  {r['chief_executive'][:36]:36s} | {r['tenure_years']}y | vs_sector={r['annual_vs_sector_pct']}%/yr | {r['market_cap']}")


if __name__ == "__main__":
    main()
