# Life expectancy, healthy life years, cancer, suicide and dementia coding

[English](README.md) · [简体中文](README.zh-CN.md) · [Public health](../../README.md) · [Bilingual CSV](records.csv)

> Gemini (Carbon, High) analysed public sources for these notes. The figures have not been independently recalculated for publication. Some records revisit the same data or report results from the cited authors.

- [278 · WHO 2026 Health Statistics Audit: Missed 2030 SDGs and Unregistered Global Causes of Death](#r278)
- [283 · Post-COVID Avoidable Mortality in the EU: How Wide Are East-West Gaps and Male Excess Deaths?](#r283)
- [308 · Post-COVID Global Life Expectancy Audit: US Lag Among High-Income Peers and Missed 2030 NCD Targets](#r308)
- [365 · EU Pushes Retirement Toward 67–70, Yet Women Spend 86.5% of Their 5.2 Extra Years With Activity Limits](#r365)
- [454 · Self-rated health spans 31.3 pp across the EU and fell -4.5 pp among the unemployed: real illness gap, selection bias, or survey-mode shift?](#r454)
- [462 · EU life expectancy hit 81.5 years in 2024, yet an 8.2-yr East-West gap (10.9 yrs men) and 9.8-yr Latvian gender gap persist: why did NL lag 2019?](#r462)
- [485 · Finland (57.1%) vs. Italy (21.7%): does Eurostat hlth_silc_11 show a 2.6x chronic illness gap or a survey artifact?](#r485)
- [561 · EU Suicide Rate Stalls at 10.37/100k: Coding Gaps, Assisted Dying, and 2025 Spikes](#r561)
- [568 · 1.74x EU Cancer Mortality Gap: Why Hasn't the Beating Cancer Plan Closed East-West Divides?](#r568)
- [579 · Finland's Dementia Death Rate 163x Bulgaria's: Nordic Crisis or Coding Illusion?](#r579)

<a id="r278"></a>

## 278 · WHO 2026 Health Statistics Audit: Missed 2030 SDGs and Unregistered Global Causes of Death

Across 29 quantified health SDGs in WHO 2026 statistics, zero are on track globally, 5 regressed, and 9 show no trend; meanwhile 80.3% of global deaths in 2023 lacked meaningful ICD registration, with only 3 of 78 countries in Africa, SE Asia, and E Mediterranean meeting high-quality CRVS.

**Scope**

WHO's press release noted roughly one-fifth ICD coverage, while this audit covers full Table 1.1 denominators and Table 3.1 high-burden regions; exact income-group country tables are absent. Not independently recalculated.

**Sources**

[Source 1 · iris.who.int](https://iris.who.int/handle/10665/385620) · [Source 2 · iris.who.int](https://iris.who.int/server/api/core/bitstreams/45189137-2f10-48e1-ae43-91b0d8ddd120/content)

---

<a id="r283"></a>

## 283 · Post-COVID Avoidable Mortality in the EU: How Wide Are East-West Gaps and Male Excess Deaths?

EU total avoidable mortality fell below pre-COVID levels in 2023, yet preventable rates in 7 states and EU27 female rates stayed unrecovered, Germany exceeded the EU mean, the fixed East-West treatable ratio widened to 3.03x (3.86x peak), and CEE male excess mortality persisted.

**Scope**

Data end in 2023 and lack country-level ICD-10 cause breakdowns, preventing direct attribution of unrecovered rates in Germany and among women to specific diseases or coding shifts. Not independently recalculated.

**Sources**

[Source 1 · ec.europa.eu](https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/hlth_cd_apr?format=TSV)

---

<a id="r308"></a>

## 308 · Post-COVID Global Life Expectancy Audit: US Lag Among High-Income Peers and Missed 2030 NCD Targets

WHO's 2023 ledger of 185 countries shows 50 unrecovered to pre-COVID life expectancy and 88.1% off track for SDG 3.4 NCD targets; e0/e60 decomposition confirms US pre-60 mortality alongside CDC's 2025 rebound to 79.3 years.

**Scope**

GHE2023 stops at 2023 and period life tables amplify single-year conflict shocks; only 91 countries have full death registration, and 146-country details, 2015 regional baselines, and 95% UIs are missing. Not independently recalculated.

**Sources**

[Source 1 · who.int](https://www.who.int/news/item/02-10-2026-new-who-estimates-show-changing-global-health-landscape) · [Source 2 · iris.who.int](https://iris.who.int/server/api/core/bitstreams/45189137-2f10-48e1-ae43-91b0d8ddd120/content) · [Source 3 · cdc.gov](https://www.cdc.gov/nchs/data/databriefs/db580.pdf) · [Source 4 · cdc.gov](https://www.cdc.gov/nchs/products/databriefs/db581.htm)

---

<a id="r365"></a>

## 365 · EU Pushes Retirement Toward 67–70, Yet Women Spend 86.5% of Their 5.2 Extra Years With Activity Limits

Eurostat hlth_hlye (July 2026) and OECD (November 2026) show EU women live 5.2 years longer than men yet spend 86.5% of that extra span with limits, with female healthy life years trailing men's in 8 Nordic/Benelux states—making 67–70 pension indexing regressive for manual workers. Spanish/Italian 2024 survey breaks also inflate over 60% of the EU SDG 3.11 gain.

**Scope**

Luxembourg lacks 2023–2024 data; Spain, Italy, Denmark, Portugal, and Romania carry 2024 b breaks barring direct trends with Germany and France, and Sullivan's method conflates mild and severe disability. Not independently recalculated.

**Sources**

[Source 1 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/sdg_03_11/default/bar?lang=en) · [Source 2 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/tps00150/default/table?lang=en) · [Source 3 · ec.europa.eu](https://ec.europa.eu/eurostat/cache/metadata/en/hlth_hlye_esms.htm) · [Source 4 · oecd.org](https://www.oecd.org/en/publications/health-at-a-glance-europe-2026_64707ff8-en/full-report/healthy-life-expectancy-at-birth-and-at-age-65_6e9e4ebb.html) · [Source 5 · europarl.europa.eu](https://www.europarl.europa.eu/RegData/etudes/STUD/2024/754219/IPOL_STU(2024)

---

<a id="r454"></a>

## 454 · Self-rated health spans 31.3 pp across the EU and fell -4.5 pp among the unemployed: real illness gap, selection bias, or survey-mode shift?

Eurostat hlth_silc_01 (2025) and OECD Europe 2026 show the EU self-rated health spread narrowed -6.8 pp since 2019, with >30% in PT/Baltics choosing 'fair'. Sweden (EU-high 14.2 HLY65 yet -11.4 pp on a 2022 web break) and Greece (12.1% unmet care yet 3rd) refute raw ranks, exposing a 22.0 pp income gap and negative health selection in tight job markets (-4.5 pp).

**Scope**

Objective life and healthy-life expectancy panels end in 2024, unified adjustment factors for wording anchors and web breaks are absent, and cross-sections cannot prove unemployment-health causality. Not independently recalculated.

**Sources**

[Source 1 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/hlth_silc_01/default/table?lang=en) · [Source 2 · ec.europa.eu](https://ec.europa.eu/eurostat/product?mode=view&code=sdg_03_20) · [Source 3 · doi.org](https://doi.org/10.2908/hlth_hlye) · [Source 4 · doi.org](https://doi.org/10.2908/demo_mlexpec) · [Source 5 · doi.org](https://doi.org/10.2908/hlth_silc_08) · [Source 6 · health.ec.europa.eu](https://health.ec.europa.eu/document/download/62c458ad-f0d6-4460-80be-c3b023473cab_en?filename=2026_healthatglance_rep_en.pdf)

---

<a id="r462"></a>

## 462 · EU life expectancy hit 81.5 years in 2024, yet an 8.2-yr East-West gap (10.9 yrs men) and 9.8-yr Latvian gender gap persist: why did NL lag 2019?

Eurostat demo_mlexpec (2024 record 81.5 yrs, 95+ single-age recalc in 2026) maps a 10.9-yr male East-West gap: Lithuania gained +3.1 yrs in 9 yrs via alcohol curbs vs. Latvia's high preventable deaths. NL recovered to 82.1 yrs in 2025, German HLY (62.4) trail Poland by 2.3 yrs, and at 20.2+ yrs remaining at 65, Denmark voted age 70 while France froze at 62y9m.

**Scope**

Unified EU expectancy ends in 2024 (FR p/EU ep) and cause-of-death in 2023; hlth_hlye uses subjective inputs with breaks, and Germany has a Zensus 2022 break. Not independently recalculated.

**Sources**

[Source 1 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/demo_mlexpec/default/bar?lang=en) · [Source 2 · ec.europa.eu](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260313-3) · [Source 3 · ec.europa.eu](https://ec.europa.eu/eurostat/statistics-explained/index.php/Preventable_and_treatable_mortality_statistics) · [Source 4 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/hlth_hlye/default/bar?lang=en) · [Source 5 · oecd.org](https://www.oecd.org/en/publications/health-at-a-glance-europe-2026_64707ff8-en.html) · [Source 6 · demogr.mpg.de](https://www.demogr.mpg.de/en/news_events_6123/news_press_releases_4630/news/international_comparison_life_expectancy_in_germany_is_underwhelming_12217)

---

<a id="r485"></a>

## 485 · Finland (57.1%) vs. Italy (21.7%): does Eurostat hlth_silc_11 show a 2.6x chronic illness gap or a survey artifact?

Methodological cross-check refutes the 2025 Eurostat hlth_silc_11 gap between Finland (57.1%; youth 49.1%) and Italy (21.7%), as ISTAT's parallel AVQ survey records 39.7%, exposing medicated mild-case prompts and proxy-response bias. Still, Finnish youth mental-health sick leave surged +73.4% (101,500) and Baltic +37.9 pp class gaps reflect pension-age confounding.

**Scope**

EHIS condition-specific data end in 2019 (Wave 4 due 2027), objective clinical biomarkers are lacking, and Italy's 2025 jump awaits national quality reports. Not independently recalculated.

**Sources**

[Source 1 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/hlth_silc_11/default/table) · [Source 2 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/hlth_ehis_cd1e/default/table?lang=en) · [Source 3 · ec.europa.eu](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Health_variables_in_SILC_-_methodology) · [Source 4 · oecd.org](https://www.oecd.org/en/publications/health-at-a-glance-europe-2026_64707ff8-en/full-report/chronic-conditions-and-disabilities-among-adults_21354692.html) · [Source 5 · oecd.org](https://www.oecd.org/en/publications/addressing-the-costs-and-care-for-long-covid_87a0c171-en/full-report/long-covid-impacts-health-systems-and-the-economies_608d2480.html) · [Source 6 · istat.it](https://www.istat.it/fascicoloSidi/1562/Questionario%20CAPI-CATI.pdf)

---

<a id="r561"></a>

## 561 · EU Suicide Rate Stalls at 10.37/100k: Coding Gaps, Assisted Dying, and 2025 Spikes

edn-20260909-1 (48,370 EU suicides, 76.4% male) shows a 6-year plateau. Y10–Y34 undetermined codes peak in Slovakia (217/100 suicides) and Bulgaria (81); BE/NL euthanasia is excluded, while Austria's +77% 2025 assisted-dying surge masked a real drop. Destatis (12-21) reported 2025 German suicides rose +9.3% to 11,334 as FR/NL youth self-harm peaked and EU4Health lost €1B.

**Scope**

Harmonized 2024–2025 EU rates lag until 2027–2028, German/Austrian assisted-dying splits remain incomplete, small-country rates fluctuate, and waitlists lack uniform definitions. Not independently recalculated.

**Sources**

[Source 1 · ec.europa.eu](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/edn-20260909-1) · [Source 2 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/tps00122/default/table?lang=en) · [Source 3 · oecd.org](https://www.oecd.org/) · [Source 4 · health.ec.europa.eu](https://health.ec.europa.eu/) · [Source 5 · destatis.de](https://www.destatis.de/)

---

<a id="r568"></a>

## 568 · 1.74x EU Cancer Mortality Gap: Why Hasn't the Beating Cancer Plan Closed East-West Divides?

tps00116 (233.1/100k; 1.74x gap) and ECA 07/2026 show EU4Health cut >35%, cancer drug delays at 655 days (DE 56 vs. RO 1,201), and the 2026-11-25 pharma package easing launch rules. CEE male risk drives the East-West gap, DK female rates reflect smoking/low CVD, BG shows 923/100k CVD censoring, and early-onset cancer rises in young women in 22/24 states.

**Scope**

EU-wide cancer staging microdata are absent, W.A.I.T. excludes compassionate use and omits separate oncology days for PL/LV/LT, and 2024–2025 EU mortality tables arrive in 2027–2028. Not independently recalculated.

**Sources**

[Source 1 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/tps00116/default/table) · [Source 2 · ec.europa.eu](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20260313-1) · [Source 3 · eca.europa.eu](https://www.eca.europa.eu/ECAPublications/SR-2026-07/SR-2026-07_EN.pdf) · [Source 4 · oecd.org](https://www.oecd.org/en/publications/health-at-a-glance-europe-2026_64707ff8-en/full-report/cancer-mortality_5e4d8a37.html) · [Source 5 · oecd.org](https://www.oecd.org/en/publications/delivering-high-value-cancer-care_060869fe-en/full-report/recent-epidemiological-trends-in-the-cancer-burden_c435b1b1.html) · [Source 6 · efpia.eu](https://www.efpia.eu/media/mnfdwzax/efpia-patients-wait-indicator-2025.pdf)

---

<a id="r579"></a>

## 579 · Finland's Dementia Death Rate 163x Bulgaria's: Nordic Crisis or Coding Illusion?

Alzheimer Europe (2026-01; 9.066M cases, 1.2–1.4x gap) debunks hlth_cd_asdr2's 163x FI-BG gap (190.6 vs. 1.2/100k), tied to FI's 2005 pneumonia rule vs. BG's 274.7/100k heart-failure codes and IRIS. Sweden's TLV found 1.5M SEK/QALY even at zero drug price and FR/NL rejected coverage, while Germany signed Europe's first statutory deal on 2026-12-08.

**Scope**

Single underlying cause-of-death rules hide multimorbidity, CEE lacks local biomarker surveys, EU mortality data lag at 2023, and Germany's 2026-12-08 confidential net price is undisclosed. Not independently recalculated.

**Sources**

[Source 1 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/product/view/hlth_cd_asdr2) · [Source 2 · ec.europa.eu](https://ec.europa.eu/eurostat/databrowser/view/hlth_cd_dar/default/table?lang=en) · [Source 3 · ec.europa.eu](https://ec.europa.eu/eurostat/cache/metadata/en/hlth_cdeath_sims.htm) · [Source 4 · ec.europa.eu](https://ec.europa.eu/eurostat/web/products-euro-indicators/w/2-17092026-ap) · [Source 5 · pxdata.stat.fi](https://pxdata.stat.fi/PXWeb/pxweb/en/StatFin/StatFin__ksyyt/11be.px)
