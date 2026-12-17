# Private Literature Library Playbook

English | 方法与模板（不含任何版权原文或文献清单）

How to turn a personal pile of papers into a searchable, skill-extracting
knowledge base — without publishing the papers themselves.

The publishing form is inspired by public note libraries such as
[YiDingg's repositories](https://github.com/YiDingg): one repository per
topic, a README index that maps content to use, notes and tools separated,
and an explicit license/attribution line. The difference here: the source
papers stay private; only the method, templates, and distilled skills are
published.

## The private / public split (non-negotiable)

| Layer | Where it lives | Published? |
|---|---|---|
| Paper PDFs, extracted text, index DB, literature list | Private storage only | Never |
| Ingest / search / summary code and schema | Private repo | Optional |
| Method, templates, taxonomy, distilled skills | Public repo | Yes, after a privacy scan |

Copyrighted text is searched locally only: no cloud embedding, no
republication, no long quotations. A distilled skill cites claims at
page level internally; the public version keeps the method and your own
validation numbers, not the source list.

## Pipeline: dropping files is the whole job

1. **Inbox** — one synced folder. The user drops PDFs; everything else
   is automated (stability wait, ingest, tagging, indexing, report).
2. **Ingest** — recursive scan, SHA-256 dedup, per-page text extraction,
   ~600-token chunks with page anchors. Scanned PDFs are marked
   `needs_ocr`, never silently dropped.
3. **Dedup in three layers** — file hash, then normalized-text
   fingerprint (strip download watermarks/timestamps), then
   same-DOI + same page count + near-equal text length. Same DOI with
   clearly different text (published vs manuscript) keeps both versions,
   linked by a work-family id.
4. **Naming** — `YYYY_short-title_VENUE.pdf`. Resolve venue/year from
   the DOI or an exact-title lookup before trusting extraction; unknown
   venue is `MISC`, never invented. Preview bulk renames, back up the
   name mapping, rebuild the index in the same pass.
5. **Summary mapping** — every paper gets a structured summary card
   ([template](summary-card-template.md)) linked to the original file
   and page anchors. An index without summaries is a file list, not a
   library.
6. **Browsable index** — generated articles: top index → topic and
   technique pages → per-paper card → original PDF at `#page=N`.
   Verify zero broken links after every rebuild.
7. **Retrieval** — full-text search over summaries *and* body text,
   hits carry document + page + credibility. Search the technique
   layer, not only the topic layer: neighboring fields hold the
   transferable ideas.
8. **Skill extraction** — retrieve the most relevant cluster, draft
   with applicability / method / failure boundaries / tradeoffs /
   quantified acceptance / claim-level evidence, then validate locally
   before trusting it. See the worked example:
   [fractional-order OTA](fractional-order-ota.md).

## Credibility ladder

- **L0** candidate — retrieved, not yet checked.
- **L1** evidenced — claim-level citations with page anchors.
- **L2** cross-validated — behavioral model or independent check agrees.
- **L3** local simulation — transistor-level in your own process.
- **L4** sign-off — PVT + post-layout extraction in your environment.

Missing data is `NR` (not reported), never estimated. Simulation and
silicon results are always labelled separately. Student notes and
tutorials are method references, not sign-off evidence.

## Batch report (counts decide "done")

Files received / ingested / renamed; venue identified out of total;
summaries present out of total; review-queue size; broken index links.
A batch with papers lacking summaries is ingested, not finished.

Pilot one subject batch first (tens of papers), measure summary quality
and retrieval with real questions, fix the format, then scale.

## Distilled skills published from the library

Method + behavioral validation only; NR = not reported, never estimated.
L2 = literature + behavioral cross-validation; L1 = evidenced method,
thresholds not transferable. Transistor/PVT/silicon = NR throughout.

| Skill | Level | One-line takeaway |
|---|---|---|
| [Fractional-order operator / OTA](fractional-order-ota.md) | L2 | GBW ≥ 10×f_hi or the phase budget fails at any order |
| [Tunable CPE / immittance](tunable-cpe-immittance.md) | L2 | Identify α by phase and slope; α drift while tuning must be measured |
| [Passive RC synthesis](passive-rc-network-synthesis.md) | L2 | Foster residues all positive + ≤5% magnitude error gate |
| [ADPLL DTC calibration](adpll-dtc-background-calibration.md) | L2 | Gain calibration cannot remove INL floor; integer boundary unproven locally |
| [Miller compensation OTA](miller-compensation-ota.md) | L2 | Cc > 0.22·CL rule silently assumes gm2 >> gm1 |
| [Fractional resonator / notch](fractional-resonator-notch.md) | L2 | f_maxZ and zero-reactance split 15% when α ≠ β |
| [PLL FM demodulation](pll-fm-demodulation-linear-vco.md) | L2 | Kvco linearity first; BW ≥ 10×fm |
| [2.4 GHz cross-technology interference](cross-technology-interference-24ghz.md) | L1 | Duty cycle often dominates distance; BLE thresholds NR |
| [MOS-RC constant-phase element](mos-rc-constant-phase-element.md) | L2 | ≥4 sections for ≤3°; design band +1 decade each side |
| [Fractional PLL stability](fractional-pll-stability.md) | L2 | μ ≤ 1.4 for PM ≥ 45°; GL memory M ≥ 200 |
| [Fractional oscillator startup](fractional-oscillator-startup.md) | L2 | Smaller α raises gain threshold: K = 3 + 2·cos(απ/2) |
| [Reconfigurable fractional filter](reconfigurable-fractional-filter.md) | L2 | α = 1.5 peaks +2.3 dB at ω0; ≥5 sections for 4 decades |
