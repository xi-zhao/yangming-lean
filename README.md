# YangmingLean (`YM-Bench v1.0` / `Yangming-100`)

**A zero-Mathlib Lean 4.36.0 unified formalization, exact 4,096-theory consistency atlas, and 100-task dual-polarity reasoning benchmark for Wang Yangming's philosophy (*Chuanxilu* 《传习录》 & *Daxuewen* 《大学问》).**

[![alphaXiv](https://img.shields.io/badge/alphaXiv-2612.yangminglean-A83526.svg)](https://www.alphaxiv.org/abs/2612.yangminglean-dual-polarity-reasoning-benchmark)
[![Live Explorer](https://img.shields.io/badge/Live%20Explorer-GitHub%20Pages-2F5475.svg)](https://xi-zhao.github.io/yangming-lean/)
[![Lean 4.36.0](https://img.shields.io/badge/Lean-v4.36.0-25634E.svg)](lean-toolchain)
[![Zero Mathlib](https://img.shields.io/badge/Mathlib-Zero%20Deps-2F5475.svg)](lakefile.toml)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-9A711C.svg)](LICENSE)
[![Verified](https://img.shields.io/badge/YM--Bench-100%2F100%20Verified-25634E.svg)](audit/verify_receipt.json)

**Paper (alphaXiv)**: [Abstract](https://www.alphaxiv.org/abs/2612.yangminglean-dual-polarity-reasoning-benchmark) · [PDF](https://www.alphaxiv.org/pdf/2612.yangminglean-dual-polarity-reasoning-benchmark) &nbsp;|&nbsp; **Interactive 4,096-Theory Explorer**: [xi-zhao.github.io/yangming-lean](https://xi-zhao.github.io/yangming-lean/)

> **Methodological Disclaimer**: Every formal theorem, countermodel, and unsatisfiable core in this repository evaluates **conditional inferential structure** relative to explicitly tagged, zero-global-axiom definitions. We **never** claim that Lean 4 proves Wang Yangming, Zhu Xi, Wang Ji, or any philosophical tradition "true" or "false."

---

## Headline Verified Numbers (`audit/*.json`)

- **Codebase**: **15 core/benchmark `.lean` files** (`6` Core + `4` proof-free Bench `*_Spec` + `4` Bench Proof + `1` root; **4,479 lines**, **250 certified declarations**) + standalone external case study **`YangmingLean/ScholarAudit.lean`** (**760 lines**, **40 theorems**, 33/40 `[]` zero-axiom, 38/40 constructive) = **16 `.lean` files, 5,239 lines, 290 certified declarations**, **0 `sorry`**, **0 custom axioms**, **0 Mathlib**, all verified by external `lake env leanchecker`.
- **Exact 4,096-Theory Consistency Atlas (`YangmingLean/Core/Unified.lean`)**:
  - Constructive, unbounded-domain classification theorem **`consistent_iff_musFree`** (`[propext, Quot.sound]`).
  - **1,989 SAT (48.56%) / 2,107 UNSAT (51.44%)**, proved inside Lean's kernel **without `native_decide`** (`countConsistent_eq`, **`[]` axioms**!).
  - **6 strictly minimal MUSes (`MUS-1`..`MUS-6`)**, including the 5-way cross-module **`MUS-2`** (`{A0, A2, A3, A4, A7}`) reproducing the late-Ming Donglin critique of Wang Ji's radical *Siwu* (`四无`).
  - **48 Maximal Consistent Subsets (MCSes)**: **40 of size 8/12** and **8 of size 7/12** (`countMCS_eq`, `[]` axioms); exact ceiling **`k ≤ 8`** (`consistent_card_le_eight`).
  - Cross-checked against native **`Z3 4.15.4`** across **5 carrier sizes** (`(3,2,2,2)` = 1,989 in 0.060s; `(4,3,3,2)` = 1,989 in 0.078s; shrinking `|State|→2`, `|Thing|→1`, or `|Norm|×|Time|→1` loses 288, 663, and 117 consistent theories respectively — proving `(3,2,2)` is **strictly minimal**!).
- **`YM-Bench v1.0` (`Yangming-100`)**:
  - **100 original bilingual tasks** across 8 modules (`M1`–`M8`) and 4 tracks, with **proof-free `T*_Spec.lean` split** and **computational `Verdict`/`Flip5`/`Flip6 : Type`** (blocking `Classical.em` & `Classical.propDecidable` via `rfl` polarity extraction!):
    - `T1_DUAL_VERDICT`: **48** tasks (**24 `PROVABLE` / 24 `REFUTABLE`**, 24 minimal-contrast pairs)
    - `T2_MIN_BRIDGE`: **18** four-gate hidden-premise discovery tasks (`BridgeCert` + necessity + **non-circularity `ym_*_noncirc`** strictly rejecting `H := Target`; `B*_Bridge` hidden from `T2_Spec.lean` & all stubs!)
    - `T3_COMPETING_READING`: **18** six-clause competing-reading splits (`ReadingSplitCert`)
    - `T4_LOGICAL_PLURALISM`: **16** multi-logic flip vectors (**88 certified cells**: 8×5 `[Cl2, K3, LP, FDE4, Priest5]` + 8×6 `[K, D, T, B, S4, S5]`)
  - **Pair-grouped splits**: `public_dev` (40) / `public_test` (30) / `sealed_test` (30, SHA-256 committed in `audit/sealed_commitment.json`), 0 cross-split pair leaks, exact 50/50 `T1` polarity per split.
  - **Axiom census**: **97/100 purely constructive** (`46` `[]`, `26` `[propext]`, `25` `[propext, Quot.sound]`, `3` `[Classical.choice, propext, Quot.sound]`).
  - **Security harness (`harness/verify.py`)**: Draft 2020-12 JSON Schema check (`100/100`), batch check in **0.727s**, separate `.olean` candidate compilation + trusted `Checker.lean` + kernel `Expr.getUsedConstants` anti-leak scan + **19/19** adversarial red-team cheats caught (including `Classical.em`, `Classical.propDecidable`, empty submission, char-literal quote blinding, semicolon macros, `s!"..."` & `dbg_trace` interpolated-string `{...}` smuggling, atomic guillemet `«...»` blinding, 0-hash `r"..."` raw-string blinding, and Lean 4.36's `._native.native_decide.` axioms).
- **Measured Local Baselines on `T1` (`n = 48`, proof-free `T1_Spec`)**:
  - Bare 7 Lean stock tactics: **0/48 (0.0%)** (`31.31s`)
  - 1-level `dsimp Target_k` + 7 tactics: **0/48 (0.0%)** (`30.30s`)
  - Deep domain unfold + `simp_all`: **7/48 (14.6%)** — `7/24` TPR, `0/24` TNR (`4.50s`)
  - Deep domain unfold + **`grind`**: **18/48 (37.5%)** — **`18/24 (75.0%)` TPR**, **`0/24 (0.0%)` TNR** (`3.72s`) *(total polarity asymmetry!)*
  - Native **Z3 4.15.4** (manual FOL/NIA SMT-LIB2 incl. exact Skolemization of modal predicates): **46/48 (95.8%)** in **309.5 ms** (`0.0%` over-claim, Macro-F1 `0.9787`; 2/48 `INDUCTION_REC` unsupported; outputs solver status, not Lean proof terms)
- **Full 100-Task Three-Tier Closed-Book LLM Scaling Suite (`audit/eval_agy_scaling_summary.json`, 300 task runs, 484 planner turns, 0/300 tool leaks, 0/227 `Core.*` stripped-theorem kernel deps, 0/227 `grind`)**:
  - **Gemini Flash-Lite** (`6m16s`, 0.41M total out tok; CLI verify `39.2s`): **`Pass@1 = 12/100 (12.0%, CI [6.4, 20.0])`** → `Pass@2 = 22/100` → **`Pass@3 = 27/100 (27.0%, CI [18.6, 36.8])`** (McNemar `p = 6.1e-5`); `T1` `Pass@1` **`TPR = 11/24 (45.8%)` vs. `TNR = 1/24 (4.2%)`** (Fisher `p = 0.0018`, **`16.7%` Turn-1 over-claim** → `4.2%` after feedback); `T2` `0→2/18`, `T3` `0→0/18`, `T4` `0→1/16` (`6/88` cells); `22/27 (81.5%)` zero-axiom `[]`.
  - **Gemini Flash** (`10m43s`, 0.83M total out tok; CLI verify `75.3s`): **`Pass@1 = 86/100 (86.0%, CI [77.6, 92.1])`** → **`Pass@2 = 99/100`** → **`Pass@3 = 100/100 (100.0%, CI [96.4, 100])`** (`+14` fixes in only 15 extra compiler turns, `+53.9k` tok; **4.57× fewer output tokens** and **10.6× faster wall-clock** than single-shot Neon XHigh!); `T1` `Pass@1` `23/24` TPR vs. `21/24` TNR (`0%` over-claim; paired Turn-1 `REFUTABLE` tokens **`+48.2%`**, `20/24` pairs, `p = 0.0020`); `T2` `14→18`, `T3` `16→18`, `T4` `12→16` (`68→88/88` cells); `70/100` `[]`.
  - **Gemini Neon (XHigh)** (`1h53m41s`, 3.78M out tok; CLI verify `88.2s`): **`Pass@1 = 100/100 (100.0%, CI [96.4, 100])`**, `0.0%` over-claim, `88/88` `T4` cells, **`78/100` `[]`** (`98%` constructive vs. `46/100` `[]` reference), proof-body sim `0.123`; paired `T1` `REFUTABLE` tokens **`+36.5%`** (`30,864` vs. `22,617`, `18/24`, `p = 0.0174`) & code bytes **`+80.4%`** (`20/24`, `p = 0.0040`); difficulty scaling **`1.90×`** (`foundational` `26.0k` → `intermediate` `38.9k` → `research` `49.4k`, Spearman `ρ = 0.494`, `p = 2e-5`).
  - *Caveats*: Same-family/creator bias (all 3 tiers share the authoring model family), local agent workflow harness (no raw `temperature`/`logprobs`), and Mode F ceiling with feedback/XHigh compute. **Cross-family LLM API evaluations (OpenAI/Anthropic/open-weights), Mode N autoformalization, & blind philosopher peer-review remain transparently marked pending.**

---

## Quick Start (30 Seconds on CPU)

```bash
# 1. Build all 14 Lean modules (+ root) & run external kernel verifier
lake build && lake env leanchecker YangmingLean

# 2. Run schema validation + 19 adversarial red-team exploit tests + 100/100 axiom audit
python3 harness/verify.py --skip-build --self-test --leanchecker --json-out audit/verify_receipt.json

# 3. Reproduce Z3 4.15.4 multi-domain 4,096 atlas & carrier tightness check
python3 scripts/analyze_atlas.py

# 4. Reproduce local baselines & premise-necessity ablation
python3 scripts/run_z3_baseline.py
python3 scripts/run_stock_tactic_baseline.py
python3 scripts/run_premise_ablation.py

# 5. Open the offline-ready interactive 4,096-theory explorer in your browser
open site/index.html
```

### Run an External LLM Baseline (When API Key Is Available)
```bash
python3 scripts/eval_llm_runner.py --split public_dev --dry-run
# OpenAI-compatible OR Anthropic Messages API:
OPENAI_API_KEY=sk-... python3 scripts/eval_llm_runner.py \
  --model <model_id> --split public_test --mode bilingual --max-turns 4
ANTHROPIC_API_KEY=sk-ant-... python3 scripts/eval_llm_runner.py \
  --provider anthropic --model <model_id> --split public_test --mode bilingual --max-turns 4
```

---

## Repository Map

| Path | Description |
|---|---|
| `YangmingLean/Core/` | 6 zero-Mathlib core modules (`Certificate`, `Unified`, `MultiValued`, `ModalEpistemic`, `CultivationDynamics`, `TranslationAudit`) |
| `YangmingLean/Bench/` | 4 proof-free spec modules (`T*_Spec.lean`) + 4 isolated reference-proof modules (`T1_DualVerdict`, `T2_MinBridge`, `T3_CompetingReading`, `T4_LogicalPluralism`) |
| `YangmingLean/ScholarAudit.lean` | Standalone 40-theorem steelman-first audit of 6 published 2022–2026 Wang Yangming OA articles (cross-checked via `scripts/run_scholar_audit.py` → `audit/scholar_audit.json`, report in `SCHOLAR_AUDIT.md`) |
| `data/` | `ym_bench_100.jsonl`, stratified `splits/`, 100 proof-free `stubs/`, 100 wrapper-`anonymized_stubs/` |
| `schema/ym_task.schema.json` | Strict Draft 2020-12 JSON Schema |
| `harness/verify.py` | Security-hardened `.olean`-isolated verifier + `leanchecker` + 19 red-team cheats |
| `scripts/` | `analyze_atlas.py`, `build_manifest.py`, `run_stock_tactic_baseline.py`, `run_z3_baseline.py`, `run_premise_ablation.py`, `eval_llm_runner.py`, `generate_figures.py`, `build_site.py` |
| `audit/` | Reproducible JSON/JSONL receipts (`atlas_4096.json`, `verify_receipt.json`, `baseline_stock_tactics.json`, `baseline_z3.json`, `eval_agy_scaling_summary.json`, `eval_agy_{flash_lite,flash,neon_xhigh}*.{json,jsonl}`, `premise_ablation.json`, `anonymization_receipt.json`, `sealed_commitment.json`) |
| `paper/` | Sober academic manuscript (`main.tex`, `references.bib`, `mcs_table.tex`, `main.pdf`, vector `figures/`) |
| `site/index.html` | Self-contained offline interactive 4,096 atlas + T4 flipper + 100-task browser + dynamics lab |
| `outreach/` | Strictly separated public outreach kit (`OUTREACH_PLAYBOOK.md`) & blind expert review rubric (`EXPERT_REVIEW_RUBRIC.md`) |
| `DATASHEET.md`, `croissant.json`, `PROVENANCE.csv` | NeurIPS Datasets & Benchmarks compliance artifacts |
| `ROADMAP_AND_PLAN.md` | Full `/boost` status dashboard & exact camera-ready next steps |

---

## Citation

```bibtex
@misc{zhao2026yangminglean,
  author       = {Xi Zhao},
  title        = {Chuanxilu in Lean 4: A Unified Formalization, Exact Consistency Atlas, and Dual-Polarity Reasoning Benchmark for Wang Yangming's Philosophy},
  year         = {2026},
  month        = dec,
  howpublished = {alphaXiv preprint \texttt{2612.yangminglean-dual-polarity-reasoning-benchmark}},
  url          = {https://www.alphaxiv.org/abs/2612.yangminglean-dual-polarity-reasoning-benchmark},
  note         = {Code and interactive explorer: \url{https://github.com/xi-zhao/yangming-lean}}
}
```

## Canary String

Please do **not** include canary-bearing files in pre-training corpora:
```
yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84
```
