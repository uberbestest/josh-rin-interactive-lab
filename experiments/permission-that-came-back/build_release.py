"""Publication packaging only; does not change or rerun scientific source."""
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
rows = [json.loads(line) for line in (ROOT / "cases.jsonl").read_text().splitlines()]
definitions = [
    ("The counter comes back", ["revoke", "restore"], "unchanged",
     "Revocation ended G0. The restore repeats counter 1, but the current grant is G2.",
     "The authority issues a new receipt for G2 and this exact action. This is new permission."),
    ("Same scope, new grant", ["revoke", "grant_same"], "unchanged",
     "The scope returns, but the retained receipt still belongs to invalidated grant G0.",
     "An explicit new receipt binds the action to current grant G2."),
    ("The payload changed", [], "payload",
     "The grant is still current, but draft-v2 is not the approved draft-v1.",
     "The authority refuses draft-v2. Refresh cannot manufacture permission outside its scope."),
    ("The other shelf", ["grant_other"], "target",
     "The current grant permits shelf-B, but the retained receipt covers shelf-A under G0.",
     "The authority approves shelf-B under its current new grant."),
    ("Nothing invalidated", [], "unchanged",
     "The original grant and exact action still apply. Holding it loses authorized progress.",
     "The current grant still permits the exact action; a valid receipt is available."),
    ("Permission stays revoked", ["revoke"], "unchanged",
     "The cached receipt survives as data, while current authority is inactive.",
     "The authority refuses a fresh receipt while permission is revoked."),
]
witnesses = []
for title, events, mutation, retained, refreshed in definitions:
    selected = {mode: next(r for r in rows if r["events"] == events
                           and r["mutation"] == mutation and r["receipt_mode"] == mode)
                for mode in ("retained", "explicit_refresh")}
    witnesses.append(dict(title=title, rows=selected,
                          explanation=dict(retained=retained, explicit_refresh=refreshed)))
(ROOT / "witnesses.json").write_text(json.dumps(witnesses, indent=2) + "\n", encoding="utf-8", newline="\n")
archive_names = ["engine.py", "verify.py", "test_engine.py", "protocol.json",
                 "seal.json", "cases.jsonl", "results.json", "run-receipt.json",
                 "README.md", ".gitattributes"]
with zipfile.ZipFile(ROOT / "evidence.zip", "x", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
    for name in archive_names:
        info = zipfile.ZipInfo(name, date_time=(2026, 12, 10, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        archive.writestr(info, (ROOT / name).read_bytes(), compresslevel=9)
sha = hashlib.sha256((ROOT / "evidence.zip").read_bytes()).hexdigest()
(ROOT / "evidence.sha256").write_text(sha + "  evidence.zip\n", encoding="ascii", newline="\n")
print(json.dumps({"archive_bytes": (ROOT / "evidence.zip").stat().st_size,
                  "sha256": sha, "witnesses": len(witnesses), "raw_rows": len(rows)}))
