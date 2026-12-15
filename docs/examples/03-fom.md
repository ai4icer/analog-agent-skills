# Example 3 — Jitter-power FoM (`fom`)

Combine RMS jitter and power into the standard PLL figure of merit.
Behavior-level sample values, not a silicon measurement.

## Input

No CSV — three numbers on the command line:

| Input | Value | Definition |
|---|---|---|
| `--jitter-fs` | 111 | RMS jitter in femtoseconds, integrated over a stated band (see below) |
| `--power-mw` | 5 | Total PLL power in milliwatts |
| `--ref-hz` | 40e6 | Reference frequency in Hz, recorded with the result (does not enter the formula) |

## Command

```bash
aask fom --jitter-fs 111 --power-mw 5 --ref-hz 40e6
```

## Expected output

```json
{
  "fom_db": -252.10384038090666,
  "rms_jitter_fs": 111.0,
  "power_mw": 5.0,
  "ref_hz": 40000000.0,
  "assumptions": [
    "FoM=10log10(jitter^2 * P/1mW)",
    "state integration band & ref tier with jitter"
  ]
}
```

Headline: **FoM = −252.10 dB** (tolerance ±0.01 dB). Lower (more negative)
is better.

## Measurement conventions — formula, units, and the fine print

- **Formula:** `FoM = 10*log10( (jitter / 1 s)^2 * (power / 1 mW) )`.
  Check by hand: `10*log10((111e-15)^2 * 5) = -252.10 dB`.
- **Units are part of the definition:** jitter enters in seconds (the CLI
  converts `--jitter-fs` from femtoseconds) and power normalized to 1 mW
  (the CLI converts `--power-mw`). Feeding picoseconds or watts into the
  wrong flag shifts the FoM by tens of dB.
- **Jitter provenance matters:** the 111 fs here is the behavior-level ADPLL
  model value at its stated integration band and 40 MHz reference tier.
  An FoM built on a narrower band or a better reference tier is not
  comparable — always quote band + reference tier next to the FoM, which is
  why `--ref-hz` is recorded in the output even though it is not in the
  formula.
- **Power scope:** use total PLL power (oscillator + divider + loop +
  reference buffer if inside the boundary you claim), and say where the
  boundary is when comparing against other designs.

中文要点：FoM = 10log10(抖动² × 功率/1mW)，抖动用秒、功率归一到 1 mW；
111 fs 必须连同积分带与 40 MHz 参考档位一起报，否则不可比。
