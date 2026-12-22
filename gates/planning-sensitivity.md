# Sensitivity of the 30 s planning rule

The two-voice median radius ranks first in 197 of the 225 settings and ties the modulated median in 28. Of these ties, 10 occur at the 150 m grid limit. The other 18 occur at 125.5 m with a response floor of 0.55. The grid repeats clean cases across transfer fractions, so its counts do not estimate field frequencies.

At +3 dB and both floors fixed at 0.50, the two-voice rule reaches 100 m in 10,000, 4,333 and zero draws at transfer fractions 0.50, 0.75 and 1.00. These are draw counts conditional on the fitted behavioral model. The observed playback data do not identify the transfer fraction.

## Reproduction

Run from the project root with the [pinned packages](../requirements.txt) and the contest attachment directory. The command regenerates the mechanistic fits, the [full grid](../results/planning_sensitivity.csv) and both plots. The default route runs the same analysis.

```sh
python main.py --data "/path/to/C-attachments" --sensitivity --output results
```

The [specification](../docs/model-spec.md#paired-sensitivity-of-the-30-s-planning-rule) fixes the four controls, validation units and pairing. The [implementation](../planning_sensitivity.py) stores one row per call and setting. Radius and paired change columns use metres. The column `reach_100m` is a fraction of draws and `p30_100m` is the median modeled probability for an eight-bird group. Counts in `below_support` and `above_support` identify empty and complete prefixes.

## Verification

- The targeted run from Data01–Data11 produced 675 unique rows with 10,000 draws each. All 15 [Table 9 scenarios](../results/mechanistic_q4_radii.csv) matched the released radius quantiles, support counts and natural 30 s probabilities at 100 m to within 1e-12.
- All 1,980 adjacent comparisons across the four axes were nonincreasing in each radius quantile and in 100 m attainment. Transfer strength had no effect under zero added noise. Empty, interrupted and complete example sequences returned the expected prefix lengths.
- All 75 [Figure 7 cells](../results/core_figure7.csv) and 24 [Figure 8 contrasts](../results/core_figure8.csv) matched the full grid. Vector PDF text, panel alignment and collision checks passed for [Figure 7](../results/core_figure7.pdf) and [Figure 8](../results/core_figure8.pdf).
- The [manuscript](../paper/main.pdf) compiled twice with pdfLaTeX. Pages 17 and 18 contain the [new section](../paper/sensitivity.tex), both figures and Table 13.
- A fresh clone at `3ef4956` reproduced the full grid and both figures. The released plot tables use the direct run's full precision to avoid rounding during CSV reloading. All nine sensitivity artifacts match the clean run byte for byte.
