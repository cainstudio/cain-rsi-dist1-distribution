# RSI-DIST1 — distribution study

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`

Sealed evidence bundle: `rsi-dist1-distribution-2026-12-04`.

- OMEGA seal: **n/a** (n/a)
- Merkle root: `n/a`

## Verify

```bash
cd bundle
python3 -I verify_dist1_offline.py .
```

The verifier imports no CAIN code. A seal certifies re-verification at sealing time; it is not an
external review. See `bundle/LIMITATIONS.md` and `bundle/MANIFEST.json`.
