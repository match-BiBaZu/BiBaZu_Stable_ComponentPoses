# Old and new simulator pose ordering

The comparison covers all **39 workpieces**. It keeps each old reference pose ID fixed and uses the **same first 100 seed indices** for its primary baseline. The new series contains 100 drops per workpiece with 55% longitudinal impulses throughout transport.

**14 workpieces have strict reversals, 18 have tie changes only, six retain matched-pose ordering, and Kf1i has no comparable old frequent-pose ranking.** Counts below are pose pairs, not numbers of poses. A strict reversal means a formerly more frequent pose becomes less frequent. Changes involving ties are listed separately.

[Complete overview](summary_table.md) · [Portable interactive table](index.html) · [Printable first-100 table](full-report.html) · [Published 10,000-trial comparison](full-report-published.html)

GitHub renders the pictured tables below. To use the interactive controls or save a complete PDF, open the HTML files from a local checkout; they have no external runtime dependencies.

![Selected pose incidences and orientations](selected-changed-poses.png)

Expand a workpiece to inspect its changed poses. Pair comparisons include a reference pose when it exceeds 1% in either series. Exactly 1% is below that cutoff. Percentages include unsettled trials in the denominator. Rank 1 is the highest incidence, with shared ranks for ties; a dash means absent or outside the compared union. Model-compatible published 10,000-trial comparisons are also available in the HTML report. Df1a uses its compatible updated-model 100-trial baseline.

This is individual-pose ordering. Basin-group totals and physical-test label allocations are separate comparisons. New unmatched classes remain visible with their own images and counts.

<details><summary><strong>Df1a</strong> — 0 reversed pairs, 0 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P000 = P001 > P002 > P003`

New order above 1%: `P000 = P001 > P002 > P003`

No matched reference pose has an ordering or frequency-cutoff change.


| New unallocated class | Saved new orientation | Old incidence | New incidence |
| --- | --- | ---: | ---: |
| New P004 | [<img src="images/Df1a/new-Df1a_0004.png" width="150" alt="Df1a New P004">](images/Df1a/new-Df1a_0004.png) | N/A | 2% |

</details>

<details><summary><strong>Df2i</strong> — 1 reversed pairs, 4 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P001 > P000 > P003 > P002 > P005 > P004`

New order above 1%: `P001 = P003 > P000 > P002 = P004 = P005`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Df2i/Df2i_0004.png" width="150" alt="Df2i P000">](images/Df2i/Df2i_0004.png) | 20% | 18% | 2 → 2 | Reversal with P003 |
| P001 | [<img src="images/Df2i/Df2i_0005.png" width="150" alt="Df2i P001">](images/Df2i/Df2i_0005.png) | 21% | 20% | 1 → 1 | Tie changed with P003 |
| P002 | [<img src="images/Df2i/Df2i_0002.png" width="150" alt="Df2i P002">](images/Df2i/Df2i_0002.png) | 15% | 14% | 4 → 3 | Tie changed with P004, P005 |
| P003 | [<img src="images/Df2i/Df2i_0001.png" width="150" alt="Df2i P003">](images/Df2i/Df2i_0001.png) | 19% | 20% | 3 → 1 | Reversal with P000<br>Tie changed with P001 |
| P004 | [<img src="images/Df2i/Df2i_0008.png" width="150" alt="Df2i P004">](images/Df2i/Df2i_0008.png) | 12% | 14% | 6 → 3 | Tie changed with P002, P005 |
| P005 | [<img src="images/Df2i/Df2i_0007.png" width="150" alt="Df2i P005">](images/Df2i/Df2i_0007.png) | 13% | 14% | 5 → 3 | Tie changed with P002, P004 |

</details>

<details><summary><strong>Df4a</strong> — 0 reversed pairs, 5 changed ties; settled 100 → 99 / 100</summary>

Old order above 1%: `P004 > P000 = P007 = P011 > P009 = P010 > P001 = P005 = P008 > P002 = P003 > P006`

New order above 1%: `P004 = P007 > P000 > P011 > P009 > P010 > P001 = P005 = P008 > P002 = P003 > P006`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Df4a/Df4a_0006.png" width="150" alt="Df4a P000">](images/Df4a/Df4a_0006.png) | 11% | 11% | 2 → 2 | Tie changed with P007, P011 |
| P004 | [<img src="images/Df4a/Df4a_0014.png" width="150" alt="Df4a P004">](images/Df4a/Df4a_0014.png) | 12% | 12% | 1 → 1 | Tie changed with P007 |
| P007 | [<img src="images/Df4a/Df4a_0001.png" width="150" alt="Df4a P007">](images/Df4a/Df4a_0001.png) | 11% | 12% | 2 → 1 | Tie changed with P000, P004, P011 |
| P009 | [<img src="images/Df4a/Df4a_0011.png" width="150" alt="Df4a P009">](images/Df4a/Df4a_0011.png) | 9% | 9% | 3 → 4 | Tie changed with P010 |
| P010 | [<img src="images/Df4a/Df4a_0018.png" width="150" alt="Df4a P010">](images/Df4a/Df4a_0018.png) | 9% | 8% | 3 → 5 | Tie changed with P009 |
| P011 | [<img src="images/Df4a/Df4a_0012.png" width="150" alt="Df4a P011">](images/Df4a/Df4a_0012.png) | 11% | 10% | 2 → 3 | Tie changed with P000, P007 |

</details>

<details><summary><strong>Dk1i</strong> — 0 reversed pairs, 2 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P000 > P003 > P002 > P001 = P005 > P004 > P006 > P007`

New order above 1%: `P000 > P003 > P001 = P002 > P005 > P004 > P006 > P007`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P001 | [<img src="images/Dk1i/Dk1i_0005.png" width="150" alt="Dk1i P001">](images/Dk1i/Dk1i_0005.png) | 11% | 14% | 4 → 3 | Tie changed with P002, P005 |
| P002 | [<img src="images/Dk1i/Dk1i_0002.png" width="150" alt="Dk1i P002">](images/Dk1i/Dk1i_0002.png) | 14% | 14% | 3 → 3 | Tie changed with P001 |
| P005 | [<img src="images/Dk1i/Dk1i_0006.png" width="150" alt="Dk1i P005">](images/Dk1i/Dk1i_0006.png) | 11% | 11% | 4 → 4 | Tie changed with P001 |

</details>

<details><summary><strong>Dk2a</strong> — 0 reversed pairs, 4 changed ties; settled 100 → 94 / 100</summary>

Old order above 1%: `P001 > P000 > P002 > P003 = P004 > P007 > P005 = P006 > P010 > P009 = P011`

New order above 1%: `P001 > P000 > P002 > P003 = P004 > P005 = P007 > P006 = P010 > P011 > P009 > P008`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P005 | [<img src="images/Dk2a/Dk2a_0017.png" width="150" alt="Dk2a P005">](images/Dk2a/Dk2a_0017.png) | 6% | 7% | 6 → 5 | Tie changed with P006, P007 |
| P006 | [<img src="images/Dk2a/Dk2a_0018.png" width="150" alt="Dk2a P006">](images/Dk2a/Dk2a_0018.png) | 6% | 5% | 6 → 6 | Tie changed with P005, P010 |
| P007 | [<img src="images/Dk2a/Dk2a_0009.png" width="150" alt="Dk2a P007">](images/Dk2a/Dk2a_0009.png) | 7% | 7% | 5 → 5 | Tie changed with P005 |
| P008 | [<img src="images/Dk2a/Dk2a_0012.png" width="150" alt="Dk2a P008">](images/Dk2a/Dk2a_0012.png) | 1% | 2% | 9 → 9 | Entered >1% |
| P009 | [<img src="images/Dk2a/Dk2a_0007.png" width="150" alt="Dk2a P009">](images/Dk2a/Dk2a_0007.png) | 4% | 3% | 8 → 8 | Tie changed with P011 |
| P010 | [<img src="images/Dk2a/Dk2a_0014.png" width="150" alt="Dk2a P010">](images/Dk2a/Dk2a_0014.png) | 5% | 5% | 7 → 6 | Tie changed with P006 |
| P011 | [<img src="images/Dk2a/Dk2a_0005.png" width="150" alt="Dk2a P011">](images/Dk2a/Dk2a_0005.png) | 4% | 4% | 8 → 7 | Tie changed with P009 |

</details>

<details><summary><strong>Dk4i</strong> — 27 reversed pairs, 47 changed ties; settled 96 → 98 / 100</summary>

Old order above 1%: `P004 > P002 = P003 = P007 = P015 > P000 = P005 > P011 = P012 > P006 = P008 = P010 = P020 = P023 > P001 = P009 = P014 = P016 > P018 = P021`

New order above 1%: `P004 > P010 > P002 = P015 > P003 = P005 > P001 = P007 = P008 = P023 > P006 = P012 > P000 = P009 = P011 = P014 = P017 = P020 > P016 = P018 = P019 = P021`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Dk4i/Dk4i_0006.png" width="150" alt="Dk4i P000">](images/Dk4i/Dk4i_0006.png) | 6% | 3% | 3 → 7 | Reversal with P001, P006, P008, P010, P012, P023<br>Tie changed with P005, P009, P011, P014, P017, P020 |
| P001 | [<img src="images/Dk4i/Dk4i_0003.png" width="150" alt="Dk4i P001">](images/Dk4i/Dk4i_0003.png) | 3% | 5% | 6 → 5 | Reversal with P000, P006, P011, P012, P020<br>Tie changed with P007, P008, P009, P014, P016, P023 |
| P002 | [<img src="images/Dk4i/Dk4i_0009.png" width="150" alt="Dk4i P002">](images/Dk4i/Dk4i_0009.png) | 7% | 7% | 2 → 3 | Reversal with P010<br>Tie changed with P003, P007 |
| P003 | [<img src="images/Dk4i/Dk4i_0022.png" width="150" alt="Dk4i P003">](images/Dk4i/Dk4i_0022.png) | 7% | 6% | 2 → 4 | Reversal with P010<br>Tie changed with P002, P005, P007, P015 |
| P005 | [<img src="images/Dk4i/Dk4i_0010.png" width="150" alt="Dk4i P005">](images/Dk4i/Dk4i_0010.png) | 6% | 6% | 3 → 4 | Reversal with P007, P010<br>Tie changed with P000, P003 |
| P006 | [<img src="images/Dk4i/Dk4i_0012.png" width="150" alt="Dk4i P006">](images/Dk4i/Dk4i_0012.png) | 4% | 4% | 5 → 6 | Reversal with P000, P001, P011<br>Tie changed with P008, P010, P012, P020, P023 |
| P007 | [<img src="images/Dk4i/Dk4i_0023.png" width="150" alt="Dk4i P007">](images/Dk4i/Dk4i_0023.png) | 7% | 5% | 2 → 5 | Reversal with P005, P010<br>Tie changed with P001, P002, P003, P008, P015, P023 |
| P008 | [<img src="images/Dk4i/Dk4i_0021.png" width="150" alt="Dk4i P008">](images/Dk4i/Dk4i_0021.png) | 4% | 5% | 5 → 5 | Reversal with P000, P011, P012<br>Tie changed with P001, P006, P007, P010, P020 |
| P009 | [<img src="images/Dk4i/Dk4i_0011.png" width="150" alt="Dk4i P009">](images/Dk4i/Dk4i_0011.png) | 3% | 3% | 6 → 7 | Tie changed with P000, P001, P011, P016, P017, P020 |
| P010 | [<img src="images/Dk4i/Dk4i_0004.png" width="150" alt="Dk4i P010">](images/Dk4i/Dk4i_0004.png) | 4% | 8% | 5 → 2 | Reversal with P000, P002, P003, P005, P007, P011, P012, P015<br>Tie changed with P006, P008, P020, P023 |
| P011 | [<img src="images/Dk4i/Dk4i_0005.png" width="150" alt="Dk4i P011">](images/Dk4i/Dk4i_0005.png) | 5% | 3% | 4 → 7 | Reversal with P001, P006, P008, P010, P023<br>Tie changed with P000, P009, P012, P014, P017, P020 |
| P012 | [<img src="images/Dk4i/Dk4i_0017.png" width="150" alt="Dk4i P012">](images/Dk4i/Dk4i_0017.png) | 5% | 4% | 4 → 6 | Reversal with P000, P001, P008, P010, P023<br>Tie changed with P006, P011 |
| P014 | [<img src="images/Dk4i/Dk4i_0007.png" width="150" alt="Dk4i P014">](images/Dk4i/Dk4i_0007.png) | 3% | 3% | 6 → 7 | Tie changed with P000, P001, P011, P016, P017, P020 |
| P015 | [<img src="images/Dk4i/Dk4i_0014.png" width="150" alt="Dk4i P015">](images/Dk4i/Dk4i_0014.png) | 7% | 7% | 2 → 3 | Reversal with P010<br>Tie changed with P003, P007 |
| P016 | [<img src="images/Dk4i/Dk4i_0016.png" width="150" alt="Dk4i P016">](images/Dk4i/Dk4i_0016.png) | 3% | 2% | 6 → 8 | Reversal with P017<br>Tie changed with P001, P009, P014, P018, P019, P021 |
| P017 | [<img src="images/Dk4i/Dk4i_0008.png" width="150" alt="Dk4i P017">](images/Dk4i/Dk4i_0008.png) | 0% | 3% | — → 7 | Reversal with P016, P018, P019, P021<br>Tie changed with P000, P009, P011, P014, P020<br>Entered >1% |
| P018 | [<img src="images/Dk4i/Dk4i_0002.png" width="150" alt="Dk4i P018">](images/Dk4i/Dk4i_0002.png) | 2% | 2% | 7 → 8 | Reversal with P017<br>Tie changed with P016, P019 |
| P019 | [<img src="images/Dk4i/Dk4i_0018.png" width="150" alt="Dk4i P019">](images/Dk4i/Dk4i_0018.png) | 1% | 2% | 8 → 8 | Reversal with P017<br>Tie changed with P016, P018, P021<br>Entered >1% |
| P020 | [<img src="images/Dk4i/Dk4i_0013.png" width="150" alt="Dk4i P020">](images/Dk4i/Dk4i_0013.png) | 4% | 3% | 5 → 7 | Reversal with P001<br>Tie changed with P000, P006, P008, P009, P010, P011, P014, P017, P023 |
| P021 | [<img src="images/Dk4i/Dk4i_0001.png" width="150" alt="Dk4i P021">](images/Dk4i/Dk4i_0001.png) | 2% | 2% | 7 → 8 | Reversal with P017<br>Tie changed with P016, P019 |
| P023 | [<img src="images/Dk4i/Dk4i_0024.png" width="150" alt="Dk4i P023">](images/Dk4i/Dk4i_0024.png) | 4% | 5% | 5 → 5 | Reversal with P000, P011, P012<br>Tie changed with P001, P006, P007, P010, P020 |

</details>

<details><summary><strong>Dl1a</strong> — 0 reversed pairs, 1 changed ties; settled 100 → 99 / 100</summary>

Old order above 1%: `P001 > P002 > P000 > P003 > P005 = P006`

New order above 1%: `P001 > P002 > P000 > P003 > P005`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P005 | [<img src="images/Dl1a/Dl1a_0016.png" width="150" alt="Dl1a P005">](images/Dl1a/Dl1a_0016.png) | 2% | 3% | 5 → 5 | Tie changed with P006 |
| P006 | [<img src="images/Dl1a/Dl1a_0013.png" width="150" alt="Dl1a P006">](images/Dl1a/Dl1a_0013.png) | 2% | 1% | 5 → 6 | Tie changed with P005<br>Dropped to ≤1% |

</details>

<details><summary><strong>Dl2i</strong> — 3 reversed pairs, 0 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P000 > P001 > P004 > P002 = P003 > P005`

New order above 1%: `P000 > P004 > P002 = P003 > P001 > P005`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P001 | [<img src="images/Dl2i/Dl2i_0012.png" width="150" alt="Dl2i P001">](images/Dl2i/Dl2i_0012.png) | 16% | 13% | 2 → 4 | Reversal with P002, P003, P004 |
| P002 | [<img src="images/Dl2i/Dl2i_0003.png" width="150" alt="Dl2i P002">](images/Dl2i/Dl2i_0003.png) | 14% | 14% | 4 → 3 | Reversal with P001 |
| P003 | [<img src="images/Dl2i/Dl2i_0004.png" width="150" alt="Dl2i P003">](images/Dl2i/Dl2i_0004.png) | 14% | 14% | 4 → 3 | Reversal with P001 |
| P004 | [<img src="images/Dl2i/Dl2i_0011.png" width="150" alt="Dl2i P004">](images/Dl2i/Dl2i_0011.png) | 15% | 17% | 3 → 2 | Reversal with P001 |

</details>

<details><summary><strong>Dl4a</strong> — 0 reversed pairs, 3 changed ties; settled 100 → 99 / 100</summary>

Old order above 1%: `P003 > P001 > P000 > P002 > P004 = P007 > P006 > P005 > P009`

New order above 1%: `P003 > P000 = P001 > P002 > P004 > P006 = P007 > P005 > P009`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Dl4a/Dl4a_0006.png" width="150" alt="Dl4a P000">](images/Dl4a/Dl4a_0006.png) | 16% | 17% | 3 → 2 | Tie changed with P001 |
| P001 | [<img src="images/Dl4a/Dl4a_0021.png" width="150" alt="Dl4a P001">](images/Dl4a/Dl4a_0021.png) | 17% | 17% | 2 → 2 | Tie changed with P000 |
| P004 | [<img src="images/Dl4a/Dl4a_0023.png" width="150" alt="Dl4a P004">](images/Dl4a/Dl4a_0023.png) | 9% | 10% | 5 → 4 | Tie changed with P007 |
| P006 | [<img src="images/Dl4a/Dl4a_0009.png" width="150" alt="Dl4a P006">](images/Dl4a/Dl4a_0009.png) | 7% | 8% | 6 → 5 | Tie changed with P007 |
| P007 | [<img src="images/Dl4a/Dl4a_0020.png" width="150" alt="Dl4a P007">](images/Dl4a/Dl4a_0020.png) | 9% | 8% | 5 → 5 | Tie changed with P004, P006 |

</details>

<details><summary><strong>Kf1i</strong> — 0 reversed pairs, 0 changed ties; settled 0 → 6 / 100</summary>

Old order above 1%: `N/A`

New order above 1%: `N/A`

No matched reference pose has an ordering or frequency-cutoff change.


| New unallocated class | Saved new orientation | Old incidence | New incidence |
| --- | --- | ---: | ---: |
| New P000 | [<img src="images/Kf1i/new-Kf1i_0001.png" width="150" alt="Kf1i New P000">](images/Kf1i/new-Kf1i_0001.png) | N/A | 5% |
| New P001 | [<img src="images/Kf1i/new-Kf1i_0002.png" width="150" alt="Kf1i New P001">](images/Kf1i/new-Kf1i_0002.png) | N/A | 1% |

</details>

<details><summary><strong>Kf2a</strong> — 16 reversed pairs, 54 changed ties; settled 94 → 78 / 100</summary>

Old order above 1%: `P000 > P001 > P002 = P005 > P004 = P006 = P007 = P010 = P017 = P025 = P031 = P033 > P009 = P012 = P013 = P022 = P029 = P032`

New order above 1%: `P000 > P001 > P002 > P004 = P007 = P010 = P017 = P033 > P005 = P006 = P013 = P020 = P022 = P025 = P032 = P034`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Kf2a/Kf2a_0013.png" width="150" alt="Kf2a P002">](images/Kf2a/Kf2a_0013.png) | 5% | 5% | 3 → 3 | Tie changed with P005 |
| P004 | [<img src="images/Kf2a/Kf2a_0047.png" width="150" alt="Kf2a P004">](images/Kf2a/Kf2a_0047.png) | 3% | 3% | 4 → 4 | Reversal with P005<br>Tie changed with P006, P025, P031 |
| P005 | [<img src="images/Kf2a/Kf2a_0015.png" width="150" alt="Kf2a P005">](images/Kf2a/Kf2a_0015.png) | 5% | 2% | 3 → 5 | Reversal with P004, P007, P010, P017, P033<br>Tie changed with P002, P006, P013, P020, P022, P025, P032, P034 |
| P006 | [<img src="images/Kf2a/Kf2a_0011.png" width="150" alt="Kf2a P006">](images/Kf2a/Kf2a_0011.png) | 3% | 2% | 4 → 5 | Tie changed with P004, P005, P007, P010, P013, P017, P020, P022, P031, P032, P033, P034 |
| P007 | [<img src="images/Kf2a/Kf2a_0010.png" width="150" alt="Kf2a P007">](images/Kf2a/Kf2a_0010.png) | 3% | 3% | 4 → 4 | Reversal with P005<br>Tie changed with P006, P025, P031 |
| P009 | [<img src="images/Kf2a/Kf2a_0009.png" width="150" alt="Kf2a P009">](images/Kf2a/Kf2a_0009.png) | 2% | 1% | 5 → 6 | Reversal with P020, P034<br>Tie changed with P013, P022, P031, P032<br>Dropped to ≤1% |
| P010 | [<img src="images/Kf2a/Kf2a_0051.png" width="150" alt="Kf2a P010">](images/Kf2a/Kf2a_0051.png) | 3% | 3% | 4 → 4 | Reversal with P005<br>Tie changed with P006, P025, P031 |
| P012 | [<img src="images/Kf2a/Kf2a_0020.png" width="150" alt="Kf2a P012">](images/Kf2a/Kf2a_0020.png) | 2% | 1% | 5 → 6 | Reversal with P020, P034<br>Tie changed with P013, P022, P031, P032<br>Dropped to ≤1% |
| P013 | [<img src="images/Kf2a/Kf2a_0050.png" width="150" alt="Kf2a P013">](images/Kf2a/Kf2a_0050.png) | 2% | 2% | 5 → 5 | Reversal with P031<br>Tie changed with P005, P006, P009, P012, P020, P025, P029, P034 |
| P017 | [<img src="images/Kf2a/Kf2a_0042.png" width="150" alt="Kf2a P017">](images/Kf2a/Kf2a_0042.png) | 3% | 3% | 4 → 4 | Reversal with P005<br>Tie changed with P006, P025, P031 |
| P020 | [<img src="images/Kf2a/Kf2a_0030.png" width="150" alt="Kf2a P020">](images/Kf2a/Kf2a_0030.png) | 1% | 2% | 6 → 5 | Reversal with P009, P012, P029, P031<br>Tie changed with P005, P006, P013, P022, P025, P032, P034<br>Entered >1% |
| P022 | [<img src="images/Kf2a/Kf2a_0026.png" width="150" alt="Kf2a P022">](images/Kf2a/Kf2a_0026.png) | 2% | 2% | 5 → 5 | Reversal with P031<br>Tie changed with P005, P006, P009, P012, P020, P025, P029, P034 |
| P025 | [<img src="images/Kf2a/Kf2a_0023.png" width="150" alt="Kf2a P025">](images/Kf2a/Kf2a_0023.png) | 3% | 2% | 4 → 5 | Tie changed with P004, P005, P007, P010, P013, P017, P020, P022, P031, P032, P033, P034 |
| P029 | [<img src="images/Kf2a/Kf2a_0004.png" width="150" alt="Kf2a P029">](images/Kf2a/Kf2a_0004.png) | 2% | 1% | 5 → 6 | Reversal with P020, P034<br>Tie changed with P013, P022, P031, P032<br>Dropped to ≤1% |
| P031 | [<img src="images/Kf2a/Kf2a_0025.png" width="150" alt="Kf2a P031">](images/Kf2a/Kf2a_0025.png) | 3% | 1% | 4 → 6 | Reversal with P013, P020, P022, P032, P034<br>Tie changed with P004, P006, P007, P009, P010, P012, P017, P025, P029, P033<br>Dropped to ≤1% |
| P032 | [<img src="images/Kf2a/Kf2a_0031.png" width="150" alt="Kf2a P032">](images/Kf2a/Kf2a_0031.png) | 2% | 2% | 5 → 5 | Reversal with P031<br>Tie changed with P005, P006, P009, P012, P020, P025, P029, P034 |
| P033 | [<img src="images/Kf2a/Kf2a_0029.png" width="150" alt="Kf2a P033">](images/Kf2a/Kf2a_0029.png) | 3% | 3% | 4 → 4 | Reversal with P005<br>Tie changed with P006, P025, P031 |
| P034 | [<img src="images/Kf2a/Kf2a_0021.png" width="150" alt="Kf2a P034">](images/Kf2a/Kf2a_0021.png) | 0% | 2% | — → 5 | Reversal with P009, P012, P029, P031<br>Tie changed with P005, P006, P013, P020, P022, P025, P032<br>Entered >1% |

| New unallocated class | Saved new orientation | Old incidence | New incidence |
| --- | --- | ---: | ---: |
| New P028 | [<img src="images/Kf2a/new-Kf2a_0029.png" width="150" alt="Kf2a New P028">](images/Kf2a/new-Kf2a_0029.png) | N/A | 1% |

</details>

<details><summary><strong>Kf4i</strong> — 47 reversed pairs, 45 changed ties; settled 88 → 52 / 100</summary>

Old order above 1%: `P000 > P001 > P002 > P005 = P010 > P007 = P013 = P016 > P004 = P006 > P003 = P020 = P024 = P025 = P027 = P029`

New order above 1%: `P000 > P001 > P013 = P018 > P016 = P024 > P002 = P004 = P006 = P010 = P020 = P023 = P089`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Kf4i/Kf4i_0053.png" width="150" alt="Kf4i P002">](images/Kf4i/Kf4i_0053.png) | 7% | 2% | 3 → 5 | Reversal with P013, P016, P018, P024<br>Tie changed with P004, P006, P010, P020, P023, P089 |
| P003 | [<img src="images/Kf4i/Kf4i_0001.png" width="150" alt="Kf4i P003">](images/Kf4i/Kf4i_0001.png) | 2% | 1% | 7 → 6 | Reversal with P005, P007, P018, P023, P089<br>Tie changed with P020, P024, P025, P029<br>Dropped to ≤1% |
| P004 | [<img src="images/Kf4i/Kf4i_0051.png" width="150" alt="Kf4i P004">](images/Kf4i/Kf4i_0051.png) | 3% | 2% | 6 → 5 | Reversal with P005, P007, P018, P024<br>Tie changed with P002, P010, P020, P023, P089 |
| P005 | [<img src="images/Kf4i/Kf4i_0085.png" width="150" alt="Kf4i P005">](images/Kf4i/Kf4i_0085.png) | 5% | 0% | 4 → — | Reversal with P003, P004, P006, P013, P016, P018, P020, P023, P024, P027, P089<br>Tie changed with P007, P010, P025, P029<br>Dropped to ≤1% |
| P006 | [<img src="images/Kf4i/Kf4i_0023.png" width="150" alt="Kf4i P006">](images/Kf4i/Kf4i_0023.png) | 3% | 2% | 6 → 5 | Reversal with P005, P007, P018, P024<br>Tie changed with P002, P010, P020, P023, P089 |
| P007 | [<img src="images/Kf4i/Kf4i_0017.png" width="150" alt="Kf4i P007">](images/Kf4i/Kf4i_0017.png) | 4% | 0% | 5 → — | Reversal with P003, P004, P006, P018, P020, P023, P024, P027, P089<br>Tie changed with P005, P013, P016, P025, P029<br>Dropped to ≤1% |
| P010 | [<img src="images/Kf4i/Kf4i_0020.png" width="150" alt="Kf4i P010">](images/Kf4i/Kf4i_0020.png) | 5% | 2% | 4 → 5 | Reversal with P013, P016, P018, P024<br>Tie changed with P002, P004, P005, P006, P020, P023, P089 |
| P013 | [<img src="images/Kf4i/Kf4i_0052.png" width="150" alt="Kf4i P013">](images/Kf4i/Kf4i_0052.png) | 4% | 4% | 5 → 3 | Reversal with P002, P005, P010<br>Tie changed with P007, P016, P018 |
| P016 | [<img src="images/Kf4i/Kf4i_0055.png" width="150" alt="Kf4i P016">](images/Kf4i/Kf4i_0055.png) | 4% | 3% | 5 → 4 | Reversal with P002, P005, P010, P018<br>Tie changed with P007, P013, P024 |
| P018 | [<img src="images/Kf4i/Kf4i_0073.png" width="150" alt="Kf4i P018">](images/Kf4i/Kf4i_0073.png) | 0% | 4% | — → 3 | Reversal with P002, P003, P004, P005, P006, P007, P010, P016, P020, P024, P025, P027, P029<br>Tie changed with P013, P023, P089<br>Entered >1% |
| P020 | [<img src="images/Kf4i/Kf4i_0059.png" width="150" alt="Kf4i P020">](images/Kf4i/Kf4i_0059.png) | 2% | 2% | 7 → 5 | Reversal with P005, P007, P018<br>Tie changed with P002, P003, P004, P006, P010, P023, P024, P025, P027, P029, P089 |
| P023 | [<img src="images/Kf4i/Kf4i_0058.png" width="150" alt="Kf4i P023">](images/Kf4i/Kf4i_0058.png) | 0% | 2% | — → 5 | Reversal with P003, P005, P007, P025, P027, P029<br>Tie changed with P002, P004, P006, P010, P018, P020<br>Entered >1% |
| P024 | [<img src="images/Kf4i/Kf4i_0031.png" width="150" alt="Kf4i P024">](images/Kf4i/Kf4i_0031.png) | 2% | 3% | 7 → 4 | Reversal with P002, P004, P005, P006, P007, P010, P018<br>Tie changed with P003, P016, P020, P025, P027, P029 |
| P025 | [<img src="images/Kf4i/Kf4i_0038.png" width="150" alt="Kf4i P025">](images/Kf4i/Kf4i_0038.png) | 2% | 0% | 7 → — | Reversal with P018, P023, P089<br>Tie changed with P003, P005, P007, P020, P024, P027<br>Dropped to ≤1% |
| P027 | [<img src="images/Kf4i/Kf4i_0061.png" width="150" alt="Kf4i P027">](images/Kf4i/Kf4i_0061.png) | 2% | 1% | 7 → 6 | Reversal with P005, P007, P018, P023, P089<br>Tie changed with P020, P024, P025, P029<br>Dropped to ≤1% |
| P029 | [<img src="images/Kf4i/Kf4i_0016.png" width="150" alt="Kf4i P029">](images/Kf4i/Kf4i_0016.png) | 2% | 0% | 7 → — | Reversal with P018, P023, P089<br>Tie changed with P003, P005, P007, P020, P024, P027<br>Dropped to ≤1% |
| P089 | [<img src="images/Kf4i/Kf4i_0098.png" width="150" alt="Kf4i P089">](images/Kf4i/Kf4i_0098.png) | 0% | 2% | — → 5 | Reversal with P003, P005, P007, P025, P027, P029<br>Tie changed with P002, P004, P006, P010, P018, P020<br>Entered >1% |

</details>

<details><summary><strong>Kk1a</strong> — 0 reversed pairs, 1 changed ties; settled 91 → 51 / 100</summary>

Old order above 1%: `P001 > P000 > P002 > P003 > P004`

New order above 1%: `P001 > P000`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Kk1a/Kk1a_0005.png" width="150" alt="Kk1a P002">](images/Kk1a/Kk1a_0005.png) | 20% | 1% | 3 → 3 | Dropped to ≤1% |
| P003 | [<img src="images/Kk1a/Kk1a_0004.png" width="150" alt="Kk1a P003">](images/Kk1a/Kk1a_0004.png) | 16% | 0% | 4 → — | Tie changed with P004<br>Dropped to ≤1% |
| P004 | [<img src="images/Kk1a/Kk1a_0003.png" width="150" alt="Kk1a P004">](images/Kk1a/Kk1a_0003.png) | 2% | 0% | 5 → — | Tie changed with P003<br>Dropped to ≤1% |

</details>

<details><summary><strong>Kk2i</strong> — 31 reversed pairs, 41 changed ties; settled 92 → 72 / 100</summary>

Old order above 1%: `P000 > P002 > P001 > P004 > P003 = P009 > P005 = P008 = P012 = P013 = P017 = P024 > P014 = P015 = P016 = P018 = P020 = P030 = P032 = P033`

New order above 1%: `P002 > P000 > P001 = P004 > P009 > P014 > P003 > P005 = P012 > P026`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Kk2i/Kk2i_0047.png" width="150" alt="Kk2i P000">](images/Kk2i/Kk2i_0047.png) | 13% | 9% | 1 → 2 | Reversal with P002 |
| P001 | [<img src="images/Kk2i/Kk2i_0053.png" width="150" alt="Kk2i P001">](images/Kk2i/Kk2i_0053.png) | 8% | 7% | 3 → 3 | Tie changed with P004 |
| P002 | [<img src="images/Kk2i/Kk2i_0050.png" width="150" alt="Kk2i P002">](images/Kk2i/Kk2i_0050.png) | 11% | 12% | 2 → 1 | Reversal with P000 |
| P003 | [<img src="images/Kk2i/Kk2i_0044.png" width="150" alt="Kk2i P003">](images/Kk2i/Kk2i_0044.png) | 4% | 4% | 5 → 6 | Reversal with P014<br>Tie changed with P009 |
| P004 | [<img src="images/Kk2i/Kk2i_0057.png" width="150" alt="Kk2i P004">](images/Kk2i/Kk2i_0057.png) | 7% | 7% | 4 → 3 | Tie changed with P001 |
| P005 | [<img src="images/Kk2i/Kk2i_0035.png" width="150" alt="Kk2i P005">](images/Kk2i/Kk2i_0035.png) | 3% | 3% | 6 → 7 | Reversal with P014<br>Tie changed with P008, P013, P017, P024 |
| P008 | [<img src="images/Kk2i/Kk2i_0032.png" width="150" alt="Kk2i P008">](images/Kk2i/Kk2i_0032.png) | 3% | 0% | 6 → — | Reversal with P014, P016, P018, P020, P026, P030, P032, P033<br>Tie changed with P005, P012, P013, P015, P024<br>Dropped to ≤1% |
| P009 | [<img src="images/Kk2i/Kk2i_0025.png" width="150" alt="Kk2i P009">](images/Kk2i/Kk2i_0025.png) | 4% | 6% | 5 → 4 | Tie changed with P003 |
| P012 | [<img src="images/Kk2i/Kk2i_0037.png" width="150" alt="Kk2i P012">](images/Kk2i/Kk2i_0037.png) | 3% | 3% | 6 → 7 | Reversal with P014<br>Tie changed with P008, P013, P017, P024 |
| P013 | [<img src="images/Kk2i/Kk2i_0016.png" width="150" alt="Kk2i P013">](images/Kk2i/Kk2i_0016.png) | 3% | 1% | 6 → 9 | Reversal with P014, P026<br>Tie changed with P005, P008, P012, P016, P017, P018, P020, P030, P032, P033<br>Dropped to ≤1% |
| P014 | [<img src="images/Kk2i/Kk2i_0041.png" width="150" alt="Kk2i P014">](images/Kk2i/Kk2i_0041.png) | 2% | 5% | 7 → 5 | Reversal with P003, P005, P008, P012, P013, P017, P024<br>Tie changed with P015, P016, P018, P020, P030, P032, P033 |
| P015 | [<img src="images/Kk2i/Kk2i_0036.png" width="150" alt="Kk2i P015">](images/Kk2i/Kk2i_0036.png) | 2% | 0% | 7 → — | Reversal with P026<br>Tie changed with P008, P014, P016, P017, P018, P020, P030, P032, P033<br>Dropped to ≤1% |
| P016 | [<img src="images/Kk2i/Kk2i_0040.png" width="150" alt="Kk2i P016">](images/Kk2i/Kk2i_0040.png) | 2% | 1% | 7 → 9 | Reversal with P008, P017, P026<br>Tie changed with P013, P014, P015, P024<br>Dropped to ≤1% |
| P017 | [<img src="images/Kk2i/Kk2i_0013.png" width="150" alt="Kk2i P017">](images/Kk2i/Kk2i_0013.png) | 3% | 0% | 6 → — | Reversal with P014, P016, P018, P020, P026, P030, P032, P033<br>Tie changed with P005, P012, P013, P015, P024<br>Dropped to ≤1% |
| P018 | [<img src="images/Kk2i/Kk2i_0042.png" width="150" alt="Kk2i P018">](images/Kk2i/Kk2i_0042.png) | 2% | 1% | 7 → 9 | Reversal with P008, P017, P026<br>Tie changed with P013, P014, P015, P024<br>Dropped to ≤1% |
| P020 | [<img src="images/Kk2i/Kk2i_0046.png" width="150" alt="Kk2i P020">](images/Kk2i/Kk2i_0046.png) | 2% | 1% | 7 → 9 | Reversal with P008, P017, P026<br>Tie changed with P013, P014, P015, P024<br>Dropped to ≤1% |
| P024 | [<img src="images/Kk2i/Kk2i_0054.png" width="150" alt="Kk2i P024">](images/Kk2i/Kk2i_0054.png) | 3% | 1% | 6 → 9 | Reversal with P014, P026<br>Tie changed with P005, P008, P012, P016, P017, P018, P020, P030, P032, P033<br>Dropped to ≤1% |
| P026 | [<img src="images/Kk2i/Kk2i_0058.png" width="150" alt="Kk2i P026">](images/Kk2i/Kk2i_0058.png) | 0% | 2% | — → 8 | Reversal with P008, P013, P015, P016, P017, P018, P020, P024, P030, P032, P033<br>Entered >1% |
| P030 | [<img src="images/Kk2i/Kk2i_0005.png" width="150" alt="Kk2i P030">](images/Kk2i/Kk2i_0005.png) | 2% | 1% | 7 → 9 | Reversal with P008, P017, P026<br>Tie changed with P013, P014, P015, P024<br>Dropped to ≤1% |
| P032 | [<img src="images/Kk2i/Kk2i_0039.png" width="150" alt="Kk2i P032">](images/Kk2i/Kk2i_0039.png) | 2% | 1% | 7 → 9 | Reversal with P008, P017, P026<br>Tie changed with P013, P014, P015, P024<br>Dropped to ≤1% |
| P033 | [<img src="images/Kk2i/Kk2i_0063.png" width="150" alt="Kk2i P033">](images/Kk2i/Kk2i_0063.png) | 2% | 1% | 7 → 9 | Reversal with P008, P017, P026<br>Tie changed with P013, P014, P015, P024<br>Dropped to ≤1% |

</details>

<details><summary><strong>Kk4a</strong> — 38 reversed pairs, 88 changed ties; settled 100 → 79 / 100</summary>

Old order above 1%: `P024 = P040 = P107 = P115 = P128 > P001 = P012 = P018 = P053 = P069 = P073 = P090 = P101 = P117 = P134 = P137 = P162`

New order above 1%: `P069 = P107 = P115 > P001 = P009 = P018 = P040 = P043 = P053 = P058 = P101`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P001 | [<img src="images/Kk4a/Kk4a_0023.png" width="150" alt="Kk4a P001">](images/Kk4a/Kk4a_0023.png) | 2% | 2% | 2 → 2 | Reversal with P024, P128<br>Tie changed with P009, P012, P040, P043, P058, P069, P073, P090, P117, P134, P137, P162 |
| P009 | [<img src="images/Kk4a/Kk4a_0130.png" width="150" alt="Kk4a P009">](images/Kk4a/Kk4a_0130.png) | 1% | 2% | 3 → 2 | Reversal with P012, P024, P073, P090, P117, P128, P134, P137, P162<br>Tie changed with P001, P018, P040, P053, P101<br>Entered >1% |
| P012 | [<img src="images/Kk4a/Kk4a_0056.png" width="150" alt="Kk4a P012">](images/Kk4a/Kk4a_0056.png) | 2% | 1% | 2 → 3 | Reversal with P009, P043, P058<br>Tie changed with P001, P018, P024, P053, P069, P101, P128, P134, P137<br>Dropped to ≤1% |
| P018 | [<img src="images/Kk4a/Kk4a_0062.png" width="150" alt="Kk4a P018">](images/Kk4a/Kk4a_0062.png) | 2% | 2% | 2 → 2 | Reversal with P024, P128<br>Tie changed with P009, P012, P040, P043, P058, P069, P073, P090, P117, P134, P137, P162 |
| P024 | [<img src="images/Kk4a/Kk4a_0174.png" width="150" alt="Kk4a P024">](images/Kk4a/Kk4a_0174.png) | 3% | 1% | 1 → 3 | Reversal with P001, P009, P018, P043, P053, P058, P069, P101<br>Tie changed with P012, P040, P073, P090, P107, P115, P117, P162<br>Dropped to ≤1% |
| P040 | [<img src="images/Kk4a/Kk4a_0155.png" width="150" alt="Kk4a P040">](images/Kk4a/Kk4a_0155.png) | 3% | 2% | 1 → 2 | Reversal with P069<br>Tie changed with P001, P009, P018, P024, P043, P053, P058, P101, P107, P115, P128 |
| P043 | [<img src="images/Kk4a/Kk4a_0138.png" width="150" alt="Kk4a P043">](images/Kk4a/Kk4a_0138.png) | 1% | 2% | 3 → 2 | Reversal with P012, P024, P073, P090, P117, P128, P134, P137, P162<br>Tie changed with P001, P018, P040, P053, P101<br>Entered >1% |
| P053 | [<img src="images/Kk4a/Kk4a_0033.png" width="150" alt="Kk4a P053">](images/Kk4a/Kk4a_0033.png) | 2% | 2% | 2 → 2 | Reversal with P024, P128<br>Tie changed with P009, P012, P040, P043, P058, P069, P073, P090, P117, P134, P137, P162 |
| P058 | [<img src="images/Kk4a/Kk4a_0047.png" width="150" alt="Kk4a P058">](images/Kk4a/Kk4a_0047.png) | 1% | 2% | 3 → 2 | Reversal with P012, P024, P073, P090, P117, P128, P134, P137, P162<br>Tie changed with P001, P018, P040, P053, P101<br>Entered >1% |
| P069 | [<img src="images/Kk4a/Kk4a_0144.png" width="150" alt="Kk4a P069">](images/Kk4a/Kk4a_0144.png) | 2% | 3% | 2 → 1 | Reversal with P024, P040, P128<br>Tie changed with P001, P012, P018, P053, P073, P090, P101, P107, P115, P117, P134, P137, P162 |
| P073 | [<img src="images/Kk4a/Kk4a_0137.png" width="150" alt="Kk4a P073">](images/Kk4a/Kk4a_0137.png) | 2% | 1% | 2 → 3 | Reversal with P009, P043, P058<br>Tie changed with P001, P018, P024, P053, P069, P101, P128, P134, P137<br>Dropped to ≤1% |
| P090 | [<img src="images/Kk4a/Kk4a_0154.png" width="150" alt="Kk4a P090">](images/Kk4a/Kk4a_0154.png) | 2% | 1% | 2 → 3 | Reversal with P009, P043, P058<br>Tie changed with P001, P018, P024, P053, P069, P101, P128, P134, P137<br>Dropped to ≤1% |
| P101 | [<img src="images/Kk4a/Kk4a_0169.png" width="150" alt="Kk4a P101">](images/Kk4a/Kk4a_0169.png) | 2% | 2% | 2 → 2 | Reversal with P024, P128<br>Tie changed with P009, P012, P040, P043, P058, P069, P073, P090, P117, P134, P137, P162 |
| P107 | [<img src="images/Kk4a/Kk4a_0170.png" width="150" alt="Kk4a P107">](images/Kk4a/Kk4a_0170.png) | 3% | 3% | 1 → 1 | Tie changed with P024, P040, P069, P128 |
| P115 | [<img src="images/Kk4a/Kk4a_0085.png" width="150" alt="Kk4a P115">](images/Kk4a/Kk4a_0085.png) | 3% | 3% | 1 → 1 | Tie changed with P024, P040, P069, P128 |
| P117 | [<img src="images/Kk4a/Kk4a_0072.png" width="150" alt="Kk4a P117">](images/Kk4a/Kk4a_0072.png) | 2% | 1% | 2 → 3 | Reversal with P009, P043, P058<br>Tie changed with P001, P018, P024, P053, P069, P101, P128, P134, P137<br>Dropped to ≤1% |
| P128 | [<img src="images/Kk4a/Kk4a_0082.png" width="150" alt="Kk4a P128">](images/Kk4a/Kk4a_0082.png) | 3% | 1% | 1 → 3 | Reversal with P001, P009, P018, P043, P053, P058, P069, P101<br>Tie changed with P012, P040, P073, P090, P107, P115, P117, P162<br>Dropped to ≤1% |
| P134 | [<img src="images/Kk4a/Kk4a_0121.png" width="150" alt="Kk4a P134">](images/Kk4a/Kk4a_0121.png) | 2% | 0% | 2 → — | Reversal with P009, P043, P058<br>Tie changed with P001, P012, P018, P053, P069, P073, P090, P101, P117, P162<br>Dropped to ≤1% |
| P137 | [<img src="images/Kk4a/Kk4a_0094.png" width="150" alt="Kk4a P137">](images/Kk4a/Kk4a_0094.png) | 2% | 0% | 2 → — | Reversal with P009, P043, P058<br>Tie changed with P001, P012, P018, P053, P069, P073, P090, P101, P117, P162<br>Dropped to ≤1% |
| P162 | [<img src="images/Kk4a/Kk4a_0098.png" width="150" alt="Kk4a P162">](images/Kk4a/Kk4a_0098.png) | 2% | 1% | 2 → 3 | Reversal with P009, P043, P058<br>Tie changed with P001, P018, P024, P053, P069, P101, P128, P134, P137<br>Dropped to ≤1% |

</details>

<details><summary><strong>Kl1i</strong> — 0 reversed pairs, 0 changed ties; settled 100 → 94 / 100</summary>

Old order above 1%: `P001 > P000 > P003 > P002`

New order above 1%: `P001 > P000 > P003`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Kl1i/Kl1i_0003.png" width="150" alt="Kl1i P002">](images/Kl1i/Kl1i_0003.png) | 3% | 0% | 4 → — | Dropped to ≤1% |

</details>

<details><summary><strong>Kl2a</strong> — 6 reversed pairs, 20 changed ties; settled 100 → 99 / 100</summary>

Old order above 1%: `P001 > P000 > P002 = P003 > P006 = P009 = P011 = P013 > P004 = P012 > P015 > P010 = P014 = P017 = P034`

New order above 1%: `P001 > P000 > P002 > P011 > P003 = P004 > P006 = P012 = P013 > P009 = P010 = P015 > P008 = P014 = P017`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Kl2a/Kl2a_0043.png" width="150" alt="Kl2a P002">](images/Kl2a/Kl2a_0043.png) | 7% | 8% | 3 → 3 | Tie changed with P003 |
| P003 | [<img src="images/Kl2a/Kl2a_0038.png" width="150" alt="Kl2a P003">](images/Kl2a/Kl2a_0038.png) | 7% | 5% | 3 → 5 | Reversal with P011<br>Tie changed with P002, P004 |
| P004 | [<img src="images/Kl2a/Kl2a_0045.png" width="150" alt="Kl2a P004">](images/Kl2a/Kl2a_0045.png) | 4% | 5% | 5 → 5 | Reversal with P006, P009, P013<br>Tie changed with P003, P012 |
| P006 | [<img src="images/Kl2a/Kl2a_0050.png" width="150" alt="Kl2a P006">](images/Kl2a/Kl2a_0050.png) | 5% | 4% | 4 → 6 | Reversal with P004<br>Tie changed with P009, P011, P012 |
| P008 | [<img src="images/Kl2a/Kl2a_0025.png" width="150" alt="Kl2a P008">](images/Kl2a/Kl2a_0025.png) | 0% | 2% | — → 8 | Reversal with P034<br>Tie changed with P014, P017<br>Entered >1% |
| P009 | [<img src="images/Kl2a/Kl2a_0016.png" width="150" alt="Kl2a P009">](images/Kl2a/Kl2a_0016.png) | 5% | 3% | 4 → 7 | Reversal with P004, P012<br>Tie changed with P006, P010, P011, P013, P015 |
| P010 | [<img src="images/Kl2a/Kl2a_0040.png" width="150" alt="Kl2a P010">](images/Kl2a/Kl2a_0040.png) | 2% | 3% | 7 → 7 | Tie changed with P009, P014, P015, P017, P034 |
| P011 | [<img src="images/Kl2a/Kl2a_0028.png" width="150" alt="Kl2a P011">](images/Kl2a/Kl2a_0028.png) | 5% | 6% | 4 → 4 | Reversal with P003<br>Tie changed with P006, P009, P013 |
| P012 | [<img src="images/Kl2a/Kl2a_0012.png" width="150" alt="Kl2a P012">](images/Kl2a/Kl2a_0012.png) | 4% | 4% | 5 → 6 | Reversal with P009<br>Tie changed with P004, P006, P013 |
| P013 | [<img src="images/Kl2a/Kl2a_0009.png" width="150" alt="Kl2a P013">](images/Kl2a/Kl2a_0009.png) | 5% | 4% | 4 → 6 | Reversal with P004<br>Tie changed with P009, P011, P012 |
| P014 | [<img src="images/Kl2a/Kl2a_0029.png" width="150" alt="Kl2a P014">](images/Kl2a/Kl2a_0029.png) | 2% | 2% | 7 → 8 | Tie changed with P008, P010, P034 |
| P015 | [<img src="images/Kl2a/Kl2a_0044.png" width="150" alt="Kl2a P015">](images/Kl2a/Kl2a_0044.png) | 3% | 3% | 6 → 7 | Tie changed with P009, P010 |
| P017 | [<img src="images/Kl2a/Kl2a_0005.png" width="150" alt="Kl2a P017">](images/Kl2a/Kl2a_0005.png) | 2% | 2% | 7 → 8 | Tie changed with P008, P010, P034 |
| P034 | [<img src="images/Kl2a/Kl2a_0004.png" width="150" alt="Kl2a P034">](images/Kl2a/Kl2a_0004.png) | 2% | 1% | 7 → 9 | Reversal with P008<br>Tie changed with P010, P014, P017<br>Dropped to ≤1% |

</details>

<details><summary><strong>Kl4i</strong> — 3 reversed pairs, 2 changed ties; settled 99 → 94 / 100</summary>

Old order above 1%: `P002 > P003 > P001 > P000 > P005 > P006 = P007 > P004 > P023`

New order above 1%: `P002 > P003 > P000 > P001 > P005 > P004 > P006 > P007 = P023`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Kl4i/Kl4i_0032.png" width="150" alt="Kl4i P000">](images/Kl4i/Kl4i_0032.png) | 12% | 13% | 4 → 3 | Reversal with P001 |
| P001 | [<img src="images/Kl4i/Kl4i_0081.png" width="150" alt="Kl4i P001">](images/Kl4i/Kl4i_0081.png) | 14% | 12% | 3 → 4 | Reversal with P000 |
| P004 | [<img src="images/Kl4i/Kl4i_0075.png" width="150" alt="Kl4i P004">](images/Kl4i/Kl4i_0075.png) | 5% | 6% | 7 → 6 | Reversal with P006, P007 |
| P006 | [<img src="images/Kl4i/Kl4i_0083.png" width="150" alt="Kl4i P006">](images/Kl4i/Kl4i_0083.png) | 6% | 4% | 6 → 7 | Reversal with P004<br>Tie changed with P007 |
| P007 | [<img src="images/Kl4i/Kl4i_0036.png" width="150" alt="Kl4i P007">](images/Kl4i/Kl4i_0036.png) | 6% | 3% | 6 → 8 | Reversal with P004<br>Tie changed with P006, P023 |
| P023 | [<img src="images/Kl4i/Kl4i_0034.png" width="150" alt="Kl4i P023">](images/Kl4i/Kl4i_0034.png) | 2% | 3% | 8 → 8 | Tie changed with P007 |

</details>

<details><summary><strong>Qf1i</strong> — 0 reversed pairs, 0 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P001 > P002 > P003 > P000`

New order above 1%: `P001 > P002 > P003 > P000`

No matched reference pose has an ordering or frequency-cutoff change.


</details>

<details><summary><strong>Qf2a</strong> — 0 reversed pairs, 0 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P001 > P002 > P003 > P000 > P004 > P005 > P008 = P009 > P007`

New order above 1%: `P001 > P002 > P003 > P000 > P004 > P005 > P008 = P009 > P007`

No matched reference pose has an ordering or frequency-cutoff change.


</details>

<details><summary><strong>Qf4i</strong> — 1 reversed pairs, 18 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P002 = P004 > P001 = P012 > P005 = P009 = P010 > P000 = P007 = P008 = P011 = P014 > P015 > P006 = P013 > P003`

New order above 1%: `P002 = P004 = P012 > P000 = P001 = P009 = P010 > P005 = P007 = P008 = P011 = P014 > P015 > P006 = P013 > P003`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Qf4i/Qf4i_0011.png" width="150" alt="Qf4i P000">](images/Qf4i/Qf4i_0011.png) | 6% | 7% | 4 → 2 | Reversal with P005<br>Tie changed with P001, P007, P008, P009, P010, P011, P014 |
| P001 | [<img src="images/Qf4i/Qf4i_0006.png" width="150" alt="Qf4i P001">](images/Qf4i/Qf4i_0006.png) | 8% | 7% | 2 → 2 | Tie changed with P000, P009, P010, P012 |
| P002 | [<img src="images/Qf4i/Qf4i_0015.png" width="150" alt="Qf4i P002">](images/Qf4i/Qf4i_0015.png) | 9% | 9% | 1 → 1 | Tie changed with P012 |
| P004 | [<img src="images/Qf4i/Qf4i_0013.png" width="150" alt="Qf4i P004">](images/Qf4i/Qf4i_0013.png) | 9% | 9% | 1 → 1 | Tie changed with P012 |
| P005 | [<img src="images/Qf4i/Qf4i_0018.png" width="150" alt="Qf4i P005">](images/Qf4i/Qf4i_0018.png) | 7% | 6% | 3 → 3 | Reversal with P000<br>Tie changed with P007, P008, P009, P010, P011, P014 |
| P007 | [<img src="images/Qf4i/Qf4i_0003.png" width="150" alt="Qf4i P007">](images/Qf4i/Qf4i_0003.png) | 6% | 6% | 4 → 3 | Tie changed with P000, P005 |
| P008 | [<img src="images/Qf4i/Qf4i_0012.png" width="150" alt="Qf4i P008">](images/Qf4i/Qf4i_0012.png) | 6% | 6% | 4 → 3 | Tie changed with P000, P005 |
| P009 | [<img src="images/Qf4i/Qf4i_0002.png" width="150" alt="Qf4i P009">](images/Qf4i/Qf4i_0002.png) | 7% | 7% | 3 → 2 | Tie changed with P000, P001, P005 |
| P010 | [<img src="images/Qf4i/Qf4i_0017.png" width="150" alt="Qf4i P010">](images/Qf4i/Qf4i_0017.png) | 7% | 7% | 3 → 2 | Tie changed with P000, P001, P005 |
| P011 | [<img src="images/Qf4i/Qf4i_0014.png" width="150" alt="Qf4i P011">](images/Qf4i/Qf4i_0014.png) | 6% | 6% | 4 → 3 | Tie changed with P000, P005 |
| P012 | [<img src="images/Qf4i/Qf4i_0009.png" width="150" alt="Qf4i P012">](images/Qf4i/Qf4i_0009.png) | 8% | 9% | 2 → 1 | Tie changed with P001, P002, P004 |
| P014 | [<img src="images/Qf4i/Qf4i_0004.png" width="150" alt="Qf4i P014">](images/Qf4i/Qf4i_0004.png) | 6% | 6% | 4 → 3 | Tie changed with P000, P005 |

</details>

<details><summary><strong>Qk1a</strong> — 6 reversed pairs, 9 changed ties; settled 99 → 65 / 100</summary>

Old order above 1%: `P001 > P000 > P005 > P003 = P004 > P009 > P002 = P007 = P008 = P011 > P006 = P013`

New order above 1%: `P001 > P000 > P005 > P003 > P009 > P008`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Qk1a/Qk1a_0013.png" width="150" alt="Qk1a P002">](images/Qk1a/Qk1a_0013.png) | 3% | 1% | 6 → 7 | Reversal with P004<br>Tie changed with P006, P008<br>Dropped to ≤1% |
| P003 | [<img src="images/Qk1a/Qk1a_0001.png" width="150" alt="Qk1a P003">](images/Qk1a/Qk1a_0001.png) | 7% | 5% | 4 → 4 | Tie changed with P004 |
| P004 | [<img src="images/Qk1a/Qk1a_0007.png" width="150" alt="Qk1a P004">](images/Qk1a/Qk1a_0007.png) | 7% | 0% | 4 → — | Reversal with P002, P006, P007, P008, P009, P011<br>Tie changed with P003, P013<br>Dropped to ≤1% |
| P006 | [<img src="images/Qk1a/Qk1a_0020.png" width="150" alt="Qk1a P006">](images/Qk1a/Qk1a_0020.png) | 2% | 1% | 7 → 7 | Reversal with P004<br>Tie changed with P002, P007, P011, P013<br>Dropped to ≤1% |
| P007 | [<img src="images/Qk1a/Qk1a_0008.png" width="150" alt="Qk1a P007">](images/Qk1a/Qk1a_0008.png) | 3% | 1% | 6 → 7 | Reversal with P004<br>Tie changed with P006, P008<br>Dropped to ≤1% |
| P008 | [<img src="images/Qk1a/Qk1a_0004.png" width="150" alt="Qk1a P008">](images/Qk1a/Qk1a_0004.png) | 3% | 2% | 6 → 6 | Reversal with P004<br>Tie changed with P002, P007, P011 |
| P009 | [<img src="images/Qk1a/Qk1a_0016.png" width="150" alt="Qk1a P009">](images/Qk1a/Qk1a_0016.png) | 5% | 3% | 5 → 5 | Reversal with P004 |
| P011 | [<img src="images/Qk1a/Qk1a_0005.png" width="150" alt="Qk1a P011">](images/Qk1a/Qk1a_0005.png) | 3% | 1% | 6 → 7 | Reversal with P004<br>Tie changed with P006, P008<br>Dropped to ≤1% |
| P013 | [<img src="images/Qk1a/Qk1a_0021.png" width="150" alt="Qk1a P013">](images/Qk1a/Qk1a_0021.png) | 2% | 0% | 7 → — | Tie changed with P004, P006<br>Dropped to ≤1% |

</details>

<details><summary><strong>Qk2i</strong> — 1 reversed pairs, 10 changed ties; settled 100 → 99 / 100</summary>

Old order above 1%: `P001 > P002 > P000 > P005 > P003 > P006 > P004 = P007 = P008 = P010 > P009 = P011`

New order above 1%: `P001 > P000 > P002 > P005 > P003 > P006 = P008 > P004 > P007 = P009 = P010 = P011`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Qk2i/Qk2i_0004.png" width="150" alt="Qk2i P000">](images/Qk2i/Qk2i_0004.png) | 12% | 13% | 3 → 2 | Reversal with P002 |
| P002 | [<img src="images/Qk2i/Qk2i_0012.png" width="150" alt="Qk2i P002">](images/Qk2i/Qk2i_0012.png) | 13% | 12% | 2 → 3 | Reversal with P000 |
| P004 | [<img src="images/Qk2i/Qk2i_0005.png" width="150" alt="Qk2i P004">](images/Qk2i/Qk2i_0005.png) | 5% | 5% | 7 → 7 | Tie changed with P007, P008, P010 |
| P006 | [<img src="images/Qk2i/Qk2i_0018.png" width="150" alt="Qk2i P006">](images/Qk2i/Qk2i_0018.png) | 6% | 6% | 6 → 6 | Tie changed with P008 |
| P007 | [<img src="images/Qk2i/Qk2i_0001.png" width="150" alt="Qk2i P007">](images/Qk2i/Qk2i_0001.png) | 5% | 4% | 7 → 8 | Tie changed with P004, P008, P009, P011 |
| P008 | [<img src="images/Qk2i/Qk2i_0003.png" width="150" alt="Qk2i P008">](images/Qk2i/Qk2i_0003.png) | 5% | 6% | 7 → 6 | Tie changed with P004, P006, P007, P010 |
| P009 | [<img src="images/Qk2i/Qk2i_0014.png" width="150" alt="Qk2i P009">](images/Qk2i/Qk2i_0014.png) | 4% | 4% | 8 → 8 | Tie changed with P007, P010 |
| P010 | [<img src="images/Qk2i/Qk2i_0006.png" width="150" alt="Qk2i P010">](images/Qk2i/Qk2i_0006.png) | 5% | 4% | 7 → 8 | Tie changed with P004, P008, P009, P011 |
| P011 | [<img src="images/Qk2i/Qk2i_0019.png" width="150" alt="Qk2i P011">](images/Qk2i/Qk2i_0019.png) | 4% | 4% | 8 → 8 | Tie changed with P007, P010 |

</details>

<details><summary><strong>Qk4a</strong> — 0 reversed pairs, 14 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P007 > P002 = P003 > P000 = P001 > P004 = P005 = P017 > P016 > P009 = P012 = P018 = P023 > P006 = P013 = P020 = P022 > P008 = P010 = P015`

New order above 1%: `P002 = P007 > P003 > P000 = P001 > P004 = P005 = P017 > P016 > P009 = P012 = P013 = P018 = P023 > P006 = P010 = P020 = P022 > P008 = P015`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Qk4a/Qk4a_0009.png" width="150" alt="Qk4a P002">](images/Qk4a/Qk4a_0009.png) | 9% | 9% | 2 → 1 | Tie changed with P003, P007 |
| P003 | [<img src="images/Qk4a/Qk4a_0023.png" width="150" alt="Qk4a P003">](images/Qk4a/Qk4a_0023.png) | 9% | 8% | 2 → 2 | Tie changed with P002 |
| P006 | [<img src="images/Qk4a/Qk4a_0008.png" width="150" alt="Qk4a P006">](images/Qk4a/Qk4a_0008.png) | 3% | 3% | 7 → 7 | Tie changed with P010, P013 |
| P007 | [<img src="images/Qk4a/Qk4a_0007.png" width="150" alt="Qk4a P007">](images/Qk4a/Qk4a_0007.png) | 10% | 9% | 1 → 1 | Tie changed with P002 |
| P008 | [<img src="images/Qk4a/Qk4a_0001.png" width="150" alt="Qk4a P008">](images/Qk4a/Qk4a_0001.png) | 2% | 2% | 8 → 8 | Tie changed with P010 |
| P009 | [<img src="images/Qk4a/Qk4a_0021.png" width="150" alt="Qk4a P009">](images/Qk4a/Qk4a_0021.png) | 4% | 4% | 6 → 6 | Tie changed with P013 |
| P010 | [<img src="images/Qk4a/Qk4a_0027.png" width="150" alt="Qk4a P010">](images/Qk4a/Qk4a_0027.png) | 2% | 3% | 8 → 7 | Tie changed with P006, P008, P015, P020, P022 |
| P012 | [<img src="images/Qk4a/Qk4a_0019.png" width="150" alt="Qk4a P012">](images/Qk4a/Qk4a_0019.png) | 4% | 4% | 6 → 6 | Tie changed with P013 |
| P013 | [<img src="images/Qk4a/Qk4a_0020.png" width="150" alt="Qk4a P013">](images/Qk4a/Qk4a_0020.png) | 3% | 4% | 7 → 6 | Tie changed with P006, P009, P012, P018, P020, P022, P023 |
| P015 | [<img src="images/Qk4a/Qk4a_0016.png" width="150" alt="Qk4a P015">](images/Qk4a/Qk4a_0016.png) | 2% | 2% | 8 → 8 | Tie changed with P010 |
| P018 | [<img src="images/Qk4a/Qk4a_0010.png" width="150" alt="Qk4a P018">](images/Qk4a/Qk4a_0010.png) | 4% | 4% | 6 → 6 | Tie changed with P013 |
| P020 | [<img src="images/Qk4a/Qk4a_0003.png" width="150" alt="Qk4a P020">](images/Qk4a/Qk4a_0003.png) | 3% | 3% | 7 → 7 | Tie changed with P010, P013 |
| P022 | [<img src="images/Qk4a/Qk4a_0018.png" width="150" alt="Qk4a P022">](images/Qk4a/Qk4a_0018.png) | 3% | 3% | 7 → 7 | Tie changed with P010, P013 |
| P023 | [<img src="images/Qk4a/Qk4a_0011.png" width="150" alt="Qk4a P023">](images/Qk4a/Qk4a_0011.png) | 4% | 4% | 6 → 6 | Tie changed with P013 |

</details>

<details><summary><strong>Ql1i</strong> — 0 reversed pairs, 1 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P001 > P000 > P002`

New order above 1%: `P001 > P000 > P002 = P004`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Ql1i/Ql1i_0005.png" width="150" alt="Ql1i P002">](images/Ql1i/Ql1i_0005.png) | 2% | 2% | 3 → 3 | Tie changed with P004 |
| P004 | [<img src="images/Ql1i/Ql1i_0001.png" width="150" alt="Ql1i P004">](images/Ql1i/Ql1i_0001.png) | 1% | 2% | 4 → 3 | Tie changed with P002<br>Entered >1% |

</details>

<details><summary><strong>Ql2a</strong> — 0 reversed pairs, 2 changed ties; settled 100 → 99 / 100</summary>

Old order above 1%: `P003 > P000 = P002 > P001 > P005 = P008`

New order above 1%: `P003 > P000 > P002 > P001 > P005`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Ql2a/Ql2a_0008.png" width="150" alt="Ql2a P000">](images/Ql2a/Ql2a_0008.png) | 24% | 26% | 2 → 2 | Tie changed with P002 |
| P002 | [<img src="images/Ql2a/Ql2a_0009.png" width="150" alt="Ql2a P002">](images/Ql2a/Ql2a_0009.png) | 24% | 21% | 2 → 3 | Tie changed with P000 |
| P005 | [<img src="images/Ql2a/Ql2a_0006.png" width="150" alt="Ql2a P005">](images/Ql2a/Ql2a_0006.png) | 2% | 2% | 4 → 5 | Tie changed with P008 |
| P008 | [<img src="images/Ql2a/Ql2a_0004.png" width="150" alt="Ql2a P008">](images/Ql2a/Ql2a_0004.png) | 2% | 1% | 4 → 6 | Tie changed with P005<br>Dropped to ≤1% |

</details>

<details><summary><strong>Ql4i</strong> — 0 reversed pairs, 3 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P001 > P003 > P005 > P002 = P006 = P007 > P000 > P004`

New order above 1%: `P001 > P003 > P005 > P006 > P002 = P007 > P000 = P004`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Ql4i/Ql4i_0013.png" width="150" alt="Ql4i P000">](images/Ql4i/Ql4i_0013.png) | 9% | 8% | 5 → 6 | Tie changed with P004 |
| P002 | [<img src="images/Ql4i/Ql4i_0021.png" width="150" alt="Ql4i P002">](images/Ql4i/Ql4i_0021.png) | 10% | 10% | 4 → 5 | Tie changed with P006 |
| P004 | [<img src="images/Ql4i/Ql4i_0007.png" width="150" alt="Ql4i P004">](images/Ql4i/Ql4i_0007.png) | 7% | 8% | 6 → 6 | Tie changed with P000 |
| P006 | [<img src="images/Ql4i/Ql4i_0005.png" width="150" alt="Ql4i P006">](images/Ql4i/Ql4i_0005.png) | 10% | 11% | 4 → 4 | Tie changed with P002, P007 |
| P007 | [<img src="images/Ql4i/Ql4i_0004.png" width="150" alt="Ql4i P007">](images/Ql4i/Ql4i_0004.png) | 10% | 10% | 4 → 5 | Tie changed with P006 |

</details>

<details><summary><strong>Rf1a</strong> — 0 reversed pairs, 8 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P001 > P000 > P003 > P004 > P002 > P005 = P006 > P008 > P011 > P007 = P009 = P012 = P013`

New order above 1%: `P001 > P000 > P003 > P002 = P004 > P005 > P006 > P008 > P007 = P011 = P012 > P009 = P013`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Rf1a/Rf1a_0004.png" width="150" alt="Rf1a P002">](images/Rf1a/Rf1a_0004.png) | 7% | 8% | 5 → 4 | Tie changed with P004 |
| P004 | [<img src="images/Rf1a/Rf1a_0022.png" width="150" alt="Rf1a P004">](images/Rf1a/Rf1a_0022.png) | 8% | 8% | 4 → 4 | Tie changed with P002 |
| P005 | [<img src="images/Rf1a/Rf1a_0023.png" width="150" alt="Rf1a P005">](images/Rf1a/Rf1a_0023.png) | 6% | 6% | 6 → 5 | Tie changed with P006 |
| P006 | [<img src="images/Rf1a/Rf1a_0018.png" width="150" alt="Rf1a P006">](images/Rf1a/Rf1a_0018.png) | 6% | 5% | 6 → 6 | Tie changed with P005 |
| P007 | [<img src="images/Rf1a/Rf1a_0021.png" width="150" alt="Rf1a P007">](images/Rf1a/Rf1a_0021.png) | 2% | 3% | 9 → 8 | Tie changed with P009, P011, P013 |
| P009 | [<img src="images/Rf1a/Rf1a_0020.png" width="150" alt="Rf1a P009">](images/Rf1a/Rf1a_0020.png) | 2% | 2% | 9 → 9 | Tie changed with P007, P012 |
| P011 | [<img src="images/Rf1a/Rf1a_0008.png" width="150" alt="Rf1a P011">](images/Rf1a/Rf1a_0008.png) | 3% | 3% | 8 → 8 | Tie changed with P007, P012 |
| P012 | [<img src="images/Rf1a/Rf1a_0003.png" width="150" alt="Rf1a P012">](images/Rf1a/Rf1a_0003.png) | 2% | 3% | 9 → 8 | Tie changed with P009, P011, P013 |
| P013 | [<img src="images/Rf1a/Rf1a_0012.png" width="150" alt="Rf1a P013">](images/Rf1a/Rf1a_0012.png) | 2% | 2% | 9 → 9 | Tie changed with P007, P012 |

</details>

<details><summary><strong>Rf2i</strong> — 0 reversed pairs, 1 changed ties; settled 99 → 100 / 100</summary>

Old order above 1%: `P000 = P001 > P003 > P007 > P002 = P005 > P006 > P004`

New order above 1%: `P000 = P001 > P003 > P007 > P002 > P005 > P006 > P004`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P002 | [<img src="images/Rf2i/Rf2i_0002.png" width="150" alt="Rf2i P002">](images/Rf2i/Rf2i_0002.png) | 9% | 11% | 4 → 4 | Tie changed with P005 |
| P005 | [<img src="images/Rf2i/Rf2i_0004.png" width="150" alt="Rf2i P005">](images/Rf2i/Rf2i_0004.png) | 9% | 8% | 4 → 5 | Tie changed with P002 |

</details>

<details><summary><strong>Rf3a</strong> — 0 reversed pairs, 1 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P001 > P003 > P002 > P000 = P004 > P005 > P007 > P006`

New order above 1%: `P001 > P003 > P002 > P000 > P004 > P005 > P007 > P006`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Rf3a/Rf3a_0014.png" width="150" alt="Rf3a P000">](images/Rf3a/Rf3a_0014.png) | 14% | 14% | 4 → 4 | Tie changed with P004 |
| P004 | [<img src="images/Rf3a/Rf3a_0005.png" width="150" alt="Rf3a P004">](images/Rf3a/Rf3a_0005.png) | 14% | 13% | 4 → 5 | Tie changed with P000 |

</details>

<details><summary><strong>Rf4i</strong> — 0 reversed pairs, 6 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P000 > P001 = P006 > P005 > P002 > P003 > P007 > P009 > P004 = P011 > P010 = P012 > P013 = P015`

New order above 1%: `P000 > P006 > P001 = P005 > P002 > P003 = P007 > P009 > P004 = P011 > P010 = P012 = P015 > P013 > P014`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P001 | [<img src="images/Rf4i/Rf4i_0005.png" width="150" alt="Rf4i P001">](images/Rf4i/Rf4i_0005.png) | 11% | 10% | 2 → 3 | Tie changed with P005, P006 |
| P003 | [<img src="images/Rf4i/Rf4i_0003.png" width="150" alt="Rf4i P003">](images/Rf4i/Rf4i_0003.png) | 8% | 7% | 5 → 5 | Tie changed with P007 |
| P005 | [<img src="images/Rf4i/Rf4i_0012.png" width="150" alt="Rf4i P005">](images/Rf4i/Rf4i_0012.png) | 10% | 10% | 3 → 3 | Tie changed with P001 |
| P006 | [<img src="images/Rf4i/Rf4i_0016.png" width="150" alt="Rf4i P006">](images/Rf4i/Rf4i_0016.png) | 11% | 11% | 2 → 2 | Tie changed with P001 |
| P007 | [<img src="images/Rf4i/Rf4i_0002.png" width="150" alt="Rf4i P007">](images/Rf4i/Rf4i_0002.png) | 7% | 7% | 6 → 5 | Tie changed with P003 |
| P010 | [<img src="images/Rf4i/Rf4i_0008.png" width="150" alt="Rf4i P010">](images/Rf4i/Rf4i_0008.png) | 4% | 4% | 9 → 8 | Tie changed with P015 |
| P012 | [<img src="images/Rf4i/Rf4i_0009.png" width="150" alt="Rf4i P012">](images/Rf4i/Rf4i_0009.png) | 4% | 4% | 9 → 8 | Tie changed with P015 |
| P013 | [<img src="images/Rf4i/Rf4i_0019.png" width="150" alt="Rf4i P013">](images/Rf4i/Rf4i_0019.png) | 3% | 3% | 10 → 9 | Tie changed with P015 |
| P014 | [<img src="images/Rf4i/Rf4i_0010.png" width="150" alt="Rf4i P014">](images/Rf4i/Rf4i_0010.png) | 1% | 2% | 11 → 10 | Entered >1% |
| P015 | [<img src="images/Rf4i/Rf4i_0001.png" width="150" alt="Rf4i P015">](images/Rf4i/Rf4i_0001.png) | 3% | 4% | 10 → 8 | Tie changed with P010, P012, P013 |

</details>

<details><summary><strong>Rk1a</strong> — 5 reversed pairs, 22 changed ties; settled 100 → 97 / 100</summary>

Old order above 1%: `P003 = P004 > P002 = P007 > P000 > P005 > P001 = P006 = P008 = P010 > P009 = P011 = P012 = P013 > P014 = P015 = P019 = P022`

New order above 1%: `P004 > P003 > P002 > P000 = P007 > P005 > P001 = P008 > P006 = P012 = P014 > P009 = P010 = P011 = P013 > P019`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Rk1a/Rk1a_0035.png" width="150" alt="Rk1a P000">](images/Rk1a/Rk1a_0035.png) | 8% | 8% | 3 → 4 | Tie changed with P007 |
| P001 | [<img src="images/Rk1a/Rk1a_0034.png" width="150" alt="Rk1a P001">](images/Rk1a/Rk1a_0034.png) | 4% | 5% | 5 → 6 | Tie changed with P006, P010 |
| P002 | [<img src="images/Rk1a/Rk1a_0007.png" width="150" alt="Rk1a P002">](images/Rk1a/Rk1a_0007.png) | 10% | 10% | 2 → 3 | Tie changed with P007 |
| P003 | [<img src="images/Rk1a/Rk1a_0011.png" width="150" alt="Rk1a P003">](images/Rk1a/Rk1a_0011.png) | 12% | 11% | 1 → 2 | Tie changed with P004 |
| P004 | [<img src="images/Rk1a/Rk1a_0008.png" width="150" alt="Rk1a P004">](images/Rk1a/Rk1a_0008.png) | 12% | 12% | 1 → 1 | Tie changed with P003 |
| P006 | [<img src="images/Rk1a/Rk1a_0023.png" width="150" alt="Rk1a P006">](images/Rk1a/Rk1a_0023.png) | 4% | 4% | 5 → 7 | Tie changed with P001, P008, P010, P012, P014 |
| P007 | [<img src="images/Rk1a/Rk1a_0012.png" width="150" alt="Rk1a P007">](images/Rk1a/Rk1a_0012.png) | 10% | 8% | 2 → 4 | Tie changed with P000, P002 |
| P008 | [<img src="images/Rk1a/Rk1a_0005.png" width="150" alt="Rk1a P008">](images/Rk1a/Rk1a_0005.png) | 4% | 5% | 5 → 6 | Tie changed with P006, P010 |
| P009 | [<img src="images/Rk1a/Rk1a_0006.png" width="150" alt="Rk1a P009">](images/Rk1a/Rk1a_0006.png) | 3% | 3% | 6 → 8 | Reversal with P014<br>Tie changed with P010, P012 |
| P010 | [<img src="images/Rk1a/Rk1a_0036.png" width="150" alt="Rk1a P010">](images/Rk1a/Rk1a_0036.png) | 4% | 3% | 5 → 8 | Reversal with P012, P014<br>Tie changed with P001, P006, P008, P009, P011, P013 |
| P011 | [<img src="images/Rk1a/Rk1a_0027.png" width="150" alt="Rk1a P011">](images/Rk1a/Rk1a_0027.png) | 3% | 3% | 6 → 8 | Reversal with P014<br>Tie changed with P010, P012 |
| P012 | [<img src="images/Rk1a/Rk1a_0037.png" width="150" alt="Rk1a P012">](images/Rk1a/Rk1a_0037.png) | 3% | 4% | 6 → 7 | Reversal with P010<br>Tie changed with P006, P009, P011, P013, P014 |
| P013 | [<img src="images/Rk1a/Rk1a_0028.png" width="150" alt="Rk1a P013">](images/Rk1a/Rk1a_0028.png) | 3% | 3% | 6 → 8 | Reversal with P014<br>Tie changed with P010, P012 |
| P014 | [<img src="images/Rk1a/Rk1a_0014.png" width="150" alt="Rk1a P014">](images/Rk1a/Rk1a_0014.png) | 2% | 4% | 7 → 7 | Reversal with P009, P010, P011, P013<br>Tie changed with P006, P012, P015, P019, P022 |
| P015 | [<img src="images/Rk1a/Rk1a_0013.png" width="150" alt="Rk1a P015">](images/Rk1a/Rk1a_0013.png) | 2% | 1% | 7 → 10 | Tie changed with P014, P019<br>Dropped to ≤1% |
| P019 | [<img src="images/Rk1a/Rk1a_0021.png" width="150" alt="Rk1a P019">](images/Rk1a/Rk1a_0021.png) | 2% | 2% | 7 → 9 | Tie changed with P014, P015, P022 |
| P022 | [<img src="images/Rk1a/Rk1a_0004.png" width="150" alt="Rk1a P022">](images/Rk1a/Rk1a_0004.png) | 2% | 1% | 7 → 10 | Tie changed with P014, P019<br>Dropped to ≤1% |

</details>

<details><summary><strong>Rk2i</strong> — 0 reversed pairs, 5 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P003 > P002 > P001 > P000 > P007 > P004 > P005 > P006 = P008 = P009 > P010 = P011`

New order above 1%: `P003 > P002 > P001 > P000 > P007 > P004 = P005 > P006 = P008 > P009 = P010 = P011`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P004 | [<img src="images/Rk2i/Rk2i_0005.png" width="150" alt="Rk2i P004">](images/Rk2i/Rk2i_0005.png) | 6% | 6% | 6 → 6 | Tie changed with P005 |
| P005 | [<img src="images/Rk2i/Rk2i_0006.png" width="150" alt="Rk2i P005">](images/Rk2i/Rk2i_0006.png) | 5% | 6% | 7 → 6 | Tie changed with P004 |
| P006 | [<img src="images/Rk2i/Rk2i_0010.png" width="150" alt="Rk2i P006">](images/Rk2i/Rk2i_0010.png) | 4% | 4% | 8 → 7 | Tie changed with P009 |
| P008 | [<img src="images/Rk2i/Rk2i_0011.png" width="150" alt="Rk2i P008">](images/Rk2i/Rk2i_0011.png) | 4% | 4% | 8 → 7 | Tie changed with P009 |
| P009 | [<img src="images/Rk2i/Rk2i_0003.png" width="150" alt="Rk2i P009">](images/Rk2i/Rk2i_0003.png) | 4% | 3% | 8 → 8 | Tie changed with P006, P008, P010, P011 |
| P010 | [<img src="images/Rk2i/Rk2i_0012.png" width="150" alt="Rk2i P010">](images/Rk2i/Rk2i_0012.png) | 3% | 3% | 9 → 8 | Tie changed with P009 |
| P011 | [<img src="images/Rk2i/Rk2i_0001.png" width="150" alt="Rk2i P011">](images/Rk2i/Rk2i_0001.png) | 3% | 3% | 9 → 8 | Tie changed with P009 |

</details>

<details><summary><strong>Rk3a</strong> — 0 reversed pairs, 6 changed ties; settled 100 → 96 / 100</summary>

Old order above 1%: `P001 = P003 > P000 = P002 > P004 = P005 > P007 > P006 > P009 > P008 > P013 = P015`

New order above 1%: `P001 > P003 > P002 > P000 = P004 > P005 > P007 > P006 > P009 > P008 = P013`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Rk3a/Rk3a_0021.png" width="150" alt="Rk3a P000">](images/Rk3a/Rk3a_0021.png) | 12% | 11% | 2 → 4 | Tie changed with P002, P004 |
| P001 | [<img src="images/Rk3a/Rk3a_0017.png" width="150" alt="Rk3a P001">](images/Rk3a/Rk3a_0017.png) | 15% | 15% | 1 → 1 | Tie changed with P003 |
| P002 | [<img src="images/Rk3a/Rk3a_0014.png" width="150" alt="Rk3a P002">](images/Rk3a/Rk3a_0014.png) | 12% | 12% | 2 → 3 | Tie changed with P000 |
| P003 | [<img src="images/Rk3a/Rk3a_0006.png" width="150" alt="Rk3a P003">](images/Rk3a/Rk3a_0006.png) | 15% | 13% | 1 → 2 | Tie changed with P001 |
| P004 | [<img src="images/Rk3a/Rk3a_0005.png" width="150" alt="Rk3a P004">](images/Rk3a/Rk3a_0005.png) | 9% | 11% | 3 → 4 | Tie changed with P000, P005 |
| P005 | [<img src="images/Rk3a/Rk3a_0004.png" width="150" alt="Rk3a P005">](images/Rk3a/Rk3a_0004.png) | 9% | 9% | 3 → 5 | Tie changed with P004 |
| P008 | [<img src="images/Rk3a/Rk3a_0019.png" width="150" alt="Rk3a P008">](images/Rk3a/Rk3a_0019.png) | 3% | 2% | 7 → 9 | Tie changed with P013 |
| P013 | [<img src="images/Rk3a/Rk3a_0009.png" width="150" alt="Rk3a P013">](images/Rk3a/Rk3a_0009.png) | 2% | 2% | 8 → 9 | Tie changed with P008, P015 |
| P015 | [<img src="images/Rk3a/Rk3a_0007.png" width="150" alt="Rk3a P015">](images/Rk3a/Rk3a_0007.png) | 2% | 1% | 8 → 10 | Tie changed with P013<br>Dropped to ≤1% |

</details>

<details><summary><strong>Rk4i</strong> — 1 reversed pairs, 19 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P003 = P007 > P002 = P009 > P000 = P001 = P004 = P005 = P006 = P008 = P011 > P010 > P012 > P021`

New order above 1%: `P003 > P002 = P007 = P009 > P001 > P000 = P004 = P005 = P006 = P008 = P010 > P011 > P012 > P021`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P000 | [<img src="images/Rk4i/Rk4i_0021.png" width="150" alt="Rk4i P000">](images/Rk4i/Rk4i_0021.png) | 6% | 6% | 3 → 4 | Tie changed with P001, P010, P011 |
| P001 | [<img src="images/Rk4i/Rk4i_0010.png" width="150" alt="Rk4i P001">](images/Rk4i/Rk4i_0010.png) | 6% | 7% | 3 → 3 | Tie changed with P000, P004, P005, P006, P008, P011 |
| P002 | [<img src="images/Rk4i/Rk4i_0013.png" width="150" alt="Rk4i P002">](images/Rk4i/Rk4i_0013.png) | 10% | 10% | 2 → 2 | Tie changed with P007 |
| P003 | [<img src="images/Rk4i/Rk4i_0008.png" width="150" alt="Rk4i P003">](images/Rk4i/Rk4i_0008.png) | 11% | 11% | 1 → 1 | Tie changed with P007 |
| P004 | [<img src="images/Rk4i/Rk4i_0015.png" width="150" alt="Rk4i P004">](images/Rk4i/Rk4i_0015.png) | 6% | 6% | 3 → 4 | Tie changed with P001, P010, P011 |
| P005 | [<img src="images/Rk4i/Rk4i_0023.png" width="150" alt="Rk4i P005">](images/Rk4i/Rk4i_0023.png) | 6% | 6% | 3 → 4 | Tie changed with P001, P010, P011 |
| P006 | [<img src="images/Rk4i/Rk4i_0003.png" width="150" alt="Rk4i P006">](images/Rk4i/Rk4i_0003.png) | 6% | 6% | 3 → 4 | Tie changed with P001, P010, P011 |
| P007 | [<img src="images/Rk4i/Rk4i_0005.png" width="150" alt="Rk4i P007">](images/Rk4i/Rk4i_0005.png) | 11% | 10% | 1 → 2 | Tie changed with P002, P003, P009 |
| P008 | [<img src="images/Rk4i/Rk4i_0012.png" width="150" alt="Rk4i P008">](images/Rk4i/Rk4i_0012.png) | 6% | 6% | 3 → 4 | Tie changed with P001, P010, P011 |
| P009 | [<img src="images/Rk4i/Rk4i_0017.png" width="150" alt="Rk4i P009">](images/Rk4i/Rk4i_0017.png) | 10% | 10% | 2 → 2 | Tie changed with P007 |
| P010 | [<img src="images/Rk4i/Rk4i_0009.png" width="150" alt="Rk4i P010">](images/Rk4i/Rk4i_0009.png) | 5% | 6% | 4 → 4 | Reversal with P011<br>Tie changed with P000, P004, P005, P006, P008 |
| P011 | [<img src="images/Rk4i/Rk4i_0007.png" width="150" alt="Rk4i P011">](images/Rk4i/Rk4i_0007.png) | 6% | 5% | 3 → 5 | Reversal with P010<br>Tie changed with P000, P001, P004, P005, P006, P008 |

</details>

<details><summary><strong>Rl1a</strong> — 0 reversed pairs, 0 changed ties; settled 100 → 95 / 100</summary>

Old order above 1%: `P001 > P000 > P002 > P003 > P009 > P006`

New order above 1%: `P001 > P000 > P002 > P003`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P006 | [<img src="images/Rl1a/Rl1a_0013.png" width="150" alt="Rl1a P006">](images/Rl1a/Rl1a_0013.png) | 2% | 0% | 6 → — | Dropped to ≤1% |
| P009 | [<img src="images/Rl1a/Rl1a_0030.png" width="150" alt="Rl1a P009">](images/Rl1a/Rl1a_0030.png) | 3% | 1% | 5 → 5 | Dropped to ≤1% |

</details>

<details><summary><strong>Rl2i</strong> — 0 reversed pairs, 0 changed ties; settled 99 → 99 / 100</summary>

Old order above 1%: `P001 > P000 > P002 > P003 > P004 > P011`

New order above 1%: `P001 > P000 > P002 > P003 > P004 > P011`

No matched reference pose has an ordering or frequency-cutoff change.


</details>

<details><summary><strong>Rl3a</strong> — 0 reversed pairs, 1 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P001 > P003 > P000 > P002 > P005 > P004 = P009`

New order above 1%: `P001 > P003 > P000 > P002 > P005 > P009`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P004 | [<img src="images/Rl3a/Rl3a_0003.png" width="150" alt="Rl3a P004">](images/Rl3a/Rl3a_0003.png) | 2% | 1% | 6 → 7 | Tie changed with P009<br>Dropped to ≤1% |
| P009 | [<img src="images/Rl3a/Rl3a_0008.png" width="150" alt="Rl3a P009">](images/Rl3a/Rl3a_0008.png) | 2% | 2% | 6 → 6 | Tie changed with P004 |

</details>

<details><summary><strong>Rl4i</strong> — 0 reversed pairs, 2 changed ties; settled 100 → 100 / 100</summary>

Old order above 1%: `P001 > P002 > P003 > P000 > P005 = P007 > P004 = P006`

New order above 1%: `P001 > P002 > P003 > P000 > P007 > P005 > P004 > P006`

| Fixed old pose | Saved orientation | Old incidence | New incidence | Rank old → new | Change |
| --- | --- | ---: | ---: | --- | --- |
| P004 | [<img src="images/Rl4i/Rl4i_0011.png" width="150" alt="Rl4i P004">](images/Rl4i/Rl4i_0011.png) | 6% | 6% | 6 → 7 | Tie changed with P006 |
| P005 | [<img src="images/Rl4i/Rl4i_0018.png" width="150" alt="Rl4i P005">](images/Rl4i/Rl4i_0018.png) | 7% | 7% | 5 → 6 | Tie changed with P007 |
| P006 | [<img src="images/Rl4i/Rl4i_0012.png" width="150" alt="Rl4i P006">](images/Rl4i/Rl4i_0012.png) | 6% | 5% | 6 → 8 | Tie changed with P004 |
| P007 | [<img src="images/Rl4i/Rl4i_0019.png" width="150" alt="Rl4i P007">](images/Rl4i/Rl4i_0019.png) | 7% | 9% | 5 → 5 | Tie changed with P005 |

</details>
