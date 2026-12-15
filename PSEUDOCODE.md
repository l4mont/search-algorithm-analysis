# Search experiment plan and pseudocode

Author: Emory Bruington

## Organization and contracts
Use the instructor functions unchanged in algorithms.py at the repository root.
Each phase has main.py and an import-safe __main__ guard. Run from the root.
Search input is a sorted integer list. A correct result is -1 for an absent
value, or an in-range index whose value equals the target. Duplicate matches
need not have identical indexes.

## Phase 1
Before random or timed testing, define middle-present, absent, first, last,
singleton-present, singleton-absent, empty, and duplicate cases.
For each case, call all three functions on the same values and target.
Check each returned result against membership and print labeled results.
Require all 24 searches to pass before proceeding.

## Phase 2
Create a local seeded random generator for reproducibility.
Repeat 20 trials: generate 20 integers from 1 through 100 and sort them.
With probability 0.5 choose an existing value; otherwise choose absent 101.
Print values, target, intended outcome, and all validated search results.
Check that both present and absent trials were observed.

## Phase 3
For each size 5000, 50000, 100000, 150000, 1000000, perform ten trials.
Before timing, generate and sort random integers from 1 through 1000000.
Choose an existing value with probability 0.5, otherwise absent 1000001.
Rotate algorithm order across trials to reduce a fixed-order timing advantage.
For each function, prepare arguments, start perf_counter, call the function,
stop perf_counter, and convert seconds to microseconds.
Validate the returned index after the timer stops. Retain only summary values,
not the generated lists. Compute the median of each set of ten times.
After all 50 trials pass, write five summary rows to results.csv and save a
small trial CSV so medians and outcome counts can be independently checked.

## Expected behavior and controls
Binary search takes O(log n) worst-case search time. Sequential search takes
O(n) worst-case time; each algorithm can find its first checked value in O(1).
Recursive binary search uses O(log n) auxiliary call-stack space; iterative
binary and sequential search use O(1). Data creation and sorting are excluded
from search timing. Use the same list and target within a trial, all required
sizes, ten trials, median aggregation, and synthetic data. Measurements depend
on hardware, interpreter, background activity, and target position/outcome.

## Development decisions
The supplied starter is named search_algorithms.py, but the required shared
module is algorithms.py. Copy the supplied functions under the required name.
The procedure, report, and rubric specify medians; use medians despite the
single results-file sentence that says average. Keep actual development dates.
