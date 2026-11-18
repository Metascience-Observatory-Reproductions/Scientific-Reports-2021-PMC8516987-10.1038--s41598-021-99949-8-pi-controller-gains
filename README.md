# Reproducing data in "High performance adaptive maximum power point tracking technique for off-grid photovoltaic systems" with a random number generator

**Summary**

- 28 of the 30 values in the "Kp" column of **Table 2** ("Optimized PI controller") equal `20 × u`, where `u` are 30 consecutive draws of MATLAB's default random stream (Mersenne Twister, seed 5489), starting after the first 905 draws.
- The other two cells (points 3 and 27) do not equal the draw at their position. The "Ki" column is not reproduced by any generator the screen tried.
- The paper presents Table 2 as the output of a harmony-search optimisation: "The optimized PI controller parameters using HS for the 30 cases proposed are given in Table 2." It does not say the Kp values were drawn at random.
- The printed precision changes inside the column: rows 1–19 are rounded to 4 decimals, rows 20–30 are truncated (to 2–4 decimals), and every claimed cell matches under that rule.

## Paper

Banakhr F. A., Mosaad M. I. "High performance adaptive maximum power point tracking technique for off-grid photovoltaic systems." *Scientific Reports* 2021; 11: 20400.
[doi:10.1038/s41598-021-99949-8](https://doi.org/10.1038/s41598-021-99949-8) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC8516987).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

**Table 2** has 30 rows ("points"), one per temperature and irradiance. Its columns are Point, Tem (°C), Irra (W/m2), VMPP (V), PMPP (W) and, under the heading "Optimized PI controller", Kp and Ki. `table2.csv` transcribes it from the article XML (the PDF shows the same values).

The caption reads: "Temperature, irradiance PV voltage and power at MPP and the control parameters." The text says:

- (Adaptive MPPT verification) "The model is simulated for 30 cases, and each case has a certain temperature and irradiance to get the voltage at MPP from the P–V characteristics."
- (Harmony search optimization technique) "HS optimization is used 30 times to obtain the optimal PI controller parameters for each case."
- (same section) "The optimized PI controller parameters using HS for the 30 cases proposed are given in Table 2."

Harmony search (HS) does use random numbers internally; the "Harmony search optimization" section says "The first step in HS is the initialization of the two PI control parameters by supposing random values of them." That describes the optimiser's starting point, not the reported optima. The article has no Methods section, no data availability statement and no statement that Table 2 contains simulated or randomly drawn values.

## Finding

The recipe, in the language the stream implies (MATLAB's default generator):

```matlab
rng('default');                 % Mersenne Twister, seed 5489
rand(905, 1);                   % 905 draws consumed before row 1
Kp = 20 * rand(30, 1);          % Table 2, "Optimized PI controller", Kp, points 1-30
```

- **Range.** Kp is uniform on [0, 20): `a = 0`, `b = 20` exactly. The published values lie between 2.497 and 17.4222.
- **Stream positions.** Row 1 is draw 905 and row 30 is draw 934 of the stream, one draw per row, in table order. Draws 0–904 do not appear in this table (see "Not explained").
- **Printed precision.** The published value equals the generated one rounded (rows 1–19, all 4 decimals) or truncated (rows 20–30, 2 to 4 decimals) at the number of decimals printed in that cell. Counting only cells reproduced under that rule: 18 of 19 in rows 1–19 and 10 of 11 in rows 20–30.
- **What the paper says.** It does not say the Kp values were simulated or drawn from a uniform distribution (see "Table").
- **Screen output.** The screen that found this flagged 17 of the 28 cells (points 4–20; `screen/table2_screen.json`, a rerun on `table2.csv`). The other 11 are neighbouring positions of the same stream that it did not report, because the cells are printed at different precisions.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m` (or MATLAB). Both exit non-zero on any mismatch; `replay.py` writes `compare.csv`. The summary lines:

    28 of 28 claimed Kp cells reproduced (stream positions 905-934, rows 3 and 27 listed separately).
    28 of 28 claimed Kp cells reproduced in MATLAB/Octave (rows 3 and 27 listed separately).

The 28 "claimed" cells are all cells except points 3 and 27, which are listed under "Not explained". The split into rounded and truncated rows was found by inspection, not predicted in advance.

## Published vs generated values

<table>
<tr><th rowspan="2">Point</th><th rowspan="2">Tem (°C)</th><th rowspan="2">Irra (W/m2)</th><th colspan="4">Optimized PI controller, Kp</th></tr>
<tr><th>published</th><th>generated, 20 &times; u (as printed)</th><th>rule</th><th>reproduced</th></tr>
<tr><td>1</td><td>22</td><td>200</td><td>13.6819</td><td>13.6819</td><td>round</td><td>yes</td></tr>
<tr><td>2</td><td>25</td><td>200</td><td>8.0478</td><td>8.0478</td><td>round</td><td>yes</td></tr>
<tr><td>3</td><td>28</td><td>200</td><td>9.6567</td><td>19.6567</td><td>round</td><td>no</td></tr>
<tr><td>4</td><td>31</td><td>200</td><td>8.0437</td><td>8.0437</td><td>round</td><td>yes</td></tr>
<tr><td>5</td><td>34</td><td>200</td><td>12.4134</td><td>12.4134</td><td>round</td><td>yes</td></tr>
<tr><td>6</td><td>37</td><td>200</td><td>3.0874</td><td>3.0874</td><td>round</td><td>yes</td></tr>
<tr><td>7</td><td>22</td><td>400</td><td>7.6269</td><td>7.6269</td><td>round</td><td>yes</td></tr>
<tr><td>8</td><td>25</td><td>400</td><td>3.2227</td><td>3.2227</td><td>round</td><td>yes</td></tr>
<tr><td>9</td><td>28</td><td>400</td><td>15.1622</td><td>15.1622</td><td>round</td><td>yes</td></tr>
<tr><td>10</td><td>31</td><td>400</td><td>17.4222</td><td>17.4222</td><td>round</td><td>yes</td></tr>
<tr><td>11</td><td>34</td><td>400</td><td>7.0155</td><td>7.0155</td><td>round</td><td>yes</td></tr>
<tr><td>12</td><td>37</td><td>400</td><td>13.7107</td><td>13.7107</td><td>round</td><td>yes</td></tr>
<tr><td>13</td><td>22</td><td>600</td><td>5.8830</td><td>5.8830</td><td>round</td><td>yes</td></tr>
<tr><td>14</td><td>25</td><td>600</td><td>10.6126</td><td>10.6126</td><td>round</td><td>yes</td></tr>
<tr><td>15</td><td>28</td><td>600</td><td>16.6485</td><td>16.6485</td><td>round</td><td>yes</td></tr>
<tr><td>16</td><td>31</td><td>600</td><td>11.9498</td><td>11.9498</td><td>round</td><td>yes</td></tr>
<tr><td>17</td><td>34</td><td>600</td><td>6.7062</td><td>6.7062</td><td>round</td><td>yes</td></tr>
<tr><td>18</td><td>37</td><td>600</td><td>5.9845</td><td>5.9845</td><td>round</td><td>yes</td></tr>
<tr><td>19</td><td>22</td><td>800</td><td>9.0519</td><td>9.0519</td><td>round</td><td>yes</td></tr>
<tr><td>20</td><td>25</td><td>800</td><td>8.452</td><td>8.452</td><td>floor</td><td>yes</td></tr>
<tr><td>21</td><td>28</td><td>800</td><td>7.19</td><td>7.19</td><td>floor</td><td>yes</td></tr>
<tr><td>22</td><td>31</td><td>800</td><td>11.16</td><td>11.16</td><td>floor</td><td>yes</td></tr>
<tr><td>23</td><td>34</td><td>800</td><td>14.85</td><td>14.85</td><td>floor</td><td>yes</td></tr>
<tr><td>24</td><td>37</td><td>800</td><td>8.486</td><td>8.486</td><td>floor</td><td>yes</td></tr>
<tr><td>25</td><td>22</td><td>1000</td><td>8.587</td><td>8.587</td><td>floor</td><td>yes</td></tr>
<tr><td>26</td><td>25</td><td>1000</td><td>2.497</td><td>2.497</td><td>floor</td><td>yes</td></tr>
<tr><td>27</td><td>28</td><td>1000</td><td>9.488</td><td>0.488</td><td>floor</td><td>no</td></tr>
<tr><td>28</td><td>31</td><td>1000</td><td>5.803</td><td>5.803</td><td>floor</td><td>yes</td></tr>
<tr><td>29</td><td>34</td><td>1000</td><td>6.3504</td><td>6.3504</td><td>floor</td><td>yes</td></tr>
<tr><td>30</td><td>37</td><td>1000</td><td>13.0738</td><td>13.0738</td><td>floor</td><td>yes</td></tr>
</table>

`compare.csv` has the exact generated values (`repr(float)`), the difference, and the stream position.

## Supporting observations (`python checks.py`)

1. **The operating points match the text.** The 30 (temperature, irradiance) pairs are the 6 × 5 grid the text describes, in order.
2. **Precision is uneven only in Kp.** Ki is printed with 3 decimals in all 30 rows. Kp has 4 decimals in rows 1–19 and 2 to 4 in rows 20–30 (three cells with 2, six with 3, two with 4).
3. **No visible dependence on the operating point.** Pearson r (n = 30) between Kp and temperature, irradiance, VMPP and PMPP is +0.09, -0.14, -0.06 and -0.15. Ki's are -0.03, -0.12, -0.01 and -0.13. This does not test whether optimal gains should vary; it records that these do not.
4. **Ki is correlated with Kp (r = +0.53)** although only Kp is reproduced.
5. **Point 26 agrees with Table 1.** Point 26 (25 °C, 1000 W/m2) has VMPP 17.2 and PMPP 35, equal to Table 1's Vm 17.2 V and Pm 35 W, and the text says "The proposed HS-PI reached to the maximum power value of 35 W without any fluctuations."
6. **Chance.** For one fixed stream position, the chance that all 28 cells match their `20 × u` at their printed precision is about 10^-137 (per cell about 10^-decimals / 20). This ignores the number of generators, seeds and offsets searched; the screen's own figure for 17 cells is about 10^-43 after that adjustment (`screen/table2_screen.json`).

## Not explained

- **Points 3 and 27.** Published 9.6567 and 9.488; the draws at those positions give 19.6567 and 0.48868. The digits agree (19.6567 vs 9.6567; 0.488 vs 9.488) but the leading digit differs. A typing or typesetting difference is one possibility; so is a different underlying value. The PDF prints the same as the XML.
- **The Ki column.** It is not reproduced by any generator the screen tried (`screen/table2_screen.json`: only the Kp hit), nor by an affine map of 30 consecutive, every-second or every-third draw of the same stream (seed 5489, first 20,000 draws; `python search_ki.py` finds 0 windows). Ki correlates with Kp (r = +0.53).
- **Draws 0–904.** Nothing in Table 2 uses them; they may have been spent on other quantities, which this repository does not identify.
- **VMPP and PMPP.** Not reproduced by any generator the screen tried (`screen/table2_screen.json`).

## Open checks

- Whether Ki, or other tables or figures, come from another seed or a derived relation.
- Whether the Kp values reproduce the paper's reported controller behaviour; the paper gives no per-point gain values outside Table 2.
- A web search found no thesis or preprint of this work. It also listed another PV adaptive-control article (PMC12644886) that was not examined and may have related tables.

## Technical notes

- MATLAB's `rand` and NumPy's `RandomState.random_sample` both build a 53-bit double from two 32-bit Mersenne Twister words, so 905 draws consume 1,810 words. Octave has no `rng('default')`; `mt19937_seed5489_state.txt` loads the same state.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'Optimized PI controller / Kp' | `np.random.seed(5489)`, then `7.3e-05 + 19.999954 * np.random.random_sample(925)` | `rng('default')`, then `7.3e-05 + 19.999954 * rand(925, 1)` | 908–924 | 17 of 17 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table2.csv` | Table 2 as published (30 rows) |
| `replay.py` | NumPy replay of the Kp column; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / Octave |
| `checks.py` | consistency checks that need no generator |
| `search_ki.py` | search showing Ki is not an affine image of the same stream |
| `compare.csv` | published, generated and difference for each Kp cell |
| `screen/table2_screen.json` | saved `rngdetect screen` output on `table2.csv` |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python search_ki.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated.** None in the article.
