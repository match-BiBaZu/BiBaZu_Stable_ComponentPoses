# Industrial component pose catalogues

Three STL components, 100 moving-belt drops each (**300 primary trials total**). Baseline settings are retained. The 100-trial denominator includes every recorded outcome; pose grouping is postprocessing of saved orientations and adds no simulation trials.

| Component | Validation alias | Trials | Settled | Individual poses | Groups |
| --- | --- | ---: | ---: | ---: | ---: |
| [Connector](Connector/README.md) | RoundConnector | 100 | 86 | 51 | 51 |
| [MetalBracket](MetalBracket/README.md) | MetalBracket | 100 | 100 | 9 | 9 |
| [WagoConnector](WagoConnector/README.md) | WagoKlemme | 100 | 100 | 16 | 16 |

Models are interpreted in millimetres. All components use the unchanged uniform-density assumption of 1.15 g/cm³. These are simulation observations, not measured physical material properties or validation-label matches.

[Simulator source](https://github.com/match-BiBaZu/BiBaZu_PoseFindingDropSim) · Engine commit `e890ae90998c17bac7e3a67b6dfaf2deea8047b9`. See each component for images, raw trials, settings and membership evidence.

## Local visual pose list

Open **OpenPoseList.cmd** or [index.html](index.html) for the visual pose list. Connector contains 17 closed solids, simulated together as one rigid assembly. Its collision geometry was prepared component by component using the existing collision tolerance; the original STL, mass and inertia were preserved. Preparation scripts and evidence are retained in [provenance](provenance/).
