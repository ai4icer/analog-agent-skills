# Reconfigurable Fractional-Order Filter and Order Tuning

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
Low-frequency reconfigurable fractional-order filtering / PI^α control:
OTA / tunable current amplifier + follow-the-leader-feedback structures
tuning attenuation slope, pole frequency and approximation type (LPF/HPF);
reconnection-free current-mode integrators tuning order and gain;
continued-fraction + Newton–Raphson operators with bilinear sections for
bandwidth extension. Ideal FO low-pass `H = 1/(1 + (s/ω0)^α)`, slope
`−20α dB/dec`. Do not extrapolate to RF filtering.

## Method
1. Fix α range and slope; size approximation sections for the bandwidth.
2. Calibrate the order-tuning vs pole-frequency/gain coupling table over
   the full tuning range.

## Failure boundaries
Order tuning couples to pole frequency and gain. α > 1: gain peaking near
cutoff. Too few sections over a wide band: large error. Active-device
parasitics cap the top frequency (sources are mostly kHz-range).

## Reported figures
Four-decade bandwidth, error better than 20% (simulation vs measurement
NR); pole-frequency theory/simulation/measurement comparison (numbers NR);
α = 1.5 design example.

## Behavioral cross-validation
α = 0.5 / 1 / 1.5 slopes −8.7 / −20 / −30.2 dB/dec (α = 0.5 reaches −10
only far out); gain at ω0 = −5.33 / −3.01 / +2.32 dB — α = 1.5 peaking of
2.3 dB must be pre-compensated. Four-decade approximation at α = 0.5:
3 sections → 13.36° phase error (fail), 5 sections → 4.73°.
**Acceptance:** slope error and peaking stated with their frequency range;
≥ 5 sections for ≥ 4-decade approximation; pole drift over order tuning
measured (NR). PVT/noise/silicon NR.
