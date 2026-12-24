# 730 万的接种差额，能当作逐人统计吗？

[English](README.md) · [简体中文](README.zh-CN.md) · [Index / 索引](../../README.zh-CN.md) · [Python](verify.py) · [Reported output / 日志](reported-output.txt) · [SHA-256](SHA256SUMS)

[世卫组织和联合国儿基会 2026 年 7 月的联合发布](https://www.who.int/news/item/15-07-2026-global-childhood-immunization-coverage-inches-forward-despite-conflict-and-hesitancy---unicef--who)提到约 730 万名儿童。2025 年两种疫苗首剂的全球接种人数相差 7,302,395。一个只接种了麻疹首剂的孩子会抵消一个只接种了百白破首剂的孩子，直接相减会掩盖这种情况。

Gemini 检验了一个假设。**若 195 国各自的两项覆盖率描述同一批孩子，只接种百白破首剂的最少有多少人？** 真实接种年龄不同，年度数据可能跨越多个出生队列。本研究只用公开汇总数据。

| 假设条件 | 仅接种百白破首剂的下界 |
|---|---:|
| 各国覆盖率可变动半个百分点，两项全球合计各允许相差 100 人 | **约 738.8 万** |
| 各国可变动一个百分点，保留全球约束 | 约 735.8 万 |
| 各国可变动半个百分点，去掉全球约束 | 约 676.3 万 |

## 结果取决于什么？

在每个国家把儿童分为两种都接种、只接种百白破、只接种麻疹和两种均未接种四组，求第二组总人数的最小值。部分国家的数据要求第三组非空。主检验下界超过预设的宽松门槛 735 万，**去掉全球合计约束就能低于这条线**。这些容差用于压力测试，连续估计值已取整展示。

## 数据与限制

[世卫估计方法](https://www.who.int/docs/default-source/immunization/immunization-coverage/wuenic_notes.pdf)说明了人口权重。在[国别表](https://xmart-api-public.who.int/WIISE/AD_COVERAGES)与[全球表](https://xmart-api-public.who.int/WIISE/AD_GLOBAL_REGIONAL_COVERAGES)中选 2025 年及 2025 修订版 WUENIC 的 DTPCV1、MCV1。国别取 TARGETNUMBER 和 PERCENTAGE，全球取 GLOBAL 行的 TARGET_NUMBER 和 VACCINATED。国别分母之和比全球行多一人。各国百分比与[儿基会同源数据](https://sdmx.data.unicef.org/ws/public/sdmxapi/rest/data/UNICEF,IMMUNISATION,1.0/.IM_DTP1+IM_MCV1...?format=csv&startPeriod=2025&endPeriod=2025)逐项相符。

使用 Python 3.8 以上版本运行 `python3 verify.py --out-dir audit` 导出各国四格表。[程序](verify.py)内嵌输入并核对可行解及下界。已核对程序摘要与输入字节，计算和自检由 Gemini 提供，待独立复算。

跨年接种、迁移和接种年龄差异都会改变重叠人数。要测量实际漏种人数，需要同一出生队列的接种登记或家庭调查。这项检验无法推断漏报人数，也不提供个人接种建议。
