"""Verify required basic search cases. Author: Emory Bruington."""

from pathlib import Path
import sys

# Direct-file execution in Visual Studio must still find the shared root module.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from algorithms import (iterative_binary_search, recursive_binary_search,
                        sequential_search)


def run_case(values, target):
    """Return validated algorithm results for the same sorted input."""
    results = {
        "Recursive binary": recursive_binary_search(values, target, 0, len(values) - 1),
        "Iterative binary": iterative_binary_search(values, target),
        "Sequential": sequential_search(values, target),
    }
    for index in results.values():
        if target in values:
            assert 0 <= index < len(values) and values[index] == target
        else:
            assert index == -1
    return results


def main():
    """Run all eight required cases and save a readable test record."""
    values = [3, 5, 8, 12, 14, 18, 21]
    values.sort()
    cases = [
        ("Middle", values, 12), ("Absent", values, 9),
        ("First", values, 3), ("Last", values, 21),
        ("Singleton present", [12], 12), ("Singleton absent", [12], 9),
        ("Empty", [], 12), ("Duplicates", [3, 5, 5, 5, 8], 5),
    ]
    lines = ["PHASE 1: BASIC TESTING"]
    for label, items, target in cases:
        lines.append(f"{label}: values={items}; target={target}")
        for name, index in run_case(items, target).items():
            lines.append(f"  {name}: found={index != -1}; index={index}; PASS")
    lines.append("PASS: 8 cases x 3 algorithms = 24 verified searches.")
    output = "\n".join(lines) + "\n"
    print(output, end="")
    (ROOT / "evidence" / "phase_1_output.txt").write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()
