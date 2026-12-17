# MOS-RC Constant-Phase Element Synthesis and Section Count

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
On-chip constant-phase element (CPE) / fractional capacitor: MOS sections
(gm as an extra design parameter) interleaved with RC poles/zeros
approximating `s^-α`, phase `= −α·90°`. Discrete and 65 nm figures must not
be merged into one spec.

## Method
1. Fix α and the use band; make the design band ≈1 decade wider on each
   side.
2. Start section count from the acceptance table below, then optimize
   section ratios / gate shunting (e.g. genetic search on a fitness
   function).

## Failure boundaries
Too few sections: phase ripple. Design band = use band: edge error
explodes. gm drift with bias/PVT moves α. Wide element spread hurts
integration; native-MOS process dependence.

## Reported figures
α = 1/3, phase ≈ −30°, pseudo-capacitance 3.4 µF·s^(2/3) (simulation,
discrete); 65 nm native MOS 4/5 sections, target phase 5°–85°, mean
fitness ≈ 91 (simulation vs measurement NR).

## Behavioral cross-validation (pole-zero interleave, 2-decade use band)
α = 1/3: 2 sections → 11.19° phase error (fail), 4 → 2.95°, 5 → 1.71°.
α = 0.5: 13.53° → 4.04° → 2.61°.
**Acceptance:** phase error ≤ 3° needs ≥ 4 sections (α = 0.5 needs 5),
design band +1 decade each side, element spread ≈3.5 decades checked for
integrability. PVT/noise/silicon NR.
