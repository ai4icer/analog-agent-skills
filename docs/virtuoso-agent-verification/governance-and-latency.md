# Governance & Latency

## Confidentiality boundaries

- Share links are public links until proven otherwise; a read-only
  snapshot of a confidential thread is still a disclosure.
- If a service does not state upload retention or training use, assume
  uploaded content is retained and visible. Synthetic examples only.
- Process profiles are context injection: fill only generic, public-grade
  parameters (node class, design domain, citation preferences). Never
  deck paths, rule values, or library names from a real project.
- API tokens: generate only when an integration actually needs one and
  the endpoint is documented; a token shown once with nowhere to use it
  is pure liability.

## Drift tracking

Agent services change catalogs, templates, fields, and model labels
without notice — observed within a single day. Therefore:

- Date every observation; undated tool facts are expired facts.
- Prefer probe snapshots + golden-case regression over re-reading the
  whole UI.
- When a label disagrees with itself (announcement vs. picker vs.
  response metadata), record the disagreement instead of picking one.

## Model-tier economics

Higher-tier models cited more sources, structured answers better, and
self-corrected (including correcting a deliberately planted "error" that
was actually legal), at 3–6× latency and occasional truncation or
gate failures. Spend them where error cost is high:

- Worth it: script/PCell architecture, cross-version API questions
  (still probe-verified), complex root-cause analysis after the fast
  tier fails, convergence/LVS mysteries. Keep a reserve.
- Fast tier is enough: simple error triage, syntax/signature lookup,
  log first-pass, small edits to known-good code.
- No chat at all: existence questions go to the probe, "does it run"
  goes to the sandbox, numeric behavior goes to a minimal reproduction.

Before spending a high-tier call: fast tier tried and found wanting?
Context complete (release, error, minimal repro)? Probe/sandbox already
excluded what they can? One focused question demanding citations and
version scope? Acceptance check defined?
