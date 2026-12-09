-- Canary: yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84
-- Task: YM-M6-T1-0037 (T1_DUAL_VERDICT, split=public_test)
-- Polarity HIDDEN: replace `sorry` with `.provable (by ...)` OR `.refutable (by ...)`.
-- Note: `Verdict : Type` rejects `Classical.em`; tag reduces definitionally (`rfl`).
import YangmingLean.Bench.T1_Spec

namespace Submission
def ym_m6_t1_0037 : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_37 :=
  sorry
end Submission
