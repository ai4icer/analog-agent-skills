# analog-agent-skills

English | [简体中文](README.zh-CN.md)

**Deterministic checkers for PLL/analog design review — CLI + MCP + Agent Skill.**

Turn phase-noise plots and PLL specs into pass/fail verdicts your AI agent (or CI) can trust.

> Why not just ask the LLM? Because jitter integration bands, SSB factors, and FoM conventions are exactly where prose math goes wrong. These checkers are units-aware, reproducible, and cite their formulas.

## Quickstart (10 seconds)

```bash
pip install -e .
aask pn2jitter --csv examples/pn_sample.csv --f-lo 1e4 --f-hi 1e7 --carrier 3.6e9
aask spur-mask --csv examples/spurs_sample.csv --mask-dbc -50
aask fom --jitter-fs 111 --power-mw 5
```

Sample verdict (actual output for `examples/pn_sample.csv`, trimmed):

```json
{"rms_jitter_fs": 64.02, "integrated_dbc": -59.79,
 "band_hz": [10000.0, 10000000.0], "carrier_hz": 3600000000.0,
 "assumptions": ["SSB L(f), factor 2 to phase variance", "log-log interpolation",
                 "behavior-level, not silicon-measured"]}
```

CSV inputs are exactly two numeric columns; `#` comments and a text header
row are skipped. A half-numeric first row is bad data (not a header), and
extra columns are rejected rather than silently ignored. Bad input exits
with code 2 and a one-line error (no traceback).

## Checkers

| Checker | Question it answers |
|---|---|
| `pn_to_jitter` | Phase-noise CSV -> RMS jitter (fs/UI), band always stated |
| `spur_mask_check` | Spur table vs mask -> margins + worst spur + verdict |
| `adpll_fom` | Jitter-power FoM with stated conventions |

## Worked examples (behavior-level, not silicon-measured)

Three runnable examples with inputs, exact commands, expected outputs, and
measurement conventions: [docs/examples/](docs/examples/README.md) —
[jitter integration](docs/examples/01-jitter-integration.md) ·
[spur mask](docs/examples/02-spur-mask.md) ·
[FoM](docs/examples/03-fom.md)

Handing a task to an AI agent? Start with the one-page
[Agent Context Checklist](docs/agent-context-checklist.md) — boundaries,
evidence, and three-layer acceptance.

Using an AI agent service for Virtuoso/SKILL/Calibre work? Verify its
claims against a tiered evidence ladder — manual retrieval, function
probing, and sandbox/local execution — before trusting API, version, or
signoff answers: [Virtuoso Agent Verification](docs/virtuoso-agent-verification/README.md),
with a deterministic claim gate
(`python -m analog_agent_skills.verify_claims examples/claims_sample.json`)
and an agent skill at `skills/virtuoso-verify/SKILL.md`.


Building a private paper library your agent can search and distill
skills from? See the [Literature Library Playbook](docs/literature-library/README.md)
— summary mapping, multi-layer taxonomy, credibility ladder, and a
12 distilled skills (fractional-order circuits, DTC calibration,
Miller compensation, coexistence assessment). Method and templates only; your
papers stay private.

Anchored to the companion ADPLL model (fc=800 kHz, PM~73 deg, ~111 fs, spur -48.9 dBc):
[ai4icer/adpll-modeling](https://github.com/ai4icer/adpll-modeling) ·
DOI [10.5281/zenodo.25221871](https://doi.org/10.5281/zenodo.25221871)

![demo](docs/demo.png)

## MCP server (zero dependencies)

`aask-mcp` speaks MCP (JSON-RPC 2.0 over stdio) with no extra packages —
point any MCP client at it:

```json
{"mcpServers": {"analog-agent-skills": {"command": "aask-mcp"}}}
```

Tools: `pn_to_jitter`, `spur_mask_check`, `adpll_fom` — same inputs and
assumptions as the CLI, returned as structured JSON. Malformed requests
(non-object request/params/arguments) get a JSON-RPC error response
instead of crashing the server loop.

## Tests

```bash
python -m unittest discover -s tests -v   # offline, stdlib only
```

## Related projects

- [`ai4icer/ic-design-agent-skills`](https://github.com/ai4icer/ic-design-agent-skills) — 11 playbook-style `SKILL.md` guides for digital/analog/RF IC design, layout signoff, Virtuoso workflows, and research methodology. This repo is the deterministic counterpart: executable numeric checkers and evidence gates, not prose playbooks.
- [`ai4icer/adpll-modeling`](https://github.com/ai4icer/adpll-modeling) — behavioral ADPLL models (TDC + digital loop filter + DCO) behind the FoM/jitter conventions used here.

## Status

CLI + MCP server + 3 numeric checkers (`pn_to_jitter`, `spur_mask_check`,
`adpll_fom`) + claim-verification gate (`verify_claims`) + 2 Agent Skills
(`skills/pll-check`, `skills/virtuoso-verify`), 22 offline tests passing.
MIT licensed.
