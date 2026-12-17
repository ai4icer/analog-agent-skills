# Multi-Layer Taxonomy and Credibility

One folder per paper cannot express a paper that belongs to several
topics. Tag on five layers at once; retrieval searches every layer.

| Layer | Examples | Why it exists |
|---|---|---|
| `topic:` | pll, ota, adc, dac, rf, layout | What the paper is about |
| `tech:` | dtc-calibration, noise-cancellation, fractional-order | Transferable idea (cross-domain recall) |
| `struct:` | tdc, ring-oscillator, folded-cascode | Circuit structure |
| `metric:` | jitter, phase-noise, fom, nf | Numbers, always with conditions |
| `trust:` | L1 peer-reviewed, L2 simulation, notes, tutorial | How far a claim can be trusted |

Rules:

- Uncertain tags go to a review queue; do not force a classification.
- A neighboring field often holds the transferable idea: searching
  `tech:time-quantization` should surface ADC and SerDes papers when
  you are designing a TDC.
- Test retrieval with real questions you would ask, and report whether
  the expected papers surface with page anchors. Ingest counts alone
  do not prove the library can answer anything.

## Credibility ladder (summary)

L0 candidate → L1 evidenced (page-level citations) → L2 cross-validated
(behavioral model agrees) → L3 local transistor simulation →
L4 PVT + post-layout sign-off in your own process.

- Missing = `NR`, never estimated, never counted as a pass.
- Simulation and silicon are labelled separately, always.
- Numbers from another process node are method references; re-simulate
  before designing with them.
- A skill draft states what its evidence set does not cover.
