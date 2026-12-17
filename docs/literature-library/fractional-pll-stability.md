# Fractional-Order PLL/DPLL Closed-Loop Stability

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
Fractional-order loop filter / VCO in a PLL: open-loop order `μ = 1 + λ`
(λ = fractional integral order of the loop filter) is continuously tunable,
phase margin `PM ≈ 180° − 90°·μ` plus extra-pole correction, iso-damping
keeps PM near-constant as gain varies. Exploration tool — not a drop-in
replacement for a sign-off integer-order design.

## Method
1. Pick μ from the PM target.
2. Size the discrete approximation (Lubich / Grünwald–Letnikov coefficients):
   truncation memory length M is the critical parameter.
3. Verify capture/lock at loop level; never cite literature gain claims
   without local numbers.

## Failure boundaries
Performance gain (capture/lock time) is numerical-simulation-only in
sources, metrics NR — unproven. Short GL truncation: huge phase error.
Complex-order operator implementation cost; fractional long tail slows
settling.

## Behavioral cross-validation
μ = 1.8 / 1.5 / 1.2 / 1.0 → PM = 12.3° / 39.3° / 66.3° / 84.3° (with extra
pole at 10×wc); wc varying 0.5–2× moves phase only 8.45° (iso-damping
holds). GL truncation at α = 0.6: M = 10 → −45.5° phase error (fail),
M = 200 → 2.9°, M = 1000 → −0.1°.
**Acceptance:** PM ≥ 45° ⇒ μ ≤ 1.4; GL memory M ≥ 200 (normalized
dt = 0.01/wc) or equivalent approximation error < 3°; lock time measured
locally. PVT/noise/silicon NR.
