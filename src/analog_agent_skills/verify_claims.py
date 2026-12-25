"""Deterministic evidence gate for EDA agent claims.

Distilled from evaluating a third-party Virtuoso agent service (manual RAG +
function probe + sandbox execution) in December 2025, then generalized:
agent prose is a claim, not evidence. Each claim must carry sources on an
evidence ladder, version claims need probe/execution backing, signoff claims
need local execution, and confidential payloads must never reach public
links or unverified upload destinations.

Usage:
    python -m analog_agent_skills.verify_claims claims.json

Input: a JSON list of claims, or {"claims": [...]}. Each claim:
    {"id": str, "type": "general"|"version"|"signoff"|"api",
     "statement": str, "confidential": bool,
     "share_scope": "private"|"public" (optional),
     "upload_dest": str (optional), "dest_verified": bool (optional),
     "sources": [{"id": str, "tier": "L0_text"|"L1_weak"|"L2_rag"|
                  "L3_probe"|"L4_exec",
                  "execution_env": "local"|"remote_sandbox" (L4 only),
                  "contradicts_probe": bool (optional)}]}

Exit codes: 0 = all pass, 1 = any FAIL/BLOCK, 2 = malformed input.
"""
from __future__ import annotations

import json
import sys

TIERS = {"L0_text", "L1_weak", "L2_rag", "L3_probe", "L4_exec"}
CLAIM_TYPES = {"general", "version", "signoff", "api"}


def _validate(claim, index):
    if not isinstance(claim, dict):
        raise ValueError(f"claim[{index}] must be an object")
    for field in ("id", "type", "statement", "sources"):
        if field not in claim:
            raise ValueError(f"claim[{index}] missing {field!r}")
    if claim["type"] not in CLAIM_TYPES:
        raise ValueError(f"claim {claim['id']!r}: unknown type {claim['type']!r}")
    if not isinstance(claim["sources"], list):
        raise ValueError(f"claim {claim['id']!r}: sources must be a list")
    for src in claim["sources"]:
        if not isinstance(src, dict) or "id" not in src or "tier" not in src:
            raise ValueError(f"claim {claim['id']!r}: each source needs id and tier")
        if src["tier"] not in TIERS:
            raise ValueError(f"claim {claim['id']!r}: unknown tier {src['tier']!r}")


def check_claim(claim):
    """Return (verdict, violations) where verdict is PASS, FAIL, or BLOCK."""
    violations = []
    sources = claim["sources"]
    distinct = {s["id"] for s in sources}

    # Confidentiality is a hard block, checked first.
    if claim.get("confidential"):
        if claim.get("share_scope") == "public":
            violations.append("confidential_exposure_risk:public_share")
        if claim.get("upload_dest") and not claim.get("dest_verified"):
            violations.append("confidential_exposure_risk:unverified_upload_dest")
        if violations:
            return "BLOCK", violations

    if len(distinct) < 2:
        violations.append("insufficient_sources")

    # Weak or unattributed text never counts toward the two-source rule.
    strong = [s for s in sources if s["tier"] in ("L2_rag", "L3_probe", "L4_exec")]
    if len({s["id"] for s in strong}) < 2:
        violations.append("insufficient_strong_sources")

    if any(s.get("contradicts_probe") for s in sources):
        violations.append("source_contradicts_probe")

    if claim["type"] in ("version", "api"):
        backed = any(
            s["tier"] in ("L3_probe", "L4_exec") and not s.get("contradicts_probe")
            for s in sources
        )
        if not backed:
            violations.append("version_requires_probe_or_exec")

    if claim["type"] == "signoff":
        local = any(
            s["tier"] == "L4_exec" and s.get("execution_env") == "local"
            for s in sources
        )
        if not local:
            violations.append("signoff_requires_local_exec")

    return ("FAIL" if violations else "PASS"), violations


def verify(claims):
    if isinstance(claims, dict):
        claims = claims.get("claims")
    if not isinstance(claims, list):
        raise ValueError("input must be a JSON list of claims or {'claims': [...]}")
    results = []
    for i, claim in enumerate(claims):
        _validate(claim, i)
        verdict, violations = check_claim(claim)
        results.append({"id": claim["id"], "verdict": verdict, "violations": violations})
    return results


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("usage: python -m analog_agent_skills.verify_claims claims.json", file=sys.stderr)
        return 2
    try:
        with open(argv[0], encoding="utf-8") as fh:
            claims = json.load(fh)
        results = verify(claims)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"results": results}, indent=2))
    return 0 if all(r["verdict"] == "PASS" for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
