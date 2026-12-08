# Qk4a: ImpulseTest

This page is the **fresh confirmation execution** of the selected 55% profile. The same 100 seed-42 trials were rerun; this checks repeatability and is not an independent holdout. [Previous immutable result snapshot](../archive/README.md) · [Selection and known limitations](../selection/README.md).

[All 39 workpieces](../README.md)

**100 of 100 moving-belt drops settled.** Each percentage uses all 100 recorded trials. These are individual observed pose classes. Pose 0 has the highest observed incidence; ties use deterministic source IDs.

| Pose | 3D orientation | Count | Incidence | 95% Wilson interval | Source observation |
| --- | --- | ---: | ---: | ---: | --- |
| Pose 0 | ![Pose 0](images/P000_Qk4a_0005.png) | 9 | 9% | 4.81–16.23% | `Qk4a_0005` |
| Pose 1 | ![Pose 1](images/P001_Qk4a_0009.png) | 9 | 9% | 4.81–16.23% | `Qk4a_0009` |
| Pose 2 | ![Pose 2](images/P002_Qk4a_0019.png) | 8 | 8% | 4.11–15.00% | `Qk4a_0019` |
| Pose 3 | ![Pose 3](images/P003_Qk4a_0002.png) | 7 | 7% | 3.43–13.75% | `Qk4a_0002` |
| Pose 4 | ![Pose 4](images/P004_Qk4a_0013.png) | 7 | 7% | 3.43–13.75% | `Qk4a_0013` |
| Pose 5 | ![Pose 5](images/P005_Qk4a_0012.png) | 6 | 6% | 2.78–12.48% | `Qk4a_0012` |
| Pose 6 | ![Pose 6](images/P006_Qk4a_0014.png) | 6 | 6% | 2.78–12.48% | `Qk4a_0014` |
| Pose 7 | ![Pose 7](images/P007_Qk4a_0018.png) | 6 | 6% | 2.78–12.48% | `Qk4a_0018` |
| Pose 8 | ![Pose 8](images/P008_Qk4a_0003.png) | 5 | 5% | 2.15–11.18% | `Qk4a_0003` |
| Pose 9 | ![Pose 9](images/P009_Qk4a_0007.png) | 4 | 4% | 1.57–9.84% | `Qk4a_0007` |
| Pose 10 | ![Pose 10](images/P010_Qk4a_0008.png) | 4 | 4% | 1.57–9.84% | `Qk4a_0008` |
| Pose 11 | ![Pose 11](images/P011_Qk4a_0011.png) | 4 | 4% | 1.57–9.84% | `Qk4a_0011` |
| Pose 12 | ![Pose 12](images/P012_Qk4a_0015.png) | 4 | 4% | 1.57–9.84% | `Qk4a_0015` |
| Pose 13 | ![Pose 13](images/P013_Qk4a_0017.png) | 4 | 4% | 1.57–9.84% | `Qk4a_0017` |
| Pose 14 | ![Pose 14](images/P014_Qk4a_0004.png) | 3 | 3% | 1.03–8.45% | `Qk4a_0004` |
| Pose 15 | ![Pose 15](images/P015_Qk4a_0006.png) | 3 | 3% | 1.03–8.45% | `Qk4a_0006` |
| Pose 16 | ![Pose 16](images/P016_Qk4a_0010.png) | 3 | 3% | 1.03–8.45% | `Qk4a_0010` |
| Pose 17 | ![Pose 17](images/P017_Qk4a_0021.png) | 3 | 3% | 1.03–8.45% | `Qk4a_0021` |
| Pose 18 | ![Pose 18](images/P018_Qk4a_0001.png) | 2 | 2% | 0.55–7.00% | `Qk4a_0001` |
| Pose 19 | ![Pose 19](images/P019_Qk4a_0016.png) | 2 | 2% | 0.55–7.00% | `Qk4a_0016` |
| Pose 20 | ![Pose 20](images/P020_Qk4a_0020.png) | 1 | 1% | 0.18–5.45% | `Qk4a_0020` |

Outcome counts: settled: 100.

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
