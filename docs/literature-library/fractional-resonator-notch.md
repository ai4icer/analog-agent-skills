# Fractional-Order Resonator and Notch Redesign

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
Resonators/notches built from a fractional capacitor (order α) and
fractional inductor (order β), redesigned from measured order and loss.

## Method
1. Locate the |Z| extremum frequency and the zero-reactance frequency
   **separately** — they coincide only when α = β.
2. Re-optimize resonant frequency, Q and notch depth using the measured
   order and loss, not nominal values.

## Failure boundaries
Extremum vs zero-reactance separation when α ≠ β; order offset; loss /
finite gm limiting Q; component error shallowing the notch. Theoretical
infinite Q is never an acceptance criterion; measured notch depth/Q: NR.

## Behavioral cross-validation (|Yc| = |YL| at 100 Hz, Rp = 200 kΩ)
α = β = 1: both frequencies 100 Hz, Zmax = 200 kΩ. α = β = 0.5: still
coincident, Zmax drops to 102 kΩ. α = 0.68, β = 0.42: f_maxZ = 85.3 Hz vs
zero-reactance 72.2 Hz (15% apart), Zmax = 53 kΩ.
**Acceptance:** report f_maxZ and f_zero-reactance separately with a
deviation budget in the spec. PVT/noise/silicon NR.
