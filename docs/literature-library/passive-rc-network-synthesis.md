# Foster/Cauer Passive RC Network Synthesis

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L2** (literature + behavioral cross-validation; transistor/PVT/silicon = NR).

## Applicability
Realizing a target fractional impedance as a passive RC network. The
rational approximation step is covered by
[fractional-order OTA](fractional-order-ota.md); this skill covers the
passive synthesis that follows.

## Method
1. Rational-approximate the target impedance over the design band.
2. Extract RC elements: partial fractions (Foster) or continued fractions
   (Cauer).
3. Check every element is positive (passivity) and record element spread.
4. Emit the netlist; verify magnitude *and* phase over the whole band.

## Failure boundaries
Negative elements; target not passively realizable; element spread too
wide to integrate; outside the design band; parasitics breaking the
response.

## Reported benchmark
5th order, ±5% magnitude/phase, usable band [ω0/13, 13ω0] at a=0.2,
/19 at a=0.5, /23 at a=0.8 (simulation vs measurement NR; error
normalization NR).

## Behavioral cross-validation
Oustaloup 5 sections, ω ∈ [1/13, 13]: magnitude error 1.63% / 2.79% /
1.64% and phase error 1.02° / 1.85° / 1.42° for a = 0.2 / 0.5 / 0.8;
all Foster residues positive; residue spread 3.15 / 1.83 / 0.53 decades.
**Acceptance (behavioral):** all residues positive, magnitude error ≤ 5%,
phase error ≤ 2°, element spread checked for integrability.
