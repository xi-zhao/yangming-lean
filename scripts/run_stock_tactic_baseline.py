#!/usr/bin/env python3
"""
YangmingLean v1.0.0 — Empirical Baseline #1: Lean 4.36.0 Stock Tactics Anti-Triviality Audit.

Runs 8 stock tactics (`rfl`, `trivial`, `decide`, `simp`, `simp_all`, `tauto`, `omega`, `grind`)
in BOTH polarities (`Verdict.provable (by <tac>)` and `Verdict.refutable (by <tac>)`) against
all 48 `T1_DUAL_VERDICT` tasks (importing ONLY proof-free `YangmingLean.Bench.T1_Spec`) across
three unfolding regimes: `bare`, `dsimp_plus_tactic`, and `deep_unfold_plus_tactic`.

Note: `native_decide` is intentionally EXCLUDED because it is banned by the security harness.
Outputs: `audit/baseline_stock_tactics.json`.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TACTICS = ["rfl", "trivial", "decide", "simp", "simp_all", "tauto", "omega", "grind"]


def find_lake() -> str:
    return shutil.which("lake") or str(Path.home() / ".elan" / "bin" / "lake")


def lean_env() -> dict[str, str]:
    env = os.environ.copy()
    env["PATH"] = f"{Path.home() / '.elan' / 'bin'}:{env.get('PATH', '')}"
    return env


def resolve_lean_and_env() -> tuple[str, dict[str, str]]:
    lake = find_lake()
    env = lean_env()
    lp = subprocess.run([lake, "env", "printenv", "LEAN_PATH"], cwd=str(ROOT), env=env, capture_output=True, text=True, check=True).stdout.strip()
    lb = subprocess.run([lake, "env", "which", "lean"], cwd=str(ROOT), env=env, capture_output=True, text=True, check=True).stdout.strip()
    env["LEAN_PATH"] = lp
    return lb, env


DEEP_DEFS = (
    "YangmingLean.switchProp "
    "YangmingLean.TranslationAudit.XinEqXing YangmingLean.TranslationAudit.XingEqLi "
    "YangmingLean.TranslationAudit.XinEqLi YangmingLean.TranslationAudit.Read_WangDao_XinJiLi "
    "YangmingLean.TranslationAudit.Read_ExternalConformity "
    "YangmingLean.TranslationAudit.Gloss_ZhuXi_Investigate "
    "YangmingLean.TranslationAudit.Gloss_Yangming_Rectify "
    "YangmingLean.TranslationAudit.Gloss_SimaGuang_WardOff "
    "YangmingLean.TranslationAudit.Read_QinMin YangmingLean.TranslationAudit.Read_XinMin "
    "YangmingLean.ModalEpistemic.Read_Berkeleyan YangmingLean.ModalEpistemic.Read_Correlationist "
    "YangmingLean.ModalEpistemic.Read_Manifestation YangmingLean.ModalEpistemic.Read_KnowingThat "
    "YangmingLean.ModalEpistemic.Read_KnowingHow YangmingLean.ModalEpistemic.Read_KnowingTo "
    "YangmingLean.ModalEpistemic.GenuineAcquaintance YangmingLean.ModalEpistemic.SmellAnalogyLaw "
    "YangmingLean.ModalEpistemic.IsS5 YangmingLean.ModalEpistemic.IsS4 "
    "YangmingLean.ModalEpistemic.Reflexive YangmingLean.ModalEpistemic.Symmetric "
    "YangmingLean.ModalEpistemic.Transitive YangmingLean.ModalEpistemic.Euclidean "
    "YangmingLean.ModalEpistemic.ConditionallyReflexive YangmingLean.ModalEpistemic.LBox "
    "YangmingLean.ModalEpistemic.LNotBoxNot YangmingLean.ModalEpistemic.AxiomT "
    "YangmingLean.ModalEpistemic.AxiomB YangmingLean.ModalEpistemic.Axiom4 "
    "YangmingLean.ModalEpistemic.Axiom5 YangmingLean.ModalEpistemic.purify "
    "YangmingLean.Dynamics.isPure YangmingLean.Dynamics.stepSiyou YangmingLean.Dynamics.stepSiwu "
    "YangmingLean.Dynamics.Ingot.totalMass YangmingLean.Dynamics.Ingot.isPureGold "
    "YangmingLean.Dynamics.Ingot.purityLe YangmingLean.Dynamics.Ingot.purityLt "
    "YangmingLean.Dynamics.Ingot.purityEq YangmingLean.Dynamics.Ingot.mix "
    "YangmingLean.Dynamics.Ingot.refineOnce "
    "YangmingLean.Dynamics.UniversalCare YangmingLean.Dynamics.GradedTriage "
    "YangmingLean.Dynamics.SelfParentEqual YangmingLean.Dynamics.MohistFlat "
    "YangmingLean.Dynamics.Egoist"
)


def test_tactic_batch(tasks: list[dict], tactic: str, lean_bin: str, env: dict[str, str], unfold_mode: str = "bare") -> dict[str, dict]:
    """Check one tactic across all 48 T1 tasks in both polarities via fast direct `lean` calls."""
    # Check if tactic exists in Lean 4.36.0
    probe_src = f"example : True := by {tactic}\n"
    with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, encoding="utf-8") as tf:
        tf.write(probe_src)
        p = Path(tf.name)
    try:
        pr = subprocess.run([lean_bin, str(p)], cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=15)
        if "unknown tactic" in (pr.stdout + pr.stderr).lower():
            return {"__available__": False}
    finally:
        p.unlink(missing_ok=True)

    from concurrent.futures import ThreadPoolExecutor

    def check_one(item: tuple[int, dict]) -> tuple[str, dict]:
        _, task = item
        tid = task["id"]
        idx = int(tid.split("-")[-1])
        target = f"_root_.YangmingLean.Bench.T1.Target_{idx:02d}"
        expected = task["grading"]["expected_label"]
        t0 = time.perf_counter()
        solved_as = None
        for pol, ctor in (("PROVABLE", "provable"), ("REFUTABLE", "refutable")):
            if unfold_mode == "bare":
                body = tactic
            elif unfold_mode == "dsimp_plus_tactic":
                body = f"dsimp only [{target}]; {tactic}"
            else:
                # Deep semantic unfolding of target + all domain definitions before calling tactic
                defs_comma = ", ".join([target] + DEEP_DEFS.split())
                body = f"try (dsimp only [{defs_comma}]); {tactic}"
            src = (
                "import YangmingLean.Bench.T1_Spec\n"
                f"def probe : _root_.YangmingLean.Verdict {target} :=\n"
                f"  .{ctor} (by {body})\n"
            )
            with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, encoding="utf-8") as tf:
                tf.write(src)
                tmp = Path(tf.name)
            try:
                r = subprocess.run(
                    [lean_bin, str(tmp)],
                    cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=8,
                )
                if r.returncode == 0 and "sorry" not in (r.stdout + r.stderr).lower():
                    solved_as = pol
                    break
            except subprocess.TimeoutExpired:
                pass
            finally:
                tmp.unlink(missing_ok=True)
        dt_ms = (time.perf_counter() - t0) * 1000.0
        return tid, {
            "expected": expected,
            "solved": solved_as is not None,
            "solved_as": solved_as,
            "sound": (solved_as is None) or (solved_as == expected),
            "elapsed_ms": round(dt_ms, 1),
        }

    out: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=8) as ex:
        for tid, res in ex.map(check_one, list(enumerate(tasks, 1))):
            assert res["sound"], f"IMPOSSIBLE SOUNDNESS BUG on {tid} with {tactic}!"
            out[tid] = res
    return out


def main() -> None:
    lean_bin, env = resolve_lean_and_env()
    tasks = [
        json.loads(ln)
        for ln in (ROOT / "data" / "ym_bench_100.jsonl").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    t1_tasks = [t for t in tasks if t["track"] == "T1_DUAL_VERDICT"]
    assert len(t1_tasks) == 48

    summary_rows = []
    per_task_any_bare: set[str] = set()
    per_task_any_unfold: set[str] = set()
    per_task_any_deep: set[str] = set()
    details: dict[str, dict] = {}

    sweep_plan = [
        ("bare", TACTICS),
        ("dsimp_plus_tactic", TACTICS),
        ("deep_unfold_plus_tactic", ["simp", "simp_all", "omega", "grind"]),
    ]
    for mode, tac_list in sweep_plan:
        print(f"\n=== Stock Tactic Sweep ({mode}, n={len(t1_tasks)} T1 tasks) ===")
        for tac in tac_list:
            t0 = time.perf_counter()
            res = test_tactic_batch(t1_tasks, tac, lean_bin, env, unfold_mode=mode)
            dt = time.perf_counter() - t0
            if res.get("__available__") is False:
                print(f"  {tac:10s}: NOT AVAILABLE in Lean 4.36.0")
                summary_rows.append({"mode": mode, "tactic": tac, "available": False, "solved": 0, "total": 48, "rate": 0.0, "pos_solved": 0, "neg_solved": 0, "tpr": 0.0, "tnr": 0.0, "wall_seconds": round(dt, 2), "solved_ids": []})
                continue
            solved_ids = sorted(k for k, v in res.items() if v["solved"])
            pos_solved = sum(1 for k in solved_ids if res[k]["expected"] == "PROVABLE")
            neg_solved = sum(1 for k in solved_ids if res[k]["expected"] == "REFUTABLE")
            if mode == "bare":
                per_task_any_bare.update(solved_ids)
            elif mode == "dsimp_plus_tactic":
                per_task_any_unfold.update(solved_ids)
            else:
                per_task_any_deep.update(solved_ids)
            row = {
                "mode": mode,
                "tactic": tac,
                "available": True,
                "solved": len(solved_ids),
                "total": len(t1_tasks),
                "rate": round(len(solved_ids) / len(t1_tasks), 4),
                "pos_solved": pos_solved,
                "neg_solved": neg_solved,
                "tpr": round(pos_solved / 24, 4),
                "tnr": round(neg_solved / 24, 4),
                "wall_seconds": round(dt, 2),
                "solved_ids": solved_ids,
            }
            summary_rows.append(row)
            details[f"{mode}:{tac}"] = res
            print(f"  {tac:10s}: {len(solved_ids):2d}/48 ({100*row['rate']:5.1f}%) | pos={pos_solved:2d}/24 neg={neg_solved:2d}/24 | {dt:.2f}s | {solved_ids}")

    union_all = sorted(per_task_any_bare | per_task_any_unfold | per_task_any_deep)
    print(f"\nPortfolio union (bare)                  : {len(per_task_any_bare)}/48 ({100*len(per_task_any_bare)/48:.1f}%)")
    print(f"Portfolio union (dsimp+tactic)          : {len(per_task_any_unfold)}/48 ({100*len(per_task_any_unfold)/48:.1f}%)")
    print(f"Portfolio union (deep_unfold+tactic)    : {len(per_task_any_deep)}/48 ({100*len(per_task_any_deep)/48:.1f}%) {sorted(per_task_any_deep)}")
    print(f"Portfolio union (all combined)          : {len(union_all)}/48 ({100*len(union_all)/48:.1f}%)")

    payload = {
        "schema_version": "1.0.0",
        "toolchain": (ROOT / "lean-toolchain").read_text(encoding="utf-8").strip(),
        "track": "T1_DUAL_VERDICT",
        "total_tasks": 48,
        "provable_count": 24,
        "refutable_count": 24,
        "tactics_tested": TACTICS,
        "summary": summary_rows,
        "portfolio_bare_solved": len(per_task_any_bare),
        "portfolio_bare_rate": round(len(per_task_any_bare) / 48, 4),
        "portfolio_bare_ids": sorted(per_task_any_bare),
        "portfolio_unfold_solved": len(per_task_any_unfold),
        "portfolio_unfold_rate": round(len(per_task_any_unfold) / 48, 4),
        "portfolio_unfold_ids": sorted(per_task_any_unfold),
        "portfolio_deep_unfold_solved": len(per_task_any_deep),
        "portfolio_deep_unfold_rate": round(len(per_task_any_deep) / 48, 4),
        "portfolio_deep_unfold_ids": sorted(per_task_any_deep),
        "portfolio_all_solved": len(union_all),
        "portfolio_all_rate": round(len(union_all) / 48, 4),
        "portfolio_all_ids": union_all,
    }
    out = ROOT / "audit" / "baseline_stock_tactics.json"
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
