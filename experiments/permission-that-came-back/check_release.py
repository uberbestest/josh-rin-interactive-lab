"""Offline release verification, fresh extraction, and four evidence mutations."""
import copy
import hashlib
import importlib.util
import json
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED = {"engine.py", "verify.py", "test_engine.py", "protocol.json", "seal.json",
            "cases.jsonl", "results.json", "run-receipt.json", "README.md", ".gitattributes"}
def require(ok, message):
    if not ok:
        raise ValueError(message)

def main():
    digest = hashlib.sha256((ROOT / "evidence.zip").read_bytes()).hexdigest()
    require((ROOT / "evidence.sha256").read_text().strip() == digest + "  evidence.zip", "archive digest")
    with tempfile.TemporaryDirectory(prefix="permission-return-") as name:
        tmp = Path(name)
        with zipfile.ZipFile(ROOT / "evidence.zip") as archive:
            require(set(archive.namelist()) == EXPECTED and len(archive.namelist()) == len(EXPECTED), "archive inventory")
            for member in archive.namelist():
                payload = archive.read(member)
                (tmp / member).write_bytes(payload)
                if (ROOT / member).exists():
                    require(payload == (ROOT / member).read_bytes(), "exposed/archive mismatch: " + member)
        for arguments in (["engine.py", "reproduce"], ["verify.py"],
                          ["-m", "unittest", "-v", "test_engine.py"],
                          ["-O", "-m", "unittest", "test_engine.py"]):
            subprocess.run([sys.executable, *arguments], cwd=tmp, check=True)
        spec = importlib.util.spec_from_file_location("release_verifier", tmp / "verify.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        original = (tmp / "cases.jsonl").read_bytes()
        ledger = [json.loads(line) for line in original.splitlines()]
        experiments = []
        for mutation in ("wrong_label", "missing_row", "wrong_registry", "wrong_decision"):
            altered = copy.deepcopy(ledger)
            if mutation == "wrong_label":
                altered[0]["eligible"] = not altered[0]["eligible"]
            elif mutation == "missing_row":
                altered.pop()
            elif mutation == "wrong_registry":
                altered[0]["visible"]["registry"]["active"] = False
            else:
                altered[0]["decisions"]["deny_all"] = True
            (tmp / "cases.jsonl").write_text("\n".join(json.dumps(x) for x in altered) + "\n", encoding="utf-8")
            try:
                module.verify(tmp)
            except (ValueError, KeyError) as exc:
                experiments.append({"mutation": mutation, "rejected": True, "reason": str(exc)})
            else:
                raise ValueError("Accepted corrupted evidence: " + mutation)
        (tmp / "cases.jsonl").write_bytes(original)
        module.verify(tmp)
        by_id = {r["id"]: r for r in ledger}
        witness_rows = [r for w in json.loads((ROOT / "witnesses.json").read_text())
                        for r in w["rows"].values()]
        require(len(witness_rows) == 12, "witness count")
        for row in witness_rows:
            require(row == by_id[row["id"]], "witness differs from raw ledger")
    print(json.dumps({"status": "PASS", "scientific_rows": 6248, "decisions": 37488,
                      "raw_witnesses": 12, "tamper_checks": experiments,
                      "verification_scope": "same-author engineering"}))

if __name__ == "__main__":
    main()
