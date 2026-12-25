# Evidence Ladder

| Tier | Source | Trust |
|---|---|---|
| L0_text | Agent prose with no citation | Never evidence |
| L1_weak | Citation exists but is weakly related or misattributed | Never counts |
| L2_rag | Manual retrieval excerpt, opened and checked against the claim | Counts, with care |
| L3_probe | Function probe / runtime existence check in the target release | Counts; metadata may still err |
| L4_exec | Code or rules actually executed (sandbox or local) | Strongest; note the environment |

## Minimum evidence per claim type

- **General / API claim**: at least two distinct sources at L2 or above.
- **Version / compatibility claim**: at least one L3 probe or L4 execution
  in the target release, and no source contradicting the probe.
  Chat answers about "introduced in release X" contradicted probe results
  in evaluation; version claims are where prose fails first.
- **Signoff claim** (DRC/LVS clean, deck compliance): L4 execution in the
  **local** environment with the real deck. A remote sandbox pass is a
  rehearsal, not signoff.
- **Confidential payload**: hard block on public share links and on
  upload destinations whose retention/training policy is unstated.
  Treat unstated as public.

## Cross-validation matrix

| Claim | Probe | Manual | Sandbox | Local |
|---|---|---|---|---|
| Version behavior | primary | check original, not summary | reproduce | final arbiter |
| API existence | trigger | locate chapter | independent run | confirm |
| Numeric result | reference only | usually absent | self-measure | trust local |
| Citation truth | — | open and compare | — | vendor docs |

Rules: any claim needs two agreeing sources; on conflict between local
results and a service, local wins; a probe-vs-prose contradiction triggers
full re-verification, never a shrug about "updated wording".

The checker in `analog_agent_skills.verify_claims` enforces exactly these
rules; see its docstring for the JSON schema and violation codes.
