# Validation and reproducibility notes

| Check | Result |
| --- | --- |
| Input snapshot | The two existing copies of the input CSV are byte-identical. The runner defaults to the copy under `data/`. |
| Sample accounting | 990 input rows; 34 repeated rows removed after dropping the serial number and preprocessing the marks; 956 records remain. |
| Baseline identity | The group-weighted placement fraction equals 471 / 956. A zero-reduction scenario returns the baseline. |
| Historical table | All six values reproduce the original notebook's displayed table to two decimal places. |
| Grade conversion sensitivity | Skipping the original grade conversion leaves the cleaned sample size, group totals and projected rates unchanged for this snapshot. Marks are not model inputs, but they are used when identifying repeated rows. |
| Scenario arithmetic | Unit tests cover baseline and endpoint behaviour, an alternative moved-group rate, invalid inputs, and the historical six-row table. |

## Notebook execution order

In the original notebook, the results-table cell reads `reduction_rates` and `placement_rates` before the following cell defines them. Saved outputs may reflect a different execution order than a fresh run. The standalone calculation defines these inputs before producing the table and figure; the original notebook and its outputs remain unchanged.

## What was not verified

The standalone analysis was run on Python 3.12 with the versions in `requirements-analysis.txt`. This validates the scenario arithmetic against the existing CSV and saved table; it is not an independent verification of the data collection, original exploratory figures, student identity, or a full rerun of the historical notebook. The results are descriptive for this sample and do not establish impact, external validity, or fairness.
