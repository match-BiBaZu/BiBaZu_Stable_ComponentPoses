# ImpulseTest: 39-workpiece validation

**3,900 fresh moving-belt drops verified: 39 workpieces, 100 trials each.**

All use native +feed impulses of 26.9775 mm/s equivalent (55% strength) throughout transport. Other settings remain 100 ±3 mm/s, 500 mm, friction 0.10/0.05, damping 0.19, elliptic cones, 100 mm release, seed 42 and four workers. Grouping, additional stability assessments and post-exit braking are disabled. Primary outcomes are recorded at the virtual exit.

Both Kk1a and Kl1i exactly reproduce all 100 primary outcomes from the preceding 55% sweep. Twelve baseline comparisons use verified compatible, paired 100-drop raw records. The other 27 use published 10,000-drop moving summaries as descriptive historical references: recorded physical settings and mesh hashes agree, but software versions differ and exact physics parity or pairing is not claimed. Primary exit outcomes are separate from any historical post-exit braking observation.

| Workpiece | Settled /100 | Unsettled | Other outcomes | Baseline settled / N | Baseline type | Change (pp) |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| Df1a | 100 | 0 | 0 | 100 / 100 | Paired 100-drop | +0.00 |
| Df2i | 100 | 0 | 0 | 9999 / 10000 | Historical 10,000-drop | +0.01 |
| Df4a | 99 | 1 | 0 | 10000 / 10000 | Historical 10,000-drop | -1.00 |
| Dk1i | 100 | 0 | 0 | 100 / 100 | Paired 100-drop | +0.00 |
| Dk2a | 94 | 6 | 0 | 9998 / 10000 | Historical 10,000-drop | -5.98 |
| Dk4i | 98 | 2 | 0 | 9906 / 10000 | Historical 10,000-drop | -1.06 |
| Dl1a | 99 | 1 | 0 | 100 / 100 | Paired 100-drop | -1.00 |
| Dl2i | 100 | 0 | 0 | 9999 / 10000 | Historical 10,000-drop | +0.01 |
| Dl4a | 99 | 1 | 0 | 9999 / 10000 | Historical 10,000-drop | -0.99 |
| Kf1i | 6 | 94 | 0 | 0 / 100 | Paired 100-drop | +6.00 |
| Kf2a | 78 | 22 | 0 | 8763 / 10000 | Historical 10,000-drop | -9.63 |
| Kf4i | 52 | 48 | 0 | 8997 / 10000 | Historical 10,000-drop | -37.97 |
| Kk1a | 51 | 49 | 0 | 91 / 100 | Paired 100-drop | -40.00 |
| Kk2i | 72 | 28 | 0 | 9385 / 10000 | Historical 10,000-drop | -21.85 |
| Kk4a | 79 | 21 | 0 | 9988 / 10000 | Historical 10,000-drop | -20.88 |
| Kl1i | 94 | 6 | 0 | 100 / 100 | Paired 100-drop | -6.00 |
| Kl2a | 99 | 1 | 0 | 9994 / 10000 | Historical 10,000-drop | -0.94 |
| Kl4i | 94 | 6 | 0 | 9939 / 10000 | Historical 10,000-drop | -5.39 |
| Qf1i | 100 | 0 | 0 | 100 / 100 | Paired 100-drop | +0.00 |
| Qf2a | 100 | 0 | 0 | 9997 / 10000 | Historical 10,000-drop | +0.03 |
| Qf4i | 100 | 0 | 0 | 9997 / 10000 | Historical 10,000-drop | +0.03 |
| Qk1a | 65 | 35 | 0 | 99 / 100 | Paired 100-drop | -34.00 |
| Qk2i | 99 | 1 | 0 | 9998 / 10000 | Historical 10,000-drop | -0.98 |
| Qk4a | 100 | 0 | 0 | 9993 / 10000 | Historical 10,000-drop | +0.07 |
| Ql1i | 100 | 0 | 0 | 100 / 100 | Paired 100-drop | +0.00 |
| Ql2a | 99 | 1 | 0 | 9997 / 10000 | Historical 10,000-drop | -0.97 |
| Ql4i | 100 | 0 | 0 | 10000 / 10000 | Historical 10,000-drop | +0.00 |
| Rf1a | 100 | 0 | 0 | 100 / 100 | Paired 100-drop | +0.00 |
| Rf2i | 100 | 0 | 0 | 9999 / 10000 | Historical 10,000-drop | +0.01 |
| Rf3a | 100 | 0 | 0 | 10000 / 10000 | Historical 10,000-drop | +0.00 |
| Rf4i | 100 | 0 | 0 | 10000 / 10000 | Historical 10,000-drop | +0.00 |
| Rk1a | 97 | 3 | 0 | 100 / 100 | Paired 100-drop | -3.00 |
| Rk2i | 100 | 0 | 0 | 9997 / 10000 | Historical 10,000-drop | +0.03 |
| Rk3a | 96 | 4 | 0 | 9995 / 10000 | Historical 10,000-drop | -3.95 |
| Rk4i | 100 | 0 | 0 | 9996 / 10000 | Historical 10,000-drop | +0.04 |
| Rl1a | 95 | 5 | 0 | 100 / 100 | Paired 100-drop | -5.00 |
| Rl2i | 99 | 1 | 0 | 9985 / 10000 | Historical 10,000-drop | -0.85 |
| Rl3a | 100 | 0 | 0 | 10000 / 10000 | Historical 10,000-drop | +0.00 |
| Rl4i | 100 | 0 | 0 | 10000 / 10000 | Historical 10,000-drop | +0.00 |

Total statuses: `{'settled': 3564, 'unsettled': 336}`. Every run retains 100 unique trial IDs and seeds; CSV, JSONL, checkpoints and traces reconcile. All delivered impulses have the native +X direction, expected mass-scaled magnitude, and no first-second cutoff.

[Raw audit](verification.json) · [Summary CSV](summary.csv) · [Fixed-reference pose counts](fixed_pose_counts.csv).

A reduction in total settlement may intentionally reject rotating target orientations and must be assessed pose by pose. These counts do not establish zero physical likelihood for an unobserved pose. Existing published catalogues and simulator defaults were not replaced by the validation batch.

## Fresh confirmation replay

All 3,900 primary outcomes, delivered impulse events, complete raw records and motion diagnostics exactly reproduce the previous identical-settings native batch. Every decompressed motion trace and raw JSONL file is identical to its prior counterpart. These are newly executed deterministic-seed confirmation runs, not 3,900 additional independent initial conditions. Known pose-frequency and settlement preservation failures remain; publication does not imply that this setting preserves every old workpiece distribution.
