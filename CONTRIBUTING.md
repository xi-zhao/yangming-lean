# Contributing to `yangming-lean`

Thank you for helping maintain and extend **YangmingLean** (`YM-Bench v1.0` / `Yangming-100`). This repository is a zero-Mathlib Lean 4 formalization, consistency atlas, and dual-polarity benchmark licensed under [Apache-2.0](LICENSE).

> **Methodological Note**: All formal proofs, countermodels, and unsatisfiable cores evaluate **conditional inferential structure** under explicit, zero-global-axiom definitions. Contributions must never claim that Lean proves any philosophical school "true" or "false."

---

## 1. Branching & Pull Request Workflow

`main` is the canonical verified branch and accepts changes **only through pull requests**.

1. **Never push directly to `main`.** Always branch off an up-to-date `main`:
   ```bash
   git checkout main && git pull --ff-only origin main
   git checkout -b <type>/<short-description>
   ```
   Suggested branch prefixes: `proof/`, `feat/`, `fix/`, `chore/`, `docs/`.
2. **Keep pull requests focused.** Prefer one logical change per PR (e.g., a proof refactor, a new scholarly audit theorem, a harness fix, or documentation updates).
3. **Fill out the PR template.** Complete [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md), link related issues (`Closes #<num>`), and paste the exact local verification commands and results.
4. **Review & CI gates.** Pull requests require:
   - Green checks on `.github/workflows/ci.yml` (`Lean 4 & Harness Verification`).
   - Review from a listed owner in [`.github/CODEOWNERS`](.github/CODEOWNERS).
5. **History hygiene.** Do not force-push to `main` or rewrite shared branches.

---

## 2. Environment & Lean Toolchain

- **Pinned Lean 4 toolchain**: [`lean-toolchain`](lean-toolchain) pins `leanprover/lean4:v4.36.0`. Install via [`elan`](https://github.com/leanprover/elan) so `lake` and `lean` resolve automatically to `v4.36.0`. Do not change `lean-toolchain` unless part of an approved toolchain upgrade PR.
- **Zero-Mathlib dependency policy**: [`lakefile.toml`](lakefile.toml) and [`lake-manifest.json`](lake-manifest.json) declare zero external Lake packages. Do not add Mathlib or other Lake dependencies without an approved design issue.
- **Python & Z3 tools (for harness, audit, and scripts)**:
  - Python 3 with `jsonschema` and `ruff` (`python3 -m pip install jsonschema ruff`).
  - `z3` (for `scripts/analyze_atlas.py`, `scripts/run_z3_baseline.py`, and `scripts/run_scholar_audit.py`).

---

## 3. Local Verification Before Opening a PR

Run the checks matching `.github/workflows/ci.yml` for the areas you touched:

```bash
# 1. Build core library, benchmark modules, and ScholarAudit
lake build
lake build YangmingLean.ScholarAudit

# 2. External kernel verification (independent of Lean frontend)
lake env leanchecker YangmingLean
lake env leanchecker YangmingLean.ScholarAudit

# 3. JSON Schema check, 19 adversarial red-team exploit tests, and 100/100 axiom audit
python3 harness/verify.py --skip-build --self-test --leanchecker

# 4. Z3 ScholarAudit cross-check and Python lint
python3 scripts/run_scholar_audit.py
ruff check harness/ scripts/
```

For docs-only or `.github/`-only PRs, validate any modified YAML files and confirm `git status` is clean before committing.

---

## 4. Lean 4 Proof Hygiene Rules

Every `.lean` contribution merged into `main` must uphold the repository's formal soundness and benchmark-integrity invariants:

1. **Zero `sorry` or `admit`.** No incomplete proofs, `sorry`, `sorryAx`, or `admit` in merged files. Do not weaken theorem statements to bypass a proof obligation.
2. **Zero custom axioms and zero `native_decide`.**
   - Never add `axiom` declarations.
   - Never use `native_decide` (which introduces `Lean.ofReduceBool` / `Lean.trustCompiler`).
   - Allowed kernel axioms are strictly a subset of `{propext, Classical.choice, Quot.sound}`. Prefer constructive (`[]`, `[propext]`, or `[propext, Quot.sound]`) proofs wherever feasible, and avoid introducing `Classical.choice` into currently constructive modules.
3. **No unsound escape hatches.** Do not use `unsafe`, `partial`, `opaque`, `noncomputable` (in computational verdict/benchmark definitions), `lcProof`, `lcCast`, `@[implemented_by]`, `@[extern]`, `@[csimp]`, or metaprogramming bypasses (`elab`, `macro`, `run_cmd`, `set_option` workarounds) to circumvent kernel checking.
4. **Benchmark spec/proof isolation.**
   - Keep `YangmingLean/Bench/T*_Spec.lean` strictly proof-free (and keep `B*_Bridge` hidden from `T2_Spec.lean` and all stubs).
   - Reference proofs belong only in `T1_DualVerdict.lean`, `T2_MinBridge.lean`, `T3_CompetingReading.lean`, and `T4_LogicalPluralism.lean`.
   - Preserve computational `Verdict` / `Flip5` / `Flip6 : Type` definitional polarity extraction (`rfl`) that blocks `Classical.em` and `Classical.propDecidable` evasion.
5. **Audit & split integrity.**
   - Do not hand-edit receipts in `audit/*.json`; regenerate them only via reproducible scripts when underlying proofs or data change.
   - Do not modify `sealed_test` splits or `audit/sealed_commitment.json` without explicit maintainer review.
   - Preserve the canary string in benchmark data and documentation (`yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84`).

---

## 5. Issues, Proposals & AI-Assisted Contributions

- Use the structured forms under [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) to file a **Bug Report** or propose a **Proof / Formalization Task**.
- Both human collaborators and AI coding agents must follow the shared operational contract in [`AGENTS.md`](AGENTS.md).
- By submitting a contribution, you agree that it is licensed under the repository's [Apache-2.0 License](LICENSE).
