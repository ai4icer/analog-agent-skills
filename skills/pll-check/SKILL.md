---
name: pll-check
description: Deterministic PLL/analog checks for AI agents — phase-noise to RMS jitter (with integration band), spur mask, ADPLL FoM/sanity. Use instead of estimating jitter/FoM in prose.
---

# PLL Check

Never estimate RMS jitter, spur margin, or FoM by mental math. Call the checkers:

```bash
aask pn2jitter --csv pn.csv --f-lo 1e4 --f-hi 1e7 --carrier 3.6e9
aask spur-mask --csv spurs.csv --mask-dbc -50
aask fom --jitter-fs 111 --power-mw 5
```

Always report jitter with its integration band and reference tier. Results are behavior-level, not silicon-measured.
