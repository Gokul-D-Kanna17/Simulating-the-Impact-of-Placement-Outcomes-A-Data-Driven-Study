# Model definition and assumptions

## Target quantity

The project uses the binary indicators *has a backlog* and *was placed*. It describes the placement rate in the available cohort, then asks what that rate would be under a specified change in the share of records with backlogs. The model is a deterministic weighted average; it does not estimate individual probabilities or sample future cohorts.

## Two-group mixture

Let:

- `b` be the observed fraction of records with backlogs, 317 / 956.
- `p1` be the placement rate among records with backlogs, 6 / 317.
- `p0` be the placement rate among records without backlogs, 465 / 639.
- `r` be the relative reduction in backlog prevalence, between 0 and 1.

The observed placement fraction is:

```text
P(observed) = b × p1 + (1 − b) × p0
```

The original scenario sets the remaining backlog share to `b × (1 − r)` and keeps the two observed placement rates fixed:

```text
P(r) = b × (1 − r) × p1 + [1 − b × (1 − r)] × p0
     = P(observed) + b × r × (p0 − p1)
```

This is why the chart is a straight line. The linear relationship is imposed by the specification; it is not evidence that the effect of an intervention would be linear. A relative 10% reduction changes backlog prevalence by about 3.32 percentage points and changes the projected placement rate by 2.35 percentage points in this model.

## Sensitivity to the placement rate of the moved group

The original calculation implicitly assigns the observed no-backlog placement rate to the share transferred out of the backlog group. That assumption matters more than the mechanics of the calculation. If transferred records instead receive a rate `q`, then the scenario is:

```text
P(r, q) = P(observed) + b × r × (q − p1)
```

At a 50% relative reduction, holding every other input fixed:

| Assumed placement rate for moved records | Overall placement scenario |
| --- | ---: |
| Same as observed with backlogs (`q = p1`) | 49.27% |
| Halfway between the two observed group rates | 55.14% |
| Same as observed without backlogs (`q = p0`, original notebook) | 61.02% |

These are alternatives under specified assumptions, **not** confidence bounds or estimated effects. No causal adjustment is made for academic performance, hiring eligibility, prior experience, degree programme or other differences between the groups. No timing information is used to establish whether a backlog preceded a specific placement decision.
