# Fractional-N ADPLL: DTC Background Gain Calibration

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
Digital-to-time converter (DTC) cancellation of fractional phase error in
fractional-N ADPLLs, with background gain calibration. Single-source
evidence; treat headline numbers as not guaranteed reproducible.

## Method
1. Delay the reference edge with the DTC to cancel the fractional phase
   error.
2. Correlate the fractional phase error with the TDC output in the
   background to estimate DTC gain error.
3. Update the gain with an LMS loop whose bandwidth stays below the PLL
   loop bandwidth.

## Failure boundaries
Near-integer α: calibration excitation vanishes at the integer boundary;
residual DTC INL that gain calibration cannot remove; TDC quantization
noise; gain drift.

## Reported figures
120 fs rms jitter (10 kHz–20 MHz), spur −60 dBc; simulation vs measurement
NR, INL and convergence time NR.

## Behavioral cross-validation
5% gain error + 0.002-cycle INL: uncalibrated residual 0.0144 cycle rms,
spur ≈ −26.8 dBc; after calibration gain → 1.049, residual 0.00139 cycle,
spur ≈ −44.5 dBc — INL sets the floor. Note: this model still converged at
α = 0.001 and did **not** reproduce the integer-boundary failure; that
boundary stays a literature claim pending loop-level validation.
**Acceptance (behavioral):** calibrated gain error < 0.2%, spur improvement
≥ 15 dB, INL floor budgeted separately.
