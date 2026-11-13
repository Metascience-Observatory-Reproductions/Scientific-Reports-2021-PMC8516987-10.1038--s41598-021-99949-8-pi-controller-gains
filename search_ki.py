"""Evidence for "Ki is not reproduced by NumPy's/MATLAB's default stream": try Ki = a + b * u over
every window of 30 consecutive (or every 2nd, or every 3rd) draws of RandomState(5489) in the
first 20,000 draws, with a and b solved from the first two points. A window counts as a hit if the
other 28 values are within 0.002 of the fit. Prints the number of hits."""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ki = np.array([float(r["Ki"]) for r in csv.DictReader(open(HERE / "table2.csv", encoding="utf-8"))])
s = np.random.RandomState(5489).random_sample(20000)
hits = best = 0
best_err = 1e9
for stride in (1, 2, 3):
    for st in range(0, len(s) - 30 * stride):
        x = s[st:st + 30 * stride:stride]
        if abs(x[1] - x[0]) < 0.05:
            continue
        b = (ki[1] - ki[0]) / (x[1] - x[0])
        a = ki[0] - b * x[0]
        err = np.abs(a + b * x - ki).max()
        best_err = min(best_err, err)
        hits += err < 0.002
print(f"windows with Ki = a + b*u within 0.002 for all 30 rows: {hits}; smallest max error {best_err:.2f}")
