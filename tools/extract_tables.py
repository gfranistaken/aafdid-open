#!/usr/bin/env python3
"""Extract every table row (including expandable note text) from fetched bodies.

Python 3.11; stdlib + openpyxl.

Reads raw/<slug>.body for every manifest entry with status "fetched" and writes
data/rows/<slug>.json:

  {"slug", "url", "retrieval_mode", "extracted_at",
   "tables": [{"name", "headers", "rows": [
       {"row_index", "cells": {header: text}, "notes": [verbatim note text],
        "note_captured": bool, "row_hash": sha256}]}]}

note_captured is false when a row appears to reference expandable/hidden note
content that the extractor could not recover (e.g., JS-loaded). Rows with
note_captured=false are logged in EXTRACTION_REPORT.md and must never be
silently dropped downstream.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW, DATA = ROOT / "raw", ROOT / "data" / "rows"
DATA.mkdir(parents=True, exist_ok=True)

NOTE_MARKER = re.compile(r"(?i)expand|click|note\b|show more")


def row_hash(cells: dict, notes: list[str]) -> str:
    canon = json.dumps({"cells": cells, "notes": notes}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


class TableParser(HTMLParser):
    """Capture tables as rows of cell text, including <details>/<summary> notes."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tables: list[dict] = []
        self._table_depth = 0
        self._rows: list[dict] = []
        self._row: dict | None = None
        self._cell: list[str] | None = None
        self._headers: list[str] = []
        self._in_thead = False
        self._in_details = 0
        self._details_buf: list[str] = []
        self._notes: list[str] = []

    # -- helpers -------------------------------------------------------
    def _text_target(self) -> list[str] | None:
        if self._in_details:
            return self._details_buf
        return self._cell

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self._table_depth += 1
            if self._table_depth == 1:
                self._rows, self._headers, self._notes = [], [], []
        elif tag == "thead":
            self._in_thead = True
        elif tag == "tr" and self._table_depth:
            self._row = {"cells": {}, "notes": []}
        elif tag in ("td", "th") and self._row is not None:
            self._cell = []
        elif tag in ("details", "summary") and self._table_depth:
            self._in_details += 1
            self._details_buf = []

    def handle_endtag(self, tag):
        if tag == "table" and self._table_depth:
            self._table_depth -= 1
            if self._table_depth == 0:
                self.tables.append({"name": self._guess_name(), "headers": self._headers,
                                    "rows": self._rows})
        elif tag == "thead":
            self._in_thead = False
        elif tag == "tr" and self._row is not None:
            if self._in_thead and not self._headers and self._row["cells"]:
                self._headers = [v for k, v in sorted(self._row["cells"].items())]
            else:
                self._finish_row()
            self._row = None
        elif tag in ("td", "th") and self._cell is not None:
            text = " ".join("".join(self._cell).split())
            idx = len(self._row["cells"])
            self._row["cells"][str(idx)] = text
            self._cell = None
        elif tag in ("details", "summary") and self._in_details:
            note_text = " ".join("".join(self._details_buf).split())
            if note_text and self._notes and note_text != self._notes[-1]:
                self._notes.append(note_text)
            elif note_text and not self._notes:
                self._notes.append(note_text)
            self._in_details -= 1

    def handle_data(self, data):
        target = self._text_target()
        if target is not None:
            target.append(data)

    def _finish_row(self):
        cells = {self._headers[i] if i < len(self._headers) else f"col_{k}": v
                 for i, (k, v) in enumerate(sorted(self._row["cells"].items(),
                                                   key=lambda kv: int(kv[0])))}
        if not any(cells.values()):
            return
        suspicious = any(NOTE_MARKER.search(v or "") for v in cells.values())
        note_captured = bool(self._notes) or not suspicious
        self._rows.append({
            "row_index": len(self._rows),
            "cells": cells,
            "notes": list(self._notes),
            "note_captured": note_captured,
            "row_hash": row_hash(cells, self._notes),
        })
        self._notes = []

    def _guess_name(self) -> str:
        return f"table_{len(self.tables) + 1}"


def extract_html(slug: str, url: str, mode: str, body: bytes) -> dict:
    p = TableParser()
    p.feed(body.decode("utf-8", errors="replace"))
    return {
        "slug": slug, "url": url, "retrieval_mode": mode,
        "extracted_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "tables": p.tables,
    }


def extract_xlsx(slug: str, url: str, mode: str, path: Path) -> dict:
    from openpyxl import load_workbook  # deferred: only needed for xlsx
    wb = load_workbook(path, data_only=True, read_only=True)
    tables = []
    for ws in wb.worksheets:
        rows_iter = ws.iter_rows(values_only=True)
        headers: list[str] = []
        rows = []
        for raw in rows_iter:
            vals = [("" if v is None else str(v)).strip() for v in raw]
            if not any(vals):
                continue
            if not headers:
                headers = vals
                continue
            cells = {h: v for h, v in zip(headers, vals) if v}
            notes = [v for k, v in cells.items() if re.search(r"(?i)note", k)]
            rows.append({"row_index": len(rows), "cells": cells, "notes": notes,
                         "note_captured": True, "row_hash": row_hash(cells, notes)})
        if headers or rows:
            tables.append({"name": ws.title, "headers": headers, "rows": rows})
    return {"slug": slug, "url": url, "retrieval_mode": mode,
            "extracted_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "tables": tables}


def main() -> int:
    manifest = json.loads((RAW / "manifest.json").read_text(encoding="utf-8"))
    total_rows = note_misses = 0
    for entry in manifest["entries"]:
        if entry.get("status") != "fetched":
            continue
        body_path = RAW / f"{entry['slug']}.body"
        if not body_path.exists():
            continue
        if body_path.suffix == ".xlsx" or entry["url"].lower().endswith(".xlsx"):
            doc = extract_xlsx(entry["slug"], entry["url"], entry["retrieval_mode"], body_path)
        else:
            doc = extract_html(entry["slug"], entry["url"], entry["retrieval_mode"],
                               body_path.read_bytes())
        out = DATA / f"{entry['slug']}.json"
        out.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        n = sum(len(t["rows"]) for t in doc["tables"])
        miss = sum(1 for t in doc["tables"] for r in t["rows"] if not r["note_captured"])
        total_rows += n
        note_misses += miss
        print(f"[extract] {entry['slug']:45s} tables={len(doc['tables'])} rows={n} "
              f"note_captured=false={miss}")
    print(f"\nTotal rows: {total_rows}; rows with note_captured=false: {note_misses} "
          "(must appear in EXTRACTION_REPORT.md)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
