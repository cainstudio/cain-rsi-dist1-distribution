#!/usr/bin/env python3
"""Standalone verifier for RSI-DIST-1 (record-level). Imports no CAIN code."""
from __future__ import annotations

import hashlib
import json
import statistics
import sys
from pathlib import Path

CAPS = [8, 16, 24, 32, 48, 56]


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    fails = []

    def check(name, cond, detail=""):
        print(("PASS  " if cond else "FAIL  ") + name + (f"  [{detail}]" if detail and not cond else ""))
        if not cond:
            fails.append(name)

    pre = json.loads((root / "PREREGISTRATION.json").read_text())
    salts = json.loads((root / "SALTS.json").read_text())
    check("salt commitment", hashlib.sha256(salts["salt"].encode()).hexdigest() == pre["salt_commitment"])
    rows = [json.loads(l) for l in (root / "ROWS.jsonl").read_text().splitlines() if l.strip()]
    ana = json.loads((root / "ANALYSIS.json").read_text())
    keys = sorted({(r["salt"], r["world"]) for r in rows})
    check("row count", len(rows) == len(keys) * 2 * len(CAPS), str(len(rows)))

    def cell(b, c):
        return [next(r["sealed_rate"] for r in rows if r["salt"] == s and r["world"] == w
                     and r["bank"] == b and r["cap"] == c) for (s, w) in keys]

    bad = [k for k in ana["cells"] if abs(round(statistics.mean(cell(k.split("|")[0], int(k.split("|")[1]))), 4) - ana["cells"][k]) > 1e-9]
    check("cells recompute", not bad, str(bad[:3]))
    check("H1", ana["verdicts"]["H1_shared_reaches_90_at_16"] == ("CONFIRMED" if ana["cells"]["SHARED|16"] >= 0.90 else "NEGATIVE"))
    check("H2", ana["verdicts"]["H2_indep_below_60_at_16"] == ("CONFIRMED" if ana["cells"]["INDEP|16"] < 0.60 else "NEGATIVE"))
    h3 = statistics.mean([a - b for a, b in zip(cell("SHARED", 32), cell("INDEP", 32))])
    check("H3", ana["verdicts"]["H3_shared_beats_indep_at_32"] == ("CONFIRMED" if h3 >= 0.20 else "NEGATIVE"))
    check("verdict", ana["verdict"] == "DISTRIBUTION_LAW_CONFIRMED", ana["verdict"])

    man = json.loads((root / "MANIFEST.json").read_text())
    for f, h in man["files"].items():
        check("manifest " + f, hashlib.sha256((root / f).read_bytes()).hexdigest() == h)
    leaves = [hashlib.sha256((f + ":" + h).encode()).hexdigest() for f, h in sorted(man["files"].items())]
    while len(leaves) > 1:
        if len(leaves) % 2:
            leaves.append(leaves[-1])
        leaves = [hashlib.sha256((leaves[i] + leaves[i + 1]).encode()).hexdigest() for i in range(0, len(leaves), 2)]
    check("merkle root", (root / "MERKLE_ROOT.txt").read_text().strip() == leaves[0])
    print(f"\n{len(fails)} failure(s)\nRESULT:", "PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
