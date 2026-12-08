# Selected compromise and known failures

The selected profile is **native longitudinal +X impulses at 55% strength (26.9775 mm/s equivalent), active throughout transport**. It is the lowest-strength rounded-part target qualifier, uses the smallest angular change, and has the highest Qk1a settlement among the five target qualifiers (65/100).

**No tested setting demonstrated all-workpiece preservation.** The prior shared sweep stopped candidates at their first failing control, rather than running every rejected candidate on all 39 parts. The selected setting still reduces Qk1a settlement and frequent-class coverage. Allowing its ranking changes does not erase its other preservation failures. This is a chosen experimental compromise, not a successful universal calibration.

Individual pose ordering and group ordering are distinct. At the selected profile, the fixed Qk1a plotter groups have **one strict group-order reversal (Group 4 / Group 5)**, while the individual-pose audit reports six reversals. Counts for groups are sums of their existing member poses; no group assignment was changed. The [fixed-group comparison](qk1a_group_ranking.md) reports this separately.

The broader individual-pose check is also retained for **all 39 workpieces**. Excluding the deliberately tuned Kk1a and Kl1i, the first-100 seeded comparison has **14 parts with strict rank reversals, 17 with tie changes only, five with no matched-pair order changes, and one noncomparable part (Kf1i)**. These are individual-pose results, not group-order counts. The literal full 10,000-drop ranking comparison is reported separately.

Those ordering tables were produced for the previous 55% 39-part execution. This fresh confirmation exactly reproduces all 3,900 original physical outcome records, including the final quaternions and statuses, so the fixed-reference comparisons remain unchanged. They are preserved as prior-analysis outputs rather than mislabelled as a new independent experiment. See the [ordering provenance](individual_pose_ordering_provenance.json).

The current 39-part batch freshly reruns 100 drops per part with the same seed-42 cohort. Its results verify repeatability; they are not a second independent validation sample. Every observed outcome remains in the outputs.

- [Qualifying-setting counts](qualified_settings_summary.csv)
- [Control preservation summary](control_preservation_summary.csv)
- [Qk1a ranking-exception assessment](qk1a_rank_exception_assessment.csv) and [full assessment](qk1a_rank_exception_assessment.json)
- [Qk1a fixed group counts](qk1a_group_ranking.csv) and [group comparison](qk1a_group_ranking.md)
- [All-part individual-pose ordering summaries](ordering_summary.csv)
- [First-100 workpiece preservation check](first100_workpiece_check.csv)
- [Individual-pose frequency comparison](pose_frequency_comparison.csv)
- [Every individual-pose strict rank reversal](strict_rank_reversals.csv)
- [Independent ordering verification](individual_pose_ordering_verification.json)
- [Recorded selection](selected_setting.json)
