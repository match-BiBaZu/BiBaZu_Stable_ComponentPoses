# BiBaZu Stable Component Poses

The current moving-belt catalogue covers **39 workpieces with 100 drops each**: **3,900 trials, 3,564 settled outcomes and 336 unsettled outcomes**. It contains **527 individual pose classes in 425 geometric groups**. The selected setting uses **55% longitudinal impulses throughout transport** with the conveyor running at **100 ±3 mm/s**.

The stationary pages retain their published **10,000 stopped-from-release trials per workpiece**. The previous 10,000-drop moving catalogues and all original run archives remain available. Moving and stationary percentages therefore have different sample sizes and excitation settings.

[Workpiece index](#workpieces) · [Simulator settings](#simulator-settings) · [Grouping method](#catalogue-grouping) · [Illustrated old/new comparison](comparisons/impulse_100_20261208/README.md) · [Complete moving results](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/README.md) · [Archive](#archive)

This selected setting reduces the rounded-part target incidences but changes some other pose frequencies and settlement rates. The [recorded selection and comparisons](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/selection/README.md) retain those differences. The confirmation uses the same seed cohort as the earlier 55% run and reproduces its outcomes; it is a repeatability check rather than an independent holdout sample.

## Simulator settings

The [simulator repository](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim) provides the implementation and the portable [100-drop moving validation configuration](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim/blob/main/configs/impulse39-100.json). The full recorded configurations accompany every source run. This table describes the displayed moving and stationary series.

| Parameter | Current moving catalogue | Retained stationary catalogue |
| --- | --- | --- |
| Workpieces / trials per workpiece | 39 / 100 | 39 / 10,000 |
| Random seed / worker processes | 42 / 4 | 42 / 24 |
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

| Workpiece | Moving settled / 100 | Moving poses / groups | Stationary settled / 10,000 | Stationary poses / groups | Recorded results |
| --- | ---: | ---: | ---: | ---: | --- |
| [Df1a](Df1a/README.md) | 100 | 5 / 5 | 9,975 | 13 / 10 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Df1a/README.md) · [Static 10k](Df1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Df1a/simulations/20261107_10000/100mm_s/README.md) |
| [Df2i](Df2i/README.md) | 100 | 6 / 6 | 9,998 | 16 / 12 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Df2i/README.md) · [Static 10k](Df2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Df2i/simulations/20261110_10000/100mm_s/README.md) |
| [Df4a](Df4a/README.md) | 99 | 12 / 12 | 9,998 | 20 / 20 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Df4a/README.md) · [Static 10k](Df4a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Df4a/simulations/20261110_10000/100mm_s/README.md) |
| [Dk1i](Dk1i/README.md) | 100 | 8 / 6 | 10,000 | 32 / 21 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Dk1i/README.md) · [Static 10k](Dk1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Dk1i/simulations/20261107_10000/100mm_s/README.md) |
| [Dk2a](Dk2a/README.md) | 94 | 12 / 10 | 9,962 | 47 / 41 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Dk2a/README.md) · [Static 10k](Dk2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Dk2a/simulations/20261110_10000/100mm_s/README.md) |
| [Dk4i](Dk4i/README.md) | 98 | 23 / 17 | 9,995 | 53 / 39 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Dk4i/README.md) · [Static 10k](Dk4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Dk4i/simulations/20261110_10000/100mm_s/README.md) |
| [Dl1a](Dl1a/README.md) | 99 | 7 / 5 | 9,992 | 28 / 6 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Dl1a/README.md) · [Static 10k](Dl1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Dl1a/simulations/20261107_10000/100mm_s/README.md) |
| [Dl2i](Dl2i/README.md) | 100 | 7 / 4 | 10,000 | 13 / 9 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Dl2i/README.md) · [Static 10k](Dl2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Dl2i/simulations/20261110_10000/100mm_s/README.md) |
| [Dl4a](Dl4a/README.md) | 99 | 10 / 8 | 9,999 | 30 / 18 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Dl4a/README.md) · [Static 10k](Dl4a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Dl4a/simulations/20261110_10000/100mm_s/README.md) |
| [Kf1i](Kf1i/README.md) | 6 | 2 / 2 | 10,000 | 9 / 6 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Kf1i/README.md) · [Static 10k](Kf1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Kf1i/simulations/20261107_10000/100mm_s/README.md) |
| [Kf2a](Kf2a/README.md) | 78 | 31 / 23 | 9,936 | 120 / 49 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Kf2a/README.md) · [Static 10k](Kf2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kf2a/simulations/20261110_10000/100mm_s/README.md) |
| [Kf4i](Kf4i/README.md) | 52 | 23 / 17 | 8,982 | 209 / 19 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Kf4i/README.md) · [Static 10k](Kf4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kf4i/simulations/20261110_10000/100mm_s/README.md) |
| [Kk1a](Kk1a/README.md) | 51 | 3 / 3 | 9,676 | 15 / 14 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Kk1a/README.md) · [Static 10k](Kk1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Kk1a/simulations/20261107_10000/100mm_s/README.md) |
| [Kk2i](Kk2i/README.md) | 72 | 24 / 24 | 9,978 | 134 / 17 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Kk2i/README.md) · [Static 10k](Kk2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kk2i/simulations/20261110_10000/100mm_s/README.md) |
| [Kk4a](Kk4a/README.md) | 79 | 65 / 4 | 9,995 | 242 / 12 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Kk4a/README.md) · [Static 10k](Kk4a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kk4a/simulations/20261110_10000/100mm_s/README.md) |
| [Kl1i](Kl1i/README.md) | 94 | 3 / 3 | 9,997 | 7 / 6 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Kl1i/README.md) · [Static 10k](Kl1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Kl1i/simulations/20261107_10000/100mm_s/README.md) |
| [Kl2a](Kl2a/README.md) | 99 | 20 / 20 | 9,989 | 79 / 16 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Kl2a/README.md) · [Static 10k](Kl2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kl2a/simulations/20261110_10000/100mm_s/README.md) |
| [Kl4i](Kl4i/README.md) | 94 | 15 / 15 | 9,995 | 174 / 39 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Kl4i/README.md) · [Static 10k](Kl4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Kl4i/simulations/20261110_10000/100mm_s/README.md) |
| [Qf1i](Qf1i/README.md) | 100 | 4 / 4 | 9,943 | 10 / 6 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Qf1i/README.md) · [Static 10k](Qf1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Qf1i/simulations/20261107_10000/100mm_s/README.md) |
| [Qf2a](Qf2a/README.md) | 100 | 10 / 10 | 9,971 | 29 / 22 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Qf2a/README.md) · [Static 10k](Qf2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Qf2a/simulations/20261110_10000/100mm_s/README.md) |
| [Qf4i](Qf4i/README.md) | 100 | 16 / 16 | 9,994 | 29 / 29 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Qf4i/README.md) · [Static 10k](Qf4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Qf4i/simulations/20261110_10000/100mm_s/README.md) |
| [Qk1a](Qk1a/README.md) | 65 | 11 / 6 | 9,899 | 75 / 41 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Qk1a/README.md) · [Static 10k](Qk1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Qk1a/simulations/20261107_10000/100mm_s/README.md) |
| [Qk2i](Qk2i/README.md) | 99 | 15 / 15 | 9,977 | 46 / 34 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Qk2i/README.md) · [Static 10k](Qk2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Qk2i/simulations/20261110_10000/100mm_s/README.md) |
| [Qk4a](Qk4a/README.md) | 100 | 21 / 21 | 9,984 | 46 / 40 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Qk4a/README.md) · [Static 10k](Qk4a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Qk4a/simulations/20261110_10000/100mm_s/README.md) |
| [Ql1i](Ql1i/README.md) | 100 | 5 / 5 | 9,995 | 7 / 6 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Ql1i/README.md) · [Static 10k](Ql1i/simulations/20261107_10000/static/README.md) · [Old moving 10k](Ql1i/simulations/20261107_10000/100mm_s/README.md) |
| [Ql2a](Ql2a/README.md) | 99 | 8 / 8 | 9,997 | 22 / 18 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Ql2a/README.md) · [Static 10k](Ql2a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Ql2a/simulations/20261110_10000/100mm_s/README.md) |
| [Ql4i](Ql4i/README.md) | 100 | 11 / 11 | 9,997 | 40 / 26 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Ql4i/README.md) · [Static 10k](Ql4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Ql4i/simulations/20261110_10000/100mm_s/README.md) |
| [Rf1a](Rf1a/README.md) | 100 | 16 / 14 | 9,988 | 33 / 27 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rf1a/README.md) · [Static 10k](Rf1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Rf1a/simulations/20261107_10000/100mm_s/README.md) |
| [Rf2i](Rf2i/README.md) | 100 | 10 / 10 | 9,989 | 26 / 17 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rf2i/README.md) · [Static 10k](Rf2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rf2i/simulations/20261110_10000/100mm_s/README.md) |
| [Rf3a](Rf3a/README.md) | 100 | 8 / 8 | 9,993 | 17 / 15 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rf3a/README.md) · [Static 10k](Rf3a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rf3a/simulations/20261110_10000/100mm_s/README.md) |
| [Rf4i](Rf4i/README.md) | 100 | 16 / 16 | 9,995 | 26 / 25 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rf4i/README.md) · [Static 10k](Rf4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rf4i/simulations/20261110_10000/100mm_s/README.md) |
| [Rk1a](Rk1a/README.md) | 97 | 22 / 22 | 9,970 | 107 / 89 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rk1a/README.md) · [Static 10k](Rk1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Rk1a/simulations/20261107_10000/100mm_s/README.md) |
| [Rk2i](Rk2i/README.md) | 100 | 12 / 12 | 9,985 | 24 / 18 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rk2i/README.md) · [Static 10k](Rk2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rk2i/simulations/20261110_10000/100mm_s/README.md) |
| [Rk3a](Rk3a/README.md) | 96 | 15 / 12 | 9,975 | 48 / 29 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rk3a/README.md) · [Static 10k](Rk3a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rk3a/simulations/20261110_10000/100mm_s/README.md) |
| [Rk4i](Rk4i/README.md) | 100 | 19 / 19 | 9,965 | 63 / 43 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rk4i/README.md) · [Static 10k](Rk4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rk4i/simulations/20261110_10000/100mm_s/README.md) |
| [Rl1a](Rl1a/README.md) | 95 | 5 / 5 | 9,994 | 46 / 39 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rl1a/README.md) · [Static 10k](Rl1a/simulations/20261107_10000/static/README.md) · [Old moving 10k](Rl1a/simulations/20261107_10000/100mm_s/README.md) |
| [Rl2i](Rl2i/README.md) | 99 | 9 / 9 | 9,995 | 27 / 12 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rl2i/README.md) · [Static 10k](Rl2i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rl2i/simulations/20261110_10000/100mm_s/README.md) |
| [Rl3a](Rl3a/README.md) | 100 | 9 / 9 | 9,997 | 30 / 15 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rl3a/README.md) · [Static 10k](Rl3a/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rl3a/simulations/20261110_10000/100mm_s/README.md) |
| [Rl4i](Rl4i/README.md) | 100 | 9 / 9 | 9,999 | 29 / 24 | [Moving 100](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/Rl4i/README.md) · [Static 10k](Rl4i/simulations/20261110_10000/static/README.md) · [Old moving 10k](Rl4i/simulations/20261110_10000/100mm_s/README.md) |

[Machine-readable active catalogue index](main_catalogue_index.json).

**Df1a model versions:** the active moving list uses the updated [STL](Df1a/Df1a.stl). Its retained static and old moving results use the [archived benchmark STL](models/benchmark_10000/Df1a.stl). The legacy STEP and pose registry remain historical inputs and are identified on the workpiece page.

## Catalogue grouping

The simulator classifies saved individual orientations before the catalogue is displayed. Every source pose, measured quaternion, trial membership and outcome count is retained. The current automatic procedure identifies rounded geometry from its main geometric features and uses axis/support-family equivalence without treating axial clocking as a different support pose. Other geometry uses directed seated tipping-barrier absorption with the recorded 0.5 mm / 60° / 0.1° settings. Each new catalogue stores the actual model name and its grouping evidence; the energy barrier is not asserted for the rounded support-family branch.

Individual pose IDs rank individual incidence, and group IDs rank summed member incidence. Neither ranking is a disturbance-retention or physical stability score. Low-incidence classes remain visible. Groups were calculated from the saved 100-drop results, with no new drop or disturbance trials for this publication. The stationary catalogues retain their original group assignments.

## Software, hardware and timings

The moving source runs used simulator revision [`58e4b5e`](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim/commit/58e4b5ee54b564be6450cc51d1443f7f0a409d56), MuJoCo 3.14.0, CoACD 1.0.14, NumPy 2.5.3, SciPy 1.18.1, trimesh 5.1.0 and `bibazu-chute-pose` 0.1.0. The local 39-part confirmation recorded **13 min 06 s** from batch start to completion with four workers; its per-run timers sum to **12 min 52 s**. The [execution record](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/provenance/run_index.json) preserves the timestamps and per-workpiece timings. The latter exclude outer reference preparation and diagnostic comparisons.

The archived 10,000-drop benchmark used a **Beckhoff C6043**, **Intel Core i9-13900E**, **32 GB RAM**, and **Windows 11 IoT Enterprise LTSC 24H2**, with Python 3.12.13 and 24 recorded logical CPUs. Its original 12-workpiece batch comprises 240,000 trials and measured **12 h 46 min 42 s** of simulation-call wall time; the 27-workpiece extension comprises 540,000 trials and measured **42 h 30 min 01 s**. The combined archived benchmark is 780,000 trials and **55 h 16 min 43 s**. These archived call timings include geometry/symmetry preparation, worker startup, physics and result writing, with separate moving-run braking observations; validation, compression and publication are excluded. [Original timing records](timing/20261107_10000/run_timings.md) · [Extension timing records](timing/20261110_10000/status.json).

## Run files

The current moving result folders contain the native configuration, manifest, summary, original CSV/JSONL trials, impulse histories and motion traces. The active catalogue adds complete source-pose records, frequency numbering, group memberships, grouping evidence, PNG previews and SHA256 checksums. The [verification record](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/provenance/verification.json) reconciles all 3,900 trials. Source outcomes and archived configuration bytes have not been rewritten for this catalogue update.

Historical condition folders retain their lossless `simulation_results.tar.xz`, configuration, manifest, execution/validation records and checksums. The archives preserve raw trial records, orientations, roughness events and post-braking observations where recorded. Extract them with `python -m tarfile -e simulation_results.tar.xz extracted`.

## Archive

[Previous main catalogue snapshot](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/tree/b045887db591ff969b182d4a4ab1e9e14f11ab30) · [Previous ImpulseTest output snapshot](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/blob/09b8ba302330c297faa02d8be8b73246a5328377/archive/README.md) · [Earlier runs and superseded catalogues](https://github.com/match-BiBaZu/BiBaZu_Stable_ComponentPoses/tree/e121b95f71fb07bf8fad76ed4091d9c3b5e1b3b1).
