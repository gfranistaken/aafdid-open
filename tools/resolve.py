#!/usr/bin/env python3
"""Resolve a program profile against data/ into applicable requirements.

Three-valued logic: any predicate referencing an unknown profile field yields
UNDETERMINED (None). Requirements whose predicates are undetermined are listed
as undetermined (with the exact question that resolves them) - never dropped.

CLI:
  python tools/resolve.py examples/profiles/mca-acat1-msb.json [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

TRUE, FALSE, UNDET = True, False, None


def field(profile: dict, dotted: str) -> tuple[bool, Any]:
    """Return (known, value). Unknown if absent or listed in unknown_fields."""
    leaf = dotted.split(".")[-1]
    if leaf in profile.get("unknown_fields", []):
        return FALSE, None
    cur: Any = profile
    for part in dotted.split("."):
        if isinstance(cur, dict) and part in cur and cur[part] is not None:
            cur = cur[part]
        else:
            return FALSE, None
    return TRUE, cur


def evaluate(node: dict, profile: dict):
    """Evaluate predicate AST -> True / False / None(undetermined)."""
    if "literal" in node:                       # {"literal": true} form
        return TRUE if node["literal"] else FALSE
    op = node.get("op")
    if op == "literal":
        return TRUE if node.get("value") is True else FALSE
    if op == "all":
        vals = [evaluate(v, profile) for v in node["values"]]
        if FALSE in vals:
            return FALSE
        return TRUE if all(v is TRUE for v in vals) else UNDET
    if op == "any":
        vals = [evaluate(v, profile) for v in node["values"]]
        if TRUE in vals:
            return TRUE
        return UNDET if any(v is UNDET for v in vals) else FALSE
    if op == "not":
        v = evaluate(node["value"], profile)
        return UNDET if v is UNDET else (not v)
    known, value = field(profile, node["field"])
    if not known:
        return UNDET
    if op == "eq":
        return value == node["value"]
    if op == "in":
        return value in node["values"]
    if op == "gte":
        try:
            return float(value) >= float(node["value"])
        except (TypeError, ValueError):
            return UNDET
    if op == "lte":
        try:
            return float(value) <= float(node["value"])
        except (TypeError, ValueError):
            return UNDET
    if op == "exists":
        return TRUE
    raise ValueError(f"unknown op: {op!r}")


def missing_questions(req: dict, profile: dict) -> list[str]:
    """Human-readable questions that would resolve undetermined predicates."""
    qs: list[str] = []

    def walk(node: dict) -> None:
        if "op" not in node and "literal" not in node:
            return
        op = node.get("op")
        if op in ("all", "any"):
            for v in node["values"]:
                walk(v)
        elif op == "not":
            walk(node["value"])
        elif op in ("eq", "in", "gte", "lte", "exists"):
            known, _val = field(profile, node["field"])
            if not known:
                fld = node["field"]
                qs.append(f"What is the program's '{fld}'? "
                          f"(gates requirement {req['id']}: {req['name']})")

    walk(req["applicability"])
    return qs


def resolve(profile: dict, data_dir: Path = DATA) -> dict:
    pathways = {p["id"]: p for p in json.loads((data_dir / "pathways.json").read_text("utf-8"))}
    events = json.loads((data_dir / "events.json").read_text("utf-8"))
    reqs = json.loads((data_dir / "requirements.json").read_text("utf-8"))

    pid = profile.get("pathway_id")
    scope = [r for r in reqs if pid in (r["pathway_ids"] or [])] if pid in pathways else []
    if pid not in pathways and pid not in (None, "undetermined"):
        scope = reqs  # unknown pathway -> consider everything; caller decides

    applicable, undetermined, not_applicable = [], [], []
    sources_by_id = {s["id"]: s for s in json.loads(
        (data_dir / "sources.json").read_text("utf-8"))}
    for r in scope:
        result = evaluate(r["applicability"], profile)
        item = {
            "id": r["id"], "name": r["name"], "authority_type": r["authority_type"],
            "tailorable": r["tailorable"], "waiver_authority": r["waiver_authority"],
            "approver": r["approver"], "recipients": r["recipients"], "events": r["events"],
            "threshold_note": r["threshold_note"],
            "plain_language_summary": r["plain_language_summary"],
            "sources": [
                {k: s.get(k) for k in ("id", "citation_current", "citation_legacy",
                                       "title", "url")}
                for s in (sources_by_id.get(sid) for sid in r["source_ids"]) if s
            ],
        }
        if result is TRUE:
            applicable.append(item)
        elif result is UNDET:
            item["resolving_questions"] = missing_questions(r, profile)
            undetermined.append(item)
        else:
            not_applicable.append({"id": r["id"], "name": r["name"],
                                   "reason": "predicate evaluated false for this profile"})

    ev_pathway = [e for e in events if e["pathway_id"] == pid] if pid in pathways else []
    ev_pathway.sort(key=lambda e: e["sequence"])
    cur = profile.get("current_event_id")
    upcoming: list[dict] = []
    seen_cur = cur is None  # no current event => everything is upcoming
    for e in ev_pathway:
        if seen_cur:
            upcoming.append({k: e[k] for k in ("id", "kind", "name", "sequence",
                                               "decision_authority")})
        elif e["id"] == cur:
            seen_cur = True

    recurring = [a for a in applicable
                 if any(i.startswith("recurring.") for i in a["events"])]

    return {
        "profile": profile,
        "pathway": pathways.get(pid),
        "applicable": applicable,
        "undetermined": undetermined,
        "not_applicable": not_applicable,
        "upcoming_events": upcoming,
        "recurring": recurring,
        "caveat": ("AAFDID is an overview tool; comply with the drop-down tabular "
                   "notes and the full text of each cited Source. Check "
                   "https://www.waru.edu/aafdid/Whats-New for changes."),
    }


def render_human(out: dict) -> str:
    lines: list[str] = []
    p = out.get("pathway")
    lines.append(f"Pathway: {p['name']} ({p['governing_dodi']})" if p else
                 "Pathway: UNDETERMINED - state candidates and discriminating question.")
    lines.append(f"\nApplicable requirements ({len(out['applicable'])}):")
    for a in out["applicable"]:
        src = "; ".join(s.get("citation_current", s["id"]) for s in a["sources"])
        tail = " [tailorable]" if a["tailorable"] is True else \
               (" [NOT tailorable]" if a["tailorable"] is False else "")
        lines.append(f"  - {a['id']}  {a['name']}{tail}")
        lines.append(f"      authority={a['authority_type']} approver={a['approver']}")
        lines.append(f"      source: {src}")
    lines.append(f"\nUndetermined ({len(out['undetermined'])}):")
    for u in out["undetermined"]:
        for q in u["resolving_questions"]:
            lines.append(f"  ? {q}")
    lines.append(f"\nUpcoming events ({len(out['upcoming_events'])}):")
    for e in out["upcoming_events"]:
        lines.append(f"  {e['sequence']:>2}. {e['name']} [{e['kind']}]")
    lines.append("\nCAVEAT: " + out["caveat"])
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("profile", type=Path)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    out = resolve(profile)
    print(json.dumps(out, indent=2, ensure_ascii=False) if args.json else render_human(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
