# Example 1 — Jitter integration (`pn2jitter`)

Integrate a single-sideband phase-noise curve L(f) into RMS jitter.
Behavior-level sample data, not a silicon measurement.

## Input

[`examples/pn_sample.csv`](../../examples/pn_sample.csv) — two numeric
columns, `offset_hz,dbc_per_hz`:

```csv
# offset_hz,dbc_per_hz (behavior-level sample)
1000,-95
10000,-110
100000,-120
1000000,-128
10000000,-135
```

## Command

```bash
aask pn2jitter --csv examples/pn_sample.csv --f-lo 1e4 --f-hi 1e7 --carrier 3.6e9
```

## Expected output

```json
{
  "rms_jitter_s": 6.402017167713662e-14,
  "rms_jitter_fs": 64.02017167713662,
  "rms_ui": 0.00023047261803769184,
  "integrated_dbc": -59.79431588576921,
  "band_hz": [10000.0, 10000000.0],
  "carrier_hz": 3600000000.0,
  "assumptions": [
    "SSB L(f), factor 2 to phase variance",
    "log-log interpolation",
    "behavior-level, not silicon-measured"
  ]
}
```

Headline: **64.02 fs RMS** (tolerance ±0.1 fs for platform float noise).

## Measurement conventions — read this before quoting the number

- **Integration band: 10 kHz to 10 MHz** (`--f-lo 1e4 --f-hi 1e7`). Jitter
  without a band is meaningless; widening the band can only add noise power.
  The 1 kHz point in the CSV lies outside the band and does not contribute.
- **Carrier: 3.6 GHz** (`--carrier 3.6e9`). The same phase noise at a
  different carrier gives a different jitter in seconds (`rms_ui` is the
  carrier-normalized form).
- **Reference-tier assumption:** this sample curve is a behavior-level
  composite (reference + loop + oscillator) for a 40 MHz reference tier.
  It is not a reference-only or oscillator-only curve, so do not compare it
  against a jitter number quoted for a different reference tier without
  restating both tiers.
- **SSB factor 2:** L(f) is single-sideband; phase variance is
  `2 * integral(10^(L(f)/10) df)`, then
  `rms_jitter = sqrt(phase_variance) / (2*pi*carrier)`.
- **Interpolation:** log-log between CSV points; outside the CSV range the
  nearest endpoint value is held flat, so keep the band inside your data.

中文要点：抖动必须带积分带（本例 10 kHz–10 MHz）与参考档位（40 MHz 参考的
行为级合成曲线）一起报；SSB 乘 2 换相位方差，载波 3.6 GHz。
