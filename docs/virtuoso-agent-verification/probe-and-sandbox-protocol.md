# Probe & Sandbox Protocol

## Auditing a function catalog

1. Pick a golden set: functions you actually use, plus a few plausible
   names you suspect an LLM might invent. Probe each in the target
   release; record verified / not-found, source manual, and signature.
2. Treat "not found" as a finding, not a failure — catching one invented
   API pays for the whole audit.
3. Distrust probe metadata: source attribution can be wrong and runtime
   timings can be cached placeholders. Existence is the signal; the rest
   needs a second source.
4. Simplified signatures (dropped prefixes, merged optionals) are
   templates, not contracts. Open the manual entry before coding.

## Sandbox discipline

- **Minimal synthetic cases only.** No proprietary PDK data, layout, or
  netlists — upload retention is often unstated, and share links are
  public by default.
- **Short inputs.** Long pastes can truncate in web editors and fail
  bracket pre-checks; submit single-line or small blocks and verify the
  editor content before running.
- **Expect disabled names.** Reflection helpers may be blocked by safety
  policy; verify existence via the probe instead of in-sandbox tricks.
- **Respect cooldowns.** Batch checks into one run; static and migration
  checks may be free while execution consumes quota — learn which.
- **Reproduce before you fix.** A failing minimal case first, then the
  fix returning the expected value with zero warnings.
- **Golden-case regression.** Keep a small set of probe functions and
  sandbox cases with known answers; re-run weekly or after any service
  change. Two consecutive contradictions trigger an incremental update
  of your notes — never a full re-distillation.

## SKILL coding rules that survive agents

- Prefix your own symbols; never shadow built-ins.
- Guard every database/list result against `nil` before dereferencing.
- Write layer-purpose pairs and bounding boxes explicitly; validate
  lower-left < upper-right.
- Do not cache database object handles across sessions; re-acquire after
  reopening a cellview.
- PCell code: no side effects, no interactive popups, guard CDF
  callbacks against re-entry.
- Wrap critical paths in error handling that reports context and cleans
  up partial objects — silent failure leaves half-built geometry.
- Every helper ships with a minimal unit case, including boundary and
  empty inputs, runnable without a real layout.
