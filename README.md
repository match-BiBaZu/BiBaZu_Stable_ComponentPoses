# ImpulseTest: full-transport longitudinal impulses

**Latest snapshot: fresh same-seed confirmation.** All 39 workpieces were rerun for 100 drops each using the selected 55% longitudinal full-transport profile. The setting is a compromise and still fails some old-pose preservation checks; this publication does not claim otherwise. The retained [all-workpiece individual-pose check](selection/first100_workpiece_check.csv) shows, among the 37 untuned parts, 14 with strict rank reversals, 17 with tie changes only, five with no matched-pair order changes and one noncomparable part. This is separate from the fixed Qk1a group-order comparison.

[Selection and known limitations](selection/README.md) · [Previous immutable snapshot](archive/README.md) · [Fresh execution record](confirmation_execution.json)

**39 workpieces × 100 moving-belt drops = 3,900 new primary trials.** All workpieces use the same 55% longitudinal impulse strength throughout transport. The benchmark catalogues remain available on [main](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/tree/37258791c28013ef76321456770de902edf7ae43). This branch publishes the separate impulse dataset directly at its root.

Across all 3,900 trials, **3564 settled**. Every recorded status remains in the raw data. Incidence uses all 100 trials per workpiece; additional stability assessments were not performed. Display pose IDs start at 0 and are ranked independently by observed incidence within each workpiece. Fixed historical comparison IDs are retained separately.

The wider check does not preserve all previous settled outcomes. Qk1a settles 65/100 versus 99/100 in its paired baseline; Kf1i settles 6/100 versus 0/100. Kk1a (51/100) and Kl1i (94/100) reproduce the preceding 55% sweep. This is an experimental result set, not an established replacement setting for every workpiece.

[Visual pose browser](index.html) · [Summary CSV](summary.csv) · [Baseline comparison findings](provenance/findings.md) · [Independent verification](provenance/independent_verification.json)

| Workpiece | Trials | Settled | Individual observed poses | Raw trials |
| --- | ---: | ---: | ---: | --- |
| [Df1a](Df1a/README.md) | 100 | 100 | 5 | [JSONL](Df1a/raw/trials.jsonl.gz) |
| [Df2i](Df2i/README.md) | 100 | 100 | 6 | [JSONL](Df2i/raw/trials.jsonl.gz) |
| [Df4a](Df4a/README.md) | 100 | 99 | 12 | [JSONL](Df4a/raw/trials.jsonl.gz) |
| [Dk1i](Dk1i/README.md) | 100 | 100 | 8 | [JSONL](Dk1i/raw/trials.jsonl.gz) |
| [Dk2a](Dk2a/README.md) | 100 | 94 | 12 | [JSONL](Dk2a/raw/trials.jsonl.gz) |
| [Dk4i](Dk4i/README.md) | 100 | 98 | 23 | [JSONL](Dk4i/raw/trials.jsonl.gz) |
| [Dl1a](Dl1a/README.md) | 100 | 99 | 7 | [JSONL](Dl1a/raw/trials.jsonl.gz) |
| [Dl2i](Dl2i/README.md) | 100 | 100 | 7 | [JSONL](Dl2i/raw/trials.jsonl.gz) |
| [Dl4a](Dl4a/README.md) | 100 | 99 | 10 | [JSONL](Dl4a/raw/trials.jsonl.gz) |
| [Kf1i](Kf1i/README.md) | 100 | 6 | 2 | [JSONL](Kf1i/raw/trials.jsonl.gz) |
| [Kf2a](Kf2a/README.md) | 100 | 78 | 31 | [JSONL](Kf2a/raw/trials.jsonl.gz) |
| [Kf4i](Kf4i/README.md) | 100 | 52 | 23 | [JSONL](Kf4i/raw/trials.jsonl.gz) |
| [Kk1a](Kk1a/README.md) | 100 | 51 | 3 | [JSONL](Kk1a/raw/trials.jsonl.gz) |
| [Kk2i](Kk2i/README.md) | 100 | 72 | 24 | [JSONL](Kk2i/raw/trials.jsonl.gz) |
| [Kk4a](Kk4a/README.md) | 100 | 79 | 65 | [JSONL](Kk4a/raw/trials.jsonl.gz) |
| [Kl1i](Kl1i/README.md) | 100 | 94 | 3 | [JSONL](Kl1i/raw/trials.jsonl.gz) |
| [Kl2a](Kl2a/README.md) | 100 | 99 | 20 | [JSONL](Kl2a/raw/trials.jsonl.gz) |
| [Kl4i](Kl4i/README.md) | 100 | 94 | 15 | [JSONL](Kl4i/raw/trials.jsonl.gz) |
| [Qf1i](Qf1i/README.md) | 100 | 100 | 4 | [JSONL](Qf1i/raw/trials.jsonl.gz) |
| [Qf2a](Qf2a/README.md) | 100 | 100 | 10 | [JSONL](Qf2a/raw/trials.jsonl.gz) |
| [Qf4i](Qf4i/README.md) | 100 | 100 | 16 | [JSONL](Qf4i/raw/trials.jsonl.gz) |
| [Qk1a](Qk1a/README.md) | 100 | 65 | 11 | [JSONL](Qk1a/raw/trials.jsonl.gz) |
| [Qk2i](Qk2i/README.md) | 100 | 99 | 15 | [JSONL](Qk2i/raw/trials.jsonl.gz) |
| [Qk4a](Qk4a/README.md) | 100 | 100 | 21 | [JSONL](Qk4a/raw/trials.jsonl.gz) |
| [Ql1i](Ql1i/README.md) | 100 | 100 | 5 | [JSONL](Ql1i/raw/trials.jsonl.gz) |
| [Ql2a](Ql2a/README.md) | 100 | 99 | 8 | [JSONL](Ql2a/raw/trials.jsonl.gz) |
| [Ql4i](Ql4i/README.md) | 100 | 100 | 11 | [JSONL](Ql4i/raw/trials.jsonl.gz) |
| [Rf1a](Rf1a/README.md) | 100 | 100 | 16 | [JSONL](Rf1a/raw/trials.jsonl.gz) |
| [Rf2i](Rf2i/README.md) | 100 | 100 | 10 | [JSONL](Rf2i/raw/trials.jsonl.gz) |
| [Rf3a](Rf3a/README.md) | 100 | 100 | 8 | [JSONL](Rf3a/raw/trials.jsonl.gz) |
| [Rf4i](Rf4i/README.md) | 100 | 100 | 16 | [JSONL](Rf4i/raw/trials.jsonl.gz) |
| [Rk1a](Rk1a/README.md) | 100 | 97 | 22 | [JSONL](Rk1a/raw/trials.jsonl.gz) |
| [Rk2i](Rk2i/README.md) | 100 | 100 | 12 | [JSONL](Rk2i/raw/trials.jsonl.gz) |
| [Rk3a](Rk3a/README.md) | 100 | 96 | 15 | [JSONL](Rk3a/raw/trials.jsonl.gz) |
| [Rk4i](Rk4i/README.md) | 100 | 100 | 19 | [JSONL](Rk4i/raw/trials.jsonl.gz) |
| [Rl1a](Rl1a/README.md) | 100 | 95 | 5 | [JSONL](Rl1a/raw/trials.jsonl.gz) |
| [Rl2i](Rl2i/README.md) | 100 | 99 | 9 | [JSONL](Rl2i/raw/trials.jsonl.gz) |
| [Rl3a](Rl3a/README.md) | 100 | 100 | 9 | [JSONL](Rl3a/raw/trials.jsonl.gz) |
| [Rl4i](Rl4i/README.md) | 100 | 100 | 9 | [JSONL](Rl4i/raw/trials.jsonl.gz) |

## Common settings

| Parameter | Value |
| --- | --- |
| Belt condition | Moving, 100 ±3 mm/s |
| Observation distance | 500 mm |
| Trial seeds / workers | Seed 42, 100 unique paired trial seeds / four workers |
| Impulse model | Native `weight_impulse`, longitudinal +X |
| Impulse strength | 26.9775 mm/s equivalent, 55% of 49.05 mm/s |
| Impulse active window | Entire transport (`roughness_active_duration_s = 0`) |
| Mean impulse interval | 0.2 s, exponential waiting times |
| Contact choice | Uniform native sampling of loaded belt/wall contacts |
| Belt / wall friction | 0.10 / 0.05 |
| Contact damping ratio | 0.19 |
| Contact time constant / timestep | 0.005 s / 0.001 s |
| Friction cone | Elliptic |
| Torsional / rolling friction | 5 mm / 0.1 mm |
| Release height / lateral offset | 100 mm / 0 mm; no spread |
| Chute angles | α = 45°, β = 0° |
| Density assumption | 1.15 g/cm³ |
| Primary outcome | Virtual exit while belt runs |
| Grouping / additional stability assessment / exit braking | Disabled |

These impulses are active, uncalibrated external contact kicks. The strength was selected from the preceding Kk1a/Kl1i sweep and remains a hypothesis being checked on the wider set. A lower total settlement rate can result from continued rotation within a familiar orientation class; it does not automatically imply a flip into another pose. This dataset does not prove that the chosen model reproduces physical feeding for every component.

Baseline comparisons use **12 paired 100-drop series** where compatible saved runs exist and **27 historical 10,000-drop descriptive baselines** for the remaining workpieces. Those historical series are not paired to the 100 new trials, and their software revisions differ. Sample sizes, recorded settings and reference hashes are preserved rather than treating the two comparison types as interchangeable. See the [comparison findings](provenance/findings.md) and [reference inventory](provenance/reference_inventory.json).

[Simulator source](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim). The exact revision, recorded input parameters, geometry hashes and raw-data signatures are retained per workpiece. This is an **output-only publication**: no STL input models, collision caches, simulator source code or executable launchers are included. Native configurations retain their original paths as evidence and are not standalone portable rerun configurations. The actual used model is identified by its checksum; existing repository models can differ, including the updated Df1a input. [Complete output-file checksums](files.sha256.json).
