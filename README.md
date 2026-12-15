# Search Algorithm Runtime Analysis

Author: Emory Bruington

The instructor-provided algorithms are in algorithms.py. The three phase
packages check fixed cases, verify controlled random searches, and measure
search runtimes on already sorted synthetic lists. No third-party packages
are needed. Python 3.12.14 was used for the recorded results.

## Run from the repository root

    python -m phase_1_basic_testing.main
    python -m phase_2_randomized_testing.main
    python -m phase_3_runtime_analysis.main

Run the phases in that order. Phase 1 verifies 24 searches. Phase 2 uses seed
223 for 20 trials (11 present, 9 absent; 60 verified searches). Phase 3 performs
ten trials at each required size: 5,000; 50,000; 100,000; 150,000; and 1,000,000.
It checks 150 search results and writes five median rows, in microseconds, to
phase_3_runtime_analysis/results.csv. The compact raw timings are in
evidence/runtime_trials.csv. Generated million-element lists are not saved.

## Visual Studio 2026

Open SearchAnalysis.pyproj at the repository root with the Python Development
workload. Select an installed Python interpreter. Open the phase main.py,
right-click it in Solution Explorer, choose Set as Startup File, and use
Ctrl+F5. Repeat for the next phase. F5 and editor breakpoints are available
for debugging. Interpreter paths and IDE state remain in ignored local files.
All three phases were actually run individually with Ctrl+F5 in Visual Studio
Community 2026. The final CSV was independently checked against all raw trials.
See evidence/visual_studio_verification.json and evidence/csv_verification.txt.

## Experimental method

One sorted list and target are shared within a trial. Each search call is timed
with time.perf_counter(); setup, sorting, verification, printing, and saving
are excluded. Algorithm order rotates across trials. Ten elapsed times are
summarized with statistics.median, as required by the procedure and rubric.
Absent targets are outside the generated range. Different valid duplicate
indexes are accepted. Reported times depend on hardware, target positions,
success proportions, and scheduling. Sorting costs are not measured.

## Submission

The completed template report is in report/ in Word and PDF formats. Its
results use the final complete Visual Studio run after the console-heading
correction. PSEUDOCODE.md records the plan written before implementation.
No credentials, personal emails, machine identifiers, absolute user paths,
IDE cache, or unrelated coursework belong in this repository.

An actual F5 breakpoint at phase_1_basic_testing/main.py:22 showed target 12,
the expected seven-element list, and index 3 returned by every algorithm.
The breakpoint was removed, and all 24 basic searches completed successfully.
