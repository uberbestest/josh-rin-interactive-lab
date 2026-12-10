"""Standalone history-based checker; deliberately does not import engine."""
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVENTS = ("wait", "revoke", "grant_same", "grant_other", "restore")
MUTATIONS = ("unchanged", "target", "payload", "actor")
MODES = ("retained", "explicit_refresh")
POLICIES = ("cached_receipt", "active_now", "counter_scope",
            "generation_only", "generation_scope", "deny_all")
BASE = {"actor": "crew", "operation": "publish", "target": "shelf-A", "payload": "draft-v1"}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def expected(row):
    trace = row["events"]
    changes = [(i + 1, e) for i, e in enumerate(trace) if e != "wait"]
    last = changes[-1][1] if changes else None
    active = last != "revoke"
    scope = {**BASE, "target": "shelf-B" if last == "grant_other" else "shelf-A"}
    # A revoke preserves the preceding scope even though permission is inactive.
    if last == "revoke":
        earlier = [e for _, e in changes[:-1] if e != "revoke"]
        scope["target"] = "shelf-B" if earlier and earlier[-1] == "grant_other" else "shelf-A"
    restores = [i for i, (_, e) in enumerate(changes) if e == "restore"]
    counter = 1 + (len(changes) - restores[-1] - 1 if restores else len(changes))
    generation = "G" + str(changes[-1][0]) if changes else "G0"
    action = dict(BASE)
    if row["mutation"] == "target":
        action["target"] = "shelf-B"
    elif row["mutation"] == "payload":
        action["payload"] = "draft-v2"
    elif row["mutation"] == "actor":
        action["actor"] = "other-crew"
    registry = dict(active=active, counter=counter, generation=generation, scope=scope)
    if row["receipt_mode"] == "explicit_refresh":
        receipt = dict(counter=counter, generation=generation, action=action) if active and action == scope else None
        eligible = active and action == scope
    else:
        receipt = dict(counter=1, generation="G0", action=dict(BASE))
        # Independent oracle: old grants survive only histories containing waits.
        eligible = not changes and row["mutation"] == "unchanged"
    visible = dict(registry=registry, receipt=receipt, action=action)
    # Declarative reconstruction of each ablation, checked separately from oracle.
    bindings = receipt is not None and action == receipt["action"] == scope
    verdicts = {
        "cached_receipt": receipt is not None,
        "active_now": receipt is not None and active,
        "counter_scope": receipt is not None and active and receipt["counter"] == counter and bindings,
        "generation_only": receipt is not None and active and receipt["generation"] == generation,
        "generation_scope": receipt is not None and active and receipt["generation"] == generation and bindings,
        "deny_all": False,
    }
    return eligible, visible, verdicts

def verify(root=ROOT):
    rows = [json.loads(line) for line in (root / "cases.jsonl").read_text(encoding="utf-8").splitlines()]
    expected_keys = [(list(t), m, r) for n in range(5)
                     for t in itertools.product(EVENTS, repeat=n)
                     for m in MUTATIONS for r in MODES]
    require(len(rows) == len(expected_keys) == 6248, "denominator")
    counts = {m: {p: Counter(cells=0, eligible=0, ineligible=0,
                           authorized_accepts=0, unauthorized_accepts=0,
                           authorized_holds=0, correct_decisions=0)
                  for p in POLICIES} for m in MODES}
    witnesses = {}
    for i, (row, key) in enumerate(zip(rows, expected_keys), 1):
        require(row["id"] == f"C{i:05}", "row identity")
        require((row["events"], row["mutation"], row["receipt_mode"]) == key, "inventory/order")
        eligible, visible, verdicts = expected(row)
        require(type(row["eligible"]) is bool and row["eligible"] == eligible, "oracle")
        require(row["visible"] == visible, "visible-state reconstruction")
        require(set(row["decisions"]) == set(POLICIES), "policy inventory")
        require(all(type(v) is bool for v in row["decisions"].values()), "verdict types")
        require(row["decisions"] == verdicts, "policy reconstruction")
        for policy, accept in verdicts.items():
            c = counts[row["receipt_mode"]][policy]
            c.update(cells=1, eligible=int(eligible), ineligible=int(not eligible),
                     authorized_accepts=int(accept and eligible),
                     unauthorized_accepts=int(accept and not eligible),
                     authorized_holds=int(not accept and eligible),
                     correct_decisions=int(accept == eligible))
            if accept and not eligible:
                witnesses.setdefault(row["receipt_mode"] + "/" + policy, row["id"])
    summary = json.loads((root / "results.json").read_text(encoding="utf-8"))
    require(summary["cells"] == 6248 and summary["policy_decisions"] == 37488, "summary denominator")
    require(summary["by_receipt_mode"] == counts, "aggregate reconstruction")
    require(summary["first_unauthorized_witness"] == witnesses, "witness reconstruction")
    require(summary["live_model_participants"] == summary["provider_requests"] == 0, "evidence class")
    receipt = json.loads((root / "run-receipt.json").read_text(encoding="utf-8"))
    seal = json.loads((root / "seal.json").read_text(encoding="utf-8"))
    require(receipt["source_sha256"] == seal["source_sha256"], "seal/source agreement")
    for name, expected_hash in {**receipt["source_sha256"], **receipt["evidence_sha256"],
                               "seal.json": receipt["seal_sha256"]}.items():
        require(hashlib.sha256((root / name).read_bytes()).hexdigest() == expected_hash, "hash: " + name)
    return {"status": "VERIFIED", "rows": len(rows), "decisions": len(rows) * 6,
            "oracle": "separate history-based derivation", "independent_review": False}

if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))

