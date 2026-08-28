"""CLI entry point: python -m reports.cli usage.csv summary.csv"""

import sys

from .aggregate import aggregate, write_summary


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: python -m reports.cli <input.csv> <output.csv>", file=sys.stderr)
        return 2
    summaries = aggregate(argv[1])
    write_summary(summaries, argv[2])
    print(f"wrote {len(summaries)} customer summaries to {argv[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
