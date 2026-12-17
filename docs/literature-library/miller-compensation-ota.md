# Two-Stage OTA Miller Compensation and Nulling

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
Miller compensation of a two-stage OTA: pole splitting with Cc, right-half
-plane zero at `ωz = gm2/Cc`, nulling resistor `Rz = 1/gm2` moving the zero
to infinity. GBW/power/slew in sources: NR.

## Method
1. Start from `Cc > 0.22·CL` as the PM > 60° entry point — a model-dependent
   starting rule, not a sufficient condition.
2. Set `Rz = 1/gm2` from the actual gm2, not a nominal value.
3. Verify PM with the real gm ratio and load; re-check across PVT.

## Failure boundaries
gm2 drift over PVT (Rz mistunes); high-frequency parasitic poles; load
variation; finite output resistance.

## Behavioral cross-validation (gm2/gm1 = 10, CL = 10 pF)
Cc/CL = 0.1 → PM 47.3° (51.9° with Rz); 0.22 → 61.9° (67.3°);
0.5 → 73.2° (78.9°); UGF 13.4 MHz at 0.22.
**Hidden premise found by simulation:** the 0.22 rule needs gm2 >> gm1.
At gm2/gm1 = 2, the same Cc/CL = 0.22 gives PM of only ≈19–37° — the rule
fails. **Acceptance:** PM ≥ 60° with gm ratio and CL stated explicitly;
Rz from actual gm2. PVT/noise/silicon NR.
