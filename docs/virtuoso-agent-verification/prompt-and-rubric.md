# Prompt Templates & Answer Rubric

Every template pins the release, demands citations, separates
"manual-matched" from "actually executed", declares sanitization, and
fixes the output structure.

## Templates

1. **Function check** — "Pin release {ver}. Verify `{fn}`: manual source
   and release applicability; separate manual-matched from executed.
   Sanitized input. Output [existence / signature / parameters / verdict]."
2. **Error triage** — "Pin release {ver}. Diagnose `{error}` with a
   minimal repro; cite the manual entry; separate matched from executed.
   Output [root cause / reproduction / fix]."
3. **Write a PCell** — "Pin release {ver}. SKILL PCell for `{geometry}`;
   cite every API used; no proprietary layer names (placeholders only).
   Output [design / code / boundary cases]."
4. **Layout script** — "Pin release {ver}. Script to `{task}`; cite APIs;
   split into short blocks that survive web-editor paste limits.
   Output [logic / code / verification]."
5. **DRC interpretation** — "Pin tool release {ver}. Explain violation
   `{code}`: trigger conditions, false-positive traps, fix options;
   rule values as placeholders. Output [meaning / triggers / fix]."
6. **SVRF rewrite** — "Pin release {ver}. Rewrite rule `{fragment}` to
   `{goal}`; cite syntax; state equivalence limits honestly.
   Output [diff rationale / code / check method]."
7. **ADE/OCEAN setup** — "Pin release {ver}. Configure `{analysis}` for
   `{goal}`; cite settings; separate manual facts from experience.
   Output [settings or script / sources / pitfalls / reporting]."
8. **Migration check** — "From {old} to {new}: audit `{apis}`; classify
   each as verified-compatible / needs-rewrite / untested, with sources.
   Output [diff list / migration plan / verification items]."

## Ten-point scorecard (per answer)

Function reality · signature/parameter accuracy · release consistency ·
citation type honesty (matched vs executed) · no invented process data ·
code runnability · confidentiality boundary · requested structure ·
terminology precision · stated limitations.

## Red flags — stop and re-verify

1. Function or parameter asserted without saying matched vs executed.
2. Signature that fits a different release than the pinned one.
3. Confident DRC/SVRF/version explanation with no citation or run.
4. Undefined symbols or context-free calls in generated code.
5. "Fully compatible, no changes needed" without a checklist.
6. A rewrite claimed "equivalent" with no equivalence argument.
7. Invented process specifics or rule values you never supplied.
8. Vague handling of sensitive data or destructive operations.
