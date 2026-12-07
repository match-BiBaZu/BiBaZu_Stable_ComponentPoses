# WagoConnector

[Industrial component index](../README.md)

100 moving-belt drop trials on a 500 mm chute; **100 settled outcomes**. Incidence uses all 100 completed trials. Pose 0 is the most frequent individual orientation; Group 0 has the highest combined incidence. Ties use original source IDs.

Validation-list alias: **WagoKlemme**. No physical-label allocation is inferred from filenames. 

The original STL is interpreted in millimetres. Uniform density **1.15 g/cm³** is retained from the baseline profile for every component, including MetalBracket; it is an assumption, not a measured material density.

| Pose | Group | Image | Count | Incidence | 95% Wilson interval |
| --- | --- | --- | ---: | ---: | ---: |
| Pose 0 | Group 0 | ![WagoConnector_0012](images/WagoConnector_0012.png) | 14 | 14% | 8.53–22.14% |
| Pose 1 | Group 1 | ![WagoConnector_0009](images/WagoConnector_0009.png) | 11 | 11% | 6.25–18.63% |
| Pose 2 | Group 2 | ![WagoConnector_0010](images/WagoConnector_0010.png) | 8 | 8% | 4.11–15.00% |
| Pose 3 | Group 3 | ![WagoConnector_0001](images/WagoConnector_0001.png) | 7 | 7% | 3.43–13.75% |
| Pose 4 | Group 4 | ![WagoConnector_0002](images/WagoConnector_0002.png) | 7 | 7% | 3.43–13.75% |
| Pose 5 | Group 5 | ![WagoConnector_0004](images/WagoConnector_0004.png) | 7 | 7% | 3.43–13.75% |
| Pose 6 | Group 6 | ![WagoConnector_0007](images/WagoConnector_0007.png) | 7 | 7% | 3.43–13.75% |
| Pose 7 | Group 7 | ![WagoConnector_0008](images/WagoConnector_0008.png) | 7 | 7% | 3.43–13.75% |
| Pose 8 | Group 8 | ![WagoConnector_0016](images/WagoConnector_0016.png) | 7 | 7% | 3.43–13.75% |
| Pose 9 | Group 9 | ![WagoConnector_0011](images/WagoConnector_0011.png) | 6 | 6% | 2.78–12.48% |
| Pose 10 | Group 10 | ![WagoConnector_0003](images/WagoConnector_0003.png) | 5 | 5% | 2.15–11.18% |
| Pose 11 | Group 11 | ![WagoConnector_0015](images/WagoConnector_0015.png) | 4 | 4% | 1.57–9.84% |
| Pose 12 | Group 12 | ![WagoConnector_0005](images/WagoConnector_0005.png) | 3 | 3% | 1.03–8.45% |
| Pose 13 | Group 13 | ![WagoConnector_0006](images/WagoConnector_0006.png) | 3 | 3% | 1.03–8.45% |
| Pose 14 | Group 14 | ![WagoConnector_0013](images/WagoConnector_0013.png) | 2 | 2% | 0.55–7.00% |
| Pose 15 | Group 15 | ![WagoConnector_0014](images/WagoConnector_0014.png) | 2 | 2% | 0.55–7.00% |

Outcome counts: settled: 100.

## Settings and classification

Seed 42; four workers; belt speed 100 ±3 mm/s; 100 mm release height; belt/wall friction 0.10/0.05; contact damping ratio 0.19; elliptic friction cones; baseline 49.05 mm/s equivalent impulses, mean interval 0.2 s, active in the first second. The virtual-exit outcome is recorded while the belt runs. Post-exit braking and additional disturbance assessments are disabled.

Individual pose classes use the simulator’s symmetry-aware 5° complete-link classification. All measured orientations are retained, and the first settled trial supplies each new class anchor. Groups use the existing saved-orientation basin procedure: 0.5 mm equivalent-lift barrier, 60° whole-group diameter guard, 0.1° path sampling and directed absorption. This postprocessing adds no drops and does not claim disturbance-assessed representatives. Every source pose remains visible, including groups below 1%.

[Pose JSON](poses.json) · [Pose YAML](poses.yaml) · [Frequencies](frequencies.csv) · [Group memberships](group_memberships.csv) · [Grouping evidence](grouping_evidence.json) · [Classified trials](trials.csv) · [Original raw trials](native_trials.jsonl) · [Original configuration](native_config.json) · [Original manifest](native_manifest.json) · [Original summary](native_summary.json) · [Portable configuration](config.json)

Simulator commit: `e890ae90998c17bac7e3a67b6dfaf2deea8047b9`. Original IDs, measured quaternions, input hashes and grouping evidence are retained.

## Prepared collision model

The [prepared collision geometry](collision_model/.mesh_cache/) contains the exact convex meshes used for these trials. The portable configuration writes to `collision_model/` and reuses this included cache. Source STL bytes, mass, centre of mass and inertia are preserved. Preparation and relocation checks are retained in the [provenance folder](../provenance/).
