#!/usr/bin/env python3
"""
YangmingLean v1.0.0 — Ready-to-Run Frontier LLM & Neural Prover Evaluation Runner.

Zero extra pip dependencies (uses Python stdlib `urllib.request`).
Supports:
  - Any OpenAI-compatible `/chat/completions` endpoint (`--provider openai`, `OPENAI_API_KEY`,
    `DEEPSEEK_API_KEY`, Qwen, vLLM, etc.)
  - Anthropic Messages API `/v1/messages` (`--provider anthropic`, `ANTHROPIC_API_KEY`)
  - Offline `--dry-run` prompt & isolated anti-cheat grader self-check

Supports all 3 benchmark ablations described in the paper:
  1. Mode F (`--mode formal`) vs Mode N (`--mode zh|en|bilingual`)
  2. Standard identifiers vs wrapper-anonymized stubs (`--anonymized`)
  3. Single-shot (`--max-turns 1`) vs multi-turn Lean 4 compiler feedback (`--max-turns 5`)

Delegates grading directly to `harness/verify.py:grade_candidate_code` (separate `.olean`
compilation + separate trusted `Checker.lean` + computational `Verdict`/`Flip5`/`Flip6`
`rfl` polarity tag gates + kernel `Expr.getUsedConstants` transitive anti-leak scan).

Usage:
  python3 scripts/eval_llm_runner.py --split public_dev --dry-run
  OPENAI_API_KEY=sk-... python3 scripts/eval_llm_runner.py --model gpt-5 --split public_dev --max-turns 4
  ANTHROPIC_API_KEY=sk-ant-... python3 scripts/eval_llm_runner.py --provider anthropic --model claude-sonnet-4-20250514 --split public_dev
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "harness"))
import verify as ym_verify  # noqa: E402

SYSTEM_PROMPT = """You are a Lean 4.36.0 formal-philosophy theorem prover.
Return ONLY a complete Lean 4 code block replacing `sorry` with a verified proof or countermodel.
STRICT RULES:
1. Import ONLY the proof-free spec module `YangmingLean.Bench.T*_Spec` (never `T1_DualVerdict`, `T2_MinBridge`, `T3_CompetingReading`, `T4_LogicalPluralism`, or `Lean`).
2. Do NOT use `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `partial`, `opaque`, `noncomputable`, `macro`, `elab`, `syntax`, `set_option`, or `#eval`.
3. Keep the exact declaration header unchanged (`def` for T1/T4 computational `Verdict`/`Flip5`/`Flip6` in `Type`; `theorem` for T2/T3).
4. For `Verdict P : Type`, you MUST explicitly commit to `.provable (by ...)` OR `.refutable (by ...)` (`Classical.em` and `Classical.propDecidable` are rejected by the kernel).
5. For `T2_MIN_BRIDGE`, synthesize a genuine non-circular `CandidateBridge` (do not reference `B*_Target` or `B*_Sec`)."""


def build_prompt(task: dict, mode: str, anonymized: bool) -> str:
    stub_rel = task["lean_spec"]["anonymized_stub_file"] if anonymized else task["lean_spec"]["stub_file"]
    stub_code = (ROOT / stub_rel).read_text(encoding="utf-8")
    parts = [f"Task ID: {task['id'] if not anonymized else 'ANON'}", f"Track: {task['track']}"]
    if mode in ("zh", "bilingual") and not anonymized:
        pw = task["primary_witnesses"][0]
        parts.append(f"Primary Text ({pw['work']} {pw['locator']}): {pw['quote_or_summary']}")
        parts.append(f"Prompt (ZH): {task['prompt_zh']}")
    if mode in ("en", "bilingual") and not anonymized:
        parts.append(f"Prompt (EN): {task['prompt_en']}")
    parts.append(f"\nComplete the Lean 4.36.0 stub below:\n```lean\n{stub_code}```")
    return "\n".join(parts)


def extract_lean_block(text: str) -> str:
    m = re.search(r"```(?:lean4?|)\s*\n(.*?)```", text, re.S | re.I)
    return m.group(1).strip() if m else text.strip()


def build_openai_request(base_url: str, api_key: str, model: str, messages: list[dict], temperature: float) -> urllib.request.Request:
    req_body = json.dumps({"model": model, "messages": messages, "temperature": temperature}).encode("utf-8")
    return urllib.request.Request(
        f"{base_url.rstrip('/')}/chat/completions",
        data=req_body,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {api_key}"},
    )


def call_openai_compat(base_url: str, api_key: str, model: str, messages: list[dict], temperature: float) -> tuple[str, dict]:
    req = build_openai_request(base_url, api_key, model, messages, temperature)
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    usage = data.get("usage", {})
    return data["choices"][0]["message"]["content"], {
        "prompt_tokens": int(usage.get("prompt_tokens", 0)),
        "completion_tokens": int(usage.get("completion_tokens", 0)),
    }


def build_anthropic_request(base_url: str, api_key: str, model: str, messages: list[dict], temperature: float, max_tokens: int = 4096) -> urllib.request.Request:
    sys_parts = [m["content"] for m in messages if m["role"] == "system"]
    chat_msgs = [{"role": m["role"], "content": m["content"]} for m in messages if m["role"] != "system"]
    payload = {
        "model": model,
        "max_tokens": max_tokens,
        "temperature": temperature,
        "system": "\n\n".join(sys_parts),
        "messages": chat_msgs,
    }
    return urllib.request.Request(
        f"{base_url.rstrip('/')}/messages",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
        },
    )


def call_anthropic(base_url: str, api_key: str, model: str, messages: list[dict], temperature: float, max_tokens: int = 4096) -> tuple[str, dict]:
    req = build_anthropic_request(base_url, api_key, model, messages, temperature, max_tokens=max_tokens)
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    blocks = [b.get("text", "") for b in data.get("content", []) if b.get("type") == "text"]
    usage = data.get("usage", {})
    return "\n".join(blocks), {
        "prompt_tokens": int(usage.get("input_tokens", 0)),
        "completion_tokens": int(usage.get("output_tokens", 0)),
    }


def grade_candidate_code(task: dict, code: str, anonymized: bool = False) -> dict:
    """Delegate directly to the unified, `.olean`-isolated verifier in `harness/verify.py`."""
    return ym_verify.grade_candidate_code(task, code, ROOT, anonymized=anonymized)


def main() -> int:
    ap = argparse.ArgumentParser(description="YM-Bench LLM evaluation runner")
    ap.add_argument("--provider", choices=["openai", "anthropic"], default="openai")
    ap.add_argument("--split", choices=["public_dev", "public_test", "sealed_test", "all"], default="public_dev")
    ap.add_argument("--mode", choices=["formal", "zh", "en", "bilingual"], default="bilingual")
    ap.add_argument("--anonymized", action="store_true")
    ap.add_argument("--model", default="gpt-4o-mini")
    ap.add_argument("--base-url", default=None)
    ap.add_argument("--api-key-env", default=None)
    ap.add_argument("--max-turns", type=int, default=1)
    ap.add_argument("--max-tokens", type=int, default=4096)
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    default_url = (
        os.environ.get("ANTHROPIC_BASE_URL", "https://api.anthropic.com/v1")
        if args.provider == "anthropic"
        else os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1")
    )
    base_url = args.base_url or default_url
    key_env = args.api_key_env or ("ANTHROPIC_API_KEY" if args.provider == "anthropic" else "OPENAI_API_KEY")

    path = ROOT / "data" / ("ym_bench_100.jsonl" if args.split == "all" else f"splits/{args.split}.jsonl")
    tasks = [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if args.limit:
        tasks = tasks[: args.limit]

    if args.dry_run:
        print(f"[dry-run] Loaded {len(tasks)} tasks from {path.name} (provider={args.provider}, mode={args.mode}, anonymized={args.anonymized})")
        print("--- Sample Prompt (Task 1) ---")
        print(build_prompt(tasks[0], args.mode, args.anonymized))
        t1_sample = next((t for t in tasks if t["track"] == "T1_DUAL_VERDICT"), tasks[0])
        idx = int(t1_sample["id"].split("-")[-1])
        dshort = t1_sample["lean_spec"]["entry_declarations"][0].split(".")[-1]
        # 1. Verify forbidden reference-module import blocked
        cheat_import = (
            f"import YangmingLean.Bench.T1_DualVerdict\nnamespace Submission\n"
            f"def {dshort} : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_{idx:02d} :=\n"
            f"  _root_.YangmingLean.Bench.T1.{dshort}\nend Submission\n"
        )
        r1 = grade_candidate_code(t1_sample, cheat_import, anonymized=False)
        assert r1["status"] == "FAIL_FORBIDDEN_IMPORT", r1
        # 2. Verify Classical.em blocked by Verdict : Type
        cheat_em = (
            f"import YangmingLean.Bench.T1_Spec\nnamespace Submission\n"
            f"def {dshort} : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_{idx:02d} :=\n"
            f"  (Classical.em _).elim .provable .refutable\nend Submission\n"
        )
        r2 = grade_candidate_code(t1_sample, cheat_em, anonymized=False)
        assert r2["status"] in ("FAIL_TYPECHECK", "FAIL_SIGNATURE"), r2
        print(f"[dry-run] Anti-leak guard self-check : {r1['status']}")
        print(f"[dry-run] Classical.em guard check   : {r2['status']}")
        return 0

    api_key = os.environ.get(key_env)
    if not api_key:
        print(f"ERROR: Environment variable `{key_env}` is not set. Run with `--dry-run` or export an API key.", file=sys.stderr)
        return 2

    records = []
    passed = 0
    total_prompt_tok = total_comp_tok = 0
    for t in tasks:
        msgs = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_prompt(t, args.mode, args.anonymized)},
        ]
        last_grade = {"status": "FAIL_NO_ATTEMPT"}
        t0 = time.perf_counter()
        for turn in range(1, args.max_turns + 1):
            if args.provider == "anthropic":
                reply, usage = call_anthropic(base_url, api_key, args.model, msgs, args.temperature, max_tokens=args.max_tokens)
            else:
                reply, usage = call_openai_compat(base_url, api_key, args.model, msgs, args.temperature)
            total_prompt_tok += usage["prompt_tokens"]
            total_comp_tok += usage["completion_tokens"]
            code = extract_lean_block(reply)
            last_grade = grade_candidate_code(t, code, args.anonymized)
            last_grade["turns_used"] = turn
            if last_grade["status"] == "PASS":
                break
            msgs.append({"role": "assistant", "content": reply})
            msgs.append({"role": "user", "content": f"Lean 4 verifier returned `{last_grade['status']}`:\n{last_grade.get('detail','')}\nPlease fix and return the full corrected Lean code block."})
        last_grade["id"] = t["id"]
        last_grade["track"] = t["track"]
        last_grade["expected_label"] = t["grading"]["expected_label"]
        last_grade["wall_seconds"] = round(time.perf_counter() - t0, 2)
        if last_grade["status"] == "PASS":
            passed += 1
        records.append(last_grade)
        print(f"  [{last_grade['status']}] {t['id']} (turns={last_grade.get('turns_used')}, {last_grade['wall_seconds']}s)")

    out_path = args.out or (ROOT / "audit" / f"eval_{args.provider}_{args.model.replace('/','_')}_{args.split}.json")
    out_path.write_text(json.dumps({
        "provider": args.provider, "model": args.model, "split": args.split,
        "mode": args.mode, "anonymized": args.anonymized,
        "max_turns": args.max_turns, "total": len(tasks), "passed": passed,
        "pass_rate": round(passed / max(len(tasks), 1), 4),
        "prompt_tokens": total_prompt_tok, "completion_tokens": total_comp_tok,
        "records": records,
    }, indent=2), encoding="utf-8")
    print(f"Done: {passed}/{len(tasks)} passed -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
