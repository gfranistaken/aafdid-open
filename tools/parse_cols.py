"""Generic AAFDID print-to-PDF parser for column tables (DBS, SWA, MTA).
Re-extraction path documented in README.md Phase 1 runbook (Option B).
Usage: tools/parse_cols.py <pdf> <out.json> <pathway> <url> <col_spec>
col_spec = comma-separated key:x0 list using vertical rule x positions; last column runs to page edge.
Rows are detected from first-column cell rects (x0 = first rule + 1). Note text (MTA) = words between rows.
"""
import pdfplumber, json, re, sys, hashlib

SRC, OUT, PATHWAY, URL, SPEC = sys.argv[1:6]
WIDE = "--wide-rows" in sys.argv
GAP = "--gap-rows" in sys.argv
HDR = next((a.split("=",1)[1] for a in sys.argv if a.startswith("--header=")), "INFORMATION REQUIREMENT").upper().split()   # no row rects at all: cluster text lines by vertical gap (DBS, SWA)  # tables where each row is one full-width rect (DBS, SWA)
spec = [s.split(":") for s in SPEC.split(",")]
cols = [(k, int(x), int(spec[i + 1][1]) if i + 1 < len(spec) else 9999) for i, (k, x) in enumerate(spec)]
first_x = cols[0][1]
MARKS = {"•": "initial", "✓": "update", "ü": "update"}

def line_sort(ws):
    body = [w for w in ws if w["size"] >= 5]
    for w in ws:
        if w["size"] < 5 and body:
            host = min(body, key=lambda b: abs((b["top"] + b["bottom"]) / 2 - w["bottom"]))
            w["_line"] = host["top"]
        else:
            w["_line"] = w["top"]
    return sorted(ws, key=lambda w: (round(w["_line"]), w["x0"]))

def txt(ws):
    for w in ws:
        if re.fullmatch(r"[1-9]", w["text"]) and w["size"] < 5:
            w["text"] = "[^" + w["text"] + "]"
    return re.sub(r"\s+", " ", " ".join(w["text"] for w in line_sort(ws))).replace(" [^", "[^").strip()

HDR_VOCAB = {"SYSTEM", "TYPE", "INFORMATION", "REQUIREMENT", "SOURCE", "APPROVAL",
             "AUTHORITY", "MAJOR", "NON-MAJOR", "SYSTEMS"}

def header_word_ids(words):
    # ids of words on lines made up entirely of repeated-page-header vocabulary,
    # so they never bleed into note text when a row spans a page break
    lines = {}
    for w in words:
        lines.setdefault(round(w["top"] / 3), []).append(w)
    ids = set()
    for ws in lines.values():
        if len(ws) >= 2 and all(w["text"].upper() in HDR_VOCAB for w in ws):
            ids.update(id(w) for w in ws)
    return ids

pdf = pdfplumber.open(SRC)
sha = hashlib.sha256(open(SRC, "rb").read()).hexdigest()[:16]
rows = []
started, ended = False, False
for pi, p in enumerate(pdf.pages):
    words = [w for w in p.extract_words(extra_attrs=["size"]) if 25 < w["top"] < p.height - 30]
    hdr_ids = header_word_ids(words)
    if GAP:
        tw = sorted([w for w in words if w["x0"] >= first_x - 2 and w["top"] > 60], key=lambda w: w["top"])
        lines = []
        for w in tw:
            if lines and abs(w["top"] - lines[-1][0]) < 3: lines[-1][1].append(w)
            else: lines.append([w["top"], [w]])
        cells, cur = [], None
        for top, ws in lines:
            bot = max(x["bottom"] for x in ws)
            if cur and top - cur["bottom"] > 7:
                cells.append(cur); cur = None
            if cur is None: cur = {"top": top, "bottom": bot}
            else: cur["bottom"] = max(cur["bottom"], bot)
        if cur: cells.append(cur)
        cells = [c for c in cells if c["bottom"] - c["top"] > 4 and c["top"] > 60]
    elif WIDE:
        cells = sorted([r for r in p.rects if abs(r["x0"] - first_x - 1) < 3 and r["width"] > 400 and r["height"] > 5 and r["top"] > 60], key=lambda r: r["top"])
    else:
        cells = sorted([r for r in p.rects if abs(r["x0"] - first_x - 1) < 3 and 20 < r["width"] < (cols[0][2] - cols[0][1]) + 5 and r["height"] > 5 and r["top"] > 60], key=lambda r: r["top"])
    bands, seen = [], set()
    for r in cells:
        if any(abs(r["top"] - t) < 3 for t in seen): continue
        seen.add(r["top"]); bands.append((r["top"], r["bottom"]))
    # drop header bands (column titles); table body starts after the first header seen
    kept = []
    for b in bands:
        bws = [w["text"] for w in words if b[0] - 1 <= w["top"] < b[1]]
        bw = [t.upper() for t in bws]
        if "HOME" in bw and ">" in bw: continue  # breadcrumb
        if all(h in bw for h in HDR):
            started = True; continue
        if started and bws and bws[0].startswith("(") and len(bws) < 12: continue  # wrapped header remainder
        if any(t.startswith("TABLE") for t in bw) and "NOTES:" in bw: ended = True
        if started and not ended: kept.append(b)
    bands = kept
    if bands and rows:
        lead = txt([w for w in words if 60 < w["top"] < bands[0][0] - 1 and id(w) not in hdr_ids])
        if lead: rows[-1]["notes"] = (rows[-1]["notes"] + " " + lead).strip()
    for i, (t0, t1) in enumerate(bands):
        inb = [w for w in words if t0 - 1 <= w["top"] < t1]
        rec, marks = {}, {}
        for k, a, b in cols:
            cw = [w for w in inb if a <= w["x0"] < b]
            mk = [w for w in cw if w["text"] in MARKS]
            if mk: marks[k] = MARKS[mk[0]["text"]]
            rec[k] = txt([w for w in cw if w["text"] not in MARKS])
        nxt = bands[i + 1][0] if i + 1 < len(bands) else p.height - 30
        if (sum(1 for v in rec.values() if v) < 2 and not marks) or (not GAP and not marks and not rec.get("source")):
            # a note cell, not a requirement row. A name-only cell right after a page
            # break is the tail of the previous row's wrapped name; its trailing text
            # is that row's note. Merge instead of dropping.
            if rows:
                frag = rec.get(cols[0][0], "")
                if frag and rows[-1]["name"].count("(") > rows[-1]["name"].count(")"):
                    rows[-1]["name"] = (rows[-1]["name"] + " " + frag).strip()
                    rows[-1]["columns"][cols[0][0]] = rows[-1]["name"]
                    frag = ""
                tail = txt([w for w in words if t1 + 1 < w["top"] < nxt - 1 and id(w) not in hdr_ids])
                extra = " ".join(x for x in (frag, tail) if x)
                if extra:
                    rows[-1]["notes"] = (rows[-1]["notes"] + " " + extra).strip()
            continue
        note = txt([w for w in words if t1 + 1 < w["top"] < nxt - 1 and id(w) not in hdr_ids])
        note = re.sub(r"Table Notes:.*$", "", note).strip()
        name = rec[cols[0][0]]
        if name and name[0].islower() and rows:  # continuation of previous row across a page break
            for k, v in rec.items():
                if v: rows[-1]["columns"][k] = (rows[-1]["columns"].get(k, "") + " " + v).strip()
            rows[-1]["name"] = rows[-1]["columns"][cols[0][0]]
            continue
        if not name and rows:
            rows[-1]["notes"] = (rows[-1]["notes"] + " " + note).strip()
            for k, v in rec.items():
                if v and not rows[-1]["columns"].get(k): rows[-1]["columns"][k] = v
            continue
        rows.append({"name": name, "columns": rec, "marks": marks, "notes": note,
                     "provenance": {"source_url": URL, "pdf_page": pi + 1, "pdf_sha256": sha}})
for r in rows:
    refs = []
    r["name"] = re.sub(r"\[\^([0-9,]+)\]", lambda m: (refs.append(m.group(1)), "")[1], r["name"]).strip()
    r["name"] = re.sub(r"^\(([1-9])\)\s+", lambda m: (refs.append("(" + m.group(1) + ")"), "")[1], r["name"])
    r["name"] = re.sub(r"^([1-9](?:,[1-9])*)\s+(?=\S)", lambda m: (refs.append(m.group(1)), "")[1], r["name"])
    r["columns"][cols[0][0]] = r["name"]; r["footnote_refs"] = refs
    t = " ".join(r["columns"].values()).lower()
    r["authority_type"] = "mixed" if "statutory" in t and "regulatory" in t else "statutory" if "statutory" in t else "regulatory" if "regulatory" in t else "unspecified"
    r["id"] = PATHWAY + "." + re.sub(r"[^a-z0-9]+", "-", r["name"].lower()).strip("-")[:60]
json.dump({"pathway": PATHWAY, "source_url": URL, "row_count": len(rows), "rows": rows}, open(OUT, "w"), indent=2, ensure_ascii=False)
print(len(rows), "rows")
for r in rows: print(f"  {r['name'][:48]:48} | {r['authority_type']:10} | {r['marks']}")
