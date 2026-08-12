from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from pycbc.inference.io import loadfile


mpl.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["Times New Roman", "DejaVu Serif"],
        "mathtext.fontset": "stix",
        "font.size": 16,
        "axes.labelsize": 16,
        "axes.titlesize": 16,
        "legend.fontsize": 16,
        "xtick.labelsize": 12,
        "ytick.labelsize": 12,
        "axes.linewidth": 1.1,
        "lines.linewidth": 1.2,
    }
)

repo_dir = Path(__file__).resolve().parent
data_dir = repo_dir / "data"
figure_dir = repo_dir / "figures"


def plot_b_summary():
    cases = [
        ("TianQin", 0.0, "tq_gw231123_ecc_dip_0_full_trim.hdf"),
        ("TianQin", 0.1, "tq_gw231123_ecc_dip_01_full_trim.hdf"),
        ("LISA", 0.0, "lisa_gw231123_ecc_dip_0_full_trim.hdf"),
        ("LISA", 0.1, "lisa_gw231123_ecc_dip_01_full_trim.hdf"),
        ("TianQin+LISA", 0.0, "net_gw231123_ecc_dip_0_full_trim.hdf"),
        ("TianQin+LISA", 0.1, "net_gw231123_ecc_dip_01_full_trim.hdf"),
    ]
    x_positions = {
        ("TianQin", 0.0): 0,
        ("TianQin", 0.1): 1,
        ("LISA", 0.0): 2,
        ("LISA", 0.1): 3,
        ("TianQin+LISA", 0.0): 4,
        ("TianQin+LISA", 0.1): 5,
    }
    styles = {
        0.0: {"color": "#0072B2", "label": "$e_{0.01\\mathrm{Hz}}=0$"},
        0.1: {"color": "#D55E00", "label": "$e_{0.01\\mathrm{Hz}}=0.1$"},
    }

    results = []
    for detector, eccentricity, filename in cases:
        with loadfile(str(data_dir / filename), "r") as fp:
            b = fp.read_raw_samples(["b"])["b"]
        q05, median, q95 = np.quantile(b, [0.05, 0.5, 0.95])
        results.append(
            {
                "eccentricity": eccentricity,
                "x": x_positions[(detector, eccentricity)],
                "upper_limit": np.quantile(np.abs(b), 0.90),
                "median": median,
                "q05": q05,
                "q95": q95,
            }
        )

    fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(6, 8))
    ymax = 1e-7
    for eccentricity in [0.0, 0.1]:
        subset = [
            result
            for result in results
            if np.isclose(result["eccentricity"], eccentricity)
        ]
        x = np.array([result["x"] for result in subset])
        upper_limit = np.array([result["upper_limit"] for result in subset])
        median = np.array([result["median"] for result in subset])
        q05 = np.array([result["q05"] for result in subset])
        q95 = np.array([result["q95"] for result in subset])
        style = styles[eccentricity]

        markerline, stemlines, _ = ax1.stem(
            x,
            upper_limit,
            linefmt="-",
            markerfmt="o",
            basefmt=" ",
            label=style["label"],
        )
        plt.setp(markerline, color=style["color"], markersize=7)
        plt.setp(stemlines, color=style["color"], linewidth=1.8, alpha=0.9)

        ax2.errorbar(
            x,
            median,
            yerr=np.vstack([median - q05, q95 - median]),
            fmt="o",
            color=style["color"],
            capsize=4,
            linewidth=1.8,
            markersize=7,
            label=style["label"],
        )
        for position in x[q95 > ymax]:
            ax2.plot(
                position,
                ymax * 0.96,
                "^",
                color=style["color"],
                markersize=7,
            )

    ax1.set_ylabel("$|b|$ 90% upper limit")
    ax1.legend(loc="upper left")
    ax1.set_yscale("log")
    ax1.set_ylim(1e-8, None)
    ax2.axhline(0.0, linestyle="--", linewidth=1.2, color="r")
    ax2.set_ylabel("$b$")
    ax2.set_xticks([0.5, 2.5, 4.5])
    ax2.set_xticklabels(["TianQin", "LISA", "TianQin+LISA"])
    ax2.set_ylim(None, ymax)

    for separator in [1.5, 3.5]:
        ax1.axvline(separator, linewidth=0.8, alpha=0.3, color="0.5")
        ax2.axvline(separator, linewidth=0.8, alpha=0.3, color="0.5")

    figure_dir.mkdir(exist_ok=True)
    fig.tight_layout()
    fig.savefig(figure_dir / "gw231123_b_summary.pdf")
    plt.close(fig)


if __name__ == "__main__":
    plot_b_summary()
