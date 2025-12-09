#!/usr/bin/env python3
"""
Figure generation script for the paper.

This script loads data from ../data/ and generates figures in ../figures/
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Configure paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
FIGURES_DIR = PROJECT_ROOT / "figures"

# Configure matplotlib for publication-quality figures
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.labelsize": 10,
    "axes.titlesize": 11,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "figure.figsize": (6, 4),
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})


def example_figure():
    """Generate an example figure (delete when implementing real figures)."""
    fig, ax = plt.subplots()

    # Example data
    x = [1, 2, 3, 4, 5]
    y = [2, 4, 6, 8, 10]

    ax.plot(x, y, marker="o", label="Example data")
    ax.set_xlabel("X Label")
    ax.set_ylabel("Y Label")
    ax.set_title("Example Figure")
    ax.legend()

    fig.savefig(FIGURES_DIR / "example_figure.pdf")
    fig.savefig(FIGURES_DIR / "example_figure.png")
    plt.close(fig)
    print("Generated: example_figure.pdf")


def main():
    """Generate all figures for the paper."""
    # Ensure output directory exists
    FIGURES_DIR.mkdir(exist_ok=True)

    # Generate each figure
    example_figure()

    print(f"\nAll figures saved to: {FIGURES_DIR}")


if __name__ == "__main__":
    main()
