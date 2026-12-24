# How much does Madagascar matter to the global malaria trend?

[English](README.md) · [简体中文](README.zh-CN.md) · [Index / 索引](../../README.md)

**The decline under fixed populations hinges on one country.** In the [WHO World malaria report 2026, Annex 3G](https://www.who.int/publications/m/item/annexes-world-malaria-report-2026), global estimated deaths rose from 628,073 in 2024 to 634,050 in 2025. Using the same population at risk in both years gives a different question. How many deaths would the changes in unit-specific rates account for at fixed population sizes?

| Population weights | All 100 units | Remaining 99 after excluding Madagascar |
|---|---:|---:|
| 2024 | −9,921.56 | +1,388.25 |
| 2025 | −10,165.80 | +1,418.47 |

Values are Gemini’s estimated contributions in deaths. The observed change in the **published point estimates** is +5,977. With 2024 weights the companion population term is +15,898.56. Madagascar’s own point estimate fell from 20,903 to 9,826. Of 100 single deletions, only its removal reversed the sign. **The hypothesis that the decline survives every single deletion failed.** This sensitivity does not justify excluding the country.

## What was held constant

For each unit, take the difference between its 2025 and 2024 deaths per person at risk. Multiply by that unit’s population at risk in a fixed year and sum. Do this for both years separately. The six-region version also has a negative rate component in the full sample.

Data come from the Long_Format sheet of wmr2026_annex_3g.xlsx. The input lists a unit code followed by population at risk and estimated deaths for 2024, then 2025. The main sample takes 99 country or territory rows plus South-East Asia once as a region because India’s country death field is blank. The other regional totals and WORLD are comparison rows. Deaths reconcile exactly. The units fall short of the published population totals by 71,831 and 74,142, respectively. The log checks two ways of treating that residual.

## What would settle the question

This is an accounting decomposition of estimated counts. It cannot establish a causal effect, a statistically significant decline or a count of lives saved. A separate team could repeat the test after the next WHO revision and compare the Madagascar estimates with independent mortality surveillance. Gemini used the frozen extract and could not retrieve the workbook directly. The archived workbook digest matches the one supplied with the task.

## Check the result

The [input](data.txt) matches the bytes embedded in the [script](verify.py). Both SHA-256 digests match the Gemini delivery. The [reported output](reported-output.txt) comes from Gemini’s report. Independent numerical replication is pending. Run from this directory with Python 3.11 or later using the standard library.

```sh
shasum -a 256 -c SHA256SUMS
python3 verify.py
```
