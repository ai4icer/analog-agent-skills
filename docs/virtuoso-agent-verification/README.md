# Virtuoso Agent Verification

How to use an AI agent service for Cadence Virtuoso / SKILL / Calibre work
without letting fluent prose substitute for evidence.

This playbook was distilled from a hands-on evaluation of a third-party
Virtuoso agent service (manual retrieval + function probe + sandbox
execution) in December 2025, then generalized. No vendor manuals, account
data, or proprietary design material are reproduced here; every rule below
is stated so it applies to any similar service — or to a raw LLM.

## The one-sentence version

**Agent prose is a claim, not evidence.** A claim graduates only when
independent sources on the evidence ladder agree, and signoff claims
graduate only on local execution.

## What the evaluation actually found

- A function probe caught a plausible-but-nonexistent API name
  (20 functions probed, 19 verified, 1 not found) — probing works.
- The same probe misattributed one function's source manual, and its
  runtime annotations were suspiciously uniform — probe metadata can lie.
- Chat answers cited manuals yet contradicted the probe on which release
  introduced a function, and sometimes cited weakly related pages.
- Sandbox execution (SKILL evaluation, SVRF checks, Calibre DRC/LVS on
  built-in test layouts) was the most reliable layer: it either ran or
  it did not.
- The service surface drifted within a single day (catalog counts,
  template sets, form fields), so any snapshot of "how the tool works"
  expires quickly.
- Higher-tier models cited more and self-corrected better, at 3–6× the
  latency, and still needed cross-checking on version claims.

## Contents

- [Evidence ladder](evidence-ladder.md) — L0–L4 tiers and minimum
  evidence per claim type, enforced by a deterministic checker.
- [Probe & sandbox protocol](probe-and-sandbox-protocol.md) — how to
  audit function catalogs, run golden cases, and survive cooldowns,
  truncation, and disabled names.
- [Governance & latency](governance-and-latency.md) — confidentiality
  boundaries, public-link traps, drift tracking, and when a higher-tier
  model is worth its quota.
- [Prompt templates & rubric](prompt-and-rubric.md) — copy-ready prompts
  that force version pinning and citation discipline, plus a 10-point
  answer scorecard and red-flag list.

## Deterministic gate

```bash
python -m analog_agent_skills.verify_claims examples/claims_sample.json
```

Exit 0 = every claim passes; 1 = a claim failed or was blocked;
2 = malformed input. See the module docstring for the claim schema.
Agent users: load [`skills/virtuoso-verify/SKILL.md`](../../skills/virtuoso-verify/SKILL.md).
