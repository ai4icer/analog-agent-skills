# Electronically Tunable Constant-Phase Element and Immittance Design

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
MOS / varactor / OTA bias-tuned pseudo-capacitance `Cα` for fractional-order
circuits. Process, supply and noise are not unified across sources: NR.

## Method
1. Tune `Cα` with bias (gm / varactor / OTA); set the constant-phase band
   with an independent capacitor.
2. Build the control-to-`(Cα, α)` map explicitly; do not assume α stays
   fixed while tuning.
3. Identify α from measurements two ways: phase `= α·90°` and log-magnitude
   slope `= α`. Both must agree.

## Failure boundaries
Outside the constant-phase band; gm nonlinearity; α drift while tuning;
off-chip capacitors limiting integration; bias–bandwidth coupling.

## Reported figures (different circuits — never merge into one spec)
Tuning ratio 654 → 138 nF/s^0.5 (4.74×, measured); gm 70–700 µS;
α = 0.3–0.7 chip at 95 nA, 10 Hz–1 kHz.

## Behavioral cross-validation
α = 0.5: with OTA GBW = 10×f_hi, band-edge phase error 5.71° and
slope-identified α = 0.499; GBW = 3×f_hi gives 18.43° (fail).
**Acceptance:** phase error ≤ 6° requires GBW ≥ 10×f_hi; α drift over the
full tuning range must be measured (NR in sources), never assumed zero.
PVT/noise/silicon NR; L3 needs local transistor simulation.
