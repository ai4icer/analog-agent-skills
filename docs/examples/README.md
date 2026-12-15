# Worked examples / 算例

Three runnable, sanitized examples — one per checker. All numbers are
behavior-level model values, not silicon measurements. Install once from the
repository root, then run each command exactly as written:

```bash
pip install -e .
```

| # | Example | Checker | Expected headline |
|---|---|---|---|
| 1 | [Jitter integration](01-jitter-integration.md) | `pn2jitter` | 64.02 fs RMS (10 kHz–10 MHz, 3.6 GHz carrier) |
| 2 | [Spur mask](02-spur-mask.md) | `spur-mask` | `fail` at −50 dBc mask, `pass` at −45 dBc |
| 3 | [Jitter-power FoM](03-fom.md) | `fom` | −252.10 dB (111 fs, 5 mW, 40 MHz reference) |

中文速览：三组算例分别对应抖动积分、杂散掩模、FoM 检查器；输入、确切命令、
预期输出与测量口径都在各页内，照着跑即可核对。全部为行为级脱敏数字，非硅实测。
