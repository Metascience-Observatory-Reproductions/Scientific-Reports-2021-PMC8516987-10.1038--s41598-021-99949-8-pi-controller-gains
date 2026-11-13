"""Consistency checks on Table 2 of PMC8516987 that need no generator (NumPy only)."""
import csv
import math
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))
cmp_ = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))   # written by replay.py


def dec(s):
    return len(s.split(".")[1]) if "." in s else 0


col = lambda name: np.array([float(r[name]) for r in rows])
tem, irr, vmpp, pmpp, kp, ki = (col(c) for c in ("Tem (°C)", "Irra (W/m2)", "VMPP (V)", "PMPP (W)", "Kp", "Ki"))

print("1. Design grid. The text says: temperature 22 to 37 C in steps of 3, irradiance 200 to 1000 W/m2 in steps of 200.")
grid = [(t, g) for g in range(200, 1001, 200) for t in range(22, 38, 3)]
print(f"   rows: {len(rows)}; (Tem, Irra) pairs equal the 6 x 5 grid in order: {list(zip(tem, irr)) == grid}")

print("2. Printed precision (decimals) per column.")
for name in ("VMPP (V)", "PMPP (W)", "Kp", "Ki"):
    print(f"   {name}: {dict(sorted(Counter(dec(r[name]) for r in rows).items()))}")
kp_dec = [dec(r["Kp"]) for r in rows]
print(f"   Kp rows 1-19 decimals: {dict(sorted(Counter(kp_dec[:19]).items()))}; "
      f"rows 20-30: {dict(sorted(Counter(kp_dec[19:]).items()))}")
print(f"   Ki is printed with 3 decimals in all {sum(dec(r['Ki']) == 3 for r in rows)} rows.")

print("3. Range of the gains. Kp lies in [0, 20): "
      f"min {kp.min()} (point {int(kp.argmin()) + 1}), max {kp.max()} (point {int(kp.argmax()) + 1}); "
      f"Ki min {ki.min()}, max {ki.max()}.")

print("4. Dependence of the gains on the operating point (Pearson r, n = 30).")
for name, x in (("Tem", tem), ("Irra", irr), ("VMPP", vmpp), ("PMPP", pmpp)):
    print(f"   Kp vs {name}: {np.corrcoef(kp, x)[0, 1]:+.2f}    Ki vs {name}: {np.corrcoef(ki, x)[0, 1]:+.2f}")
print(f"   Kp vs Ki: {np.corrcoef(kp, ki)[0, 1]:+.2f}. Adjacent points differ by one temperature step; "
      f"mean |Kp(i+1) - Kp(i)| = {np.abs(np.diff(kp)).mean():.2f} against a Kp range of {kp.max() - kp.min():.2f}.")

print("5. Table 2 against Table 1 (module at standard conditions: Vm 17.2 V, Pm 35 W) and the text.")
p26 = rows[25]
print(f"   point 26 (25 C, 1000 W/m2): VMPP {p26['VMPP (V)']}, PMPP {p26['PMPP (W)']}; "
      f"max PMPP in the table {pmpp.max()} at point {int(pmpp.argmax()) + 1}.")
print("   The text says 'the proposed HS-PI reached to the maximum power value of 35 W' at point 26.")

print("6. Chance that the Kp cells equal 20*u at one fixed stream position by luck (claimed cells).")
claimed = [c for c in cmp_ if c["Kp_claimed"] == "1"]
logp = sum(math.log10(10.0 ** -int(c["Kp_decimals"]) / 20.0) for c in claimed)
print(f"   per cell about 10^-dec / 20; product over {len(claimed)} claimed cells: 10^{logp:.0f} "
      f"(before allowing for the number of generators, seeds and offsets searched; the screen's own "
      f"figure for the 17 cells it flagged is in screen/table2_screen.json)")

print("7. Cells that do not follow 20*u at their stream position.")
for c in cmp_:
    if c["Kp_claimed"] == "0":
        print(f"   point {c['Point']}: published {c['Kp_published']}, 20*u = {float(c['Kp_generated']):.6f}, "
              f"published - generated = {c['Kp_diff']}")

print("8. Rounding rule of the reproduced cells.")
for lo, hi in ((1, 19), (20, 30)):
    sub = [c for c in claimed if lo <= int(c["Point"]) <= hi]
    print(f"   points {lo}-{hi}: {len(sub)} cells, all reproduced by {sub[0]['Kp_rule']}(): "
          f"{all(c['Kp_reproduced'] == '1' for c in sub)}")
