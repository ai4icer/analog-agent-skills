# 2.4 GHz Cross-Technology Interference and Coexistence Assessment

Distilled skill from the [literature library playbook](README.md). Method and behavioral validation numbers only; no source text or literature list. Confidence **L1** (measured evidence for the method; victim-specific thresholds NR).

## Applicability
Coexistence assessment flow for the 2.4 GHz ISM band. Evidence is measured
with LoRa as the victim receiver; **BLE victim thresholds are NR and must
not be transplanted** — borrow the method, never the numbers.

## Method
Fix the desired link; sweep interferer distance, channel overlap
(co-channel / in-band / adjacent) and modulation parameters (spreading
factor, bandwidth); measure packet reception ratio (PRR) and protection
ratio (PR) curves; relate SINR threshold to minimum separation distance.
Control interferer duty cycle before sweeping distance.

## Failure boundaries
Conclusions hold only for the victim technology tested — LoRa CSS spreading
gain and BLE GFSK + frequency hopping differ completely. Lab distance /
antenna / duty cycle vs real deployments. Uncontrolled duty cycle makes
PRR incomparable across tests.

## Reported figures (measured)
SF5–12, distance 5 cm–3 m PRR curves; SF5/SF12 at 200/400 kHz bandwidth PR
curves. Specific PR values were not digitized in the source extract: NR.

## Assumption model (not literature values)
Assuming SINR thresholds SF5 = −5 dB / SF12 = −17 dB and −10 dB SINR at
1 m: PRR = 0.9 separation ≈ 2.1–3.0 m (SF5) vs 0.7–0.8 m (SF12) for path
-loss exponent 3/2. Duty cycle 0.1 / 0.5 / 0.9 caps PRR at ≈ 0.91 / 0.55 /
0.19 — **duty cycle often dominates distance**.
**Acceptance:** every report states victim technology, SF/bandwidth,
distance, duty cycle and channel overlap — missing any one makes results
incomparable. BLE coexistence needs its own measurement.
