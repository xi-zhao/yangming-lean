-- Canary: yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84
-- Task: YM-M3-T1-0019 (T1_DUAL_VERDICT, split=sealed_test)
-- Polarity HIDDEN: replace `sorry` with `.provable (by ...)` OR `.refutable (by ...)`.
-- Note: `Verdict : Type` rejects `Classical.em`; tag reduces definitionally (`rfl`).
import YangmingLean.Bench.T1_Spec

namespace Submission
def ym_m3_t1_0019 : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_19 :=
  sorry
end Submission
