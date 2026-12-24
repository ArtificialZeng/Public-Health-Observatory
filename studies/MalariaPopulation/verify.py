#!/usr/bin/env python3
# Standalone verification script for Research MR01 / 01
# Dependencies: Python 3.9+ standard library only (hashlib, fractions)
import hashlib
from fractions import Fraction
# Verbatim frozen ASCII transcript (3303 bytes, trailing LF)
DATA = """AF-AGO 37885849 14969 39040038 15223
AF-BDI 14047786 5880 14390002 5850
AF-BEN 14462724 7589 14814459 7463
AF-BFA 23548781 11888 24074580 11678
AF-BWA 1671464 1 1698635 13
AF-CAF 5330689 5549 5513282 5677
AF-CIV 31934230 7986 32711546 7913
AF-CMR 29123743 11958 29879337 11977
AF-COD 109276264 108352 112832473 109123
AF-COG 6332961 2129 6484437 2159
AF-COM 866628 139 882847 125
AF-CPV 136468 2 137104 0
AF-DZA 2749872 0 2786350 0
AF-ERI 3535603 493 3607003 407
AF-ETH 89800641 24061 92120994 39080
AF-GAB 2538951 128 2593129 127
AF-GHA 34427413 10557 35064272 10686
AF-GIN 14754785 10048 15099727 9919
AF-GMB 2759987 533 2822093 286
AF-GNB 2201352 921 2249515 925
AF-GNQ 1892516 205 1938431 206
AF-KEN 56432944 12593 57532492 12780
AF-LBR 5612817 4541 5731206 4561
AF-MDG 31964956 20903 32740678 9826
AF-MLI 24478595 12235 25198821 12021
AF-MOZ 34631766 16321 35631653 16308
AF-MRT 5169395 825 5315064 599
AF-MWI 21655286 7595 22216119 7709
AF-NAM 2405166 32 2454922 92
AF-NER 27032412 26226 27917831 26305
AF-NGA 232679477 180409 237527781 180429
AF-RWA 14256566 2680 14569340 3862
AF-SEN 18501984 1515 18931966 752
AF-SLE 8642022 7366 8819794 7192
AF-SSD 11943408 7595 12188788 7836
AF-STP 235536 1 240254 0
AF-SWZ 347989 0 351728 2
AF-TCD 20076847 16792 20773714 16965
AF-TGO 9515235 3646 9721607 3630
AF-TZA 68560157 25153 70545865 25501
AF-UGA 50015092 19066 51384894 19170
AF-ZAF 6400718 10 6474731 9
AF-ZMB 21314955 8279 21913874 8439
AF-ZWE 13098353 381 13347513 1233
AFRO 1114322214 597552 1142345031 604058
AM-ARG 228480 0 229256 0
AM-BLZ 287778 0 291817 0
AM-BOL 5631548 12 5708004 9
AM-BRA 43035710 54 43200918 39
AM-COL 11708511 26 11827901 10
AM-CRI 1795468 0 1803532 0
AM-DOM 6294526 0 6345714 0
AM-ECU 10277374 0 10364884 1
AM-GTM 13895328 0 14107855 0
AM-GUF 170699 0 173544 0
AM-GUY 831086 29 835986 10
AM-HND 9805921 0 9969098 0
AM-HTI 10517837 134 10637143 114
AM-MEX 2774253 1 2797274 0
AM-NIC 6086202 0 6166601 0
AM-PAN 3025436 0 3062696 4
AM-PER 13439401 10 13580330 8
AM-PRY 249449 0 252470 0
AM-SLV 1286653 0 1292197 0
AM-SUR 93705 0 94505 0
AM-VEN 14202771 116 14258448 134
EM-AFG 32927210 270 33851093 226
EM-ARE 11027129 0 11346000 0
EM-DJI 876447 72 887961 30
EM-EGY 116538257 0 118365994 0
EM-IRN 934906 0 943584 0
EM-IRQ 5985461 0 6112700 0
EM-MAR 38081173 0 38430770 0
EM-OMN 5281538 0 5494691 0
EM-PAK 247025227 3037 250908895 2482
EM-SAU 3641886 0 3706609 0
EM-SDN 50448962 12689 51662147 12794
EM-SOM 19009151 2496 19654739 2580
EM-SYR 24672759 0 25620426 0
EM-YEM 26120971 3054 26887363 3067
EMRO 582571077 21618 593872972 21179
EU-ARM 2973840 0 2952364 0
EU-AZE 237741 0 239147 0
EU-GEO 38076 0 38066 0
EU-KAZ 20592571 0 20843754 0
EU-KGZ 5605087 0 5690126 0
EU-TJK 3537369 0 3602768 0
EU-TKM 487142 0 495225 0
EU-TUR 5685797 0 5699552 0
EU-UZB 36361 0 37053 0
EURO 39193984 0 39598055 0
PAHO 155638136 382 157000173 329
SEARO 1461729358 3870 1474404404 3531
WORLD 4405540861 628073 4461617602 634050
WP-CHN 593588544 0 592239708 0
WP-IDN 283487930 1074 285721235 1322
WP-KHM 12547986 0 12696794 0
WP-KOR 3620231 0 3616692 0
WP-LAO 4042916 0 4096628 0
WP-MYS 1422306 0 1439113 0
WP-PHL 67234082 29 67781557 5
WP-PNG 10576501 3315 10762817 3308
WP-SLB 811006 233 830258 318
WP-VNM 74426813 0 74876996 0
WP-VUT 327777 0 335169 0
WPRO 1052086092 4651 1054396967 4953
"""
EXPECTED_BYTES = 3303
EXPECTED_SHA256 = "f048493636ba637a93fb79492db0aed6599cf68451d8399ec24e8f751c394941"
# Exact rational and IEEE-754 decomposition helper
def decompose_units(units):
    out = []
    for code, n24, d24, n25, d25 in units:
        r24 = Fraction(d24, n24)
        r25 = Fraction(d25, n25)
        dd = d25 - d24
        rate_24 = n24 * (r25 - r24)
        pop_25 = (n25 - n24) * r25
        rate_25 = n25 * (r25 - r24)
        pop_24 = (n25 - n24) * r24
        rate_sym = Fraction(n24 + n25, 2) * (r25 - r24)
        pop_sym = Fraction(r24 + r25, 2) * (n25 - n24)
        assert rate_24 + pop_25 == dd
        assert rate_25 + pop_24 == dd
        assert rate_sym + pop_sym == dd
        r24_f = d24 / n24
        r25_f = d25 / n25
        e24 = abs((n24 * (r25_f - r24_f) + (n25 - n24) * r25_f) - dd)
        e25 = abs((n25 * (r25_f - r24_f) + (n25 - n24) * r24_f) - dd)
        esym = abs((0.5 * (n24 + n25) * (r25_f - r24_f) + 0.5 * (r24_f + r25_f) * (n25 - n24)) - dd)
        rec = {
            "code": code,
            "n24": n24,
            "d24": d24,
            "n25": n25,
            "d25": d25,
            "dd": dd,
            "r24_100k": float(r24 * 100000),
            "r25_100k": float(r25 * 100000),
            "rate_24": rate_24,
            "pop_25": pop_25,
            "rate_25": rate_25,
            "pop_24": pop_24,
            "rate_sym": rate_sym,
            "pop_sym": pop_sym,
            "err_f": max(e24, e25, esym),
        }
        out.append(rec)
    return out
# Main verification pipeline
def main():
    raw = DATA.encode("ascii")
    sha = hashlib.sha256(raw).hexdigest()
    print("=== 1. FROZEN TRANSCRIPT INTEGRITY CHECK ===")
    print(f"Byte count : {len(raw)} (expected {EXPECTED_BYTES})")
    print(f"SHA256     : {sha}")
    assert len(raw) == EXPECTED_BYTES, "Byte count mismatch"
    assert sha == EXPECTED_SHA256, "SHA256 mismatch"
    print("Integrity  : PASS")
    rows = []
    for line in DATA.splitlines():
        p = line.split()
        rows.append((p[0], int(p[1]), int(p[2]), int(p[3]), int(p[4])))
    by_code = {r[0]: r for r in rows}
    print("=== 2. REGIONAL AND GLOBAL RECONCILIATION ===")
    prefix_to_region = [
        ("AF-", "AFRO"),
        ("AM-", "PAHO"),
        ("EM-", "EMRO"),
        ("EU-", "EURO"),
        ("WP-", "WPRO"),
    ]
    for pref, reg in prefix_to_region:
        sub = [r for r in rows if r[0].startswith(pref)]
        sn24 = sum(r[1] for r in sub)
        sd24 = sum(r[2] for r in sub)
        sn25 = sum(r[3] for r in sub)
        sd25 = sum(r[4] for r in sub)
        _, rn24, rd24, rn25, rd25 = by_code[reg]
        print(f"{reg:5s} (units={len(sub):2d}): dN24={sn24 - rn24:+7d}, dD24={sd24 - rd24:+d}, dN25={sn25 - rn25:+7d}, dD25={sd25 - rd25:+d}")
    regions6 = ["AFRO", "PAHO", "EMRO", "EURO", "SEARO", "WPRO"]
    reg_rows = [by_code[k] for k in regions6]
    _, wn24, wd24, wn25, wd25 = by_code["WORLD"]
    dn24_6 = sum(r[1] for r in reg_rows) - wn24
    dd24_6 = sum(r[2] for r in reg_rows) - wd24
    dn25_6 = sum(r[3] for r in reg_rows) - wn25
    dd25_6 = sum(r[4] for r in reg_rows) - wd25
    print(f"6-Regions minus WORLD : dN24={dn24_6:+d}, dD24={dd24_6:+d}, dN25={dn25_6:+d}, dD25={dd25_6:+d}")
    main_units = [r for r in rows if ("-" in r[0]) or (r[0] == "SEARO")]
    dn24_m = sum(r[1] for r in main_units) - wn24
    dd24_m = sum(r[2] for r in main_units) - wd24
    dn25_m = sum(r[3] for r in main_units) - wn25
    dd25_m = sum(r[4] for r in main_units) - wd25
    print(f"Main-100 minus WORLD  : dN24={dn24_m:+d}, dD24={dd24_m:+d}, dN25={dn25_m:+d}, dD25={dd25_m:+d}")
    print("=== 3. MAIN SAMPLE (100 UNITS) TWO-WAY & SYMMETRIC DECOMPOSITION ===")
    dec = decompose_units(main_units)
    tot_dd = sum(x["dd"] for x in dec)
    tot_r24 = sum(x["rate_24"] for x in dec)
    tot_p25 = sum(x["pop_25"] for x in dec)
    tot_r25 = sum(x["rate_25"] for x in dec)
    tot_p24 = sum(x["pop_24"] for x in dec)
    tot_rsym = sum(x["rate_sym"] for x in dec)
    tot_psym = sum(x["pop_sym"] for x in dec)
    assert tot_dd == wd25 - wd24 == 5977
    assert tot_r24 + tot_p25 == tot_dd
    assert tot_r25 + tot_p24 == tot_dd
    assert tot_rsym + tot_psym == tot_dd
    max_float_err = max(x["err_f"] for x in dec)
    print(f"World Deaths 2024 -> 2025 : {wd24} -> {wd25} (net change = {tot_dd:+d})")
    print(f"Fixed 2024 Pop            : Rate = {float(tot_r24):+12.6f}, Pop(r25) = {float(tot_p25):+12.6f}, Sum = {float(tot_r24 + tot_p25):+12.6f}")
    print(f"Fixed 2025 Pop            : Rate = {float(tot_r25):+12.6f}, Pop(r24) = {float(tot_p24):+12.6f}, Sum = {float(tot_r25 + tot_p24):+12.6f}")
    print(f"Symmetric (Kitagawa)      : Rate = {float(tot_rsym):+12.6f}, Pop_sym  = {float(tot_psym):+12.6f}, Sum = {float(tot_rsym + tot_psym):+12.6f}")
    print(f"Exact rational residual   : 0 (max IEEE-754 unit error = {max_float_err:.3e})")
    print("=== 4. SIX-REGION AGGREGATE DECOMPOSITION ===")
    rdec = decompose_units(reg_rows)
    rtot_r24 = sum(x["rate_24"] for x in rdec)
    rtot_p25 = sum(x["pop_25"] for x in rdec)
    rtot_r25 = sum(x["rate_25"] for x in rdec)
    rtot_p24 = sum(x["pop_24"] for x in rdec)
    rtot_rsym = sum(x["rate_sym"] for x in rdec)
    rtot_psym = sum(x["pop_sym"] for x in rdec)
    print(f"6-Region Fixed 2024 Pop   : Rate = {float(rtot_r24):+12.6f}, Pop(r25) = {float(rtot_p25):+12.6f}")
    print(f"6-Region Fixed 2025 Pop   : Rate = {float(rtot_r25):+12.6f}, Pop(r24) = {float(rtot_p24):+12.6f}")
    print(f"6-Region Symmetric        : Rate = {float(rtot_rsym):+12.6f}, Pop_sym  = {float(rtot_psym):+12.6f}")
    print(f"Same negative direction?  : {(rtot_r24 < 0) and (rtot_r25 < 0) and (rtot_rsym < 0)}")
    for x in rdec:
        print(f"  {x['code']:5s}: dD={x['dd']:+6d}, r24={x['r24_100k']:7.4f}, r25={x['r25_100k']:7.4f}, Rate24={float(x['rate_24']):+10.4f}, Rate25={float(x['rate_25']):+10.4f}")
    print("=== 5. LEAVE-ONE-OUT (LOO) COUNTEREXAMPLE & MINIMAL FLIPPING SETS ===")
    flip_24 = []
    flip_25 = []
    flip_any = []
    for x in dec:
        loo24 = tot_r24 - x["rate_24"]
        loo25 = tot_r25 - x["rate_25"]
        item = f"{x['code']} (LOO24={float(loo24):+.6f}, LOO25={float(loo25):+.6f})"
        if loo24 >= 0:
            flip_24.append(item)
        if loo25 >= 0:
            flip_25.append(item)
        if (loo24 >= 0) or (loo25 >= 0):
            flip_any.append(x["code"])
    print(f"Single-unit flips (Fixed 2024 >= 0) : {flip_24}")
    print(f"Single-unit flips (Fixed 2025 >= 0) : {flip_25}")
    print(f"All single-unit flipping codes      : {flip_any}")
    print(f"Unique minimal flipping set (k=1)   : {flip_any}")
    non_mdg_24 = sorted([x for x in dec if x["code"] != "AF-MDG"], key=lambda z: z["rate_24"])
    acc24 = Fraction(0)
    for k, x in enumerate(non_mdg_24, 1):
        acc24 += x["rate_24"]
        if tot_r24 - acc24 >= 0:
            codes24 = [z["code"] for z in non_mdg_24[:k]]
            print(f"Minimal set excluding AF-MDG (Fixed 2024, k={k}): {codes24} -> LOO sum = {float(tot_r24 - acc24):+.6f}")
            break
    non_mdg_25 = sorted([x for x in dec if x["code"] != "AF-MDG"], key=lambda z: z["rate_25"])
    acc25 = Fraction(0)
    for k, x in enumerate(non_mdg_25, 1):
        acc25 += x["rate_25"]
        if tot_r25 - acc25 >= 0:
            codes25 = [z["code"] for z in non_mdg_25[:k]]
            print(f"Minimal set excluding AF-MDG (Fixed 2025, k={k}): {codes25} -> LOO sum = {float(tot_r25 - acc25):+.6f}")
            break
    print("Top 10 negative rate-effect units (sorted by Fixed 2024):")
    for x in sorted(dec, key=lambda z: z["rate_24"])[:10]:
        l24 = float(tot_r24 - x["rate_24"])
        l25 = float(tot_r25 - x["rate_25"])
        print(f"  {x['code']:6s}: dD={x['dd']:+7d}, Rate24={float(x['rate_24']):+11.4f}, Rate25={float(x['rate_25']):+11.4f}, LOO24={l24:+11.4f}, LOO25={l25:+11.4f}")
    print("Top 10 positive rate-effect units (sorted by Fixed 2024):")
    for x in sorted(dec, key=lambda z: z["rate_24"], reverse=True)[:10]:
        print(f"  {x['code']:6s}: dD={x['dd']:+7d}, Rate24={float(x['rate_24']):+11.4f}, Rate25={float(x['rate_25']):+11.4f}")
    print("=== 6. DENOMINATOR RESIDUAL BOUND & FINAL HYPOTHESIS VERDICT ===")
    max_pert_24 = 0.0
    max_pert_25 = 0.0
    for _, n24, d24, n25, d25 in [r for r in main_units if r[0].startswith("AF-")]:
        old24 = float(n24 * (Fraction(d25, n25) - Fraction(d24, n24)))
        new24 = float((n24 + 71831) * (Fraction(d25, n25 + 74142) - Fraction(d24, n24 + 71831)))
        old25 = float(n25 * (Fraction(d25, n25) - Fraction(d24, n24)))
        new25 = float((n25 + 74142) * (Fraction(d25, n25 + 74142) - Fraction(d24, n24 + 71831)))
        max_pert_24 = max(max_pert_24, abs(new24 - old24))
        max_pert_25 = max(max_pert_25, abs(new25 - old25))
    print("Omitted 0-death AFRO residual unit contribution : +0.000000 (both years 0 deaths)")
    print(f"Max perturbation if residual merged into 1 AF-  : dRate24={max_pert_24:.6f}, dRate25={max_pert_25:.6f}")
    refuted = (tot_dd <= 0) or (tot_r24 >= 0) or (tot_r25 >= 0) or (len(flip_any) > 0)
    verdict = "REFUTED (FALSIFIED BY SINGLE-UNIT LOO: AF-MDG)" if refuted else "SUPPORTED"
    print(f"Pre-frozen hypothesis verdict                   : {verdict}")
if __name__ == "__main__":
    main()
