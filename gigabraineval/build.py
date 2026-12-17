#!/usr/bin/env python3
"""
Builder for GigaBrainEval.
Validates all tasks and produces gigabraineval.jsonl.

Checks performed per task:
  1. Canonical solution passes all test assertions.
  2. A dummy "return None" body fails the tests.
  3. Doctest examples in the docstring match the canonical solution.
"""

import doctest
import importlib
import inspect
import json
import os
import sys
from typing import Any, Callable

# Ensure the gigabraineval package is importable
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gigabraineval.registry import (
    collect_tasks,
    _is_task_function,
    _find_test_function,
    _discover_modules,
)


# ---------------------------------------------------------------------------
# Per-task validation helpers
# ---------------------------------------------------------------------------

def _check_canonical_passes(
    func: Callable,
    test_func: Callable,
) -> bool:
    """Verify the canonical solution passes all test assertions."""
    try:
        test_func(func)
        return True
    except AssertionError as e:
        print(f"    FAIL: canonical solution failed assertion: {e}")
        return False
    except Exception as e:
        print(f"    FAIL: canonical solution raised {type(e).__name__}: {e}")
        return False


def _check_return_none_fails(
    func: Callable,
    test_func: Callable,
) -> bool:
    """Verify a dummy function returning None fails the tests."""

    def dummy(*args: Any, **kwargs: Any) -> None:
        return None

    try:
        test_func(dummy)
        print(f"    FAIL: 'return None' should have failed but passed")
        return False
    except (AssertionError, TypeError, ValueError, AttributeError):
        return True
    except Exception:
        # Any exception from the dummy is acceptable — the tests are exercising it
        return True


def _check_doctest_examples(func: Callable) -> bool:
    """Verify doctest examples in the docstring."""
    finder = doctest.DocTestFinder()
    runner = doctest.DocTestRunner()
    for test in finder.find(func, func.__name__):
        result = runner.run(test)
        if result.failed > 0:
            print(f"    FAIL: {result.failed} doctest example(s) do not match")
            return False
    return True


# ---------------------------------------------------------------------------
# Prompt / solution / test extraction
# ---------------------------------------------------------------------------

def _extract_prompt(func: Callable) -> str:
    """Extract function signature and docstring as prompt."""
    source = inspect.getsource(func)
    lines = source.split("\n")
    prompt_lines = []
    in_docstring = False
    for line in lines:
        prompt_lines.append(line)
        stripped = line.strip()
        if stripped.startswith('"""'):
            if in_docstring:
                in_docstring = False
                break
            elif stripped.count('"""') >= 2:
                break  # single-line docstring
            else:
                in_docstring = True
        elif in_docstring and stripped.endswith('"""'):
            break
    return "\n".join(prompt_lines) + "\n"


def _extract_solution_body(func: Callable) -> str:
    """Extract the canonical solution body (lines after docstring)."""
    source = inspect.getsource(func)
    lines = source.split("\n")
    in_docstring = False
    body_start = len(lines)  # default: no body

    for i, line in enumerate(lines):
        if i == 0:
            continue  # skip the def line
        stripped = line.strip()

        # If we are inside a multi-line docstring, look for closing """
        if in_docstring:
            if '"""' in stripped:
                in_docstring = False
            continue

        # Not in docstring — check if this line opens one
        if stripped.startswith('"""'):
            if stripped.count('"""') >= 2:
                # Single-line docstring e.g. """foo"""
                pass
            else:
                # Opening a multi-line docstring
                in_docstring = True
            continue

        # Not in docstring and not a docstring line —
        # first non-blank line is the body start
        if stripped:
            body_start = i
            break

    body_lines = lines[body_start:]
    return "\n".join(body_lines) + "\n"


def _extract_test_body(test_func: Callable) -> str:
    """Extract the body of a test function."""
    source = inspect.getsource(test_func)
    lines = source.split("\n")
    body_lines = []
    for line in lines[1:]:  # skip def line
        stripped = line.strip()
        if stripped:
            body_lines.append(line)
    return "\n".join(body_lines)


def _get_helper_source(func: Callable) -> str | None:
    """If the task references a helper, return its source code."""
    if hasattr(func, "_helper"):
        helper = func._helper
        return inspect.getsource(helper)
    return None


# ---------------------------------------------------------------------------
# Main build logic
# ---------------------------------------------------------------------------

def build(output_path: str | None = None, verbose: bool = True) -> str:
    """Validate all tasks and write gigabraineval.jsonl.

    Returns path to the built JSONL file.
    """
    if output_path is None:
        output_path = os.path.join(
            os.path.dirname(__file__), "gigabraineval.jsonl"
        )

    tasks_dir = os.path.join(os.path.dirname(__file__), "tasks")
    module_names = _discover_modules(tasks_dir, "gigabraineval.tasks")

    all_passed = True
    entries = []

    for mod_name in sorted(module_names):
        module = importlib.import_module(mod_name)
        category = mod_name.rsplit(".", 1)[-1]

        for attr_name in sorted(dir(module)):
            func = getattr(module, attr_name)
            if not _is_task_function(func):
                continue

            test_func = _find_test_function(module, attr_name)
            if test_func is None:
                print(f"WARNING: no test_{attr_name} for {attr_name}, skipping")
                continue

            difficulty = func._difficulty
            if verbose:
                print(f"\n{'─' * 50}")
                print(f"Task: {attr_name}  [{category}]  ({difficulty})")

            # ── Validation checks ──
            ok = True

            if verbose:
                print("  Check canonical solution...")
            if not _check_canonical_passes(func, test_func):
                ok = False

            if verbose:
                print("  Check return-None fails...")
            if not _check_return_none_fails(func, test_func):
                ok = False

            if verbose:
                print("  Check doctest examples...")
            if not _check_doctest_examples(func):
                ok = False

            if not ok:
                all_passed = False
                continue

            if verbose:
                print(f"  ✓ {attr_name} passed all checks")

            # ── Extract strings for JSONL ──
            prompt = _extract_prompt(func)
            canonical = _extract_solution_body(func)
            test_body = _extract_test_body(test_func)
            test_str = f"def check(candidate):\n{test_body}"

            # Prepend helper source to prompt if present
            helper_src = _get_helper_source(func)
            if helper_src:
                prompt = helper_src + "\n" + prompt

            entry = {
                "task_id": "",  # filled below
                "entry_point": attr_name,
                "prompt": prompt,
                "canonical_solution": canonical,
                "test": test_str,
            }
            entries.append(entry)

    if not all_passed:
        print("\n" + "=" * 60)
        print("ERROR: Some tasks failed validation. Build aborted.")
        sys.exit(1)

    # Assign sequential task IDs
    for i, entry in enumerate(entries):
        entry["task_id"] = f"GigaBrainEval/{i}"

    # Write JSONL
    with open(output_path, "w", encoding="utf-8") as f:
        for entry in entries:
            f.write(json.dumps(entry) + "\n")

    if verbose:
        print("\n" + "=" * 60)
        print(f"✓ Built {len(entries)} tasks → {output_path}")

    return output_path


if __name__ == "__main__":
    build()
