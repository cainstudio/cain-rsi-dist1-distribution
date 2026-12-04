# RSI-DIST-1 — the memory requirement is a property of the task distribution

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

Same primitives, same library shape, two task banks:
- **SHARED**: 4-step targets are pairs of 8 recurring two-step motifs.
- **INDEP**: 4-step targets are four independently drawn primitives.

| cap | SHARED | INDEP |
|---|---|---|
| 8 | see ANALYSIS | see ANALYSIS |
| 16 | **1.00** | **0.008** |
| 32 | 1.00 | 0.148 |
| 56 | 1.00 | 0.551 |

**H1 (SHARED ≥0.90 at 16), H2 (INDEP <0.60 at 16), H3 (gap ≥0.20 at 32), H4 (monotone) all CONFIRMED.**
Verdict **DISTRIBUTION_LAW_CONFIRMED**.

## The law

The memory requirement is not a constant. A family whose tasks share recurring
sub-behaviours is fully covered by **~16** stored behaviours; an independent family needs
**>56** for about half. This is the substrate-side answer to the capacity bottleneck: either
buy a larger memory, or make the task distribution reuse behaviours.

Limit: constructed permutation substrate; 8 worlds; the SHARED motif set is shared by dev and
sealed by construction (that is the property under test); same team; 0 external attestations.

```bash
python3 verify_dist1_offline.py .
```
