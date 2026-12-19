"""Decide which days of the week this bot takes off.

Two or three rest days per ISO week, drawn from a hash of the week number, so the
pattern changes from week to week while every run inside a week agrees on it.
Rest days in a week are never next to each other, which keeps the gaps short.

Prints `run=true` / `run=false` for the GitHub Actions step that gates the job.
"""

import hashlib
import os
import random
import sys
from datetime import date

SEED = "radar"
DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def rest_days(day):
    """Weekday numbers (Monday = 0) the bot rests during `day`'s ISO week."""
    year, week, _ = day.isocalendar()
    rng = random.Random(hashlib.sha256(f"{SEED}-{year}-W{week:02d}".encode()).hexdigest())
    count = rng.choice([2, 2, 3])  # four or five active days a week
    for _ in range(50):
        picked = sorted(rng.sample(range(7), count))
        gaps = [b - a for a, b in zip(picked, picked[1:])] + [7 - picked[-1] + picked[0]]
        if min(gaps) > 1:  # no two rest days back to back, including across the week's end
            return picked
    return picked


def is_rest_day(day):
    return day.weekday() in rest_days(day)


def main():
    today = date.today()
    resting = is_rest_day(today)
    forced = os.environ.get("GITHUB_EVENT_NAME") == "workflow_dispatch"
    print(f"{today} ({DAY_NAMES[today.weekday()]}) · this week's rest days: "
          f"{', '.join(DAY_NAMES[d] for d in rest_days(today))}", file=sys.stderr)
    if resting:
        print("manual run on a rest day; running anyway" if forced else "resting today", file=sys.stderr)
    print(f"run={'true' if forced or not resting else 'false'}")


if __name__ == "__main__":
    main()
