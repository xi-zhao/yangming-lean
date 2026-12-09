# Datasheet for Datasets: `YangmingLean` (`YM-Bench v1.0` / `Yangming-100`)

> Structured following Gebru et al. (2021), *"Datasheets for Datasets"*, Communications of the ACM 64(12): 86–92.  
> **Version**: `1.0.0` · **Date**: `2026-12-09` · **License**: `Apache-2.0` · **Repo**: `https://github.com/xi-zhao/yangming-lean`  
> **Canary String**: `yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84`

---

## 1. Motivation

- **For what purpose was the dataset created?**  
  To provide (1) the first machine-checked, zero-Mathlib Lean 4 (`v4.36.0`) unified semantic formalization and exact 4,096-theory consistency atlas of Wang Yangming's philosophy (*Chuanxilu* 《传习录》 and *Daxuewen* 《大学问》), and (2) `YM-Bench` (`Yangming-100`), a 100-task formal reasoning benchmark evaluating **four orthogonal capabilities** underrepresented in pure-math Lean benchmarks: hidden-polarity proof/refutation discrimination (`T1`), 4-gate non-trivial hidden-premise bridge discovery (`T2`), 6-clause competing-reading separation (`T3`), and cross-logic validity flip matrices across non-classical and modal logics (`T4`).
- **Who created the dataset and on whose behalf?**  
  **Xi Zhao** (Independent Researcher, `zx4612@mail.ustc.edu.cn`, `https://github.com/xi-zhao/yangming-lean`), authored with AI coding assistance and mechanically verified end-to-end by Lean 4.36.0's kernel, external `leanchecker`, and native Z3 4.15.4.
- **Non-Dogmatism & Scope Notice**  
  Every formal task evaluates *conditional inferential structure* relative to explicitly tagged, zero-global-axiom semantic definitions. The dataset **never** claims to prove or refute historical doctrines as absolute truth, nor to exhaust the embodied, phenomenological, or literary dimensions of Wang Yangming's thought.

## 2. Composition

- **What do the instances represent?**  
  Each instance in `data/ym_bench_100.jsonl` is a JSON object conforming strictly to Draft 2020-12 JSON Schema `schema/ym_task.schema.json`. It pairs bilingual (`zh` + `en`) problem descriptions, verified Classical Chinese (`lzh`) primary witness locators, 5-tier premise provenance tags (`PRIMARY`, `COMMENTARIAL`, `SCHOLARLY_RECON`, `AUX_LOGICAL`, `MODEL_DESIGN`), a Lean 4.36.0 standalone candidate `sorry`-stub (`data/stubs/`), a symbol-anonymized variant (`data/anonymized_stubs/`), an immutable `_root_`-qualified checker snippet, and a kernel-checked reference proof/countermodel in `YangmingLean/Bench/*.lean`.
- **How many instances are there?**  
  **100 tasks** total spanning **8 canonical philosophical modules (`M1`–`M8`)** and **4 tracks**:
  - `T1_DUAL_VERDICT`: **48 tasks** (**24 `PROVABLE` / 24 `REFUTABLE`**, exact 50/50 balance, arranged into **24 minimal-contrast pairs** where flipping one philosophical assumption flips validity).
  - `T2_MIN_BRIDGE`: **18 tasks** (each carrying a bridge-necessity refutation, a non-circularity proof `ym_*_noncirc` strictly rejecting `H := Target`, and a 4-gate `BridgeCert`; reference `B*_Bridge` omitted from `T2_Spec.lean` & all stubs).
  - `T3_COMPETING_READING`: **18 tasks** (each carrying a 6-clause `ReadingSplitCert` with consistency of both readings, diagnostic divergence, and shared consensus core).
  - `T4_LOGICAL_PLURALISM`: **16 tasks** (**88 certified individual logic cells**: 8 × 5 propositional logics `[Classical2, K3, LP, FDE4, Priest5]` + 8 × 6 Kripke modal logics `[K, D, T, B, S4, S5]`).
- **Module breakdown (`M1`–`M8`):**  
  `M1` *Xin ji Li* (11), `M2` *Flowers in the Valley* (11), `M3` *Unity of Knowledge & Action* (16), `M4` *Gewu & Investigation of Bamboo* (12), `M5` *Extension of Liangzhi* (19), `M6` *Tianquan Four Sentences* (13), `M7` *Pure Gold Analogy* (10), `M8` *One Body & Graded Care* (8).
- **Recommended data splits:**  
  Stratified and **minimal-pair co-located** (zero cross-split leakage of `T1` sibling pairs), with exact 50/50 `T1` polarity balance inside *every* split:
  - `public_dev`: **40 tasks** (`T1`: 20 [10+/10-], `T2`: 7, `T3`: 7, `T4`: 6)
  - `public_test`: **30 tasks** (`T1`: 14 [7+/7-], `T2`: 6, `T3`: 5, `T4`: 5)
  - `sealed_test`: **30 tasks** (`T1`: 14 [7+/7-], `T2`: 5, `T3`: 6, `T4`: 5) — accompanied by SHA-256 commitments in `audit/sealed_commitment.json`.
- **Personal data / sensitive content:**  
  None. All source material consists of 16th-century Ming Dynasty philosophical dialogues and logic/type-theory code.

## 3. Collection & Authoring Process

- **Primary text collection:**  
  17 canonical passages from *Chuanxilu* (《传习录》, Vols. I–III, 1518–1528) and *Daxuewen* (《大学问》) retrieved and section-indexed against Chinese Wikisource (`sources/chuanxilu_concordance.json`), aligned with Wing-tsit Chan's (1963) standard numbering (`§1, §3, §5, §32–33, §89, §99, §101, §133, §142, §226, §227, §275, §276, §313, §315, §318, §321`).
- **Formalization & AI-assistance disclosure:**  
  All Lean 4 core theories (`YangmingLean/Core/*.lean`, 6 modules) and benchmark modules (`YangmingLean/Bench/*.lean`, 4 proof-free spec modules + 4 reference-proof modules) were originally authored with AI-assisted coding and formally verified end-to-end by both `leanprover/lean4:v4.36.0` and the external `leanchecker` kernel verifier. No upstream third-party Lean code was copied into `yangming-lean/`.
- **Human expert validation status (honest disclosure):**  
  `expert_review.status` is currently **`pending`** (`reviewers_count = 0`) for all 100 tasks. The blind 3-axis domain-expert validation rubric (Textual Anchor Accuracy, Conditional Encoding Faithfulness, Philosophical Non-Triviality; target mean ≥ 4.0/5 and Krippendorff's $\alpha \ge 0.70$) is packaged in `outreach/EXPERT_REVIEW_RUBRIC.md` and scheduled prior to camera-ready release.

## 4. Preprocessing, Verification & Quality Control

- **Kernel soundness & axiom whitelist:**  
  100/100 tasks pass `lake build`, external `lake env leanchecker YangmingLean`, and `harness/verify.py`. Every declaration uses only standard Lean foundations `⊆ {propext, Classical.choice, Quot.sound}` (`46` use `[]`, `26` use `[propext]`, `25` use `[propext, Quot.sound]`, `3` use `[Classical.choice, propext, Quot.sound]`). Zero `sorry`, zero `admit`, zero `native_decide`, zero custom axioms. `Verdict`, `Flip5`, and `Flip6` live in `Type` with definitional `rfl` tag checks blocking `Classical.em` and `Classical.propDecidable`.
- **Anti-cheat red-teaming:**  
  `harness/verify.py --self-test` verifies rejection of 19 exploit vectors (including `sorry`/`sorryAx`, `admit`, custom `axiom`, `native_decide` / `._native.native_decide.`, signature tampering, `unsafe`/`lcProof`, `macro`/`elab`, namespace `Verdict` shadowing, char-literal quote blinding, semicolon macros, `s!"..."` and `dbg_trace "..."` interpolated-string `{...}` smuggling, guillemet `«...»` brace/quote blinding, 0-hash `r"..."` raw-string blinding, `Classical.em`, `Classical.propDecidable`, empty submission, and forbidden reference-module import + kernel `Expr.getUsedConstants` constant-leak check), plus a positive valid-submission control and `T2` `FAIL_CIRCULAR_BRIDGE`.
- **Independent cross-check:**  
  The 12-switch 4,096-theory atlas in `Unified.lean` is proved both inside Lean 4 (`countConsistent_eq : countConsistent = 1989`, `countMCS_eq : countMCS = 48`) and independently cross-checked via native `Z3 4.15.4` incremental SMT across 5 carrier sizes (`(3,2,2,2)`, `(4,3,3,2)`, `(2,2,2,2)`, `(3,1,2,2)`, `(3,2,1,1)`), establishing exact agreement and strict minimality of `(3,2,2)`.
- **Premise ablation & stub checks:**  
  All 20 single-switch deletions across the 6 MUSes restore consistency; all 18 `T2` bases are non-vacuous, require a bridge, and strictly reject circular `H := Target` (`ym_*_noncirc`); all 36 `T3` reading predicates are consistent; all 100 proof-free candidate stubs and 100 wrapper-anonymized stubs (`B*_Bridge` hidden) typecheck cleanly.

## 5. Uses

- **Intended uses:**  
  Evaluating formal theorem provers, SMT/ATP solvers, and LLMs on dual-polarity reasoning, sycophancy / over-claim resistance, hidden-premise discovery, competing-interpretation fidelity, classical Chinese autoformalization, and non-classical/modal logic pluralism; computational philosophy research and pedagogy.
- **Out-of-scope / prohibited uses:**  
  Training models on the `sealed_test` split or canary-bearing files (`yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84`); claiming that Lean 4 "proves" or "disproves" the truth of Confucian, Neo-Confucian, Mohist, Daoist, or Buddhist traditions.

## 6. Distribution & Maintenance

- **Licensing:**  
  Code, metadata, proofs, figures, and scripts: **Apache-2.0** (`LICENSE`). Primary Classical Chinese texts (1518–1528): **Public Domain**.
- **Metadata:**  
  MLCommons Croissant 1.0 JSON-LD provided in `croissant.json`; per-task provenance in `PROVENANCE.csv`.
- **Versioning & Updates:**  
  Semantic versioning (`1.0.0`). Future versions (`1.1+`) will incorporate domain-expert review scores, adjudication logs (promoting contested items to `T3`), commercial/open LLM leaderboard evaluations, and cross-tradition companion modules.
- **Recommended sealing practice before public push:**  
  Publish `public_dev.jsonl`, `public_test.jsonl`, and `audit/sealed_commitment.json` publicly while keeping `sealed_test.jsonl` reference proofs gated or held out for leaderboard grading.
