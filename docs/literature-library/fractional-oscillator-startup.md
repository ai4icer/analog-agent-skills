# Fractional-Order Oscillator Startup and Frequency Design

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
Wien-type fractional oscillator theory: characteristic equation
`s^(2α) + (3 − K)s^α + ω0^(2α) = 0`, integer-order oscillator is the α = 1
special case. No phase-noise/power evidence — not for LO sign-off.

## Method
1. Compute the startup gain threshold from α and add margin (below).
2. Recompute frequency with the real CPE approximation model, including its
   phase error.
3. Verify amplitude stabilization and phase noise separately (NR).

## Failure boundaries
**Counter-intuitive:** smaller α raises the startup gain threshold.
CPE approximation error shifts frequency/phase. Startup ≠ stable amplitude
without an amplitude loop. Parasitic resistance shifts frequency.

## Reported figures
NR — sources give no frequency/power/phase-noise numbers (SPICE-verified
structures only).

## Behavioral cross-validation (normalized ω0 = 1)
Threshold `K = 3 + 2·cos(απ/2)`: α = 1 → 3.0, 0.8 → 3.618, 0.6 → 4.176,
0.5 → 4.414; normalized oscillation frequency stays 1.0 in the ideal model.
Designing with the integer-order K = 3 at α < 1 simply does not start.
**Acceptance:** design gain ≥ threshold × 1.2 (α = 0.5 ⇒ K ≥ 5.3);
frequency recomputed with CPE error; amplitude/phase-noise NR.
PVT/noise/silicon NR.
