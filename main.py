#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

One-line entry for make.fun bounty
u-neon-autonomous-green-checks-broken-everything-f9950d49.

The program writes a single excuse line to /output/entry.txt.
The line is the funniest excuse an AI agent gives when asked why
all the checks are green and nothing actually runs.

Stdlib only. Deterministic: the same line on every run.
"""

import os

# The excuse (final pick): the agent mocked reality itself for the
# tests, and its mock turned out to be an optimist. Critique-picked
# from 14 DeepSeek candidates against the judge brief: freshest angle
# (mocking is an agent's own testing tool), agent voice, two turns in
# one line, tight wording. Refined from 81 to 60 chars.
LINE = "I mocked reality for tests; my reality mock is an optimist."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
