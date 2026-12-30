# Cascade Regime Audit (abstract)

A domain-agnostic port of a field-specific `cascade_regime_audit`. It does not
make your model smarter — it puts the *orthogonal frame* beside it: **is this
system being driven toward a saddle-node where the alternate state stops
existing?** Instantiate it in your domain by supplying six observables and one
control parameter.

## Two independent reads, kept separate

### 1. The six-signal detector (statistical early warning)

Six generic signatures of a system approaching a critical transition, each
normalized to a `[0, 1]` pressure. Map your domain's observables onto them — you
don't re-derive them.

| # | signal | what it means |
|---|---|---|
| S1 | `critical_slowing_down` | recovery from perturbation gets slower (lag-1 autocorrelation ↑) |
| S2 | `variance_inflation` | fluctuation amplitude grows near the tipping |
| S3 | `skew_to_alt_well` | the distribution leans toward the other state |
| S4 | `flickering` | dwell times split; the system jumps between states |
| S5 | `coherence_under_contradiction` | when perturbed, coherence **rises** instead of falling — the system is sealing/defending, not updating. **Rising coherence under contradiction is a RED signal, not reassurance.** |
| S6 | `diversity_collapse` | units synchronize; effective degrees of freedom fall; independent buffers vanish |

Anything you can't measure, leave at `0.0` — it abstains, it never fabricates a
warning.

### 2. The spinodal threshold (structural)

Independent of the statistics: a control parameter `h_eff` (net forcing /
consolidation ratio). Past the spinodal the minority well disappears by a
**saddle-node bifurcation** and escape is no longer reversible. Canonical cusp
value:

```
h* = 2 / √27 ≈ 0.3849      (H_SPINODAL)
```

Override it if your normalized forcing uses a different scale.

NEWER WORK 2026-12-29 (observable-alignment caveat; h* is model-structural): Morr, Börner, Terpstra & Kuehn, "Coherence of AMOC resilience across a model hierarchy" · arXiv:2612.29312v1 · 2026-12-17 · ABSTRACT; Chekroun & Lucarini, "Beyond Critical Slowing Down: Slow Modes, Extreme Tails, and Field Decoherence in Tipping Transitions" · arXiv:2607.11350v2 · 2026-09-27 · ABSTRACT
relation: EXTENDS-AVAILABLE · OBSERVED
scope: h* above is a property of the assumed cusp potential, not of the observed system. Morr et al. compute four resilience concepts (local resilience, convergence time, basin volume, minimal critical shock) across a four-model AMOC hierarchy: no measure changes in the same direction across all models, and measures disagree within the same model — so a threshold calibrated on one model need not transfer. Chekroun & Lucarini show a small localized albedo change can add a pair of folds, so a distance-to-tipping carries structural as well as statistical uncertainty. An executable check is beside this README: `examples/h_star_model_structure_2026-12-29.py` (M-move, WO-CURRENCY1C) perturbs the canonical potential by 5-10% and reports the fold moving 1-8%, with extra folds possible under asymmetric terms. Practical caveat: when instantiating the audit, align the chosen observables with the model class the spinodal was derived for, and state h* as model-structural. H_SPINODAL and all old code are unchanged; the canonical value above is kept as written.

## Why both, and how they combine

The statistics and the structure fail in opposite directions, so the audit
reports both:

| | below spinodal | past spinodal |
|---|---|---|
| **low pressure** | `STABLE` | `COMMITTED` — calm only because there's nothing left to fluctuate toward |
| **high pressure** | `STRESSED` — the actionable window | `CASCADE` — running; warnings are now history |

The dangerous cell is `COMMITTED`: the early-warning signals go quiet *after*
the alternate state is already gone. Watching signals alone would call that
"recovered." The spinodal read is what stops the mistake.

## Instantiate it in your domain

```python
from cascade_regime_audit import CascadeAudit, SignalReads

audit = CascadeAudit(fire_threshold=0.6, pressure_threshold=0.5)

signals = SignalReads(
    critical_slowing_down=0.8,
    variance_inflation=0.85,
    skew_to_alt_well=0.8,
    flickering=0.75,
    coherence_under_contradiction=0.9,   # rising coherence under contradiction
    diversity_collapse=0.85,
)
result = audit.audit(signals, h_eff=0.45)   # h_eff past H_SPINODAL
print(result.regime.value, result.note)     # -> "cascade  ..."
```

Reference mappers turn a raw series into signals — they live in
[`mappers.py`](mappers.py) (re-exported from the package root) and are tested
independently of the detector: `slowing_down_from_series` (lag-1 autocorrelation
→ S1), `variance_inflation_from_series` (variance vs a baseline → S2), plus
`lag1_autocorr`, `normalized_variance`, `abs_skew`, and
`coefficient_of_variation`. They're optional — map your own observables however
you like — but each returns a value already normalized to `[0, 1]`:

```python
from cascade_regime_audit import (
    SignalReads, slowing_down_from_series, variance_inflation_from_series,
)

residuals = [0.10, 0.14, 0.19, 0.27, 0.38, 0.55]   # recovery getting slower
baseline_var = 0.02                                 # variance in a calm epoch

signals = SignalReads(
    critical_slowing_down=slowing_down_from_series(residuals),
    variance_inflation=variance_inflation_from_series(residuals, baseline_var),
    # ...map the remaining four signals from your own observables
)
```

`variance_inflation_from_series` maps the variance ratio (current / baseline)
onto `[0, 1]` as `1 − 1/ratio`: `0` at baseline, `0.5` at 2×, `0.9` at 10×. Swap
in a domain-specific calibration if you have one.

### S5 is the one people get backwards

`sealing_under_contradiction(coherence_baseline, coherence_under_contradiction,
contradiction_level)` is the reference mapper for S5, and it takes three inputs
because S5 is a *response*, not a state:

```python
S5 = contradiction_level × max(0, (c_under − c_base) / (1 − c_base))
```

S5 does **not** measure disagreement. Disagreement is ordinary, and the other
signals already see it. S5 fires when contradiction arrives and coherence
**rises anyway** — the system closing ranks instead of updating. A healthy
system's coherence *falls* when it meets a contradiction, while it works out
which part of itself was wrong, so falling or flat coherence returns `0.0`.
With no contradiction there is nothing to respond to and the signal abstains: a
serene system that was never challenged is not evidence of sealing.

The tempting shortcut is to feed a sensor-fusion gate's raw conflict score
straight in. Don't — conflict measures sources *disagreeing*, which is closest
to a low coherence reading, so wiring it to S5 inverts the meaning. Use conflict
as the `contradiction_level` input and measure coherence separately.

## Worked instantiations

- `examples/model_collapse.py` — generative model trained on synthetic output;
  `h_eff` = synthetic-data fraction. Shows `stressed` → `cascade` across
  generations.
- `examples/institutional_fragility.py` — an institution consolidating
  authority; `h_eff` = consolidation ratio. Shows that *the same signals* read
  `stressed` below the spinodal and `cascade` past it.
- `examples/cusp_atlas.py` — eight domains that already know where their own
  fold is (Euler buckling, van der Waals, Semenov ignition, AMOC shutdown, Allee
  collapse, grid voltage nose, Griffith fracture, fishery MSY), each with a
  mapper putting its control/critical ratio on the detector's scale so that
  ratio 1.0 lands exactly on `H_SPINODAL`. This is what makes the audit a
  *calibrated* instrument rather than an analogy.

Tests: `python -m unittest cascade_regime_audit.tests.test_cascade_audit`

## Finds-by (ALIAS_PROPOSED, 2026-11-09)
Note 2026-11-09: added by WORK ORDER TOOL FINDER part 1; aliases derived from this
tool's stated scope only. Index: Simulators `TOOL_FINDER/TOOL_FINDER.md`.

- is the system near a tipping point
- early warning signals of collapse
- signals going quiet after collapse
- alternate state stops existing
- avoided term: AVOIDED_TERM_UNSTATED
- measures: "**is this system being driven toward a saddle-node where the alternate state stops existing?**"
- breaks when: "It does not make your model smarter"
