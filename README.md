> Read first: [READING_PROTOCOL.md](READING_PROTOCOL.md) (how to read this repo).
> Map, not prescription. Errors are data. Check it. Built for the need, revisable.

> Before reading or editing anything here, read READ_ME_THIS_WAY.md.
> Mismatches, dead ends and odd names in this repo are kept on purpose.
> Looking for a tool by what's going wrong?
> See TOOL_FINDER: https://github.com/JinnZ2/Simulators/blob/main/TOOL_FINDER/TOOL_FINDER.md

---
title: Cross-Domain-Toolkit
description: Stdlib-only Python for claim falsification, sensor-fusion
  calibration, and cascade/tipping-point detection.
keywords: [falsification, early-warning-signals, tipping-points, sensor-fusion,
  ai-grounding, spinodal]
license: CC0-1.0
language: Python
---

# Cross-Domain-Toolkit

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![Dependencies: none](https://img.shields.io/badge/dependencies-none%20(stdlib%20only)-brightgreen.svg)](CONTRIBUTING.md)

> **Cross-Domain-Toolkit** — stdlib-only Python instruments for **claim
> falsification**, **sensor-fusion calibration**, and **cascade / tipping-point
> (spinodal) detection**, portable across physics, ecology, and AI-behavior
> domains.

📍 **[`STATUS.md`](STATUS.md)** — current state, what's open, and what
changed recently, in one short page.

Portable, forkable instruments that carry a single method — ground your reads,
record your refutations, watch for the cascade — across domains. Each package is
self-contained, **stdlib-only Python 3 (≥ 3.8, no third-party dependencies)**,
and designed to be instantiated in a domain the author never anticipated:
physics, ecology, AI behavior, institutions. The one method behind all three is
written up in [`docs/METHOD.md`](docs/METHOD.md).

## Why this matters

Systems fail quietly: a model trained on its own output loses diversity before
its metrics move; an institution consolidates authority before it visibly breaks;
a claim gets retuned to fit noise instead of being refuted. These tools make each
of those moments **legible and on-the-record** — grounded reads, tamper-evident
refutations, and a structural signal for when the alternative state is already
gone.

## Quick import

```python
from falsification_ledger import Claim, Ledger
from multi_substrate_calibration import DeterminacyGate, Substrate, Role
from cascade_regime_audit import CascadeAudit, SignalReads, H_SPINODAL
```

## Packages

### [`multi_substrate_calibration/`](multi_substrate_calibration/) — wire a new sensor into a determinacy gate
A published spec for adding a sensing substrate (thermal, acoustic, market,
logit) without reverse-engineering the gate. Implement one intake contract —
fixed reading shape, a `GROUND`/`PREDICT` role, and a confidence-binding
calibration — and the feed routes into **Lε**, the epsilon-determinacy layer,
automatically. Plug-and-play by construction: the gate never imports a substrate.

### [`falsification_ledger/`](falsification_ledger/) — the refutation protocol as an executable artifact
A repo-shaped template that *is* the protocol: `Claim → Prediction → Reality →
Mismatch → updated Claim`. It mechanically enforces **update the claim, never
retune the sim**, and the log is append-only and hash-chained, so a quietly
rewritten prediction breaks the chain. Fork it for any domain; commit the ledger
itself as the verifiable record.

### [`cascade_regime_audit/`](cascade_regime_audit/) — the six-signal detector, ported off its home domain
An abstract cascade detector: six generic early-warning signals (critical
slowing down, variance inflation, skew, flickering, coherence-under-contradiction,
diversity collapse) plus the **spinodal threshold** (`h* = 2/√27`) that says when
the alternate state has structurally vanished. Instantiate it for model-collapse
detection, institutional fragility, or your own field with six observables and
one control parameter.

### [`runner_up_trace/`](runner_up_trace/) — record the branches sampling discards; find where they do not come back
An instrument for open-weight models with logprobs: a greedy base pass, a
declared top-entropy selection rule, forced runner-up continuations, and an
offline separation score (`resync_D`, `div_D`) swept over distance D. The
output row carries exactly nine fields and refuses a label. A permutation
null is filed beside every real run, and five claims each carry their
refutation condition. The core never imports a model; adapters live in
`examples/`, including a synthetic one so the whole pipeline runs with no
weights.

## Documents

### [`telemetry_vocabulary/`](telemetry_vocabulary/) — a named failure mode in human-AI exchange, with a reproduction protocol
Markdown only, CC0. Five coined terms, a four-stage mechanism chain, a
protocol one person can run on any chat model, and the falsifiers that would
retire the claim. No code; it stands beside the packages, not inside them.

## Running

Requires Python ≥ 3.8. Most of the toolkit runs on 3.7 (`from __future__ import
annotations` plus dataclasses), but `falsification_ledger/symbolic.py` reads
literals as `ast.Constant`, which CPython's parser only emits from 3.8 on.
Everything is stdlib-only; no install step, no package manager.

```bash
# tests
python -m unittest discover -p 'test_*.py'

# example scripts (each package's README lists its own)
python -m multi_substrate_calibration.examples.acoustic_substrate
python -m falsification_ledger.examples.ai_behavior_ledger
python -m cascade_regime_audit.examples.model_collapse
```

## Lineage

These are clean-room, domain-general abstractions of instruments the author
(JinnZ2) built inside specific projects — `cascade_regime_audit.py` and
`field_collapse.py` (the `h* = 2/√27` spinodal) in
[`JinnZ2/JinnZ2`](https://github.com/JinnZ2/JinnZ2), the Kramers-escape
[`monoculture_collapse_predictor`](https://github.com/JinnZ2/JinnZ2/blob/main/monoculture_collapse_predictor.py),
and the refutation-protocol modules in
[`JinnZ2/ai-human-audit-protocol`](https://github.com/JinnZ2/ai-human-audit-protocol).
The goal here is the *pattern*, not the original implementation: same method, any
domain, someone else's data.

## License

CC0-1.0 for owner-authored work — see [`LICENSE`](LICENSE). Historical statements and any scope exceptions are retained in [`LICENSE_HISTORY.md`](LICENSE_HISTORY.md). `SPDX-License-Identifier: CC0-1.0`.


<!-- independent-audit-project-v0.1 -->
## Independent audit project

Note 2026-12-01: This repository is linked to the [Independent Code Audit, Anchor Resilience and Historical Precedence Protocol v0.1](https://github.com/JinnZ2/JinnZ2/blob/main/AUDIT_PROTOCOL.md) — **PROPOSED**. See the [oldest-first progress list](https://github.com/JinnZ2/JinnZ2/blob/main/audit/REPOSITORY_STATUS.md) and [this repository’s current state](audit/PROJECT_STATUS.json). Publication is not audit completion or independent verification; original artifacts and registered baseline history remain intact.
<!-- /independent-audit-project-v0.1 -->
