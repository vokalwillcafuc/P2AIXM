# Historical cases in Table 7 and Section 4.5

These CSV files summarise three selected examples from the P2AIXM 0.3 research runs. They support an offline recount of archived results. The original notices, charts, logs, mapping plans and XML remain outside this release. A reader can check the reported comparisons here. Repeating the historical conversion or validating the original XML would require those separate materials.

Run the following command from the repository root. It uses only the Python standard library and writes no files.

```sh
python historical/check.py
```

| Case | Full input row in Table 7 | Feature and time pairs | XML paths |
| --- | ---: | ---: | ---: |
| D1 · KATL runway 10/28 | 1 | 27 | 16 |
| D2 · R-4201B activation | 6 | 8 | 10 |
| D3 · KATL HFW service for direction 08L | 9 | 7 | 19 |
| Total | | 42 | 45 |

**HFW scope.** Service-level mapping only. The HFW status describes the navigation service. The equipment links describe its composition. The results establish no operating state for any component. These illustrative checks cannot establish full Digital NOTAM scenario or Event Extension conformance, compliance with all business rules, or independent operational accuracy. Do not use these data for navigation or flight operations.

## Reading the files

- [conditions.csv](conditions.csv) follows Table 7. Rows 1–11 comprise three full inputs and eight subsets. Rows 12–17 contain constructed changes, corresponding to the asterisks in the table. The case and condition codes come from the archive. The input and result labels summarise the cases in English. For D1, `none` means no source was withheld. A zero event count can coexist with baseline XML. Blank interval fields indicate that no event was generated. A blank XSD result means there was no XML to check. Pending items may concern other properties. For example, the full runway input left one distance item unresolved while supporting the closure.
- [feature_times.csv](feature_times.csv) gives the expected state, internal query result and XML readback for each selected instant with full input. The three runway features share nine instants each. The airspace checks span midnight. All times use UTC. The checker applies each archived interval with an inclusive start and exclusive end. `UNKNOWN` means the selected evidence establishes no state at that instant. It cannot establish that the runway was open, the airspace inactive or the service available.
- [paths.csv](paths.csv) contains the 45 recorded XPath checks for the three full inputs. Each row counts one XML path within a case, even if it refers to two mapping plans. The original check required a single matching XML node and at least one plan. Every referenced plan had to contain a source and a fragment identifier. The labels in `plan_refs` replace original identifiers in order of first appearance within each case. The same label denotes the same plan. The public checker verifies unique paths, case-specific references, counts and archived flags. It cannot resolve the paths against the original XML or recover the underlying source evidence.

## How the tables were assembled

The condition counts and intervals come from the archived source contribution results. The time comparisons combine 34 runway and HFW checks with eight airspace checks. The path list includes only the runway, airspace and navigation service cases. DONLON paths are excluded. The three full-input rows supply the expected path counts. Summing paths across all 17 conditions would count repeated variants of the same examples.

The script compares the three archived state columns with each other and with the recorded intervals. It checks the cancellation effect and the number of observations per feature. For example, removing the cancellation extends the recorded closure by ten minutes. The 42 agreements and 45 successful path checks describe these selected outputs under the original rules. Neither figure estimates performance on independent cases.
