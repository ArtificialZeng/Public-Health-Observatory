#!/usr/bin/env python3
"""
Standalone deterministic verifier for Research MV01 / 01:
Tests same-cohort country-level 2x2 contingency-table compatibility of the
2025 WUENIC DTPCV1 and MCV1 dataset against the 7,350,000 D-only threshold.
Dependencies: Python 3.8+ standard library only (argparse, csv, fractions, hashlib, pathlib).
"""

import argparse
import csv
from fractions import Fraction
import hashlib
from pathlib import Path

EXPECTED_INPUT_BYTES = 3245
EXPECTED_INPUT_SHA256 = "40a4a68527878f91117434ff0b648c78d8fb1be6790acdc94372ec05163c351b"
HYPOTHESIS_THRESHOLD = Fraction(7350000, 1)
DENOM_TOL = 100

RAW_TRANSCRIPT = """GLOBAL 129199946 115726645 108424250
AFG 1455519 67 56
AGO 1375429 67 71
ALB 27269 98 81
AND 565 98 99
ARE 113571 98 98
ARG 504231 80 82
ARM 34667 99 96
ATG 1084 99 97
AUS 303657 92 91
AUT 75214 95 95
AZE 118649 65 71
BDI 454882 89 86
BEL 100951 98 96
BEN 469351 82 49
BFA 709846 95 88
BGD 3392360 93 90
BGR 60135 97 88
BHR 19514 99 99
BHS 4261 99 91
BIH 24161 83 46
BLR 62207 98 98
BLZ 7463 89 88
BOL 254589 65 67
BRA 2503160 98 90
BRB 3092 91 89
BRN 6022 99 99
BTN 9680 99 98
BWA 59722 98 83
CAF 237793 59 44
CAN 359894 92 92
CHE 81602 97 95
CHL 169597 98 95
CHN 8663993 97 95
CIV 976703 84 58
CMR 944612 86 75
COD 4380305 82 55
COG 190828 93 85
COK 144 99 96
COL 687200 94 91
COM 23801 80 70
CPV 6313 93 95
CRI 50358 97 98
CUB 93144 99 99
CYP 13922 99 91
CZE 86773 97 84
DEU 706323 97 96
DJI 23752 86 75
DMA 697 95 80
DNK 59086 97 94
DOM 194629 97 95
DZA 843013 99 96
ECU 265433 80 78
EGY 2423056 99 97
ERI 100992 98 93
ESP 329444 98 96
EST 10591 86 83
ETH 4064567 84 77
FIN 43864 98 95
FJI 16217 95 91
FRA 632846 99 96
FSM 2476 95 81
GAB 67510 65 56
GBR 678013 92 89
GEO 41855 97 86
GHA 874754 99 93
GIN 470108 78 62
GMB 80505 84 78
GNB 62953 90 69
GNQ 55024 84 62
GRC 67987 98 94
GRD 1306 93 83
GTM 374472 86 90
GUY 16042 99 99
HND 232088 88 87
HRV 30907 93 87
HTI 248133 78 62
HUN 84098 99 99
IDN 4377653 85 85
IND 22625184 97 98
IRL 52501 90 87
IRN 1116633 99 99
IRQ 1167893 96 95
ISL 4363 98 94
ISR 170963 99 98
ITA 381824 95 95
JAM 31415 95 93
JOR 229656 98 94
JPN 747129 91 92
KAZ 392812 66 65
KEN 1502230 91 80
KGZ 147953 85 92
KHM 348798 87 87
KIR 3266 97 84
KNA 532 99 93
KOR 245452 98 97
KWT 48493 99 99
LAO 157282 74 58
LBN 91275 88 67
LBR 166060 91 82
LBY 119145 97 93
LCA 1962 90 86
LKA 317167 96 97
LSO 53112 88 80
LTU 22042 92 86
LUX 6931 99 99
LVA 13675 99 99
MAR 611498 98 98
MCO 368 99 88
MDA 30750 82 79
MDG 986344 74 49
MDV 5383 99 99
MEX 1986193 89 88
MHL 701 98 88
MKD 16230 89 63
MLI 941222 90 68
MLT 4215 99 92
MMR 863405 76 71
MNE 6958 92 13
MNG 60971 97 97
MOZ 1253905 90 65
MRT 174428 95 93
MUS 11295 97 97
MWI 668399 94 88
MYS 437891 95 95
NAM 76858 86 84
NER 1083102 95 82
NGA 7245843 70 56
NIC 130596 96 94
NIU 26 95 99
NLD 173762 90 88
NOR 52900 99 96
NPL 541903 98 96
NRU 284 95 71
NZL 58312 92 89
OMN 89502 99 99
PAK 6640692 93 84
PAN 70984 94 87
PER 531122 92 84
PHL 1813836 79 72
PLW 183 99 94
PNG 250021 49 45
POL 296576 99 91
PRK 331049 99 99
PRT 85496 99 98
PRY 133924 82 90
PSE 142638 99 98
QAT 29789 99 99
ROU 177711 85 66
RUS 1237501 97 97
RWA 394958 98 93
SAU 562036 98 99
SDN 1604692 83 68
SEN 536823 94 92
SGP 49770 98 97
SLB 21883 91 78
SLE 247055 92 90
SLV 97113 99 98
SMR 194 89 85
SOM 781035 77 61
SRB 57951 92 73
SSD 340284 76 72
STP 6626 87 87
SUR 10756 80 67
SVK 49469 96 94
SVN 17189 90 94
SWE 96854 97 93
SWZ 28302 84 88
SYC 1757 99 98
SYR 593531 75 69
TCD 863272 86 68
TGO 286111 95 81
THA 568518 96 93
TJK 259704 90 80
TKM 148911 99 98
TLS 29724 89 61
TON 2348 97 95
TTO 15353 99 93
TUN 159235 97 96
TUR 1045251 94 92
TUV 198 99 97
TZA 2360690 87 84
UGA 1693380 98 92
UKR 219287 95 96
URY 32829 99 98
USA 3648663 98 92
UZB 901747 98 99
VCT 1166 99 99
VEN 430590 57 53
VNM 1310974 99 98
VUT 9009 97 74
WSM 5341 99 76
YEM 1363994 49 41
ZAF 1152172 67 66
ZMB 686937 96 92
ZWE 487124 93 90
"""


def fmt_exact_milli(val, signed=False):
    """Formats any Fraction whose denominator divides 1000 as an exact 3-decimal string."""
    scale = 1000
    if (val.numerator * scale) % val.denominator != 0:
        return f"{float(val):+.6f}" if signed else f"{float(val):.6f}"
    scaled = (val.numerator * scale) // val.denominator
    sign_char = "-" if scaled < 0 else ("+" if signed else "")
    abs_val = abs(scaled)
    whole, milli = divmod(abs_val, scale)
    return f"{sign_char}{whole}.{milli:03d}"


def parse_and_audit_input(raw_text):
    raw_bytes = raw_text.encode("ascii")
    byte_len = len(raw_bytes)
    digest = hashlib.sha256(raw_bytes).hexdigest()
    if byte_len != EXPECTED_INPUT_BYTES:
        raise ValueError(f"Byte count mismatch: {byte_len} != {EXPECTED_INPUT_BYTES}")
    if digest != EXPECTED_INPUT_SHA256:
        raise ValueError(f"SHA256 mismatch: {digest} != {EXPECTED_INPUT_SHA256}")

    lines = raw_text.splitlines()
    g_tokens = lines[0].split()
    if g_tokens[0] != "GLOBAL" or len(g_tokens) != 4:
        raise ValueError("Invalid GLOBAL header row")
    g_n, g_d, g_m = int(g_tokens[1]), int(g_tokens[2]), int(g_tokens[3])

    countries = []
    seen = set()
    for line in lines[1:]:
        code, n_str, d_str, m_str = line.split()
        if code in seen:
            raise ValueError(f"Duplicate country code: {code}")
        seen.add(code)
        n_val, d_val, m_val = int(n_str), int(d_str), int(m_str)
        if n_val <= 0 or not (0 <= d_val <= 100) or not (0 <= m_val <= 100):
            raise ValueError(f"Out-of-range input values for {code}")
        countries.append((code, n_val, d_val, m_val))

    if len(countries) != 195:
        raise ValueError(f"Expected 195 country rows, got {len(countries)}")
    return byte_len, digest, (g_n, g_d, g_m), countries


def country_bounds(n_val, d_val, m_val, delta):
    n_frac = Fraction(n_val, 1)
    d_lo = max(Fraction(0, 1), Fraction(d_val, 1) - delta) * n_frac / Fraction(100, 1)
    d_hi = min(Fraction(100, 1), Fraction(d_val, 1) + delta) * n_frac / Fraction(100, 1)
    m_lo = max(Fraction(0, 1), Fraction(m_val, 1) - delta) * n_frac / Fraction(100, 1)
    m_hi = min(Fraction(100, 1), Fraction(m_val, 1) + delta) * n_frac / Fraction(100, 1)
    return d_lo, d_hi, m_lo, m_hi


def solve_scenario(global_row, countries, delta_str, global_tol_int=100, use_global=True):
    _, g_d, g_m = global_row
    delta = Fraction(delta_str)
    tol = Fraction(global_tol_int, 1)

    b_list = []
    for code, n_val, d_val, m_val in countries:
        d_lo, d_hi, m_lo, m_hi = country_bounds(n_val, d_val, m_val, delta)
        b_list.append((code, Fraction(n_val, 1), d_val, m_val, d_lo, d_hi, m_lo, m_hi))

    if not use_global or delta == 0:
        rows = []
        for code, n_frac, d_val, m_val, d_lo, d_hi, m_lo, m_hi in b_list:
            d_cnt = d_lo
            m_cnt = m_hi
            n11 = min(d_cnt, m_cnt)
            n10 = d_cnt - n11
            n01 = m_cnt - n11
            n00 = n_frac - d_cnt - m_cnt + n11
            dual_role = "POS_ACTIVE" if d_lo > m_hi else "ZERO_SLACK"
            rows.append({
                "code": code,
                "N": n_frac,
                "d_pct": d_val,
                "m_pct": m_val,
                "D": d_cnt,
                "M": m_cnt,
                "n11": n11,
                "n10": n10,
                "n01": n01,
                "n00": n00,
                "dual_role": dual_role,
            })
        return rows

    d_alloc = []
    m_alloc = []
    is_rev = []
    for _, _, _, _, d_lo, d_hi, m_lo, _ in b_list:
        if m_lo > d_hi:
            is_rev.append(True)
            d_alloc.append(d_hi)
            m_alloc.append(m_lo)
        else:
            is_rev.append(False)
            d_alloc.append(max(d_lo, m_lo))
            m_alloc.append(m_lo)

    target_d = Fraction(g_d, 1) - tol
    target_m = Fraction(g_m, 1) + tol

    rem_d = target_d - sum(d_alloc)
    if rem_d < 0:
        raise RuntimeError(f"Infeasible lower global D target: {rem_d}")
    for idx, item in enumerate(b_list):
        if not is_rev[idx] and rem_d > 0:
            cap = min(item[5], item[7]) - d_alloc[idx]
            if cap > 0:
                step = min(rem_d, cap)
                d_alloc[idx] += step
                rem_d -= step
    for idx, item in enumerate(b_list):
        if not is_rev[idx] and rem_d > 0:
            cap = item[5] - d_alloc[idx]
            if cap > 0:
                step = min(rem_d, cap)
                d_alloc[idx] += step
                rem_d -= step
    if rem_d != 0:
        raise RuntimeError(f"Could not reach target global D: remaining {rem_d}")

    rem_m = target_m - sum(m_alloc)
    if rem_m < 0:
        raise RuntimeError(f"Infeasible upper global M target: {rem_m}")
    for idx, item in enumerate(b_list):
        if not is_rev[idx] and rem_m > 0:
            cap = min(item[7], d_alloc[idx]) - m_alloc[idx]
            if cap > 0:
                step = min(rem_m, cap)
                m_alloc[idx] += step
                rem_m -= step
    if rem_m != 0:
        raise RuntimeError(f"Could not reach target global M: remaining {rem_m}")

    rows = []
    for idx, (code, n_frac, d_val, m_val, _, _, _, _) in enumerate(b_list):
        d_cnt = d_alloc[idx]
        m_cnt = m_alloc[idx]
        n11 = min(d_cnt, m_cnt)
        n10 = d_cnt - n11
        n01 = m_cnt - n11
        n00 = n_frac - d_cnt - m_cnt + n11
        dual_role = "REV_ACTIVE" if is_rev[idx] else "COUPLED_NONREV"
        rows.append({
            "code": code,
            "N": n_frac,
            "d_pct": d_val,
            "m_pct": m_val,
            "D": d_cnt,
            "M": m_cnt,
            "n11": n11,
            "n10": n10,
            "n01": n01,
            "n00": n00,
            "dual_role": dual_role,
        })
    return rows


def verify_lp_dual_certificate(global_row, countries, delta_str, global_tol_int=100, use_global=True):
    """
    Constructs explicit non-negative LP dual multipliers over the 780 primal
    variables (n11, n10, n01, n00 for 195 countries), verifies dual feasibility
    c_j - (A^T y)_j >= 0 for every variable j in 1..780, and evaluates b^T y.
    """
    _, g_d, g_m = global_row
    delta = Fraction(delta_str)
    tol = Fraction(global_tol_int, 1)

    coupled = bool(use_global and delta > 0)
    lam_gd_lo = Fraction(1, 1) if coupled else Fraction(0, 1)
    lam_gm_hi = Fraction(1, 1) if coupled else Fraction(0, 1)
    if lam_gd_lo < 0 or lam_gm_hi < 0:
        raise AssertionError("Negative global dual multiplier")

    dual_obj = lam_gd_lo * (Fraction(g_d, 1) - tol) - lam_gm_hi * (Fraction(g_m, 1) + tol)
    rev_excess = Fraction(0, 1)
    active_codes = []

    for code, n_val, d_val, m_val in countries:
        alpha_n = Fraction(0, 1)
        d_lo, d_hi, m_lo, m_hi = country_bounds(n_val, d_val, m_val, delta)

        if coupled:
            if m_lo > d_hi:
                mu_d_lo, mu_d_hi = Fraction(0, 1), Fraction(1, 1)
                mu_m_lo, mu_m_hi = Fraction(1, 1), Fraction(0, 1)
                rev_excess += m_lo - d_hi
                active_codes.append(code)
            else:
                mu_d_lo, mu_d_hi = Fraction(0, 1), Fraction(0, 1)
                mu_m_lo, mu_m_hi = Fraction(0, 1), Fraction(0, 1)
        else:
            if d_lo > m_hi:
                mu_d_lo, mu_d_hi = Fraction(1, 1), Fraction(0, 1)
                mu_m_lo, mu_m_hi = Fraction(0, 1), Fraction(1, 1)
                active_codes.append(code)
            else:
                mu_d_lo, mu_d_hi = Fraction(0, 1), Fraction(0, 1)
                mu_m_lo, mu_m_hi = Fraction(0, 1), Fraction(0, 1)

        if min(mu_d_lo, mu_d_hi, mu_m_lo, mu_m_hi) < 0:
            raise AssertionError(f"Negative country dual multiplier in {code}")

        net_d = mu_d_lo - mu_d_hi + lam_gd_lo
        net_m = mu_m_lo - mu_m_hi - lam_gm_hi

        lhs_n11 = alpha_n + net_d + net_m
        lhs_n10 = alpha_n + net_d
        lhs_n01 = alpha_n + net_m
        lhs_n00 = alpha_n

        if not (lhs_n11 <= Fraction(0, 1)):
            raise AssertionError(f"Dual infeasibility on n11 in {code}: {lhs_n11}")
        if not (lhs_n10 <= Fraction(1, 1)):
            raise AssertionError(f"Dual infeasibility on n10 in {code}: {lhs_n10}")
        if not (lhs_n01 <= Fraction(0, 1)):
            raise AssertionError(f"Dual infeasibility on n01 in {code}: {lhs_n01}")
        if not (lhs_n00 <= Fraction(0, 1)):
            raise AssertionError(f"Dual infeasibility on n00 in {code}: {lhs_n00}")

        dual_obj += (
            alpha_n * Fraction(n_val, 1)
            + mu_d_lo * d_lo
            - mu_d_hi * d_hi
            + mu_m_lo * m_lo
            - mu_m_hi * m_hi
        )

    return dual_obj, rev_excess, active_codes


def verify_certificate(rows, global_row, countries, delta_str, global_tol_int=100, use_global=True):
    _, g_d, g_m = global_row
    delta = Fraction(delta_str)
    tol = Fraction(global_tol_int, 1)

    if len(rows) != len(countries):
        raise AssertionError("Row count mismatch in certificate")

    sum_d = Fraction(0, 1)
    sum_m = Fraction(0, 1)
    sum_n10 = Fraction(0, 1)

    for r_row, (code, n_val, d_val, m_val) in zip(rows, countries):
        if r_row["code"] != code:
            raise AssertionError(f"Code order mismatch: {r_row['code']} != {code}")
        n_frac = Fraction(n_val, 1)
        d_lo, d_hi, m_lo, m_hi = country_bounds(n_val, d_val, m_val, delta)

        n11 = r_row["n11"]
        n10 = r_row["n10"]
        n01 = r_row["n01"]
        n00 = r_row["n00"]
        if min(n11, n10, n01, n00) < 0:
            raise AssertionError(f"Negative cell count in {code}")
        if n11 + n10 + n01 + n00 != n_frac:
            raise AssertionError(f"Denominator sum violated in {code}")

        d_cnt = n11 + n10
        m_cnt = n11 + n01
        if not (d_lo <= d_cnt <= d_hi):
            raise AssertionError(f"D interval violated in {code}: {d_cnt} not in ({d_lo}, {d_hi})")
        if not (m_lo <= m_cnt <= m_hi):
            raise AssertionError(f"M interval violated in {code}: {m_cnt} not in ({m_lo}, {m_hi})")

        sum_d += d_cnt
        sum_m += m_cnt
        sum_n10 += n10

    if use_global:
        if abs(sum_d - Fraction(g_d, 1)) > tol:
            raise AssertionError(f"Global D constraint violated: diff={sum_d - g_d}")
        if abs(sum_m - Fraction(g_m, 1)) > tol:
            raise AssertionError(f"Global M constraint violated: diff={sum_m - g_m}")

    dual_lb, rev_excess, active_codes = verify_lp_dual_certificate(
        global_row, countries, delta_str, global_tol_int, use_global
    )
    if sum_n10 < dual_lb:
        raise AssertionError(f"Weak duality violated: primal {sum_n10} < dual {dual_lb}")
    if sum_n10 != dual_lb:
        raise AssertionError(f"Non-zero duality gap: primal {sum_n10} != dual {dual_lb}")

    return {
        "sum_D": sum_d,
        "sum_M": sum_m,
        "primal_n10": sum_n10,
        "dual_lb": dual_lb,
        "rev_excess": rev_excess,
        "active_count": len(active_codes),
        "active_codes": active_codes,
    }


def export_and_reload_csv(rows, csv_path, global_row, countries, delta_str, global_tol_int=100, use_global=True):
    fieldnames = [
        "code", "N", "d_pct", "m_pct",
        "n11_frac", "n10_frac", "n01_frac", "n00_frac",
        "n11_dec", "n10_dec", "n01_dec", "n00_dec",
        "D_dec", "M_dec", "dual_role",
    ]
    with open(csv_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for r_row in rows:
            writer.writerow({
                "code": r_row["code"],
                "N": str(int(r_row["N"])),
                "d_pct": str(r_row["d_pct"]),
                "m_pct": str(r_row["m_pct"]),
                "n11_frac": str(r_row["n11"]),
                "n10_frac": str(r_row["n10"]),
                "n01_frac": str(r_row["n01"]),
                "n00_frac": str(r_row["n00"]),
                "n11_dec": fmt_exact_milli(r_row["n11"]),
                "n10_dec": fmt_exact_milli(r_row["n10"]),
                "n01_dec": fmt_exact_milli(r_row["n01"]),
                "n00_dec": fmt_exact_milli(r_row["n00"]),
                "D_dec": fmt_exact_milli(r_row["D"]),
                "M_dec": fmt_exact_milli(r_row["M"]),
                "dual_role": r_row["dual_role"],
            })

    reloaded = []
    with open(csv_path, "r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            n11 = Fraction(row["n11_frac"])
            n10 = Fraction(row["n10_frac"])
            n01 = Fraction(row["n01_frac"])
            n00 = Fraction(row["n00_frac"])
            reloaded.append({
                "code": row["code"],
                "N": Fraction(int(row["N"]), 1),
                "d_pct": int(row["d_pct"]),
                "m_pct": int(row["m_pct"]),
                "n11": n11,
                "n10": n10,
                "n01": n01,
                "n00": n00,
                "D": n11 + n10,
                "M": n11 + n01,
                "dual_role": row["dual_role"],
            })
    return verify_certificate(reloaded, global_row, countries, delta_str, global_tol_int, use_global)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Verify MV01 2025 WUENIC 2x2 lower bound.")
    parser.add_argument("--out-dir", default=".", help="Directory for exported 195-row CSV certificates.")
    parser.add_argument("--print-all-rows", action="store_true", help="Print all 195 rows of primary certificate.")
    args = parser.parse_args(argv)

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    byte_len, digest, global_row, countries = parse_and_audit_input(RAW_TRANSCRIPT)
    g_n, g_d, g_m = global_row
    sum_n = sum(item[1] for item in countries)
    denom_diff = sum_n - g_n

    print("=== 1. INPUT INTEGRITY AND DENOMINATOR RECONCILIATION ===")
    print(f"Input byte length : {byte_len} (expected {EXPECTED_INPUT_BYTES})")
    print(f"Input SHA256      : {digest}")
    print(f"Countries parsed  : {len(countries)}")
    print(f"Sum country N     : {sum_n}")
    print(f"Published GLOBAL N: {g_n} (diff = {denom_diff:+d}, allowed <= {DENOM_TOL})")
    if abs(denom_diff) > DENOM_TOL:
        print("VERDICT: UNDECIDED (denominator reconciliation exceeded 100)")
        return

    net_global_diff = g_d - g_m
    exact_pos = sum(Fraction(n_v * max(0, d_v - m_v), 100) for _, n_v, d_v, m_v in countries)
    exact_rev = sum(Fraction(n_v * max(0, m_v - d_v), 100) for _, n_v, d_v, m_v in countries)
    print(f"Published GLOBAL D: {g_d}, GLOBAL M: {g_m}, Global net diff: {net_global_diff}")
    print(f"Point-rate pos sum: {fmt_exact_milli(exact_pos)} ({exact_pos})")
    print(f"Point-rate rev sum: {fmt_exact_milli(exact_rev)} ({exact_rev})")

    print("")
    print("=== 2. SCENARIO MATRIX (EXACT RATIONAL PRIMAL-DUAL VERIFICATION) ===")
    scenarios = [
        ("Primary (+-0.5pp, Global +-100)", "0.5", 100, True, "certificate_0p5_global100.csv"),
        ("Control (+-0.0pp, Fixed integer)", "0.0", 100, True, None),
        ("Relaxed (+-0.5pp, No Global row)", "0.5", 100, False, None),
        ("Stress  (+-1.0pp, Global +-100)", "1.0", 100, True, "certificate_1p0_global100.csv"),
        ("Stress  (+-1.0pp, No Global row)", "1.0", 100, False, None),
    ]

    primary_rows = None
    primary_audit = None
    for label, d_str, g_tol, u_glob, fname in scenarios:
        rows = solve_scenario(global_row, countries, d_str, g_tol, u_glob)
        audit = verify_certificate(rows, global_row, countries, d_str, g_tol, u_glob)
        if fname is not None:
            csv_file = out_dir / fname
            csv_audit = export_and_reload_csv(rows, csv_file, global_row, countries, d_str, g_tol, u_glob)
            if csv_audit["primal_n10"] != audit["primal_n10"]:
                raise AssertionError("Reloaded CSV audit mismatch")
        if label.startswith("Primary"):
            primary_rows = rows
            primary_audit = audit
        verdict_flag = "STRICTLY > 7,350,000" if audit["dual_lb"] > HYPOTHESIS_THRESHOLD else "<= 7,350,000"
        print(
            f"{label:33s} | min D-only = {fmt_exact_milli(audit['primal_n10']):>12s} "
            f"({str(audit['primal_n10']):13s}) | sumD-GD = {fmt_exact_milli(audit['sum_D'] - g_d, True):>12s} "
            f"| sumM-GM = {fmt_exact_milli(audit['sum_M'] - g_m, True):>12s} | {verdict_flag}"
        )

    print("")
    print("=== 3. REVERSE-GAP DRIVERS (MCV1 > DTPCV1) ===")
    rev_items = [
        (c, n_v, d_v, m_v, Fraction(n_v * (m_v - d_v), 100))
        for c, n_v, d_v, m_v in countries
        if m_v > d_v
    ]
    rev_items.sort(key=lambda item: item[4], reverse=True)
    for rank, (c, n_v, d_v, m_v, r_exact) in enumerate(rev_items, 1):
        _, d_hi05, m_lo05, _ = country_bounds(n_v, d_v, m_v, Fraction("0.5"))
        _, d_hi10, m_lo10, _ = country_bounds(n_v, d_v, m_v, Fraction("1.0"))
        r05 = max(Fraction(0, 1), m_lo05 - d_hi05)
        r10 = max(Fraction(0, 1), m_lo10 - d_hi10)
        print(
            f"{rank:2d}. {c} | N={n_v:9d} | D={d_v:2d}% M={m_v:2d}% | "
            f"exact={fmt_exact_milli(r_exact):>11s} | +-0.5pp={fmt_exact_milli(r05):>10s} | +-1.0pp={fmt_exact_milli(r10):>10s}"
        )

    r8 = [(c, n_v, d_v, m_v) for c, n_v, d_v, m_v in countries if m_v - d_v >= 3]
    delta_star = Fraction(
        sum(n_v * (m_v - d_v) for _, n_v, d_v, m_v in r8) - 47805 * 100,
        2 * sum(n_v for _, n_v, _, _ in r8),
    )
    tau_star = (Fraction(net_global_diff, 1) + primary_audit["rev_excess"] - HYPOTHESIS_THRESHOLD) / Fraction(2, 1)

    print("")
    print("=== 4. COUNTEREXAMPLE BOUNDARIES AND FINAL DECISION ===")
    print("Primary feasible set non-empty : TRUE (195-row certificate + 780-var LP dual verified)")
    print(f"Primary exact lower/upper bound: {primary_audit['dual_lb']} = {fmt_exact_milli(primary_audit['dual_lb'])}")
    print(f"Margin above 7,350,000         : {fmt_exact_milli(primary_audit['dual_lb'] - HYPOTHESIS_THRESHOLD, True)}")
    print(f"Active reverse countries (+-0.5): {primary_audit['active_count']} -> {','.join(primary_audit['active_codes'])}")
    print(f"Breakpoint delta_star (tol=100): {delta_star} = {float(delta_star):.6f} percentage points")
    print(f"Breakpoint tau_star (delta=0.5): {tau_star} = {fmt_exact_milli(tau_star)} global count tolerance")
    if primary_audit["dual_lb"] > HYPOTHESIS_THRESHOLD:
        print("FINAL DECISION                 : HYPOTHESIS SUPPORTED (lower bound strictly exceeds 7,350,000)")
    else:
        print("FINAL DECISION                 : HYPOTHESIS REFUTED (feasible table <= 7,350,000 constructed)")

    if args.print_all_rows:
        print("")
        print("=== 5. FULL 195-ROW PRIMARY FEASIBLE CERTIFICATE (DELTA=0.5, GLOBAL+-100) ===")
        for r_row in primary_rows:
            print(
                f"{r_row['code']} N={int(r_row['N'])} n11={fmt_exact_milli(r_row['n11'])} "
                f"n10={fmt_exact_milli(r_row['n10'])} n01={fmt_exact_milli(r_row['n01'])} "
                f"n00={fmt_exact_milli(r_row['n00'])} role={r_row['dual_role']}"
            )


if __name__ == "__main__":
    main()
