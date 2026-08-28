#!/usr/bin/env python3
"""Option C ingest: build raw/manifest.json entries and data/ from aafdid-raw/*.json.

Phase 1 was completed by browser print-to-PDF (waru.edu blocks non-browser
clients) and parsed locally with aafdid-raw/parse_mca.py and
aafdid-raw/parse_cols.py (now tools/parse_mca.py / tools/parse_cols.py; kept
importable in place for re-extraction) into 18 per-table JSON files with
row-level provenance. This script is the third ingest path referenced in the
README Phase 1 runbook ("Option C — pre-parsed local JSON"): it does not fetch
or extract anything itself, it only *models* the already-extracted rows in
aafdid-raw/ into the schema-shaped data/ dataset, the same way a human would
hand-model rows from data/rows/*.json under Option A/B.

Usage:
  python tools/ingest_local_json.py

Idempotent: re-running regenerates data/{pathways,events,sources,requirements,
crosswalk-title10}.json, data/rows/<slug>.json, and the matching raw/manifest.json
entries from aafdid-raw/ alone. See data/DATASET_CARD.md for modeling
conventions and caveats (source-citation parsing, event-name expansion,
approver truncation, etc.) applied here.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_JSON = ROOT / "aafdid-raw"
RAW = ROOT / "raw"
DATA = ROOT / "data"
ROWS_DIR = DATA / "rows"

NOW = datetime.now(timezone.utc).isoformat(timespec="seconds")

PATHWAY_NAMES = {
    "uca": "Urgent Capability Acquisition",
    "mta": "Middle Tier of Acquisition",
    "mca": "Major Capability Acquisition",
    "swa": "Software Acquisition",
    "dbs": "Defense Business Systems",
    "aos": "Acquisition of Services",
}
GOVERNING_DODI = {
    "uca": "DoDI 5000.81", "mta": "DoDI 5000.80", "mca": "DoDI 5000.85",
    "swa": "DoDI 5000.87", "dbs": "DoDI 5000.75", "aos": "DoDI 5000.74",
}


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def row_hash(obj) -> str:
    canon = json.dumps(obj, sort_keys=True, ensure_ascii=False, default=str)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


def excerpt(text: str | None, fallback: str) -> str:
    t = (text or "").strip() or fallback.strip()
    t = re.sub(r"\s+", " ", t)
    if not t:
        t = fallback.strip() or "(no text captured)"
    return (t[:297] + "...") if len(t) > 300 else t


# --------------------------------------------------------------------------
# Citation parsing -> sources.json + crosswalk cross-reference
# --------------------------------------------------------------------------

RE_USC_A = re.compile(
    r"(\d{1,2})\s*U\.?\s?S\.?\s?C\.?\s*(?:§+)?\s*(?:Chapter\s+\w+\s*)?"
    r"(\d{2,4}[A-Za-z]?)(?:\s*[-–]\s*(\d{2,4}[A-Za-z]?))?",
    re.I,
)
RE_USC_B = re.compile(
    r"Section\s+(\d{2,4}[A-Za-z]?)\s+of\s+Title\s+(\d{1,2}),?\s*U\.?\s?S\.?\s?C\.?", re.I)
RE_FORMERLY = re.compile(r"\{formerly\s+([0-9A-Za-z]+)\}", re.I)
RE_DODI = re.compile(r"DoD[Ii]\s*(\d{4}\.\d{1,3})")
RE_PL_A = re.compile(r"P(?:ublic\s+Law|\.?\s?L\.?)\s*\(?P?L?\)?\s*(\d{2,3})\s*[-–]\s*(\d{2,4})", re.I)
RE_PL_B = re.compile(r"§\s*(\d{2,4}),?\s*P\.?L\.?\s*(\d{2,3})\s*[-–]\s*(\d{2,4})", re.I)
RE_FAR = re.compile(r"\bFAR\s*(?:subpart)?\s*(\d{1,3}\.\d{1,4}(?:-\d+)?)", re.I)
RE_DFARS = re.compile(r"\bDFARS\s*(\d{1,3}\.\d{1,4}(?:-\d+)?)", re.I)
RE_DIMGMT = re.compile(r"DI-MGMT-(\d+)")
RE_EIA = re.compile(r"\bEIA-(\d+)")
RE_OMB = re.compile(r"(?:Office of Management and Budget\s+)?Circular\s+A-11", re.I)
RE_FISMA = re.compile(r"Federal Information Security Modernization Act", re.I)


def clean_id(*parts: str) -> str:
    s = ".".join(p for p in parts if p)
    s = re.sub(r"[^a-z0-9.]", "", s.lower())
    s = re.sub(r"\.+", ".", s).strip(".")
    return s or "unspecified"


class SourceRegistry:
    def __init__(self, crosswalk_rows: list[dict]):
        self.by_id: dict[str, dict] = {}
        self._usc_title: dict[str, str] = {}
        for r in crosswalk_rows:
            c = r["columns"]
            for sec, title in ((c.get("old_section"), c.get("old_title")),
                               (c.get("new_section"), c.get("new_title"))):
                if not sec or not title:
                    continue
                m = re.search(r"(\d{2,4}[A-Za-z]?)", sec)
                if m:
                    self._usc_title.setdefault(m.group(1), title)

    def _usc_title_for(self, num: str) -> str:
        return self._usc_title.get(num, "")

    def fixed(self, sid: str, kind: str, citation_current: str, title: str, url: str,
              notes: str = "") -> str:
        """Register (or reuse) a source identified by a caller-chosen id, for cases
        where the row carries no parseable per-row citation string (e.g. the CCA
        Compliance tables, which name evidencing *documents*, not legal citations)."""
        return self._add(sid, kind, citation_current, title, url, notes=notes)

    def _add(self, sid: str, kind: str, citation_current: str, title: str,
              url: str, legacy: list[str] | None = None, notes: str = "") -> str:
        s = self.by_id.get(sid)
        if s is None:
            self.by_id[sid] = {
                "id": sid, "kind": kind, "citation_current": citation_current,
                "citation_legacy": list(dict.fromkeys(legacy or [])),
                "title": title, "url": url, "notes": notes,
            }
        else:
            for leg in (legacy or []):
                if leg not in s["citation_legacy"]:
                    s["citation_legacy"].append(leg)
        return sid

    def parse(self, text: str | None, referencing_url: str, fallback_other: bool = True) -> list[str]:
        """Extract every recognizable citation from `text`. If `fallback_other` and
        nothing matched, fall back to one catch-all 'other' source built from the
        verbatim raw text -- appropriate for short, citation-shaped strings (a
        dedicated "source" column) but NOT for long free-text prose (a "definition"
        or "notes" field), where a no-match should be handled by the caller instead
        of minting a garbage source keyed off an arbitrary prose prefix."""
        text = (text or "").strip()
        if not text or text.lower() in ("none", "n/a"):
            return []
        ids: list[str] = []
        matched_any = False

        for m in RE_USC_A.finditer(text):
            matched_any = True
            title_num, sec, sec_end = m.group(1), m.group(2), m.group(3)
            sid = clean_id(f"{title_num}usc", sec, sec_end or "")
            cite = f"{title_num} U.S.C. § {sec}" + (f"-{sec_end}" if sec_end else "")
            tail = text[m.end():m.end() + 40]
            legacy = []
            fm = RE_FORMERLY.search(tail)
            if fm:
                legacy = [f"{title_num} U.S.C. § {fm.group(1)}"]
            title = self._usc_title_for(sec) or f"Title {title_num} U.S.C. § {sec}"
            self._add(sid, "us_code", cite, title, referencing_url, legacy)
            ids.append(sid)
        for m in RE_USC_B.finditer(text):
            matched_any = True
            sec, title_num = m.group(1), m.group(2)
            sid = clean_id(f"{title_num}usc", sec)
            cite = f"{title_num} U.S.C. § {sec}"
            tail = text[m.end():m.end() + 40]
            legacy = []
            fm = RE_FORMERLY.search(tail)
            if fm:
                legacy = [f"{title_num} U.S.C. § {fm.group(1)}"]
            title = self._usc_title_for(sec) or f"Title {title_num} U.S.C. § {sec}"
            self._add(sid, "us_code", cite, title, referencing_url, legacy)
            ids.append(sid)
        for m in RE_DODI.finditer(text):
            matched_any = True
            num = m.group(1)
            sid = clean_id("dodi", num)
            self._add(sid, "dodi", f"DoDI {num}", f"DoDI {num}", referencing_url)
            ids.append(sid)
        for m in RE_PL_B.finditer(text):
            matched_any = True
            sec, cong, num = m.groups()
            sid = clean_id("pl", cong, num)
            self._add(sid, "other", f"P.L. {cong}-{num} § {sec}",
                      f"Public Law {cong}-{num}", referencing_url)
            ids.append(sid)
        for m in RE_PL_A.finditer(text):
            matched_any = True
            cong, num = m.groups()
            sid = clean_id("pl", cong, num)
            self._add(sid, "other", f"P.L. {cong}-{num}",
                      f"Public Law {cong}-{num}", referencing_url)
            ids.append(sid)
        for m in RE_FAR.finditer(text):
            matched_any = True
            num = m.group(1)
            sid = clean_id("far", num)
            self._add(sid, "regulation", f"FAR {num}", f"Federal Acquisition Regulation {num}",
                      referencing_url)
            ids.append(sid)
        for m in RE_DFARS.finditer(text):
            matched_any = True
            num = m.group(1)
            sid = clean_id("dfars", num)
            self._add(sid, "regulation", f"DFARS {num}",
                      f"Defense Federal Acquisition Regulation Supplement {num}", referencing_url)
            ids.append(sid)
        for m in RE_DIMGMT.finditer(text):
            matched_any = True
            num = m.group(1)
            sid = clean_id("dimgmt", num)
            self._add(sid, "standard", f"DI-MGMT-{num}", f"Data Item Description DI-MGMT-{num}",
                      referencing_url)
            ids.append(sid)
        for m in RE_EIA.finditer(text):
            matched_any = True
            num = m.group(1)
            sid = clean_id("eia", num)
            self._add(sid, "standard", f"EIA-{num}", f"EIA-{num} earned value management standard",
                      referencing_url)
            ids.append(sid)
        if RE_OMB.search(text):
            matched_any = True
            sid = "ombcirculara11"
            self._add(sid, "policy_memorandum", "OMB Circular A-11",
                      "Office of Management and Budget Circular A-11", referencing_url)
            ids.append(sid)
        if RE_FISMA.search(text):
            matched_any = True
            sid = "fisma"
            self._add(sid, "other", "Federal Information Security Modernization Act",
                      "Federal Information Security Modernization Act", referencing_url)
            ids.append(sid)

        if not matched_any and fallback_other:
            sid = clean_id("other", re.sub(r"[^a-z0-9]+", ".", text.lower())[:48])
            self._add(sid, "other", text[:120], text[:120], referencing_url,
                      notes="Verbatim source string; not resolved to a known citation pattern.")
            ids.append(sid)
        # de-dup preserving order
        return list(dict.fromkeys(ids))


# --------------------------------------------------------------------------
# Requirement builder
# --------------------------------------------------------------------------

class Ctx:
    def __init__(self, sources: SourceRegistry):
        self.sources = sources
        self.requirements: list[dict] = []
        self.rows_docs: dict[str, dict] = {}
        self.excluded: list[str] = []  # log of skipped parser-artifact rows
        self.seen_req_ids: set[str] = set()

    def req_id(self, raw_id: str) -> str:
        rid = "req." + re.sub(r"[^a-z0-9_.-]", "-", raw_id.lower())
        base, n = rid, 2
        while rid in self.seen_req_ids:
            rid = f"{base}-{n}"
            n += 1
        self.seen_req_ids.add(rid)
        return rid

    def add_requirement(self, **kw) -> None:
        self.requirements.append(kw)

    def rows_doc(self, slug: str, url: str) -> dict:
        return self.rows_docs.setdefault(slug, {
            "slug": slug, "url": url, "retrieval_mode": "manual_export_pdf_print",
            "extracted_at": NOW, "tables": [{"name": slug, "headers": [], "rows": []}],
        })

    def add_row(self, slug: str, url: str, cells: dict, notes: list[str],
                note_captured: bool) -> tuple[str, int]:
        doc = self.rows_doc(slug, url)
        rows = doc["tables"][0]["rows"]
        idx = len(rows)
        rec = {"row_index": idx, "cells": cells, "notes": notes,
               "note_captured": note_captured}
        rec["row_hash"] = row_hash(rec)
        rows.append(rec)
        return rec["row_hash"], idx


def plain_language(name: str, authority_type: str, pathway_id: str, phase: str = "") -> str:
    auth = {"statutory": "a statutory", "regulatory": "a regulatory",
            "mixed": "a mixed statutory/regulatory", "unspecified": "an"}[authority_type]
    tail = f" {phase}" if phase else ""
    return (f"{name.strip().rstrip('.')} is {auth} information/document requirement under the "
            f"{PATHWAY_NAMES[pathway_id]} ({pathway_id.upper()}) pathway{tail}.")


PROGRAM_TYPE_FIELD = {
    "mdap": {"op": "eq", "field": "is_mdap", "value": True},
    "acat_ii": {"op": "eq", "field": "acat", "value": "ACAT II"},
    "acat_iii_or_below": {"op": "eq", "field": "acat", "value": "ACAT III"},
}


def program_type_predicate(types: list[str]) -> tuple[dict, str]:
    types = [t for t in types if t in PROGRAM_TYPE_FIELD]
    if not types:
        return {"literal": True}, "No program-type restriction captured for this row."
    preds = [PROGRAM_TYPE_FIELD[t] for t in types]
    prose = "Applies to: " + ", ".join(
        {"mdap": "MDAPs", "acat_ii": "ACAT II programs",
         "acat_iii_or_below": "ACAT III or below programs"}[t] for t in types) + "."
    return ({"op": "any", "values": preds} if len(preds) > 1 else preds[0]), prose


# --------------------------------------------------------------------------
# Table-specific processors
# --------------------------------------------------------------------------

def process_mca_milestone_phase(ctx: Ctx, url: str) -> None:
    doc = load(RAW_JSON / "mca_milestone_phase.json")
    event_map = {"mdd": "mca.mdd", "ms_a": "mca.ms_a", "cdd_val": "mca.cdd_val",
                 "dev_rfp_rel": "mca.dev_rfp_rel", "ms_b": "mca.ms_b",
                 "ms_c": "mca.ms_c", "frp_dec": "mca.frp_dec", "other": "mca.other"}
    for r in doc["rows"]:
        events = [event_map[k] for k in r["events"] if k in event_map]
        pred, prose = program_type_predicate(r["program_types"])
        stages = ", ".join(f"{k}={v}" for k, v in r["events"].items())
        if stages:
            prose += f" Applies as {stages} (initial submission vs. update) across those events."
        source_ids = ctx.sources.parse(r["source_raw"], url)
        row_hash_, row_idx_ = ctx.add_row("mca-milestone-phase-info-reqs", url,
                                 {"name": r["name"], "source_raw": r["source_raw"],
                                  "type_raw": r["type_raw"],
                                  "approval_authority": r["approval_authority"],
                                  "applicability_matrix": r["applicability_matrix"],
                                  "footnote_refs": r["footnote_refs"]},
                                 [r["notes"]] if r["notes"] else [], True)
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["mca"],
            authority_type=r["authority_type"],
            tailorable=False if r["authority_type"] == "statutory" else None,
            waiver_authority=None, events=events, applicability=pred,
            applicability_prose=prose, threshold_note=None,
            approver=r["approval_authority"] or None, recipients=[],
            source_ids=source_ids,
            source_excerpt=excerpt(r["notes"], r["name"]),
            notes=r["notes"] or None,
            plain_language_summary=plain_language(r["name"], r["authority_type"], "mca"),
            provenance={"source_url": url, "table_name": doc["table"], "row_index": row_idx_,
                        "retrieved_at": NOW, "row_hash": row_hash_, "note_captured": True},
        )


def process_mca_recurring(ctx: Ctx, url: str) -> None:
    doc = load(RAW_JSON / "mca_recurring.json")
    for i, r in enumerate(doc["rows"]):
        pred, prose = program_type_predicate(list(r["marks"].keys()))
        c = r["columns"]
        notes_full = " ".join(x for x in (r["notes"], c.get("due", "")) if x)
        source_ids = ctx.sources.parse(c.get("source"), url)
        row_hash_, row_idx_ = ctx.add_row("mca-recurring-reporting-requirements", url, c,
                                 [r["notes"]] if r["notes"] else [], True)
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["mca"],
            authority_type=r["authority_type"],
            tailorable=False if r["authority_type"] == "statutory" else None,
            waiver_authority=None, events=["recurring.mca"], applicability=pred,
            applicability_prose=prose + " Recurring per: " + excerpt(c.get("due"), ""),
            threshold_note=None, approver=(c.get("procedure") or "").split(" to ")[0].strip() or None,
            recipients=[p.strip() for p in (c.get("procedure") or "").split(" to ")[1:] if p.strip()],
            source_ids=source_ids, source_excerpt=excerpt(r["notes"] or c.get("due"), r["name"]),
            notes=notes_full or None,
            plain_language_summary=plain_language(r["name"], r["authority_type"], "mca", "(recurring report)"),
            provenance={"source_url": url, "table_name": "Recurring Program Reports",
                        "row_index": row_idx_, "retrieved_at": NOW, "row_hash": row_hash_, "note_captured": True},
        )


def process_mca_exceptions(ctx: Ctx, url: str) -> None:
    doc = load(RAW_JSON / "mca_exceptions.json")
    for r in doc["rows"]:
        pred, prose = program_type_predicate(list(r["marks"].keys()))
        c = r["columns"]
        source_ids = ctx.sources.parse(c.get("source"), url)
        row_hash_, row_idx_ = ctx.add_row("mca-exceptions-waivers-alternative", url, c,
                                 [r["notes"]] if r["notes"] else [], True)
        proc = c.get("procedure") or ""
        parts = [p.strip() for p in proc.split(" to ") if p.strip()]
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["mca"],
            authority_type=r["authority_type"],
            tailorable=False if r["authority_type"] == "statutory" else None,
            waiver_authority=None, events=[], applicability=pred,
            applicability_prose=prose + " Due: " + excerpt(c.get("due"), "unstated") + ".",
            threshold_note=None, approver=(parts[0] if parts else None),
            recipients=parts[1:], source_ids=source_ids,
            source_excerpt=excerpt(r["notes"] or c.get("due"), r["name"]),
            notes=r["notes"] or None,
            plain_language_summary=plain_language(
                r["name"], r["authority_type"], "mca", "(exception, waiver, or alternative requirement)"),
            provenance={"source_url": url, "table_name": "Exceptions, Waivers, and Alternative Management/Reporting",
                        "row_index": row_idx_, "retrieved_at": NOW,
                        "row_hash": row_hash_, "note_captured": True},
        )


def process_mca_prose(ctx: Ctx, filename: str, slug: str, table_field: str = "table") -> None:
    """mca_apb.json / mca_breach.json — hand-transcribed prose definition rows."""
    doc = load(RAW_JSON / filename)
    url = doc["source_url"]
    for r in doc["rows"]:
        threshold_bits = []
        for k, v in {**r.get("thresholds", {}), **r.get("timelines", {})}.items():
            threshold_bits.append(f"{k}={v}")
        threshold_note = "; ".join(threshold_bits) or None
        if r.get("source"):
            source_ids = ctx.sources.parse(r["source"], url)
        else:
            # No dedicated citation column on this row; scan the definition prose
            # for embedded citations (e.g. "...under 10 U.S.C. 4214...") but do not
            # mint a garbage source from arbitrary prose if nothing is found there.
            source_ids = ctx.sources.parse(r["definition"], url, fallback_other=False)
            if not source_ids:
                table_title = doc.get(table_field, "Acquisition Program Baselines")
                source_ids = [ctx.sources.fixed(
                    clean_id("prose", table_title), "other", table_title,
                    f"{table_title} (no dedicated per-row citation captured; policy table "
                    "under DoDI 5000.85 baseline/breach policy)", url)]
        cells = {"name": r["name"], "definition": r["definition"]}
        if r.get("source"):
            cells["source"] = r["source"]
        row_hash_, row_idx_ = ctx.add_row(slug, url, cells, [], True)
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["mca"],
            authority_type="statutory" if r.get("source", "").startswith("10 U.S.C.") else "unspecified",
            tailorable=False if r.get("source", "").startswith("10 U.S.C.") else None,
            waiver_authority=None, events=[], applicability={"literal": True},
            applicability_prose=f"Applies to all MCA programs maintaining an Acquisition Program Baseline; see {doc[table_field]}.",
            threshold_note=threshold_note, approver="MDA", recipients=[],
            source_ids=source_ids, source_excerpt=excerpt(r["definition"], r["name"]),
            notes=r["definition"],
            plain_language_summary=plain_language(
                r["name"], "statutory" if r.get("source", "").startswith("10 U.S.C.") else "unspecified",
                "mca", f"({doc[table_field]})"),
            provenance={"source_url": url, "table_name": doc[table_field],
                        "row_index": row_idx_, "retrieved_at": NOW,
                        "row_hash": row_hash_, "note_captured": True},
        )


def process_mca_csdr(ctx: Ctx) -> None:
    doc = load(RAW_JSON / "mca_csdr.json")
    url = doc["source_url"]
    for r in doc["rows"]:
        when = r["when_required"]
        if isinstance(when, str):
            full_note = when
            m = re.search(r"exceed\s+\$?([\d,]+)\s*million", when, re.I)
            threshold_note = f"> ${m.group(1)} million, then-year dollars" if m else None
        else:
            full_note = " | ".join(f"{k}: {v}" for k, v in when.items())
            threshold_note = None
        source_ids = ctx.sources.parse(doc.get("governing_policy") or full_note, url)
        row_hash_, row_idx_ = ctx.add_row("mca-cost-data-reporting-requirements", url,
                                 {"name": r["name"], "when_required": when}, [], True)
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["mca"],
            authority_type="regulatory", tailorable=None, waiver_authority=None,
            events=[], applicability={"literal": True},
            applicability_prose="See notes: conditions vary by ACAT level, program type, "
                                 "and dollar threshold (copied verbatim).",
            threshold_note=threshold_note, approver="CSDR plan approval authority",
            recipients=[], source_ids=source_ids, source_excerpt=excerpt(full_note, r["name"]),
            notes=full_note,
            plain_language_summary=plain_language(r["name"], "regulatory", "mca", "(CSDR cost reporting)"),
            provenance={"source_url": url, "table_name": doc["table"],
                        "row_index": row_idx_, "retrieved_at": NOW,
                        "row_hash": row_hash_, "note_captured": True},
        )


def process_mca_evms(ctx: Ctx) -> None:
    for filename, slug, kind in (
        ("mca_evms_application.json", "mca-evms-application-requirements", "application"),
        ("mca_evms_reporting.json", "mca-evms-reporting-requirements", "reporting"),
    ):
        doc = load(RAW_JSON / filename)
        url = doc["source_url"]
        for i, r in enumerate(doc["rows"]):
            if kind == "application":
                cval, cols = r["name"], r["columns"]
                applicability_txt, notes_txt, source_txt = cols["applicability"], cols["notes"], cols["source"]
                pdf_page = r["provenance"]["pdf_page"]
                row_id = r["id"]
            else:
                cval, cols = r["contract_value"], r
                applicability_txt, notes_txt, source_txt = r["applicability"], r["notes"], r["source"]
                pdf_page = r["provenance"]["pdf_page"]
                row_id = r["id"]
            m_lt = re.search(r"<\s*\$?([\d,]+)M", cval)
            m_gte = re.search(r"[≥>]\s*\$?([\d,]+)M", cval)
            preds = []
            if m_gte:
                preds.append({"op": "gte", "field": "contract_value_dollars",
                               "value": int(m_gte.group(1).replace(",", "")) * 1_000_000})
            if m_lt:
                preds.append({"op": "lte", "field": "contract_value_dollars",
                               "value": int(m_lt.group(1).replace(",", "")) * 1_000_000 - 1})
            threshold_preds = preds  # [gte?, lte?] on contract_value_dollars
            # Some tiers (typically the lowest) are explicitly "Not required" / optional
            # at PM discretion rather than mandatory -- do not model those as applicable
            # whenever the dollar threshold matches, or a program under the mandatory
            # threshold would be reported as required to do this. Gate them on an
            # undeclared profile field instead so they resolve UNDETERMINED (never
            # falsely TRUE) until a profile explicitly records the PM's election.
            optional = bool(re.search(r"not required", applicability_txt, re.I))
            all_values = [{"op": "eq", "field": "uses_evm", "value": True}]
            all_values.extend(threshold_preds)
            if optional:
                all_values.append({"op": "eq", "field": "pm_elected_optional_evms_reporting",
                                    "value": True})
            pred = {"op": "all", "values": all_values}
            source_ids = ctx.sources.parse(source_txt, url)
            row_hash_, row_idx_ = ctx.add_row(slug, url,
                                     {"contract_value": cval, "applicability": applicability_txt,
                                      "notes": notes_txt, "source": source_txt}, [], True)
            name = f"EVMS {kind} — {cval}" + (" (optional, PM discretion)" if optional else "")
            note_bits = [applicability_txt]
            if optional:
                note_bits.append("NOTE: not a mandatory item at this tier; predicate gates on "
                                  "an undeclared profile field ('pm_elected_optional_evms_reporting') "
                                  "and will always resolve UNDETERMINED, never wrongly TRUE.")
            if notes_txt:
                note_bits.append(notes_txt)
            ctx.add_requirement(
                id=ctx.req_id(row_id), name=name, pathway_ids=["mca"],
                authority_type="unspecified", tailorable=None, waiver_authority=None,
                events=[] if kind == "application" else ["recurring.mca"],
                applicability=pred,
                applicability_prose=f"EVMS {kind} threshold: {cval} (then-year dollars). {applicability_txt}",
                threshold_note=f"{cval} (then-year dollars)", approver=None, recipients=[],
                source_ids=source_ids, source_excerpt=excerpt(notes_txt or applicability_txt, cval),
                notes=" ".join(note_bits),
                plain_language_summary=plain_language(name, "unspecified", "mca"),
                provenance={"source_url": url, "table_name": f"EVMS {kind.title()} Requirements",
                            "row_index": row_idx_, "retrieved_at": NOW, "row_hash": row_hash_,
                            "note_captured": True},
            )


def process_cca(ctx: Ctx, filename: str, slug: str, pathway_id: str) -> None:
    doc = load(RAW_JSON / filename)
    url = doc["source_url"]
    # These tables' rows carry an "action" + "documentation" (evidencing artifact,
    # e.g. "ICD, AoA, APB") column pair, not a per-row legal citation -- the
    # governing authority is the Clinger-Cohen Act itself, named by the table
    # (see docs/GLOSSARY.md: "CCA -- Clinger-Cohen Act"). One shared source per
    # pathway's CCA table stands in for all its rows, rather than misparsing the
    # "documentation" artifact names as if they were citations.
    cca_sid = ctx.sources.fixed(
        f"cca.{pathway_id}", "other", "Clinger-Cohen Act (CCA)",
        f"Clinger-Cohen Act compliance, as named by this AAFDID table ({doc.get('table', 'CCA Compliance')})",
        url, notes="No per-row statutory citation was captured in this table; rows list an "
                    "evidencing document (e.g. ICD, AoA, APB), not a citation. See "
                    "docs/GLOSSARY.md for the CCA definition used in this repository.")
    for r in doc["rows"]:
        c = r["columns"]
        source_ids = [cca_sid]
        row_hash_, row_idx_ = ctx.add_row(slug, url, c, [], True)
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=re.sub(r"^\d+\.\s*", "", r["name"]),
            pathway_ids=[pathway_id], authority_type=r["authority_type"],
            tailorable=None, waiver_authority=None, events=[], applicability={"literal": True},
            applicability_prose="Clinger-Cohen Act (CCA) compliance action; applies to all "
                                 f"{PATHWAY_NAMES[pathway_id]} programs subject to CCA determination.",
            threshold_note=None, approver=None, recipients=[], source_ids=source_ids,
            source_excerpt=excerpt(c.get("documentation"), r["name"]),
            notes=f"Evidenced by: {c.get('documentation')}" if c.get("documentation") else None,
            plain_language_summary=(f"{re.sub(r'^\\d+\\.\\s*', '', r['name'])} — a Clinger-Cohen Act "
                                     f"compliance action, evidenced by {c.get('documentation') or 'unstated documentation'}."),
            provenance={"source_url": url, "table_name": doc.get("table", "CCA Compliance"),
                        "row_index": row_idx_, "retrieved_at": NOW,
                        "row_hash": row_hash_, "note_captured": True},
        )


def process_mta_statutory(ctx: Ctx) -> None:
    doc = load(RAW_JSON / "mta.json")
    url = doc["source_url"]
    for r in doc["rows"]:
        marks = set(r["marks"].keys())
        if marks == {"major", "non_major"} or not marks:
            pred, prose = {"literal": True}, "Applies to both major and non-major MTA systems."
        elif marks == {"major"}:
            pred = {"op": "eq", "field": "is_major_system", "value": True}
            prose = ("Applies to major MTA systems only. NOTE: 'is_major_system' is not yet a "
                     "declared field in schema/program-profile.schema.json — this predicate "
                     "always resolves UNDETERMINED until the intake schema adds it.")
        else:
            pred = {"op": "eq", "field": "is_major_system", "value": False}
            prose = ("Applies to non-major MTA systems only. NOTE: 'is_major_system' is not yet "
                     "a declared field in schema/program-profile.schema.json — this predicate "
                     "always resolves UNDETERMINED until the intake schema adds it.")
        c = r["columns"]
        source_ids = ctx.sources.parse(c.get("source"), url)
        row_hash_, row_idx_ = ctx.add_row("mta-statutory-regulatory-requirements", url, c,
                                 [r["notes"]] if r["notes"] else [], bool(r["notes"]))
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["mta"],
            authority_type=r["authority_type"],
            tailorable=False if r["authority_type"] == "statutory" else None,
            waiver_authority=None, events=[], applicability=pred, applicability_prose=prose,
            threshold_note=None, approver=c.get("approval") or None, recipients=[],
            source_ids=source_ids,
            source_excerpt=excerpt(r["notes"], r["name"]),
            notes=r["notes"] or None,
            plain_language_summary=plain_language(r["name"], r["authority_type"], "mta"),
            provenance={"source_url": url, "table_name": "MTA — Statutory/Regulatory Requirements",
                        "row_index": row_idx_, "retrieved_at": NOW,
                        "row_hash": row_hash_, "note_captured": bool(r["notes"])},
        )


MTA_PHASE_EVENT = {
    "At MTA Program Entrance": "mta.program_entrance",
    "Throughout MTA Program Execution": "mta.program_execution",
    "At MTA Program Exit": "mta.program_exit",
}


def process_mta_program_info(ctx: Ctx) -> None:
    doc = load(RAW_JSON / "mta_program_info.json")
    url = doc["source_url"]
    for r in doc["rows"]:
        if r["name"].strip().upper() == "REQUIREMENT":
            ctx.excluded.append(f"mta_program_info.json: skipped header artifact row '{r['name']}'")
            continue
        c = r["columns"]
        marks = [k for k in ("major", "non_major", "exceeds_mdap") if c.get(k, "").strip() == "x"]
        preds = []
        if "major" in marks:
            preds.append({"op": "eq", "field": "is_major_system", "value": True})
        if "non_major" in marks:
            preds.append({"op": "eq", "field": "is_major_system", "value": False})
        if "exceeds_mdap" in marks:
            preds.append({"op": "eq", "field": "is_mdap", "value": True})
        if len(preds) >= 3:
            pred = {"literal": True}
        elif len(preds) > 1:
            pred = {"op": "any", "values": preds}
        elif preds:
            pred = preds[0]
        else:
            pred = {"literal": True}
        event = MTA_PHASE_EVENT.get(c.get("due", "").strip())
        source_ids = ctx.sources.parse(c.get("source"), url)
        row_hash_, row_idx_ = ctx.add_row("mta-program-information-requirements", url, c, [], True)
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["mta"],
            authority_type="unspecified", tailorable=None, waiver_authority=None,
            events=[event] if event else [], applicability=pred,
            applicability_prose=f"Submission to OSD required for: {', '.join(marks) or 'unstated'}. "
                                 f"Due: {c.get('due', 'unstated')}.",
            threshold_note=None, approver="DA" if "ADM" in r["name"] or "decision" in r["name"].lower() else None,
            recipients=["OSD"], source_ids=source_ids,
            source_excerpt=excerpt(r["name"], r["name"]), notes=None,
            plain_language_summary=plain_language(r["name"], "unspecified", "mta",
                                                    f"(OSD submission deliverable, due {c.get('due', 'unstated')})"),
            provenance={"source_url": url, "table_name": "MTA — Submission Deliverables and Timelines to OSD",
                        "row_index": row_idx_, "retrieved_at": NOW,
                        "row_hash": row_hash_, "note_captured": True},
        )


def process_swa(ctx: Ctx) -> None:
    doc = load(RAW_JSON / "swa.json")
    url = doc["source_url"]
    phase_event = {
        "Each Decision Point": "swa.each_decision_point",
        "Entering the Planning Phase": "swa.entering_planning_phase",
        "Entering the Execution Phase": "swa.entering_execution_phase",
        "During the Execution Phase": "swa.during_execution_phase",
    }
    for r in doc["rows"]:
        c = r["columns"]
        event = phase_event.get(c.get("execution_phase", "").strip())
        source_ids = ctx.sources.parse(c.get("source"), url)
        row_hash_, row_idx_ = ctx.add_row("swa-application-embedded-sw-info-reqs", url, c,
                                 [r["notes"]] if r["notes"] else [], True)
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["swa"],
            authority_type=r["authority_type"],
            tailorable=False if r["authority_type"] == "statutory" else None,
            waiver_authority=None, events=[event] if event else [], applicability={"literal": True},
            applicability_prose=f"Due: {c.get('execution_phase', 'unstated')}. Type: {c.get('type', 'unstated')}.",
            threshold_note=None, approver=None, recipients=[], source_ids=source_ids,
            source_excerpt=excerpt(r["notes"] or r["name"], r["name"]), notes=r["notes"] or None,
            plain_language_summary=plain_language(r["name"], r["authority_type"], "swa"),
            provenance={"source_url": url, "table_name": "SWA — Application and Embedded SW Information Requirements",
                        "row_index": row_idx_, "retrieved_at": NOW,
                        "row_hash": row_hash_, "note_captured": True},
        )


def process_dbs(ctx: Ctx) -> None:
    doc = load(RAW_JSON / "dbs.json")
    url = doc["source_url"]
    dp_event = {
        "Solution Analysis ATP": "dbs.solution_analysis_atp",
        "Functional Requirements ATP": "dbs.functional_requirements_atp",
        "Acquisition ATP": "dbs.acquisition_atp",
        "Contract Award": "dbs.contract_award",
        "Limited Deployment ATP(s)": "dbs.limited_deployment_atp",
        "Full Deployment ATP": "dbs.full_deployment_atp",
        "Capability Support ATP": "dbs.capability_support_atp",
    }
    for r in doc["rows"]:
        c = r["columns"]
        if r["name"].strip().lower() == "none" or c.get("decision_point", "").strip().upper() == "N/A":
            ctx.excluded.append(f"dbs.json: skipped closing marker row '{r['name']}' "
                                 f"(decision_point={c.get('decision_point')!r})")
            continue
        event = dp_event.get(c.get("decision_point", "").strip())
        source_ids = ctx.sources.parse(c.get("source"), url)
        row_hash_, row_idx_ = ctx.add_row("dbs-statutory-requirements", url, c, [], True)
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["dbs"],
            authority_type=r["authority_type"],
            tailorable=False if r["authority_type"] == "statutory" else None,
            waiver_authority=None, events=[event] if event else [], applicability={"literal": True},
            applicability_prose=f"Execution phase: {c.get('execution_phase', 'unstated')}; "
                                 f"decision point: {c.get('decision_point', 'unstated')}.",
            threshold_note=None, approver=None, recipients=[], source_ids=source_ids,
            source_excerpt=excerpt(r["name"], r["name"]), notes=None,
            plain_language_summary=plain_language(r["name"], r["authority_type"], "dbs"),
            provenance={"source_url": url, "table_name": "DBS — Statutory Requirements",
                        "row_index": row_idx_, "retrieved_at": NOW,
                        "row_hash": row_hash_, "note_captured": True},
        )


def process_uca(ctx: Ctx) -> None:
    doc = load(RAW_JSON / "uca.json")
    url = doc["source_url"]
    ev_map = {"development": "uca.development", "production": "uca.production", "other": "uca.other"}
    for r in doc["rows"]:
        marks = r["marks"]
        events = [ev_map[k] for k in marks if k in ev_map]
        pred, prose = program_type_predicate(
            [k for k in marks if k in ("acat_ii", "acat_iii_or_below")])
        c = r["columns"]
        source_ids = ctx.sources.parse(c.get("source"), url)
        row_hash_, row_idx_ = ctx.add_row("uca-unique-information-requirements", url, c,
                                 [r["notes"]] if r["notes"] else [], True)
        ctx.add_requirement(
            id=ctx.req_id(r["id"]), name=r["name"], pathway_ids=["uca"],
            authority_type=r["authority_type"],
            tailorable=False if r["authority_type"] == "statutory" else None,
            waiver_authority=None, events=events, applicability=pred, applicability_prose=prose,
            threshold_note=None, approver=None, recipients=[], source_ids=source_ids,
            source_excerpt=excerpt(r["notes"], r["name"]), notes=r["notes"] or None,
            plain_language_summary=plain_language(r["name"], r["authority_type"], "uca"),
            provenance={"source_url": url, "table_name": "UCA — Unique Information Requirements",
                        "row_index": row_idx_, "retrieved_at": NOW,
                        "row_hash": row_hash_, "note_captured": True},
        )


# --------------------------------------------------------------------------
# Pathways, events, crosswalk
# --------------------------------------------------------------------------

def build_events() -> list[dict]:
    E = []

    def ev(id_, pathway_id, kind, name, seq, desc, da=None):
        E.append({"id": id_, "pathway_id": pathway_id, "kind": kind, "name": name,
                  "sequence": seq, "description": desc, "decision_authority": da})

    ev("mca.mdd", "mca", "decision_point", "Materiel Development Decision (MDD)", 0,
       "Entry point into the MCA lifecycle; mandatory decision point before entering "
       "any phase of the acquisition system.", "MDA")
    ev("mca.ms_a", "mca", "milestone", "Milestone A", 1,
       "Milestone approval to enter the Technology Maturation and Risk Reduction phase.", "MDA")
    ev("mca.cdd_val", "mca", "decision_point", "Capability Development Document (CDD) Validation", 2,
       "Validation of the CDD by the requirements validation authority.", None)
    ev("mca.dev_rfp_rel", "mca", "decision_point", "Development RFP Release Decision Point", 3,
       "Decision point authorizing release of the Engineering and Manufacturing "
       "Development request for proposals.", "MDA")
    ev("mca.ms_b", "mca", "milestone", "Milestone B", 4,
       "Milestone approval to enter Engineering and Manufacturing Development.", "MDA")
    ev("mca.ms_c", "mca", "milestone", "Milestone C", 5,
       "Milestone approval to enter Production and Deployment (or, for software-intensive "
       "programs without procurement, limited deployment).", "MDA")
    ev("mca.frp_dec", "mca", "milestone", "Full-Rate Production / Full Deployment Decision", 6,
       "Decision authorizing full-rate production or full deployment.", "MDA")
    ev("mca.other", "mca", "conditional", "Other (as required)", 7,
       "Catch-all column in the source table for applicability outside the named "
       "milestones/decision points (e.g. as-required updates); expanded here from the "
       "table's 'OTHER' column, not a named event in DoDI 5000.85 itself.", None)
    ev("recurring.mca", "mca", "recurring", "Recurring reporting (ongoing)", 99,
       "Synthetic event marking recurring/periodic MCA reports not tied to a single "
       "lifecycle milestone (e.g. DAES, MSAR, UCR).", None)

    ev("mta.program_entrance", "mta", "phase_entry", "MTA Program Entrance", 0,
       "Point at which a program enters the Middle Tier of Acquisition pathway "
       "(ADM signed by the Decision Authority starts the MTA clock).", "DA")
    ev("mta.program_execution", "mta", "recurring", "Throughout MTA Program Execution", 1,
       "Ongoing submissions required for the duration of MTA program execution.", None)
    ev("mta.program_exit", "mta", "phase_exit", "At MTA Program Exit", 2,
       "Point at which an MTA program exits the pathway (transition, termination, "
       "or outcome determination).", "DA")

    ev("swa.entering_planning_phase", "swa", "phase_entry", "Entering the Planning Phase", 0,
       "Entry into the SWA Planning phase.", None)
    ev("swa.entering_execution_phase", "swa", "phase_entry", "Entering the Execution Phase", 1,
       "Entry into the SWA Execution phase.", None)
    ev("swa.during_execution_phase", "swa", "recurring", "During the Execution Phase", 2,
       "Ongoing, throughout SWA Execution.", None)
    ev("swa.each_decision_point", "swa", "conditional", "Each Decision Point", 3,
       "Applies at every SWA decision point (SWA has no fixed milestones; decision "
       "points are set by the Decision Authority per DoDI 5000.87).", "DA")

    ev("uca.development", "uca", "milestone", "Development Milestone", 0,
       "UCA milestone authorizing entry into development.", "MDA / Service level (if not "
       "under DOT&E oversight)")
    ev("uca.production", "uca", "milestone", "Production and Deployment Milestone", 1,
       "UCA milestone authorizing production and deployment.", "MDA / Service level (if not "
       "under DOT&E oversight)")
    ev("uca.other", "uca", "conditional", "Other", 2,
       "Catch-all column in the source table for UCA information requirements applying "
       "outside the Development/Production milestones (e.g. disposition report, RAA "
       "recommendation).", None)

    dp = [
        ("dbs.solution_analysis_atp", "decision_point", "Solution Analysis ATP",
         "Authority to Proceed into Solution Analysis (execution phase: Capability Need Identification)."),
        ("dbs.functional_requirements_atp", "decision_point", "Functional Requirements ATP",
         "Authority to Proceed into Functional Requirements definition (execution phase: Solution Analysis)."),
        ("dbs.acquisition_atp", "decision_point", "Acquisition ATP",
         "Authority to Proceed into Acquisition (execution phase: Functional Requirements & Acquisition Planning)."),
        ("dbs.contract_award", "milestone", "Contract Award",
         "Contract award (execution phase: Functional Requirements & Acquisition Planning)."),
        ("dbs.limited_deployment_atp", "decision_point", "Limited Deployment ATP(s)",
         "Authority to Proceed into Limited Deployment (execution phase: Functional Requirements & Acquisition Planning)."),
        ("dbs.full_deployment_atp", "decision_point", "Full Deployment ATP",
         "Authority to Proceed into Full Deployment (execution phase: Functional Requirements & Acquisition Planning)."),
        ("dbs.capability_support_atp", "decision_point", "Capability Support ATP",
         "Authority to Proceed into Capability Support (execution phase: Acquisition Testing & Deployment)."),
    ]
    for i, (id_, kind, name, desc) in enumerate(dp):
        ev(id_, "dbs", kind, name, i, desc, None)

    return E


def build_pathways(rows_docs_present: set[str]) -> list[dict]:
    manifest_urls = {e["slug"]: e["url"] for e in load(RAW / "manifest.json")["entries"]}
    P = []

    def slug_url(slug: str) -> str:
        return manifest_urls.get(slug, f"https://www.waru.edu/aafdid/{slug}")

    P.append({
        "id": "uca", "name": PATHWAY_NAMES["uca"], "governing_dodi": GOVERNING_DODI["uca"],
        "description": "Urgent Capability Acquisition: fields capability urgently to meet a "
                        "specific, urgent operational need, layering a small set of unique "
                        "information requirements on top of whichever other pathway a program "
                        "would otherwise use.",
        "selection_cues": ["Fielding capability urgently to meet a specific, urgent operational need",
                            "JUON/JEON or Service urgent operational need designation",
                            "Time-critical warfighter capability gap"],
        "lifecycle_summary": "No AAFDID overview page for UCA was captured in this extraction "
                              "(see EXTRACTION_REPORT.md); this summary is limited to what the "
                              "UCA Unique Information Requirements table itself shows: a "
                              "Development Milestone and a Production and Deployment Milestone, "
                              "each gated on ACAT level, plus items applying at other decision points.",
        "overview_url": slug_url("uca-overview"), "aaf_url": slug_url("aaf-uca"),
        "resources_url": None, "requirements_status": "published",
    })
    P.append({
        "id": "mta", "name": PATHWAY_NAMES["mta"], "governing_dodi": GOVERNING_DODI["mta"],
        "description": "Middle Tier of Acquisition: rapid prototyping or rapid fielding of "
                        "residual or fully-functioning capability within an approved MTA "
                        "program, bypassing some traditional milestone oversight.",
        "selection_cues": ["Rapid prototyping (fielding within 5 years) or rapid fielding "
                            "(production start within 6 months) of proven technology",
                            "Program bypassing traditional milestone-based (MCA) oversight",
                            "Major or non-major system designation drives applicability of "
                            "individual statutory/regulatory items"],
        "lifecycle_summary": "No AAFDID overview page for MTA was captured in this extraction "
                              "(see EXTRACTION_REPORT.md). Structurally, the captured tables show "
                              "an MTA Program Entrance (ADM signed by the Decision Authority starts "
                              "the MTA clock), submissions throughout program execution, and an "
                              "MTA Program Exit; statutory/regulatory items apply by major/non-major "
                              "system designation rather than by named milestone.",
        "overview_url": slug_url("mta-overview"), "aaf_url": slug_url("aaf-mta"),
        "resources_url": None, "requirements_status": "published",
    })
    P.append({
        "id": "mca", "name": PATHWAY_NAMES["mca"], "governing_dodi": GOVERNING_DODI["mca"],
        "description": "Major Capability Acquisition: the traditional milestone-based "
                        "acquisition lifecycle (Milestones A/B/C to Full-Rate Production/Full "
                        "Deployment) for MDAPs and other ACAT-designated programs.",
        "selection_cues": ["Traditional lifecycle program proceeding through Milestone A/B/C to "
                            "FRP/FD", "MDAP or ACAT I/II/III designation",
                            "Program managed against an Acquisition Program Baseline (APB)"],
        "lifecycle_summary": "No AAFDID overview page for MCA was captured in this extraction "
                              "(see EXTRACTION_REPORT.md). Structurally, the Milestone and Phase "
                              "Information Requirements table shows the sequence Materiel "
                              "Development Decision -> Milestone A -> CDD Validation -> "
                              "Development RFP Release -> Milestone B -> Milestone C -> "
                              "Full-Rate Production/Full Deployment Decision, plus an 'other' "
                              "column for items applying outside those points and a set of "
                              "recurring statutory/regulatory reports (DAES, MSAR, UCR) for MDAPs.",
        "overview_url": slug_url("mca-overview"), "aaf_url": slug_url("aaf-mca"),
        "resources_url": None, "requirements_status": "published",
    })

    swa = load(RAW_JSON / "swa_overview.json")
    P.append({
        "id": "swa", "name": PATHWAY_NAMES["swa"], "governing_dodi": GOVERNING_DODI["swa"],
        "description": swa["overview_text"],
        "selection_cues": ["Programs managed along software acquisition pathways (application "
                            "or embedded)", "Values working software over comprehensive "
                            "documentation; no traditional milestones", "Statutorily not to be "
                            "treated as an MDAP (FY20 NDAA §800) absent specific USD(A&S)/SAE direction"],
        "lifecycle_summary": swa["statutory_text"] + " " + swa["regulatory_text"],
        "overview_url": swa["source_url"], "aaf_url": slug_url("aaf-software"),
        "resources_url": None, "requirements_status": "published",
    })
    P.append({
        "id": "dbs", "name": PATHWAY_NAMES["dbs"], "governing_dodi": GOVERNING_DODI["dbs"],
        "description": "Defense Business Systems: acquisition of business systems/capabilities "
                        "supporting business operations, governed by 10 U.S.C. 2222 business "
                        "process reengineering and enterprise architecture requirements.",
        "selection_cues": ["Business system/capability supporting business operations "
                            "(not a weapon system)", "Progresses through Authority to Proceed "
                            "(ATP) decision points rather than MCA milestones"],
        "lifecycle_summary": "No AAFDID overview page for DBS was captured in this extraction "
                              "(see EXTRACTION_REPORT.md). Structurally, the DBS Statutory "
                              "Requirements table shows execution phases Capability Need "
                              "Identification -> Solution Analysis -> Functional Requirements & "
                              "Acquisition Planning -> Acquisition Testing & Deployment -> "
                              "Capability Support, gated by Authority to Proceed (ATP) decision "
                              "points and Contract Award.",
        "overview_url": slug_url("dbs-overview"), "aaf_url": slug_url("aaf-dbs"),
        "resources_url": None, "requirements_status": "published",
    })

    aos = load(RAW_JSON / "aos_overview.json")
    P.append({
        "id": "aos", "name": PATHWAY_NAMES["aos"], "governing_dodi": GOVERNING_DODI["aos"],
        "description": aos["overview_text"],
        "selection_cues": ["Services acquisition (not a system/end-item acquisition)"],
        "lifecycle_summary": aos["regulatory_text"] + " Statutory sections referenced by the "
                              "overview page: " + "; ".join(
                                  f"{k} ({v})" for k, v in aos["statutory_sections"].items()) + ".",
        "overview_url": aos["source_url"], "aaf_url": slug_url("aaf-services"),
        "resources_url": "https://aaf.dau.edu/aos/resources", "requirements_status": "not_yet_published",
    })
    return P


def build_crosswalk() -> list[dict]:
    doc = load(RAW_JSON / "title10_crosswalk.json")
    url = doc["source_url"]
    out = []
    for r in doc["rows"]:
        c = r["columns"]
        old_t, new_t = c.get("old_title", ""), c.get("new_title", "")
        out.append({
            "legacy": c.get("old_section", ""), "current": c.get("new_section", ""),
            "title": new_t or old_t,
            "effective_note": None if old_t == new_t else
            f"Title changed from '{old_t}' to '{new_t}'." if old_t and new_t else None,
            "provenance": {"source_url": url, "pdf_page": r["provenance"]["pdf_page"],
                           "row_hash": row_hash(c)},
        })
    return out


# --------------------------------------------------------------------------
# Manifest update
# --------------------------------------------------------------------------

def update_manifest(covered_urls: dict[str, str]) -> None:
    manifest = load(RAW / "manifest.json")
    by_url = {e["url"]: e for e in manifest["entries"]}
    updated = 0
    for url, raw_filename in covered_urls.items():
        entry = by_url.get(url)
        if entry is None:
            continue
        src = RAW_JSON / raw_filename
        entry.update({
            "timestamp": NOW, "status": "fetched", "http_status": None,
            "sha256": sha256_file(src), "saved_to": f"aafdid-raw/{raw_filename}",
            "retrieval_mode": "browser_print_to_pdf",
        })
        entry.pop("reason", None)
        entry.pop("error", None)
        updated += 1
    save(RAW / "manifest.json", manifest)
    print(f"[manifest] updated {updated} entries to status=fetched")


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main() -> int:
    crosswalk_rows = load(RAW_JSON / "title10_crosswalk.json")["rows"]
    sources = SourceRegistry(crosswalk_rows)
    ctx = Ctx(sources)

    manifest_urls = {e["slug"]: e["url"] for e in load(RAW / "manifest.json")["entries"]}
    process_mca_milestone_phase(ctx, manifest_urls["mca-milestone-phase-info-reqs"])
    process_mca_recurring(ctx, manifest_urls["mca-recurring-reporting-requirements"])
    process_mca_exceptions(ctx, manifest_urls["mca-exceptions-waivers-alternative"])
    process_mca_prose(ctx, "mca_apb.json", "mca-acquisition-program-baselines")
    process_mca_prose(ctx, "mca_breach.json", "mca-statutory-program-breach-definitions")
    process_mca_csdr(ctx)
    process_mca_evms(ctx)
    process_cca(ctx, "mca_cca.json", "mca-cca-compliance", "mca")
    process_cca(ctx, "swa_cca.json", "swa-clinger-cohen-act-compliance", "swa")
    process_mta_statutory(ctx)
    process_mta_program_info(ctx)
    process_swa(ctx)
    process_dbs(ctx)
    process_uca(ctx)

    pathways = build_pathways(set(ctx.rows_docs.keys()))
    events = build_events()
    crosswalk = build_crosswalk()

    save(DATA / "pathways.json", pathways)
    save(DATA / "events.json", events)
    save(DATA / "sources.json", sorted(sources.by_id.values(), key=lambda s: s["id"]))
    save(DATA / "requirements.json", ctx.requirements)
    save(DATA / "crosswalk-title10.json", crosswalk)
    for slug, doc in ctx.rows_docs.items():
        save(ROWS_DIR / f"{slug}.json", doc)

    covered = {doc["url"]: None for doc in ctx.rows_docs.values()}
    slug_to_file = {
        "mca-milestone-phase-info-reqs": "mca_milestone_phase.json",
        "mca-recurring-reporting-requirements": "mca_recurring.json",
        "mca-exceptions-waivers-alternative": "mca_exceptions.json",
        "mca-acquisition-program-baselines": "mca_apb.json",
        "mca-statutory-program-breach-definitions": "mca_breach.json",
        "mca-cost-data-reporting-requirements": "mca_csdr.json",
        "mca-evms-application-requirements": "mca_evms_application.json",
        "mca-evms-reporting-requirements": "mca_evms_reporting.json",
        "mca-cca-compliance": "mca_cca.json",
        "swa-clinger-cohen-act-compliance": "swa_cca.json",
        "mta-statutory-regulatory-requirements": "mta.json",
        "mta-program-information-requirements": "mta_program_info.json",
        "swa-application-embedded-sw-info-reqs": "swa.json",
        "dbs-statutory-requirements": "dbs.json",
        "uca-unique-information-requirements": "uca.json",
        "swa-overview": "swa_overview.json",
        "aos-overview": "aos_overview.json",
        "title-10-changes": "title10_crosswalk.json",
    }
    covered_urls = {manifest_urls[slug]: fn for slug, fn in slug_to_file.items()}
    update_manifest(covered_urls)

    print(f"\nBuilt {len(pathways)} pathways, {len(events)} events, "
          f"{len(sources.by_id)} sources, {len(ctx.requirements)} requirements, "
          f"{len(crosswalk)} crosswalk entries.")
    if ctx.excluded:
        print(f"\n{len(ctx.excluded)} rows excluded as parser artifacts (see data/DATASET_CARD.md):")
        for x in ctx.excluded:
            print(f"  - {x}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
