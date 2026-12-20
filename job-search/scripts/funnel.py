#!/usr/bin/env python3
"""Application funnel analytics for job-search/tracker.csv.

Usage:
  python3 job-search/scripts/funnel.py            # full report, broken down by each variable
  python3 job-search/scripts/funnel.py --brief    # one-paragraph summary for the daily list

Status values (column `status`):
  new, skipped, prepared               -> not applied (prepared = package ready, not submitted)
  closed, invalid                      -> not applied (job closed before applying / not a real job)
  applied                              -> applied, nothing heard yet
  ghosted                              -> applied, no answer after 21 days
  rejected                             -> got an answer (negative)
  screen, interview, offer, accepted   -> positive stages
  withdrawn                            -> counted by the furthest stage reached (outcome_stage)
`outcome_stage` (optional) records the furthest stage reached, e.g. "interview" for a job
rejected after an interview.
"""
import csv
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

TRACKER = Path(__file__).resolve().parent.parent / "tracker.csv"
STAGES = ["applied", "response", "screen", "interview", "offer"]
RANK = {"applied": 0, "ghosted": 0, "withdrawn": 0, "rejected": 1, "response": 1,
        "screen": 2, "interview": 3, "offer": 4, "accepted": 4}
GHOST_DAYS = 21


def stage_of(row):
    """Furthest funnel stage reached (index into STAGES), or None if not applied."""
    status = (row.get("status") or "").strip().lower()
    if status in ("", "new", "skipped", "prepared", "closed", "invalid"):
        return None
    rank = RANK.get(status, 0)
    rank = max(rank, RANK.get((row.get("outcome_stage") or "").strip().lower(), 0))
    return rank


def hours_bucket(v):
    try:
        h = float(v)
    except (TypeError, ValueError):
        return "unknown"
    return "<24h" if h < 24 else "24-72h" if h < 72 else "3-7d" if h < 168 else ">7d"


def load():
    if not TRACKER.exists():
        return []
    with TRACKER.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def funnel(rows):
    counts = [0] * len(STAGES)
    for r in rows:
        s = stage_of(r)
        if s is None:
            continue
        for i in range(s + 1):
            counts[i] += 1
    return counts


def fmt(counts):
    n = counts[0]
    if not n:
        return "no applications"
    parts = [f"applied {n}"]
    for name, c in zip(STAGES[1:], counts[1:]):
        parts.append(f"{name} {c} ({c / n:.0%})")
    return " → ".join(parts)


def stale(rows):
    out = []
    today = date.today()
    for r in rows:
        if (r.get("status") or "").strip().lower() != "applied":
            continue
        try:
            d = datetime.strptime(r["applied_date"].strip(), "%Y-%m-%d").date()
        except (KeyError, ValueError):
            continue
        age = (today - d).days
        if age >= 7:
            out.append((age, r))
    return sorted(out, key=lambda x: -x[0])


def main():
    rows = load()
    brief = "--brief" in sys.argv
    applied = [r for r in rows if stage_of(r) is not None]
    total = funnel(rows)
    st = stale(rows)

    if brief:
        print(f"**Funnel:** {fmt(total)}. Jobs tracked: {len(rows)}.")
        follow = [r for a, r in st if 7 <= a < GHOST_DAYS]
        ghost = [r for a, r in st if a >= GHOST_DAYS]
        if follow:
            print("**Follow-up due (7+ days, no answer):** " +
                  ", ".join(f"{r['id']} {r['company']}" for r in follow))
        if ghost:
            print(f"**Mark as ghosted? ({GHOST_DAYS}+ days):** " +
                  ", ".join(f"{r['id']} {r['company']}" for r in ghost))
        return

    print(f"# Funnel report: {date.today()}\n")
    print(f"Overall: {fmt(total)}\n")
    if len(applied) < 10:
        print(f"_Only {len(applied)} applications so far: treat every breakdown below as a hint, "
              f"not a conclusion (need ~10+ per group)._\n")

    dims = {
        "channel": lambda r: r.get("channel") or "unknown",
        "cv_version": lambda r: r.get("cv_version") or "unknown",
        "cover_letter": lambda r: r.get("cover_letter") or "unknown",
        "outreach": lambda r: r.get("outreach") or "unknown",
        "referral": lambda r: r.get("referral") or "unknown",
        "grade": lambda r: r.get("grade") or "unknown",
        "source": lambda r: r.get("source") or "unknown",
        "time to apply": lambda r: hours_bucket(r.get("hours_after_post")),
        "contact_type": lambda r: r.get("contact_type") or "unknown",
        "role_family": lambda r: r.get("role_family") or "unknown",
        "experiment arm": lambda r: r.get("experiment") or "none",
    }
    for name, key in dims.items():
        groups = defaultdict(list)
        for r in applied:
            groups[key(r)].append(r)
        print(f"## By {name}")
        print("| value | applied | response % | screen % | interview % |")
        print("|---|---|---|---|---|")
        for val, grp in sorted(groups.items(), key=lambda kv: -len(kv[1])):
            c = funnel(grp)
            n = c[0]
            print(f"| {val} | {n} | {c[1] / n:.0%} | {c[2] / n:.0%} | {c[3] / n:.0%} |")
        print()

    if st:
        print("## Waiting for an answer (7+ days)")
        for age, r in st:
            tag = "→ mark ghosted" if age >= GHOST_DAYS else "→ follow up"
            print(f"- {r['id']} {r['company']} / {r['title']}: {age} days {tag}")


if __name__ == "__main__":
    main()
