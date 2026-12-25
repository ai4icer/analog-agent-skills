---
name: virtuoso-verify
description: Verify Virtuoso/SKILL/Calibre agent claims with a tiered evidence ladder (manual retrieval, function probe, sandbox/local execution) and a deterministic claim gate. Use before trusting API, version, or signoff claims from an EDA agent service or LLM.
---

# virtuoso-verify

Agent prose is a claim, not evidence.

## Workflow

1. **Sanitize first.** Synthetic examples only; never upload proprietary
   PDK data, layout, or netlists to a service with unstated retention.
   Share links are public links.
2. **Pin the release** in every question and record it with the answer.
3. **Probe before prose.** API existence and version behavior go to a
   function probe / runtime check, not chat. A not-found result is a
   finding.
4. **Execute before trusting.** "Does it run" is answered in a sandbox
   with a minimal case (short inputs, expect disabled reflection names
   and cooldowns), never by reading generated code approvingly.
5. **Grade the evidence** L0 text < L1 weak citation < L2 manual <
   L3 probe < L4 execution. Two distinct L2+ sources minimum; version
   claims need L3/L4; signoff needs L4 **local** execution.
6. **Run the gate**: format claims as JSON and run
   `python -m analog_agent_skills.verify_claims claims.json`.
   FAIL means gather evidence; BLOCK means stop the disclosure.
7. **Report with tiers**: state what was manual-matched, what was
   executed where, and what remains unverified. Local results outrank
   any service on conflict.

Details: `docs/virtuoso-agent-verification/` in this repository.
