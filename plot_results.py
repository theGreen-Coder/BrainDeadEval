#!/usr/bin/env python3
"""
Plot Results — plot pass@1 vs model size for GigaBrainEval / BrainDead.

Takes a manifest file listing models with their parameter sizes and
result files. Produces a plot with one line per difficulty level.

Manifest format (JSON):
    {
        "dataset": "gigabraineval",
        "models": [
            {
                "name": "model-a",
                "label": "Model A (7B)",
                "size_b": 7000000000,
                "results_path": "results/model_a.json"
            },
            ...
        ]
    }

Usage:
    python plot_results.py --manifest manifest.json --output plot.png
"""

import argparse
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from code_ladder_eval import (
    _load_dataset,
    _task_category_and_difficulty,
    evaluate_results,
)


def _human_size(size_b: int) -> str:
    """Convert bytes to a human-readable parameter count."""
    if size_b >= 1_000_000_000:
        return f"{size_b / 1_000_000_000:.1f}B"
    elif size_b >= 1_000_000:
        return f"{size_b / 1_000_000:.0f}M"
    elif size_b >= 1_000:
        return f"{size_b / 1_000:.0f}K"
    return str(size_b)


def plot(
    manifest_path: str,
    output_path: str,
    k: int = 1,
    title: str | None = None,
) -> None:
    """Load results, compute metrics, and produce a matplotlib plot.

    Args:
        manifest_path: Path to the manifest JSON.
        output_path: Path for the output image (e.g. plot.png).
        k: k for pass@k (default 1).
        title: Optional plot title override.
    """
    try:
        import matplotlib
        matplotlib.use("Agg")  # non-interactive backend
        import matplotlib.pyplot as plt
    except ImportError:
        print("ERROR: matplotlib is required. Install it with: pip install matplotlib")
        sys.exit(1)

    # Load manifest
    with open(manifest_path, encoding="utf-8") as f:
        manifest = json.load(f)

    dataset_name = manifest.get("dataset", "gigabraineval")
    models = manifest["models"]

    if not models:
        print("ERROR: No models in manifest")
        sys.exit(1)

    # Compute metrics per model → per difficulty
    model_data: list[dict] = []
    for model in models:
        name = model["name"]
        label = model.get("label", name)
        size = model["size_b"]
        results_path = model["results_path"]

        print(f"Processing {name} ({_human_size(size)})...")

        with open(results_path, encoding="utf-8") as f:
            results = json.load(f)

        metrics = evaluate_results(dataset_name, results, k)
        model_data.append({
            "name": name,
            "label": label,
            "size_b": size,
            "overall": metrics["overall"],
            "per_difficulty": metrics["per_difficulty"],
        })

    # Sort by model size
    model_data.sort(key=lambda m: m["size_b"])

    sizes = [m["size_b"] for m in model_data]
    labels = [m["label"] for m in model_data]

    # Collect all difficulty levels
    all_difficulties: set[str] = set()
    for m in model_data:
        all_difficulties.update(m["per_difficulty"].keys())

    # Order: easy, medium, hard, then any others
    diff_order = ["easy", "medium", "hard"]
    ordered_diffs = [d for d in diff_order if d in all_difficulties]
    ordered_diffs += sorted(all_difficulties - set(diff_order))

    # Color map
    colors = {
        "easy": "#2ecc71",   # green
        "medium": "#f39c12",  # orange
        "hard": "#e74c3c",    # red
    }
    default_colors = ["#3498db", "#9b59b6", "#1abc9c", "#e67e22", "#95a5a6"]
    color_idx = 0
    for d in ordered_diffs:
        if d not in colors:
            colors[d] = default_colors[color_idx % len(default_colors)]
            color_idx += 1

    # Create the plot
    fig, ax = plt.subplots(figsize=(10, 6))

    for difficulty in ordered_diffs:
        rates = [m["per_difficulty"].get(difficulty, 0.0) for m in model_data]
        color = colors.get(difficulty, "#333333")
        ax.plot(sizes, rates, marker="o", linewidth=2,
                markersize=8, label=difficulty.capitalize(), color=color)

    # Also plot overall as a dashed line
    overall_rates = [m["overall"] for m in model_data]
    ax.plot(sizes, overall_rates, marker="s", linewidth=2,
            markersize=8, label="Overall", color="#2c3e50",
            linestyle="--", alpha=0.7)

    # Labels
    ax.set_xlabel("Model Size (parameters)", fontsize=12)
    ax.set_ylabel(f"Pass@{k}", fontsize=12)
    ax.set_title(title or f"GigaBrainEval — Pass@{k} vs Model Size", fontsize=14)
    ax.legend(loc="lower right", fontsize=10)
    ax.grid(True, alpha=0.3)

    # Use log scale for x-axis if sizes span multiple orders of magnitude
    if max(sizes) / max(min(sizes), 1) > 100:
        ax.set_xscale("log")
        ax.set_xlabel("Model Size (parameters, log scale)", fontsize=12)

    # Set y-axis to 0-1
    ax.set_ylim(-0.02, 1.02)
    ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"])

    # Add model name annotations
    for i, label in enumerate(labels):
        ax.annotate(
            label,
            (sizes[i], overall_rates[i]),
            textcoords="offset points",
            xytext=(0, -15),
            ha="center",
            fontsize=8,
            color="#555555",
        )

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    print(f"\nPlot saved to {output_path}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Plot pass@k vs model size for coding benchmarks"
    )
    parser.add_argument(
        "--manifest",
        type=str,
        required=True,
        help="Path to manifest JSON file listing models and results",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="plot.png",
        help="Output image path (default: plot.png)",
    )
    parser.add_argument(
        "--k",
        type=int,
        default=1,
        help="k for pass@k (default: 1)",
    )
    parser.add_argument(
        "--title",
        type=str,
        help="Custom plot title",
    )
    args = parser.parse_args()

    plot(args.manifest, args.output, args.k, args.title)


if __name__ == "__main__":
    main()
