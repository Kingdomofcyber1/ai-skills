#!/usr/bin/env python3
"""Weekly skills-archive update check (metadata only).

For each manifest source, ask the GitHub API for the latest commit on the
default branch and compare with the pinned commit. Prints CHANGED lines.
Never downloads, runs, or installs upstream code. A CHANGED result means:
audit license/security/diff, get Ali approval, update originals with hash
verification, refresh adapted review, report. Reference-only sources are
never copied (CC-BY-SA / CC-BY / no license).
"""
import json, sys, urllib.request
from pathlib import Path

MANIFEST = Path(__file__).with_name("manifest.json")

def latest(repo: str) -> str:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{repo}/commits?per_page=1",
        headers={"Accept": "application/vnd.github+json",
                 "User-Agent": "kings-shop-skills-archive-check"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)[0]["sha"]

def main() -> int:
    data = json.loads(MANIFEST.read_text())
    changed = 0
    for s in data["sources"]:
        try:
            head = latest(s["repo"])
        except Exception as e:  # network/rate limit: report, keep pinned
            print(f"ERROR {s['repo']}: {e}")
            continue
        if head != s["pinned"]:
            changed += 1
            print(f"CHANGED {s['repo']} {s['pinned'][:12]} -> {head[:12]} "
                  f"({s['license']}) audit+approve before updating originals")
        else:
            print(f"OK {s['repo']} {head[:12]}")
    print(f"changed={changed}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
