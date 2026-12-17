# Fractional-Order Operator Approximation and Active Realization

Distilled skill example from the [literature library playbook](README.md).
Method and behavioral validation numbers only; no source text or
literature list. Confidence **L2** (literature + behavioral
cross-validation; transistor/PVT/silicon = NR).

## Applicability

- Fractional capacitor / integrator / differentiator `s^±α` rational
  approximation: RC ladder (Cauer/Foster), active OTA / current-mode
  sections, MOS-based fractional capacitors.
- Target: near-constant phase `-α·90°` over the design band.
- Process / supply / power / noise: NR — not unified across sources,
  do not estimate.

## Method

1. Fix α and target bandwidth (decades); approximation order n trades
   directly against accuracy and usable band. Equal-ripple variants
   can optimize magnitude ripple or phase ripple, not both at once.
2. Choose the approximation: classical methods cover roughly three
   decades and resist bandwidth extension. A Newton–Raphson root
   refinement of bilinear sections gives low phase error over two
   decades, then a bandwidth-expansion step widens it.
3. Map poles/zeros to circuitry: passive RC ladder, or active OTA
   sections when electronic tuning / full integration is needed.
4. Verify magnitude *and* phase-error curves over the whole band,
   never a single frequency point.

## Failure boundaries

- Constant-phase behavior collapses outside the approximation band;
  classical forms are narrowband (~3 decades).
- Integrator and differentiator branches often have different usable
  bands; the system band is the intersection, not the wider branch.
- OTA parasitic pole dominates the error chain (below): a slow OTA
  blows the phase budget at any approximation order.

## Behavioral cross-validation (α=0.45, target 3 decades)

Oustaloup approximation vs ideal `(jω)^-α`, design band = target
+1 decade each side, 2001 log points. Behavioral only.

- Max phase error: n=3 → 8.85°, n=4 → 4.81°, n=5 → 3.73°,
  n=6 → 2.49°, n=7 → 2.13°, n=8 → 2.31° (non-monotonic: edge
  effect). Magnitude ripple: n=5 → 0.47 dB, n=7 → 0.09 dB.
- **Convergence criterion**: raise n until Δ(max phase error) < 0.5°
  and magnitude ripple < 0.5 dB. If error rises with n, stop and
  widen the design-band margin instead of adding sections.
- Newton–Raphson variant: start from Oustaloup poles/zeros; iterate
  until `|Δω/ω| < 1e-6` and phase-error change < 0.01°; if not
  converged in 50 iterations or roots leave the band, fall back to
  the Oustaloup result and flag NR for that α/band.
- Fixed n=5, wider target costs accuracy: 2 dec → 2.33°/0.17 dB,
  3 dec → 3.73°/0.47 dB, 4 dec → 4.50°/0.97 dB.

## OTA error chain (α=0.45, 3 dec, n=5, base 3.73°)

- GBW (dominant): 3×f_hi → 14.70° (fail), 10× → 3.79°, 30× → 3.79°.
  Rule: **GBW ≥ 10× target f_hi**.
- Finite DC gain: A0=40 dB → 4.30°, 60 dB → 3.79°, 80 dB → 3.73°.
  Rule: **A0 ≥ 60 dB** keeps the contribution < 0.1°.
- Pole/zero mismatch (1% σ, MC 500): phase error p50 3.94°,
  p95 4.51°, max 4.87°. Budget ≈ +1.2° at p95 for 1% spread.
- gm nonlinearity / swing / noise / PVT: NR — transistor simulation
  required before L3.

## Quantified acceptance (behavioral gate)

Pass: max phase error ≤ 5° **and** magnitude ripple ≤ 0.5 dB over the
full target band, with GBW ≥ 10×f_hi, A0 ≥ 60 dB, MC p95 phase
error ≤ 6° at stated σ. α=0.45 / 3 dec / n=5 passes
(3.73° / 0.47 dB / p95 4.51°); n=3 fails; GBW=3×f_hi fails at any n
tested. PVT/silicon NR = not verified, never counted as a pass.
