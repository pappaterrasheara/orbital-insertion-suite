# Orbital Insertion Suite

A Python project for simulating a rocket's powered ascent to orbit, and eventually tuning the pitch program so it reaches a target orbit without going over its max-q or max-g limits.

## Where it's at

It's early. Right now the repo has the **run-summary format**: the small JSON file every simulation run will save, with the limits, the peaks the run actually hit, and whether it passed. The simulator itself isn't written yet; that's the next milestone.

## Try it

```bash
python main.py
```

```
PASS  saved to runs/2026-12-07_03-01-17/summary.json
FAIL  saved to runs/2026-12-07_03-01-17_2/summary.json
      max-q 41800 Pa is over the 35000 Pa limit

Read the last one back, same data: True
```

The numbers in `main.py` are made up, since there's no simulator to produce real ones yet. Each run gets its own timestamped folder in `runs/`, and the summary inside looks like this:

```json
{
  "schema_version": "0.1",
  "q_limit_pa": 35000,
  "g_limit": 4.0,
  "q_max_pa": 41800,
  "g_max": 3.9,
  "description": "example: too much dynamic pressure",
  "passed": false,
  "failure_reasons": [
    "max-q 41800 Pa is over the 35000 Pa limit"
  ]
}
```

`passed` and `failure_reasons` are worked out from the numbers, so a run can't be marked as passing while it breaks a limit.

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

They check the pass/fail logic, saving and loading, and the run-folder naming. They also run on GitHub on every push.

## What's planned

Roughly in this order (the full list is in [docs/roadmap.md](docs/roadmap.md)):

1. A baseline ascent simulator: thrust, mass depletion, drag and gravity
2. A pitch program for guidance, plus tracking max-q and max-g during the run
3. Checking the final orbit against a target
4. Optimizing the pitch program to hit that target within the limits
5. Plots, then a web page for setting up runs and comparing results

## How it's organized

```
main.py                              demo
orbital_insertion_suite/results.py   run summaries: save and load the JSON
tests/                               pytest tests
docs/roadmap.md                      milestones and who's doing what
```

## Team

- Sheara Isabella Pappaterra T.: physics core
- Luis Camilo Alvarez C.: packaging and tests

New work goes on a branch (like `feature/simulator-core`) and gets merged into `main` through a pull request, so the other person can review it first.

## License

MIT, see [LICENSE](LICENSE).
