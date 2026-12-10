# Rk1a: ImpulseTest

This page is the **fresh confirmation execution** of the selected 55% profile. The same 100 seed-42 trials were rerun; this checks repeatability and is not an independent holdout. [Previous immutable result snapshot](../archive/README.md) · [Selection and known limitations](../selection/README.md).

[All 39 workpieces](../README.md)

**97 of 100 moving-belt drops settled.** Each percentage uses all 100 recorded trials. These are individual observed pose classes. Pose 0 has the highest observed incidence; ties use deterministic source IDs.

| Pose | 3D orientation | Count | Incidence | 95% Wilson interval | Source observation |
| --- | --- | ---: | ---: | ---: | --- |
| Pose 0 | ![Pose 0](images/P000_Rk1a_0004.png) | 12 | 12% | 7.00–19.81% | `Rk1a_0004` |
| Pose 1 | ![Pose 1](images/P001_Rk1a_0006.png) | 11 | 11% | 6.25–18.63% | `Rk1a_0006` |
| Pose 2 | ![Pose 2](images/P002_Rk1a_0005.png) | 10 | 10% | 5.52–17.44% | `Rk1a_0005` |
| Pose 3 | ![Pose 3](images/P003_Rk1a_0007.png) | 8 | 8% | 4.11–15.00% | `Rk1a_0007` |
| Pose 4 | ![Pose 4](images/P004_Rk1a_0018.png) | 8 | 8% | 4.11–15.00% | `Rk1a_0018` |
| Pose 5 | ![Pose 5](images/P005_Rk1a_0015.png) | 6 | 6% | 2.78–12.48% | `Rk1a_0015` |
| Pose 6 | ![Pose 6](images/P006_Rk1a_0001.png) | 5 | 5% | 2.15–11.18% | `Rk1a_0001` |
| Pose 7 | ![Pose 7](images/P007_Rk1a_0019.png) | 5 | 5% | 2.15–11.18% | `Rk1a_0019` |
| Pose 8 | ![Pose 8](images/P008_Rk1a_0008.png) | 4 | 4% | 1.57–9.84% | `Rk1a_0008` |
| Pose 9 | ![Pose 9](images/P009_Rk1a_0014.png) | 4 | 4% | 1.57–9.84% | `Rk1a_0014` |
| Pose 10 | ![Pose 10](images/P010_Rk1a_0021.png) | 4 | 4% | 1.57–9.84% | `Rk1a_0021` |
| Pose 11 | ![Pose 11](images/P011_Rk1a_0002.png) | 3 | 3% | 1.03–8.45% | `Rk1a_0002` |
| Pose 12 | ![Pose 12](images/P012_Rk1a_0010.png) | 3 | 3% | 1.03–8.45% | `Rk1a_0010` |
| Pose 13 | ![Pose 13](images/P013_Rk1a_0013.png) | 3 | 3% | 1.03–8.45% | `Rk1a_0013` |
| Pose 14 | ![Pose 14](images/P014_Rk1a_0020.png) | 3 | 3% | 1.03–8.45% | `Rk1a_0020` |
| Pose 15 | ![Pose 15](images/P015_Rk1a_0012.png) | 2 | 2% | 0.55–7.00% | `Rk1a_0012` |
| Pose 16 | ![Pose 16](images/P016_Rk1a_0003.png) | 1 | 1% | 0.18–5.45% | `Rk1a_0003` |
| Pose 17 | ![Pose 17](images/P017_Rk1a_0009.png) | 1 | 1% | 0.18–5.45% | `Rk1a_0009` |
| Pose 18 | ![Pose 18](images/P018_Rk1a_0011.png) | 1 | 1% | 0.18–5.45% | `Rk1a_0011` |
| Pose 19 | ![Pose 19](images/P019_Rk1a_0016.png) | 1 | 1% | 0.18–5.45% | `Rk1a_0016` |
| Pose 20 | ![Pose 20](images/P020_Rk1a_0017.png) | 1 | 1% | 0.18–5.45% | `Rk1a_0017` |
| Pose 21 | ![Pose 21](images/P021_Rk1a_0022.png) | 1 | 1% | 0.18–5.45% | `Rk1a_0022` |

Outcome counts: settled: 97, unsettled: 3.

## Settings and interpretation

Longitudinal contact impulses act throughout transport at **26.9775 mm/s equivalent free-body velocity change** (55% of 49.05 mm/s), with a 0.2 s mean interval. They act along chute +X at the native uniformly selected loaded belt/wall contacts. No normal or oblique hook is used. These are active uncalibrated external impulses.

Belt speed 100 ±3 mm/s; observation distance 500 mm; seed 42; four workers; release height 100 mm; belt/wall friction 0.10/0.05; damping ratio 0.19; elliptic friction cones. Additional stability assessments, drop grouping and the post-exit braking observation are disabled. The original 10,000-drop catalogues are preserved.

The symmetry descriptor is recorded in the native manifest. Saved settled quaternions are classified by the simulator’s symmetry-aware 5° complete-link recognition with first-observed anchors. Every source quaternion and trial membership is retained. Display IDs here are frequency-ranked individual observations, and may differ from the fixed reference IDs used in comparisons. The crosswalk preserves both namespaces. This postprocessing adds no drops.

[Pose JSON](poses.json) · [Pose YAML](poses.yaml) · [Frequencies](frequencies.csv) · [Measured source poses](source_poses.json) · [Trial memberships](trial_pose_memberships.csv) · [Fixed-reference crosswalk](pose_reference_crosswalk.csv)

[Baseline comparison metadata](baseline/README.md) · [Frozen reference poses](reference_poses.json)

[Original raw trials, JSONL](raw/trials.jsonl.gz) · [Original raw trials, CSV](raw/trials.csv.gz) · [Motion traces](raw/motion_traces.jsonl.gz) · [Native configuration](native_config.json) · [Native manifest](native_manifest.json) · [Native summary](native_summary.json) · [Run signature](native_run_signature.json)

## Provenance

This publication contains simulator outputs only. Input models, prepared collision caches, software source and executable launchers are not bundled. The native configuration retains its original paths as run provenance and is not a standalone portable rerun configuration. The actual source STL checksum, mass, centre of mass and inertia remain in the native manifest; a model elsewhere in the repository must not be assumed identical without checking that checksum.

[Simulator](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim) commit `58e4b5ee54b564be6450cc51d1443f7f0a409d56`. [File checksums](files.sha256.json).
