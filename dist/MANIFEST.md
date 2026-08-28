# dist/MANIFEST.md

| Bundle | Approx. tokens (cl100k-style, chars/4) | Use when |
| --- | --- | --- |
| [`aafdid-complete.md`](aafdid-complete.md) | ~145,106 | upload-only, large context |
| [`aafdid-lite.md`](aafdid-lite.md) | ~6,406 | upload-only, small context windows |
| [`aafdid-uca.md`](aafdid-uca.md) | ~7,796 | single-pathway focus (uca) |
| [`aafdid-mta.md`](aafdid-mta.md) | ~28,109 | single-pathway focus (mta) |
| [`aafdid-mca.md`](aafdid-mca.md) | ~92,774 | single-pathway focus (mca) |
| [`aafdid-swa.md`](aafdid-swa.md) | ~24,724 | single-pathway focus (swa) |
| [`aafdid-dbs.md`](aafdid-dbs.md) | ~12,176 | single-pathway focus (dbs) |
| [`aafdid-aos.md`](aafdid-aos.md) | ~5,743 | single-pathway focus (aos) |
| [`aafdid-data.json`](aafdid-data.json) | ~144,510 (JSON) | tool-using agents |

Regenerate with `python tools/build_dist.py` after any data change.
