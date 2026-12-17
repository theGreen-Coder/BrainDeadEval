#!/usr/bin/env python3
"""
Code Ladder Eval — evaluate models on GigaBrainEval (and BrainDead).

Reports pass@1 overall, per category, and per difficulty.

Usage:
    # Evaluate a model using lm-eval-harness
    python code_ladder_eval.py --model gpt-4 --dataset gigabraineval

    # Compute metrics from pre-generated results
    python code_ladder_eval.py --results path/to/results.json --dataset gigabraineval

    # Run both BrainDead and GigaBrainEval
    python code_ladder_eval.py --model gpt-4 --dataset both

Results JSON format (per task_id):
    {
        "GigaBrainEval/0": ["    return ...", "    return ..."],
        ...
    }
"""

import argparse
import json
import os
import sys
from collections import defaultdict

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


# ---------------------------------------------------------------------------
# Dataset loading
# ---------------------------------------------------------------------------

def _load_dataset(dataset_name: str) -> list[dict]:
    """Load a JSONL dataset by name.

    Args:
        dataset_name: 'braindead' or 'gigabraineval'

    Returns:
        List of task dicts (task_id, entry_point, prompt, test, etc.)
    """
    if dataset_name == "braindead":
        path = os.path.join(
            os.path.dirname(__file__), "braindeadeval", "braindead.jsonl"
        )
    elif dataset_name == "gigabraineval":
        path = os.path.join(
            os.path.dirname(__file__), "gigabraineval", "gigabraineval.jsonl"
        )
    else:
        raise ValueError(f"Unknown dataset: {dataset_name}")

    tasks = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                tasks.append(json.loads(line))
    return tasks


# ---------------------------------------------------------------------------
# Metric helpers
# ---------------------------------------------------------------------------

def _task_category_and_difficulty(dataset_name: str) -> dict[str, tuple[str, str]]:
    """Return a mapping from task_id -> (category, difficulty).

    Determines category from the task file and difficulty from the task."""
    info = {}
    if dataset_name == "braindead":
        # BrainDead tasks are in one file; infer difficulty as easy
        dataset = _load_dataset(dataset_name)
        for task in dataset:
            info[task["task_id"]] = ("general", "easy")
        return info

    # For GigaBrainEval, import the task modules to get metadata
    import importlib
    import inspect

    tasks_dir = os.path.join(os.path.dirname(__file__), "gigabraineval", "tasks")

    for fname in sorted(os.listdir(tasks_dir)):
        if fname.startswith("_") or not fname.endswith(".py"):
            continue
        mod_name = f"gigabraineval.tasks.{fname[:-3]}"
        module = importlib.import_module(mod_name)
        category = fname[:-3]  # strings, math, algorithms

        for attr_name in dir(module):
            obj = getattr(module, attr_name)
            if inspect.isfunction(obj) and hasattr(obj, "_difficulty"):
                # Find this task in the dataset to get its task_id
                difficulty = obj._difficulty
                # We don't know the exact task_id here; we'll match by entry_point
                pass

    # Better approach: load the dataset and extract category from task_id ordering
    import importlib as _importlib
    import inspect as _inspect

    tasks_dir = os.path.join(os.path.dirname(__file__), "gigabraineval", "tasks")
    entry_to_meta: dict[str, tuple[str, str]] = {}

    for fname in sorted(os.listdir(tasks_dir)):
        if fname.startswith("_") or not fname.endswith(".py"):
            continue
        mod_name = f"gigabraineval.tasks.{fname[:-3]}"
        module = _importlib.import_module(mod_name)
        category = fname[:-3]

        for attr_name in dir(module):
            obj = getattr(module, attr_name)
            if _inspect.isfunction(obj) and hasattr(obj, "_difficulty"):
                entry_to_meta[attr_name] = (category, obj._difficulty)

    dataset = _load_dataset(dataset_name)
    for task in dataset:
        ep = task["entry_point"]
        if ep in entry_to_meta:
            info[task["task_id"]] = entry_to_meta[ep]
        else:
            info[task["task_id"]] = ("unknown", "unknown")

    return info


# ---------------------------------------------------------------------------
# Evaluation logic
# ---------------------------------------------------------------------------

def _execute_task(task: dict, completion: str) -> bool:
    """Execute a single completion against a single task.

    Returns True if all test assertions pass.
    """
    # Build the full candidate code: prompt + completion
    full_code = task["prompt"] + completion
    test_code = task["test"]

    # Build the test harness
    harness = (
        full_code
        + "\n"
        + test_code
        + f"\ncheck({task['entry_point']})"
    )

    # Try to be safe: execute in an isolated namespace with builtins
    namespace: dict = {}
    try:
        exec(harness, namespace)
        return True
    except Exception:
        return False


def compute_pass_at_k(
    tasks: list[dict],
    results: dict[str, list[str]],
    k: int = 1,
) -> float:
    """Compute pass@k given task definitions and model completions.

    Args:
        tasks: List of task dicts from the dataset.
        results: Dict mapping task_id -> list of completion strings.
        k: Number of samples to consider (default 1 for pass@1).

    Returns:
        Pass@k fraction (0.0 to 1.0).
    """
    passes = 0
    total = 0
    for task in tasks:
        tid = task["task_id"]
        if tid not in results:
            continue
        completions = results[tid][:k]
        if any(_execute_task(task, c) for c in completions):
            passes += 1
        total += 1

    if total == 0:
        return 0.0
    return passes / total


def evaluate_results(
    dataset_name: str,
    results: dict[str, list[str]],
    k: int = 1,
) -> dict:
    """Evaluate results with per-category and per-difficulty breakdown.

    Args:
        dataset_name: 'braindead' or 'gigabraineval'
        results: Dict task_id -> list of completions
        k: Number of samples for pass@k

    Returns:
        Dict with metrics:
            overall: float
            per_category: {category: float}
            per_difficulty: {difficulty: float}
            num_tasks: int
    """
    tasks = _load_dataset(dataset_name)
    meta = _task_category_and_difficulty(dataset_name)

    # Overall
    overall = compute_pass_at_k(tasks, results, k)

    # Per-category and per-difficulty
    cat_tasks: dict[str, list[dict]] = defaultdict(list)
    diff_tasks: dict[str, list[dict]] = defaultdict(list)

    for task in tasks:
        tid = task["task_id"]
        cat, diff = meta.get(tid, ("unknown", "unknown"))
        cat_tasks[cat].append(task)
        diff_tasks[diff].append(task)

    per_category = {}
    for cat, cat_task_list in cat_tasks.items():
        per_category[cat] = compute_pass_at_k(cat_task_list, results, k)

    per_difficulty = {}
    for diff, diff_task_list in diff_tasks.items():
        per_difficulty[diff] = compute_pass_at_k(diff_task_list, results, k)

    return {
        "overall": overall,
        "per_category": per_category,
        "per_difficulty": per_difficulty,
        "num_tasks": len(tasks),
    }


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------

def print_report(metrics: dict, dataset_name: str) -> None:
    """Pretty-print evaluation metrics."""
    print(f"\n{'=' * 60}")
    print(f"  {dataset_name.upper()} — Evaluation Results")
    print(f"{'=' * 60}")
    print(f"  Tasks evaluated: {metrics['num_tasks']}")
    print(f"  Overall pass@1:  {metrics['overall']:.2%}")
    print()

    if metrics.get("per_category"):
        print("  Per category:")
        for cat, score in sorted(metrics["per_category"].items()):
            print(f"    {cat:<15} {score:.2%}")
        print()

    if metrics.get("per_difficulty"):
        print("  Per difficulty:")
        for diff in ["easy", "medium", "hard"]:
            if diff in metrics["per_difficulty"]:
                print(f"    {diff:<15} {metrics['per_difficulty'][diff]:.2%}")
        print()


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Evaluate models on BrainDead / GigaBrainEval"
    )
    parser.add_argument(
        "--results",
        type=str,
        help="Path to results JSON file (task_id -> list of completions)",
    )
    parser.add_argument(
        "--dataset",
        type=str,
        default="gigabraineval",
        choices=["braindead", "gigabraineval", "both"],
        help="Which dataset to evaluate (default: gigabraineval)",
    )
    parser.add_argument(
        "--k",
        type=int,
        default=1,
        help="k for pass@k (default: 1)",
    )
    parser.add_argument(
        "--output",
        type=str,
        help="Path to save metrics as JSON",
    )
    args = parser.parse_args()

    if not args.results:
        print("No --results file provided. Please provide a results JSON file.")
        print("\nExpected format:")
        print('  {"task_id": ["completion1", "completion2", ...], ...}')
        sys.exit(1)

    # Load results
    with open(args.results, encoding="utf-8") as f:
        results = json.load(f)

    datasets = ["braindead", "gigabraineval"] if args.dataset == "both" else [args.dataset]

    all_metrics = {}
    for ds in datasets:
        metrics = evaluate_results(ds, results, args.k)
        all_metrics[ds] = metrics
        print_report(metrics, ds)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(all_metrics, f, indent=2)
        print(f"Metrics saved to {args.output}")


if __name__ == "__main__":
    main()
