# `AGENTS.md` — Shared Engineering & Lean Proof Discipline

This document defines the working contract for **both human collaborators and AI coding agents** operating in `yangming-lean`. Every contributor—human or automated—is held to the same Git, Lean 4 soundness, and verification standards.

---

## 1. Repository Snapshot

- **Project**: `YangmingLean` (`YM-Bench v1.0` / `Yangming-100`), a zero-Mathlib Lean 4 formalization, 4,096-theory consistency atlas, and 100-task dual-polarity benchmark.
- **Toolchain**: `leanprover/lean4:v4.36.0` (pinned in `lean-toolchain`; zero external packages in `lakefile.toml` / `lake-manifest.json`).
- **Key directories**:
  - `YangmingLean/Core/` — 6 core semantic modules (`Certificate`, `Unified`, `MultiValued`, `ModalEpistemic`, `CultivationDynamics`, `TranslationAudit`).
  - `YangmingLean/Bench/` — proof-free specs (`T1_Spec`..`T4_Spec`) physically isolated from reference proofs (`T1_DualVerdict`, `T2_MinBridge`, `T3_CompetingReading`, `T4_LogicalPluralism`).
  - `YangmingLean/ScholarAudit.lean` — standalone 40-theorem scholarly audit module.
  - `harness/verify.py` — security-hardened `.olean`-isolated verifier + 19 red-team exploit tests.
  - `scripts/`, `data/`, `schema/`, `audit/`, `site/`, `paper/`.
- **CI**: `.github/workflows/ci.yml` (`Lean 4 & Harness Verification`) runs on pushes to `main` and all pull requests; `.github/workflows/pages.yml` deploys `site/` from `main`.

---

## 2. Hard Git & Collaboration Rules

1. **No direct pushes to `main`.** Always create a dedicated feature branch (e.g., `proof/...`, `feat/...`, `fix/...`, `chore/...`) and merge exclusively via pull request.
2. **Never bypass gates or security controls.** Do not force-push `main`, bypass branch protection or `CODEOWNERS` review, disable TLS/certificate checks, or circumvent GitHub authentication.
3. **Respect task scope.** Do not modify `.lean` proof files, `.github/workflows/*.yml`, `lean-toolchain`, `lakefile.toml`, or `audit/*.json` unless the task explicitly requires it.
4. **Keep the workspace clean.** Do not leave untracked scratch files, build logs, or unintended diffs in the working tree or commit history.

---

## 3. Hard Lean 4 Proof & Soundness Rules

1. **No silent `sorry` or `admit`.** Never introduce `sorry`, `sorryAx`, or `admit`—not even temporarily in a committed PR—and never silently weaken a theorem statement or definition to make a proof go through.
2. **No custom axioms or `native_decide`.**
   - Never add `axiom` declarations.
   - Never use `native_decide` (disallowed `Lean.ofReduceBool` / `Lean.trustCompiler`).
   - Kernel axiom dependencies (`#print axioms`) must remain strictly within `{propext, Classical.choice, Quot.sound}`. Preserve constructive (`[]` / `[propext]` / `[propext, Quot.sound]`) footprints whenever possible; do not silently introduce `Classical.choice`.
3. **No soundness or harness bypasses.** Never use `unsafe`, `partial`, `opaque`, `lcProof`, `lcCast`, `@[implemented_by]`, `@[extern]`, `@[csimp]`, or metaprogramming escape hatches (`elab`, `macro`, `run_cmd`, `set_option`) to dodge kernel verification.
4. **Preserve zero-Mathlib and spec/proof isolation.**
   - Do not add Mathlib or external Lake packages without explicit maintainer approval.
   - Keep `YangmingLean/Bench/T*_Spec.lean` strictly proof-free and keep `B*_Bridge` hidden from `T2_Spec.lean` and all stubs.
   - Candidate submissions and specs must never import reference proof modules (`T1_DualVerdict`, `T2_MinBridge`, `T3_CompetingReading`, `T4_LogicalPluralism`, bare `YangmingLean`, or `Lean` meta roots).
5. **Preserve benchmark & scientific integrity.**
   - Never fabricate benchmark numbers, verification claims, or hand-edited `audit/*.json` receipts.
   - Never alter `sealed_test` commitments (`audit/sealed_commitment.json`) or strip canary strings (`yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84`).
   - Maintain methodological neutrality: all theorems certify conditional inferential structure under explicit definitions.

---

## 4. Verification & CI Discipline

CI (`.github/workflows/ci.yml`) **must pass** before any PR is merged. Run the relevant local checks before pushing and report exact commands and outcomes honestly (never claim a check passed if it was skipped or blocked):

```bash
# Lean build & external kernel verification (required whenever .lean files change)
lake build && lake build YangmingLean.ScholarAudit
lake env leanchecker YangmingLean && lake env leanchecker YangmingLean.ScholarAudit

# Harness schema, 19 red-team exploit tests, and 100/100 axiom audit
python3 harness/verify.py --skip-build --self-test --leanchecker

# Z3 ScholarAudit cross-check & Python lint (required whenever scripts/ or harness/ change)
python3 scripts/run_scholar_audit.py
ruff check harness/ scripts/
```

If an external check or network step (such as `git push`, `gh pr create`, or CI polling) fails due to authentication or local TLS certificate errors, stop cleanly and report the exact branch, commit SHA, files changed, local check results, and exact error output rather than bypassing verification.
