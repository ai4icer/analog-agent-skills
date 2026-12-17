# Per-Paper Summary Card Template

One card per paper, linked to the original file with page anchors.
Fill from the paper; unknown fields stay `NR` — never invent numbers,
venues, or conclusions to make the card look complete.

```markdown
# YYYY — Short title — VENUE

- Original: <relative link to PDF>  ·  Pages: N  ·  DOI: <if known>
- Tags: topic:<...> tech:<...> struct:<...> metric:<...>
- Credibility: L1 (peer-reviewed / simulation / tutorial / notes)
- Status: draft | insufficient | needs_ocr

## Problem
What limitation or question does this paper address? (1-2 sentences)

## Method / structure
The core idea and circuit/system structure. Name the technique layer
(e.g. time quantization, calibration, noise cancellation) so
cross-domain retrieval can find it from neighboring fields.

## Key results (with conditions)
- Metric = value @ conditions (process, supply, frequency, band)
- Always state the conditions next to the number; a jitter without an
  integration band, or a FoM without its convention, is not a result.

## Limitations
What the paper does not cover, where it breaks, what is NR
(PVT, noise, silicon, area, ...).

## Reusable points
What transfers to your own design, and what must be re-simulated in
your process before use.

## Evidence
- Claim -> page anchor (p.N). Simulation vs silicon labelled.
```

## Index article structure

```
index/
  README.md            top index: counts, module map, known gaps
  summaries.md         every card in one table (topic x technique)
  topics/<topic>.md    per-topic listing with one-line takeaways
  tech/<technique>.md  per-technique listing (cross-domain recall)
  docs/<paper>.md      the summary card itself
```

The top index also lists **known gaps**: topics the library cannot
answer yet. A gap reported plainly beats a confident draft built on
thin sources.
