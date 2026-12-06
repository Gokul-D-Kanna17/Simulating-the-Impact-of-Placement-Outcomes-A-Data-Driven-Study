# Campus Placement: Backlog What-If Simulation

How sensitive is the overall campus placement rate to the share of students with academic backlogs? This project reconstructs the observed placement rate from two student groups and then changes their relative sizes. It is a transparent **scenario analysis**, not a prediction of what a backlog-clearance programme would achieve.

**Key result:** In the analysed sample, 471 of 956 records are marked placed (49.27%). Under the notebook's assumption that records moved out of the backlog group take on the observed no-backlog group's placement rate, halving backlog prevalence gives a **61.02% scenario rate**. The 11.75 percentage-point difference follows from that assumption; it is not an observed intervention effect.

![Observed placement rate and deterministic scenario estimates at 0–50% relative backlog reduction](results/placement_scenarios.svg)

## What is being compared?

| Observed group | Records | Placed | Placement rate |
| --- | ---: | ---: | ---: |
| With backlogs | 317 | 6 | 1.89% |
| Without backlogs | 639 | 465 | 72.77% |
| Analysed sample | 956 | 471 | 49.27% |

The analysis starts with 990 available records. The original notebook excludes the serial number, converts marks below 10 using a 9.5 multiplier, caps marks above 100 and drops repeated rows across the remaining fields. The cleaned sample contains 956 records. Identical records are not proof of duplicate people; the reproduction follows the original rule for comparability.

The project varies backlog prevalence from 0% to 50% **relative to the observed prevalence**, not by 50 percentage points. At the endpoint, the share with backlogs falls from 33.16% to 16.58%. No student-level outcomes are changed or predicted. See the [scenario table](results/scenario_estimates.csv) for each step.

## Methods and checks

- [Methodology](docs/methodology.md): the weighted-rate calculation, its assumptions, and an alternative scenario for students assumed to move between groups.
- [Reproducibility and validation](docs/validation.md): the original result check, the notebook's execution-order issue, and the limits of the verification.
- [Original notebook](DPA%20Project%20Gokul%20Final%20Report.ipynb) and [original report](docs/What%20if%20Analysis%20Report.pdf): preserved for historical context.

This study answers a different question from the separate Campus Placement Predictions project. It changes the group mix to explore aggregate rates; it does not fit a classifier, estimate a causal effect, or recommend decisions about individuals.

## Reproduce the results

Use Python 3.12 in a virtual environment. From the repository root:

```bash
python -m pip install -r requirements-analysis.txt
python analysis/reproduce_scenarios.py --output-dir results
python -m unittest discover -s tests -v
```

The runner uses the repository's existing input snapshot and produces aggregate results only. The original notebook and its dependency file are still included, but they are not needed for this command-line reproduction.

## Repository map

| Path | Contents |
| --- | --- |
| `analysis/` | Scenario calculation and chart generation |
| `docs/` | Original report, methodology, and verification notes |
| `results/` | Aggregate scenario table and figure |
| `tests/` | Checks against known calculations and the saved notebook values |
| `data/` | Existing input snapshot |

**Author:** Gokul Kanna Durairaj
