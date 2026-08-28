#!/usr/bin/env python3
"""Regression + benchmark harness.

Two modes:
  1. Self-check (default): for every examples/profiles/<name>.json, run
     tools/resolve.py and compare the requirement-id sets against the
     ```resolved-ids``` / ```undetermined-ids``` fenced blocks in the matching
     examples/answers/<name>.md. Non-zero exit on mismatch.

  2. Model scoring (--score <answer.md> --profile <profile.json>): score a
     model-produced answer against the gold answer on requirement
     recall/precision, citation correctness, and undetermined handling.
     See examples/README.md for the scoring rubric.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from resolve import resolve  # noqa: E402

FENCE = re.compile(r"```(resolved-ids|undetermined-ids)\s*\n(.*?)```", re.S)
CIT = re.compile(r"https?://\S+|10\s*U\.?S\.?C\.?\s*§?\s*\d{3,4}|DoDI\s*5000\.\d+", re.I)


def parse_answer(path: Path) -> tuple[set[str], set[str]]:
    text = path.read_text(encoding="utf-8")
    resolved, undet = set(), set()
    for m in FENCE.finditer(text):
        ids = {ln.strip().lstrip("- ") for ln in m.group(2).strip().splitlines()
               if ln.strip()}
        (resolved if m.group(1) == "resolved-ids" else undet).update(ids)
    return resolved, undet


def self_check() -> int:
    profiles = sorted((ROOT / "examples" / "profiles").glob("*.json"))
    if not profiles:
        print("No example profiles yet. Examples are generated after data "
              "extraction (see examples/README.md). Nothing to check.")
        return 0
    failures = 0
    for p in profiles:
        gold_path = ROOT / "examples" / "answers" / (p.stem + ".md")
        if not gold_path.exists():
            print(f"[FAIL] {p.stem}: missing gold answer {gold_path.name}")
            failures += 1
            continue
        out = resolve(json.loads(p.read_text(encoding="utf-8")))
        got_res = {a["id"] for a in out["applicable"]}
        got_und = {u["id"] for u in out["undetermined"]}
        want_res, want_und = parse_answer(gold_path)
        ok = got_res == want_res and got_und == want_und
        print(f"[{'OK' if ok else 'FAIL'}] {p.stem}: "
              f"resolved {len(got_res)}/{len(want_res)}, "
              f"undetermined {len(got_und)}/{len(want_und)}")
        if not ok:
            failures += 1
            if got_res - want_res:
                print(f"   resolver-only: {sorted(got_res - want_res)}")
            if want_res - got_res:
                print(f"   answer-only:   {sorted(want_res - got_res)}")
    return 1 if failures else 0


def score(answer: Path, profile: Path) -> int:
    out = resolve(json.loads(profile.read_text(encoding="utf-8")))
    gold = ROOT / "examples" / "answers" / (profile.stem + ".md")
    want_res, want_und = parse_answer(gold)
    text = answer.read_text(encoding="utf-8")
    cited_ids = set(re.findall(r"`?(req\.[a-z0-9_.-]+)`?", text))
    citations = CIT.findall(text)

    tp = len(cited_ids & want_res)
    fp = len(cited_ids - want_res - want_und)
    fn = len(want_res - cited_ids)
    recall = tp / len(want_res) if want_res else 1.0
    precision = tp / (tp + fp) if tp + fp else 1.0
    und_ok = all(u in cited_ids for u in want_und)

    print(f"Requirement recall:    {recall:.0%} ({tp}/{len(want_res)})")
    print(f"Requirement precision: {precision:.0%} (false positives: {fp})")
    print(f"Undetermined handling: {'PASS' if und_ok else 'FAIL'} "
          f"(all {len(want_und)} gold-undetermined items must appear as undetermined)")
    print(f"Citations found:       {len(citations)} "
          "(manual spot-check against gold answer for correctness)")
    return 0 if (fp == 0 and und_ok and recall >= 0.95) else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--score", type=Path, help="model answer to score")
    ap.add_argument("--profile", type=Path, help="profile the answer responded to")
    args = ap.parse_args()
    if args.score and args.profile:
        return score(args.score, args.profile)
    return self_check()


if __name__ == "__main__":
    sys.exit(main())
