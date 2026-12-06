"""Recompute the original aggregate backlog scenarios without a notebook session."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
FIELDS = ["Stream", "Current Degree", "10th%", "12th%", "UG%",
          "Backlog", "Work Experience ", "Placement Status"]
MARKS = ["10th%", "12th%", "UG%"]
RATES = np.arange(6, dtype=float) / 10


def prepare(path, recode_marks=True):
    """Match the notebook's fields, grade conversion and row deduplication."""
    raw = pd.read_csv(path)
    missing = set(FIELDS) - set(raw.columns)
    if missing:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")
    frame = raw[FIELDS].copy()  # Exclude the record serial number.
    if frame.isna().any().any():
        raise ValueError("This reproduction requires complete records.")
    for column in MARKS:
        frame[column] = pd.to_numeric(frame[column], errors="raise")
        if not np.isfinite(frame[column]).all():
            raise ValueError(f"Non-finite marks in {column}.")
        if recode_marks:
            frame[column] = frame[column].mask(frame[column] < 10, frame[column] * 9.5)
            frame[column] = frame[column].clip(upper=100)
    if set(frame["Backlog"]) != {"Yes", "No"}:
        raise ValueError("Backlog must include both Yes and No.")
    if set(frame["Placement Status"]) != {"Placed", "Not Placed"}:
        raise ValueError("Placement status must include Placed and Not Placed.")
    return len(raw), frame.drop_duplicates()


def project(observed, backlog_share, rate_with, rate_without, reduction, mover_rate=None):
    """Shift a fraction of the backlog group; return the scenario placement share."""
    if mover_rate is None:
        mover_rate = rate_without
    values = (observed, backlog_share, rate_with, rate_without, reduction, mover_rate)
    if not all(np.isfinite(v) and 0 <= v <= 1 for v in values):
        raise ValueError("All shares must be finite and between 0 and 1.")
    if not np.isclose(observed, backlog_share * rate_with + (1 - backlog_share) * rate_without):
        raise ValueError("Observed placement must match the two-group weighted mean.")
    return observed + backlog_share * reduction * (mover_rate - rate_with)


def summaries(frame):
    """Calculate observed group counts and the six original scenario estimates."""
    backlog = frame["Backlog"].eq("Yes")
    placed = frame["Placement Status"].eq("Placed")
    if len(frame) == 0 or not backlog.any() or backlog.all():
        raise ValueError("Both backlog groups need at least one record.")
    observed = float(placed.mean())
    share = float(backlog.mean())
    with_rate = float(placed[backlog].mean())
    without_rate = float(placed[~backlog].mean())
    group = {
        "with_backlogs": (int(backlog.sum()), int(placed[backlog].sum()), with_rate),
        "without_backlogs": (int((~backlog).sum()), int(placed[~backlog].sum()), without_rate),
    }
    estimated = np.array([project(observed, share, with_rate, without_rate, r) for r in RATES])
    table = pd.DataFrame({
        "relative_backlog_reduction_pct": 100 * RATES,
        "remaining_backlog_share_pct": 100 * share * (1 - RATES),
        "projected_placement_pct": 100 * estimated,
        "difference_from_observed_pp": 100 * (estimated - observed),
    })
    return group, table


def draw(table, destination):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["svg.hashsalt"] = "placement-scenarios"
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    x = table["relative_backlog_reduction_pct"]
    y = table["projected_placement_pct"]
    ax.plot(x, y, marker="o", color="#285d7a", linewidth=2)
    ax.axhline(y.iloc[0], color="#7b8791", linestyle="--", linewidth=1)
    ax.set(title="Placement rates under the backlog-reduction assumptions",
           xlabel="Relative reduction in backlog prevalence (%)",
           ylabel="Placement rate (%)", xticks=x, ylim=(46, 64))
    ax.annotate(f"Observed: {y.iloc[0]:.2f}%", (0, y.iloc[0]), xytext=(8, -16),
                textcoords="offset points")
    ax.annotate(f"{y.iloc[-1]:.2f}%", (50, y.iloc[-1]), xytext=(-8, 8),
                ha="right", textcoords="offset points")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", alpha=.2)
    fig.savefig(destination, metadata={"Date": None, "Description":
                "Deterministic scenario estimates; not measured intervention effects."})
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=ROOT / "data" / "Student_records.csv")
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    raw, frame = prepare(args.data)
    group, table = summaries(frame)
    print(f"Records: {raw} raw; {len(frame)} after preprocessing.")
    for name, (total, placed, rate) in group.items():
        print(f"{name}: {placed}/{total} placed ({100 * rate:.2f}%).")
    print(table.to_string(index=False, float_format=lambda x: f"{x:.2f}"))
    if args.output_dir:
        args.output_dir.mkdir(parents=True, exist_ok=True)
        table.to_csv(args.output_dir / "scenario_estimates.csv", index=False, float_format="%.6f")
        draw(table, args.output_dir / "placement_scenarios.svg")


if __name__ == "__main__":
    main()
