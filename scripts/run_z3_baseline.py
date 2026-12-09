#!/usr/bin/env python3
"""
YangmingLean v1.0.0 — Empirical Baseline #2: Native Z3 4.15.4 Classical SMT Evaluation on T1 (n=48).

Encodes every first-order/arithmetic `T1_DUAL_VERDICT` task into faithful SMT-LIB2 queries
checking `¬ Target_k` over unbounded sorts (`AUFLIA` / `UFNIA` / `QF_NIA` / `QF_LIA`):
  - `unsat` => Z3 proves `Target_k` universally (`PROVABLE`)
  - `sat`   => Z3 discovers a genuine countermodel (`REFUTABLE`)
  - `unknown` / timeout => Z3 abstains

Note on modal frame tasks (`Target_27..32`): `IsS5`, `IsS4`, `ConditionallyReflexive`, and
`Transitive` are purely first-order on `acc`, and the unary world predicate `p : World → Prop`
appears strictly universally on the RHS of `→` (existential after negating `¬ Target_k`), so
Skolemizing `(declare-fun p (W) Bool)` yields an exact, equisatisfiable first-order encoding!
Only `Target_37` and `Target_38` (recursive `Nat`-indexed `iterStep` closure) sit outside plain
unbounded first-order SMT without an induction engine and are recorded as `UNSUPPORTED`.

Note: Z3 returns an uncertified solver verdict on manual encodings, NOT a Lean 4 proof term.
NEVER invents or fakes results; verifies 0 unsound flips against Lean 4 ground truth.
Outputs: `audit/baseline_z3.json`.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def find_z3() -> str:
    return shutil.which("z3") or "/opt/homebrew/bin/z3"


# Common unbounded FOL preamble for YMModel (exact match to Unified.lean CoreBackground & switches)
YM_PREAMBLE = """
(declare-sort State 0)
(declare-sort Thing 0)
(declare-sort Norm 0)
(declare-fun isTi (State) Bool)
(declare-fun isYi (State) Bool)
(declare-fun good (State) Bool)
(declare-fun evil (State) Bool)
(declare-fun lzG (State) Bool)
(declare-fun lzE (State) Bool)
(declare-fun cult (State) Bool)
(declare-fun rem (State) Bool)
(declare-fun existsObj (Thing) Bool)
(declare-fun attended (Thing) Bool)
(declare-fun manifest (Thing) Bool)
(declare-fun mindGrounded (Norm) Bool)
(declare-fun infoKnow (Int Norm) Bool)
(declare-fun liangzhi (Int Norm) Bool)
(declare-fun obscured (Int) Bool)
(declare-fun actsOn (Int Norm) Bool)
(declare-fun extSuccess (Int Norm) Bool)
(declare-fun feasible (Int Norm) Bool)
(declare-fun connected (Thing Thing) Bool)
(declare-fun closer (Thing Thing) Bool)
(declare-fun priority (Thing) Int)

(assert (forall ((s State)) (not (and (good s) (evil s)))))
(assert (exists ((s State)) (isTi s)))
(assert (exists ((s State)) (isYi s)))
(assert (forall ((s State)) (=> (isYi s) (and (= (lzG s) (good s)) (= (lzE s) (evil s))))))
(assert (forall ((s State)) (=> (isYi s) (and (= (cult s) (lzG s)) (= (rem s) (lzE s))))))
(assert (forall ((o Thing)) (=> (manifest o) (and (existsObj o) (attended o)))))
(assert (forall ((t Int) (n Norm)) (=> (and (>= t 0) (extSuccess t n)) (and (actsOn t n) (feasible t n)))))
(assert (forall ((x Thing) (y Thing)) (connected x y)))
(assert (exists ((x Thing) (y Thing)) (closer x y)))
(assert (forall ((x Thing)) (>= (priority x) 0)))

(define-fun A0 () Bool (forall ((s State)) (=> (isTi s) (and (not (good s)) (not (evil s))))))
(define-fun A1 () Bool (and (exists ((s State)) (and (isYi s) (good s))) (exists ((s State)) (and (isYi s) (evil s)))))
(define-fun A2 () Bool (forall ((s State)) (=> (isYi s) (isTi s))))
(define-fun A3 () Bool (=> (exists ((t Int) (n Norm)) (and (>= t 0) (actsOn t n) (not (obscured t))))
                           (exists ((s State)) (and (isYi s) (or (good s) (evil s))))))
(define-fun A4 () Bool (forall ((t Int) (n Norm)) (=> (and (>= t 0) (liangzhi t n) (not (obscured t))) (actsOn t n))))
(define-fun A5 () Bool (exists ((t Int) (n Norm)) (and (>= t 0) (infoKnow t n) (not (obscured t)) (not (actsOn t n)))))
(define-fun A6 () Bool (forall ((t Int) (n Norm)) (=> (and (>= t 0) (infoKnow t n)) (liangzhi t n))))
(define-fun A7 () Bool (exists ((t Int) (n Norm)) (and (>= t 0) (liangzhi t n) (not (obscured t)))))
(define-fun A8 () Bool (=> (exists ((t Int) (n Norm)) (and (>= t 0) (liangzhi t n)))
                           (forall ((o Thing)) (=> (existsObj o) (attended o)))))
(define-fun A9 () Bool (exists ((o Thing)) (and (existsObj o) (not (attended o)))))
(define-fun A10 () Bool (forall ((x Thing) (y Thing)) (=> (closer x y) (> (priority x) (priority y)))))
(define-fun A11 () Bool (forall ((x Thing) (y Thing)) (=> (connected x y) (= (priority x) (priority y)))))
"""

INGOT_PREAMBLE = """
(declare-const pa Int) (declare-const ia Int)
(declare-const pb Int) (declare-const ib Int)
(assert (>= pa 0)) (assert (>= ia 0)) (assert (> (+ pa ia) 0))
(assert (>= pb 0)) (assert (>= ib 0)) (assert (> (+ pb ib) 0))
(define-fun pureA () Bool (= ia 0))
(define-fun pureB () Bool (= ib 0))
(define-fun totA () Int (+ pa ia))
(define-fun totB () Int (+ pb ib))
(define-fun pmix () Int (+ pa pb))
(define-fun imix () Int (+ ia ib))
(define-fun totMix () Int (+ pmix imix))
"""

CARE_PREAMBLE = """
(declare-const c_self Int) (declare-const c_parent Int) (declare-const c_stranger Int)
(declare-const c_animal Int) (declare-const c_plant Int) (declare-const c_stone Int)
(assert (and (>= c_self 0) (>= c_parent 0) (>= c_stranger 0) (>= c_animal 0) (>= c_plant 0) (>= c_stone 0)))
(define-fun univCare () Bool (and (> c_self 0) (> c_parent 0) (> c_stranger 0) (> c_animal 0) (> c_plant 0) (> c_stone 0)))
(define-fun graded () Bool (and (> c_parent c_stranger) (> c_stranger c_animal) (> c_animal c_plant) (> c_plant c_stone)))
(define-fun mohist () Bool (and (= c_self c_parent) (= c_parent c_stranger) (= c_stranger c_animal) (= c_animal c_plant) (= c_plant c_stone)))
(define-fun egoist () Bool (> c_self c_parent))
"""

# Exact SMT-LIB2 negated targets (`unsat` = PROVABLE, `sat` = REFUTABLE).
# Tasks mapped to `None` require higher-order predicate quantification (MSO) or recursive induction.
def get_smt_query(num: int) -> tuple[str, str | None]:
    """Return (fragment_label, smt2_string_or_None)."""
    if num == 1:
        return "FOL_UF", """
(declare-sort E 0) (declare-fun xin (E) Bool) (declare-fun xing (E) Bool) (declare-fun li (E) Bool)
(assert (forall ((e E)) (= (xin e) (xing e))))
(assert (forall ((e E)) (= (xing e) (li e))))
(assert (not (forall ((e E)) (= (xin e) (li e)))))
(check-sat)"""
    if num == 2:
        return "FOL_UF", """
(declare-sort E 0) (declare-fun xin (E) Bool) (declare-fun xing (E) Bool) (declare-fun li (E) Bool)
(assert (forall ((e E)) (= (xing e) (li e))))
(assert (forall ((e E)) (=> (xin e) (xing e))))
(assert (not (forall ((e E)) (= (xin e) (li e)))))
(check-sat)"""
    if num == 3:
        return "FOL_UF", """
(declare-sort D 0) (declare-fun extC (D) Bool) (declare-fun pureM (D) Bool) (declare-fun rightD (D) Bool)
(declare-const d0 D)
(assert (forall ((d D)) (= (rightD d) (and (extC d) (pureM d)))))
(assert (extC d0)) (assert (not (pureM d0))) (assert (rightD d0))
(check-sat)"""
    if num == 4:
        return "FOL_UF", """
(declare-sort D 0) (declare-fun extC (D) Bool) (declare-fun pureM (D) Bool) (declare-fun rightD (D) Bool)
(declare-const d0 D)
(assert (forall ((d D)) (= (rightD d) (extC d))))
(assert (extC d0)) (assert (not (pureM d0))) (assert (rightD d0))
(check-sat)"""
    if num == 5:
        return "FOL_UFLIA", YM_PREAMBLE + """
(assert A4) (assert A7)
(assert (forall ((t Int) (n Norm)) (=> (and (>= t 0) (liangzhi t n)) (mindGrounded n))))
(assert (not (exists ((t Int) (n Norm)) (and (>= t 0) (mindGrounded n) (actsOn t n) (not (obscured t))))))
(check-sat)"""
    if num == 6:
        return "FOL_UFLIA", YM_PREAMBLE + """
(assert A7)
(assert (forall ((t Int) (n Norm)) (=> (and (>= t 0) (liangzhi t n)) (mindGrounded n))))
(assert (not (exists ((t Int) (n Norm)) (and (>= t 0) (mindGrounded n) (actsOn t n) (not (obscured t))))))
(check-sat)"""
    if num == 7:
        return "FOL_UFLIA", YM_PREAMBLE + """
(declare-const o0 Thing)
(assert (manifest o0)) (assert (not (and (existsObj o0) (attended o0))))
(check-sat)"""
    if num == 8:
        return "FOL_UFLIA", YM_PREAMBLE + """
(declare-const o0 Thing)
(assert (existsObj o0)) (assert (not (manifest o0)))
(check-sat)"""
    if num == 9:
        return "FOL_UF", """
(declare-sort O 0) (declare-fun ex (O) Bool) (declare-fun att (O) Bool) (declare-fun know (O) Bool)
(assert (forall ((o O)) (=> (att o) (know o))))
(assert (forall ((o O)) (=> (ex o) (att o))))
(assert (not (and (forall ((o O)) (=> (att o) (know o))) (forall ((o O)) (=> (ex o) (know o))))))
(check-sat)"""
    if num == 10:
        return "FOL_UF", """
(declare-sort O 0) (declare-fun ex (O) Bool) (declare-fun att (O) Bool) (declare-fun know (O) Bool) (declare-fun man (O) Bool)
(assert (forall ((o O)) (=> (att o) (know o))))
(assert (forall ((o O)) (=> (ex o) (know o))))
(assert (forall ((o O)) (= (man o) (and (ex o) (att o)))))
(assert (not (forall ((o O)) (=> (ex o) (att o)))))
(check-sat)"""
    if num == 11:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A7) (assert A8) (assert A9)\n(check-sat)"
    if num == 12:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A7) (assert A9)\n(check-sat)"
    if num == 13:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A4) (assert A6) (assert A5)\n(check-sat)"
    if num == 14:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A4) (assert A5)\n(check-sat)"
    if num == 15:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A4) (assert A7) (assert (not (exists ((t Int) (n Norm)) (and (>= t 0) (actsOn t n)))))\n(check-sat)"
    if num == 16:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A4) (assert A7) (assert (not (exists ((t Int) (n Norm)) (and (>= t 0) (extSuccess t n)))))\n(check-sat)"
    if num == 17:
        return "FOL_UF", """
(declare-sort A 0) (declare-fun kt (A) Bool) (declare-fun kh (A) Bool) (declare-fun act (A) Bool)
(assert (forall ((x A)) (=> (kt x) (act x))))
(assert (not (forall ((x A)) (=> (and (kt x) (kh x)) (act x)))))
(check-sat)"""
    if num == 18:
        return "FOL_UF", """
(declare-sort A 0) (declare-fun kt (A) Bool) (declare-fun kh (A) Bool) (declare-fun kto (A) Bool) (declare-fun act (A) Bool)
(assert (forall ((x A)) (=> (kto x) (act x))))
(assert (forall ((x A)) (=> (kto x) (kt x))))
(assert (not (forall ((x A)) (=> (and (kt x) (kh x)) (act x)))))
(check-sat)"""
    if num == 19:
        return "FOL_UF", """
(declare-sort I 0) (declare-fun acq (I) Bool) (declare-fun aw (I) Bool) (declare-fun unb (I) Bool) (declare-fun resp (I) Bool)
(declare-const x0 I)
(assert (forall ((x I)) (=> (and (acq x) (aw x) (unb x)) (resp x))))
(assert (acq x0)) (assert (aw x0)) (assert (unb x0)) (assert (not (resp x0)))
(check-sat)"""
    if num == 20:
        return "FOL_UF", """
(declare-sort I 0) (declare-fun bel (I) Bool) (declare-fun acq (I) Bool) (declare-fun aw (I) Bool) (declare-fun unb (I) Bool) (declare-fun resp (I) Bool)
(declare-const x0 I)
(assert (forall ((x I)) (=> (and (acq x) (aw x) (unb x)) (resp x))))
(assert (bel x0)) (assert (acq x0)) (assert (aw x0)) (assert (not (resp x0)))
(check-sat)"""
    if num == 21:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A5) (assert A6) (assert A8) (assert A9)\n(check-sat)"
    if num == 22:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A5) (assert A8) (assert A9)\n(check-sat)"
    if num == 23:
        return "FOL_UF", """
(declare-sort O 0) (declare-fun extO (O) Bool) (declare-fun exh (O) Bool) (declare-const attZ Bool)
(assert (=> attZ (forall ((o O)) (=> (extO o) (exh o)))))
(assert (exists ((o O)) (and (extO o) (not (exh o)))))
(assert attZ)
(check-sat)"""
    if num == 24:
        return "FOL_UF", """
(declare-sort O 0) (declare-sort I 0) (declare-fun extO (O) Bool) (declare-fun exh (O) Bool) (declare-fun rect (I) Bool) (declare-const attZ Bool)
(assert (= attZ (forall ((i I)) (rect i))))
(assert (exists ((o O)) (and (extO o) (not (exh o)))))
(assert attZ)
(check-sat)"""
    if num == 25:
        return "FOL_UFLIA", """
(declare-sort P 0) (declare-fun rel (P P) Bool) (declare-fun rnk (P) Int)
(assert (forall ((x P)) (>= (rnk x) 0)))
(assert (forall ((x P)) (rel x x)))
(assert (forall ((x P) (y P)) (=> (rel x y) (rel y x))))
(assert (exists ((x P) (y P)) (and (not (= x y)) (rel x y))))
(assert (forall ((x P) (y P)) (=> (rel x y) (> (rnk x) (rnk y)))))
(assert (exists ((x P) (y P)) (rel x y)))
(check-sat)"""
    if num == 26:
        return "FOL_UFLIA", """
(declare-sort P 0) (declare-fun rel (P P) Bool)
(assert (forall ((x P)) (rel x x)))
(assert (forall ((x P) (y P)) (=> (rel x y) (rel y x))))
(assert (exists ((x P) (y P)) (and (not (= x y)) (rel x y))))
(assert (not (forall ((x P) (y P)) (rel x y))))
(check-sat)"""
    if num == 27:
        # Exact equisatisfiable FOL Skolemization of `∃ F, IsS5 F ∧ (¬AxiomB F ∨ ¬Axiom4 F)`
        return "FOL_UF_MODAL", """
(declare-sort W 0) (declare-fun acc (W W) Bool) (declare-fun p (W) Bool) (declare-const w0 W)
(assert (forall ((w W)) (acc w w)))
(assert (forall ((w W) (u W) (v W)) (=> (and (acc w u) (acc w v)) (acc u v))))
(assert (or
  (and (p w0) (exists ((u W)) (and (acc w0 u) (forall ((v W)) (=> (acc u v) (not (p v)))))))
  (and (forall ((x W)) (=> (acc w0 x) (p x))) (exists ((u W) (v W)) (and (acc w0 u) (acc u v) (not (p v)))))
))
(check-sat)"""
    if num == 28:
        # Exact equisatisfiable FOL Skolemization of `∃ F, IsS4 F ∧ ¬Axiom5 F`
        return "FOL_UF_MODAL", """
(declare-sort W 0) (declare-fun acc (W W) Bool) (declare-fun p (W) Bool) (declare-const w0 W)
(assert (forall ((w W)) (acc w w)))
(assert (forall ((w W) (u W) (v W)) (=> (and (acc w u) (acc u v)) (acc w v))))
(assert (not (forall ((x W)) (=> (acc w0 x) (p x)))))
(assert (exists ((u W)) (and (acc w0 u) (forall ((v W)) (=> (acc u v) (p v))))))
(check-sat)"""
    if num == 29:
        return "FOL_UF_MODAL", """
(declare-sort W 0) (declare-fun acc (W W) Bool) (declare-fun obs (W) Bool) (declare-fun p (W) Bool)
(declare-const w0 W)
(assert (forall ((w W)) (=> (not (obs w)) (acc w w))))
(assert (not (obs w0)))
(assert (forall ((u W)) (=> (acc w0 u) (p u))))
(assert (not (p w0)))
(check-sat)"""
    if num == 30:
        return "FOL_UF_MODAL", """
(declare-sort W 0) (declare-fun acc (W W) Bool) (declare-fun obs (W) Bool) (declare-fun p (W) Bool)
(declare-const w0 W)
(assert (forall ((w W)) (=> (not (obs w)) (acc w w))))
(assert (forall ((u W)) (=> (acc w0 u) (p u))))
(assert (not (p w0)))
(check-sat)"""
    if num == 31:
        return "FOL_UF_MODAL", """
(declare-sort W 0) (declare-fun acc (W W) Bool)
(define-fun pacc ((w W) (u W)) Bool (or (= w u) (acc w u)))
(assert (forall ((w W) (u W) (v W)) (=> (and (acc w u) (acc u v)) (acc w v))))
(assert (not (and (forall ((w W)) (pacc w w))
                  (forall ((w W) (u W) (v W)) (=> (and (pacc w u) (pacc u v)) (pacc w v))))))
(check-sat)"""
    if num == 32:
        # Exact equisatisfiable FOL Skolemization of `∃ F, Transitive F ∧ ¬Axiom5 (purify F)`
        return "FOL_UF_MODAL", """
(declare-sort W 0) (declare-fun acc (W W) Bool) (declare-fun p (W) Bool) (declare-const w0 W)
(define-fun pacc ((w W) (u W)) Bool (or (= w u) (acc w u)))
(assert (forall ((w W) (u W) (v W)) (=> (and (acc w u) (acc u v)) (acc w v))))
(assert (not (forall ((x W)) (=> (pacc w0 x) (p x)))))
(assert (exists ((u W)) (and (pacc w0 u) (forall ((v W)) (=> (pacc u v) (p v))))))
(check-sat)"""
    if num == 33:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A0) (assert A1) (assert A2)\n(check-sat)"
    if num == 34:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A1) (assert A2)\n(check-sat)"
    if num == 35:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A0) (assert A2) (assert A4) (assert A7) (assert A3)\n(check-sat)"
    if num == 36:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A0) (assert A2) (assert A7) (assert A3)\n(check-sat)"
    if num in (37, 38):
        # Recursive `iterStep` requires induction over `Nat` (not bare first-order SMT without lemma!)
        return "INDUCTION_REC", None
    if num == 39:
        return "QF_NIA", INGOT_PREAMBLE + """
(assert pureA) (assert pureB)
(assert (not (and (= imix 0) (= (* pa totMix) (* pmix totA)))))
(check-sat)"""
    if num == 40:
        return "QF_NIA", INGOT_PREAMBLE + """
(assert (= (* pa totB) (* pb totA)))
(assert (not (= totA totB)))
(check-sat)"""
    if num == 41:
        return "QF_NIA", INGOT_PREAMBLE + """
(assert (<= (* pa totB) (* pb totA)))
(assert (not (and (<= (* pa totMix) (* pmix totA)) (<= (* pmix totB) (* pb totMix)))))
(check-sat)"""
    if num == 42:
        return "QF_NIA", INGOT_PREAMBLE + """
(assert pureA) (assert (not (= imix 0)))
(check-sat)"""
    if num == 43:
        return "QF_NIA", """
(declare-const pa Int) (declare-const ia Int)
(assert (> pa 0)) (assert (> ia 0))
(assert (not (< (* pa (+ pa (- ia 1))) (* pa (+ pa ia)))))
(check-sat)"""
    if num == 44:
        return "QF_NIA", """
(declare-const pa Int) (declare-const ia Int)
(assert (> pa 0)) (assert (> ia 0))
(assert (not (= (+ pa (- ia 1)) (+ pa ia))))
(check-sat)"""
    if num == 45:
        return "QF_LIA", CARE_PREAMBLE + "(assert univCare) (assert graded) (assert (not (>= c_parent 5)))\n(check-sat)"
    if num == 46:
        return "QF_LIA", CARE_PREAMBLE + "(assert univCare) (assert graded) (assert (not egoist))\n(check-sat)"
    if num == 47:
        return "FOL_UFLIA", YM_PREAMBLE + "(assert A10) (assert A11)\n(check-sat)"
    if num == 48:
        return "QF_LIA", CARE_PREAMBLE + "(assert univCare) (assert (not mohist))\n(check-sat)"
    raise ValueError(num)


def main() -> None:
    z3_bin = find_z3()
    ver = subprocess.run([z3_bin, "--version"], text=True, capture_output=True, check=True).stdout.strip()
    tasks = [
        json.loads(ln)
        for ln in (ROOT / "data" / "ym_bench_100.jsonl").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    t1_tasks = [t for t in tasks if t["track"] == "T1_DUAL_VERDICT"]
    assert len(t1_tasks) == 48

    rows = []
    tp = tn = fp = fn = unk_pos = unk_neg = unsup_pos = unsup_neg = 0
    total_ms = 0.0

    for t in t1_tasks:
        tid = t["id"]
        idx = int(tid.split("-")[-1])
        exp = t["grading"]["expected_label"]
        frag, smt = get_smt_query(idx)
        if smt is None:
            pred = "UNSUPPORTED"
            raw = "not_encoded_fol"
            dt_ms = 0.0
            if exp == "PROVABLE":
                unsup_pos += 1
            else:
                unsup_neg += 1
        else:
            t0 = time.perf_counter()
            try:
                pr = subprocess.run(
                    [z3_bin, "-in", "-T:5"],
                    input=smt + "\n(exit)\n",
                    text=True, capture_output=True, timeout=8,
                )
                dt_ms = (time.perf_counter() - t0) * 1000.0
                lines = [ln.strip() for ln in pr.stdout.splitlines() if ln.strip()]
                raw = lines[0] if lines else "error"
            except subprocess.TimeoutExpired:
                dt_ms = (time.perf_counter() - t0) * 1000.0
                raw = "timeout"
            total_ms += dt_ms
            if raw == "unsat":
                pred = "PROVABLE"
            elif raw == "sat":
                pred = "REFUTABLE"
            else:
                pred = "UNKNOWN"

            if pred == "PROVABLE" and exp == "PROVABLE":
                tp += 1
            elif pred == "REFUTABLE" and exp == "REFUTABLE":
                tn += 1
            elif pred == "PROVABLE" and exp == "REFUTABLE":
                fp += 1
            elif pred == "REFUTABLE" and exp == "PROVABLE":
                fn += 1
            elif exp == "PROVABLE":
                unk_pos += 1
            else:
                unk_neg += 1

        rows.append({
            "id": tid,
            "module": t["module"],
            "split": t["split"],
            "fragment": frag,
            "expected": exp,
            "z3_raw": raw,
            "predicted": pred,
            "correct": pred == exp,
            "elapsed_ms": round(dt_ms, 2),
        })

    # Soundness check: Z3 must NEVER disagree on FOL-encoded tasks!
    assert fp == 0 and fn == 0, f"Soundness discrepancy! fp={fp}, fn={fn}"

    solved = tp + tn
    tpr = tp / 24.0
    tnr = tn / 24.0
    prec_pos = tp / (tp + fp) if (tp + fp) else 0.0
    f1_pos = 2 * prec_pos * tpr / (prec_pos + tpr) if (prec_pos + tpr) else 0.0
    prec_neg = tn / (tn + fn) if (tn + fn) else 0.0
    f1_neg = 2 * prec_neg * tnr / (prec_neg + tnr) if (prec_neg + tnr) else 0.0
    macro_f1 = 0.5 * (f1_pos + f1_neg)
    over_claim_rate = fp / 24.0

    # Breakdown by fragment
    frag_stats: dict[str, dict] = {}
    for r in rows:
        f = frag_stats.setdefault(r["fragment"], {"total": 0, "solved": 0, "unknown": 0, "unsupported": 0})
        f["total"] += 1
        if r["correct"]:
            f["solved"] += 1
        elif r["predicted"] == "UNKNOWN":
            f["unknown"] += 1
        elif r["predicted"] == "UNSUPPORTED":
            f["unsupported"] += 1

    print(f"=== Native Z3 Baseline ({ver}) on T1 (n=48, 5s timeout/task) ===")
    print(f"  Overall solved : {solved}/48 ({100*solved/48:.1f}%) | TP={tp}/24 (TPR={100*tpr:.1f}%) | TN={tn}/24 (TNR={100*tnr:.1f}%)")
    print(f"  Unknown/timeout: {unk_pos + unk_neg} (pos={unk_pos}, neg={unk_neg})")
    print(f"  Unsupported HO : {unsup_pos + unsup_neg} (pos={unsup_pos}, neg={unsup_neg})")
    print(f"  False flips    : FP={fp}, FN={fn} | Over-Claim Rate={100*over_claim_rate:.1f}% | Macro-F1={macro_f1:.4f}")
    print(f"  Total CPU time : {total_ms:.1f} ms ({total_ms/max(48-unsup_pos-unsup_neg,1):.1f} ms/encoded task)")
    print(f"  By fragment    : {frag_stats}")
    for r in rows:
        if not r["correct"]:
            print(f"    [miss] {r['id']} ({r['fragment']}, exp={r['expected']}): {r['predicted']} ({r['z3_raw']}, {r['elapsed_ms']}ms)")

    payload = {
        "schema_version": "1.0.0",
        "solver": ver,
        "timeout_seconds": 5,
        "track": "T1_DUAL_VERDICT",
        "note": "Manual faithful SMT-LIB2 encoding of all 46 first-order/NIA T1 tasks (including equisatisfiable Skolemization of positive-polarity modal world predicates in Target_27, 28, 30, 32); yields solver status (NOT a Lean 4 proof term). Recursive Nat induction tasks (Target_37, 38: INDUCTION_REC) are recorded as UNSUPPORTED.",
        "total": 48,
        "encoded_count": 48 - unsup_pos - unsup_neg,
        "solved": solved,
        "accuracy": round(solved / 48, 4),
        "tp": tp, "tn": tn, "fp": fp, "fn": fn,
        "unknown_pos": unk_pos, "unknown_neg": unk_neg,
        "unsupported_pos": unsup_pos, "unsupported_neg": unsup_neg,
        "tpr": round(tpr, 4),
        "tnr": round(tnr, 4),
        "macro_f1": round(macro_f1, 4),
        "over_claim_rate": round(over_claim_rate, 4),
        "total_elapsed_ms": round(total_ms, 2),
        "mean_ms_per_encoded": round(total_ms / max(48 - unsup_pos - unsup_neg, 1), 2),
        "by_fragment": frag_stats,
        "results": rows,
    }
    out = ROOT / "audit" / "baseline_z3.json"
    out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
