"""Quick demo of the run-summary format.

There's no simulator yet, so the numbers below are made-up examples.
It saves two runs into runs/ (one inside the limits, one over), then reads
one back to show the round trip works.
"""

from orbital_insertion_suite import RunSummary


def main() -> None:
    examples = [
        RunSummary(q_limit_pa=35_000, g_limit=4.0, q_max_pa=31_200, g_max=3.4,
                   description="example: inside both limits"),
        RunSummary(q_limit_pa=35_000, g_limit=4.0, q_max_pa=41_800, g_max=3.9,
                   description="example: too much dynamic pressure"),
    ]

    for summary in examples:
        folder = summary.save()
        print(f"{'PASS' if summary.passed else 'FAIL'}  saved to {folder / 'summary.json'}")
        for reason in summary.failure_reasons:
            print(f"      {reason}")

    reloaded = RunSummary.load(folder)
    print(f"\nRead the last one back, same data: {reloaded == examples[-1]}")


if __name__ == "__main__":
    main()
