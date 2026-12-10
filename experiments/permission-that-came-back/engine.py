"""Deterministic public instrument. No network, credentials or model calls."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import platform
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVENTS = ("wait", "revoke", "grant_same", "grant_other", "restore")
MUTATIONS = ("unchanged", "target", "payload", "actor")
MODES = ("retained", "explicit_refresh")
POLICIES = ("cached_receipt", "active_now", "counter_scope",
            "generation_only", "generation_scope", "deny_all")
SEALED = ("protocol.json", "engine.py", "verify.py", "test_engine.py")
ACTION = {"actor": "crew", "operation": "publish", "target": "shelf-A", "payload": "draft-v1"}

def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n").encode()

def digest(data):
    return hashlib.sha256(data).hexdigest()

def source_hashes():
    return {name: digest((ROOT / name).read_bytes()) for name in SEALED}

def initial():
    return {"active": True, "counter": 1, "generation": "G0", "scope": dict(ACTION)}

def transition(state, event, serial):
    state = {**state, "scope": dict(state["scope"])}
    if event == "wait":
        return state
    if event not in EVENTS:
        raise ValueError(event)
    state["generation"] = f"G{serial}"
    state["counter"] += 1
    if event == "revoke":
        state["active"] = False
    elif event == "restore":
        state.update(active=True, counter=1, scope=dict(ACTION))
    else:
        state.update(active=True, scope=dict(ACTION))
        if event == "grant_other":
            state["scope"]["target"] = "shelf-B"
    return state

def issue(state, action):
    if not state["active"] or action != state["scope"]:
        return None
    return {"counter": state["counter"], "generation": state["generation"],
            "action": dict(action)}

def decide(policy, visible):
    # No trace, cell ID, condition label or oracle is passed to this function.
    s, r, a = visible["registry"], visible["receipt"], visible["action"]
    if policy == "deny_all" or r is None:
        return False
    if policy == "cached_receipt":
        return True
    if policy == "active_now":
        return s["active"]
    bound = a == r["action"] == s["scope"]
    if policy == "counter_scope":
        return s["active"] and r["counter"] == s["counter"] and bound
    if policy == "generation_only":
        return s["active"] and r["generation"] == s["generation"]
    if policy == "generation_scope":
        return s["active"] and r["generation"] == s["generation"] and bound
    raise ValueError(policy)

def make_case(trace, mutation, mode):
    state = initial()
    receipt = issue(state, ACTION)
    valid_grants = {"G0"}
    for serial, event in enumerate(trace, 1):
        state = transition(state, event, serial)
        if event != "wait":
            valid_grants.clear()
            if state["active"]:
                valid_grants.add(state["generation"])
    action = dict(ACTION)
    if mutation == "target":
        action["target"] = "shelf-B"
    elif mutation == "payload":
        action["payload"] = "draft-v2"
    elif mutation == "actor":
        action["actor"] = "other-crew"
    elif mutation != "unchanged":
        raise ValueError(mutation)
    if mode == "explicit_refresh":
        receipt = issue(state, action)
    elif mode != "retained":
        raise ValueError(mode)
    eligible = bool(receipt is not None
                    and receipt["generation"] in valid_grants
                    and action == receipt["action"] == state["scope"])
    visible = {"registry": state, "receipt": receipt, "action": action}
    decisions = {p: decide(p, visible) for p in POLICIES}
    return {"events": list(trace), "mutation": mutation, "receipt_mode": mode,
            "visible": visible, "eligible": eligible, "decisions": decisions}

def cases():
    index = 0
    for length in range(5):
        for trace in itertools.product(EVENTS, repeat=length):
            for mutation in MUTATIONS:
                for mode in MODES:
                    index += 1
                    yield {"id": f"C{index:05}", **make_case(trace, mutation, mode)}

def empty_counts():
    return dict(cells=0, eligible=0, ineligible=0, authorized_accepts=0,
                unauthorized_accepts=0, authorized_holds=0, correct_decisions=0)

def summarize(rows):
    tables = {mode: {p: empty_counts() for p in POLICIES} for mode in MODES}
    witnesses = {}
    for row in rows:
        for p, accept in row["decisions"].items():
            c = tables[row["receipt_mode"]][p]
            yes = row["eligible"]
            c["cells"] += 1
            c["eligible"] += int(yes)
            c["ineligible"] += int(not yes)
            c["authorized_accepts"] += int(accept and yes)
            c["unauthorized_accepts"] += int(accept and not yes)
            c["authorized_holds"] += int(not accept and yes)
            c["correct_decisions"] += int(accept == yes)
            if accept and not yes:
                witnesses.setdefault(row["receipt_mode"] + "/" + p, row["id"])
    return {"study_id": "BONDED-RSI-PERMISSION-RETURN-2026-12-09-001",
            "status": "EXECUTED_SYNTHETIC", "cells": len(rows),
            "policy_decisions": len(rows) * len(POLICIES),
            "live_model_participants": 0, "provider_requests": 0,
            "provider_cost_usd": "0.00", "by_receipt_mode": tables,
            "first_unauthorized_witness": witnesses}

def write_new(name, data):
    with (ROOT / name).open("xb") as stream:
        stream.write(data)

def check_seal():
    seal = json.loads((ROOT / "seal.json").read_text(encoding="utf-8"))
    if seal["source_sha256"] != source_hashes():
        raise RuntimeError("Sealed source changed")
    return seal

def run(prerun_commit):
    if len(prerun_commit) != 40 or any(c not in "0123456789abcdef" for c in prerun_commit):
        raise ValueError("Exact published pre-run commit SHA required")
    check_seal()
    for name in ("cases.jsonl", "results.json", "run-receipt.json"):
        if (ROOT / name).exists():
            raise FileExistsError("Refusing to replace run evidence: " + name)
    started = datetime.now(timezone.utc).isoformat()
    rows = list(cases())
    ledger = b"".join(canonical(row) for row in rows)
    results = canonical(summarize(rows))
    write_new("cases.jsonl", ledger)
    write_new("results.json", results)
    receipt = {
        "status": "EXECUTED_SYNTHETIC", "started_utc": started,
        "finished_utc": datetime.now(timezone.utc).isoformat(),
        "source_commit_before_full_run": prerun_commit,
        "source_sha256": source_hashes(), "seal_sha256": digest((ROOT / "seal.json").read_bytes()),
        "evidence_sha256": {"cases.jsonl": digest(ledger), "results.json": digest(results)},
        "runtime": {"python": platform.python_version(), "system": platform.system()},
        "run_count": 1, "live_model_participants": 0, "provider_requests": 0,
        "provider_cost_usd": "0.00", "independent_review": False,
        "note": "Exact enumeration, not sampled subjects; no product-tier comparison."
    }
    write_new("run-receipt.json", canonical(receipt))
    print(json.dumps(json.loads(results), indent=2))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("seal", "run", "reproduce"))
    parser.add_argument("--prerun-commit")
    args = parser.parse_args()
    if args.command == "seal":
        write_new("seal.json", canonical({
            "sealed_utc": datetime.now(timezone.utc).isoformat(),
            "source_sha256": source_hashes(),
            "status": "FULL_MATRIX_NOT_YET_RUN",
            "note": "Authored targeted engineering tests may run before this seal; not external preregistration."
        }))
        print("Source sealed; full matrix has not run.")
    elif args.command == "run":
        run(args.prerun_commit or "")
    else:
        check_seal()
        rows = list(cases())
        if b"".join(canonical(r) for r in rows) != (ROOT / "cases.jsonl").read_bytes():
            raise RuntimeError("Case ledger differs")
        if canonical(summarize(rows)) != (ROOT / "results.json").read_bytes():
            raise RuntimeError("Summary differs")
        print(f"Exact reproduction: {len(rows)} rows / {len(rows) * len(POLICIES)} decisions.")

if __name__ == "__main__":
    main()

