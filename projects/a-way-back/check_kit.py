"""Check the public kit and make its source download. No model or network calls."""
from pathlib import Path
import base64
import hashlib
import io
import json
import os
import re
import zipfile

ROOT = Path(__file__).resolve().parent
required = ["README.md", "START-HERE.md", "RESTORE-DRILL.md", "EVIDENCE.md",
            "LICENSE", "backup.py", "tests/test_backup.py"]
for name in required:
    assert (ROOT / name).is_file(), f"Missing {name}"
files = sorted(p for p in ROOT.rglob("*") if p.is_file()
               and "__pycache__" not in p.parts and p.suffix != ".pyc"
               and p.name != "A-Way-Back-Starter.zip")
assert files
for p in files:
    assert not p.is_symlink(), p
    if p.suffix in {".md", ".py", ".html"}:
        text = p.read_text(encoding="utf-8")
        assert ("{" * 2 + "KIT_URL" + "}" * 2) not in text, f"Unresolved link in {p}"
        assert ("lib" + "file_") not in text, f"Private Library identifier in {p}"
        if p.suffix == ".md":
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if ":" in target or target.startswith("#"):
                    continue
                target = target.split("#", 1)[0]
                if target:
                    assert (p.parent / target).exists(), f"Broken link: {p.name}: {target}"
receipt = {"format": "a-way-back-public-build/1",
           "commit": os.environ.get("GITHUB_SHA", "not-a-CI-build"),
           "platform": os.name,
           "files": {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
           "scope": "Public starter files only. This receipt is not a personal backup or proof of model recovery."}
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as z:
    for p in files:
        z.write(p, "A-Way-Back/" + p.relative_to(ROOT).as_posix())
    z.writestr("A-Way-Back/BUILD-RECEIPT.json", json.dumps(receipt, indent=2) + "\n")
Path("A-Way-Back-Starter.zip").write_bytes(buf.getvalue())
print(f"Public kit checked: {len(files)} source files; ZIP {len(buf.getvalue())} bytes.")
print("STARTER_ZIP_BASE64=" + base64.b64encode(buf.getvalue()).decode("ascii"))
