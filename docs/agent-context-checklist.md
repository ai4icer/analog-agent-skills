# Agent Context Checklist: Boundaries / Evidence / Acceptance

Use this before handing an analog/PLL task to an AI agent. Two minutes up front prevents most rework.

## 1. Boundaries — pin them before you feed context
- [ ] Task in one sentence, plus what is explicitly out of scope
- [ ] Versions pinned in the task header: tool, PDK, library, repo commit — never rely on memory
- [ ] Confidentiality tiers: commercial PDKs, model cards, DRC/LVS decks, GDS, and transistor-level netlists stay local; cloud models get only sanitized specs, normalized metrics, and behavioral models
- [ ] Budget and permissions stated: what needs approval first (posting, registering, paying, deleting); batch-approve long unattended runs up front
- [ ] Failure fallback defined: where to stop, and whether the deliverable degrades to a draft or a read-only report

## 2. Evidence — every conclusion traceable
- [ ] Each key number carries its source: simulation log, paper DOI, dataset row, measurement time — with assumptions stated
- [ ] Jitter always with integration band and reference tier; FoM recomputed under one stated definition; missing data marked NR, never filled with estimates
- [ ] Simulation vs. silicon results labeled separately; student notes and forum posts are leads, not sign-off
- [ ] AI-generated SKILL/Tcl/Python: verify each API actually exists (hallucinated APIs are common), trial on a small sample, log hallucination types before committing
- [ ] Citations checked both ways: in-text markers and reference list match one-to-one

## 3. Acceptance — three layers, in order
- [ ] **Syntax**: scripts run; schemas/formats valid; tests green (report the count, e.g. 12/12)
- [ ] **Structure**: layout geometry/connectivity, standard block-diagram symbols; rendered pages actually opened and clicked (desktop + narrow) — not just HTTP 200 or a clean compile; dashboards show data age, stale data marked stale
- [ ] **Electrical/behavioral**: metrics vs. spec (BER, lock rate, phase noise, power) with conditions and integration band; compared against the golden model or previous version; deviations beyond threshold explained before delivery

## The two-minute habit
- [ ] Start every task header with three lines:
  `Boundaries: ... | Evidence: ... | Acceptance: one decidable criterion per layer (syntax / structure / electrical)`
- [ ] Report delivery layer by layer, with numbers. If a layer was not verified, say so — never report a plan as done.
