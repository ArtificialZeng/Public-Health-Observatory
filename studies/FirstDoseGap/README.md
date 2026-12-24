# Can a 7.3 million vaccination gap be read as a count of individual children?

[English](README.md) · [简体中文](README.zh-CN.md) · [Index / 索引](../../README.md) · [Python](verify.py) · [Reported output / 日志](reported-output.txt) · [SHA-256](SHA256SUMS)

**Only under additional assumptions can two totals describe which children missed a dose.** The [July 2026 WHO and UNICEF announcement](https://www.who.int/news/item/15-07-2026-global-childhood-immunization-coverage-inches-forward-despite-conflict-and-hesitancy---unicef--who) gives a figure of about 7.3 million for 2025. The published first-dose totals differ by 7,302,395. A child counted for measles alone reduces that difference even when a different child received DTP alone.

Gemini asked how small the DTP-only group could be **if both rates described the same children in each of 195 countries**. That is a hypothetical interpretation. Annual coverage estimates can involve different birth cohorts, and no individual records were used.

| Constraints on the hypothetical cohort | Minimum DTP-only count, millions |
|---|---:|
| National rates within 0.5 percentage points, each world total within 100 | **7.388** |
| National rates within 1 point, same world totals within 100 | 7.358 |
| National rates within 0.5 points, no world totals imposed | 6.763 |

## The assumption that changes the answer

For each country, split the target population into four groups according to receipt of the first DTP and measles doses. Minimize the sum of the DTP-only groups. National margins force some children into the reverse category, measles only. The reported primary minimum exceeds the deliberately generous 7.35 million cutoff. **Removing the world-total constraints permits a value below the cutoff.** The tolerances are sensitivity assumptions. The figures are continuous estimates, rounded here for readability.

## Evidence and limits

The [WHO estimation notes](https://www.who.int/docs/default-source/immunization/immunization-coverage/wuenic_notes.pdf) explain the population weights. Query [national data](https://xmart-api-public.who.int/WIISE/AD_COVERAGES) and [world data](https://xmart-api-public.who.int/WIISE/AD_GLOBAL_REGIONAL_COVERAGES) for 2025, revision 2025, WUENIC, codes DTPCV1 and MCV1. Use TARGETNUMBER and PERCENTAGE for countries, and the GLOBAL row's TARGET_NUMBER and VACCINATED fields. The 195 denominators sum to one more than the global figure. The national percentages matched the [UNICEF release](https://sdmx.data.unicef.org/ws/public/sdmxapi/rest/data/UNICEF,IMMUNISATION,1.0/.IM_DTP1+IM_MCV1...?format=csv&startPeriod=2025&endPeriod=2025), which shares the same underlying estimates.

Run `python3 verify.py --out-dir audit` with Python 3.8+ to export the country tables. The [program](verify.py) contains the inputs and checks the lower bound against feasible assignments. We checked the source digest and exact input transcription. Gemini supplied the calculations and self-check. Independent replication is pending.

This test cannot determine the real number of children who missed a scheduled visit. Different ages at vaccination, migration and timing can change the overlap. Linked records or household surveys of the same birth cohort could measure it. The result gives no basis for changing care or estimating unreported cases.
