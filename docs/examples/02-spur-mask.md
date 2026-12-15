# Example 2 — Spur mask (`spur-mask`)

Check a spur table against a flat maximum-allowed spur level (the mask).
Behavior-level sample data, not a silicon measurement.

## Input

[`examples/spurs_sample.csv`](../../examples/spurs_sample.csv) — two numeric
columns, `offset_hz,dbc` (spur level relative to carrier):

```csv
# offset_hz,dbc
40000000,-48.9
80000000,-62
```

The −48.9 dBc spur at 40 MHz offset is the fractional-N reference-spur level
from the companion behavior-level ADPLL model; the −62 dBc spur at 80 MHz is
its second harmonic.

## Commands

Strict mask, −50 dBc:

```bash
aask spur-mask --csv examples/spurs_sample.csv --mask-dbc -50
```

Relaxed mask, −45 dBc:

```bash
aask spur-mask --csv examples/spurs_sample.csv --mask-dbc -45
```

## Expected output

At −50 dBc — **fail**, worst margin −1.1 dB:

```json
{
  "verdict": "fail",
  "worst_spur": {"offset_hz": 40000000.0, "dbc": -48.9, "margin_db": -1.1},
  "margins": [
    {"offset_hz": 40000000.0, "dbc": -48.9, "margin_db": -1.1},
    {"offset_hz": 80000000.0, "dbc": -62.0, "margin_db": 12.0}
  ],
  "mask_dbc": -50.0
}
```

At −45 dBc — **pass**, worst margin +3.9 dB (`verdict: "pass"`,
`worst_spur.margin_db: 3.9`, second margin 17.0 dB).

## Measurement conventions — how the verdict is decided

- **Mask:** a single flat ceiling in dBc (`--mask-dbc`). Every spur must be
  at or below it; there is no offset-dependent shaping in this checker.
- **Margin:** `margin_db = mask_dbc - spur_dbc`. Positive means headroom,
  negative means violation by that many dB. A spur exactly on the mask
  (margin 0) passes.
- **Verdict:** `pass` only if *all* margins are ≥ 0; one violating spur
  fails the whole table. `worst_spur` is the highest (least negative) spur,
  i.e. the binding constraint — here the 40 MHz reference spur, not the
  harmonic.
- **Applicability:** spur levels must be in dBc (relative to carrier), not
  dBm. Offsets are reported for identification only; they do not affect the
  verdict. An empty spur table passes vacuously — check your CSV actually
  loaded if you expected spurs.

中文要点：掩模是平坦上限（dBc），裕量 = 掩模 − 杂散电平，任一杂散超标即
整体 fail；本例 −48.9 dBc 参考杂散在 −50 dBc 掩模下差 1.1 dB 不过。
