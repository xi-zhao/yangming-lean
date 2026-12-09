# Working Paper Outline — *YangmingLean* (NeurIPS D&B / ICLR Track)

> **Working Title (Academic)**: *Chuanxilu in Lean 4: A Unified Formalization, Consistency Atlas, and Dual-Polarity Reasoning Benchmark for Wang Yangming's Philosophy*  
> **Subtitle / Benchmark Name**: `YangmingLean` (`YM-Bench` / `ZhiXing-100`)  
> **Tone Policy**: Strictly scholarly, sober, and conditional. Every claim evaluates entailment, countermodels, and minimal unsatisfiable cores *relative to explicit, provenance-tagged axiom bundles* — never adjudicating doctrinal truth. Public outreach / visualization artifacts remain strictly separate from the manuscript.

---

## Section Structure (9-Page NeurIPS Datasets & Benchmarks Main Text + Appendix)

1. **Introduction (1.0 page)**
   - Gap in current formal-reasoning benchmarks: mathematical & software corpora (`miniF2F`, `ProofNet#`, `AutoformBench`, `ITPEval`) evaluate single-polarity theorem proving in classical foundations with unambiguous statements.
   - Real-world normative, legal, alignment, and philosophical reasoning requires four orthogonal capabilities:
     1. *Hidden-polarity discrimination* (proof vs. finite countermodel; exposing sycophantic proof forcing);
     2. *Non-trivial hidden-premise discovery* (sufficiency + consistency + anti-circularity);
     3. *Competing-reading separation* (faithful conditional encoding of rival interpretations);
     4. *Logical pluralism* (validity flips across classical, modal `K/T/B/S4/S5`, and paraconsistent `FDE-4` / `Priest-5`).
   - Why **Wang Yangming's *Chuanxilu* (《传习录》) & *Daxuewen* (《大学问》)**:
     - First machine-checked Lean 4 formalization of Neo-Confucian philosophy (zero prior art → genuine zero contamination);
     - Rich 500-year archive of well-defined internal tensions (Tianquan Four Sentences debate, Zhu Xi vs. Wang Yangming, Donglin critique) and contemporary analytic reconstructions (*The Philosophical Review* 2022, *JPR* 2017, *Dao* 2009);
     - Public-domain primary witnesses (1518–1528), enabling clean `Apache-2.0` licensing without third-party redistribution conflicts.
   - Summary of contributions (3 bullet points + Table 1 positioning vs. Spinoza `arXiv:2605.02331`, Gödel `arXiv:2609.26806`, `takuya50`, math benchmarks).

2. **Related Work (0.75 page)**
   - *Computational Metaphysics & Philosophy in Proof Assistants*: Zalta & Fitelson (*JPL* 2007), Oppenheimer & Zalta (*AJP* 2011), Benzmüller & Woltzenlogel Paleo (ECAI 2014, IJCAI 2016), Kirchner, Benzmüller & Zalta (*RSL* 2019), LogiKEy (*AIJ* 2020), Benzmüller & Scott (*Monatshefte* 2025), Benzmüller (`arXiv:2609.26806`, `2609.36279`), Nakamura (`arXiv:2605.02331`).
   - *Comparative Asian Logic Formalizations*: Priest (*Comp. Phil.* 2010), Chapman (*Comp. Phil.* 2026), Ariake/Tamashiro (`takuya50`, 2026), Formal Abhidhamma (2026), Piepereit (`karma-formal`, 2026 — translation-decision auditing).
   - *Analytic Scholarship on Wang Yangming*: Lederman (*Phil. Review* 2022), Huang (*JCP* 2006; *JPR* 2017), Yang (*Dao* 2009), Tien (*IJPR* 2004), Zheng (*Asian Phil.* 2021).
   - *Formal Theorem-Proving Benchmarks*: `miniF2F`, `PutnamBench`, `ProofNet#`, `FormalMATH`, `AutoformBench`, `ITPEval`.

3. **Philological Methodology & Provenance Discipline (0.75 page)**
   - Primary witness policy: Wikisource / Wing-tsit Chan standard section concordance (`§3, §5, §32, §89, §99, §101, §133, §142, §226, §275, §276, §313, §315, §318, §321` + *Daxuewen*).
   - Five-tier premise provenance tagging: `PRIMARY`, `COMMENTARIAL`, `SCHOLARLY_RECON`, `AUX_LOGICAL`, `MODEL_DESIGN`.
   - Conditional reconstruction ethos & audit of translation decisions (explicitly avoiding global `axiom`s and doctrinal dogmatism).

4. **Unified Semantic Kernel & Exact 4,096-Theory Consistency Atlas (1.75 pages)**
   - Single shared `YMModel` structure (`YangmingLean/Core/Unified.lean`, pinned `leanprover/lean4:v4.36.0`, zero Mathlib, zero custom axioms).
   - Neutral `CoreBackground` (10 sanity constraints) + 12 canonical philosophical switches (`A0`–`A11`) spanning M1–M8.
   - **Main Formal Theorem (`consistent_iff_musFree`)**: Constructive, unbounded-domain classification (`∀ c : Config, Consistent c ↔ musFree c = true`), depending only on `[propext, Quot.sound]` (not even `Classical.choice`!).
     - Exact enumeration of all **6 Minimal Unsatisfiable Cores (MUSes)**, proved strictly minimal (`mus_all_strictly_minimal`, `[]` axioms!), highlighting:
       - `MUS-1` (size 3): Tianquan flat-reading paradox `{A0, A1, A2}`
       - `MUS-2` (**size 5, cross-module M3 × M5 × M6**): Donglin / Qian Dehong critique of radical *Siwu* `{A0, A2, A3, A4, A7}`
       - `MUS-3` (size 3): Unity of knowledge & action trilemma `{A4, A5, A6}`
       - `MUS-4` (**size 3, cross-module M2 × M4 × M5**): Bamboo *gewu* × valley flower × *liangzhi* trilemma `{A7, A8, A9}`
       - `MUS-5` (**size 4, cross-module M2 × M3 × M4**): Knowledge monism × bamboo *gewu* × valley flower `{A5, A6, A8, A9}`
       - `MUS-6` (size 2): *One Body* differential love vs. Mohist impartiality `{A10, A11}`
     - Complete cross-verification against independent `Z3 4.15.4` SMT enumeration (`1,989` SAT / `2,107` UNSAT) and Maximal Consistent Subsets (MCSes).
   - Mapping historical & contemporary scholarly profiles (Yangming/Qian Dehong, Wang Ji *Siwu*, Zhu Xi sequential, Donglin/Liu Zongzhou, Socratic intellectualism, Berkeleyan strawman, Mohist impartiality) + non-historical consistent hybrid basins.
   - Modal-epistemic extension for *liangzhi* (`K/T/B/S4/S5` under `siYu` obscuration) & `knowing-that / how / to` 3-way split (Lederman 2022 vs. Huang 2017).

5. **Benchmark Construction (`YM-Bench` / `Yangming-100`) & Security Harness (1.5 pages)**
   - Four task tracks (`T1_DUAL_VERDICT`, `T2_MIN_BRIDGE`, `T3_COMPETING_READING`, `T4_LOGICAL_PLURALISM`) across M1–M8 (~112 tasks, balanced 50/50 polarity on `T1`, split into `public_dev` / `sealed_test`).
   - Automated anti-triviality pipeline: stock-tactic kill switch (`simp/tauto/decide/aesop/omega/grind`) + **premise-necessity ablation** (ensuring no vacuous or redundant premises).
   - Security-hardened verifier (`verify.py` + external `leanchecker`): syntactic scan, immutable signature checker, strict `#print axioms` whitelist (explicitly blocking `sorryAx`, `Lean.ofReduceBool`, `Lean.trustCompiler`, and Lean 4.36's `._native.native_decide.` helper axioms).
   - Domain-expert validation protocol (3-axis rubric, IAA via Krippendorff's $\alpha$, adjudication log — *clearly stating current status at preprint vs. camera-ready*).

6. **Experimental Evaluation (2.25 pages)**
   - Baselines: (1) Lean stock tactics; (2) Classical SMT/ATP (`Z3`, `cvc5`, `Vampire`, `Leo-III`); (3) Dedicated neural provers; (4) Frontier LLMs (single-shot vs. multi-turn compiler feedback).
   - External-validity cross-check subset: Benzmüller's Gödel/Scott benchmark (`2609.26806`) & Nakamura's Spinoza `Ethica` I (`2605.02331`).
   - Primary table: Certified `Pass@1`/`Pass@8`, `TPR`, `TNR`, Macro-F1, **Over-Claim Rate** (on refutable claims), `T2` 4-gate pass rate, `T3` full-tuple accuracy, `T4` exact flip-vector accuracy — all with 95% clustered bootstrap CIs & McNemar tests.
   - Efficiency table: Wall-clock latency, tokens, USD cost, estimated energy (Wh/solved task) — LLM vs. classical solvers.
   - Controlled ablations: (a) Mode F (formal) vs. Mode N (autoformalization); (b) Classical Chinese (`lzh`) vs. English vs. bilingual; (c) Original identifiers vs. anonymized symbols (`P1, P2, R1`).
   - 100-item manual error taxonomy.

7. **Limitations, Philosophical Caveats & Ethics (0.5 page)**
   - Formalization captures conditional inferential structure, *not* embodied self-cultivation, phenomenology, or literary nuance.
   - Sensitivity to translation decisions (`MODEL_DESIGN` assumptions).
   - Disclosure of AI-assisted proof/coding workflow and human verification boundaries.

8. **Conclusion & Availability (0.5 page)**
   - Persistent artifacts: GitHub (`Apache-2.0`), Zenodo DOI, Software Heritage snapshot, Croissant JSON-LD, SHA-256 commitment for sealed split.

## Appendices
- **A**: Datasheet for Datasets (Gebru et al. 2021)
- **B**: Full *Chuanxilu* & *Daxuewen* Primary Witness Concordance
- **C**: Complete Table of All Maximal Consistent Subsets (MCSes) & Historical/Hybrid Classification
- **D**: Exact Proof Terms & Adversarial Harness Red-Team Tests
- **E**: Prompt Templates, Model Versions, Cost/Energy Methodology, Error Examples
