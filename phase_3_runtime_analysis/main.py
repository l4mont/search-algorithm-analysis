"""Measure verified search runtimes. Author: Emory Bruington."""

import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import platform
import random
from statistics import median
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from algorithms import (iterative_binary_search, recursive_binary_search,
                        sequential_search)

DATA_SIZES = [5_000, 50_000, 100_000, 150_000, 1_000_000]
NUMBER_OF_TRIALS = 10
SEED = 223
COLUMNS = ["data_size", "recursive_binary_us", "iterative_binary_us", "sequential_us"]
ALGORITHMS = [
    ("recursive_binary", recursive_binary_search),
    ("iterative_binary", iterative_binary_search),
    ("sequential", sequential_search),
]


def verify_result(values, target, index):
    """Check membership and bounds after the timer has stopped."""
    if index == -1:
        assert target not in values, "An existing value was missed."
    else:
        assert 0 <= index < len(values), "Search index is out of range."
        assert values[index] == target, "Search index does not match the target."


def save_csv(path, columns, rows):
    """Save labeled, compact experimental records."""
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def environment_details():
    """Collect relevant technical details without user or machine identifiers."""
    processor = platform.processor()
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                            r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as key:
            processor = winreg.QueryValueEx(key, "ProcessorNameString")[0].strip()
    except (ImportError, OSError):
        pass
    return {"measured_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "operating_system": f"{platform.system()} {platform.release()}",
            "os_version": platform.version(), "python": platform.python_version(),
            "implementation": platform.python_implementation(), "processor": processor,
            "seed": SEED, "trials_per_size": NUMBER_OF_TRIALS,
            "timer": "time.perf_counter", "summary": "median", "units": "microseconds"}


def main():
    """Complete all required trials before saving the final median results."""
    generator = random.Random(SEED)
    summary_rows = []
    trial_rows = []
    lines = [f"PHASE 3: RUNTIME ANALYSIS; seed={SEED}; trials per size={NUMBER_OF_TRIALS}",
             "Median search time in microseconds; generation/sorting/validation excluded.",
             "Size | Recursive binary | Iterative binary | Sequential | Present/Absent"]
    print("Collecting 50 verified trials. Data generation and sorting are not timed.", flush=True)
    for heading in lines:
        print(heading, flush=True)
    for size in DATA_SIZES:
        timings = {name: [] for name, _ in ALGORITHMS}
        present_count = 0
        for trial in range(1, NUMBER_OF_TRIALS + 1):
            values = sorted(generator.randint(1, 1_000_000) for _ in range(size))
            expected_present = generator.random() < 0.5
            target = generator.choice(values) if expected_present else 1_000_001
            present_count += expected_present
            offset = (trial - 1) % len(ALGORITHMS)
            order = ALGORITHMS[offset:] + ALGORITHMS[:offset]
            record = {"data_size": size, "trial": trial,
                      "expected_present": expected_present, "target": target,
                      "algorithm_order": ";".join(name for name, _ in order)}
            for name, function in order:
                arguments = (values, target, 0, len(values) - 1) if name == "recursive_binary" else (values, target)
                start = perf_counter()
                index = function(*arguments)
                elapsed_us = (perf_counter() - start) * 1_000_000
                verify_result(values, target, index)
                assert (index != -1) == expected_present
                timings[name].append(elapsed_us)
                record[name + "_index"] = index
                record[name + "_us"] = f"{elapsed_us:.9f}"
            trial_rows.append(record)
        row = {"data_size": size}
        for name, _ in ALGORITHMS:
            assert len(timings[name]) == NUMBER_OF_TRIALS
            row[name + "_us"] = f"{median(timings[name]):.6f}"
        summary_rows.append(row)
        line = (f"{size:>9,} | {row['recursive_binary_us']:>16} | "
                f"{row['iterative_binary_us']:>16} | {row['sequential_us']:>12} | "
                f"{present_count}/{NUMBER_OF_TRIALS - present_count}")
        lines.append(line)
        print(line, flush=True)
    assert len(trial_rows) == len(DATA_SIZES) * NUMBER_OF_TRIALS
    save_csv(ROOT / "phase_3_runtime_analysis" / "results.csv", COLUMNS, summary_rows)
    trial_columns = ["data_size", "trial", "expected_present", "target", "algorithm_order"]
    for name, _ in ALGORITHMS:
        trial_columns += [name + "_index", name + "_us"]
    save_csv(ROOT / "evidence" / "runtime_trials.csv", trial_columns, trial_rows)
    (ROOT / "evidence" / "environment.json").write_text(
        json.dumps(environment_details(), indent=2) + "\n", encoding="utf-8")
    lines += ["PASS: 50 trials; 150 verified searches; 5 complete median rows.",
              "Saved phase_3_runtime_analysis/results.csv and evidence/runtime_trials.csv."]
    output = "\n".join(lines) + "\n"
    (ROOT / "evidence" / "phase_3_output.txt").write_text(output, encoding="utf-8")
    print(lines[-2], flush=True)
    print(lines[-1], flush=True)


if __name__ == "__main__":
    main()
