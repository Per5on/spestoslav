#!/usr/bin/env python3
"""Resolve the 16 conflicts of: git merge origin/main  (on merge/main-into-alpha2m).
Run from the repo root.  It aborts without changing a file if a hunk count differs from what was reviewed."""
import re, subprocess, sys

PAT = re.compile(r"<<<<<<< [^\n]*\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n", re.S)
OURS, THEIRS, BOTH, BOTH_UNIQUE = "ours", "theirs", "both", "both_unique"   # ours = alpha2m, theirs = main

def git(*a):
    subprocess.run(["git", *a], check=True)

def resolve(path, plan):
    src = open(path, encoding="utf-8").read()
    n = len(PAT.findall(src))
    if n != len(plan):
        sys.exit(f"STOP: {path} has {n} conflict hunks, expected {len(plan)}. Nothing else was changed after this point.")
    it = iter(plan)
    def sub(m):
        c = next(it); o, t = m.group(1), m.group(2)
        return {OURS: o, THEIRS: t, BOTH: o + t, BOTH_UNIQUE: o + t}.get(c, c)
    out = PAT.sub(sub, src)
    if BOTH_UNIQUE in plan:                       # CSV: drop exact duplicate lines
        seen, keep = set(), []
        for l in out.splitlines(True):
            if l not in seen: seen.add(l); keep.append(l)
        out = "".join(keep)
    open(path, "w", encoding="utf-8").write(out)
    print("resolved", path)

# 1. whole-file choices
git("checkout", "--ours", ".github/workflows/android-preview.yml")
git("checkout", "--theirs", ".github/workflows/daily-price-checks.yml", ".github/workflows/refresh-price-publication.yml",
    "scripts/check_daily_prices.py", "scripts/refresh_live_prices.py", "scripts/verify_price_coverage.py",
    "backend/tests/test_price_refresh.py")

# 2. hunk-level choices
resolve("backend/app/main.py", [
    "from .request_limits import client_address, request_limits\nfrom .technology import TechnologyGroup, TechnologyIdentity\n",
    OURS, OURS])
resolve("backend/app/catalog_api.py", [OURS])
resolve("backend/tests/test_write_workflows.py", [OURS, OURS])
resolve("data/price_source_registry.csv", [OURS])
resolve("data/store_branches_seed.csv", [BOTH_UNIQUE])
for p, n in (("AGENTS.md", 1), ("docs/CODEX_HANDOFF.md", 2), ("docs/PROJECT_STATUS.md", 2), ("docs/PROJECT_COMMUNICATION.md", 1)):
    resolve(p, [BOTH] * n)

git("add", "-A", ".github", "scripts", "backend", "data", "AGENTS.md", "docs")
print("\nDone. Next: cd backend && python -m pytest -q   (use Python 3.12, as CI does)")
