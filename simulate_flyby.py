"""Illustrate time-step sensitivity with a standalone Mercury-like flyby."""
import csv
from math import hypot
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.ticker import MaxNLocator, NullFormatter

MU_KM3_S2 = 22_000.0
RADIUS_KM = 2_440.0
INITIAL_POSITION_KM = (-30_000.0, 5_000.0)
INITIAL_VELOCITY_KM_S = (4.2, 0.0)
DURATION_S = 18_000
TIME_STEPS_S = (300, 120, 30, 5)
OUTPUT_DIR = Path(__file__).resolve().parent


def acceleration(x, y):
    factor = -MU_KM3_S2 / hypot(x, y) ** 3
    return factor * x, factor * y


def trajectory(step):
    x, y = INITIAL_POSITION_KM
    vx, vy = INITIAL_VELOCITY_KM_S
    ax, ay = acceleration(x, y)
    positions = [(x, y)]
    for _ in range(DURATION_S // step):
        x += vx * step + 0.5 * ax * step**2
        y += vy * step + 0.5 * ay * step**2
        next_ax, next_ay = acceleration(x, y)
        vx += 0.5 * (ax + next_ax) * step
        vy += 0.5 * (ay + next_ay) * step
        ax, ay = next_ax, next_ay
        positions.append((x, y))
    return positions


def main():
    runs = [trajectory(step) for step in TIME_STEPS_S]
    minimums = [min(hypot(*point) for point in run) - RADIUS_KM for run in runs]
    reference = minimums[-1]
    OUTPUT_DIR.mkdir(exist_ok=True)
    with (OUTPUT_DIR / "time-step-comparison.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["time_step_s", "minimum_sampled_altitude_km", "difference_from_finest_run_km"])
        for step, altitude in zip(TIME_STEPS_S, minimums):
            writer.writerow([step, f"{altitude:.3f}", f"{altitude - reference:.3f}"])

    fig, (path_axis, error_axis) = plt.subplots(1, 2, figsize=(10, 4.4), layout="constrained")
    finest = runs[-1]
    path_axis.plot(*zip(*finest), color="#2f705b", label=f"{TIME_STEPS_S[-1]} s trajectory")
    path_axis.add_patch(Circle((0, 0), RADIUS_KM, color="#10231c"))
    closest = min(finest, key=lambda point: hypot(*point))
    path_axis.scatter(*closest, color="#f08c45", zorder=3, label=f"{reference:,.1f} km altitude")
    path_axis.set(aspect="equal", xlabel="x (km)", ylabel="y (km)", title="Illustrative trajectory")
    path_axis.xaxis.set_major_locator(MaxNLocator(5))
    path_axis.legend()
    error_axis.plot(TIME_STEPS_S, [value - reference for value in minimums], "o-", color="#2f705b")
    error_axis.set(xscale="log", xlabel="Time step (s)", ylabel="Difference from finest run (km)",
                   title="Sensitivity of closest approach")
    error_axis.set_xticks(TIME_STEPS_S, [str(step) for step in TIME_STEPS_S])
    error_axis.xaxis.set_minor_formatter(NullFormatter())
    error_axis.grid(alpha=0.25)
    fig.suptitle("Mercury-like flyby demonstration")
    fig.savefig(OUTPUT_DIR / "flyby-demo.png", dpi=160)
    plt.close(fig)
    print(f"Finest step: {TIME_STEPS_S[-1]} s; minimum sampled altitude: {reference:.3f} km")


if __name__ == "__main__":
    main()
