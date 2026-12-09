/-
  YangmingLean v1.0.0 — Track 3 (`T3_COMPETING_READING`): 18 Reference ReadingSplitCert Proofs
  Held separate from `T3_Spec.lean` so candidate evaluation environments never import this module.
  SPDX-License-Identifier: Apache-2.0
-/

import YangmingLean.Bench.T3_Spec

namespace YangmingLean.Bench.T3

open YangmingLean
open YangmingLean.ModalEpistemic
open YangmingLean.Dynamics
open YangmingLean.TranslationAudit


/-! ## M1 (*Xin ji Li*, 2 tasks: 0067–0068) -/

/-- YM-M1-T3-0067: §33 Yangming (`心即理`) vs. Cheng-Zhu (`心与理`, allowing `isLi` outside `isXin`). -/
theorem ym_m1_t3_0067 : ReadingSplitCert R67_NonTriv R67_Disputed R67_Consensus R67_ReadA R67_ReadB where
  consistentA := ⟨⟨Unit, fun _ => True, fun _ => True, fun _ => True⟩,
                  ⟨fun _ => Iff.rfl, fun _ => Iff.rfl⟩, ⟨(), trivial⟩⟩
  consistentB := ⟨⟨Bool, (· = true), fun _ => True, fun _ => True⟩,
                  ⟨fun _ _ => trivial, fun _ => Iff.rfl⟩, ⟨true, rfl⟩⟩
  readA_entails_disputed := fun m ⟨h1, h2⟩ => xin_ji_li_from_xing m h1 h2
  readB_refutes_disputed := by
    rcases xing_ji_li_alone_insufficient with ⟨m, hXL, hSub, hNot⟩
    exact ⟨m, ⟨hSub, hXL⟩, hNot⟩
  agreeA := fun _ h => h.2
  agreeB := fun _ h => h.2

/-- YM-M1-T3-0068: §321 Wangdao (`王道之真`) vs. Five Hegemons externalism (`伯道之伪`). -/
theorem ym_m1_t3_0068 : ReadingSplitCert R68_NonTriv R68_Disputed R68_Consensus R68_ReadA R68_ReadB where
  consistentA := ⟨⟨Bool, fun _ => True, (· = true), (· = true)⟩,
                  fun d => by cases d <;> simp,
                  ⟨⟨true, trivial, rfl⟩, ⟨false, trivial, by decide⟩⟩⟩
  consistentB := ⟨⟨Bool, fun _ => True, (· = true), fun _ => True⟩,
                  fun _ => Iff.rfl,
                  ⟨⟨true, trivial, rfl⟩, ⟨false, trivial, by decide⟩⟩⟩
  readA_entails_disputed := fun m hW d hC hNP => five_hegemons_separation.1 m d hW hC hNP
  readB_refutes_disputed := by
    rcases five_hegemons_separation.2 with ⟨m, d, hE, hC, hNP, hR⟩
    exact ⟨m, hE, fun hDisp => hDisp d hC hNP hR⟩
  agreeA := fun _ hW d hC hP => (hW d).mpr ⟨hC, hP⟩
  agreeB := fun _ hE d hC _ => (hE d).mpr hC

/-! ## M2 (*Flowers in the Valley*, 2 tasks: 0069–0070) -/

/-- YM-M2-T3-0069: §275 Berkeleyan idealism (`esse est percipi`) vs. phenomenological manifestation. -/
theorem ym_m2_t3_0069 : ReadingSplitCert R69_NonTriv R69_Disputed R69_Consensus R69_ReadA R69_ReadB where
  consistentA := ⟨⟨Unit, fun _ => True, fun _ => True, fun _ => True, fun _ => True⟩,
                  ⟨fun _ _ => trivial, fun _ => ⟨fun _ => ⟨trivial, trivial⟩, fun _ => trivial⟩⟩,
                  ⟨(), trivial⟩⟩
  consistentB := ⟨⟨Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => False⟩,
                  fun _ => ⟨False.elim, fun ⟨_, ha⟩ => ha⟩, ⟨(), trivial⟩⟩
  readA_entails_disputed := fun _ h => h.1
  readB_refutes_disputed := by
    rcases flower_manifestation_not_berkeleyan with ⟨m, hM, hNB, _⟩
    exact ⟨m, hM, hNB⟩
  agreeA := fun _ h o hm => (h.2 o).mp hm
  agreeB := fun _ h o hm => (h o).mp hm

/-- YM-M2-T3-0070: §275 Epistemic correlationism vs. robust unknowable realism (both satisfying manifestation). -/
theorem ym_m2_t3_0070 : ReadingSplitCert R70_NonTriv R70_Disputed R70_Consensus R70_ReadA R70_ReadB where
  consistentA := ⟨⟨Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => False⟩,
                  ⟨⟨fun _ _ => trivial, fun _ _ => trivial⟩,
                   fun _ => ⟨False.elim, fun ⟨_, ha⟩ => ha⟩⟩,
                  ⟨(), trivial, id⟩⟩
  consistentB := ⟨⟨Unit, fun _ => True, fun _ => False, fun _ => False, fun _ => False⟩,
                  fun _ => ⟨False.elim, fun ⟨_, ha⟩ => ha⟩,
                  ⟨(), trivial, id⟩⟩
  readA_entails_disputed := fun _ h => h.1
  readB_refutes_disputed := by
    rcases flower_three_way_hierarchy.2.2 with ⟨m, hM, hNC⟩
    exact ⟨m, hM, hNC⟩
  agreeA := fun _ h => h.2
  agreeB := fun _ h => h

/-! ## M3 (*Unity of Knowledge & Action*, 3 tasks: 0071–0073) -/

/-- YM-M3-T3-0071: §5 Wang Yangming (`知行合一`) vs. Zhu Xi (`先知后行`) — diverge at `t=0`,
    converge identically at the asymptotic sage limit (`t ≥ T + 1`)! -/
theorem ym_m3_t3_0071 : ReadingSplitCert R71_NonTriv R71_Disputed R71_Consensus R71_ReadA R71_ReadB where
  consistentA := ⟨⟨Unit, fun _ _ => True, fun _ => False, fun _ _ => True, fun _ _ => False, fun _ _ => False⟩,
                  ⟨⟨fun _ _ _ => trivial, fun _ _ hf => hf.elim⟩, fun _ _ _ _ => trivial⟩,
                  ⟨(), trivial, id⟩⟩
  consistentB := ⟨⟨Unit, fun _ _ => True, fun _ => False, fun t _ => t ≥ 1, fun _ _ => False, fun _ _ => False⟩,
                  ⟨⟨fun _ _ _ => trivial, fun _ _ hf => hf.elim⟩, fun _ _ _ _ => by omega⟩,
                  ⟨(), trivial, id⟩⟩
  readA_entails_disputed := fun _ h => h.2
  readB_refutes_disputed := by
    let m : TemporalCultModel :=
      ⟨Unit, fun _ _ => True, fun _ => False, fun t _ => t ≥ 1, fun _ _ => False, fun _ _ => False⟩
    refine ⟨m, ⟨⟨fun _ _ _ => trivial, fun _ _ hf => hf.elim⟩, fun _ _ _ _ => by omega⟩, ?_⟩
    intro h0; exact absurd (h0 0 () trivial id) (by decide)
  agreeA := yangming_entails_sage_limit
  agreeB := zhuXi_entails_sage_limit

/-- YM-M3-T3-0072: Huang (2017) — intellectualist `Knowing-That` vs. skill-based `Knowing-How`. -/
theorem ym_m3_t3_0072 : ReadingSplitCert R72_NonTriv R72_Disputed R72_Consensus R72_ReadA R72_ReadB where
  consistentA := ⟨⟨Unit, fun _ => True, fun _ => True, fun _ => True, fun _ => True⟩,
                  fun _ _ => trivial, ⟨(), trivial⟩⟩
  consistentB := ⟨⟨Unit, fun _ => True, fun _ => False, fun _ => False, fun _ => False⟩,
                  fun _ _ hh => hh.elim, ⟨(), trivial⟩⟩
  readA_entails_disputed := fun _ h => h
  readB_refutes_disputed := huang2017_three_way_separation.2.1
  agreeA := huang2017_three_way_separation.1
  agreeB := fun _ h => h

/-- YM-M3-T3-0073: Huang (2017) — skill-based `Knowing-How` vs. motivational `Knowing-To`. -/
theorem ym_m3_t3_0073 : ReadingSplitCert R73_NonTriv R73_Disputed R73_Consensus R73_ReadA R73_ReadB where
  consistentA := ⟨⟨Unit, fun _ => True, fun _ => True, fun _ => True, fun _ => True⟩,
                  ⟨fun _ _ _ => trivial, fun _ _ => ⟨trivial, trivial⟩⟩, ⟨(), trivial, trivial⟩⟩
  consistentB := ⟨⟨Unit, fun _ => True, fun _ => True, fun _ => False, fun _ => False⟩,
                  ⟨fun _ h => h.elim, fun _ h => h.elim⟩, ⟨(), trivial, trivial⟩⟩
  readA_entails_disputed := fun _ h => h.1
  readB_refutes_disputed := huang2017_three_way_separation.2.2
  agreeA := fun _ ⟨hH, hSub⟩ x hto => let ⟨ht, hh⟩ := hSub x hto; hH x ht hh
  agreeB := fun _ h => h.1

/-! ## M4 (*Gewu & Qinmin*, 3 tasks: 0074–0076) -/

/-- YM-M4-T3-0074: §318 Zhu Xi *Gewu* (`穷至事物之理`) vs. Yangming *Gewu* (`正意`). -/
theorem ym_m4_t3_0074 : ReadingSplitCert R74_NonTriv R74_Disputed R74_Consensus R74_ReadA R74_ReadB where
  consistentA := ⟨⟨Unit, Unit, fun _ => True, fun _ => True, fun _ => True, fun _ => True, fun _ _ => True, True⟩,
                  ⟨fun _ _ _ => trivial, fun _ => trivial⟩, ⟨(), trivial⟩⟩
  consistentB := ⟨⟨Unit, Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => True, fun _ _ => True, True⟩,
                  ⟨fun _ _ => trivial, fun _ => trivial⟩, ⟨(), trivial⟩⟩
  readA_entails_disputed := fun _ ⟨hZ, _⟩ ⟨o, hEx, hNE⟩ hA => hNE (hZ hA o hEx)
  readB_refutes_disputed := by
    let m : GewuLexModel := ⟨Unit, Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => True, fun _ _ => True, True⟩
    exact ⟨m, ⟨fun _ _ => trivial, fun _ => trivial⟩, fun hD => hD ⟨(), trivial, id⟩ trivial⟩
  agreeA := fun _ ⟨_, hSuff⟩ hEx _ => hSuff hEx
  agreeB := fun _ hY _ hRec => hY.mpr hRec

/-- YM-M4-T3-0075: §318 Sima Guang *Gewu* (`捍御外物`) vs. Yangming *Gewu* (`事上磨练`). -/
theorem ym_m4_t3_0075 : ReadingSplitCert R75_NonTriv R75_Disputed R75_Consensus R75_ReadA R75_ReadB where
  consistentA := ⟨⟨Unit, Unit, fun _ => True, fun _ => False, fun _ => False, fun _ => True, fun _ _ => False, True⟩,
                  ⟨fun _ _ _ h => h, fun _ => trivial⟩, ⟨(), trivial⟩⟩
  consistentB := ⟨⟨Unit, Unit, fun _ => True, fun _ => True, fun _ => True, fun _ => True, fun _ _ => True, True⟩,
                  ⟨fun _ _ => trivial, fun _ => trivial⟩, ⟨(), trivial⟩⟩
  readA_entails_disputed := fun _ ⟨hS, _⟩ ⟨o, hEx, hEng⟩ hA => hS hA o hEx hEng
  readB_refutes_disputed := by
    let m : GewuLexModel := ⟨Unit, Unit, fun _ => True, fun _ => True, fun _ => True, fun _ => True, fun _ _ => True, True⟩
    exact ⟨m, ⟨fun _ _ => trivial, fun _ => trivial⟩, fun hD => hD ⟨(), trivial, trivial⟩ trivial⟩
  agreeA := fun _ ⟨_, hSuff⟩ hDis _ => hSuff hDis
  agreeB := fun _ hY _ hRec => hY.mpr hRec

/-- YM-M4-T3-0076: §1 Yangming `亲民` (*Ancient Text Daxue*) vs. Zhu Xi `新民` (*Daxue Zhangju*). -/
theorem ym_m4_t3_0076 : ReadingSplitCert R76_NonTriv R76_Disputed R76_Consensus R76_ReadA R76_ReadB where
  consistentA := ⟨⟨Bool, fun _ _ => True, fun _ => 0⟩,
                  ⟨fun _ => trivial, fun _ _ _ => trivial, ⟨true, false, by decide, trivial⟩⟩,
                  ⟨true, false, by decide, trivial⟩⟩
  consistentB := ⟨⟨Bool, fun x y => x = true ∧ y = false, fun b => if b then 1 else 0⟩,
                  ⟨fun _ _ ⟨hx, hy⟩ => by subst hx; subst hy; decide, ⟨true, false, rfl, rfl⟩⟩,
                  ⟨true, false, by decide, rfl, rfl⟩⟩
  readA_entails_disputed := fun _ h => h.2.1
  readB_refutes_disputed := by
    let m : PeopleModel := ⟨Bool, fun x y => x = true ∧ y = false, fun b => if b then 1 else 0⟩
    refine ⟨m, ⟨fun _ _ ⟨hx, hy⟩ => by subst hx; subst hy; decide, ⟨true, false, rfl, rfl⟩⟩, ?_⟩
    intro hSym; exact absurd (hSym true false ⟨rfl, rfl⟩).1 (by decide)
  agreeA := fun _ ⟨_, _, ⟨x, y, _, hr⟩⟩ => ⟨x, y, hr⟩
  agreeB := fun _ h => h.2

/-! ## M5 (*Extension of Liangzhi*, 2 tasks: 0077–0078) -/

/-- YM-M5-T3-0077: Modal `S5` (infallible negative introspection) vs. `S4` (factive positive introspection). -/
theorem ym_m5_t3_0077 : ReadingSplitCert R77_NonTriv R77_Disputed R77_Consensus R77_ReadA R77_ReadB where
  consistentA := ⟨⟨Bool, fun _ _ => True, fun _ => False⟩,
                  ⟨fun _ => trivial, fun _ _ _ _ _ => trivial⟩,
                  ⟨false, true, by decide, trivial⟩⟩
  consistentB := ⟨⟨Bool, fun w u => w = false ∨ u = true, fun _ => False⟩,
                  ⟨fun w => by cases w <;> simp, fun w u v h1 h2 => by cases w <;> cases u <;> cases v <;> simp at h1 h2 ⊢⟩,
                  ⟨false, true, by decide, Or.inl rfl⟩⟩
  readA_entails_disputed := fun F h => axiom5_of_euclidean F h.2
  readB_refutes_disputed := by
    rcases s4_does_not_entail_axiom5 with ⟨F, hT, h4, hN5⟩
    exact ⟨F, ⟨(axiomT_iff_reflexive F).mp hT, (axiom4_iff_transitive F).mp h4⟩, hN5⟩
  agreeA := fun F h =>
    ⟨(axiomT_iff_reflexive F).mpr h.1, (axiom4_iff_transitive F).mpr (transitive_of_refl_eucl F h.1 h.2)⟩
  agreeB := fun F h =>
    ⟨(axiomT_iff_reflexive F).mpr h.1, (axiom4_iff_transitive F).mpr h.2⟩

/-- YM-M5-T3-0078: §227 Encyclopedic sage omniscience vs. Yangming's normative-only omniscience (`只知天理`). -/
theorem ym_m5_t3_0078 : ReadingSplitCert R78_NonTriv R78_Disputed R78_Consensus R78_ReadA R78_ReadB where
  consistentA := ⟨⟨Bool, (· = true), (· = false), fun _ => True⟩,
                  fun _ => trivial, ⟨⟨true, rfl⟩, ⟨false, rfl⟩⟩⟩
  consistentB := ⟨⟨Bool, (· = true), (· = false), (· = true)⟩,
                  fun _ h => h, ⟨⟨true, rfl⟩, ⟨false, rfl⟩⟩⟩
  readA_entails_disputed := fun _ h => h
  readB_refutes_disputed := by
    rcases sage_normative_not_encyclopedic with ⟨m, hN, _, _, hNE⟩
    exact ⟨m, hN, hNE⟩
  agreeA := fun _ h f _ => h f
  agreeB := fun _ h => h

/-! ## M6 (*Tianquan Four Sentences*, 2 tasks: 0079–0080) -/

/-- YM-M6-T3-0079: §315 Qian Dehong (`四有`, size-8 MCS) vs. Wang Ji (`四无`, size-7 MCS) over `YMModel`. -/
theorem ym_m6_t3_0079 : ReadingSplitCert R79_NonTriv R79_Disputed R79_Consensus R79_ReadA R79_ReadB where
  consistentA := by
    rcases consistent_of_musFree profile_Yangming_QianDehong (by decide) with ⟨m, hSat⟩
    exact ⟨m, hSat, hSat.1⟩
  consistentB := by
    rcases consistent_of_musFree profile_WangJi_Siwu (by decide) with ⟨m, hSat⟩
    exact ⟨m, hSat, hSat.1⟩
  readA_entails_disputed := fun _ h => h.2 .A1_valencedYi (by decide)
  readB_refutes_disputed := by
    rcases consistent_of_musFree profile_WangJi_Siwu (by decide) with ⟨m, hBg, hSat⟩
    exact ⟨m, ⟨hBg, hSat⟩, fun h1 =>
      unsat_mus1 m hBg (hSat .A0_noValenceTi (by decide)) h1 (hSat .A2_flatTiYi (by decide))⟩
  agreeA := fun _ h =>
    ⟨h.2 .A0_noValenceTi (by decide), h.2 .A4_immediateUnity (by decide),
     h.2 .A7_activeLiangzhi (by decide), h.2 .A9_unseenRealism (by decide),
     h.2 .A10_diffLove (by decide)⟩
  agreeB := fun _ h =>
    ⟨h.2 .A0_noValenceTi (by decide), h.2 .A4_immediateUnity (by decide),
     h.2 .A7_activeLiangzhi (by decide), h.2 .A9_unseenRealism (by decide),
     h.2 .A10_diffLove (by decide)⟩

/-- YM-M6-T3-0080: §315 Yangming (`无善无恶`) vs. Donglin / Liu Zongzhou (`性善本体`, `¬A0`) over `YMModel`. -/
theorem ym_m6_t3_0080 : ReadingSplitCert R80_NonTriv R80_Disputed R80_Consensus R80_ReadA R80_ReadB where
  consistentA := by
    rcases consistent_of_musFree profile_Yangming_QianDehong (by decide) with ⟨m, hSat⟩
    exact ⟨m, hSat, hSat.1⟩
  consistentB := by
    rcases consistent_of_musFree profile_Donglin_GoodSubstance (by decide) with ⟨m, hSat⟩
    exact ⟨m, hSat, hSat.1⟩
  readA_entails_disputed := fun _ h => h.2 .A0_noValenceTi (by decide)
  readB_refutes_disputed := by
    rcases consistent_of_musFree profile_Donglin_GoodSubstance (by decide) with ⟨m, hBg, hSat⟩
    exact ⟨m, ⟨hBg, hSat⟩, fun h0 =>
      unsat_mus1 m hBg h0 (hSat .A1_valencedYi (by decide)) (hSat .A2_flatTiYi (by decide))⟩
  agreeA := fun _ h =>
    ⟨h.2 .A1_valencedYi (by decide), h.2 .A3_praxisNeedsValence (by decide),
     h.2 .A4_immediateUnity (by decide), h.2 .A7_activeLiangzhi (by decide),
     h.2 .A10_diffLove (by decide)⟩
  agreeB := fun _ h =>
    ⟨h.2 .A1_valencedYi (by decide), h.2 .A3_praxisNeedsValence (by decide),
     h.2 .A4_immediateUnity (by decide), h.2 .A7_activeLiangzhi (by decide),
     h.2 .A10_diffLove (by decide)⟩

/-! ## M7 (*Pure Gold & Streets Full of Sages*, 2 tasks: 0081–0082) -/

/-- YM-M7-T3-0081: §99 Purity-only sagehood (`论成色`) vs. capacity-threshold sagehood (`论分两 ≥ 9000`). -/
theorem ym_m7_t3_0081 : ReadingSplitCert R81_NonTriv R81_Disputed R81_Consensus R81_ReadA R81_ReadB where
  consistentA := ⟨⟨Ingot.isPureGold⟩, fun _ => Iff.rfl, fun h => by cases h⟩
  consistentB := ⟨⟨fun g => g.isPureGold ∧ g.totalMass ≥ 9000⟩, fun _ => Iff.rfl, fun h => by cases h.1⟩
  readA_entails_disputed := fun _ h => (h ingotBoyi).mpr rfl
  readB_refutes_disputed := ⟨⟨fun g => g.isPureGold ∧ g.totalMass ≥ 9000⟩, fun _ => Iff.rfl,
                             fun h => by simp [R81_Disputed, ingotBoyi, Ingot.totalMass] at h⟩
  agreeA := fun _ h => ⟨(h ingotYao).mpr rfl, (h ingotConfucius).mpr rfl⟩
  agreeB := fun _ h => ⟨(h ingotYao).mpr ⟨rfl, by decide⟩, (h ingotConfucius).mpr ⟨rfl, by decide⟩⟩

/-- YM-M7-T3-0082: §313 "满街都是圣人" — latent-gold potentiality reading vs. actualized-purity reading. -/
theorem ym_m7_t3_0082 : ReadingSplitCert R82_NonTriv R82_Disputed R82_Consensus R82_ReadA R82_ReadB where
  consistentA := ⟨⟨fun g => g.pureGold > 0⟩, fun _ => Iff.rfl, fun h => by cases h⟩
  consistentB := ⟨⟨Ingot.isPureGold⟩, fun _ => Iff.rfl, fun h => by cases h⟩
  readA_entails_disputed := fun _ h g hp => (h g).mpr hp
  readB_refutes_disputed := ⟨⟨Ingot.isPureGold⟩, fun _ => Iff.rfl,
                             fun hD => by have := hD ⟨5, 1, by decide⟩ (by decide); cases this⟩
  agreeA := fun _ h g hPure => (h g).mpr (by have := g.nonempty; unfold Ingot.isPureGold at hPure; omega)
  agreeB := fun _ h g hPure => (h g).mpr hPure

/-! ## M8 (*One Body & Graded Care*, 2 tasks: 0083–0084) -/

/-- YM-M8-T3-0083: §276 Confucian graded one-body (`厚薄之序`) vs. Mohist impartial care (`兼爱`). -/
theorem ym_m8_t3_0083 : ReadingSplitCert R83_NonTriv R83_Disputed R83_Consensus R83_ReadA R83_ReadB where
  consistentA := ⟨schemeYangming, three_way_ethical_separation.1, Nat.le_refl 1⟩
  consistentB := ⟨schemeMohist, three_way_ethical_separation.2.2.2.1, Nat.le_refl 1⟩
  readA_entails_disputed := fun _ h => h.2.2.1
  readB_refutes_disputed := ⟨schemeMohist, three_way_ethical_separation.2.2.2.1, fun h => by
    simp [R83_Disputed, savesFirst, schemeMohist] at h⟩
  agreeA := fun _ h => h.1
  agreeB := fun _ h => h.1

/-- YM-M8-T3-0084: §276 Confucian self–parent equality (`无彼此厚薄`) vs. Yangist egoism (`为我`). -/
theorem ym_m8_t3_0084 : ReadingSplitCert R84_NonTriv R84_Disputed R84_Consensus R84_ReadA R84_ReadB where
  consistentA := ⟨schemeYangming, three_way_ethical_separation.1, by unfold R84_NonTriv schemeYangming yangmingRank; decide⟩
  consistentB := ⟨schemeEgoist, three_way_ethical_separation.2.2.2.2, Nat.le_refl 1⟩
  readA_entails_disputed := fun _ h => h.2.1
  readB_refutes_disputed := ⟨schemeEgoist, three_way_ethical_separation.2.2.2.2,
                             fun hSP => three_way_ethical_separation.2.2.1 schemeEgoist hSP three_way_ethical_separation.2.2.2.2.2⟩
  agreeA := fun _ h => h.1
  agreeB := fun _ h => h.1

end YangmingLean.Bench.T3
