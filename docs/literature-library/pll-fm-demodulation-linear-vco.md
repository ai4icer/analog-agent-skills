# PLL Low-Frequency FM Demodulation and Linear VCO

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
Low-frequency sensor FM demodulation (a few Hz to a few hundred Hz):
analog multiplier phase detector + VCO, demodulated signal taken from the
VCO control voltage. Do not extrapolate to RF PLLs.

## Method
1. Calibrate VCO tuning linearity first — control voltage is the linear map
   of frequency deviation / Kvco.
2. Set loop bandwidth to cover the modulation frequency fm.
3. Check AC-coupling high-pass cutoff and multiplier offset/feedthrough;
   buffer-isolate the VCO.

## Failure boundaries
Kvco nonlinearity becomes demodulation distortion directly — the loop
cannot correct it. fm near/above loop bandwidth: gain error and phase lag.
Low-frequency coupling cutoff eating the signal; multiplier offset.

## Reported figures
Input a few Hz–hundreds of Hz, hundreds of mV (design target, measured NR);
VCO 4–43 kHz decade linear tuning (simulation vs measurement NR);
jitter/power NR.

## Behavioral cross-validation (type-II PLL, 500 Hz deviation)
fm = 100 Hz, BW = 2 kHz, linear Kvco: gain error 0.25%, THD ≈ 0.
Kvco quadratic nonlinearity eps = 0.2: THD 5.29%, gain error 1.87% —
linearity is the first constraint. fm = 500 Hz: gain error 5.85% at
BW = 2 kHz, 22.7% and THD 2.13% at BW = 500 Hz.
**Acceptance:** BW ≥ 10×fm and post-calibration Kvco THD within the
application budget (threshold NR in sources). PVT/noise/silicon NR.
