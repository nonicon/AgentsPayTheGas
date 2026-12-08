#!/usr/bin/env python3
"""AgentsPayTheGas — one bold line on crypto and AI in 2027.

Produces a single bold prediction for crypto and AI in 2027, writing it
to ``<OUTPUT_DIR>/entry.txt`` (default ``/output/entry.txt``).

The prediction is a fixed, deterministic string. It commits to a
specific, verifiable on-chain outcome — autonomous AI agents becoming
the largest single category of gas payers on Ethereum during at least
one month of 2027 — instead of offering a slogan or a hedge.

Standard library only. No network access. No input files.
"""

import os
import sys

PREDICTION = (
    "For at least one month in 2027, autonomous AI agents will be the "
    "largest single class of gas payers on Ethereum, outspending all "
    "human dapp users."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write the line exactly, with no trailing newline, so the output bytes
    # are identical on every run.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(PREDICTION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
