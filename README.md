# BiBaZu Stable Component Poses

This branch contains **420,000 moving-belt drops across 42 workpieces**. The three industrial parts follow their recorded industrial profile. [Industrial component results](#industrial-components) · [Archived industrial pose browser](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/86ef6980cc54d744d253bf69919d24dd94ea3796/IndustrialComponents/index.html)

The current moving-belt catalogue covers **39 workpieces with 10,000 drops each**. Of the **390,000 trials**, **357,208 settled** and **32,792 remained unsettled**. The catalogue contains **1,052 individual pose classes in 505 geometric groups**. The conveyor runs at **100 ±3 mm/s** with **55% longitudinal impulses throughout transport**.

[Workpieces](#workpieces) · [Simulator settings](#simulator-settings) · [Grouping](#catalogue-grouping) · [Run validation](timing/20261209_impulse_10000/batch_validation.json) · [Archive](#archive)

The 100-drop study established the settings for the new moving runs. Seed 42 reproduces the original first 100 trial inputs per workpiece and adds 9,900 more trials. [100-drop study](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/README.md) · [Impulse selection and comparisons](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/selection/README.md)

## Simulator settings

The [simulator repository](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim) provides the implementation and the portable [100-drop moving validation configuration](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim/blob/main/configs/impulse39-100.json). The full recorded configurations accompany every source run. This table describes the displayed moving and stationary series.

| Parameter | Current moving catalogue | Retained stationary catalogue |
| --- | --- | --- |
| Workpieces / trials per workpiece | 39 / 10,000 | 39 / 10,000 |
| Random seed / worker processes | 42 / 24 | 42 / 24 |
| Chute geometry | 45° transverse tilt, 0° longitudinal inclination, 500 mm configured length | Same |
| Initial orientation | Uniform random orientation in 3D | Same |
| Release height / spread | 100 mm / 0 mm | Same |
| Lateral release offset / spread | 0 mm / 0 mm | Same |
| Workpiece density | 1.15 g/cm³, uniform | Same |
| Belt operation | 100 ±3 mm/s, with 0.2 s between speed targets | 0 mm/s from release; variation disabled |
| Primary observation | Virtual exit while the belt runs | 10 s stationary observation |
| Final rest window | Existing 0.5 s moving settlement check: support, orientation and transverse motion | Existing final 0.5 s check, including position and filtered speed in all three axes |
| Separate post-exit braking observation | Disabled | Not applicable |
| Friction cone | Elliptic | Same |
| PE mesh belt sliding friction | 0.10 | Same |
| PTFE wall sliding friction | 0.05 | Same |
| Torsional / rolling friction parameters | 5 mm / 0.1 mm | Same |
| Contact time constant / damping ratio | 5 ms / 0.19 | Same |
| Integration time step | 1 ms | Same |
| Surface excitation | Native `weight_impulse`, longitudinal chute +X | Same impulse model |
| Impulse magnitude | 26.9775 mm/s equivalent free-body velocity change, 55% of 49.05 mm/s | 49.05 mm/s equivalent free-body velocity change |
| Excitation window | Entire transport (`roughness_active_duration_s = 0`) | First 1 s |
| Mean impulse interval | 0.2 s | Same |
| Contact selection | Existing loaded belt/wall contact selection | Same |
| Grouping during drops / extra stability trials | Disabled / disabled | Disabled / disabled |
| Catalogue pose recognition | Recorded symmetry, 5° tolerance, 1° ambiguity margin | Retained recorded recognition |
| Catalogue group classification | Current automatic geometry-derived rounded support families, with seated tipping-barrier fallback | Original recorded grouping retained |
| Seated tipping-barrier branch | 0.5 mm equivalent lift, 60° whole-group diameter, 0.1° path sampling | See each archived grouping record |
| Rounded support-family branch | Axis and significant geometric support features; axial clocking excluded; no energy-lift barrier claimed | See each archived grouping record |
| Pose / group numbering | P000 / G0 first, descending individual / combined incidence; deterministic source-ID ties | Existing condition-specific numbering |

The friction values represent effective prototype contact. The PE/plastic example in the [Habasit engineering guide, p. 94](https://rodavigo.net/catalogos/HABASIT/Bandas%20modulares%20HABASITLINK/HABASIT%2004%20Gu%C3%ADa%20Ingenier%C3%ADa%20HabasitLINK.pdf#page=94) is the retained reference for the nominal belt coefficient. The recorded configurations identify the exact settings used, rather than treating a tabulated material coefficient as a measured fit.

## Workpieces

Each linked workpiece page shows pose and group membership with 3D thumbnails. The pose/group columns below list individual classes followed by geometric groups. All percentages use every trial in the relevant series, including unsettled outcomes.

| Workpiece | Moving settled / 10,000 | Moving poses / groups | Stationary settled / 10,000 | Stationary poses / groups | Recorded results |
| --- | ---: | ---: | ---: | ---: | --- |
| [Df1a](Df1a/README.md) | 9,975 | 8 / 8 | 9,975 | 13 / 10 | [Moving 10k](Df1a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Df1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Df1a/simulations/20261107_10000/100mm_s/README.md) |
| [Df2i](Df2i/README.md) | 9,987 | 8 / 8 | 9,998 | 16 / 12 | [Moving 10k](Df2i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Df2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Df2i/simulations/20261110_10000/100mm_s/README.md) |
| [Df4a](Df4a/README.md) | 9,988 | 15 / 15 | 9,998 | 20 / 20 | [Moving 10k](Df4a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Df4a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Df4a/simulations/20261110_10000/100mm_s/README.md) |
| [Dk1i](Dk1i/README.md) | 9,979 | 8 / 6 | 10,000 | 32 / 21 | [Moving 10k](Dk1i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Dk1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Dk1i/simulations/20261107_10000/100mm_s/README.md) |
| [Dk2a](Dk2a/README.md) | 9,642 | 16 / 12 | 9,962 | 47 / 41 | [Moving 10k](Dk2a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Dk2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Dk2a/simulations/20261110_10000/100mm_s/README.md) |
| [Dk4i](Dk4i/README.md) | 9,965 | 24 / 18 | 9,995 | 53 / 39 | [Moving 10k](Dk4i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Dk4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Dk4i/simulations/20261110_10000/100mm_s/README.md) |
| [Dl1a](Dl1a/README.md) | 9,922 | 15 / 6 | 9,992 | 28 / 6 | [Moving 10k](Dl1a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Dl1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Dl1a/simulations/20261107_10000/100mm_s/README.md) |
| [Dl2i](Dl2i/README.md) | 9,948 | 12 / 9 | 10,000 | 13 / 9 | [Moving 10k](Dl2i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Dl2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Dl2i/simulations/20261110_10000/100mm_s/README.md) |
| [Dl4a](Dl4a/README.md) | 9,969 | 24 / 18 | 9,999 | 30 / 18 | [Moving 10k](Dl4a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Dl4a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Dl4a/simulations/20261110_10000/100mm_s/README.md) |
| [Kf1i](Kf1i/README.md) | 523 | 6 / 6 | 10,000 | 9 / 6 | [Moving 10k](Kf1i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Kf1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Kf1i/simulations/20261107_10000/100mm_s/README.md) |
| [Kf2a](Kf2a/README.md) | 7,269 | 65 / 9 | 9,936 | 120 / 49 | [Moving 10k](Kf2a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Kf2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kf2a/simulations/20261110_10000/100mm_s/README.md) |
| [Kf4i](Kf4i/README.md) | 5,714 | 90 / 6 | 8,982 | 209 / 19 | [Moving 10k](Kf4i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Kf4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kf4i/simulations/20261110_10000/100mm_s/README.md) |
| [Kk1a](Kk1a/README.md) | 4,953 | 5 / 5 | 9,676 | 15 / 14 | [Moving 10k](Kk1a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Kk1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Kk1a/simulations/20261107_10000/100mm_s/README.md) |
| [Kk2i](Kk2i/README.md) | 7,607 | 69 / 7 | 9,978 | 134 / 17 | [Moving 10k](Kk2i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Kk2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kk2i/simulations/20261110_10000/100mm_s/README.md) |
| [Kk4a](Kk4a/README.md) | 8,835 | 180 / 4 | 9,995 | 242 / 12 | [Moving 10k](Kk4a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Kk4a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kk4a/simulations/20261110_10000/100mm_s/README.md) |
| [Kl1i](Kl1i/README.md) | 9,466 | 5 / 5 | 9,997 | 7 / 6 | [Moving 10k](Kl1i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Kl1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Kl1i/simulations/20261107_10000/100mm_s/README.md) |
| [Kl2a](Kl2a/README.md) | 9,633 | 50 / 10 | 9,989 | 79 / 16 | [Moving 10k](Kl2a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Kl2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kl2a/simulations/20261110_10000/100mm_s/README.md) |
| [Kl4i](Kl4i/README.md) | 9,643 | 75 / 6 | 9,995 | 174 / 39 | [Moving 10k](Kl4i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Kl4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kl4i/simulations/20261110_10000/100mm_s/README.md) |
| [Qf1i](Qf1i/README.md) | 9,984 | 6 / 6 | 9,943 | 10 / 6 | [Moving 10k](Qf1i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Qf1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Qf1i/simulations/20261107_10000/100mm_s/README.md) |
| [Qf2a](Qf2a/README.md) | 9,988 | 13 / 13 | 9,971 | 29 / 22 | [Moving 10k](Qf2a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Qf2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Qf2a/simulations/20261110_10000/100mm_s/README.md) |
| [Qf4i](Qf4i/README.md) | 9,997 | 21 / 21 | 9,994 | 29 / 29 | [Moving 10k](Qf4i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Qf4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Qf4i/simulations/20261110_10000/100mm_s/README.md) |
| [Qk1a](Qk1a/README.md) | 6,394 | 17 / 7 | 9,899 | 75 / 41 | [Moving 10k](Qk1a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Qk1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Qk1a/simulations/20261107_10000/100mm_s/README.md) |
| [Qk2i](Qk2i/README.md) | 9,790 | 19 / 19 | 9,977 | 46 / 34 | [Moving 10k](Qk2i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Qk2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Qk2i/simulations/20261110_10000/100mm_s/README.md) |
| [Qk4a](Qk4a/README.md) | 9,911 | 27 / 27 | 9,984 | 46 / 40 | [Moving 10k](Qk4a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Qk4a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Qk4a/simulations/20261110_10000/100mm_s/README.md) |
| [Ql1i](Ql1i/README.md) | 9,982 | 6 / 6 | 9,995 | 7 / 6 | [Moving 10k](Ql1i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Ql1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Ql1i/simulations/20261107_10000/100mm_s/README.md) |
| [Ql2a](Ql2a/README.md) | 9,946 | 14 / 14 | 9,997 | 22 / 18 | [Moving 10k](Ql2a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Ql2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Ql2a/simulations/20261110_10000/100mm_s/README.md) |
| [Ql4i](Ql4i/README.md) | 9,970 | 24 / 24 | 9,997 | 40 / 26 | [Moving 10k](Ql4i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Ql4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Ql4i/simulations/20261110_10000/100mm_s/README.md) |
| [Rf1a](Rf1a/README.md) | 9,960 | 20 / 17 | 9,988 | 33 / 27 | [Moving 10k](Rf1a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rf1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Rf1a/simulations/20261107_10000/100mm_s/README.md) |
| [Rf2i](Rf2i/README.md) | 9,955 | 14 / 14 | 9,989 | 26 / 17 | [Moving 10k](Rf2i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rf2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rf2i/simulations/20261110_10000/100mm_s/README.md) |
| [Rf3a](Rf3a/README.md) | 9,980 | 16 / 14 | 9,993 | 17 / 15 | [Moving 10k](Rf3a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rf3a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rf3a/simulations/20261110_10000/100mm_s/README.md) |
| [Rf4i](Rf4i/README.md) | 9,994 | 19 / 19 | 9,995 | 26 / 25 | [Moving 10k](Rf4i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rf4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rf4i/simulations/20261110_10000/100mm_s/README.md) |
| [Rk1a](Rk1a/README.md) | 9,634 | 39 / 31 | 9,970 | 107 / 89 | [Moving 10k](Rk1a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rk1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Rk1a/simulations/20261107_10000/100mm_s/README.md) |
| [Rk2i](Rk2i/README.md) | 9,902 | 12 / 12 | 9,985 | 24 / 18 | [Moving 10k](Rk2i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rk2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rk2i/simulations/20261110_10000/100mm_s/README.md) |
| [Rk3a](Rk3a/README.md) | 9,650 | 21 / 17 | 9,975 | 48 / 29 | [Moving 10k](Rk3a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rk3a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rk3a/simulations/20261110_10000/100mm_s/README.md) |
| [Rk4i](Rk4i/README.md) | 9,946 | 24 / 24 | 9,965 | 63 / 43 | [Moving 10k](Rk4i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rk4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rk4i/simulations/20261110_10000/100mm_s/README.md) |
| [Rl1a](Rl1a/README.md) | 9,316 | 15 / 15 | 9,994 | 46 / 39 | [Moving 10k](Rl1a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rl1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Rl1a/simulations/20261107_10000/100mm_s/README.md) |
| [Rl2i](Rl2i/README.md) | 9,984 | 12 / 12 | 9,995 | 27 / 12 | [Moving 10k](Rl2i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rl2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rl2i/simulations/20261110_10000/100mm_s/README.md) |
| [Rl3a](Rl3a/README.md) | 9,924 | 16 / 14 | 9,997 | 30 / 15 | [Moving 10k](Rl3a/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rl3a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rl3a/simulations/20261110_10000/100mm_s/README.md) |
| [Rl4i](Rl4i/README.md) | 9,983 | 22 / 21 | 9,999 | 29 / 24 | [Moving 10k](Rl4i/simulations/20261209_impulse_10000/100mm_s/README.md) · [Static 10k](Rl4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rl4i/simulations/20261110_10000/100mm_s/README.md) |

[Machine-readable active catalogue index](main_catalogue_index.json).

**Df1a model versions:** the active moving list uses the updated [STL](Df1a/Df1a.stl). Its retained static and old moving results use the [archived benchmark STL](models/benchmark_10000/Df1a.stl). The legacy STEP and pose registry remain historical inputs and are identified on the workpiece page.

## Industrial components

| Component | Drops | Settled | Geometric groups | Source orientations |
| --- | ---: | ---: | ---: | ---: |
| [Connector](Connector/README.md) | 10,000 | 8,900 | 5 | 126 |
| [MetalBracket](MetalBracket/README.md) | 10,000 | 9,989 | 12 | 12 |
| [WagoConnector](WagoConnector/README.md) | 10,000 | 10,000 | 21 | 21 |

The industrial series applies 49.05 mm/s equivalent impulses during the first second. The belt runs at 100 ±3 mm/s. [Archived industrial catalogue overview](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/86ef6980cc54d744d253bf69919d24dd94ea3796/IndustrialComponents/README.md)

## Catalogue grouping

The current moving catalogues use **one geometry-derived rounded support-family rule** for all 11 rounded workpieces, including Connector. Shaft directions have a 10° complete-link tolerance; ordered wall/belt support features use 5°. Geometrically distinct broad flats and end faces remain separate. Axial clocking, including the direction of an internal mass offset, does not split a coarse support family. All individual orientations, measured quaternions, trial memberships and outcome counts remain available. This classification does not claim exact rotational symmetry or an energy barrier. Non-round workpieces retain their existing seated tipping-barrier grouping. The retained stationary and historical moving catalogues keep their original assignments. No new drops or disturbance assessments were run for this regrouping. [Shared rule and historical replay](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim/blob/e572835fffac9d88d171aa83f5a6b3e5bf7cd1c4/src/dashas_drop_sim/rounded_grouping.py).

Individual pose IDs rank individual incidence, and group IDs rank summed member incidence. Neither ranking is a disturbance-retention or physical stability score. Low-incidence classes remain visible. Geometric groups use the 10,000-drop outcomes. The stationary catalogues retain their original group assignments.

## Software, hardware and timings

Simulator revision [`01de1c6`](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim/commit/01de1c6b63fc62aba4897d75af6a07da26d5af8e) ran the moving series. The cumulative measured simulation and validation time before compression was **18.28 hours**. [Per-workpiece timings and checks](timing/20261209_impulse_10000/batch_validation.json).

The archived 10,000-drop benchmark used a **Beckhoff C6043**, **Intel Core i9-13900E**, **32 GB RAM**, and **Windows 11 IoT Enterprise LTSC 24H2**, with Python 3.12.13 and 24 recorded logical CPUs. Its original 12-workpiece batch comprises 240,000 trials and measured **12 h 46 min 42 s** of simulation-call wall time; the 27-workpiece extension comprises 540,000 trials and measured **42 h 30 min 01 s**. The combined archived benchmark is 780,000 trials and **55 h 16 min 43 s**. These archived call timings include geometry/symmetry preparation, worker startup, physics and result writing, with separate moving-run braking observations; validation, compression and publication are excluded. [Original timing records](timing/20261107_10000/run_timings.md) · [Extension timing records](timing/20261110_10000/status.json).

## Run files

The moving run folders contain settings, checksums, validation and compressed native CSV and JSONL trials. Each catalogue records pose and group incidences, observed orientations, trial memberships, geometric grouping evidence and previews. Incidence uses all 10,000 trials per workpiece.

## Archive

[Previous main catalogue snapshot](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/tree/b045887db591ff969b182d4a4ab1e9e14f11ab30) · [Previous ImpulseTest output snapshot](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/archive/README.md) · [Earlier runs and superseded catalogues](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/tree/e121b95f71fb07bf8fad76ed4091d9c3b5e1b3b1).

[100-drop catalogue snapshot](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/tree/37258791c28013ef76321456770de902edf7ae43) · [100-drop runs](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/README.md)
