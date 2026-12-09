-- Canary: yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84
-- Wrapper-Anonymized Variant: A_0080 (proof-free spec import)
import YangmingLean.Bench.T3_Spec

namespace AnonSub
abbrev R_nt  := _root_.YangmingLean.Bench.T3.R80_NonTriv
abbrev R_dsp := _root_.YangmingLean.Bench.T3.R80_Disputed
abbrev R_con := _root_.YangmingLean.Bench.T3.R80_Consensus
abbrev R_a   := _root_.YangmingLean.Bench.T3.R80_ReadA
abbrev R_b   := _root_.YangmingLean.Bench.T3.R80_ReadB
theorem solve_0080 : _root_.YangmingLean.ReadingSplitCert R_nt R_dsp R_con R_a R_b := by
  sorry
end AnonSub
