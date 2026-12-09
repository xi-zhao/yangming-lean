/-
  YangmingLean v1.0.0 — Cultivation Dynamics, Pure Gold Exact Ratio Algebra,
  and Graded One-Body Ethics (Modules M3, M4, M6, M7, M8).
  Zero Mathlib; integer/cross-multiplication arithmetic with zero division rounding flaws.
  Primary witnesses:
    - *Chuanxilu* §5, §226 (Zhu Xi vs. Wang Yangming temporal cultivation)
    - *Chuanxilu* §315 (Tianquan two-regime pedagogy: 利根 四无 vs 中人以下 四有)
    - *Chuanxilu* §99 (Pure Gold analogy: 成色 vs 分两)
    - *Chuanxilu* §276 & *Daxuewen* (一体之仁 vs 厚薄之序 vs 墨家兼爱 vs 杨朱为我)
  SPDX-License-Identifier: Apache-2.0
-/

namespace YangmingLean.Dynamics

/-! ## Part 1 (M3 × M4): Temporal Zhu Xi vs. Wang Yangming & Sage-Limit Convergence -/

structure TemporalCultModel where
  Norm : Type
  know : Nat → Norm → Prop
  obscured : Nat → Prop
  act : Nat → Norm → Prop
  extSuccess : Nat → Norm → Prop
  feasible : Nat → Norm → Prop

/-- Shared cultivation background: once known, moral knowledge persists monotonically;
    external success requires both internal action and feasibility. -/
def TemporalBg (m : TemporalCultModel) : Prop :=
  (∀ t n, m.know t n → m.know (t + 1) n) ∧
  (∀ t n, m.extSuccess t n → m.act t n ∧ m.feasible t n)

/-- Wang Yangming: unobstructed genuine knowing initiates action at the *same* step `t`. -/
def YangmingTemporal (m : TemporalCultModel) : Prop :=
  TemporalBg m ∧ ∀ t n, m.know t n → ¬ m.obscured t → m.act t n

/-- Zhu Xi sequential (`先知后行`): knowing at `t` produces action by `t + 1` once unobstructed. -/
def ZhuXiTemporal (m : TemporalCultModel) : Prop :=
  TemporalBg m ∧ ∀ t n, m.know t n → ¬ m.obscured (t + 1) → m.act (t + 1) n

/-- Sage-limit consensus: if knowledge is stable from `T` and obscuration vanishes for all
    `t ≥ T`, then action holds for all `t ≥ T + 1` under *both* regimes! -/
def SageLimitConsensus (m : TemporalCultModel) : Prop :=
  ∀ T n, m.know T n → (∀ t, t ≥ T → ¬ m.obscured t) → ∀ t, t ≥ T + 1 → m.act t n

theorem yangming_entails_sage_limit (m : TemporalCultModel) (hY : YangmingTemporal m) :
    SageLimitConsensus m := by
  intro T n hK hClean t ht
  have hPersist : ∀ d, m.know (T + d) n := by
    intro d
    induction d with
    | zero => simpa using hK
    | succ k ih => exact hY.1.1 (T + k) n ih
  have hEq : T + (t - T) = t := by omega
  rw [← hEq]
  exact hY.2 (T + (t - T)) n (hPersist (t - T)) (hClean (T + (t - T)) (by omega))

theorem zhuXi_entails_sage_limit (m : TemporalCultModel) (hZ : ZhuXiTemporal m) :
    SageLimitConsensus m := by
  intro T n hK hClean t ht
  have hPersist : ∀ d, m.know (T + d) n := by
    intro d
    induction d with
    | zero => simpa using hK
    | succ k ih => exact hZ.1.1 (T + k) n ih
  have hPrev : t - 1 ≥ T := by omega
  have hEq1 : T + (t - 1 - T) = t - 1 := by omega
  have hEq2 : (t - 1) + 1 = t := by omega
  have hkPrev : m.know (t - 1) n := by rw [← hEq1]; exact hPersist (t - 1 - T)
  rw [← hEq2]
  exact hZ.2 (t - 1) n hkPrev (by rw [hEq2]; exact hClean t (by omega))

/-! ## Part 2 (M6 — *Chuanxilu* §315): Two-Regime Tianquan Pedagogical Dynamics
    Models Wang Yangming's own synthesis between Wang Ji (`四无` for sharp-rooted `利根` agents)
    and Qian Dehong (`四有` for habit-laden `习心未净` agents). -/

/-- State of a moral cultivator: `habit` counts remaining selfish-habit impurities (`习心`).
    `habit = 0` represents the pure unobstructed mind-substance (`本体清明 / 利根一悟`). -/
structure LearnerState where
  habit : Nat
  deriving DecidableEq, Repr

def isPure (s : LearnerState) : Prop := s.habit = 0

/-- Qian Dehong's *Siyou* (`四有`) cultivation step: actively removes one unit of habit impurity
    ("在意念上实落为善去恶"). -/
def stepSiyou (s : LearnerState) : LearnerState :=
  ⟨s.habit - 1⟩

/-- Naive unguarded *Siwu* (`四无`) step: performs no active valence-based pruning
    ("不着善恶功夫"). -/
def stepSiwu (s : LearnerState) : LearnerState := s

/-- Iterated `t`-step trajectory of a cultivation operator. -/
def iterStep (f : LearnerState → LearnerState) : Nat → LearnerState → LearnerState
  | 0, s => s
  | t + 1, s => f (iterStep f t s)

theorem iterStep_siyou_habit (t : Nat) (s : LearnerState) :
    (iterStep stepSiyou t s).habit = s.habit - t := by
  induction t with
  | zero => simp [iterStep]
  | succ k ih =>
    simp only [iterStep, stepSiyou, ih]
    omega

theorem iterStep_siwu_eq (t : Nat) (s : LearnerState) :
    iterStep stepSiwu t s = s := by
  induction t with
  | zero => rfl
  | succ k ih => simp [iterStep, stepSiwu, ih]

/-- **Universal Convergence of *Siyou* (`四有`)**: For *every* initial habit burden `s.habit`,
    after `t ≥ s.habit` rounds of concrete *gewu* praxis the learner reaches `isPure`! -/
theorem siyou_universally_converges (s : LearnerState) :
    ∀ t, t ≥ s.habit → isPure (iterStep stepSiyou t s) := by
  intro t ht
  unfold isPure
  rw [iterStep_siyou_habit]
  omega

/-- *Siyou* is strictly monotone decreasing whenever impurity remains (`habit > 0`). -/
theorem siyou_strictly_improves (s : LearnerState) (h : s.habit > 0) :
    (stepSiyou s).habit < s.habit := by
  simp only [stepSiyou]; omega

/-- **Sharp-Rooted Preservation of *Siwu* (`利根之人`)**: If already pure (`s.habit = 0`),
    *Siwu* preserves purity forever — identical to *Siyou*! -/
theorem siwu_agrees_with_siyou_on_pure (s : LearnerState) (hp : isPure s) (t : Nat) :
    iterStep stepSiwu t s = iterStep stepSiyou t s := by
  rw [iterStep_siwu_eq]
  cases s with | mk h =>
  simp only [isPure] at hp
  subst hp
  have := iterStep_siyou_habit t ⟨0⟩
  cases hst : iterStep stepSiyou t ⟨0⟩ with | mk h' =>
  simp only [hst, Nat.zero_sub] at this
  rw [this]

/-- **Habit-Stall Theorem (Donglin / §315 Warning)**: If a learner carries *any* positive
    selfish habit (`s.habit > 0`), naive unguarded *Siwu* NEVER achieves purity at any finite `t`! -/
theorem siwu_stalls_on_impure (s : LearnerState) (hpos : s.habit > 0) :
    ∀ t, ¬ isPure (iterStep stepSiwu t s) := by
  intro t hp
  rw [iterStep_siwu_eq] at hp
  unfold isPure at hp
  omega

/-- **Hybrid Two-Stage Convergence (§315 "悟后起修 / 功夫到后归于本体")**:
    Run *Siyou* for `s.habit` steps until purity, then transition to *Siwu* — stays pure forever! -/
theorem hybrid_siyou_then_siwu_pure (s : LearnerState) (k : Nat) :
    isPure (iterStep stepSiwu k (iterStep stepSiyou s.habit s)) := by
  rw [iterStep_siwu_eq]
  exact siyou_universally_converges s s.habit (Nat.le_refl _)

/-! ## Part 3 (M7 — *Chuanxilu* §99): Exact Cross-Multiplication Pure Gold Algebra (`精金喻`)
    Avoids natural-number floor-division bugs by representing purity via exact ratios
    `pureGold / (pureGold + impurity)` compared by cross-multiplication. -/

structure Ingot where
  pureGold : Nat
  impurity : Nat
  nonempty : pureGold + impurity > 0

def Ingot.totalMass (g : Ingot) : Nat := g.pureGold + g.impurity

/-- An ingot is pure gold ("足色精金 / 纯乎天理") iff it has zero impurity (`copper/lead = 0`). -/
def Ingot.isPureGold (g : Ingot) : Prop := g.impurity = 0

/-- Exact rational purity ordering: `a.pure / a.total ≤ b.pure / b.total`. -/
def Ingot.purityLe (a b : Ingot) : Prop :=
  a.pureGold * b.totalMass ≤ b.pureGold * a.totalMass

/-- Strict rational purity ordering: `a.pure / a.total < b.pure / b.total`. -/
def Ingot.purityLt (a b : Ingot) : Prop :=
  a.pureGold * b.totalMass < b.pureGold * a.totalMass

/-- Exact rational purity equivalence: `a.pure / a.total = b.pure / b.total`. -/
def Ingot.purityEq (a b : Ingot) : Prop :=
  a.pureGold * b.totalMass = b.pureGold * a.totalMass

/-- Alloy mixing of two ingots (`总纯金 = a.pure + b.pure`, `总杂质 = a.imp + b.imp`). -/
def Ingot.mix (a b : Ingot) : Ingot where
  pureGold := a.pureGold + b.pureGold
  impurity := a.impurity + b.impurity
  nonempty := by have := a.nonempty; omega

/-- Adding copper/lead impurity (`铜铅之杂`, `c > 0`). -/
def Ingot.addImpurity (a : Ingot) (c : Nat) : Ingot where
  pureGold := a.pureGold
  impurity := a.impurity + c
  nonempty := by have := a.nonempty; omega

/-- One fire-refining step (`烈火锻炼`): burns off 1 unit of impurity if `impurity > 0`
    while keeping `pureGold` intact (requires `pureGold > 0`). -/
def Ingot.refineOnce (a : Ingot) (hgold : a.pureGold > 0) : Ingot where
  pureGold := a.pureGold
  impurity := a.impurity - 1
  nonempty := by omega

/-- All pure-gold ingots have identical purity (regardless of total weight `分两`!). -/
theorem pureGold_all_equal_purity (a b : Ingot) (ha : a.isPureGold) (hb : b.isPureGold) :
    a.purityEq b := by
  unfold Ingot.purityEq Ingot.totalMass Ingot.isPureGold at *
  rw [ha, hb, Nat.add_zero, Nat.add_zero, Nat.mul_comm]

/-- Pure gold achieves the global maximum purity across all ingots. -/
theorem pureGold_maximal_purity (a b : Ingot) (hb : b.isPureGold) :
    a.purityLe b := by
  unfold Ingot.purityLe Ingot.totalMass Ingot.isPureGold at *
  rw [hb, Nat.add_zero, Nat.mul_add, Nat.mul_comm a.pureGold b.pureGold]
  exact Nat.le_add_right _ _

/-- Mixing two pure-gold ingots preserves purity and sums their capacities. -/
theorem mix_pureGold_preserves (a b : Ingot) (ha : a.isPureGold) (hb : b.isPureGold) :
    (a.mix b).isPureGold ∧ (a.mix b).totalMass = a.totalMass + b.totalMass := by
  simp only [Ingot.mix, Ingot.isPureGold, Ingot.totalMass] at *
  constructor <;> omega

/-- Adding *any* positive impurity `c > 0` strictly lowers purity when `pureGold > 0`. -/
theorem addImpurity_strictly_lowers (a : Ingot) (hgold : a.pureGold > 0) (c : Nat) (hc : c > 0) :
    (a.addImpurity c).purityLt a := by
  unfold Ingot.purityLt Ingot.addImpurity Ingot.totalMass
  simp only [Nat.mul_add]
  have hpos : a.pureGold * c > 0 := Nat.mul_pos hgold hc
  omega

/-- Refining strictly increases purity whenever `pureGold > 0` and `impurity > 0`,
    while strictly decreasing total mass (`分两` shrinks as slag burns away!). -/
theorem refineOnce_strictly_raises_purity (a : Ingot)
    (hgold : a.pureGold > 0) (himp : a.impurity > 0) :
    a.purityLt (a.refineOnce hgold) ∧ (a.refineOnce hgold).totalMass < a.totalMass := by
  unfold Ingot.purityLt Ingot.refineOnce Ingot.totalMass
  constructor
  · simp only [Nat.mul_add]
    have hlt : a.impurity - 1 < a.impurity := by omega
    have hmul : a.pureGold * (a.impurity - 1) < a.pureGold * a.impurity :=
      Nat.mul_lt_mul_of_pos_left hlt hgold
    omega
  · simp only; omega

/-- Historical ingots directly from *Chuanxilu* §99 (in units of *yi* `镒`):
    Yao/Shun 10,000; Confucius/King Wen 9,000; Yu/Tang/Wu 7,500; Boyi/Yiyin 4,500. -/
def ingotYao       : Ingot := ⟨10000, 0, by decide⟩
def ingotConfucius : Ingot := ⟨9000,  0, by decide⟩
def ingotYu        : Ingot := ⟨7500,  0, by decide⟩
def ingotBoyi      : Ingot := ⟨4500,  0, by decide⟩

theorem chuanxilu99_sages_equal_purity_distinct_weight :
    ingotYao.purityEq ingotConfucius ∧
    ingotConfucius.purityEq ingotYu ∧
    ingotYu.purityEq ingotBoyi ∧
    ingotBoyi.totalMass < ingotYu.totalMass ∧
    ingotYu.totalMass < ingotConfucius.totalMass ∧
    ingotConfucius.totalMass < ingotYao.totalMass := by
  refine ⟨pureGold_all_equal_purity _ _ rfl rfl,
          pureGold_all_equal_purity _ _ rfl rfl,
          pureGold_all_equal_purity _ _ rfl rfl,
          by decide, by decide, by decide⟩

/-- Mediantry bound (mixing preserves intermediate purity): if `a.purityLe b`, then
    `a.purityLe (a.mix b) ∧ (a.mix b).purityLe b`. -/
theorem mix_between_purities (a b : Ingot) (hab : a.purityLe b) :
    a.purityLe (a.mix b) ∧ (a.mix b).purityLe b := by
  simp only [Ingot.purityLe, Ingot.mix, Ingot.totalMass] at *
  have h1 : a.pureGold * (a.pureGold + b.pureGold + (a.impurity + b.impurity)) =
            a.pureGold * (a.pureGold + a.impurity) + a.pureGold * (b.pureGold + b.impurity) := by
    simp only [Nat.mul_add]; omega
  have h2 : (a.pureGold + b.pureGold) * (a.pureGold + a.impurity) =
            a.pureGold * (a.pureGold + a.impurity) + b.pureGold * (a.pureGold + a.impurity) := by
    simp only [Nat.add_mul]
  have h3 : (a.pureGold + b.pureGold) * (b.pureGold + b.impurity) =
            a.pureGold * (b.pureGold + b.impurity) + b.pureGold * (b.pureGold + b.impurity) := by
    simp only [Nat.add_mul]
  have h4 : b.pureGold * (a.pureGold + b.pureGold + (a.impurity + b.impurity)) =
            b.pureGold * (a.pureGold + a.impurity) + b.pureGold * (b.pureGold + b.impurity) := by
    simp only [Nat.mul_add]; omega
  omega

/-! ## Part 4 (M8 — *Chuanxilu* §276 & *Daxuewen*): 5-Tier Graded One-Body Ethics (`厚薄之序`) -/

inductive BeingTier where
  | self     -- 吾身
  | parent   -- 至亲
  | stranger -- 路人
  | animal   -- 禽兽
  | plant    -- 草木
  | stone    -- 瓦石 (Daxuewen)
  deriving DecidableEq, Repr

/-- Exact canonical care/priority rank from *Chuanxilu* §276 & *Daxuewen*:
    `self = parent = 5 > stranger = 4 > animal = 3 > plant = 2 > stone = 1 > 0`
    Note ALL beings have strictly positive care (`≥ 1`, "同是爱的" / universal compassion!). -/
def yangmingRank : BeingTier → Nat
  | .self     => 5
  | .parent   => 5
  | .stranger => 4
  | .animal   => 3
  | .plant    => 2
  | .stone    => 1

/-- Ethical priority scheme over `BeingTier`. -/
structure CareScheme where
  care : BeingTier → Nat

/-- Universal positive care ("天地万物为一体，同是爱的"). -/
def UniversalCare (s : CareScheme) : Prop := ∀ b, s.care b > 0

/-- Self–parent non-discrimination (§276: "及至吾身与至亲，更不得分别彼此厚薄"). -/
def SelfParentEqual (s : CareScheme) : Prop := s.care .self = s.care .parent

/-- Graded triage chain (§276: parent > stranger > animal > plant > stone). -/
def GradedTriage (s : CareScheme) : Prop :=
  s.care .parent > s.care .stranger ∧
  s.care .stranger > s.care .animal ∧
  s.care .animal > s.care .plant ∧
  s.care .plant > s.care .stone

/-- Mohist flat impartiality (`兼爱无差等`): equal care across all beings. -/
def MohistFlat (s : CareScheme) : Prop := ∀ x y, s.care x = s.care y

/-- Yangist egoism (`为我`): strictly prefers self over parent. -/
def Egoist (s : CareScheme) : Prop := s.care .self > s.care .parent

/-- Scarcity choice rule ("箪食豆羹，得则生，不得则死，不能两全"): saves the higher-ranked tier. -/
def savesFirst (s : CareScheme) (x y : BeingTier) : Prop := s.care x > s.care y

def schemeYangming : CareScheme := ⟨yangmingRank⟩
def schemeMohist   : CareScheme := ⟨fun _ => 1⟩
def schemeEgoist   : CareScheme := ⟨fun b => match b with | .self => 10 | _ => 1⟩

/-- **Three-Way Ethical Separation (Egoism ≠ Yangming Graded One-Body ≠ Mohist Flatness)**:
    Universal care is jointly consistent with graded triage AND self–parent equality,
    yet strictly incompatible with *both* Mohist flatness and Yangist egoism! -/
theorem three_way_ethical_separation :
    (UniversalCare schemeYangming ∧ SelfParentEqual schemeYangming ∧ GradedTriage schemeYangming) ∧
    (∀ s, GradedTriage s → ¬ MohistFlat s) ∧
    (∀ s, SelfParentEqual s → ¬ Egoist s) ∧
    (UniversalCare schemeMohist ∧ MohistFlat schemeMohist) ∧
    (UniversalCare schemeEgoist ∧ Egoist schemeEgoist) := by
  refine ⟨⟨fun b => by cases b <;> decide, rfl, by unfold GradedTriage schemeYangming yangmingRank; decide⟩,
          fun s hG hM => by have := hG.1; have := hM .parent .stranger; omega,
          fun s hSP hE => by unfold SelfParentEqual Egoist at *; omega,
          ⟨fun _ => Nat.zero_lt_one, fun _ _ => rfl⟩,
          ⟨fun b => by cases b <;> decide, by unfold Egoist schemeEgoist; decide⟩⟩

/-- Any scheme satisfying `UniversalCare ∧ GradedTriage` requires at least 5 distinct positive
    priority levels (`care parent ≥ 5`). -/
theorem graded_triage_min_parent_rank (s : CareScheme)
    (hU : UniversalCare s) (hG : GradedTriage s) : s.care .parent ≥ 5 := by
  have hs := hU .stone
  rcases hG with ⟨h1, h2, h3, h4⟩
  omega

end YangmingLean.Dynamics
