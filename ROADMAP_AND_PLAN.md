# `/boost` Execution Plan & Status Dashboard — `YangmingLean` (`YM-Bench v1.0`)

> **Goal**: Turn the Stage-1 vertical Wang Yangming formalization into a **top-venue-ready (NeurIPS D&B / ICLR)**, zero-Mathlib Lean 4.36.0 research package with multi-audience impact (AI researchers, Chinese philosophy scholars, enthusiasts, and general public — keeping the academic manuscript strictly sober and separated from outreach).  
> **Updated**: `2026-12-08` · **Branch**: `阳明` · **License**: `Apache-2.0`

---

## 1. Completed & Kernel-Verified Right Now (Stage 1 → v1.0 Local Complete)

| Milestone | Deliverable | Verification Status |
|---|---|---|
| **M1. Hardened Unified Semantic Kernel** | 6 Core modules (`Certificate`, `Unified`, `MultiValued`, `ModalEpistemic`, `CultivationDynamics`, `TranslationAudit`) | **DONE** — 0 warnings, `lake build` + external `leanchecker` PASS, 0 custom axioms |
| **M2. Kernel-Proved 4,096 Atlas Counts** | `consistent_iff_musFree`, `consistent_iff_dropsHitAllMUSes`, `countConsistent_eq = 1989`, `countMCS_eq = 48` (`40×8 + 8×7`), `mcs_card_seven_or_eight`, `mus_all_strictly_minimal` | **DONE** — proved in Lean 4 kernel **without `native_decide`** |
| **M3. Multi-Domain Z3 Cross-Check & Tightness** | `scripts/analyze_atlas.py` → `audit/atlas_4096.json` (unified `MUS-1..6` IDs, 5 carrier sizes `(3,2,2,2)`, `(4,3,3,2)`, `(2,2,2,2)`, `(3,1,2,2)`, `(3,2,1,1)`, 48-MCS taxonomy, Hamming matrix) | **DONE** — exact 4,096/4,096 match + proves `(3,2,2)` strictly tight |
| **M4. `YM-Bench` (`Yangming-100`) Suite** | 100 original tasks across M1–M8 & T1–T4, physically split into proof-free `T*_Spec.lean` vs. reference proof modules; `Verdict`/`Flip5`/`Flip6 : Type` + 18/18 `T2` `ym_*_noncirc` | **DONE** — 100/100 PASS in `verify.py` (97/100 constructive without `Classical.choice`) |
| **M5. Splits, Stubs & Anonymization** | `public_dev` (40), `public_test` (30), `sealed_test` (30, pair-grouped, 50/50 `T1`), SHA-256 commitment, 100 proof-free stubs + 100 wrapper-anonymized stubs (`B*_Bridge` hidden!) | **DONE** — 100% JSON Schema Draft 2020-12 + 200/200 stub typechecks |
| **M6. Security-Hardened Verifier** | `harness/verify.py` (`.olean`-isolated `Checker.lean`, `rfl` polarity tags, kernel `Expr.getUsedConstants` anti-leak, char-literal, atomic guillemet, 0-hash raw-string & interpolated-string lexer) + `leanchecker` + 19 red-team cheats | **DONE** — 19/19 red-team cheats caught + positive control PASS |
| **M7. Real Local Empirical Baselines** | Baseline #1: 8 Lean 4.36.0 stock tactics on `T1_Spec` (`0/48` bare/1-unfold, `18/48` deep+`grind`: 75% TPR / 0% TNR); Baseline #2: Native Z3 4.15.4 on `T1` (`46/48` in 309.5 ms, 0% over-claim) | **DONE** — zero fabricated numbers |
| **M8. Premise-Necessity & Non-Circularity** | 20/20 MUS single-switch drops, 18/18 `T2` base non-vacuity, bridge necessity & `ym_*_noncirc` (`H := Target` rejected), 36/36 `T3` reading consistency, 24/24 `T1` minimal pairs | **DONE** — `audit/premise_ablation.json` |
| **M9. Publication Figures + LaTeX PDF** | 4 vector PDF/PNG figures (`paper/figures/`) + full NeurIPS-style `paper/main.tex` compiled to `paper/main.pdf` with Appendices A–D | **DONE** — compiled via `xelatex` + `bibtex` |
| **M10. Compliance & Multi-Audience Kit** | `LICENSE` (`Apache-2.0`), `DATASHEET.md`, `croissant.json`, `PROVENANCE.csv`, `site/index.html` (interactive 4,096 atlas + T4 flipper + 100-task browser), `outreach/` | **DONE** — strictly separated from manuscript |

---

## 2. Exact Next Steps Requiring User / External Resources (No Fabrication Done!)

| Priority | Step | What Is Needed | Concrete Command / Action | Est. Effort |
|---|---|---|---|---|
| **P1 (Critical for NeurIPS/ICLR)** | **Run Frontier LLM & Neural Prover Baselines** | API keys (e.g., OpenAI, Anthropic, Gemini, DeepSeek, Qwen) or GPU host for open neural provers (DeepSeek-Prover / Goedel-Prover / Kimina-Prover) | `OPENAI_API_KEY=... python3 scripts/eval_llm_runner.py --model <m> --split public_test --mode bilingual --max-turns 4` (plus `--anonymized` & `--mode zh/en/formal` ablations!) | 1–2 days |
| **P2 (Optional ATP Expansion)** | **Install Additional Classical ATPs & Inductive Provers** | Optional `brew install cvc5` / Vampire / Leo-III + TPTP exporter | Benchmark `cvc5` / Vampire / inductive provers alongside `Z3 4.15.4` (and on `INDUCTION_REC` tasks 37, 38!) | 0.5 day |
| **P3 (Critical for 中哲圈 & D&B)** | **Blind Domain-Expert Fidelity Review** | 2 Song–Ming Neo-Confucianism specialists + 1 formal logician | Send `outreach/EXPERT_REVIEW_RUBRIC.md` + 20-item stratified overlap sample (covering M1–M8 & T1–T4); compute Krippendorff's $\alpha \ge 0.70$, promote ties to `T3`, update `expert_review` fields | 1–2 weeks async |
| **P4 (v1.1 Deepening)** | **Deep AST Anonymization & Harder Positive `T1` Items** | Engineering pass (`T*_Spec` split + `Verdict : Type` + `B*_Bridge` hiding are now DONE!) | Full structural AST renaming of `Core.*`, private `T2` `Sec` holdout scoring, and harder multi-step inductive/modal positive `T1` items beyond `deep_unfold; grind` | 1 day |
| **P5 (Archival & Launch)** | **Refresh `gh` Auth, Push Public Repo & Mint Zenodo DOI** | Re-authenticate `gh auth login`; seal `sealed_test.jsonl` reference proofs before push | Push `public_dev` + `public_test` + `audit/sealed_commitment.json`; deploy `site/index.html` to GitHub Pages; check NeurIPS 2027 D&B anonymity CFP before viral push | 0.5 day |
| **P6 (Optional Scale-Up)** | **External Validity Cross-Check & V2** | Optional adapter referencing Nakamura Spinoza (`2605.02331`, MIT) & Benzmüller Gödel (`2609.26806`) | Add ~30 comparative cross-check tasks (already audited in `../phileval/audit/repo_quant_audit.json`) if targeting full multi-tradition expansion | 2–3 days |
