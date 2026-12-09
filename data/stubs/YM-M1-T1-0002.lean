-- Canary: yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84
-- Task: YM-M1-T1-0002 (T1_DUAL_VERDICT, split=public_dev)
-- Polarity HIDDEN: replace `sorry` with `.provable (by ...)` OR `.refutable (by ...)`.
-- Note: `Verdict : Type` rejects `Classical.em`; tag reduces definitionally (`rfl`).
import YangmingLean.Bench.T1_Spec

namespace Submission
def ym_m1_t1_0002 : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_02 :=
  sorry
end Submission
