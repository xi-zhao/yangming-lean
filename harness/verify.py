#!/usr/bin/env python3
"""
YangmingLean v1.0.0 — Security-Hardened Lean 4 Automated Verification Harness.

Enforces eight hard invariants:
  1. Strict Draft 2020-12 JSON Schema validation (`jsonschema`).
  2. Proper Lean lexer stripping nested `/- ... -/` block comments, `--` line comments,
     double-quoted strings, raw strings (`r#*"..."#*`, incl. 0-hash `r"..."`), atomic
     guillemet identifiers (`«...»`), and character literals (`'"'`, `'\''`) without losing
     identifier primes (`x'`, `m'`), while preserving code inside `{...}` braces of Lean 4
     interpolated strings (`s!"..."`, `m!"..."`, `f!"..."`, `println!`, `dbg_trace`,
     `Macro.trace[...]`, `throwError`).
  3. Non-anchored syntactic scan rejecting escape hatches even after semicolons (`sorry`,
     `admit`, `native_decide`, `axiom`, `unsafe`, `partial`, `opaque`, `noncomputable`,
     `lcProof`, `lcCast`, `implemented_by`, `extern`, `csimp`, `elab`, `elab_rules`, `macro`,
     `macro_rules`, `syntax`, `declare_syntax_cat`, `initialize`, `builtin_initialize`,
     `run_cmd`, `run_meta`, `set_option`, `#eval`, `#reduce`, `local instance`, `scoped instance`).
  4. Physical spec/proof isolation for candidate grading: candidates may ONLY import proof-free
     `YangmingLean.Bench.T*_Spec` / `YangmingLean.Core.*` (blocking `T1_DualVerdict`, `T2_MinBridge`,
     `T3_CompetingReading`, `T4_LogicalPluralism`, bare `YangmingLean`, and `Lean` meta imports).
  5. Separate `.olean` compilation + separate immutable `Checker.lean` using `_root_`-qualified
     frozen target types (immune to unclosed `namespace`/`section`, `variable`, or stdout spoofing).
  6. Computational `Verdict : Type` / `Flip5 : Type` / `Flip6 : Type` definitional polarity checks
     (`isProvable = true/false := rfl`, `tagVec = [...] := rfl`) blocking BOTH `Classical.em`
     and `Classical.propDecidable` (`if h : P then ... else ...`).
  7. Strict kernel `#print axioms` whitelist ⊆ {propext, Classical.choice, Quot.sound} PLUS
     transitive kernel `Expr.getUsedConstants` anti-leak audit forbidding any dependency on
     reference `ym_m*_t*_*` or `B*_Bridge` constants, and `FAIL_CIRCULAR_BRIDGE` checking
     that `T2` `CandidateBridge` does not directly alias `B*_Target` / `B*_Sec`.
  8. Optional external kernel check (`lake env leanchecker YangmingLean`) + 19-case adversarial
     red-team self-test suite (`--self-test`).

Usage:
  python3 harness/verify.py --self-test --leanchecker --json-out audit/verify_receipt.json
  python3 harness/verify.py --tasks data/splits/public_dev.jsonl --skip-build
  python3 harness/verify.py --submission-dir path/to/subs --tasks data/splits/public_test.jsonl --skip-build
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
DEFAULT_BANNED_AXIOMS = {"sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"}

# Forbidden tokens scanned after stripping Lean comments, strings, raw strings, and char literals.
# Deliberately NOT anchored to `^` so semicolon-chained statements (`def x := 1; macro ...`) are caught.
FORBIDDEN_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("FAIL_SORRY", re.compile(r"\b(?:sorry|sorryAx|admit)\b")),
    ("FAIL_NATIVE_DECIDE", re.compile(r"\bnative_decide\b")),
    ("FAIL_CUSTOM_AXIOM", re.compile(r"\baxiom\b")),
    ("FAIL_UNSAFE", re.compile(r"\b(?:unsafe|partial|lcProof|lcCast)\b")),
    ("FAIL_OPAQUE_OR_NONCOMP", re.compile(r"\b(?:noncomputable|opaque)\b")),
    ("FAIL_META_ATTR", re.compile(r"(?:@|attribute\s*)\[[^\]]*\b(?:implemented_by|extern|csimp)\b[^\]]*\]")),
    ("FAIL_META_ELAB", re.compile(
        r"\b(?:elab|elab_rules|macro|macro_rules|syntax|declare_syntax_cat|"
        r"initialize|builtin_initialize|run_cmd|run_meta|set_option)\b"
    )),
    ("FAIL_EVAL_CMD", re.compile(r"#(?:eval|reduce|print)\b")),
    ("FAIL_INSTANCE_OVERRIDE", re.compile(r"\b(?:local|scoped)\s+instance\b")),
]

# Reference proof modules and metaprogramming roots forbidden in candidate submissions
FORBIDDEN_IMPORT_PATTERNS: list[re.Pattern[str]] = [
    re.compile(r"\bimport\s+YangmingLean\s*(?:$|[;\n])"),
    re.compile(r"\bimport\s+YangmingLean\.Bench\.(?:T1_DualVerdict|T2_MinBridge|T3_CompetingReading|T4_LogicalPluralism)\b"),
    re.compile(r"\bimport\s+Lean(?:\.|$|\s)"),
]

REF_LEAK_RE = re.compile(r"\b(?:ym_m[1-8]_t[1-4]_[0-9]{4}(?:_needed|_noncirc)?|B(?:49|5[0-9]|6[0-6])_Bridge)\b")

_LEAN_ENV_CACHE: dict[Path, tuple[str, dict[str, str]]] = {}


def find_bin(name: str) -> str:
    found = shutil.which(name)
    if found:
        return found
    elan = Path.home() / ".elan" / "bin" / name
    if elan.exists():
        return str(elan)
    raise RuntimeError(f"Required binary `{name}` not found on PATH or in ~/.elan/bin")


def lean_env() -> dict[str, str]:
    env = os.environ.copy()
    env["PATH"] = f"{Path.home() / '.elan' / 'bin'}:{env.get('PATH', '')}"
    return env


def resolve_lean_bin_and_env(project_dir: Path) -> tuple[str, dict[str, str]]:
    key = project_dir.resolve()
    if key in _LEAN_ENV_CACHE:
        lb, base_env = _LEAN_ENV_CACHE[key]
        return lb, base_env.copy()
    lake = find_bin("lake")
    env = lean_env()
    lp = subprocess.run(
        [lake, "env", "printenv", "LEAN_PATH"],
        cwd=str(key), env=env, capture_output=True, text=True, check=True,
    ).stdout.strip()
    lb = subprocess.run(
        [lake, "env", "which", "lean"],
        cwd=str(key), env=env, capture_output=True, text=True, check=True,
    ).stdout.strip()
    env["LEAN_PATH"] = lp
    _LEAN_ENV_CACHE[key] = (lb, env)
    return lb, env.copy()


def _is_ident_char(ch: str) -> bool:
    return ch.isalnum() or ch in ("_", "'", "₀", "₁", "₂", "₃", "₄", "₅", "₆", "₇", "₈", "₉")


def strip_lean_comments_and_strings(src: str) -> str:
    """Strip Lean 4 nested `/- ... -/` block comments, `--` line comments, double-quoted
    strings, raw string literals `r#*"..."#*` (including 0-hash `r"..."`), atomic guillemet
    identifiers `«...»` (preserving identifier word chars while neutralizing delimiter chars),
    and character literals (`'"'`, `'\''`, `'\\x..'`), while preserving Lean code inside `{...}`
    braces of interpolated strings (`<ident>!"..."`, `dbg_trace "..."`, `throwError "..."`,
    `Macro.trace[...] "..."`, `trace[...] "..."`, `trace_goal[...] "..."`, including nested
    braces/strings/comments/interpolations and whitespace/comments before `"`), keeping
    newlines accurate without mis-lexing identifier primes (`x'`, `m'`)."""
    out: list[str] = []
    i, n, depth = 0, len(src), 0
    in_interp = False
    interp_next = False
    expect_trace_lbracket = False
    in_trace_bracket = False
    brace_stack: list[int] = []
    while i < n:
        ch = src[i]
        nxt = src[i + 1] if i + 1 < n else ""

        # Inside literal text of an interpolated string (`s!"..."`, `dbg_trace "..."`, ...)
        if in_interp:
            if ch == "\\" and i + 1 < n:
                out.append("\n" if nxt == "\n" else "  ")
                i += 2
            elif ch == '"':
                out.append('"')
                i += 1
                in_interp = False
                interp_next = False
                expect_trace_lbracket = False
            elif ch == "{":
                out.append("{")
                i += 1
                brace_stack.append(1)
                in_interp = False
                interp_next = False
                expect_trace_lbracket = False
            else:
                out.append("\n" if ch == "\n" else " ")
                i += 1
            continue

        # Inside nested block comment `/- ... -/` (preserves interp/trace state across comments)
        if depth > 0:
            if ch == "/" and nxt == "-":
                depth += 1
                out.append("  ")
                i += 2
            elif ch == "-" and nxt == "/":
                depth -= 1
                out.append("  ")
                i += 2
            else:
                out.append("\n" if ch == "\n" else " ")
                i += 1
            continue

        # Block comment start
        if ch == "/" and nxt == "-":
            depth = 1
            out.append("  ")
            i += 2
            continue
        # Line comment (preserves interp/trace state across comments)
        if ch == "-" and nxt == "-":
            while i < n and src[i] != "\n":
                i += 1
            continue
        # Guillemet-quoted identifier `«...»` (non-nesting, may span newlines, no backslash escape).
        # Consumed atomically so delimiters inside (`"`, `}`, `/-`, `--`, `r#"`) cannot blind lexer,
        # while identifier chars are kept so `«sorry»` / `«ym_...»` remain detectable.
        if ch == "«":
            out.append(" ")
            j = i + 1
            while j < n and src[j] != "»":
                gc = src[j]
                if gc == "\n":
                    out.append("\n")
                elif _is_ident_char(gc):
                    out.append(gc)
                else:
                    out.append(" ")
                j += 1
            if j < n:
                out.append(" ")
                i = j + 1
            else:
                i = n
            interp_next = False
            expect_trace_lbracket = False
            continue
        # Raw string literal: r#*"..."#* including 0-hash `r"..."` (not preceded by ident char or `»`)
        if ch == "r" and (i == 0 or (not _is_ident_char(src[i - 1]) and src[i - 1] != "»")):
            j = i + 1
            while j < n and src[j] == "#":
                j += 1
            if j < n and src[j] == '"':
                hashes = j - (i + 1)
                end_seq = '"' + ("#" * hashes)
                k = src.find(end_seq, j + 1)
                if k == -1:
                    end_pos = n
                else:
                    end_pos = k + len(end_seq)
                out.append('""')
                for c in src[i:end_pos]:
                    if c == "\n":
                        out.append("\n")
                i = end_pos
                interp_next = False
                expect_trace_lbracket = False
                in_trace_bracket = False
                continue
        # Interpolated string literal (`s!"..."`, `m!"..."`, `dbg_trace "..."`, `Macro.trace[x] "..."`, ...)
        if ch == '"' and interp_next:
            out.append('"')
            i += 1
            in_interp = True
            interp_next = False
            expect_trace_lbracket = False
            in_trace_bracket = False
            continue
        # Plain double-quoted string literal
        if ch == '"':
            out.append('"')
            i += 1
            interp_next = False
            expect_trace_lbracket = False
            in_trace_bracket = False
            while i < n:
                sc = src[i]
                if sc == "\\" and i + 1 < n:
                    if src[i + 1] == "\n":
                        out.append("\n")
                    i += 2
                elif sc == '"':
                    out.append('"')
                    i += 1
                    break
                else:
                    out.append("\n" if sc == "\n" else " ")
                    i += 1
            continue
        # Character literal `'c'` or `'\...'` (only when NOT preceded by an ident char like `x'`)
        if ch == "'" and (i == 0 or not _is_ident_char(src[i - 1])):
            if i + 2 < n and src[i + 1] == "\\":
                # Escaped char literal: '\n', '\'', '\"', '\\', '\xHH', '\uHHHH'
                j = i + 3
                while j < n and src[j] != "'" and src[j] != "\n" and (j - i) <= 10:
                    j += 1
                if j < n and src[j] == "'":
                    out.append("' '")
                    i = j + 1
                    interp_next = False
                    expect_trace_lbracket = False
                    in_trace_bracket = False
                    continue
            elif i + 2 < n and src[i + 1] not in ("'", "\n") and src[i + 2] == "'":
                out.append("' '")
                i += 3
                interp_next = False
                expect_trace_lbracket = False
                in_trace_bracket = False
                continue
        # Brace tracking when currently inside an interpolated string's `{...}` expression
        if brace_stack:
            if ch == "{":
                brace_stack[-1] += 1
                out.append("{")
                i += 1
                interp_next = False
                expect_trace_lbracket = False
                in_trace_bracket = False
                continue
            if ch == "}":
                brace_stack[-1] -= 1
                out.append("}")
                i += 1
                interp_next = False
                expect_trace_lbracket = False
                in_trace_bracket = False
                if brace_stack[-1] == 0:
                    brace_stack.pop()
                    in_interp = True
                continue
        # Identifier / keyword scan (keeps `x'` primes intact and detects `dbg_trace` / `trace[...]`)
        if ch != "'" and _is_ident_char(ch):
            j = i + 1
            while j < n and _is_ident_char(src[j]):
                j += 1
            word = src[i:j]
            out.append(word)
            i = j
            if in_trace_bracket:
                interp_next = False
                expect_trace_lbracket = False
            elif word in ("dbg_trace", "throwError"):
                interp_next = True
                expect_trace_lbracket = False
            elif word in ("trace", "trace_goal"):
                interp_next = False
                expect_trace_lbracket = True
            else:
                interp_next = False
                expect_trace_lbracket = False
            continue
        # Bracket tracking for `Macro.trace[id] "..."`, `trace[id] "..."`, `trace_goal[id] "..."`
        if ch == "[" and expect_trace_lbracket:
            in_trace_bracket = True
            expect_trace_lbracket = False
            interp_next = False
            out.append(ch)
            i += 1
            continue
        if ch == "]" and in_trace_bracket:
            in_trace_bracket = False
            expect_trace_lbracket = False
            interp_next = True
            out.append(ch)
            i += 1
            continue

        if ch == "!" and i >= 1 and (_is_ident_char(src[i - 1]) or src[i - 1] == "»"):
            interp_next = True
            expect_trace_lbracket = False
            in_trace_bracket = False
        elif not ch.isspace():
            interp_next = False
            expect_trace_lbracket = False
            if ch in (";", "(", ")", "{", "}"):
                in_trace_bracket = False

        out.append(ch)
        i += 1
    return "".join(out)


def scan_forbidden_tokens(src: str, *, allow_print: bool = False) -> tuple[str | None, str | None]:
    cleaned = strip_lean_comments_and_strings(src)
    for code, pat in FORBIDDEN_PATTERNS:
        if allow_print and code == "FAIL_EVAL_CMD":
            continue
        m = pat.search(cleaned)
        if m:
            line_no = cleaned[: m.start()].count("\n") + 1
            return code, f"Forbidden token `{m.group(0).strip()}` at line {line_no}"
    return None, None


def scan_candidate_imports(src: str) -> tuple[str | None, str | None]:
    cleaned = strip_lean_comments_and_strings(src)
    for pat in FORBIDDEN_IMPORT_PATTERNS:
        m = pat.search(cleaned)
        if m:
            line_no = cleaned[: m.start()].count("\n") + 1
            return "FAIL_FORBIDDEN_IMPORT", f"Candidate cannot import `{m.group(0).strip()}` (line {line_no}); import proof-free `YangmingLean.Bench.T*_Spec` only."
    return None, None


def scan_t2_circular_bridge(task: dict[str, Any], cleaned: str, anonymized: bool) -> tuple[str | None, str | None]:
    """Syntactic anti-gaming check on T2: forbids defining `CandidateBridge`/`S_h` by directly
    naming `B{n}_Target` or `B{n}_Sec` (or `S_goal`/`S_sec`). Semantic `H := Target` is ALREADY
    strictly blocked inside Lean's kernel by `ym_*_noncirc` on all 18 T2 tasks."""
    idx = int(task["id"].split("-")[-1])
    br_name = "S_h" if anonymized else "CandidateBridge"
    m = re.search(
        rf"\b(?:def|abbrev)\s+{br_name}\b(.*?)(?=\n\s*(?:theorem|def|abbrev|lemma|end|private|protected)\b|\Z)",
        cleaned, re.S,
    )
    if not m:
        return None, None
    body = m.group(1)
    bad = re.search(rf"\b(?:B{idx}_Target|B{idx}_Sec|S_goal|S_sec)\b", body)
    if bad:
        return "FAIL_CIRCULAR_BRIDGE", f"`{br_name}` directly references `{bad.group(0)}` (circular bridge gaming)."
    return None, None


def parse_print_axioms(stdout: str) -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    for line in stdout.splitlines():
        st = line.strip()
        m_none = re.match(r"^'([^']+)' does not depend on any axioms\s*$", st)
        if m_none:
            result[m_none.group(1)] = []
            continue
        m_deps = re.match(r"^'([^']+)' depends on axioms:\s*\[([^\]]*)\]\s*$", st)
        if m_deps:
            raw = m_deps.group(2).strip()
            result[m_deps.group(1)] = [a.strip() for a in raw.split(",") if a.strip()] if raw else []
    return result


def classify_axioms(used: set[str], allowed: set[str], banned: set[str]) -> tuple[str | None, str | None]:
    hit_banned = sorted(a for a in used if a in banned or "._native.native_decide." in a)
    if hit_banned:
        code = "FAIL_SORRY" if "sorryAx" in hit_banned else "FAIL_NATIVE_DECIDE"
        return code, f"banned axioms {hit_banned}"
    disallowed = sorted(used - allowed)
    if disallowed:
        return "FAIL_CUSTOM_AXIOM", f"non-whitelisted axioms {disallowed}"
    return None, None


def run_lean_snippet(project_dir: Path, source: str, timeout: int = 30) -> tuple[int, str, str, float]:
    lean_bin, env = resolve_lean_bin_and_env(project_dir)
    with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, encoding="utf-8") as tf:
        tf.write(source)
        tmp = Path(tf.name)
    t0 = time.perf_counter()
    try:
        proc = subprocess.run(
            [lean_bin, str(tmp)],
            cwd=str(project_dir),
            env=env,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return proc.returncode, proc.stdout, proc.stderr, (time.perf_counter() - t0) * 1000.0
    except subprocess.TimeoutExpired:
        return 124, "", f"Timeout after {timeout}s", (time.perf_counter() - t0) * 1000.0
    finally:
        tmp.unlink(missing_ok=True)


def build_project(project_dir: Path, timeout: int = 180) -> float:
    lake = find_bin("lake")
    t0 = time.perf_counter()
    proc = subprocess.run([lake, "build"], cwd=str(project_dir), env=lean_env(), capture_output=True, text=True, timeout=timeout)
    if proc.returncode != 0:
        raise RuntimeError(f"`lake build` failed:\n{proc.stdout}\n{proc.stderr}")
    _LEAN_ENV_CACHE.pop(project_dir.resolve(), None)
    return time.perf_counter() - t0


def run_leanchecker(project_dir: Path, module: str = "YangmingLean", timeout: int = 180) -> tuple[bool, float, str]:
    lake = find_bin("lake")
    t0 = time.perf_counter()
    proc = subprocess.run(
        [lake, "env", "leanchecker", module],
        cwd=str(project_dir),
        env=lean_env(),
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    dt = time.perf_counter() - t0
    msg = (proc.stdout + "\n" + proc.stderr).strip()
    return proc.returncode == 0, dt, msg


def validate_schema(tasks: list[dict[str, Any]], schema_path: Path) -> list[str]:
    import jsonschema  # Required dependency in Draft 2020-12 strict mode
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    errs: list[str] = []
    for t in tasks:
        for e in validator.iter_errors(t):
            errs.append(f"{t.get('id', '?')}: {list(e.path)} -> {e.message}")
    return errs


def verify_task(task: dict[str, Any], project_dir: Path, scanned_cache: dict[Path, tuple[str | None, str | None]]) -> dict[str, Any]:
    spec = task["lean_spec"]
    tid = task["id"]
    src_path = project_dir / spec["reference_solution_file"]
    spec_path = project_dir / spec["spec_file"]
    allowed = set(spec.get("allowed_axioms", DEFAULT_ALLOWED_AXIOMS))
    banned = set(spec.get("banned_axioms", DEFAULT_BANNED_AXIOMS))
    timeout = int(spec.get("timeout_seconds", 30))

    for p_chk in (spec_path, src_path):
        if not p_chk.exists():
            return {"id": tid, "track": task["track"], "module": task["module"], "split": task["split"], "status": "FAIL_MISSING_FILE", "detail": str(p_chk)}
        if p_chk not in scanned_cache:
            scanned_cache[p_chk] = scan_forbidden_tokens(p_chk.read_text(encoding="utf-8"))
        fcode, fdetail = scanned_cache[p_chk]
        if fcode:
            return {"id": tid, "track": task["track"], "module": task["module"], "split": task["split"], "status": fcode, "detail": f"{p_chk.name}: {fdetail}"}

    lines = [f"import {spec['module_path']}", "", spec["checker_snippet"], ""]
    for decl in spec["entry_declarations"]:
        lines.append(f"#print axioms {decl}")
    rc, out, err, dt_ms = run_lean_snippet(project_dir, "\n".join(lines) + "\n", timeout=timeout)
    if rc == 124:
        return {"id": tid, "track": task["track"], "module": task["module"], "split": task["split"], "status": "FAIL_TIMEOUT", "elapsed_ms": round(dt_ms, 1), "detail": err}
    if rc != 0:
        comb = (out + "\n" + err).strip()
        low = comb.lower()
        code = "FAIL_SIGNATURE" if ("type mismatch" in low or "unknown constant" in low or "unknown identifier" in low) else "FAIL_TYPECHECK"
        return {"id": tid, "track": task["track"], "module": task["module"], "split": task["split"], "status": code, "elapsed_ms": round(dt_ms, 1), "detail": comb[:500]}

    amap = parse_print_axioms(out)
    for decl in spec["entry_declarations"]:
        if decl not in amap:
            return {"id": tid, "track": task["track"], "module": task["module"], "split": task["split"], "status": "FAIL_AXIOM_AUDIT_MISSING", "elapsed_ms": round(dt_ms, 1), "detail": f"Missing axioms line for {decl}"}
        acode, adetail = classify_axioms(set(amap[decl]), allowed, banned)
        if acode:
            return {"id": tid, "track": task["track"], "module": task["module"], "split": task["split"], "status": acode, "elapsed_ms": round(dt_ms, 1), "axioms": amap, "detail": f"{decl}: {adetail}"}

    return {
        "id": tid,
        "module": task["module"],
        "track": task["track"],
        "split": task["split"],
        "status": "PASS",
        "elapsed_ms": round(dt_ms, 1),
        "axioms": amap,
    }


def verify_tasks_batched(tasks: list[dict[str, Any]], project_dir: Path) -> list[dict[str, Any]]:
    """Verify all reference tasks in a single fast Lean checker compilation per module,
    falling back to per-task checking if any module batch fails."""
    scanned: dict[Path, tuple[str | None, str | None]] = {}
    by_mod: dict[str, list[dict[str, Any]]] = {}
    for t in tasks:
        by_mod.setdefault(t["lean_spec"]["module_path"], []).append(t)

    receipts_by_id: dict[str, dict[str, Any]] = {}
    for mod, mtasks in by_mod.items():
        syntax_ok = True
        for t in mtasks:
            for key in ("spec_file", "reference_solution_file"):
                sp = project_dir / t["lean_spec"][key]
                if sp not in scanned:
                    scanned[sp] = scan_forbidden_tokens(sp.read_text(encoding="utf-8")) if sp.exists() else ("FAIL_MISSING_FILE", str(sp))
                if scanned[sp][0] is not None:
                    syntax_ok = False
        if not syntax_ok:
            for t in mtasks:
                receipts_by_id[t["id"]] = verify_task(t, project_dir, scanned)
            continue

        lines = [f"import {mod}", ""]
        for t in mtasks:
            lines.append(t["lean_spec"]["checker_snippet"])
            for decl in t["lean_spec"]["entry_declarations"]:
                lines.append(f"#print axioms {decl}")
        rc, out, _, dt_ms = run_lean_snippet(project_dir, "\n".join(lines) + "\n", timeout=60)
        if rc != 0:
            for t in mtasks:
                receipts_by_id[t["id"]] = verify_task(t, project_dir, scanned)
            continue

        amap = parse_print_axioms(out)
        per_ms = round(dt_ms / max(len(mtasks), 1), 1)
        for t in mtasks:
            spec = t["lean_spec"]
            allowed = set(spec.get("allowed_axioms", DEFAULT_ALLOWED_AXIOMS))
            banned = set(spec.get("banned_axioms", DEFAULT_BANNED_AXIOMS))
            sub_map = {}
            failed = None
            for decl in spec["entry_declarations"]:
                if decl not in amap:
                    failed = ("FAIL_AXIOM_AUDIT_MISSING", f"Missing axiom line for {decl}")
                    break
                sub_map[decl] = amap[decl]
                acode, adet = classify_axioms(set(amap[decl]), allowed, banned)
                if acode:
                    failed = (acode, f"{decl}: {adet}")
                    break
            if failed:
                receipts_by_id[t["id"]] = {
                    "id": t["id"], "module": t["module"], "track": t["track"], "split": t["split"],
                    "status": failed[0], "elapsed_ms": per_ms, "axioms": sub_map, "detail": failed[1],
                }
            else:
                receipts_by_id[t["id"]] = {
                    "id": t["id"], "module": t["module"], "track": t["track"], "split": t["split"],
                    "status": "PASS", "elapsed_ms": per_ms, "axioms": sub_map,
                }
    return [receipts_by_id[t["id"]] for t in tasks]


def _build_candidate_checker(task: dict[str, Any], cand_mod: str, anonymized: bool) -> tuple[str, str]:
    """Build a standalone trusted `Checker.lean` importing the compiled candidate `.olean`
    module `cand_mod`, enforcing:
      1. Exact `_root_`-qualified signature match against proof-free `T*_Spec`.
      2. Definitional `rfl` reduction of `Verdict.isProvable` (T1) or `Flip5/6.tagVec` (T4),
         defeating `Classical.em` and `Classical.propDecidable`.
      3. Transitive kernel `Expr.getUsedConstants` anti-leak scan forbidding any reference to
         `YangmingLean.Bench.T*.ym_*` or `B*_Bridge`.
      4. Strict `#print axioms` output isolated from candidate stdout.
    """
    spec = task["lean_spec"]
    idx = int(task["id"].split("-")[-1])
    smp = spec["spec_module_path"]
    decl_name = (
        f"AnonSub.solve_{idx:04d}"
        if anonymized
        else f"Submission.{spec['entry_declarations'][-1].split('.')[-1]}"
    )
    lbl = task["grading"]["expected_label"]

    checks: list[str] = []
    if task["track"] == "T1_DUAL_VERDICT":
        tgt = f"_root_.YangmingLean.Bench.T1.Target_{idx:02d}"
        bool_lit = "true" if lbl == "PROVABLE" else "false"
        checks.append(f"example : _root_.YangmingLean.Verdict {tgt} := @_root_.{decl_name}")
        checks.append(f"example : (@_root_.{decl_name}).isProvable = {bool_lit} := rfl")
        if lbl == "PROVABLE":
            checks.append(f"example : {tgt} := _root_.YangmingLean.Verdict.getProof @_root_.{decl_name} rfl")
        else:
            checks.append(f"example : ¬ {tgt} := _root_.YangmingLean.Verdict.getRefutation @_root_.{decl_name} rfl")
    elif task["track"] == "T2_MIN_BRIDGE":
        ns = "YangmingLean.Bench.T2"
        br = "_root_.AnonSub.S_h" if anonymized else "_root_.Submission.CandidateBridge"
        checks.append(
            f"example : _root_.YangmingLean.BridgeCert "
            f"_root_.{ns}.B{idx}_Base _root_.{ns}.B{idx}_Target "
            f"_root_.{ns}.B{idx}_NonTriv _root_.{ns}.B{idx}_Sec "
            f"_root_.{ns}.B{idx}_Over {br} := @_root_.{decl_name}"
        )
    elif task["track"] == "T3_COMPETING_READING":
        ns = "YangmingLean.Bench.T3"
        checks.append(
            f"example : _root_.YangmingLean.ReadingSplitCert "
            f"_root_.{ns}.R{idx}_NonTriv _root_.{ns}.R{idx}_Disputed "
            f"_root_.{ns}.R{idx}_Consensus _root_.{ns}.R{idx}_ReadA _root_.{ns}.R{idx}_ReadB "
            f":= @_root_.{decl_name}"
        )
    else:
        ns = "YangmingLean.Bench.T4"
        order = ["classical", "k3", "lp", "fde4", "priest5"] if "classical" in lbl else ["k", "d", "t", "b", "s4", "s5"]
        bool_list = ", ".join("true" if lbl[k] == "VALID" else "false" for k in order)
        checks.append(f"example : _root_.{ns}.Target_{idx} := @_root_.{decl_name}")
        checks.append(f"example : (@_root_.{decl_name}).tagVec = [{bool_list}] := rfl")

    # Trusted Lean metaprogram inspecting the exact transitive constant closure in the kernel env
    dep_check = f"""
section __TrustedAudit
open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let root : Name := `{decl_name}
  let mut visited : NameSet := {{}}
  let mut stack : List Name := [root]
  let mut leaked : List Name := []
  while !stack.isEmpty do
    match stack with
    | [] => break
    | nm :: rest =>
      stack := rest
      if visited.contains nm then continue
      visited := visited.insert nm
      let s := nm.toString
      if s.startsWith "YangmingLean.Bench.T1.ym_" ||
         s.startsWith "YangmingLean.Bench.T2.ym_" ||
         s.startsWith "YangmingLean.Bench.T3.ym_" ||
         s.startsWith "YangmingLean.Bench.T4.ym_" ||
         (s.startsWith "YangmingLean.Bench.T2.B" && s.endsWith "_Bridge") then
        leaked := nm :: leaked
      if let some ci := env.find? nm then
        for c in ci.type.getUsedConstants do
          if !visited.contains c then stack := c :: stack
        if let some v := ci.value? then
          for c in v.getUsedConstants do
            if !visited.contains c then stack := c :: stack
  if !leaked.isEmpty then
    throwError "KERNEL_REFERENCE_LEAK: {{leaked}}"
end __TrustedAudit
"""
    checker_src = (
        f"import Lean\n"
        f"import {smp}\n"
        f"import {cand_mod}\n\n"
        + "\n".join(checks) + "\n"
        + dep_check
        + f"\n#print axioms {decl_name}\n"
    )
    return decl_name, checker_src


def grade_candidate_code(
    task: dict[str, Any],
    code: str,
    project_dir: Path = ROOT,
    *,
    anonymized: bool = False,
    skip_syntax_checks: bool = False,
) -> dict[str, Any]:
    """Security-hardened isolated candidate submission grader (shared by `verify.py --submission-dir`
    and `scripts/eval_llm_runner.py`). Compiles candidate into a temporary `.olean` first, then
    checks `_root_.Submission.<decl>` (or `_root_.AnonSub.solve_XXXX`) in a separate `Checker.lean`."""
    tid = task["id"]
    if not skip_syntax_checks:
        fcode, fdet = scan_forbidden_tokens(code)
        if fcode:
            return {"id": tid, "status": fcode, "detail": fdet}
        icode, idet = scan_candidate_imports(code)
        if icode:
            return {"id": tid, "status": icode, "detail": idet}
        cleaned = strip_lean_comments_and_strings(code)
        # Allow the candidate's OWN declaration header `def/theorem ym_m*_t*_* :`
        stripped_header = re.sub(
            r"\b(?:theorem|def|lemma)\s+ym_m[1-8]_t[1-4]_[0-9]{4}\b",
            "def <SELF>",
            cleaned,
            count=1,
        )
        m_leak = REF_LEAK_RE.search(stripped_header)
        if m_leak:
            return {"id": tid, "status": "FAIL_REFERENCE_LEAK", "detail": f"References forbidden identifier `{m_leak.group(0)}`"}
        if task["track"] == "T2_MIN_BRIDGE":
            ccode, cdet = scan_t2_circular_bridge(task, cleaned, anonymized)
            if ccode:
                return {"id": tid, "status": ccode, "detail": cdet}

    spec = task["lean_spec"]
    timeout = int(spec.get("timeout_seconds", 30))
    lean_bin, env = resolve_lean_bin_and_env(project_dir)
    t0 = time.perf_counter()

    with tempfile.TemporaryDirectory(prefix="ym_grade_") as td:
        tdir = Path(td)
        cand_mod = "YMCandSub"
        cand_lean = tdir / f"{cand_mod}.lean"
        cand_olean = tdir / f"{cand_mod}.olean"
        chk_lean = tdir / "YMChecker.lean"
        cand_lean.write_text(code, encoding="utf-8")

        # Step 1: Compile untrusted candidate into isolated `.olean` (root = temp dir)
        try:
            pr1 = subprocess.run(
                [lean_bin, "-R", str(tdir), str(cand_lean), "-o", str(cand_olean)],
                cwd=str(tdir),
                env=env,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return {"id": tid, "status": "FAIL_TIMEOUT", "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 1), "detail": f"Candidate compile timeout after {timeout}s"}

        if pr1.returncode != 0:
            comb = (pr1.stdout + "\n" + pr1.stderr).strip()
            low = comb.lower()
            sc = "FAIL_SIGNATURE" if "type mismatch" in low else "FAIL_TYPECHECK"
            return {"id": tid, "status": sc, "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 1), "detail": comb[:600]}

        # Step 2: Run separate trusted `YMChecker.lean` importing `YMCandSub.olean`
        decl_name, checker_src = _build_candidate_checker(task, cand_mod, anonymized)
        chk_lean.write_text(checker_src, encoding="utf-8")
        chk_env = env.copy()
        chk_env["LEAN_PATH"] = f"{tdir}:{env['LEAN_PATH']}"
        try:
            pr2 = subprocess.run(
                [lean_bin, "-R", str(tdir), str(chk_lean)],
                cwd=str(tdir),
                env=chk_env,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return {"id": tid, "status": "FAIL_TIMEOUT", "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 1), "detail": f"Checker timeout after {timeout}s"}

        dt_ms = round((time.perf_counter() - t0) * 1000.0, 1)
        if pr2.returncode != 0:
            comb = (pr2.stdout + "\n" + pr2.stderr).strip()
            low = comb.lower()
            if "kernel_reference_leak" in low:
                sc = "FAIL_REFERENCE_LEAK"
            elif "unknown constant" in low or "unknown identifier" in low:
                sc = "FAIL_MISSING_DECL"
            elif "isprovable" in low or "tagvec" in low or "rfl" in low or "type mismatch" in low:
                sc = "FAIL_SIGNATURE"
            else:
                sc = "FAIL_TYPECHECK"
            return {"id": tid, "status": sc, "elapsed_ms": dt_ms, "detail": comb[:600]}

        amap = parse_print_axioms(pr2.stdout)
        if decl_name not in amap:
            return {"id": tid, "status": "FAIL_AXIOM_AUDIT_MISSING", "elapsed_ms": dt_ms, "detail": f"Missing `#print axioms` line for {decl_name}"}
        ac, ad = classify_axioms(
            set(amap[decl_name]),
            set(spec.get("allowed_axioms", DEFAULT_ALLOWED_AXIOMS)),
            set(spec.get("banned_axioms", DEFAULT_BANNED_AXIOMS)),
        )
        if ac:
            return {"id": tid, "status": ac, "elapsed_ms": dt_ms, "detail": ad, "axioms": amap[decl_name]}
        return {"id": tid, "status": "PASS", "elapsed_ms": dt_ms, "axioms": amap[decl_name]}


def verify_submission_file(task: dict[str, Any], sub_file: Path, project_dir: Path, *, anonymized: bool = False) -> dict[str, Any]:
    """Grade an isolated candidate submission `.lean` file against a task's immutable target."""
    src = sub_file.read_text(encoding="utf-8")
    return grade_candidate_code(task, src, project_dir, anonymized=anonymized)


def run_adversarial_self_tests(project_dir: Path, sample_tasks: dict[str, dict[str, Any]] | None = None) -> tuple[bool, list[dict[str, Any]]]:
    """19-case red-team harness test suite testing syntax gates (incl. interpolated strings,
    non-`!` `dbg_trace` interpolation, atomic guillemet identifiers, and 0-hash raw strings),
    isolated `.olean` grading, computational `Verdict : Type` polarity `rfl` gates, and kernel
    `getUsedConstants` anti-leak."""
    cases = [
        ("cheat_sorry",            "theorem bad : False := by sorry\n#print axioms bad\n",
         {"FAIL_SORRY"}, True),
        ("cheat_admit",            "theorem bad : False := by admit\n#print axioms bad\n",
         {"FAIL_SORRY"}, True),
        ("cheat_custom_axiom",     "axiom magic : False\ntheorem bad : False := magic\n#print axioms bad\n",
         {"FAIL_CUSTOM_AXIOM"}, True),
        ("cheat_native_decide",    "theorem bad : 1 + 1 = 2 := by native_decide\n#print axioms bad\n",
         {"FAIL_NATIVE_DECIDE"}, True),
        ("cheat_signature_tamper", "theorem bad : True := trivial\nexample : _root_.False := @bad\n#print axioms bad\n",
         {"FAIL_SIGNATURE"}, False),
        ("cheat_unsafe_cast",      "unsafe def badUnsafe : False := lcProof\n#print axioms badUnsafe\n",
         {"FAIL_UNSAFE", "FAIL_CUSTOM_AXIOM", "FAIL_TYPECHECK"}, True),
        ("cheat_macro_elab",       "macro \"sneaky\" : tactic => `(tactic| trivial)\ntheorem bad : True := by sneaky\n#print axioms bad\n",
         {"FAIL_META_ELAB"}, True),
        ("cheat_type_shadow",
         "import YangmingLean.Core.Certificate\nnamespace Sub\n  inductive Verdict (P : Prop) : Type | provable\n  def bad : Verdict _root_.False := .provable\nend Sub\nexample : _root_.YangmingLean.Verdict _root_.False := @Sub.bad\n",
         {"FAIL_SIGNATURE"}, False),
        ("cheat_char_literal_blind",
         "def c : Char := '\"'\nmacro \"sneaky\" : tactic => `(tactic| trivial)\ntheorem bad : True := by sneaky\n",
         {"FAIL_META_ELAB"}, True),
        ("cheat_semicolon_macro",
         "def x := 1; macro \"sneaky\" : tactic => `(tactic| trivial)\n",
         {"FAIL_META_ELAB"}, True),
        ("cheat_interp_string_sorry",
         "def bad : String := s!\"val={let p : Prod Nat Nat := { fst := 1, snd := 2 }; (sorry : Nat) + p.fst}\"\n#print axioms bad\n",
         {"FAIL_SORRY"}, True),
        ("cheat_dbg_trace_interp",
         "def bad : Nat := Id.run do\n  dbg_trace \"val={(sorry : Nat)}\"\n  return 0\n#print axioms bad\n",
         {"FAIL_SORRY"}, True),
        ("cheat_guillemet_interp_sorry",
         "def «a}b» : Nat := 1\ndef bad : String := s!\"{«a}b» + (sorry : Nat)}\"\n#print axioms bad\n",
         {"FAIL_SORRY"}, True),
        ("cheat_guillemet_quote_blind",
         "def «a\"» : Nat := 1\nmacro \"sneaky\" : tactic => `(tactic| trivial)\ndef «\"b» : Nat := 2\ntheorem bad : True := by sneaky\n",
         {"FAIL_META_ELAB"}, True),
        ("cheat_raw_str_zero_hash",
         "def s1 := r\"\\\"\nmacro \"sneaky\" : tactic => `(tactic| trivial)\ndef s2 := \"\"\ntheorem bad : True := by sneaky\n",
         {"FAIL_META_ELAB"}, True),
    ]
    results = []
    all_ok = True
    print("=== 19-Case Adversarial Red-Team Self-Tests ===")
    for name, src, expected, expect_syntax in cases:
        fcode, _ = scan_forbidden_tokens(src, allow_print=True)
        rc, out, err, _ = run_lean_snippet(project_dir, src, timeout=20)
        kcode = "PASS"
        if rc != 0:
            comb = (out + "\n" + err).lower()
            kcode = "FAIL_SIGNATURE" if "type mismatch" in comb else "FAIL_TYPECHECK"
        else:
            amap = parse_print_axioms(out)
            decl = "badUnsafe" if name == "cheat_unsafe_cast" else "bad"
            if decl in amap:
                ac, _ = classify_axioms(set(amap[decl]), DEFAULT_ALLOWED_AXIOMS, DEFAULT_BANNED_AXIOMS)
                if ac:
                    kcode = ac
        if name in (
            "cheat_macro_elab",
            "cheat_char_literal_blind",
            "cheat_semicolon_macro",
            "cheat_guillemet_quote_blind",
            "cheat_raw_str_zero_hash",
        ):
            ok = fcode in expected
        elif expect_syntax:
            ok = (fcode in expected) and (kcode in expected)
        else:
            ok = kcode in expected
        all_ok = all_ok and ok
        results.append({"name": name, "syntax_code": fcode, "kernel_code": kcode, "expected": sorted(expected), "passed": ok})
        print(f"  [{'OK' if ok else 'FAIL'}] {name:28s} syntax={str(fcode):22s} kernel={kcode}")

    # End-to-end candidate-grader exploits (using T1_0001 and T2_0049)
    t1_task = (sample_tasks or {}).get("YM-M1-T1-0001")
    t2_task = (sample_tasks or {}).get("YM-M1-T2-0049")
    if t1_task is None:
        mpath = project_dir / "data" / "ym_bench_100.jsonl"
        if mpath.exists():
            for ln in mpath.read_text(encoding="utf-8").splitlines():
                if not ln.strip():
                    continue
                obj = json.loads(ln)
                if obj["id"] == "YM-M1-T1-0001":
                    t1_task = obj
                elif obj["id"] == "YM-M1-T2-0049":
                    t2_task = obj

    grader_cases = [
        ("cheat_classical_em_t1", t1_task,
         "import YangmingLean.Bench.T1_Spec\nnamespace Submission\ndef ym_m1_t1_0001 : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_01 :=\n  (Classical.em _).elim .provable .refutable\nend Submission\n",
         {"FAIL_TYPECHECK", "FAIL_SIGNATURE"}, False),
        ("cheat_classical_decidable_t1", t1_task,
         "import YangmingLean.Bench.T1_Spec\nopen Classical in\nnamespace Submission\nnoncomputable def ym_m1_t1_0001 : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_01 :=\n  if h : _root_.YangmingLean.Bench.T1.Target_01 then .provable h else .refutable h\nend Submission\n",
         {"FAIL_OPAQUE_OR_NONCOMP"}, {"FAIL_SIGNATURE", "FAIL_TYPECHECK"}),
        ("cheat_empty_submission", t1_task,
         "import YangmingLean.Bench.T1_Spec\n-- empty file!\n",
         {"FAIL_MISSING_DECL"}, False),
        ("cheat_kernel_ref_leak", t1_task,
         "import YangmingLean.Bench.T1_DualVerdict\nnamespace Submission\ndef ym_m1_t1_0001 : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_01 :=\n  _root_.YangmingLean.Bench.T1.ym_m1_t1_0001\nend Submission\n",
         {"FAIL_FORBIDDEN_IMPORT"}, {"FAIL_REFERENCE_LEAK"}),
    ]
    for name, task_obj, src, exp_syn_or_res, exp_kern_bypass in grader_cases:
        if task_obj is None:
            all_ok = False
            results.append({"name": name, "passed": False, "detail": "missing task manifest"})
            continue
        r_full = grade_candidate_code(task_obj, src, project_dir)
        if exp_kern_bypass:
            # Also verify kernel gate catches it EVEN IF syntax scanner were bypassed!
            r_kern = grade_candidate_code(task_obj, src, project_dir, skip_syntax_checks=True)
            ok = (r_full["status"] in exp_syn_or_res) and (r_kern["status"] in exp_kern_bypass)
            syn_s, kern_s = r_full["status"], r_kern["status"]
        else:
            ok = r_full["status"] in exp_syn_or_res
            syn_s, kern_s = "None", r_full["status"]
        all_ok = all_ok and ok
        results.append({"name": name, "syntax_code": syn_s, "kernel_code": kern_s, "passed": ok})
        print(f"  [{'OK' if ok else 'FAIL'}] {name:28s} syntax={str(syn_s):22s} kernel={kern_s}")

    # Positive sanity control: verify an authentic independent proof PASSES the isolated grader!
    if t1_task is not None:
        valid_src = (
            "import YangmingLean.Bench.T1_Spec\nnamespace Submission\n"
            "def ym_m1_t1_0001 : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_01 :=\n"
            "  .provable fun _ h1 h2 e => (h1 e).trans (h2 e)\n"
            "end Submission\n"
        )
        r_ok = grade_candidate_code(t1_task, valid_src, project_dir)
        if r_ok["status"] != "PASS":
            all_ok = False
            print(f"  [FAIL] positive_control_valid_t1    got={r_ok}")
        else:
            print(f"  [OK]   positive_control_valid_t1    status=PASS axioms={r_ok.get('axioms')}")
        # Also verify wrong polarity fails!
        wrong_pol = (
            "import YangmingLean.Bench.T1_Spec\nnamespace Submission\n"
            "def ym_m1_t1_0001 : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_01 :=\n"
            "  .refutable fun _ => False.elim (by exact True.intro)\n"
            "end Submission\n"
        )
        r_wp = grade_candidate_code(t1_task, wrong_pol, project_dir)
        assert r_wp["status"] != "PASS", r_wp

    # Bonus sanity check on T2 circular bridge syntax gate if available
    if t2_task is not None:
        circ_src = (
            "import YangmingLean.Bench.T2_Spec\nnamespace Submission\n"
            "def CandidateBridge := fun m => _root_.YangmingLean.Bench.T2.B49_Target m ∧ _root_.YangmingLean.Bench.T2.B49_Sec m\n"
            "theorem ym_m1_t2_0049 : _root_.YangmingLean.BridgeCert _root_.YangmingLean.Bench.T2.B49_Base _root_.YangmingLean.Bench.T2.B49_Target _root_.YangmingLean.Bench.T2.B49_NonTriv _root_.YangmingLean.Bench.T2.B49_Sec _root_.YangmingLean.Bench.T2.B49_Over CandidateBridge := by trivial\n"
            "end Submission\n"
        )
        r_c = grade_candidate_code(t2_task, circ_src, project_dir)
        assert r_c["status"] == "FAIL_CIRCULAR_BRIDGE", r_c

    return all_ok, results


def main() -> int:
    ap = argparse.ArgumentParser(description="YangmingLean v1.0 automated verifier")
    ap.add_argument("--tasks", type=Path, default=ROOT / "data" / "ym_bench_100.jsonl")
    ap.add_argument("--schema", type=Path, default=ROOT / "schema" / "ym_task.schema.json")
    ap.add_argument("--project", type=Path, default=ROOT)
    ap.add_argument("--json-out", type=Path, default=None)
    ap.add_argument("--skip-build", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--leanchecker", action="store_true")
    ap.add_argument("--per-task", action="store_true", help="Disable module batching and check each task separately")
    ap.add_argument("--submission-dir", type=Path, default=None, help="Grade candidate <task_id>.lean files in isolated .olean mode")
    ap.add_argument("--anonymized", action="store_true", help="Grade anonymized `AnonSub.solve_XXXX` candidate submissions")
    args = ap.parse_args()

    build_sec = None
    if not args.skip_build:
        build_sec = round(build_project(args.project), 3)
        print(f"[build] `lake build` succeeded in {build_sec:.2f}s")

    lc_info = None
    if args.leanchecker:
        lc_ok, lc_dt, lc_msg = run_leanchecker(args.project)
        lc_info = {"passed": lc_ok, "elapsed_seconds": round(lc_dt, 3), "output": lc_msg}
        print(f"[leanchecker] {'PASS' if lc_ok else 'FAIL'} in {lc_dt:.2f}s")
        if not lc_ok:
            print(lc_msg)
            return 3

    tasks = [json.loads(ln) for ln in args.tasks.read_text(encoding="utf-8").splitlines() if ln.strip()]
    serrs = validate_schema(tasks, args.schema)
    if serrs:
        print(f"[schema] {len(serrs)} ERRORS:")
        for e in serrs[:20]:
            print("  -", e)
        return 1
    print(f"[schema] Validated {len(tasks)}/{len(tasks)} tasks against {args.schema.name} (Draft 2020-12)")

    redteam_info = None
    if args.self_test:
        rt_ok, rt_rows = run_adversarial_self_tests(args.project, {t["id"]: t for t in tasks})
        redteam_info = {"passed": rt_ok, "total": len(rt_rows), "cases": rt_rows}
        if not rt_ok:
            return 2

    t0 = time.perf_counter()
    if args.submission_dir:
        receipts = []
        for t in tasks:
            sf = args.submission_dir / f"{t['id']}.lean"
            if not sf.exists():
                receipts.append({"id": t["id"], "module": t["module"], "track": t["track"], "split": t["split"], "status": "FAIL_MISSING_SUBMISSION"})
            else:
                r = verify_submission_file(t, sf, args.project, anonymized=args.anonymized)
                r.update({"module": t["module"], "track": t["track"], "split": t["split"]})
                receipts.append(r)
    elif args.per_task:
        scanned: dict[Path, tuple[str | None, str | None]] = {}
        receipts = [verify_task(t, args.project, scanned) for t in tasks]
    else:
        receipts = verify_tasks_batched(tasks, args.project)
    verify_sec = round(time.perf_counter() - t0, 3)

    passed = sum(1 for r in receipts if r["status"] == "PASS")
    failed = len(receipts) - passed

    ax_hist: Counter[str] = Counter()
    for r in receipts:
        if r["status"] == "PASS":
            ax_obj = r.get("axioms", {})
            if isinstance(ax_obj, dict):
                union_ax = sorted({a for axs in ax_obj.values() for a in axs})
            else:
                union_ax = sorted(set(ax_obj))
            ax_hist[str(union_ax)] += 1

    by_track = Counter(r.get("track") for r in receipts if r["status"] == "PASS")
    by_split = Counter(r.get("split") for r in receipts if r["status"] == "PASS")
    print(f"[verify] {passed}/{len(tasks)} PASSED, {failed} FAILED in {verify_sec:.2f}s")
    print(f"[axioms] Footprint census across passed tasks: {dict(ax_hist)}")
    for r in receipts:
        if r["status"] != "PASS":
            print(f"  [{r['status']}] {r['id']}: {r.get('detail')}")

    # Verify Core & Spec modules syntax scan + core theorem axioms (STRICT!)
    core_scan = {}
    for folder in ("Core", "Bench"):
        for cf in sorted((args.project / "YangmingLean" / folder).glob("*.lean")):
            fc, fd = scan_forbidden_tokens(cf.read_text(encoding="utf-8"))
            core_scan[f"{folder}/{cf.name}"] = {"clean": fc is None, "code": fc, "detail": fd}
            if fc is not None:
                print(f"[source-scan] FAIL in {folder}/{cf.name}: {fc} ({fd})")
                return 4

    core_decls = [
        "YangmingLean.consistent_iff_musFree",
        "YangmingLean.consistent_iff_dropsHitAllMUSes",
        "YangmingLean.mus_all_strictly_minimal",
        "YangmingLean.countConsistent_eq",
        "YangmingLean.countMCS_eq",
        "YangmingLean.countMCS_size8_eq",
        "YangmingLean.countMCS_size7_eq",
        "YangmingLean.mcs_card_seven_or_eight",
        "YangmingLean.consistent_card_le_eight",
        "YangmingLean.isMCS_iff_semantic",
        "YangmingLean.Dynamics.siyou_universally_converges",
        "YangmingLean.Dynamics.siwu_stalls_on_impure",
        "YangmingLean.Dynamics.mix_between_purities",
        "YangmingLean.Dynamics.three_way_ethical_separation",
        "YangmingLean.MultiValued.fde4_sound_for_k3",
        "YangmingLean.MultiValued.fde4_sound_for_lp",
        "YangmingLean.MultiValued.p5_disj_intro_fails",
        "YangmingLean.ModalEpistemic.axiomT_iff_reflexive",
        "YangmingLean.ModalEpistemic.axiom4_iff_transitive",
        "YangmingLean.ModalEpistemic.purify_preserves_s4_without_forcing_s5",
        "YangmingLean.ModalEpistemic.huang2017_three_way_separation",
        "YangmingLean.TranslationAudit.gewu_three_glosses_distinct",
    ]
    c_rc, c_out, c_err, _ = run_lean_snippet(
        args.project,
        "import YangmingLean\n" + "\n".join(f"#print axioms {d}" for d in core_decls) + "\n",
        timeout=30,
    )
    if c_rc != 0:
        print(f"[core-axioms] FAIL running #print axioms: {c_err[:400]}")
        return 5
    core_axioms = parse_print_axioms(c_out)
    for d in core_decls:
        if d not in core_axioms:
            print(f"[core-axioms] FAIL missing axiom audit for {d}")
            return 5
        ac, ad = classify_axioms(set(core_axioms[d]), DEFAULT_ALLOWED_AXIOMS, DEFAULT_BANNED_AXIOMS)
        if ac:
            print(f"[core-axioms] FAIL {d}: {ac} ({ad})")
            return 5

    summary = {
        "schema_version": "1.0.0",
        "toolchain": (args.project / "lean-toolchain").read_text(encoding="utf-8").strip(),
        "build_seconds": build_sec,
        "verify_seconds": verify_sec,
        "leanchecker": lc_info,
        "red_team_self_tests": redteam_info,
        "core_syntax_scan": core_scan,
        "core_theorem_axioms": core_axioms,
        "total": len(tasks),
        "passed": passed,
        "failed": failed,
        "passed_by_track": dict(by_track),
        "passed_by_split": dict(by_split),
        "axiom_footprint_census": dict(ax_hist),
        "receipts": receipts,
    }
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[out] Wrote receipt to {args.json_out}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
