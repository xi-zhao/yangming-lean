# Machine-Checked Audit of Contemporary Wang Yangming Scholarship (2022–2026)

> **Module**: [`YangmingLean/ScholarAudit.lean`](YangmingLean/ScholarAudit.lean) (40 Lean 4.36.0 theorems, 0 Mathlib, 0 `sorry`, 0 custom `axiom`, `lake env leanchecker` PASS; **33/40 `[]` zero-axiom**, **38/40 constructive**, 2 using `Classical.choice`)  
> **Z3 Cross-Check**: [`scripts/run_scholar_audit.py`](scripts/run_scholar_audit.py) → [`audit/scholar_audit.json`](audit/scholar_audit.json) (`1.105s`, native Z3 4.15.4)  
> **Methodological Rule (Steelman-First, Zero Global Axioms)**: Every result audits *conditional entailment* relative to explicit, verbatim-cited premises from retrieved diamond open-access / CC-BY full-text papers. Every tension theorem (UNSAT / gap / overgeneration / *tu quoque*) is paired with its **minimal charitable repair (`SAT` witness)** and the exact conceptual cost of adopting that repair. We never attribute crude self-contradictions to living scholars; we map the exact unstated distinctions required for each prose argument to close.

---

## 1. Audited Open-Access Primary Corpus (~53,610 Words Full Text)

| Key | Author(s) | Year | Venue | DOI / URL |
|---|---|---|---|---|
| `ivanhoe2022` | Philip J. Ivanhoe | 2022 | *J. Confucian Philosophy & Culture* (JCPC) 38: 43–65 | `https://doi.org/10.22916/jcpc.2022..38.43` |
| `tiwald2023` | Justin Tiwald | 2023 | *JCPC* 39: 65–90 | `https://doi.org/10.22916/jcpc.2023..39.65` |
| `lee2023` | Ming-huei Lee (李明辉) | 2023 | *JCPC* 39: 91–128 | `https://doi.org/10.22916/jcpc.2023..39.91` |
| `zheng2024` | Zemian Zheng (郑泽绵) | 2024 | *Asian Journal of Philosophy* 3:62, pp. 1–8 (CC BY 4.0) | `https://doi.org/10.1007/s44204-024-00194-3` |
| `vannorden2024` | Bryan W. Van Norden | 2024 | *Stanford Encyclopedia of Philosophy* (rev. Sep 17, 2024) | `https://plato.stanford.edu/entries/wang-yangming/` |
| `ennen2026` | Timo Ennen | 2026 | *JCPC* 46: 115–136 | `https://doi.org/10.22916/jcpc.2026..46.115` |

*(Secondary arguments by Harvey Lederman 2022, Yong Huang 2017/2020/2022, Chen Lai 1991/2006, and JeeLoo Liu 2024 are audited strictly via verbatim quotations reproduced inside these six open-access papers; see OpenAlex terms at `../.licenses/literature_search_openalex_LICENSE.txt`.)*

---

## 2. Seven Flagship Formal Results (S1–S7)

### S1. Re-Emergence of Chen Lai's Evil/Good Asymmetry & Same-Issue Filial-Child Collision
- **Sources**: Lee (2023, *JCPC* 39, `L191`, `L199–200`); Tiwald (2023, *JCPC* 39, `L176`).
- **Verbatim Tension**: Lee calls Chen Lai's restriction of *"when an intention arises it is already action"* to *eliminating evil* `"superfluous"` (`L200`). Yet:
  - At `L191` (**evil**): `"Our volition might choose an evil maxim but not put it into action. Even under such circumstances, we are still considered to commit a moral vice"` → `∃ i, Evil i ∧ TrueAct₁ i ∧ ¬Act₂ i`.
  - At `L200` (**good**): an unexecuted good intention `"could not arise purely from original knowing, but must be obstructed by selfish desires. As such, it is not true 'acting'"` → `∀ i, Good i → ¬Act₂ i → Selfish i ∧ ¬TrueAct₁ i`.
- **Lean 4 + Z3 Theorems**:
  - `lee_entails_chenlai_asymmetry` (+ constructive `[]` variant): Lee's own `L191 + L200` **deductively entail Chen Lai's structural asymmetry** and refute unexecuted-intention symmetry.
  - `lee_L200_conflicts_tiwald_child`: Back-to-back in *JCPC* Vol. 39, Tiwald's diligent filial child (`L176`, accidentally warming the parents' bed wrongly with zero selfish obstruction) makes Lee's literal `L200` **UNSAT**.
- **Minimal Steelman Repair (`lee_attempt_repair_sat`)**: Replace `act2Success` with `act2Attempt` in `L200` — restores **SAT** and symmetry w.r.t. external completion, *at the philosophical cost* of aligning Wang's execution condition with Kantian striving (Lee `L176`) / Lederman's thin internal virtue (Tiwald `L176`).

### S2. Lee's Note-15 Phenomenal-Volition *Tu Quoque* & Hidden Premises in Zhu Xi's Refutation
- **Sources**: Lee (2023, *JCPC* 39, `L191`, `L197`, `L207`, Note 15 `L230`).
- **Verbatim Tension**: Lee disqualifies both Kant's moral feelings (`L197`, sensible level → freedom `"in vain"`) and Zhu Xi's heart-mind (`L207`, `qi` realm → `"pure chance"`, `¬OIC`) because they belong to the empirical/sensible/`qi` domain. Yet in **Note 15 (`L230`)**, Lee rejects Kant's intelligible deed, writing: `"either the choice of volition or the propensity to evil pertains to the phenomenal world, but not to the intelligible world."`
- **Lean 4 + Z3 Theorems**:
  - `note15_phenomenal_volition_unsat`: `{OIC, ImpNeedsFree, EmpUnfree, Note15_PhenomChoice}` is a **strictly minimal 4-premise MUS** (Z3: `15 SAT / 1 UNSAT`, `4 MCSes`).
  - `weakening_emp_unfree_rescues_kant_and_zhuxi`: Uniformly relaxing `EmpUnfree` to rescue Wang's phenomenal `Willkür` produces explicit finite models rescuing **both Kant and Zhu Xi**.
  - `lee_zhuxi_valid_with_bridges` & `lee_zhuxi_bridges_both_necessary`: Lee's refutation of Zhu Xi (`L207`: `xin ∈ qi ∧ ¬Maker(xin,li) ⊢ ¬OIC`) requires **two unstated bridge premises**: `HZ1` (*fixed-endowment determinism*, denying *qi* purification) and `HZ2` (*constructivist sourcehood*, conflating moral realism with moral luck). Z3 2×2 grid: **only `(HZ1=1, HZ2=1)` is UNSAT**; the other 3 corners are SAT.

### S3. Modal Equivocation (`◇Act` vs. `Act`) & The Joint *JCPC* Vol. 39 Syllogism
- **Sources**: Lee (2023, `L133, L136, L153, L161, L176, L179, L207`); Tiwald (2023, `L180`).
- **Lean 4 Theorems**:
  - `oic_does_not_entail_actuality_or_intention`: Minimal 2-world model simultaneously satisfies Mencian/Kantian `OIC` (`Aware(Ought φ) → ◇Act φ`), King Xuan's *refusal* (`buwei`, `L136`), and `Bel(Can φ)`, while falsifying **both** Wang's Point 2 (`TrueKnow φ → Act φ`, `L153`) and `Intends φ` (`L179` leap from belief-in-ability to intention/motivation).
  - `jcpc39_joint_syllogism`: Pairing Lee (`L207`: `OIC → SEN`) with Tiwald (`L180`: `¬SEN`) from the same journal issue yields `¬OIC`.

### S4. Tiwald (2023): Autonomy–Enculturation–Nativism Trilemma, Vacuous Non-Separability & 16-Cell `Req(3)`
- **Sources**: Tiwald (2023, *JCPC* 39, `L148, L157, L160, L165, L170, L172–175, L179–180`).
- **Lean 4 + Z3 Theorems**:
  - `autonomy_enculturation_nativism_trilemma`: Tiwald's revisionary salvage (`L179`: cultural enculturation + anti-scholasticism without `SEN`) collides with his own `WMA-1` (`L170`: counter-cultural dissent against external authority) on any world with a corrupt background culture. Z3 confirms `{Exhaustive, CorruptCulture, WMA1, NoSEN, AntiSchol}` is a **strictly minimal 5-premise MUS** (`31 SAT / 1 UNSAT`, `5 MCSes`).
  - `vacuous_nonseparability` & `learned_skill_separates_wma_from_sen`: The diplomat-with-dictator counterexample (`L174`) proves `¬WMA-2` *even if `SEN` holds*, supporting `WMA-2 → SEN` **only vacuously** (`¬P ⊢ P → Q`), while Tiwald's learned bicycle-balance analogy (`L165`) yields a concrete `WMA ∧ ¬SEN` model.
  - `req3_all_16_assignments_realizable`: Exact **16/16 (`2^4`) Boolean independence** of Tiwald's four `Req(3)` disambiguations (`3a` moral credit, `3b` improvisation, `3c` difficulty, `3d` explanatory dominance, `L160`); `(3a ∧ 3b ∧ ¬3c ∧ ¬3d)` is compatible with Chen Lai's weaker reading (`WR`).
  - `sec3_sec4_cycle_unsat` & `sec3_sec4_split_repair_sat`: Strict-order cycle between *Chuanxilu* §3 (`L148`: `Licheng < Inquiry`) and §4 (`L157`: `Inquiry < Licheng`) resolved by splitting `Inquiry_int < Licheng < Inquiry_ext`.
  - `va_base_does_not_entail_trace`: Formal induction gap showing initial Virtuous Ambivalence (`P 0`) does not entail trace-wide spontaneity `∀ i : Fin (k+1), P i` (`L172–173`).

### S5. Ivanhoe (2022) ↔ Lederman (2022) ↔ SEP (2024): Hidden Inclusion, *Tu Quoque* & 3-Way Isomorphism
- **Sources**: Ivanhoe (2022, *JCPC* 38, `L127–136, L143, L149–162`); Van Norden (2024, *SEP*, `L214–217, L381–383, L493–513`).
- **Lean 4 + Z3 Theorems**:
  - `srm_entails_pm_minimal`: Under Ivanhoe's *own verbatim definition* of the Perceptual Model (`L129`: perception is a component of *"at least some"* GK episodes), his Spontaneous Response Model (`L143, L158`) **formally entails `PM`**.
  - `ivanhoe_monitoring_rule_hits_srm` & `ivanhoe_inout_rule_hits_srm` + `charitable_split_rescues_both_srm_and_im`: Both elimination rules Ivanhoe aims at Lederman (`NoMonitoring` `L131–135`, `AntiInOut` `L149, L152`) boomerang onto `SRM` (`L136, L156–157`); the minimal steelman splits (*cultivation method vs. constitutive state*; *relational vs. ontological inside/outside*) rescue **both** `SRM` and `IM` symmetrically.
  - `sec278_forces_liangzhi_neq_gk`: Under **both** Lederman's and Ivanhoe's translations of *Chuanxilu* §278 (`L160–162`), non-vacuity + Unity forces `LiangzhiKnows ≠ GK`.
  - `sep_global_triad_unsat` & `obstacle_schema_isomorphism`: Resolves the SEP global triad and proves a structure-preserving **3-way isomorphism** `Manifest ↔ Latent ∧ ¬Obstacle` linking **Lederman (`DC*`), Ivanhoe (`impure qi ∨ si`), and Zhu Xi (`¬cheng`)**.

### S6. Ennen (Aug 2026): Cosmic-Principle Overgeneration Lemma & Pan-Bonism Dilemma
- **Sources**: Ennen (2026, *JCPC* 46, `L129, L133–136, L141, L147–160`).
- **Lean 4 + Z3 Theorems**:
  - `modal_leap_countermodel`: `◇Connected ⊬ ActualShapesCosmos` (`L155`).
  - `argE2_overgenerates_to_all_efficacious_powers` & `argE2_contradicts_bounded_sense_power` (Z3 5-node occurrence chain): Modeling `E-NoIsolation` (`L155`) as a connected graph over cosmic occurrences, Ennen's `Arg E-2` schema promotes **every** causally efficacious power — *eyesight, nourishment, a falling rock, AND Yong Huang's `besire`* (`L134`) — to cosmic `tianli`, collapsing Ennen's own contrast (`L136, L159`). Repair (`argE2_repair_with_constitutive_governance`): add an unstated `constitutivelyGovernsAll` relation strictly stronger than causal connectedness.
  - `panbonism_or_fractured_cosmos` (Z3 strict 3-premise MUS, 3 MCSes): Given an immoral act (`L129`), `∀ o, explainedByLiangzhi o` (`L153, L160`) + `SameGoodness` (`L141, L148`) is **UNSAT** — forcing either disappearance of evil or a fractured cosmos.
  - `attempt_symmetry_explicit`: Under lightning interruption (`L147`), either internal attempts count as cosmic occurrences (weakening Ennen's anti-Lederman boundary) or lightning-blocked attempts forfeit cosmic efficacy.

### S7. Zheng (2024, *AJP*) ↔ JeeLoo Liu (2024, *AJP*): 64-Config Metaphysics Lattice & Stone Theorem
- **Sources**: Zheng (2024, *AJP* 3:62, `L107, L112–113, L124–143, L180–182, L194–195, L230–240, L246, L261–267`).
- **Lean 4 + Z3 Theorems**:
  - `liu_interdependence_contradiction` & `liu_spinozistic_bridge_unsat`: Formally **validates** Zheng's critique of Liu (`L230–240`): `Dep(W,M) ∧ Dep(M,W)` contradicts `¬Dep(W,M)`, and a Spinozistic independence bridge renders mutual dependence UNSAT.
  - `zheng_quadrilemma_*` + **Z3 exhaustive `2^6 = 64` lattice** over `{A1_UnivBeforeWorld, A2_Sym_Univ, A2_Sym_Ind_p0, A3_PreHumanCosmos, A4_AnthroDep, A4_UnivDep}` (`|Time|=3, |Person|=2`):
    - **30 SAT / 34 UNSAT**, maximum consistent size **`4/6`**.
    - **3 strictly minimal MUSes (all size 2)**: `{A1, A2_Sym_Univ}`, `{A2_Sym_Ind_p0, A3_PreHumanCosmos}`, `{A3_PreHumanCosmos, A4_AnthroDep}` — proving **every** disambiguation of `A2` (`L_univ` vs. `m_p`) triggers a collision with `{A1, A3, A4}`, and `A2_Sym_Ind_p0` additionally triggers subjective-idealism death collapse (`zheng_quadrilemma_ind_death_collapse`).
    - **4 Maximal Consistent Subsets (MCSes)**: two pre-human-cosmos MCSes of size 3 (`{A1, A3, A4_UnivDep}`, `{A2_Sym_Univ, A3, A4_UnivDep}`) and two eternal-human MCSes of size 4 (`{A1, A2_Sym_Ind, A4_AnthroDep, A4_UnivDep}`, `{A2_Sym_Univ, A2_Sym_Ind, A4_AnthroDep, A4_UnivDep}`).
  - `strict_identity_collapses_minds` & `shared_substance_trivializes_to_stone` + `clarity_gate_restores_mind_asymmetry`: Strict identity `m_a = M_univ` collapses distinct minds (`m_a = m_b`); shared-substance transfer (`Subst(m_a) = M_univ` + `yiti`) proves **`∀ x, ¬External(x, stone)`** unless gated by `MostRefined` (`L266`).

---

## 3. Two Verified Minor Published Errata (Philological Footnotes)

1. **Lee (2023, *JCPC* 39, `L126` vs. `L183`)**: `L126` correctly states Wang proposed the *"unity of knowing and acting"* in 1509 (the year after 1508, age 37), whereas `L183` (discussing the twelfth lunar month of Zhengde 7, 1512, age 41) writes Wang *"had not yet formally propounded the doctrine of the 'unity of knowing and acting'"* — clearly a slip for *"extension of original knowing"* (`致良知`, 1520/1521).
2. **Zheng (2024, *Asian J. Philos.* 3:62, `L199`, citing Chan 1963a: 272)**: Writes *"Even plants have liangzhi and empathize with broken tiles and stones (Chan, 1963a: 272)."* Verbatim Chinese *Daxuewen* (《大學問》, Wikisource, matching Chan 1963a: 272): `草木猶有生意者也，見瓦石之毀壞而必有顧惜之心焉，是其仁之與瓦石而爲一體也。是其一體之仁也，雖小人之心亦必有之。` The omitted grammatical subject of `見瓦石之毀壞` is the **human observer** (*"even the mind of the small person"*), not plants.
