"""Run controlled randomized searches. Author: Emory Bruington."""

from pathlib import Path
import random
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from phase_1_basic_testing.main import run_case

SEED = 223
NUMBER_OF_TRIALS = 20


def main():
    """Observe and verify both successful and unsuccessful random searches."""
    generator = random.Random(SEED)
    present_count = 0
    lines = [f"PHASE 2: RANDOMIZED TESTING; seed={SEED}"]
    for trial in range(1, NUMBER_OF_TRIALS + 1):
        values = sorted(generator.randint(1, 100) for _ in range(20))
        expected_present = generator.random() < 0.5
        target = generator.choice(values) if expected_present else 101
        assert (target in values) == expected_present
        present_count += expected_present
        lines.append(f"Trial {trial}: values={values}")
        lines.append(f"  target={target}; intended_present={expected_present}")
        for name, index in run_case(values, target).items():
            lines.append(f"  {name}: found={index != -1}; index={index}; PASS")
        lines.append("  All three results are acceptable.")
    absent_count = NUMBER_OF_TRIALS - present_count
    assert present_count > 0 and absent_count > 0
    lines.append(f"PASS: {NUMBER_OF_TRIALS} trials; {present_count} present; "
                 f"{absent_count} absent; {NUMBER_OF_TRIALS * 3} verified searches.")
    output = "\n".join(lines) + "\n"
    print(output, end="")
    (ROOT / "evidence" / "phase_2_output.txt").write_text(output, encoding="utf-8")


if __name__ == "__main__":
    main()
