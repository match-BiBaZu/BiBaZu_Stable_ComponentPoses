# Ql4i: ImpulseTest

This page is the **fresh confirmation execution** of the selected 55% profile. The same 100 seed-42 trials were rerun; this checks repeatability and is not an independent holdout. [Previous immutable result snapshot](../archive/README.md) · [Selection and known limitations](../selection/README.md).

[All 39 workpieces](../README.md)

**100 of 100 moving-belt drops settled.** Each percentage uses all 100 recorded trials. These are individual observed pose classes. Pose 0 has the highest observed incidence; ties use deterministic source IDs.

| Pose | 3D orientation | Count | Incidence | 95% Wilson interval | Source observation |
| --- | --- | ---: | ---: | ---: | --- |
| Pose 0 | ![Pose 0](images/P000_Ql4i_0005.png) | 23 | 23% | 15.84–32.15% | `Ql4i_0005` |
| Pose 1 | ![Pose 1](images/P001_Ql4i_0009.png) | 14 | 14% | 8.53–22.14% | `Ql4i_0009` |
| Pose 2 | ![Pose 2](images/P002_Ql4i_0003.png) | 13 | 13% | 7.76–20.98% | `Ql4i_0003` |
| Pose 3 | ![Pose 3](images/P003_Ql4i_0002.png) | 11 | 11% | 6.25–18.63% | `Ql4i_0002` |
| Pose 4 | ![Pose 4](images/P004_Ql4i_0001.png) | 10 | 10% | 5.52–17.44% | `Ql4i_0001` |
| Pose 5 | ![Pose 5](images/P005_Ql4i_0008.png) | 10 | 10% | 5.52–17.44% | `Ql4i_0008` |
| Pose 6 | ![Pose 6](images/P006_Ql4i_0004.png) | 8 | 8% | 4.11–15.00% | `Ql4i_0004` |
| Pose 7 | ![Pose 7](images/P007_Ql4i_0006.png) | 8 | 8% | 4.11–15.00% | `Ql4i_0006` |
| Pose 8 | ![Pose 8](images/P008_Ql4i_0007.png) | 1 | 1% | 0.18–5.45% | `Ql4i_0007` |
| Pose 9 | ![Pose 9](images/P009_Ql4i_0010.png) | 1 | 1% | 0.18–5.45% | `Ql4i_0010` |
| Pose 10 | ![Pose 10](images/P010_Ql4i_0011.png) | 1 | 1% | 0.18–5.45% | `Ql4i_0011` |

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
