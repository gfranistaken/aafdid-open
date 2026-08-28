"""AAFDID print-to-PDF parser for the MCA Milestone/Phase dot-and-check grid table.
Re-extraction path documented in README.md Phase 1 runbook (Option B).
Usage: tools/parse_mca.py <pdf> <out.json>
"""
import pdfplumber, json, re, sys, hashlib

SRC = sys.argv[1]
OUT = sys.argv[2]
URL = "https://www.waru.edu/aafdid/Milestone-and-Phase-Information-Requirements"

COLS = [  # (key, x0, x1) from vertical rules
    ("mdap", 114, 140), ("acat_ii", 140, 166), ("acat_iii_or_below", 166, 191),
    ("mdd", 191, 218), ("ms_a", 218, 244), ("cdd_val", 244, 269), ("dev_rfp_rel", 269, 295),
    ("ms_b", 295, 321), ("ms_c", 321, 347), ("frp_dec", 347, 373), ("other", 373, 398),
]
PROGRAM_COLS = {"mdap", "acat_ii", "acat_iii_or_below"}
MARKS = {"•": "initial", "✓": "update", "ü": "update", "?": "initial"}

def col_of(x):
    for k, a, b in COLS:
        if a <= x < b:
            return k
    return None

def line_sort(ws):
    """Group words into lines; small superscript words adopt the line of the body word they overlap vertically."""
    body = [w for w in ws if w["size"] >= 5]
    for w in ws:
        if w["size"] < 5:
            host = min(body, key=lambda b: abs(b["top"] - w["bottom"]) if b["top"] <= w["bottom"] <= b["bottom"] + 1 else abs((b["top"]+b["bottom"])/2 - w["bottom"]), default=None)
            w["_line"] = host["top"] if host else w["top"]
        else:
            w["_line"] = w["top"]
    return sorted(ws, key=lambda w: (round(w["_line"]), w["x0"]))

def txt(words):
    return re.sub(r"\s+", " ", " ".join(w["text"] for w in words)).strip()

pdf = pdfplumber.open(SRC)
rows, pending_note = [], None
for pi, p in enumerate(pdf.pages):
    words = [w for w in p.extract_words(extra_attrs=["size"]) if 25 < w["top"] < p.height - 30]
    # header band: skip anything above first data row (header repeats every page)
    name_cells = sorted([r for r in p.rects if abs(r["x0"] - 47) < 2 and abs(r["width"] - 68) < 3 and r["height"] > 5 and r["top"] > 80], key=lambda r: r["top"])
    bands = [(r["top"], r["bottom"]) for r in name_cells]
    # notes: everything between one grid row's bottom and the next row's top
    def note_between(t0, t1):
        ws = [w for w in words if t0 + 1 < w["top"] < t1 - 1]
        return txt(line_sort(ws))
    # note before first row on this page belongs to previous row
    first_top = bands[0][0] if bands else p.height
    lead = note_between(80, first_top)
    if lead and rows:
        rows[-1]["notes"] = (rows[-1]["notes"] + " " + lead).strip()
    for i, (t0, t1) in enumerate(bands):
        inb = [w for w in words if t0 - 1 <= w["top"] < t1]
        name = txt(line_sort([w for w in inb if w["x0"] < 114]))
        source = txt(line_sort([w for w in inb if 398 <= w["x0"] < 470]))
        typ = txt(line_sort([w for w in inb if 470 <= w["x0"] < 510]))
        appr = txt(line_sort([w for w in inb if w["x0"] >= 510]))
        marks, footnotes = {}, []
        for w in inb:
            c = col_of(w["x0"])
            if not c: continue
            if w["text"] in MARKS: marks[c] = MARKS[w["text"]]
            elif w["text"].isdigit(): footnotes.append({"col": c, "n": int(w["text"])})
        nxt = bands[i + 1][0] if i + 1 < len(bands) else p.height - 30
        # superscript footnote digits sit just below the name-cell rect, inside the grid columns
        nw = line_sort([w for w in words if t1 + 1 < w["top"] < nxt - 1])
        for w in nw:
            if re.fullmatch(r"[1-5]", w["text"]) and w["size"] < 5:
                w["text"] = "[^%s]" % w["text"]; footnotes.append(int(w["text"][2]))
        note = txt(nw).replace(" [^", "[^")
        if not name and rows:  # row continued from previous page
            rows[-1]["notes"] = (rows[-1]["notes"] + " " + note).strip()
            for k, v in marks.items(): rows[-1]["applicability_matrix"].setdefault(k, v)
            continue
        rows.append({
            "name": name, "source_raw": source, "type_raw": typ, "approval_authority": appr,
            "applicability_matrix": marks, "footnote_refs": footnotes, "notes": note,
            "provenance": {"source_url": URL, "pdf_page": pi + 1, "pdf_sha256": hashlib.sha256(open(SRC, "rb").read()).hexdigest()[:16]},
        })

for r in rows:
    r["program_types"] = [k for k in r["applicability_matrix"] if k in PROGRAM_COLS]
    r["events"] = {k: v for k, v in r["applicability_matrix"].items() if k not in PROGRAM_COLS}
    t = r["type_raw"].lower()
    r["authority_type"] = "mixed" if "regulatory" in t and "statutory" in t else ("statutory" if "statutory" in t else ("regulatory" if "regulatory" in t else "unspecified"))
    r["id"] = "mca." + re.sub(r"[^a-z0-9]+", "-", r["name"].lower()).strip("-")[:60]

json.dump({"table": "Milestone and Phase Information Requirements", "pathway": "mca", "source_url": URL, "row_count": len(rows), "rows": rows}, open(OUT, "w"), indent=2, ensure_ascii=False)
print(len(rows), "rows")
for r in rows:
    print(f"{r['name'][:45]:45} | {r['authority_type']:10} | {''.join(k[:3]+('•' if v=='initial' else '✓')+' ' for k,v in r['applicability_matrix'].items())}")
