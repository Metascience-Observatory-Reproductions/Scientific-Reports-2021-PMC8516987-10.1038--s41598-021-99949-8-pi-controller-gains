"""Regenerate the Kp column of Table 2 (Optimized PI controller) of PMC8516987 with NumPy only.

Recipe: np.random.seed(5489) (MATLAB's default stream), discard the first 905 draws, then
Kp = 20 * u for the next 30 draws, one per table row. The published value is compared with
the generated one at the printed number of decimals:
  rows 1-19:  printed value = round(20 * u, decimals)
  rows 20-30: printed value = floor(20 * u, decimals)  (truncated)
Rows 3 and 27 differ from the generated value by more than any rounding and are not claimed
(see README, "Not explained"). Writes compare.csv; exits non-zero if any claimed cell fails.
"""
import csv
import sys
from decimal import Decimal, ROUND_FLOOR, ROUND_HALF_EVEN
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OFFSET = 905            # draws consumed before row 1
NOT_CLAIMED = {3, 27}   # published value differs from 20 * u beyond rounding

rows = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))
u = np.random.RandomState(5489).random_sample(OFFSET + len(rows))[OFFSET:]
gen = 20.0 * u

out, ok, n, off = [], 0, 0, []
for i, (r, g) in enumerate(zip(rows, gen), start=1):
    text = r["Kp"]
    dec = len(text.split(".")[1])
    rule = "round" if i <= 19 else "floor"
    q = Decimal(1).scaleb(-dec)
    exact = Decimal(float(g))                      # the binary double, exactly
    printed = exact.quantize(q, rounding=ROUND_HALF_EVEN if rule == "round" else ROUND_FLOOR)
    same = printed == Decimal(text)
    claimed = i not in NOT_CLAIMED
    if claimed:
        n += 1
        ok += same
    else:
        off.append((i, text, float(g)))
    d = float(text) - float(g)
    out.append({"Point": r["Point"], "Tem (°C)": r["Tem (°C)"], "Irra (W/m2)": r["Irra (W/m2)"],
                "stream_position": OFFSET + i - 1, "Kp_decimals": dec, "Kp_rule": rule,
                "Kp_claimed": int(claimed), "Kp_published": text, "Kp_generated": repr(float(g)),
                "Kp_diff": "0" if d == 0 else f"{d:.2e}", "Kp_reproduced": int(same)})
with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for i, text, g in off:
    print(f"row {i}: published {text}, generated {g!r} (not claimed)")
print(f"{ok} of {n} claimed Kp cells reproduced (stream positions {OFFSET}-{OFFSET + len(rows) - 1}, "
      f"rows 3 and 27 listed separately).")
sys.exit(0 if ok == n else 1)
