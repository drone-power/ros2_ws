#!/usr/bin/env python3
import csv
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator


def read_log(path):
    with open(path, "r", newline="") as f:
        reader = csv.reader(f, delimiter=";")
        rows = list(reader)

    if not rows:
        raise ValueError("CSV is empty")

    header = [h.strip() for h in rows[0] if h.strip() != ""]
    data = {name: [] for name in header}

    for row in rows[1:]:
        if not row or all(c.strip() == "" for c in row):
            continue
        values = [c.strip() for c in row]
        values = values[:len(header)]
        for name, val in zip(header, values):
            if val.lower() == "nan" or val == "":
                data[name].append(np.nan)
            else:
                data[name].append(float(val))

    for name in data:
        data[name] = np.array(data[name], dtype=float)

    return data


def main():
    csv_path = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/ros2_ws/logs/log.csv")
    out_dir = os.path.expanduser("~/ros2_ws/plots")
    os.makedirs(out_dir, exist_ok=True)

    data = read_log(csv_path)
    t = data["t"]

    fig, axes = plt.subplots(3, 1, figsize=(12, 9), sharex=True)

    axes[0].plot(t, data["height"], label="height (true)", color="blue")
    if "sensor_height" in data:
        axes[0].plot(t, data["sensor_height"], label="sensor_height (meas)", color="orange", alpha=0.8)
    axes[0].set_ylabel("Height, m")
    ax = axes[0]
    ax.xaxis.set_minor_locator(AutoMinorLocator(5))
    ax.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax.grid(True, which="major", alpha=0.6)
    ax.grid(True, which="minor", alpha=0.3, linestyle=":")
    axes[0].legend()

    axes[1].plot(t, data["velocity"], label="velocity (true)", color="green")
    if "sensor_velocity" in data:
        axes[1].plot(t, data["sensor_velocity"], label="sensor_velocity (meas)", color="red", alpha=0.8)
    axes[1].set_ylabel("Velocity, m/s")
    ax = axes[1]
    ax.xaxis.set_minor_locator(AutoMinorLocator(5))
    ax.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax.grid(True, which="major", alpha=0.6)
    ax.grid(True, which="minor", alpha=0.3, linestyle=":")
    axes[1].legend()

    axes[2].plot(t, data["force"], label="force (PID output)", color="purple")
    axes[2].set_xlabel("Time, s")
    axes[2].set_ylabel("Force, N")
    ax = axes[2]
    ax.xaxis.set_minor_locator(AutoMinorLocator(5))
    ax.yaxis.set_minor_locator(AutoMinorLocator(5))
    ax.grid(True, which="major", alpha=0.6)
    ax.grid(True, which="minor", alpha=0.3, linestyle=":")
    axes[2].legend()

    fig.suptitle("1D drone control simulation")
    fig.tight_layout()

    out_path = os.path.join(out_dir, "sim_plot.png")
    fig.savefig(out_path, dpi=300)
    plt.close(fig)

    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()