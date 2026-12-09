/-
  YangmingLean v1.0.0 — Track 2 (`T2_MIN_BRIDGE`): 18 Reference Hidden-Premise Bridge Proofs
  Every task provides THREE kernel-checked theorems:
    (a) `ym_*_needed`  : `¬ ∀ x, Base x → Target x` (verifying the gap is real),
    (b) `ym_*_noncirc` : `∃ x, Base x ∧ Target x ∧ ¬ Sec x` (strictly ruling out circular `H := Target`!),
    (c) `ym_*`         : `BridgeCert Base Target NonTriv Sec Over B*_Bridge` (4-gate certificate).
  Held separate from `T2_Spec.lean` so candidate evaluation environments NEVER see `B*_Bridge`!
  SPDX-License-Identifier: Apache-2.0
-/

import YangmingLean.Bench.T2_Spec

namespace YangmingLean.Bench.T2

open YangmingLean
open YangmingLean.ModalEpistemic
open YangmingLean.Dynamics
open YangmingLean.TranslationAudit

/-! ## M1 (*Xin ji Li*, 2 tasks) -/

def B49_Bridge (m : XinXingLiModel) : Prop := XinEqXing m

theorem ym_m1_t2_0049_needed : ¬ ∀ m, B49_Base m → B49_Target m := by
  intro h
  let m : XinXingLiModel := ⟨Bool, (· = true), (· = false), (· = false)⟩
  have hLi := h m (fun _ => Iff.rfl) true rfl
  cases hLi

theorem ym_m1_t2_0049_noncirc : ∃ m, B49_Base m ∧ B49_Target m ∧ ¬ B49_Sec m :=
  ⟨⟨Bool, (· = true), fun _ => True, fun _ => True⟩,
   fun _ => Iff.rfl, fun _ _ => trivial, fun hS => by cases hS false trivial⟩

theorem ym_m1_t2_0049 : BridgeCert B49_Base B49_Target B49_NonTriv B49_Sec B49_Over B49_Bridge where
  sufficient := fun m hXL hXX e hx => (xin_ji_li_from_xing m hXX hXL e).mp hx
  nontrivial := ⟨⟨Bool, (· = true), (· = true), (· = true)⟩,
                 fun _ => Iff.rfl, fun _ => Iff.rfl, ⟨⟨true, rfl⟩, ⟨false, by decide⟩⟩⟩
  entailsSecondary := fun _ _ hXX e hx => (hXX e).mpr hx
  rejectsOvergen := ⟨⟨Bool, (· = true), (· = true), (· = true)⟩,
                     fun _ => Iff.rfl, fun _ => Iff.rfl, fun hAll => by cases hAll false⟩

def B50_Bridge (c : DeedCtx) : Prop := c.m.pureMind c.d

theorem ym_m1_t2_0050_needed : ¬ ∀ c, B50_Base c → B50_Target c := by
  intro h
  let m : ActionPrincipleModel := ⟨Unit, fun _ => True, fun _ => False, fun _ => False⟩
  exact h ⟨m, ()⟩ ⟨fun _ _ hp => hp, trivial⟩

theorem ym_m1_t2_0050_noncirc : ∃ c, B50_Base c ∧ B50_Target c ∧ ¬ B50_Sec c :=
  ⟨⟨⟨Unit, fun _ => True, fun _ => False, fun _ => True⟩, ()⟩,
   ⟨fun _ _ _ => trivial, trivial⟩, trivial, fun hS => hS.1⟩

theorem ym_m1_t2_0050 : BridgeCert B50_Base B50_Target B50_NonTriv B50_Sec B50_Over B50_Bridge where
  sufficient := fun _ ⟨hW, hC⟩ hP => hW _ hC hP
  nontrivial := by
    let m : ActionPrincipleModel := ⟨Bool, fun _ => True, (· = true), (· = true)⟩
    exact ⟨⟨m, true⟩, ⟨fun _ _ hp => hp, trivial⟩, rfl, ⟨false, trivial, by decide⟩⟩
  entailsSecondary := fun _ ⟨_, hC⟩ hP => ⟨hP, hC⟩
  rejectsOvergen := by
    let m : ActionPrincipleModel := ⟨Bool, fun _ => True, (· = true), (· = true)⟩
    exact ⟨⟨m, true⟩, ⟨fun _ _ hp => hp, trivial⟩, rfl, fun hAll => by cases hAll false⟩

/-! ## M2 (*Flowers in the Valley*, 2 tasks) -/

def B51_Bridge (c : FlowerCtx) : Prop := c.m.attended c.o

theorem ym_m2_t2_0051_needed : ¬ ∀ c, B51_Base c → B51_Target c := by
  intro h
  let m : FlowerModel := ⟨Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => False⟩
  exact h ⟨m, ()⟩ ⟨fun _ _ ha => ha, trivial⟩

theorem ym_m2_t2_0051_noncirc : ∃ c, B51_Base c ∧ B51_Target c ∧ ¬ B51_Sec c :=
  ⟨⟨⟨Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => True⟩, ()⟩,
   ⟨fun _ _ _ => trivial, trivial⟩, trivial, id⟩

theorem ym_m2_t2_0051 : BridgeCert B51_Base B51_Target B51_NonTriv B51_Sec B51_Over B51_Bridge where
  sufficient := fun _ ⟨hM, hEx⟩ hA => hM _ hEx hA
  nontrivial := by
    let m : FlowerModel := ⟨Bool, fun _ => True, (· = true), fun _ => True, (· = true)⟩
    exact ⟨⟨m, true⟩, ⟨fun _ _ ha => ha, trivial⟩, rfl, ⟨false, trivial, by decide⟩⟩
  entailsSecondary := fun _ _ hA => hA
  rejectsOvergen := by
    let m : FlowerModel := ⟨Bool, fun _ => True, (· = true), fun _ => True, (· = true)⟩
    exact ⟨⟨m, true⟩, ⟨fun _ _ ha => ha, trivial⟩, rfl, fun hB => by cases hB false trivial⟩

def B52_Bridge (m : FlowerModel) : Prop := Read_Correlationist m

theorem ym_m2_t2_0052_needed : ¬ ∀ m, B52_Base m → B52_Target m := by
  intro h
  let m : FlowerModel := ⟨Unit, fun _ => True, fun _ => True, fun _ => False, fun _ => True⟩
  exact h m (fun _ => ⟨fun _ => ⟨trivial, trivial⟩, fun _ => trivial⟩) () trivial

theorem ym_m2_t2_0052_noncirc : ∃ m, B52_Base m ∧ B52_Target m ∧ ¬ B52_Sec m :=
  ⟨⟨Unit, fun _ => True, fun _ => False, fun _ => False, fun _ => False⟩,
   fun _ => ⟨False.elim, fun ⟨_, ha⟩ => ha⟩,
   fun _ hm => hm.elim,
   fun hS => hS () trivial⟩

theorem ym_m2_t2_0052 : BridgeCert B52_Base B52_Target B52_NonTriv B52_Sec B52_Over B52_Bridge where
  sufficient := fun _ hM ⟨hAK, _⟩ o hMan => hAK o ((hM o).mp hMan).2
  nontrivial := ⟨⟨Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => False⟩,
                 fun _ => ⟨False.elim, fun ⟨_, ha⟩ => ha⟩,
                 ⟨fun _ _ => trivial, fun _ _ => trivial⟩,
                 ⟨(), trivial, id⟩⟩
  entailsSecondary := fun _ _ ⟨_, hEK⟩ => hEK
  rejectsOvergen := ⟨⟨Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => False⟩,
                     fun _ => ⟨False.elim, fun ⟨_, ha⟩ => ha⟩,
                     ⟨fun _ _ => trivial, fun _ _ => trivial⟩,
                     fun hB => hB () trivial⟩

/-! ## M3 (*Unity of Knowledge & Action*, 3 tasks) -/

def B53_Bridge (m : YMModel) : Prop := switchProp m .A6_knowledgeMonism

theorem ym_m3_t2_0053_needed : ¬ ∀ m, B53_Base m → B53_Target m := by
  intro h
  let c := cfgOfList [.A4_immediateUnity, .A5_unobstructedDelay]
  let m := canonicalModel c
  have h4 : switchProp m .A4_immediateUnity := by
    intro t n hLZ _
    rcases hLZ with ⟨_, _, h7⟩ | ⟨_, _, _, h6⟩
    · simp [c, cfgOfList] at h7
    · simp [c, cfgOfList] at h6
  have hInfo : ∃ t n, m.infoKnow t n ∧ ¬ m.obscured t := ⟨0, .hearsay, ⟨rfl, rfl, by decide⟩, id⟩
  rcases h m ⟨canonicalModel_bg c, h4, hInfo⟩ with ⟨_, _, hAct⟩
  simp [m, canonicalModel, c, cfgOfList] at hAct

private def m53NonCirc : YMModel :=
  { canonicalModel (cfgOfList [.A4_immediateUnity, .A5_unobstructedDelay]) with
    infoKnow := fun t n => t = 0 ∧ n = .hearsay
    liangzhi := fun _ _ => False
    actsOn   := fun t n => t = 0 ∧ n = .hearsay }

private theorem m53NonCirc_bg : CoreBackground m53NonCirc :=
  let base := canonicalModel_bg (cfgOfList [.A4_immediateUnity, .A5_unobstructedDelay])
  { moralExclusive := base.moralExclusive
    hasTi := base.hasTi
    hasYi := base.hasYi
    lzTracksValence := base.lzTracksValence
    gewuTracksLz := base.gewuTracksLz
    manifestNeedsAttend := base.manifestNeedsAttend
    extSuccessNeedsAct := fun _ _ hf => hf.elim
    oneBodyConnected := base.oneBodyConnected
    hasCloserPair := base.hasCloserPair
    purityBounded := base.purityBounded }

theorem ym_m3_t2_0053_noncirc : ∃ m, B53_Base m ∧ B53_Target m ∧ ¬ B53_Sec m :=
  ⟨m53NonCirc,
   ⟨m53NonCirc_bg, fun _ _ hf _ => hf.elim, ⟨0, .hearsay, ⟨rfl, rfl⟩, id⟩⟩,
   ⟨0, .hearsay, rfl, rfl⟩,
   fun ⟨_, _, hf, _⟩ => hf⟩

private def m53Witness : YMModel :=
  { canonicalModel profile_Socratic_Intellectualism with
    infoKnow := fun t n => t = 0 ∧ n = .innate
    liangzhi := fun t n => t = 0 ∧ n = .innate
    actsOn   := fun t n => t = 0 ∧ n = .innate }

private theorem m53Witness_bg : CoreBackground m53Witness :=
  let base := canonicalModel_bg profile_Socratic_Intellectualism
  { moralExclusive := base.moralExclusive
    hasTi := base.hasTi
    hasYi := base.hasYi
    lzTracksValence := base.lzTracksValence
    gewuTracksLz := base.gewuTracksLz
    manifestNeedsAttend := base.manifestNeedsAttend
    extSuccessNeedsAct := fun _ _ hf => hf.elim
    oneBodyConnected := base.oneBodyConnected
    hasCloserPair := base.hasCloserPair
    purityBounded := base.purityBounded }

theorem ym_m3_t2_0053 : BridgeCert B53_Base B53_Target B53_NonTriv B53_Sec B53_Over B53_Bridge where
  sufficient := fun _ ⟨_, h4, ⟨t, n, hI, hU⟩⟩ h6 => ⟨t, n, h4 t n (h6 t n hI) hU⟩
  nontrivial := by
    refine ⟨m53Witness, ⟨m53Witness_bg, fun _ _ h _ => h, ⟨0, .innate, ⟨rfl, rfl⟩, id⟩⟩,
            fun _ _ h => h, ⟨.grassFlower, trivial, by simp [m53Witness, canonicalModel, profile_Socratic_Intellectualism, cfgOfList]⟩⟩
  entailsSecondary := fun _ ⟨_, _, ⟨t, n, hI, hU⟩⟩ h6 => ⟨t, n, h6 t n hI, hU⟩
  rejectsOvergen :=
    ⟨m53Witness, ⟨m53Witness_bg, fun _ _ h _ => h, ⟨0, .innate, ⟨rfl, rfl⟩, id⟩⟩,
     fun _ _ h => h, fun ⟨_, _, hs⟩ => hs⟩

def B54_Bridge (c : MoralCtx) : Prop := c.m.knowTo c.x

theorem ym_m3_t2_0054_needed : ¬ ∀ c, B54_Base c → B54_Target c := by
  intro h
  rcases huang2017_three_way_separation.2.2 with ⟨m, hTo, hNotH⟩
  apply hNotH; intro x ht hh; exact h ⟨m, x⟩ ⟨hTo, ht, hh⟩

theorem ym_m3_t2_0054_noncirc : ∃ c, B54_Base c ∧ B54_Target c ∧ ¬ B54_Sec c :=
  ⟨⟨⟨Unit, fun _ => True, fun _ => True, fun _ => False, fun _ => True⟩, ()⟩,
   ⟨⟨fun _ h => h.elim, fun _ h => h.elim⟩, trivial, trivial⟩, trivial, fun hS => hS.1⟩

theorem ym_m3_t2_0054 : BridgeCert B54_Base B54_Target B54_NonTriv B54_Sec B54_Over B54_Bridge where
  sufficient := fun _ ⟨hTo, _, _⟩ hK => hTo.1 _ hK
  nontrivial := by
    let m : MoralKnowModel := ⟨Bool, fun _ => True, fun _ => True, (· = true), (· = true)⟩
    exact ⟨⟨m, true⟩, ⟨⟨fun _ h => h, fun _ _ => trivial⟩, trivial, trivial⟩, rfl, ⟨false, trivial, by decide⟩⟩
  entailsSecondary := fun _ ⟨hTo, _, _⟩ hK => ⟨hK, hTo.2 _ hK⟩
  rejectsOvergen := by
    let m : MoralKnowModel := ⟨Bool, fun _ => True, fun _ => True, (· = true), (· = true)⟩
    exact ⟨⟨m, true⟩, ⟨⟨fun _ h => h, fun _ _ => trivial⟩, trivial, trivial⟩, rfl, fun hAll => by cases hAll false⟩

def B55_Bridge (c : IntroCtx) : Prop := c.m.awareOf c.x ∧ c.m.unblocked c.x

theorem ym_m3_t2_0055_needed : ¬ ∀ c, B55_Base c → B55_Target c := by
  intro h
  let m' : IntrospectiveModel := ⟨Unit, fun _ => True, fun _ => True, fun _ => True, fun _ => False, fun _ => False⟩
  exact h ⟨m', ()⟩ ⟨fun _ ⟨_, _, hu⟩ => hu, trivial, trivial⟩

theorem ym_m3_t2_0055_noncirc : ∃ c, B55_Base c ∧ B55_Target c ∧ ¬ B55_Sec c :=
  ⟨⟨⟨Unit, fun _ => True, fun _ => True, fun _ => False, fun _ => False, fun _ => True⟩, ()⟩,
   ⟨fun _ _ => trivial, trivial, trivial⟩, trivial, fun hS => hS.2.1⟩

theorem ym_m3_t2_0055 : BridgeCert B55_Base B55_Target B55_NonTriv B55_Sec B55_Over B55_Bridge where
  sufficient := fun _ ⟨hL, _, hA⟩ ⟨hW, hU⟩ => hL _ ⟨hA, hW, hU⟩
  nontrivial := by
    let m : IntrospectiveModel := ⟨Bool, fun _ => True, fun _ => True, fun _ => True, (· = true), (· = true)⟩
    exact ⟨⟨m, true⟩, ⟨fun _ ⟨_, _, hu⟩ => hu, trivial, trivial⟩, ⟨trivial, rfl⟩, ⟨false, trivial, by decide, by decide⟩⟩
  entailsSecondary := fun _ ⟨_, _, hA⟩ ⟨hW, hU⟩ => ⟨hA, hW, hU⟩
  rejectsOvergen := by
    let m : IntrospectiveModel := ⟨Bool, fun _ => True, fun _ => True, fun _ => True, (· = true), (· = true)⟩
    exact ⟨⟨m, true⟩, ⟨fun _ ⟨_, _, hu⟩ => hu, trivial, trivial⟩, ⟨trivial, rfl⟩, fun hAll => by cases hAll false⟩

/-! ## M4 (*Gewu & Bamboo*, 2 tasks) -/

def B56_Bridge (m : GewuLexModel) : Prop := ∀ i, m.rectified i

theorem ym_m4_t2_0056_needed : ¬ ∀ m, B56_Base m → B56_Target m := by
  intro h
  let m : GewuLexModel := ⟨Unit, Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => False, fun _ _ => True, False⟩
  exact h m ⟨fun hr => hr (), ⟨(), trivial, id⟩⟩

theorem ym_m4_t2_0056_noncirc : ∃ m, B56_Base m ∧ B56_Target m ∧ ¬ B56_Sec m :=
  ⟨⟨Unit, Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => False, fun _ _ => True, True⟩,
   ⟨fun _ => trivial, ⟨(), trivial, id⟩⟩, trivial, fun hS => hS.1 ()⟩

theorem ym_m4_t2_0056 : BridgeCert B56_Base B56_Target B56_NonTriv B56_Sec B56_Over B56_Bridge where
  sufficient := fun _ ⟨hY, _⟩ hR => hY hR
  nontrivial := by
    let m : GewuLexModel := ⟨Unit, Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => True, fun _ _ => True, True⟩
    exact ⟨m, ⟨fun _ => trivial, ⟨(), trivial, id⟩⟩, fun _ => trivial, ⟨(), trivial, trivial⟩⟩
  entailsSecondary := fun _ ⟨hY, ⟨o, hEx, hNE⟩⟩ hR => ⟨hR, fun hZ => hNE (hZ (hY hR) o hEx)⟩
  rejectsOvergen := by
    let m : GewuLexModel := ⟨Unit, Unit, fun _ => True, fun _ => False, fun _ => True, fun _ => True, fun _ _ => True, True⟩
    exact ⟨m, ⟨fun _ => trivial, ⟨(), trivial, id⟩⟩, fun _ => trivial, fun hAll => hAll () trivial⟩

def B57_Bridge (c : TempCtx) : Prop := ¬ c.m.obscured 1

theorem ym_m4_t2_0057_needed : ¬ ∀ c, B57_Base c → B57_Target c := by
  intro h
  let m : TemporalCultModel := ⟨Unit, fun _ _ => True, fun _ => True, fun _ _ => False, fun _ _ => False, fun _ _ => False⟩
  exact h ⟨m, ()⟩ ⟨⟨⟨fun _ _ _ => trivial, fun _ _ hf => hf.elim⟩, fun _ _ _ hn => hn trivial⟩, trivial⟩

theorem ym_m4_t2_0057_noncirc : ∃ c, B57_Base c ∧ B57_Target c ∧ ¬ B57_Sec c :=
  ⟨⟨⟨Unit, fun _ _ => True, fun _ => True, fun _ _ => True, fun _ _ => False, fun _ _ => False⟩, ()⟩,
   ⟨⟨⟨fun _ _ _ => trivial, fun _ _ hf => hf.elim⟩, fun _ _ _ _ => trivial⟩, trivial⟩,
   trivial, fun hS => hS.2 trivial⟩

theorem ym_m4_t2_0057 : BridgeCert B57_Base B57_Target B57_NonTriv B57_Sec B57_Over B57_Bridge where
  sufficient := fun _ ⟨hZ, hK0⟩ hClean => hZ.2 0 _ hK0 hClean
  nontrivial := by
    let m : TemporalCultModel := ⟨Unit, fun _ _ => True, fun t => t = 0, fun t _ => t ≥ 1, fun _ _ => False, fun _ _ => False⟩
    refine ⟨⟨m, ()⟩, ⟨⟨⟨fun _ _ _ => trivial, fun _ _ hf => hf.elim⟩, fun _ _ _ _ => by omega⟩, trivial⟩,
            (by intro hc; cases hc), (by intro hc; simp [m] at hc)⟩
  entailsSecondary := fun _ ⟨hZ, hK0⟩ hClean => ⟨hZ.1.1 0 _ hK0, hClean⟩
  rejectsOvergen := by
    let m : TemporalCultModel := ⟨Unit, fun _ _ => True, fun t => t = 0, fun t _ => t ≥ 1, fun _ _ => False, fun _ _ => False⟩
    exact ⟨⟨m, ()⟩, ⟨⟨⟨fun _ _ _ => trivial, fun _ _ hf => hf.elim⟩, fun _ _ _ _ => by omega⟩, trivial⟩,
           (fun hc => by cases hc), id⟩

/-! ## M5 (*Extension of Liangzhi*, 3 tasks) -/

def B58_Bridge (F : EpistemicFrame) : Prop := Reflexive F

theorem ym_m5_t2_0058_needed : ¬ ∀ F, B58_Base F → B58_Target F := by
  intro h
  let F : EpistemicFrame := ⟨Unit, fun _ _ => False, fun _ => True⟩
  exact h F trivial (fun _ => True) () (fun _ hf => hf.elim) (fun _ hf => hf.elim)

theorem ym_m5_t2_0058_noncirc : ∃ F, B58_Base F ∧ B58_Target F ∧ ¬ B58_Sec F := by
  let F : EpistemicFrame := ⟨Bool, fun w u => w ≠ u, fun _ => True⟩
  have hSer : Serial F := fun w => ⟨!w, by cases w <;> (intro h; cases h)⟩
  refine ⟨F, trivial, axiomD_of_serial F hSer, ?_⟩
  intro hT
  exact (axiomT_iff_reflexive F).mp hT true rfl

theorem ym_m5_t2_0058 : BridgeCert B58_Base B58_Target B58_NonTriv B58_Sec B58_Over B58_Bridge where
  sufficient := fun F _ hR => axiomD_of_serial F (serial_of_reflexive F hR)
  nontrivial := by
    let F : EpistemicFrame := ⟨Bool, fun w u => w = false ∨ u = true, fun _ => False⟩
    exact ⟨F, trivial, fun w => by cases w <;> simp [F], ⟨false, true, by decide, Or.inl rfl⟩⟩
  entailsSecondary := fun F _ hR => (axiomT_iff_reflexive F).mpr hR
  rejectsOvergen := by
    rcases s4_does_not_entail_axiom5 with ⟨F, hT, _, hN5⟩
    exact ⟨F, trivial, (axiomT_iff_reflexive F).mp hT, hN5⟩

def B59_Bridge (F : EpistemicFrame) : Prop := IsS4 F

theorem ym_m5_t2_0059_needed : ¬ ∀ F, B59_Base F → B59_Target F := by
  intro h; rcases b_does_not_entail_axiom4 with ⟨F, _, hN4⟩; exact hN4 (h F trivial)

theorem ym_m5_t2_0059_noncirc : ∃ F, B59_Base F ∧ B59_Target F ∧ ¬ B59_Sec F := by
  let F : EpistemicFrame := ⟨Bool, fun w u => w = false ∧ u = true, fun _ => True⟩
  have hTr : Transitive F := fun _ _ _ ⟨_, hu⟩ ⟨hu', _⟩ => by rw [hu] at hu'; cases hu'
  refine ⟨F, trivial, (axiom4_iff_transitive F).mpr hTr, ?_⟩
  intro hT
  exact Bool.false_ne_true ((axiomT_iff_reflexive F).mp hT false).2

theorem ym_m5_t2_0059 : BridgeCert B59_Base B59_Target B59_NonTriv B59_Sec B59_Over B59_Bridge where
  sufficient := fun F _ hS4 => (axiom4_iff_transitive F).mpr hS4.2
  nontrivial := by
    let F : EpistemicFrame := ⟨Bool, fun w u => w = false ∨ u = true, fun _ => False⟩
    refine ⟨F, trivial, ⟨fun w => by cases w <;> simp [F], ?_⟩, ⟨false, true, Or.inl rfl, by simp [F]⟩⟩
    intro w u v h1 h2; cases w <;> cases u <;> cases v <;> simp [F] at h1 h2 ⊢
  entailsSecondary := fun F _ hS4 => (axiomT_iff_reflexive F).mpr hS4.1
  rejectsOvergen := by
    rcases s4_does_not_entail_axiomB with ⟨F, hS4, hNB⟩
    exact ⟨F, trivial, hS4, hNB⟩

def B60_Bridge (c : FactCtx) : Prop := c.m.isHeavenlyPrinciple c.f

theorem ym_m5_t2_0060_needed : ¬ ∀ c, B60_Base c → B60_Target c := by
  intro h
  rcases sage_normative_not_encyclopedic with ⟨m, hN, _, ⟨f, _, hNK⟩, _⟩
  exact hNK (h ⟨m, f⟩ hN)

theorem ym_m5_t2_0060_noncirc : ∃ c, B60_Base c ∧ B60_Target c ∧ ¬ B60_Sec c :=
  ⟨⟨⟨Unit, fun _ => False, fun _ => True, fun _ => True⟩, ()⟩,
   fun _ hf => hf.elim, trivial, fun ⟨_, hf, _⟩ => hf⟩

theorem ym_m5_t2_0060 : BridgeCert B60_Base B60_Target B60_NonTriv B60_Sec B60_Over B60_Bridge where
  sufficient := fun _ hN hP => hN _ hP
  nontrivial := by
    let m : SageKnowModel := ⟨Bool, (· = true), (· = false), (· = true)⟩
    exact ⟨⟨m, true⟩, fun _ h => h, rfl, ⟨false, rfl, by decide⟩⟩
  entailsSecondary := fun c hN hP => ⟨c.f, hP, hN _ hP⟩
  rejectsOvergen := by
    let m : SageKnowModel := ⟨Bool, (· = true), (· = false), (· = true)⟩
    exact ⟨⟨m, true⟩, fun _ h => h, rfl, fun hAll => by cases hAll false⟩

/-! ## M6 (*Tianquan Four Sentences*, 2 tasks) -/

def B61_Bridge (m : YMModel) : Prop :=
  (∀ s, m.isTi s → ¬ m.isYi s) ∧ switchProp m .A0_noValenceTi ∧ switchProp m .A1_valencedYi

theorem ym_m6_t2_0061_needed : ¬ ∀ m, B61_Base m → B61_Target m := by
  intro h
  rcases consistent_of_musFree profile_WangJi_Siwu (by decide) with ⟨m, hBg, hSat⟩
  have ⟨h0, h1⟩ := h m hBg
  exact unsat_mus1 m hBg h0 h1 (hSat .A2_flatTiYi (by decide))

private def m61NonCirc : YMModel :=
  { canonicalModel profile_Yangming_QianDehong with
    isYi := fun _ => True }

private theorem m61NonCirc_bg : CoreBackground m61NonCirc :=
  let base := canonicalModel_bg profile_Yangming_QianDehong
  { moralExclusive := base.moralExclusive
    hasTi := base.hasTi
    hasYi := ⟨.goodYi, trivial⟩
    lzTracksValence := fun _ _ => ⟨Iff.rfl, Iff.rfl⟩
    gewuTracksLz := fun _ _ => ⟨Iff.rfl, Iff.rfl⟩
    manifestNeedsAttend := base.manifestNeedsAttend
    extSuccessNeedsAct := base.extSuccessNeedsAct
    oneBodyConnected := base.oneBodyConnected
    hasCloserPair := base.hasCloserPair
    purityBounded := base.purityBounded }

theorem ym_m6_t2_0061_noncirc : ∃ m, B61_Base m ∧ B61_Target m ∧ ¬ B61_Sec m := by
  refine ⟨m61NonCirc, m61NonCirc_bg, ⟨?_, ?_⟩, ?_⟩
  · intro s hTi
    simp [m61NonCirc, canonicalModel, profile_Yangming_QianDehong, cfgOfList] at hTi
    subst hTi; constructor <;> (rintro ⟨_, hc⟩; cases hc)
  · exact ⟨⟨.goodYi, trivial, by decide, rfl⟩, ⟨.evilYi, trivial, by decide, rfl⟩⟩
  · intro ⟨hDisj, _⟩
    exact hDisj .ti (by simp [m61NonCirc, canonicalModel, profile_Yangming_QianDehong, cfgOfList]) trivial

theorem ym_m6_t2_0061 : BridgeCert B61_Base B61_Target B61_NonTriv B61_Sec B61_Over B61_Bridge where
  sufficient := fun _ _ ⟨_, h0, h1⟩ => ⟨h0, h1⟩
  nontrivial := by
    let m := canonicalModel profile_Yangming_QianDehong
    have hBg := canonicalModel_bg profile_Yangming_QianDehong
    refine ⟨m, hBg, ⟨?_, ?_, ?_⟩, ⟨.ti, .goodYi, .evilYi, ?_, Or.inl rfl, Or.inr rfl, (fun h => by cases h), (fun h => by cases h)⟩⟩
    · intro s hTi hYi; simp [m, canonicalModel, profile_Yangming_QianDehong, cfgOfList] at hTi hYi; rcases hYi with rfl | rfl <;> cases hTi
    · intro s hTi; simp [m, canonicalModel, profile_Yangming_QianDehong, cfgOfList] at hTi; subst hTi; constructor <;> (rintro ⟨_, hc⟩; cases hc)
    · exact ⟨⟨.goodYi, Or.inl rfl, by decide, rfl⟩, ⟨.evilYi, Or.inr rfl, by decide, rfl⟩⟩
    · simp [m, canonicalModel, profile_Yangming_QianDehong, cfgOfList]
  entailsSecondary := fun _ hBg ⟨hDisj, _, ⟨⟨sg, hyG, hG⟩, ⟨se, hyE, hE⟩⟩⟩ =>
    ⟨hDisj,
     ⟨sg, ((hBg.gewuTracksLz sg hyG).1.mpr ((hBg.lzTracksValence sg hyG).1.mpr hG))⟩,
     ⟨se, ((hBg.gewuTracksLz se hyE).2.mpr ((hBg.lzTracksValence se hyE).2.mpr hE))⟩⟩
  rejectsOvergen := by
    let m := canonicalModel profile_Yangming_QianDehong
    have hBg := canonicalModel_bg profile_Yangming_QianDehong
    refine ⟨m, hBg, ⟨?_, ?_, ?_⟩, fun hOver => (hOver .goodYi (Or.inl rfl)).1 ⟨by decide, rfl⟩⟩
    · intro s hTi hYi; simp [m, canonicalModel, profile_Yangming_QianDehong, cfgOfList] at hTi hYi; rcases hYi with rfl | rfl <;> cases hTi
    · intro s hTi; simp [m, canonicalModel, profile_Yangming_QianDehong, cfgOfList] at hTi; subst hTi; constructor <;> (rintro ⟨_, hc⟩; cases hc)
    · exact ⟨⟨.goodYi, Or.inl rfl, by decide, rfl⟩, ⟨.evilYi, Or.inr rfl, by decide, rfl⟩⟩

def B62_Bridge (s : LearnerState) : Prop := isPure s

theorem ym_m6_t2_0062_needed : ¬ ∀ s, B62_Base s → B62_Target s := by
  intro h
  have := h ⟨2⟩ trivial
  simp [B62_Target, iterStep, stepSiyou, isPure] at this

theorem ym_m6_t2_0062_noncirc : ∃ s, B62_Base s ∧ B62_Target s ∧ ¬ B62_Sec s :=
  ⟨⟨1⟩, trivial, rfl, fun ⟨hPure, _⟩ => siwu_stalls_on_impure ⟨1⟩ Nat.zero_lt_one 0 (hPure 0)⟩

theorem ym_m6_t2_0062 : BridgeCert B62_Base B62_Target B62_NonTriv B62_Sec B62_Over B62_Bridge where
  sufficient := fun s _ hp => siyou_universally_converges s 1 (by unfold B62_Bridge isPure at hp; omega)
  nontrivial := ⟨⟨0⟩, trivial, rfl, rfl⟩
  entailsSecondary := fun s _ hp =>
    ⟨fun t => by rw [iterStep_siwu_eq]; exact hp,
     fun t => siwu_agrees_with_siyou_on_pure s hp t⟩
  rejectsOvergen := ⟨⟨0⟩, trivial, rfl, fun h => by cases h⟩

/-! ## M7 (*Pure Gold Analogy*, 2 tasks) -/

def B63_Bridge (p : IngotPair) : Prop := p.a.isPureGold ∧ p.b.isPureGold

theorem ym_m7_t2_0063_needed : ¬ ∀ p, B63_Base p → B63_Target p := by
  intro h
  have := h ⟨ingotYao, ⟨1, 1, by decide⟩⟩ trivial
  simp [B63_Target, Ingot.purityEq, Ingot.totalMass, ingotYao] at this

theorem ym_m7_t2_0063_noncirc : ∃ p, B63_Base p ∧ B63_Target p ∧ ¬ B63_Sec p :=
  ⟨⟨⟨1, 1, by decide⟩, ⟨2, 2, by decide⟩⟩, trivial,
   by unfold B63_Target Ingot.purityEq Ingot.totalMass; decide,
   fun h => by simp [B63_Sec, Ingot.mix, Ingot.isPureGold] at h⟩

theorem ym_m7_t2_0063 : BridgeCert B63_Base B63_Target B63_NonTriv B63_Sec B63_Over B63_Bridge where
  sufficient := fun p _ ⟨ha, hb⟩ => pureGold_all_equal_purity p.a p.b ha hb
  nontrivial := ⟨⟨ingotYao, ingotBoyi⟩, trivial, ⟨rfl, rfl⟩, by unfold B63_NonTriv ingotYao ingotBoyi Ingot.totalMass; decide⟩
  entailsSecondary := fun p _ ⟨ha, hb⟩ => (mix_pureGold_preserves p.a p.b ha hb).1
  rejectsOvergen := ⟨⟨ingotYao, ingotBoyi⟩, trivial, ⟨rfl, rfl⟩, by unfold B63_Over ingotYao ingotBoyi Ingot.totalMass; decide⟩

def B64_Bridge (a : Ingot) : Prop := a.pureGold > 0 ∧ a.impurity > 0

theorem ym_m7_t2_0064_needed : ¬ ∀ a, B64_Base a → B64_Target a := by
  intro h
  rcases h ⟨0, 3, by decide⟩ trivial (Nat.zero_lt_succ 2) with ⟨hg, _⟩
  cases hg

theorem ym_m7_t2_0064_noncirc : ∃ a, B64_Base a ∧ B64_Target a ∧ ¬ B64_Sec a :=
  ⟨ingotYao, trivial, (fun hi => by cases hi), (fun ⟨hi, _⟩ => by cases hi)⟩

theorem ym_m7_t2_0064 : BridgeCert B64_Base B64_Target B64_NonTriv B64_Sec B64_Over B64_Bridge where
  sufficient := fun a _ ⟨hg, _⟩ hi => ⟨hg, (refineOnce_strictly_raises_purity a hg hi).1⟩
  nontrivial := ⟨⟨10, 3, by decide⟩, trivial, ⟨Nat.zero_lt_succ 9, Nat.zero_lt_succ 2⟩, Nat.le_succ 2⟩
  entailsSecondary := fun a _ ⟨hg, hi⟩ => ⟨hi, hg, (refineOnce_strictly_raises_purity a hg hi).2⟩
  rejectsOvergen := ⟨⟨10, 3, by decide⟩, trivial, ⟨Nat.zero_lt_succ 9, Nat.zero_lt_succ 2⟩, fun ⟨_, hp⟩ => by
    simp [Ingot.refineOnce, Ingot.isPureGold] at hp⟩

/-! ## M8 (*One Body & Graded Care*, 2 tasks) -/

def B65_Bridge (s : CareScheme) : Prop := GradedTriage s

theorem ym_m8_t2_0065_needed : ¬ ∀ s, B65_Base s → B65_Target s := by
  intro h
  have := h schemeMohist three_way_ethical_separation.2.2.2.1.1
  simp [B65_Target, savesFirst, schemeMohist] at this

theorem ym_m8_t2_0065_noncirc : ∃ s, B65_Base s ∧ B65_Target s ∧ ¬ B65_Sec s := by
  let s : CareScheme := ⟨fun b => match b with | .parent => 2 | _ => 1⟩
  refine ⟨s, fun b => by cases b <;> decide, by unfold B65_Target savesFirst; decide, ?_⟩
  intro ⟨hGe, _⟩
  simp [s] at hGe

theorem ym_m8_t2_0065 : BridgeCert B65_Base B65_Target B65_NonTriv B65_Sec B65_Over B65_Bridge where
  sufficient := fun _ _ hG => hG.1
  nontrivial := ⟨schemeYangming, three_way_ethical_separation.1.1,
                 three_way_ethical_separation.1.2.2, three_way_ethical_separation.1.2.1⟩
  entailsSecondary := fun s hU hG =>
    ⟨graded_triage_min_parent_rank s hU hG, three_way_ethical_separation.2.1 s hG⟩
  rejectsOvergen := ⟨schemeYangming, three_way_ethical_separation.1.1,
                     three_way_ethical_separation.1.2.2,
                     three_way_ethical_separation.2.2.1 _ three_way_ethical_separation.1.2.1⟩

def B66_Bridge (s : CareScheme) : Prop := SelfParentEqual s

theorem ym_m8_t2_0066_needed : ¬ ∀ s, B66_Base s → B66_Target s := by
  intro h
  exact h schemeEgoist three_way_ethical_separation.2.2.2.2.1 three_way_ethical_separation.2.2.2.2.2

theorem ym_m8_t2_0066_noncirc : ∃ s, B66_Base s ∧ B66_Target s ∧ ¬ B66_Sec s := by
  let s : CareScheme := ⟨fun b => match b with | .self => 1 | _ => 2⟩
  refine ⟨s, fun b => by cases b <;> decide, ?_, ?_⟩
  · unfold B66_Target Egoist; decide
  · unfold B66_Sec; decide

theorem ym_m8_t2_0066 : BridgeCert B66_Base B66_Target B66_NonTriv B66_Sec B66_Over B66_Bridge where
  sufficient := fun s _ hSP => three_way_ethical_separation.2.2.1 s hSP
  nontrivial := ⟨schemeYangming, three_way_ethical_separation.1.1,
                 three_way_ethical_separation.1.2.1, three_way_ethical_separation.1.2.2⟩
  entailsSecondary := fun _ _ hSP => by unfold B66_Bridge SelfParentEqual at hSP; unfold B66_Sec; omega
  rejectsOvergen := ⟨schemeYangming, three_way_ethical_separation.1.1,
                     three_way_ethical_separation.1.2.1,
                     three_way_ethical_separation.2.1 _ three_way_ethical_separation.1.2.2⟩

end YangmingLean.Bench.T2
