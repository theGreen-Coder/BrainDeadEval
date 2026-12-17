"""
Registry: discovers all GigaBrainEval tasks from the tasks/ folder.
Each task is a function with a type-hinted signature, a docstring,
a canonical solution body, and an associated test_<name> function.
"""

import importlib
import inspect
import os
import pkgutil
from typing import Any, Callable


def _discover_modules(package_path: str, package_name: str) -> list:
    """Return list of module names found in a package directory."""
    modules = []
    for _, name, is_pkg in pkgutil.iter_modules([package_path]):
        if not is_pkg and not name.startswith("_"):
            modules.append(f"{package_name}.{name}")
    return modules


def _is_task_function(obj: Any) -> bool:
    """Return True if obj is a task function (has _difficulty)."""
    return (
        inspect.isfunction(obj)
        and hasattr(obj, "_difficulty")
        and not obj.__name__.startswith("_")
    )


def _find_test_function(
    module: object, task_name: str
) -> Callable | None:
    """Find the test_<task_name> function in the module."""
    test_name = f"test_{task_name}"
    candidate = getattr(module, test_name, None)
    if inspect.isfunction(candidate):
        return candidate
    return None


def _extract_prompt(func: Callable) -> str:
    """Extract the function signature and docstring as a prompt string."""
    source = inspect.getsource(func)
    lines = source.split("\n")
    prompt_lines = []
    in_docstring = False
    for line in lines:
        prompt_lines.append(line)
        stripped = line.strip()
        if stripped.startswith('"""'):
            if in_docstring or stripped.count('"""') >= 2:
                # closing docstring
                in_docstring = False
                break
            elif stripped.endswith('"""') and len(stripped) > 3:
                # single-line docstring
                break
            else:
                # opening multi-line docstring
                in_docstring = True
        elif in_docstring and stripped.endswith('"""'):
            break
    return "\n".join(prompt_lines) + "\n"


def _extract_solution_body(func: Callable) -> str:
    """Extract the canonical solution body (lines after docstring)."""
    source = inspect.getsource(func)
    lines = source.split("\n")
    # Skip signature and docstring
    body_start = 0
    in_docstring = False
    for i, line in enumerate(lines):
        stripped = line.strip()
        if i == 0:
            # signature line
            continue
        if stripped.startswith('"""'):
            if in_docstring:
                in_docstring = False
                body_start = i + 1
                break
            elif stripped.count('"""') >= 2:
                # single-line docstring
                body_start = i + 1
                break
            else:
                in_docstring = True
        elif in_docstring and stripped.endswith('"""'):
            in_docstring = False
            body_start = i + 1
            break
        elif not in_docstring and stripped:
            body_start = i
            break
    body_lines = lines[body_start:]
    return "\n".join(body_lines) + "\n"


def _extract_test_body(test_func: Callable) -> str:
    """Extract the body of the test function (assert statements)."""
    source = inspect.getsource(test_func)
    lines = source.split("\n")
    # Find lines after the def line, inside the function body
    body_lines = []
    for line in lines[1:]:
        stripped = line.strip()
        if stripped:
            body_lines.append(line)
    return "\n".join(body_lines)


def _get_helper_source(func: Callable) -> str | None:
    """If the task has a helper, return its source code."""
    if hasattr(func, "_helper"):
        helper = func._helper
        return inspect.getsource(helper)
    return None


def _build_prompt(func: Callable) -> str:
    """Build the full prompt, including any helper functions."""
    helper_source = _get_helper_source(func)
    if helper_source:
        return helper_source + "\n" + _extract_prompt(func)
    return _extract_prompt(func)


def collect_tasks() -> list[dict]:
    """Collect all GigaBrainEval tasks from tasks/ and return as a list.

    Each task dict has:
        name: str          - function name / entry point
        prompt: str        - function signature + docstring (+ helpers)
        canonical_solution: str - body of the canonical solution
        test: str          - test function body
        difficulty: str    - easy, medium, or hard
        category: str      - strings, math, or algorithms
        task_id: str       - GigaBrainEval/<index>
    """
    tasks_dir = os.path.join(os.path.dirname(__file__), "tasks")
    module_names = _discover_modules(tasks_dir, "gigabraineval.tasks")

    tasks = []
    for mod_name in sorted(module_names):
        module = importlib.import_module(mod_name)
        # Determine category from module name
        category = mod_name.rsplit(".", 1)[-1]

        for attr_name in dir(module):
            obj = getattr(module, attr_name)
            if not _is_task_function(obj):
                continue

            test_func = _find_test_function(module, attr_name)
            if test_func is None:
                print(f"  WARNING: no test function for {attr_name}, skipping")
                continue

            prompt = _build_prompt(obj)
            canonical_solution = _extract_solution_body(obj)
            test_body = _extract_test_body(test_func)

            tasks.append({
                "name": attr_name,
                "prompt": prompt,
                "canonical_solution": canonical_solution,
                "test_body": test_body,
                "difficulty": obj._difficulty,
                "category": category,
            })

    # Assign task IDs
    for i, task in enumerate(tasks):
        task["task_id"] = f"GigaBrainEval/{i}"

    return tasks
