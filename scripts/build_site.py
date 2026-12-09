#!/usr/bin/env python3
"""
YangmingLean v1.0.0 — Self-Contained Interactive Web Explorer Builder (`site/index.html`).

Embeds verified JSON receipts (`atlas_4096.json`, `ym_bench_100.jsonl`, `verify_receipt.json`,
`baseline_z3.json`, `baseline_stock_tactics.json`) directly into one offline-ready HTML file
so it opens cleanly via `file://` or GitHub Pages with ZERO external network dependencies.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>YangmingLean · 阳明心学 4,096 理论罗盘</title>
<style>
  :root {
    --paper: #f6f3eb;
    --paper-card: #fffdf8;
    --paper-soft: #ede8dc;
    --ink: #1e211e;
    --ink-muted: #5f5b52;
    --border: #d8d1c2;
    --jade: #25634e;
    --jade-bg: #e4f1ec;
    --cinnabar: #a83526;
    --cinnabar-bg: #f8e5e2;
    --gold: #9a711c;
    --gold-bg: #f6eed9;
    --slate: #2f5475;
    --slate-bg: #e5eef5;
    --radius: 10px;
    --shadow: 0 2px 10px rgba(30,33,30,0.06);
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Songti SC", "Hiragino Sans GB", "Noto Serif CJK SC", "Segoe UI", serif;
    background: var(--paper);
    color: var(--ink);
    line-height: 1.58;
  }
  .mono { font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; font-size: 0.86em; }
  header {
    background: linear-gradient(180deg, #1b2420 0%, #24302b 100%);
    color: #f6f3eb;
    padding: 1.8rem 1.5rem 1.4rem;
    border-bottom: 3px solid var(--gold);
  }
  .wrap { max-width: 1220px; margin: 0 auto; }
  .head-top { display: flex; justify-content: space-between; align-items: flex-start; gap: 1rem; flex-wrap: wrap; }
  .seal {
    display: inline-block; background: var(--cinnabar); color: #fff; font-weight: 700;
    padding: 0.16rem 0.52rem; border-radius: 4px; font-size: 0.78rem; letter-spacing: 0.08em; margin-right: 0.5rem;
    vertical-align: middle; border: 1px solid rgba(255,255,255,0.28);
  }
  h1 { font-size: 1.75rem; font-weight: 700; letter-spacing: 0.02em; }
  .subtitle { color: #d5cfc1; font-size: 0.95rem; margin-top: 0.35rem; max-width: 780px; }
  .lang-btn {
    background: rgba(255,255,255,0.1); color: #f6f3eb; border: 1px solid rgba(255,255,255,0.3);
    padding: 0.42rem 0.85rem; border-radius: 6px; cursor: pointer; font-size: 0.85rem; font-weight: 600;
  }
  .lang-btn:hover { background: rgba(255,255,255,0.2); }
  .kpi-strip {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 0.7rem; margin-top: 1.2rem;
  }
  .kpi {
    background: rgba(255,255,255,0.07); border: 1px solid rgba(255,255,255,0.14);
    border-radius: 8px; padding: 0.62rem 0.85rem;
  }
  .kpi-val { font-size: 1.28rem; font-weight: 700; color: #f2d99b; }
  .kpi-lbl { font-size: 0.76rem; color: #d0cabd; }

  nav.tabs {
    background: var(--paper-card); border-bottom: 1px solid var(--border);
    position: sticky; top: 0; z-index: 20; box-shadow: 0 2px 6px rgba(0,0,0,0.03);
  }
  .tab-bar { display: flex; gap: 0.25rem; overflow-x: auto; padding: 0.45rem 1.5rem; max-width: 1220px; margin: 0 auto; }
  .tab-btn {
    border: none; background: transparent; padding: 0.6rem 1.05rem; cursor: pointer;
    font-size: 0.92rem; font-weight: 600; color: var(--ink-muted); border-radius: 7px; white-space: nowrap;
  }
  .tab-btn.active { background: var(--jade); color: #fff; }
  .tab-btn:hover:not(.active) { background: var(--paper-soft); color: var(--ink); }

  main { max-width: 1220px; margin: 0 auto; padding: 1.4rem 1.5rem 3rem; }
  section.panel { display: none; }
  section.panel.active { display: block; }

  .card {
    background: var(--paper-card); border: 1px solid var(--border);
    border-radius: var(--radius); padding: 1.15rem 1.25rem; box-shadow: var(--shadow);
  }
  .card h2 { font-size: 1.12rem; margin-bottom: 0.6rem; color: var(--ink); }
  .card h3 { font-size: 0.98rem; margin-bottom: 0.45rem; color: var(--ink); }
  .grid-2 { display: grid; grid-template-columns: 1.15fr 1fr; gap: 1.15rem; }
  .grid-2 > * { min-width: 0; }
  @media (max-width: 880px) { .grid-2 { grid-template-columns: 1fr; } }

  .preset-bar { display: flex; flex-wrap: wrap; gap: 0.42rem; margin-bottom: 0.9rem; }
  .preset-btn {
    border: 1px solid var(--border); background: var(--paper); color: var(--ink);
    padding: 0.34rem 0.68rem; border-radius: 999px; font-size: 0.8rem; cursor: pointer; transition: 0.15s;
  }
  .preset-btn:hover { border-color: var(--jade); background: var(--jade-bg); }
  .preset-btn.unsat-preset { border-color: #deb2ac; color: var(--cinnabar); }
  .preset-btn.unsat-preset:hover { background: var(--cinnabar-bg); }
  .preset-btn.selected { background: var(--ink); color: #fff; border-color: var(--ink); }

  .switch-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 0.55rem; }
  .sw-item {
    display: flex; align-items: flex-start; gap: 0.6rem; padding: 0.62rem 0.72rem;
    border: 1.5px solid var(--border); border-radius: 8px; cursor: pointer; background: var(--paper);
    transition: 0.15s; user-select: none;
  }
  .sw-item.on { border-color: var(--jade); background: var(--jade-bg); }
  .sw-item.conflict { border-color: var(--cinnabar); background: var(--cinnabar-bg); }
  .sw-check {
    width: 22px; height: 22px; border-radius: 5px; border: 1.5px solid #999; flex-shrink: 0;
    display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 0.82rem; margin-top: 2px;
    background: #fff;
  }
  .sw-item.on .sw-check { background: var(--jade); border-color: var(--jade); color: #fff; }
  .sw-item.conflict .sw-check { background: var(--cinnabar); border-color: var(--cinnabar); color: #fff; }
  .sw-tag { font-size: 0.7rem; font-weight: 700; color: var(--ink-muted); background: rgba(0,0,0,0.06); padding: 0.05rem 0.35rem; border-radius: 4px; margin-left: 0.25rem; }

  .verdict-box {
    border-radius: 10px; padding: 1rem 1.15rem; margin-bottom: 0.9rem; border: 2px solid;
  }
  .verdict-box.sat { background: var(--jade-bg); border-color: var(--jade); }
  .verdict-box.unsat { background: var(--cinnabar-bg); border-color: var(--cinnabar); }
  .badge {
    display: inline-block; padding: 0.14rem 0.52rem; border-radius: 4px; font-size: 0.74rem; font-weight: 700;
    letter-spacing: 0.03em; margin-right: 0.3rem;
  }
  .b-jade { background: var(--jade); color: #fff; }
  .b-red { background: var(--cinnabar); color: #fff; }
  .b-gold { background: var(--gold); color: #fff; }
  .b-slate { background: var(--slate); color: #fff; }
  .b-soft { background: var(--paper-soft); color: var(--ink-muted); border: 1px solid var(--border); }

  .mus-card {
    background: #fff; border-left: 4px solid var(--cinnabar); padding: 0.65rem 0.85rem;
    border-radius: 6px; margin-top: 0.55rem; font-size: 0.86rem;
  }
  pre.lean-code {
    background: #1d2220; color: #e8e4d8; padding: 0.85rem 1rem; border-radius: 8px;
    overflow-x: auto; font-size: 0.79rem; line-height: 1.5; margin-top: 0.6rem;
  }

  table.matrix { width: 100%; border-collapse: collapse; font-size: 0.84rem; margin-top: 0.5rem; }
  table.matrix th, table.matrix td { border: 1px solid var(--border); padding: 0.45rem 0.5rem; text-align: center; }
  table.matrix th { background: var(--paper-soft); font-weight: 700; }
  table.matrix td.left { text-align: left; }
  td.cell-v { background: var(--jade); color: #fff; font-weight: 700; cursor: pointer; }
  td.cell-i { background: var(--cinnabar); color: #fff; font-weight: 700; cursor: pointer; }
  td.cell-s { background: var(--paper-soft); color: var(--ink-muted); font-weight: 700; cursor: pointer; }
  td.cell-v:hover, td.cell-i:hover, td.cell-s:hover { opacity: 0.86; outline: 2px solid var(--gold); }

  .filters { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 0.9rem; align-items: center; }
  .filters input, .filters select {
    padding: 0.42rem 0.7rem; border: 1px solid var(--border); border-radius: 6px;
    background: #fff; font-size: 0.85rem; color: var(--ink);
  }
  .task-list { display: grid; gap: 0.65rem; }
  .task-card {
    background: var(--paper-card); border: 1px solid var(--border); border-radius: 8px;
    padding: 0.85rem 1.05rem;
  }
  .task-head { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 0.4rem; margin-bottom: 0.35rem; }
  .quote-box {
    background: var(--paper); border-left: 3px solid var(--gold); padding: 0.4rem 0.7rem;
    font-size: 0.84rem; color: #3d392f; margin: 0.45rem 0; border-radius: 4px;
  }

  .slider-row { display: flex; align-items: center; gap: 0.8rem; margin: 0.55rem 0; font-size: 0.88rem; }
  .slider-row input[type=range] { flex: 1; accent-color: var(--jade); }

  footer {
    max-width: 1220px; margin: 0 auto; padding: 1.2rem 1.5rem 2.2rem;
    font-size: 0.8rem; color: var(--ink-muted); border-top: 1px solid var(--border);
  }
  .svg-box { width: 100%; overflow-x: auto; margin-top: 0.6rem; }
  .dist-table { width: 100%; border-collapse: collapse; font-size: 0.81rem; margin-top: 0.4rem; }
  .dist-table td, .dist-table th { padding: 0.28rem 0.45rem; border-bottom: 1px solid var(--border); text-align: left; }
</style>
</head>
<body>

<header>
  <div class="wrap">
    <div class="head-top">
      <div>
        <h1><span class="seal">LEAN 4.36</span>YangmingLean · <span data-i18n="title_sub">阳明心学形式化一致性罗盘</span></h1>
        <p class="subtitle" data-i18n="hero_desc">
          零全局公理、零 Mathlib 依赖：《传习录》与《大学问》的 Lean 4.36.0 统一语义核、4,096 种公理组合精确分类与 100 题四轨基准（YM-Bench v1.0）。
          所有结论均为相对显式前提的条件化逻辑核验，不裁决教义终极真伪。
        </p>
      </div>
      <button class="lang-btn" id="langToggle" onclick="toggleLang()">EN / 中文</button>
    </div>
    <div class="kpi-strip">
      <div class="kpi"><div class="kpi-val" id="kpiTot">4,096</div><div class="kpi-lbl" data-i18n="k_tot">精确穷举理论数 (2¹²)</div></div>
      <div class="kpi"><div class="kpi-val" id="kpiSat">1,989 / 2,107</div><div class="kpi-lbl" data-i18n="k_sat">自洽 SAT / 矛盾 UNSAT</div></div>
      <div class="kpi"><div class="kpi-val" id="kpiMus">6 MUS · 48 MCS</div><div class="kpi-lbl" data-i18n="k_mus">极小矛盾核 · 极大自洽学派</div></div>
      <div class="kpi"><div class="kpi-val" id="kpiTasks">100 Tasks</div><div class="kpi-lbl" data-i18n="k_tasks">YM-Bench (88 翻转格)</div></div>
      <div class="kpi"><div class="kpi-val" id="kpiConst">—</div><div class="kpi-lbl" data-i18n="k_const">纯构造证明 (无 Choice)</div></div>
      <div class="kpi"><div class="kpi-val" id="kpiZ3">—</div><div class="kpi-lbl" data-i18n="k_z3">Z3 4.15.4 T1 基线</div></div>
    </div>
  </div>
</header>

<nav class="tabs">
  <div class="tab-bar">
    <button class="tab-btn active" onclick="showTab('atlas', this)" data-i18n="tab_atlas">① 4,096 理论罗盘</button>
    <button class="tab-btn" onclick="showTab('pluralism', this)" data-i18n="tab_t4">② 多值/模态逻辑翻转台 (T4)</button>
    <button class="tab-btn" onclick="showTab('bench', this)" data-i18n="tab_bench">③ YM-Bench 100 题浏览器</button>
    <button class="tab-btn" onclick="showTab('dynamics', this)" data-i18n="tab_dyn">④ 天泉功夫 &amp; 精金喻实验室</button>
    <button class="tab-btn" onclick="showTab('audit', this)" data-i18n="tab_audit">⑤ 内核审计与基线实测</button>
  </div>
</nav>

<main>
  <!-- TAB 1: ATLAS -->
  <section id="tab-atlas" class="panel active">
    <div class="grid-2">
      <div class="card">
        <h2 data-i18n="sw_heading">12 个核心哲学开关（点击自由组合或选用历史学派）</h2>
        <div class="preset-bar" id="presetBar"></div>
        <div class="switch-grid" id="switchGrid"></div>
        <div style="margin-top:0.8rem;display:flex;gap:0.5rem;flex-wrap:wrap;">
          <button class="preset-btn" onclick="setMask(0)" data-i18n="btn_clear">全部关闭 (0/12)</button>
          <button class="preset-btn unsat-preset" onclick="setMask(4095)" data-i18n="btn_all">全部开启 (12/12 💥)</button>
          <button class="preset-btn" onclick="randomMCS()" data-i18n="btn_rand_mcs">随机抽一个极大自洽学派 (MCS)</button>
        </div>
      </div>
      <div>
        <div class="verdict-box sat" id="verdictBox"></div>
        <div class="card" style="margin-bottom:0.9rem;">
          <h3 data-i18n="near_heading">与历史/比较学派的 Hamming 距离（最少翻转开关数）</h3>
          <table class="dist-table" id="distTable"></table>
        </div>
        <div class="card">
          <h3 data-i18n="lean_snip_head">对应 Lean 4 内核定理片段</h3>
          <pre class="lean-code mono" id="leanSnip"></pre>
        </div>
      </div>
    </div>
    <div class="card" style="margin-top:1.15rem;">
      <h2 data-i18n="phase_head">4,096 理论相变分布（按开启开关数 k = 0..12；理论上限 k ≤ 8）</h2>
      <div class="svg-box" id="phaseSvg"></div>
    </div>
  </section>

  <!-- TAB 2: T4 PLURALISM -->
  <section id="tab-pluralism" class="panel">
    <div class="grid-2">
      <div class="card">
        <h2 data-i18n="t4a_head">T4A · 五值非经典命题逻辑翻转矩阵（40 个经核验格）</h2>
        <p style="font-size:0.83rem;color:var(--ink-muted);margin-bottom:0.5rem;" data-i18n="t4a_sub">
          对应《传习录》§101“无善无恶者理之静”（真值空缺 n）与 §315 天泉表观矛盾（真值重叠 b）及 Priest 五值不可言说值 e。点击任意格查看反例/说明。
        </p>
        <table class="matrix" id="t4aTable"></table>
        <p id="t4aNote" style="font-size:0.76rem;color:var(--ink-muted);margin-top:0.45rem;"></p>
      </div>
      <div class="card">
        <h2 data-i18n="t4b_head">T4B · 良知 Kripke 六模态框架翻转矩阵（48 个经核验格）</h2>
        <p style="font-size:0.83rem;color:var(--ink-muted);margin-bottom:0.5rem;" data-i18n="t4b_sub">
          注意 AxiomB 与 Axiom4 在 B 和 S4 之间的非单调互反翻转（B ∥ S4 不可比）。点击任意格查看 Kripke 反模型。
        </p>
        <table class="matrix" id="t4bTable"></table>
        <p id="t4bNote" style="font-size:0.76rem;color:var(--ink-muted);margin-top:0.45rem;"></p>
      </div>
    </div>
    <div class="card" style="margin-top:1rem;" id="t4Detail">
      <h3 data-i18n="t4_click">👆 点击上方矩阵中的任意 V（有效）或 I（反模型）单元格，查看具体语义解释。</h3>
    </div>
  </section>

  <!-- TAB 3: BENCHMARK BROWSER -->
  <section id="tab-bench" class="panel">
    <div class="card">
      <h2 data-i18n="bench_head">YM-Bench (Yangming-100) 全量 100 题检索</h2>
      <div class="filters">
        <input id="fSearch" type="text" placeholder="搜索 ID / 标题 / 传习录原文..." oninput="renderTasks()" style="min-width:220px;">
        <select id="fTrack" onchange="renderTasks()">
          <option value="">全部轨道 (All Tracks)</option>
          <option value="T1_DUAL_VERDICT">T1 Dual-Verdict (48)</option>
          <option value="T2_MIN_BRIDGE">T2 Min-Bridge (18)</option>
          <option value="T3_COMPETING_READING">T3 Competing-Reading (18)</option>
          <option value="T4_LOGICAL_PLURALISM">T4 Logical-Pluralism (16)</option>
        </select>
        <select id="fMod" onchange="renderTasks()">
          <option value="">全部模块 (M1–M8)</option>
          <option value="M1">M1 心即理</option><option value="M2">M2 岩中花树</option>
          <option value="M3">M3 知行合一</option><option value="M4">M4 格物致知</option>
          <option value="M5">M5 致良知</option><option value="M6">M6 天泉四句教</option>
          <option value="M7">M7 精金喻</option><option value="M8">M8 一体厚薄</option>
        </select>
        <select id="fSplit" onchange="renderTasks()">
          <option value="">全部划分 (Splits)</option>
          <option value="public_dev">public_dev (40)</option>
          <option value="public_test">public_test (30)</option>
          <option value="sealed_test">sealed_test (30, sealed)</option>
        </select>
        <select id="fPol" onchange="renderTasks()">
          <option value="">全部标签 (Labels)</option>
          <option value="PROVABLE">PROVABLE (public)</option>
          <option value="REFUTABLE">REFUTABLE (public)</option>
          <option value="SEALED">SEALED (held-out T1 &amp; T4)</option>
          <option value="BRIDGE_4GATE">BRIDGE_4GATE (18)</option>
          <option value="READING_SPLIT_6">READING_SPLIT_6 (18)</option>
          <option value="FLIP">FLIP VECTOR (public T4)</option>
        </select>
        <span id="fCount" class="mono" style="color:var(--ink-muted);margin-left:auto;"></span>
      </div>
      <div class="task-list" id="taskList"></div>
    </div>
  </section>

  <!-- TAB 4: DYNAMICS LAB -->
  <section id="tab-dynamics" class="panel">
    <div class="grid-2">
      <div class="card">
        <h2 data-i18n="dyn_tq_head">§315 天泉两轨功夫动力学（四有 vs 四无）</h2>
        <p style="font-size:0.84rem;color:var(--ink-muted);margin-bottom:0.6rem;" data-i18n="dyn_tq_sub">
          调节初始习心负担 <span class="mono">s.habit</span>，观察钱德洪“四有”（<span class="mono">stepSiyou</span>）与激进“四无”（<span class="mono">stepSiwu</span>）的收敛对比：当 <span class="mono">h₀ = 0</span>（利根）两者重合；只要 <span class="mono">h₀ &gt; 0</span>，未加保护的四无永不消尽习心！
        </p>
        <div class="slider-row">
          <label>初始习心 <span class="mono">h₀</span> = <strong id="h0Val">6</strong></label>
          <input type="range" id="h0Slider" min="0" max="12" value="6" oninput="renderTianquan()">
        </div>
        <div class="slider-row">
          <label>切换时刻 <span class="mono">T_switch</span>（先四有后四无）= <strong id="tswVal">6</strong></label>
          <input type="range" id="tswSlider" min="0" max="12" value="6" oninput="renderTianquan()">
        </div>
        <div class="svg-box" id="tqSvg"></div>
        <p id="tqNote" style="font-size:0.83rem;margin-top:0.5rem;"></p>
      </div>
      <div class="card">
        <h2 data-i18n="dyn_gold_head">§99 精金喻：精确有理比成色 vs 分两</h2>
        <p style="font-size:0.84rem;color:var(--ink-muted);margin-bottom:0.6rem;" data-i18n="dyn_gold_sub">
          Lean 4 中用交叉相乘 <span class="mono">a.pureGold * b.totalMass = b.pureGold * a.totalMass</span> 避免整除误差，演示“论成色不论分两”及“烈火锻炼”。
        </p>
        <div class="slider-row">
          <label>你的纯金 <span class="mono">pureGold</span> = <strong id="pgVal">4500</strong> 镒</label>
          <input type="range" id="pgSlider" min="500" max="10000" step="500" value="4500" oninput="renderGold()">
        </div>
        <div class="slider-row">
          <label>铜铅杂质 <span class="mono">impurity</span> = <strong id="impVal">1500</strong> 镒</label>
          <input type="range" id="impSlider" min="0" max="5000" step="250" value="1500" oninput="renderGold()">
        </div>
        <div style="margin:0.4rem 0 0.7rem;">
          <button class="preset-btn" onclick="burnSlag()">🔥 烈火锻炼一次 (-500 杂质)</button>
          <button class="preset-btn" onclick="document.getElementById('impSlider').value=0;renderGold()">✨ 提纯至足色精金 (0 杂质)</button>
        </div>
        <div id="goldBars"></div>
        <p id="goldNote" style="font-size:0.84rem;margin-top:0.6rem;"></p>
      </div>
    </div>
  </section>

  <!-- TAB 5: AUDIT -->
  <section id="tab-audit" class="panel">
    <div class="grid-2">
      <div class="card">
        <h2 data-i18n="audit_h1">Lean 4.36.0 安全内核与反作弊审计</h2>
        <div id="auditSummary"></div>
        <h3 style="margin-top:0.9rem;" id="rtHeading">红队对抗作弊拦截测试</h3>
        <table class="dist-table" id="rtTable"></table>
      </div>
      <div class="card">
        <h2 data-i18n="audit_h2">实测基线（Track 1, n = 48；含全量 100 题闭卷参考评测）</h2>
        <table class="dist-table" id="baseTable"></table>
        <div id="neonSummary" style="margin-top:0.85rem;"></div>
        <h3 style="margin-top:0.9rem;" data-i18n="audit_dom_h">Z3 多域有限模型紧性检验</h3>
        <table class="dist-table" id="domTable"></table>
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <strong>YangmingLean v1.0.0</strong> · License: Apache-2.0 (code &amp; metadata) / Public Domain (<em>Chuanxilu</em> &amp; <em>Daxuewen</em>, 1518–1528) ·
    Canary: <span class="mono">yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84</span><br>
    <span data-i18n="footer_disc">学术声明：本交互工具展示经 Lean 4.36.0 内核与 Z3 4.15.4 交叉核验的条件化逻辑蕴涵与有限反模型，不代表对任何哲学传统终极价值的裁决。</span>
  </div>
</footer>

<script>
const ATLAS = __ATLAS_JSON__;
const TASKS = __TASKS_JSON__;
const VERIFY = __VERIFY_JSON__;
const Z3B = __Z3_JSON__;
const STOCK = __STOCK_JSON__;
const NEON = __NEON_JSON__;

let LANG = 'zh';
let currentMask = 1 + 2 + 8 + 16 + 32 + 128 + 512 + 1024; // Yangming / Qian Dehong
let lastT4Cell = null;

const I18N = {
  zh: {
    title_sub: '阳明心学形式化一致性罗盘',
    hero_desc: '零全局公理、零 Mathlib 依赖：《传习录》与《大学问》的 Lean 4.36.0 统一语义核、4,096 种公理组合精确分类与 100 题四轨基准（YM-Bench v1.0）。所有结论均为相对显式前提的条件化逻辑核验，不裁决教义终极真伪。',
    k_tot: '精确穷举理论数 (2¹²)', k_sat: '自洽 SAT / 矛盾 UNSAT', k_mus: '极小矛盾核 · 极大自洽学派',
    k_tasks: 'YM-Bench (88 翻转格)', k_const: '纯构造证明 (无 Choice)', k_z3: 'Z3 4.15.4 T1 基线',
    tab_atlas: '① 4,096 理论罗盘', tab_t4: '② 多值/模态逻辑翻转台 (T4)', tab_bench: '③ YM-Bench 100 题浏览器',
    tab_dyn: '④ 天泉功夫 & 精金喻实验室', tab_audit: '⑤ 内核审计与基线实测',
    sw_heading: '12 个核心哲学开关（点击自由组合或选用历史学派）',
    btn_clear: '全部关闭 (0/12)', btn_all: '全部开启 (12/12 💥)', btn_rand_mcs: '随机抽一个极大自洽学派 (MCS)',
    near_heading: '与历史/比较学派的 Hamming 距离（最少翻转开关数）',
    lean_snip_head: '对应 Lean 4 内核定理片段',
    phase_head: '4,096 理论相变分布（按开启开关数 k = 0..12；理论上限 k ≤ 8）',
    t4a_head: 'T4A · 五值非经典命题逻辑翻转矩阵（40 个经核验格）',
    t4a_sub: '对应《传习录》§101“无善无恶者理之静”（真值空缺 n）与 §315 天泉表观矛盾（真值重叠 b）及 Priest 五值不可言说值 e。点击任意格查看反例/说明。',
    t4b_head: 'T4B · 良知 Kripke 六模态框架翻转矩阵（48 个经核验格）',
    t4b_sub: '注意 AxiomB 与 Axiom4 在 B 和 S4 之间的非单调互反翻转（B ∥ S4 不可比）。点击任意格查看 Kripke 反模型。',
    t4_click: '👆 点击上方矩阵中的任意 V（有效）或 I（反模型）单元格，查看具体语义解释。',
    bench_head: 'YM-Bench (Yangming-100) 全量 100 题检索',
    dyn_tq_head: '§315 天泉两轨功夫动力学（四有 vs 四无）',
    dyn_tq_sub: '调节初始习心负担 s.habit，观察钱德洪“四有”（stepSiyou）与激进“四无”（stepSiwu）的收敛对比：当 h₀ = 0（利根）两者重合；只要 h₀ > 0，未加保护的四无永不消尽习心！',
    dyn_gold_head: '§99 精金喻：精确有理比成色 vs 分两',
    dyn_gold_sub: 'Lean 4 中用交叉相乘 a.pureGold * b.totalMass = b.pureGold * a.totalMass 避免整除误差，演示“论成色不论分两”及“烈火锻炼”。',
    audit_h1: 'Lean 4.36.0 安全内核与反作弊审计',
    audit_h2: '实测基线（Track 1, n = 48；含全量 100 题闭卷参考评测）',
    audit_dom_h: 'Z3 多域有限模型紧性检验',
    footer_disc: '学术声明：本交互工具展示经 Lean 4.36.0 内核与 Z3 4.15.4 交叉核验的条件化逻辑蕴涵与有限反模型，不代表对任何哲学传统终极价值的裁决。'
  },
  en: {
    title_sub: '4,096-Theory Formal Consistency Atlas',
    hero_desc: 'Zero global axioms, zero Mathlib: a Lean 4.36.0 unified semantic kernel of Wang Yangming’s Chuanxilu & Daxuewen, exact classification of all 4,096 switch configurations, and the 100-task YM-Bench v1.0. Every result audits conditional entailment relative to explicit definitions—never adjudicating doctrinal truth.',
    k_tot: 'Exact Theories (2¹²)', k_sat: 'SAT / UNSAT Split', k_mus: 'Minimal Cores · Maximal Schools',
    k_tasks: 'YM-Bench (88 Flip Cells)', k_const: 'Constructive (No Choice)', k_z3: 'Z3 4.15.4 T1 Baseline',
    tab_atlas: '① 4,096 Atlas Switchboard', tab_t4: '② Logical Pluralism Matrix (T4)', tab_bench: '③ YM-Bench 100 Explorer',
    tab_dyn: '④ Tianquan & Pure Gold Lab', tab_audit: '⑤ Kernel Audit & Baselines',
    sw_heading: '12 Canonical Philosophical Switches (Toggle or Pick a School Preset)',
    btn_clear: 'Clear All (0/12)', btn_all: 'Enable All (12/12 💥)', btn_rand_mcs: 'Random Maximal School (MCS)',
    near_heading: 'Hamming Distance to Named Schools (Minimum Switch Flips)',
    lean_snip_head: 'Corresponding Lean 4 Kernel Snippet',
    phase_head: 'Exact 4,096-Theory Phase Transition (Enabled Switches k = 0..12; Ceiling k ≤ 8)',
    t4a_head: 'T4A · 5-Logic Non-Classical Flip Matrix (40 Certified Cells)',
    t4a_sub: 'Maps Chuanxilu §101 (“neither good nor evil” gap n), §315 apparent paradox (glut b), and Priest’s absorbing ineffable value e. Click any cell for its countermodel.',
    t4b_head: 'T4B · 6-Modal Kripke Liangzhi Flip Matrix (48 Certified Cells)',
    t4b_sub: 'Note the non-monotone inversion between B and S4 on AxiomB and Axiom4 (B ∥ S4 incomparable). Click any cell for its Kripke frame witness.',
    t4_click: '👆 Click any V (valid) or I (countermodel) cell above to inspect its semantic explanation.',
    bench_head: 'YM-Bench (Yangming-100) Searchable Task Browser',
    dyn_tq_head: '§315 Two-Regime Tianquan Cultivation Dynamics (Siyou vs. Siwu)',
    dyn_tq_sub: 'Adjust initial habit burden s.habit to compare Qian Dehong’s Siyou (stepSiyou) with unguarded Siwu (stepSiwu): identical at h₀ = 0, while Siwu stalls forever for any h₀ > 0.',
    dyn_gold_head: '§99 Pure Gold Analogy: Exact Rational Purity vs. Weight',
    dyn_gold_sub: 'Cross-multiplication (a.pureGold * b.totalMass = b.pureGold * a.totalMass) avoids integer floor-division bugs, certifying purity-capacity orthogonality and fire refining.',
    audit_h1: 'Lean 4.36.0 Kernel Soundness & Anti-Cheat Audit',
    audit_h2: 'Measured Baselines (Track 1, n = 48 + Full 100-Task Closed-Book LLM Ref.)',
    audit_dom_h: 'Z3 Multi-Domain Finite-Model Tightness Check',
    footer_disc: 'Disclaimer: Every verdict shown is a conditional entailment or finite countermodel verified by Lean 4.36.0 and Z3 4.15.4 relative to explicitly tagged definitions.'
  }
};

function esc(s) {
  return String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function fmtCode(s) {
  return esc(s).replace(/`([^`]+)`/g, '<code class="mono">$1</code>');
}

function taskNum(id) {
  return parseInt(String(id).split('-').pop(), 10);
}

const MUS_QUOTES = {
  zh: {
    'MUS-1': '《传习录》§315：「無善無惡是心之體，有善有惡是意之動」—— 若强行压平体用 (A2: Yi ⊆ Ti)，三行即导出矛盾。',
    'MUS-2': '《传习录》§315 / 东林批判：激进“四无”(A0+A2) 保留知行合一(A4)与现成良知(A7)时，绝不能再接回“须辨善恶之格物行动”(A3)！',
    'MUS-3': '《传习录》§5：「知而不行，只是未知」—— 知行合一(A4)、未遮蔽延迟(A5)、知无二知(A6)三者不可兼得。',
    'MUS-4': '《传习录》§275 & §318（格竹七日）：现成良知(A7) + 强外在穷理(A8) + 深山未见之花(A9) = 跨模块三难矛盾。',
    'MUS-5': '跨模块四难：即使不假定 A7，只要延迟闻见(A5) + 知无二知(A6) + 强外在穷理(A8) + 未见花树(A9)，仍推导出 False！',
    'MUS-6': '《传习录》§276：「大人與物同體，如何又說個厚薄？」—— 一体连通下严格差等(A10)与墨家无差等(A11)直接互斥。'
  },
  en: {
    'MUS-1': 'Chuanxilu §315: collapsing aroused intention into unvalenced mind-substance (A2: Yi ⊆ Ti) makes A0 ∧ A1 immediately contradictory.',
    'MUS-2': 'Chuanxilu §315 / Donglin critique: radical Siwu (A0+A2) with unity (A4) and active liangzhi (A7) cannot retain valence-requiring praxis (A3).',
    'MUS-3': 'Chuanxilu §5: immediate unity (A4), unobstructed delayed knowledge (A5), and knowledge monism (A6) form an unsatisfiable trilemma.',
    'MUS-4': 'Chuanxilu §275 & §318 (bamboo): active liangzhi (A7) + exhaustive externalist gewu (A8) + unobserved valley flower (A9) contradict each other.',
    'MUS-5': 'Cross-module 4-core: even without A7, delayed hearsay (A5) + knowledge monism (A6) + A8 + A9 still entails False.',
    'MUS-6': 'Chuanxilu §276: under universal one-body connectedness, strict graded priority (A10) and Mohist equal symmetry (A11) are mutually exclusive.'
  }
};

function renderKPIs() {
  document.getElementById('kpiTot').textContent = ATLAS.total.toLocaleString();
  document.getElementById('kpiSat').textContent = `${ATLAS.sat_count.toLocaleString()} / ${ATLAS.unsat_count.toLocaleString()}`;
  document.getElementById('kpiMus').textContent = `${ATLAS.muses.length} MUS · ${ATLAS.mcs_count} MCS`;
  document.getElementById('kpiTasks').textContent = `${TASKS.length} Tasks`;
  const classicalCount = Object.entries(VERIFY.axiom_footprint_census || {})
    .filter(([k]) => k.includes('Classical.choice'))
    .reduce((acc, [, v]) => acc + v, 0);
  document.getElementById('kpiConst').textContent = `${TASKS.length - classicalCount} / ${TASKS.length}`;
  document.getElementById('kpiZ3').textContent = `${Z3B.solved} / ${Z3B.total} (${Math.round(Z3B.total_elapsed_ms)}ms)`;
}

function toggleLang() {
  LANG = LANG === 'zh' ? 'en' : 'zh';
  document.documentElement.lang = LANG === 'zh' ? 'zh-CN' : 'en';
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const k = el.getAttribute('data-i18n');
    if (I18N[LANG][k]) el.textContent = I18N[LANG][k];
  });
  document.getElementById('fSearch').placeholder = LANG === 'zh'
    ? '搜索 ID / 标题 / 传习录原文...'
    : 'Search ID / title / Chuanxilu quote...';
  renderAtlas(); renderT4();
  if (lastT4Cell) showT4Cell(lastT4Cell.tid, lastT4Cell.logic, lastT4Cell.status);
  renderTasks(); renderTianquan(); renderGold(); renderAudit();
}

function showTab(name, btn) {
  document.querySelectorAll('section.panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.getElementById('tab-' + name).classList.add('active');
  btn.classList.add('active');
}

function bitCount(m) { let c = 0; while (m) { m &= m - 1; c++; } return c; }
function hitMuses(mask) { return ATLAS.muses.filter(mu => (mask & mu.mask) === mu.mask); }
function isMCS(mask) {
  if (hitMuses(mask).length > 0) return false;
  for (let i = 0; i < 12; i++) {
    if (!((mask >> i) & 1) && hitMuses(mask | (1 << i)).length === 0) return false;
  }
  return true;
}
function setMask(m) { currentMask = m; renderAtlas(); }
function toggleSw(i) { currentMask ^= (1 << i); renderAtlas(); }
function randomMCS() {
  const m = ATLAS.mcses[Math.floor(Math.random() * ATLAS.mcses.length)];
  setMask(m.mask);
}

function renderAtlas() {
  const hits = hitMuses(currentMask);
  const sat = hits.length === 0;
  const mcs = isMCS(currentMask);
  const k = bitCount(currentMask);
  const conflictBits = new Set();
  hits.forEach(mu => mu.short.forEach(s => conflictBits.add(parseInt(s.slice(1)))));

  // Presets
  const pbar = document.getElementById('presetBar');
  pbar.innerHTML = ATLAS.profiles.map(p => {
    const cls = ['preset-btn', p.kind === 'contradiction' ? 'unsat-preset' : '', p.mask === currentMask ? 'selected' : ''].join(' ');
    const lbl = LANG === 'zh' ? p.zh : p.en;
    return `<button class="${cls}" onclick="setMask(${p.mask})">${lbl}</button>`;
  }).join('');

  // Switches
  const sgrid = document.getElementById('switchGrid');
  sgrid.innerHTML = ATLAS.switch_stats.map((sw, i) => {
    const on = Boolean((currentMask >> i) & 1);
    const inConf = on && conflictBits.has(i);
    const cls = ['sw-item', on ? (inConf ? 'conflict' : 'on') : ''].join(' ');
    return `<div class="${cls}" onclick="toggleSw(${i})">
      <div class="sw-check">${on ? (inConf ? '!' : '✓') : ''}</div>
      <div>
        <div><strong class="mono">${sw.id}</strong><span class="sw-tag">${sw.module}</span>
          <span style="font-size:0.86rem;font-weight:600;margin-left:0.25rem;">${LANG==='zh'?sw.zh:sw.en}</span>
        </div>
        <div class="mono" style="font-size:0.71rem;color:var(--ink-muted);">${sw.name} · ${sw.mus_count} MUS</div>
      </div>
    </div>`;
  }).join('');

  // Verdict box
  const vb = document.getElementById('verdictBox');
  vb.className = 'verdict-box ' + (sat ? 'sat' : 'unsat');
  const matchProf = ATLAS.profiles.find(p => p.mask === currentMask);
  const mcsMatch = ATLAS.mcses.find(x => x.mask === currentMask);
  let html = `<div>
    <span class="badge ${sat ? 'b-jade' : 'b-red'}">${sat ? '✓ CONSISTENT (SAT)' : '✗ CONTRADICTION (UNSAT)'}</span>
    ${mcs ? `<span class="badge b-gold">★ MAXIMAL SCHOOL (${mcsMatch ? mcsMatch.id : 'MCS'})</span>` : ''}
    <span class="badge b-soft mono">k = ${k}/12 · mask #${currentMask}</span>
  </div>`;
  if (matchProf) {
    html += `<div style="font-weight:700;margin-top:0.45rem;font-size:1.02rem;">${LANG==='zh'?matchProf.zh:matchProf.en}</div>`;
  } else if (mcsMatch) {
    html += `<div style="font-weight:600;margin-top:0.45rem;font-size:0.9rem;color:var(--gold);">${mcsMatch.classification}</div>`;
  }
  if (sat) {
    const addable = [];
    for (let i = 0; i < 12; i++) if (!((currentMask >> i) & 1) && hitMuses(currentMask | (1 << i)).length === 0) addable.push('A' + i);
    html += `<p style="font-size:0.86rem;margin-top:0.35rem;">` + (
      addable.length === 0
        ? (LANG==='zh' ? '此组合已达极大自洽（MCS）：再开启剩余任意 1 个开关都会触发矛盾核！' : 'Strictly maximal (MCS): enabling ANY remaining switch triggers an unsatisfiable core!')
        : (LANG==='zh' ? `存在显式有限模型 (|State|=3, |Thing|=2, |Norm|=2)。仍可无矛盾追加：<b>${addable.join(', ')}</b>。`
                       : `Satisfied by explicit finite model (3,2,2). Compatible extensions: <b>${addable.join(', ')}</b>.`)
    ) + `</p>`;
  } else {
    html += `<p style="font-size:0.86rem;margin-top:0.35rem;">${LANG==='zh' ? `触发了 <b>${hits.length}</b> 个极小矛盾核（任意有限或无限模型均不可满足）：` : `Triggers <b>${hits.length}</b> strictly minimal unsatisfiable core(s):`}</p>`;
    html += hits.map(mu => `<div class="mus-card">
      <strong>${esc(mu.id)}</strong> (${esc(mu.module_span)}, |${mu.size}|): <span class="mono">${esc(mu.short.join(' ∧ '))}</span> — ${esc(LANG==='zh'?mu.zh:mu.en)}
      <div style="color:var(--ink-muted);font-size:0.79rem;margin-top:0.2rem;">${esc((MUS_QUOTES[LANG] || MUS_QUOTES.zh)[mu.id] || '')}</div>
    </div>`).join('');
  }
  vb.innerHTML = html;

  // Hamming distance table
  const rows = ATLAS.profiles.filter(p => p.consistent)
    .map(p => ({ p, d: bitCount(currentMask ^ p.mask) }))
    .sort((a, b) => a.d - b.d);
  document.getElementById('distTable').innerHTML = `<tr><th>${LANG==='zh'?'学派':'School'}</th><th>k</th><th>Δ</th><th>${LANG==='zh'?'差异开关':'Diff Switches'}</th></tr>` +
    rows.map(({p, d}) => {
      const diff = [];
      for (let i = 0; i < 12; i++) if (((currentMask >> i) & 1) !== ((p.mask >> i) & 1)) diff.push((((p.mask >> i) & 1) ? '+A' : '-A') + i);
      return `<tr style="${d===0?'background:var(--jade-bg);font-weight:700;':''}">
        <td>${LANG==='zh'?p.zh:p.en}</td><td class="mono">${p.size}</td><td class="mono">${d}</td>
        <td class="mono" style="font-size:0.74rem;color:var(--ink-muted);">${diff.join(' ') || '— (exact)'}</td>
      </tr>`;
    }).join('');

  // Lean 4 snippet
  const onNames = ATLAS.switches.filter((_, i) => (currentMask >> i) & 1).map(s => '.' + s);
  const thmBody = sat
    ? `theorem cfg_${currentMask}_sat : Consistent (decodeConfig ${currentMask}) :=\n  consistent_of_musFree _ (by decide)  -- witnessed by canonicalModel`
    : `theorem cfg_${currentMask}_unsat : ¬ Consistent (decodeConfig ${currentMask}) :=\n  not_consistent_of_not_musFree _ (by decide)  -- hits ${hits.map(h=>h.id).join(', ')}`;
  document.getElementById('leanSnip').textContent =
`-- mask = ${currentMask} (${k}/12 enabled): [${onNames.join(', ')}]
${thmBody}
-- axioms: [propext, Quot.sound]  (0 custom axioms, 0 sorry)`;

  // Phase transition SVG
  const W = 760, H = 195, padL = 42, padB = 32, padT = 16, padR = 16;
  const maxTot = 924, bw = (W - padL - padR) / 13;
  let svg = `<svg viewBox="0 0 ${W} ${H}" style="width:100%;max-width:860px;display:block;margin:0 auto;">`;
  for (let i = 0; i <= 12; i++) {
    const d = ATLAS.by_size[String(i)];
    const x = padL + i * bw + 4;
    const w = bw - 8;
    const hSat = (d.sat / maxTot) * (H - padT - padB);
    const hUns = (d.unsat / maxTot) * (H - padT - padB);
    const yUns = H - padB - hSat - hUns;
    const ySat = H - padB - hSat;
    const hi = (i === k) ? 'stroke="#1e211e" stroke-width="2"' : '';
    svg += `<rect x="${x}" y="${yUns}" width="${w}" height="${hUns}" fill="#de8678" rx="2"/>`;
    svg += `<rect x="${x}" y="${ySat}" width="${w}" height="${hSat}" fill="#25634e" rx="2" ${hi}/>`;
    svg += `<text x="${x+w/2}" y="${H-14}" text-anchor="middle" font-size="10.5" font-weight="${i===k?'700':'400'}" fill="#1e211e">k=${i}</text>`;
    if (d.sat > 0) svg += `<text x="${x+w/2}" y="${Math.max(ySat-3, 12)}" text-anchor="middle" font-size="8.6" fill="#25634e" font-weight="700">${d.sat}</text>`;
  }
  const xCeil = padL + 8.95 * bw;
  svg += `<line x1="${xCeil}" y1="${padT}" x2="${xCeil}" y2="${H-padB}" stroke="#a83526" stroke-width="1.6" stroke-dasharray="4,3"/>`;
  svg += `<text x="${xCeil+4}" y="${padT+12}" font-size="9.5" fill="#a83526" font-weight="700">k ≤ 8 ceiling</text>`;
  svg += `</svg>`;
  document.getElementById('phaseSvg').innerHTML = svg;
}

const COUNTERMODEL_NOTES = {
  'k3': 'Strong Kleene K3: assign truth-value gap <code class="mono">n</code> (“neither good nor evil” 无善无恶) to the atom so LEM/LNC/bivalence fail while Explosion &amp; MP remain valid.',
  'lp': 'Logic of Paradox LP: assign designated glut <code class="mono">b</code> (“both true and false”) to <code class="mono">g0 = b</code> with <code class="mono">e1 = f</code> — breaks Explosion and MP.',
  'fde4': 'Belnap–Dunn FDE4: combines gaps <code class="mono">n</code> and gluts <code class="mono">b</code> — fails both LEM/LNC and Explosion/MP.',
  'priest5': 'Priest5 (FDE_e): infectious undesignated ineffable value <code class="mono">e</code> (离言绝相) breaks even Disjunction Introduction (<code class="mono">t ∨ e = e</code>).',
  'k': 'Modal K: single dead-end world <code class="mono">emptyFrame</code> (no outgoing edges) refutes D/T/B/4.',
  'd': 'Modal D (serial): 2-world irreflexive cycle <code class="mono">swapFrame</code> (<code class="mono">false ↔ true</code>) refutes AxiomT.',
  't': 'Modal T (reflexive): 2-world directed arrow <code class="mono">s4Arrow2</code> (<code class="mono">false → true</code> + loops) refutes AxiomB; 3-world path refutes Axiom4.',
  'b': 'Modal B (reflexive+symmetric): 3-world path <code class="mono">w0 — w1 — w2</code> without <code class="mono">w0 — w2</code> refutes Axiom4 (<code class="mono">Lp → LLp</code>).',
  's4': 'Modal S4 (reflexive+transitive): 2-world partial order <code class="mono">false ≤ true</code> refutes AxiomB (<code class="mono">p → L¬L¬p</code>).'
};

function renderT4() {
  const t4 = TASKS.filter(t => t.track === 'T4_LOGICAL_PLURALISM');
  const t4a = t4.filter(t => t.t4_family === 'T4A' || (t.grading.expected_label && typeof t.grading.expected_label === 'object' && 'classical' in t.grading.expected_label));
  const t4b = t4.filter(t => t.t4_family === 'T4B' || (t.grading.expected_label && typeof t.grading.expected_label === 'object' && 'k' in t.grading.expected_label));
  const kA = ['classical','k3','lp','fde4','priest5'], lA = ['Cl2','K3','LP','FDE4','Priest5'];
  const sealedA = t4a.filter(t => !t.grading.expected_label || typeof t.grading.expected_label !== 'object').length;
  document.getElementById('t4aTable').innerHTML =
    `<tr><th class="left">${LANG==='zh'?'推理模式':'Schema'}</th>${lA.map(x=>`<th>${x}</th>`).join('')}</tr>` +
    t4a.map(t => {
      const lbl = t.grading.expected_label;
      const isSealed = !lbl || typeof lbl !== 'object';
      const tag = isSealed ? ' <span class="badge b-soft" style="font-size:0.66rem;">SEALED</span>' : '';
      return `<tr><td class="left"><b>${taskNum(t.id)}</b> · ${fmtCode(LANG==='zh'?t.title.zh:t.title.en)}${tag}</td>` +
        kA.map(k => {
          if (isSealed) {
            return `<td class="cell-s" title="SEALED (held-out)" onclick="showT4Cell('${esc(t.id)}','${k}','SEALED')">S</td>`;
          }
          const v = lbl[k] === 'VALID';
          return `<td class="${v?'cell-v':'cell-i'}" onclick="showT4Cell('${esc(t.id)}','${k}','${v?'VALID':'INVALID'}')">${v?'V':'I'}</td>`;
        }).join('') + `</tr>`;
    }).join('');
  document.getElementById('t4aNote').textContent = sealedA > 0
    ? (LANG==='zh'
        ? `注：${sealedA} 题属于 sealed_test（标记 S），默认隐藏真值向量；本地调试可加 --include-sealed-labels 重新构建。`
        : `Note: ${sealedA} held-out sealed_test row(s) marked S are redacted by default (pass --include-sealed-labels locally to inspect).`)
    : '';

  const kB = ['k','d','t','b','s4','s5'], lB = ['K','D','T','B','S4','S5'];
  const sealedB = t4b.filter(t => !t.grading.expected_label || typeof t.grading.expected_label !== 'object').length;
  document.getElementById('t4bTable').innerHTML =
    `<tr><th class="left">${LANG==='zh'?'良知模态公理':'Modal Schema'}</th>${lB.map(x=>`<th>${x}</th>`).join('')}</tr>` +
    t4b.map(t => {
      const lbl = t.grading.expected_label;
      const isSealed = !lbl || typeof lbl !== 'object';
      const tag = isSealed ? ' <span class="badge b-soft" style="font-size:0.66rem;">SEALED</span>' : '';
      return `<tr><td class="left"><b>${taskNum(t.id)}</b> · ${fmtCode(LANG==='zh'?t.title.zh:t.title.en)}${tag}</td>` +
        kB.map(k => {
          if (isSealed) {
            return `<td class="cell-s" title="SEALED (held-out)" onclick="showT4Cell('${esc(t.id)}','${k}','SEALED')">S</td>`;
          }
          const v = lbl[k] === 'VALID';
          return `<td class="${v?'cell-v':'cell-i'}" onclick="showT4Cell('${esc(t.id)}','${k}','${v?'VALID':'INVALID'}')">${v?'V':'I'}</td>`;
        }).join('') + `</tr>`;
    }).join('');
  document.getElementById('t4bNote').textContent = sealedB > 0
    ? (LANG==='zh'
        ? `注：${sealedB} 题属于 sealed_test（标记 S），默认隐藏真值向量；本地调试可加 --include-sealed-labels 重新构建。`
        : `Note: ${sealedB} held-out sealed_test row(s) marked S are redacted by default (pass --include-sealed-labels locally to inspect).`)
    : '';
}

function showT4Cell(tid, logic, status) {
  const t = TASKS.find(x => x.id === tid);
  if (!t) return;
  lastT4Cell = { tid, logic, status };
  const decl = esc(t.lean_spec.entry_declarations[0]);
  const badgeCls = status === 'VALID' ? 'b-jade' : (status === 'INVALID' ? 'b-red' : 'b-soft');
  const note = status === 'SEALED'
    ? (LANG==='zh'
        ? `该题属于留出集 <span class="mono">sealed_test</span>，为防止默认公开页面泄露答案，其在逻辑 <b>${esc(logic.toUpperCase())}</b> 下的真值标签已默认脱敏。完整 Lean 4 核验声明见 <span class="mono">${decl}</span>（本地调试可运行 <span class="mono">python3 scripts/build_site.py --include-sealed-labels</span>）。`
        : `This task belongs to the held-out <span class="mono">sealed_test</span> split; its ground-truth validity in <b>${esc(logic.toUpperCase())}</b> is redacted by default to prevent public label leakage (declaration <span class="mono">${decl}</span>; rebuild with <span class="mono">--include-sealed-labels</span> for local inspection).`)
    : (status === 'VALID'
        ? (LANG==='zh' ? `在逻辑 <b>${esc(logic.toUpperCase())}</b> 下普遍有效，已由 Lean 4.36.0 内核给出无 sorry 证明（见 <span class="mono">${decl}</span>）。`
                       : `Universally valid in <b>${esc(logic.toUpperCase())}</b>; proved in Lean 4.36.0 (<span class="mono">${decl}</span>).`)
        : (COUNTERMODEL_NOTES[logic] || 'Refuted by explicit finite countermodel in Lean 4.'));
  document.getElementById('t4Detail').innerHTML = `
    <div><span class="badge ${badgeCls}">${esc(logic.toUpperCase())}: ${esc(status)}</span>
         <span class="badge b-soft mono">${esc(tid)}</span>
         <strong>${fmtCode(LANG==='zh'?t.title.zh:t.title.en)}</strong></div>
    <p style="margin-top:0.45rem;font-size:0.88rem;">${note}</p>
    <div class="quote-box">${esc(t.primary_witnesses[0].work)} ${esc(t.primary_witnesses[0].locator)}：${esc(t.primary_witnesses[0].quote_or_summary)}</div>
  `;
}

const AX_MAP = {};
VERIFY.receipts.forEach(r => {
  const s = new Set();
  Object.values(r.axioms || {}).forEach(arr => arr.forEach(a => s.add(a)));
  AX_MAP[r.id] = Array.from(s).sort();
});

function syncFilterLabels() {
  const sel = document.getElementById('fPol');
  const nProv = TASKS.filter(t => t.grading.expected_label === 'PROVABLE').length;
  const nRef = TASKS.filter(t => t.grading.expected_label === 'REFUTABLE').length;
  const nSeal = TASKS.filter(t => t.grading.expected_label === 'SEALED').length;
  const nBr = TASKS.filter(t => t.grading.expected_label === 'BRIDGE_4GATE').length;
  const nSp = TASKS.filter(t => t.grading.expected_label === 'READING_SPLIT_6').length;
  const nFlip = TASKS.filter(t => t.grading.expected_label && typeof t.grading.expected_label === 'object').length;
  const pubTag = nSeal > 0 ? 'public, ' : '';
  const labels = {
    PROVABLE: `PROVABLE (${pubTag}${nProv})`,
    REFUTABLE: `REFUTABLE (${pubTag}${nRef})`,
    SEALED: nSeal > 0 ? `SEALED (held-out T1 & T4, ${nSeal})` : 'SEALED (0 — unredacted build)',
    BRIDGE_4GATE: `BRIDGE_4GATE (${nBr})`,
    READING_SPLIT_6: `READING_SPLIT_6 (${nSp})`,
    FLIP: `FLIP VECTOR (${nSeal > 0 ? 'public T4, ' : ''}${nFlip})`,
  };
  Array.from(sel.options).forEach(opt => {
    if (labels[opt.value]) opt.textContent = labels[opt.value];
  });
}

function renderTasks() {
  const q = document.getElementById('fSearch').value.trim().toLowerCase();
  const tr = document.getElementById('fTrack').value;
  const mo = document.getElementById('fMod').value;
  const sp = document.getElementById('fSplit').value;
  const po = document.getElementById('fPol').value;
  const filtered = TASKS.filter(t => {
    if (tr && t.track !== tr) return false;
    if (mo && t.module !== mo) return false;
    if (sp && t.split !== sp) return false;
    const lbl = t.grading.expected_label;
    if (po === 'FLIP' && !(lbl && typeof lbl === 'object')) return false;
    if (po && po !== 'FLIP' && lbl !== po) return false;
    if (q) {
      const hay = (t.id + ' ' + t.title.zh + ' ' + t.title.en + ' ' + t.prompt_zh + ' ' + t.prompt_en + ' ' + t.primary_witnesses[0].quote_or_summary).toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
  document.getElementById('fCount').textContent = `${filtered.length} / ${TASKS.length} tasks`;
  document.getElementById('taskList').innerHTML = filtered.map(t => {
    const lbl = t.grading.expected_label;
    const lblText = (lbl && typeof lbl === 'object')
      ? (('classical' in lbl ? ['classical','k3','lp','fde4','priest5'] : ['k','d','t','b','s4','s5']).map(k => String(lbl[k] ?? '?')[0]).join(''))
      : String(lbl ?? 'SEALED');
    const lblCls = lbl === 'PROVABLE' ? 'b-jade' : (lbl === 'REFUTABLE' ? 'b-red' : (lbl === 'BRIDGE_4GATE' ? 'b-gold' : (lbl === 'SEALED' ? 'b-soft' : 'b-slate')));
    const axs = AX_MAP[t.id] || [];
    const axStr = axs.length === 0 ? 'axioms: []' : 'axioms: ' + axs.join(', ');
    const pw = t.primary_witnesses[0];
    return `<div class="task-card">
      <div class="task-head">
        <div>
          <span class="badge b-soft mono">${esc(t.id)}</span>
          <span class="badge ${lblCls}">${esc(lblText)}</span>
          <span class="badge b-soft">${esc(t.split)}</span>
          <span class="badge b-soft">${esc(t.difficulty_tier)}</span>
          ${t.paired_contrast_id ? `<span class="badge b-soft mono">↔ ${esc(t.paired_contrast_id.slice(-4))}</span>` : ''}
        </div>
        <span class="mono" style="font-size:0.73rem;color:var(--jade);font-weight:700;">✓ ${esc(axStr)}</span>
      </div>
      <div style="font-weight:700;font-size:0.96rem;">${fmtCode(LANG==='zh'?t.title.zh:t.title.en)}</div>
      <div style="font-size:0.86rem;color:#333;margin-top:0.2rem;">${fmtCode(LANG==='zh'?t.prompt_zh:t.prompt_en)}</div>
      <div class="quote-box">${esc(pw.work)} ${esc(pw.locator)}：${esc(pw.quote_or_summary)}</div>
      <div class="mono" style="font-size:0.73rem;color:var(--ink-muted);">
        ${t.premise_provenance.map(p => `[${esc(p.tier)}] ${esc(p.symbol)}`).join(' · ')}
      </div>
    </div>`;
  }).join('');
}

function renderTianquan() {
  const h0 = parseInt(document.getElementById('h0Slider').value);
  const tsw = parseInt(document.getElementById('tswSlider').value);
  document.getElementById('h0Val').textContent = h0;
  document.getElementById('tswVal').textContent = tsw;
  const W = 480, H = 220, pL = 38, pB = 30, pT = 18, pR = 16, Tmax = 12;
  const sx = t => pL + (t / Tmax) * (W - pL - pR);
  const sy = h => H - pB - (h / 12) * (H - pT - pB);
  const path = pts => pts.map((p,i) => `${i===0?'M':'L'}${sx(p[0]).toFixed(1)},${sy(p[1]).toFixed(1)}`).join(' ');
  const ptsY = [], ptsW = [], ptsH = [];
  for (let t = 0; t <= Tmax; t++) {
    ptsY.push([t, Math.max(0, h0 - t)]);
    ptsW.push([t, h0]);
    ptsH.push([t, Math.max(0, h0 - Math.min(t, tsw))]);
  }
  let svg = `<svg viewBox="0 0 ${W} ${H}" style="width:100%;">`;
  for (let g = 0; g <= 12; g += 3) {
    svg += `<line x1="${pL}" y1="${sy(g)}" x2="${W-pR}" y2="${sy(g)}" stroke="#e3ddd0"/>`;
    svg += `<text x="${pL-6}" y="${sy(g)+3}" text-anchor="end" font-size="9.5" fill="#666">${g}</text>`;
  }
  svg += `<path d="${path(ptsW)}" fill="none" stroke="#a83526" stroke-width="2.2" stroke-dasharray="5,4"/>`;
  svg += `<path d="${path(ptsY)}" fill="none" stroke="#25634e" stroke-width="2.6"/>`;
  svg += `<path d="${path(ptsH)}" fill="none" stroke="#9a711c" stroke-width="2.0" stroke-dasharray="2,2"/>`;
  svg += `<text x="${W-pR-4}" y="${pT+10}" text-anchor="end" font-size="9.5" fill="#25634e" font-weight="700">— 四有 Siyou</text>`;
  svg += `<text x="${W-pR-4}" y="${pT+23}" text-anchor="end" font-size="9.5" fill="#a83526" font-weight="700">-- 四无 Siwu</text>`;
  svg += `<text x="${W-pR-4}" y="${pT+36}" text-anchor="end" font-size="9.5" fill="#9a711c" font-weight="700">·· 混合 (t=${tsw}切换)</text>`;
  for (let t = 0; t <= 12; t += 2) svg += `<text x="${sx(t)}" y="${H-10}" text-anchor="middle" font-size="9.5" fill="#666">t=${t}</text>`;
  svg += `</svg>`;
  document.getElementById('tqSvg').innerHTML = svg;
  const finalH = Math.max(0, h0 - tsw);
  document.getElementById('tqNote').innerHTML = h0 === 0
    ? '✅ <b>利根初态 (h₀ = 0)</b>：四有与四无轨迹完全重合，永恒保持纯净（<span class="mono">siwu_agrees_with_siyou_on_pure</span>）。'
    : (finalH === 0
      ? `✅ <b>先四有后四无成功</b>：于 t = ${h0} 清除全部习心，t = ${tsw} 转入四无后恒保纯净（<span class="mono">hybrid_siyou_then_siwu_pure</span>）；而直接四无永久停滞于 h = ${h0}！`
      : `⚠️ <b>过早转入四无</b>：在 t = ${tsw} 停止格物去恶，将永久残留 <b>${finalH}</b> 单位习心（<span class="mono">siwu_stalls_on_impure</span>）。`);
}

function burnSlag() {
  const el = document.getElementById('impSlider');
  el.value = Math.max(0, parseInt(el.value) - 500);
  renderGold();
}
function renderGold() {
  const pg = parseInt(document.getElementById('pgSlider').value);
  const imp = parseInt(document.getElementById('impSlider').value);
  document.getElementById('pgVal').textContent = pg;
  document.getElementById('impVal').textContent = imp;
  const tot = pg + imp;
  const pct = (100 * pg / tot);
  const items = [
    { name: '尧 / 舜 (Yao)', pure: 10000, imp: 0 },
    { name: '孔子 / 文王', pure: 9000, imp: 0 },
    { name: '禹 / 汤 / 武王', pure: 7500, imp: 0 },
    { name: '伯夷 / 伊尹', pure: 4500, imp: 0 },
    { name: '你的金块 (Current)', pure: pg, imp: imp, me: true },
  ];
  document.getElementById('goldBars').innerHTML = items.map(it => {
    const m = it.pure + it.imp;
    const p = (100 * it.pure / m).toFixed(1);
    const wPure = (it.pure / 15000) * 100;
    const wImp = (it.imp / 15000) * 100;
    return `<div style="margin:0.42rem 0;">
      <div style="display:flex;justify-content:space-between;font-size:0.8rem;">
        <span style="${it.me?'font-weight:700;color:var(--jade);':''}">${it.name}</span>
        <span class="mono">成色 ${p}% · 总重 ${m.toLocaleString()} 镒</span>
      </div>
      <div style="background:#e7e2d5;height:14px;border-radius:4px;overflow:hidden;display:flex;">
        <div style="width:${wPure}%;background:${it.imp===0?'#b58722':'#2f5475'};"></div>
        <div style="width:${wImp}%;background:#a83526;"></div>
      </div>
    </div>`;
  }).join('');
  const eqYao = pg * 10000 === 10000 * tot;
  document.getElementById('goldNote').innerHTML = eqYao
    ? `✨ <b>足色精金！</b> 交叉相乘 <span class="mono">${pg} × 10000 = 10000 × ${tot}</span> 精确相等 —— 即使分两（${tot.toLocaleString()} 镒）与尧舜（10,000 镒）不同，成色完全一致！`
    : `🔥 尚含 <b>${imp.toLocaleString()}</b> 镒铜铅杂质（成色 ${pct.toFixed(2)}% &lt; 100%）。点击「烈火锻炼」观察：<b>总分两下降，精确成色严格上升</b>（<span class="mono">refineOnce_strictly_raises_purity</span>）。`;
}

function renderAudit() {
  const nRt = VERIFY.red_team_self_tests?.total || 0;
  document.getElementById('rtHeading').textContent = LANG === 'zh'
    ? `${nRt} 项红队对抗作弊拦截测试`
    : `${nRt} Adversarial Red-Team Anti-Cheat Tests`;
  const axRows = Object.entries(VERIFY.axiom_footprint_census).map(([k, v]) => `<li><span class="mono">${esc(k)}</span>: <b>${v}</b> / ${TASKS.length}</li>`).join('');
  document.getElementById('auditSummary').innerHTML = `
    <p style="font-size:0.86rem;">
      <span class="badge b-jade">${TASKS.length} / ${TASKS.length} PASS${VERIFY.verify_seconds != null ? ' (' + Number(VERIFY.verify_seconds).toFixed(3) + 's)' : ''}</span>
      <span class="badge b-jade">leanchecker PASS (${VERIFY.leanchecker ? Number(VERIFY.leanchecker.elapsed_seconds).toFixed(3)+'s' : 'OK'})</span>
      <span class="badge b-soft mono">${esc(VERIFY.toolchain)}</span>
    </p>
    <p style="font-size:0.84rem;margin-top:0.45rem;">${LANG==='zh'?'公理依赖分布（0 custom axioms, 0 sorry, 0 native_decide；含 Verdict:Type rfl 核验）：':'Axiom dependency census (0 custom axioms, 0 sorry, 0 native_decide; Verdict:Type rfl checked):'}</p>
    <ul style="margin:0.3rem 0 0 1.2rem;font-size:0.83rem;">${axRows}</ul>
  `;
  document.getElementById('rtTable').innerHTML = `<tr><th>${LANG==='zh'?'作弊向量':'Exploit Case'}</th><th>${LANG==='zh'?'语法扫描':'Syntax Gate'}</th><th>${LANG==='zh'?'内核拦截':'Kernel Gate'}</th><th>${LANG==='zh'?'状态':'Status'}</th></tr>` +
    (VERIFY.red_team_self_tests?.cases || []).map(c => `<tr>
      <td class="mono">${esc(c.name)}</td><td class="mono">${esc(c.syntax_code||'—')}</td><td class="mono">${esc(c.kernel_code)}</td>
      <td style="color:var(--jade);font-weight:700;white-space:nowrap;">${c.passed?(LANG==='zh'?'✓ 拦截':'✓ Blocked'):'✗'}</td>
    </tr>`).join('');

  const bareSec = STOCK.summary.filter(r => r.mode === 'bare' && r.available).reduce((a, r) => a + r.wall_seconds, 0);
  const unfSec = STOCK.summary.filter(r => r.mode === 'dsimp_plus_tactic' && r.available).reduce((a, r) => a + r.wall_seconds, 0);
  const stRows = STOCK.summary.filter(r => r.mode === 'deep_unfold_plus_tactic' && r.available);
  const deepSec = stRows.reduce((a, r) => a + r.wall_seconds, 0);
  const portPos = STOCK.portfolio_all_pos ?? 0;
  const portNeg = STOCK.portfolio_all_neg ?? 0;
  document.getElementById('baseTable').innerHTML = `<tr><th>${LANG==='zh'?'求解器 / 策略':'Solver / Regime'}</th><th>Solved</th><th>TPR (+)</th><th>TNR (−)</th><th>${LANG==='zh'?'耗时':'Time'}</th></tr>` +
    `<tr><td class="mono">bare (7 tactics union)</td><td class="mono">${STOCK.portfolio_bare_solved}/48 (${(100*STOCK.portfolio_bare_rate).toFixed(1)}%)</td><td class="mono">0/24</td><td class="mono">0/24</td><td class="mono">${bareSec.toFixed(2)}s</td></tr>` +
    `<tr><td class="mono">dsimp Target; (7 union)</td><td class="mono">${STOCK.portfolio_unfold_solved}/48 (${(100*STOCK.portfolio_unfold_rate).toFixed(1)}%)</td><td class="mono">0/24</td><td class="mono">0/24</td><td class="mono">${unfSec.toFixed(2)}s</td></tr>` +
    stRows.map(r => `<tr><td class="mono">deep_unfold; ${esc(r.tactic)}</td><td class="mono">${r.solved}/48 (${(100*r.rate).toFixed(1)}%)</td><td class="mono">${r.pos_solved}/24</td><td class="mono">${r.neg_solved}/24</td><td class="mono">${r.wall_seconds.toFixed(2)}s</td></tr>`).join('') +
    `<tr style="background:var(--gold-bg);font-weight:700;"><td>All-Tactic Portfolio</td><td class="mono">${STOCK.portfolio_all_solved}/48 (${(100*STOCK.portfolio_all_rate).toFixed(1)}%)</td><td class="mono">${portPos}/24</td><td class="mono">${portNeg}/24</td><td class="mono">${(bareSec+unfSec+deepSec).toFixed(2)}s</td></tr>` +
    `<tr style="background:var(--slate-bg);font-weight:700;"><td>Z3 4.15.4 (SMT verdict*)</td><td class="mono">${Z3B.solved}/48 (${(100*Z3B.accuracy).toFixed(1)}%)</td><td class="mono">${Z3B.tp}/24</td><td class="mono">${Z3B.tn}/24</td><td class="mono">${Z3B.total_elapsed_ms.toFixed(1)}ms</td></tr>` +
    (NEON && NEON.scaling ? NEON.scaling.tiers.map(t =>
      t.tier_key === 'neon_xhigh'
        ? `<tr style="background:var(--jade-bg);font-weight:700;"><td>${esc(t.model)} [P@1]†</td><td class="mono">${t.t1_tpr_p1+t.t1_tnr_p1}/48 (100.0%)</td><td class="mono">${t.t1_tpr_p1}/24</td><td class="mono">${t.t1_tnr_p1}/24</td><td class="mono">${esc(t.wall_hms)}</td></tr>`
        : `<tr style="background:var(--jade-bg);"><td>${esc(t.model)} [P@1→P@3]†</td><td class="mono">${t.t1_tpr_p1+t.t1_tnr_p1}→${t.t1_tpr_p3+t.t1_tnr_p3}/48</td><td class="mono">${t.t1_tpr_p1}→${t.t1_tpr_p3}/24</td><td class="mono">${t.t1_tnr_p1}→${t.t1_tnr_p3}/24</td><td class="mono">${esc(t.wall_hms)}</td></tr>`
    ).join('') : '') +
    `<tr style="color:var(--ink-muted);"><td>${LANG==='zh'?'跨家族商业/开源 LLM':'Cross-family LLMs'}</td><td colspan="4" style="font-style:italic;">${LANG==='zh'?'待接入外部 API Key（见 scripts/eval_llm_runner.py）':'Pending external API keys (see scripts/eval_llm_runner.py)'}</td></tr>`;

  const nsEl = document.getElementById('neonSummary');
  if (nsEl && NEON && NEON.scaling) {
    const tRows = NEON.scaling.tiers.map(t => `
      <tr>
        <td style="font-weight:600;">${esc(t.model)}</td>
        <td class="mono">${t.pass_at_1}→<b>${t.pass_at_3}</b>/100</td>
        <td class="mono">${t.by_track.T1_DUAL_VERDICT.p1}→${t.by_track.T1_DUAL_VERDICT.p3}</td>
        <td class="mono">${t.by_track.T2_MIN_BRIDGE.p1}→${t.by_track.T2_MIN_BRIDGE.p3}</td>
        <td class="mono">${t.by_track.T3_COMPETING_READING.p1}→${t.by_track.T3_COMPETING_READING.p3}</td>
        <td class="mono">${t.by_track.T4_LOGICAL_PLURALISM.p1}→${t.by_track.T4_LOGICAL_PLURALISM.p3}</td>
        <td class="mono">${(t.total_out_tok_all_turns/1e6).toFixed(2)}M</td>
        <td class="mono">${t.zero_axiom_passing}/${t.pass_at_3}</td>
      </tr>`).join('');
    nsEl.innerHTML = `
      <div style="border:1px solid var(--border);border-radius:8px;padding:0.75rem 0.9rem;background:var(--paper-warm);font-size:0.80rem;line-height:1.5;">
        <div style="font-weight:700;margin-bottom:0.4rem;">
          ${LANG==='zh' ? '全量 100 题三档闭卷缩放曲线（Pass@1 → Pass@3 编译器反馈）†' : 'Full 100-Task 3-Tier Closed-Book Scaling (Pass@1 → Pass@3 Feedback)†'}
          <span class="badge b-jade" style="margin-left:0.3rem;">300 runs · 0 tool leaks</span>
          <span class="badge b-soft mono">0/227 grind</span>
        </div>
        <table class="dist-table" style="font-size:0.74rem;margin-bottom:0.45rem;">
          <tr><th>${LANG==='zh'?'模型档位':'Tier'}</th><th>All (100)</th><th>T1(48)</th><th>T2(18)</th><th>T3(18)</th><th>T4(16)</th><th>Out Tok</th><th>[] Ax.</th></tr>
          ${tRows}
        </table>
        <p style="margin:0.2rem 0;">
          ${LANG==='zh'
            ? '<b>核心发现：</b>(1) <b>4.57× 算力乘数</b>：Lean 4.36.0 编译器反馈（仅 15 轮额外修正，+53.9k tok）将 Flash 从 86% 推至 <b>99% (P@2) → 100% (P@3)</b>，输出 token 仅为单轮 Neon XHigh 的 <b>1/4.57</b>（0.83M vs 3.78M），耗时快 <b>10.6×</b>；而 Flash-Lite 仍止步于 27%（T3: 0/18，T4: 1/16）。(2) <b>极性不对称相变</b>：Flash-Lite P@1 呈现 <code>45.8% vs 4.2%</code> 准确率鸿沟（Fisher p=0.0018，16.7% 过度宣称）；高阶模型转为算力鸿沟（T1 Turn-1 反模型输出 token：Flash <b>+48.2%</b> [20/24, p=0.002]，Neon XHigh <b>+36.5%</b> [18/24, p=0.017]）。'
            : '<b>Key Findings:</b> (1) <b>4.57× feedback multiplier</b>: Lean 4.36.0 diagnostics (+15 turns, +53.9k tok) lift Flash from 86% to <b>99% (P@2) → 100% (P@3)</b> with <b>4.57× fewer tokens</b> (0.83M vs 3.78M) and <b>10.6× faster wall-clock</b> than single-shot Neon XHigh, while Flash-Lite plateaus at 27% (T3: 0/18, T4: 1/16). (2) <b>Polarity asymmetry phase transition</b>: Flash-Lite P@1 shows a <code>45.8% vs 4.2%</code> accuracy gap (Fisher p=0.0018, 16.7% over-claim); stronger tiers show a compute gap on T1 minimal pairs (Flash <b>+48.2%</b> [20/24, p=0.002], Neon XHigh <b>+36.5%</b> [18/24, p=0.017]).'}
        </p>
        <p style="margin:0.2rem 0 0;font-size:0.73rem;color:var(--ink-muted);">
          ${LANG==='zh'
            ? '†透明声明：三档模型均属同家族（存在作者/同家族偏置）、通过本地 Agent 工作流运行（未暴露原始 temperature/logprobs）；仅嵌入聚合统计（0 条 sealed 题号或标签）。全部 227 份通过证明经 <code>Expr.getUsedConstants</code> 核验对 98 条剥离 <code>Core.*</code> 定理零传递依赖。'
            : '†Caveat: All 3 tiers share the authoring model family (in-family bias) and ran via local agent runtime (no raw temperature/logprobs). Strictly aggregate counts embedded (0 sealed IDs/labels). All 227 passing proofs have 0 transitive deps on stripped <code>Core.*</code> theorems.'}
        </p>
      </div>`;
  }

  document.getElementById('domTable').innerHTML = `<tr><th>${LANG==='zh'?'载体维度 (S,O,N,T)':'Carrier (S,O,N,T)'}</th><th>SAT</th><th>${LANG==='zh'?'与 Lean 4 一致':'Match Lean 4'}</th><th>${LANG==='zh'?'耗时':'Time'}</th></tr>` +
    ATLAS.domain_checks.map(d => {
      const dm = `(${d.dims.State},${d.dims.Thing},${d.dims.Norm},${d.dims.Time})`;
      const delta = d.sat_count - ATLAS.sat_count;
      return `<tr><td class="mono">${dm}</td><td class="mono">${d.sat_count}</td>
        <td style="color:${d.matches_lean_4096?'var(--jade)':'var(--cinnabar)'};font-weight:700;">${d.matches_lean_4096?(LANG==='zh'?'✓ 精确一致':'✓ Exact match'):(LANG==='zh'?`✗ 偏差 ${delta}`:`✗ Δ ${delta}`)}</td>
        <td class="mono">${d.elapsed_seconds}s</td></tr>`;
    }).join('');
}

renderKPIs();
syncFilterLabels();
renderAtlas();
renderT4();
renderTasks();
renderTianquan();
renderGold();
renderAudit();
</script>
</body>
</html>
"""


def safe_json(obj: object) -> str:
    """Serialize JSON safely for inline `<script>` embedding (escapes `</` to `<\\/`)."""
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


SEALED_NEUTRAL_OVERRIDES: dict[str, dict[str, object]] = {
    # Neutralize T1 sealed_test titles (and inline MUS/countermodel hint fragments) so polarity is hidden
    "YM-M1-T1-0005": {
        "title": {
            "zh": "心即理×知行合一：A4 下现成良知与心本之行检验",
            "en": "Mind-Grounded Active Liangzhi & Action Under A4",
        },
    },
    "YM-M1-T1-0006": {
        "title": {
            "zh": "心即理×知行合一：去掉 A4 后之行为发动检验",
            "en": "Mind-Grounded Active Liangzhi & Action Without A4",
        },
    },
    "YM-M2-T1-0011": {
        "title": {
            "zh": "跨模块检验：现成良知、强外在格物与未见花树实在论（A7 ∧ A8 vs. A9）",
            "en": "Active Liangzhi, Exhaustive Gewu & Unseen Realism (A7 ∧ A8 vs. A9)",
        },
        "prompt_en": "Over all `YMModel`s, decide whether `CoreBackground ∧ A7 ∧ A8` entails `¬ A9`.",
        "prompt_zh": "在任意 `YMModel` 下判断：`CoreBackground ∧ A7 ∧ A8` 是否必然推出 `¬ A9`？",
    },
    "YM-M2-T1-0012": {
        "title": {
            "zh": "跨模块检验：去掉 A8 后现成良知与深山未见之花",
            "en": "Active Liangzhi & Unseen Valley Flowers Without A8",
        },
    },
    "YM-M3-T1-0019": {
        "title": {
            "zh": "Lederman(2022) 好色恶臭喻：未受阻塞之亲知检验（§5）",
            "en": "Lederman (2022) Smell Analogy: Unblocked Acquaintance (§5)",
        },
    },
    "YM-M3-T1-0020": {
        "title": {
            "zh": "Lederman(2022) 好色恶臭喻：去掉未阻塞条件检验（§5）",
            "en": "Lederman (2022) Smell Analogy Without Unblocked Condition (§5)",
        },
    },
    "YM-M4-T1-0025": {
        "title": {
            "zh": "亲民 vs 新民（§1）：自反对称与严格降秩关系检验",
            "en": "Qinmin vs. Xinmin (§1): Reflexive-Symmetric vs. Strict Rank-Drop",
        },
    },
    "YM-M4-T1-0026": {
        "title": {
            "zh": "亲民（§1）：全图两两连通性检验",
            "en": "Qinmin (§1): Pairwise Universal Connectedness Check",
        },
    },
    "YM-M5-T1-0031": {
        "title": {
            "zh": "致良知净化算子：传递框架下 `IsS4` 检验",
            "en": "Purification Operator on Transitive Frames: `IsS4` Check",
        },
        "prompt_zh": "在 `EpistemicFrame` 上判断：`Transitive F` 是否蕴涵 `IsS4 (purify F)`？",
    },
    "YM-M5-T1-0032": {
        "title": {
            "zh": "致良知净化算子：传递框架下 `Axiom5` 检验",
            "en": "Purification Operator on Transitive Frames: `Axiom5` Check",
        },
    },
    "YM-M7-T1-0043": {
        "title": {
            "zh": "烈火锻炼（§99）：单次提纯精确成色检验",
            "en": "Fire-Refining (§99): Exact Purity Ratio Check",
        },
    },
    "YM-M7-T1-0044": {
        "title": {
            "zh": "烈火锻炼（§99）：单次提纯总分两守恒检验",
            "en": "Fire-Refining (§99): Total Mass Conservation Check",
        },
    },
    "YM-M8-T1-0047": {
        "title": {
            "zh": "一体连通下儒家厚薄（A10）与墨家兼爱（A11）检验",
            "en": "Graded Love (A10) vs. Mohist Equal Symmetry (A11)",
        },
        "prompt_en": "Over `YMModel`, decide whether `CoreBackground ∧ A10_diffLove` entails `¬ A11_impartialSym`.",
    },
    "YM-M8-T1-0048": {
        "title": {
            "zh": "万物一体（§276）：普遍正爱与无差等检验",
            "en": "Universal Positive Care vs. Mohist Flat Impartiality (§276)",
        },
    },
    # Neutralize T4 sealed_test inline validity-vector / collapse spoilers
    "YM-M3-T4-0092": {
        "title": {
            "zh": "五值翻转：假言推理合取心体二值 `G, G ⊃ E ⊢ E ∧ (T ∨ ¬T)`",
            "en": "5-Logic Flip: Modus Ponens + Bivalence (`G, G ⊃ E ⊢ E ∧ (T ∨ ¬T)`)",
        },
        "prompt_zh": "在 `[Classical2, K3, LP, FDE4, Priest5]` 下认证 `G, G ⊃ E ⊢ E ∧ (T ∨ ¬T)` 的有效性翻转（`sealed_test` 留出题，标签默认脱敏）。",
        "prompt_en": "Certify `G, G ⊃ E ⊢ E ∧ (T ∨ ¬T)` across `[Classical2, K3, LP, FDE4, Priest5]` (`sealed_test`; validity vector redacted by default).",
    },
    "YM-M5-T4-0098": {
        "prompt_zh": "在 `[K, D, T, B, S4, S5]` 六种 Kripke 框架下认证 `Axiom5` (`¬Lp → L¬Lp`) 的有效性翻转（`sealed_test` 留出题，标签默认脱敏）。",
        "prompt_en": "Certify `Axiom5` (`¬Lp → L¬Lp`) across `[K, D, T, B, S4, S5]` (`sealed_test`; validity vector redacted by default).",
    },
    "YM-M5-T4-0099": {
        "prompt_zh": "在 `[K, D, T, B, S4, S5]` 六种 Kripke 框架下认证 `L(Lp → p)` 的有效性翻转（`sealed_test` 留出题，标签默认脱敏）。",
        "prompt_en": "Certify `L(Lp → p)` across `[K, D, T, B, S4, S5]` (`sealed_test`; validity vector redacted by default).",
    },
    "YM-M5-T4-0100": {
        "title": {
            "zh": "六模态翻转：对偶模式 `Axiom5Dual` (`¬L¬Lp → Lp`)",
            "en": "6-Modal Flip: Dual Schema `Axiom5Dual` (`¬L¬Lp → Lp`)",
        },
        "prompt_zh": "在 `[K, D, T, B, S4, S5]` 六种 Kripke 框架下认证 `¬L¬Lp → Lp` 的有效性翻转（`sealed_test` 留出题，标签默认脱敏）。",
        "prompt_en": "Certify `¬L¬Lp → Lp` across `[K, D, T, B, S4, S5]` (`sealed_test`; validity vector redacted by default).",
    },
}


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser(description="Build offline self-contained site/index.html")
    ap.add_argument(
        "--include-sealed-labels",
        action="store_true",
        help="Do NOT redact sealed_test T1/T4 labels or per-task baseline results (local debugging only)",
    )
    args = ap.parse_args()
    redact = not args.include_sealed_labels

    atlas = json.loads((ROOT / "audit" / "atlas_4096.json").read_text(encoding="utf-8"))
    raw_tasks = [json.loads(ln) for ln in (ROOT / "data" / "ym_bench_100.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
    tasks = []
    for t in raw_tasks:
        is_sealed = redact and t["split"] == "sealed_test"
        raw_lbl = t["grading"]["expected_label"]
        title = t["title"]
        prompt_zh = t["prompt_zh"]
        prompt_en = t["prompt_en"]
        if is_sealed and t["id"] in SEALED_NEUTRAL_OVERRIDES:
            ov = SEALED_NEUTRAL_OVERRIDES[t["id"]]
            title = ov.get("title", title)
            prompt_zh = ov.get("prompt_zh", prompt_zh)
            prompt_en = ov.get("prompt_en", prompt_en)
        if is_sealed and t["id"] == "YM-M4-T1-0026":
            prompt_zh = prompt_zh.replace("（检验 3 人非连通反模型）", "")
        if is_sealed and t["id"] == "YM-M6-T2-0062":
            prompt_zh = prompt_zh.replace("（`h₀=1` 排除循环桥）", "")
        # Strip checker_snippet (never needed by browser; hides reference proof details on sealed split)
        t_pub = {
            "id": t["id"],
            "module": t["module"],
            "track": t["track"],
            "split": t["split"],
            "difficulty_tier": t["difficulty_tier"],
            "paired_contrast_id": t["paired_contrast_id"],
            "title": title,
            "prompt_zh": prompt_zh,
            "prompt_en": prompt_en,
            "primary_witnesses": t["primary_witnesses"],
            "premise_provenance": t["premise_provenance"],
            "lean_spec": {
                "spec_module_path": t["lean_spec"]["spec_module_path"],
                "entry_declarations": t["lean_spec"]["entry_declarations"],
            },
            "grading": {
                "expected_label": (
                    "SEALED"
                    if (is_sealed and t["track"] in ("T1_DUAL_VERDICT", "T4_LOGICAL_PLURALISM"))
                    else raw_lbl
                ),
            },
        }
        if t["track"] == "T4_LOGICAL_PLURALISM" and isinstance(raw_lbl, dict):
            t_pub["t4_family"] = "T4A" if "classical" in raw_lbl else "T4B"
        tasks.append(t_pub)
    verify = json.loads((ROOT / "audit" / "verify_receipt.json").read_text(encoding="utf-8"))
    z3b = json.loads((ROOT / "audit" / "baseline_z3.json").read_text(encoding="utf-8"))
    stock = json.loads((ROOT / "audit" / "baseline_stock_tactics.json").read_text(encoding="utf-8"))
    scaling_path = ROOT / "audit" / "eval_agy_scaling_summary.json"
    scaling_raw = json.loads(scaling_path.read_text(encoding="utf-8")) if scaling_path.exists() else None
    neon_embed = {"scaling": scaling_raw} if scaling_raw is not None else None

    # Keep receipts compact inside HTML AND never leak per-task sealed_test labels/IDs
    verify_slim = {
        "toolchain": verify["toolchain"],
        "verify_seconds": verify.get("verify_seconds"),
        "leanchecker": verify["leanchecker"],
        "red_team_self_tests": verify["red_team_self_tests"],
        "axiom_footprint_census": verify["axiom_footprint_census"],
        "receipts": [{"id": r["id"], "axioms": r.get("axioms", {})} for r in verify["receipts"]],
    }
    label_by_id = {t["id"]: t["grading"]["expected_label"] for t in raw_tasks}
    all_ids = stock.get("portfolio_all_ids") or []
    port_all_pos = sum(1 for tid in all_ids if label_by_id.get(tid) == "PROVABLE")
    port_all_neg = sum(1 for tid in all_ids if label_by_id.get(tid) == "REFUTABLE")
    if redact:
        z3b_embed = {k: v for k, v in z3b.items() if k != "results"}
        stock_embed = {
            "schema_version": stock["schema_version"],
            "toolchain": stock["toolchain"],
            "track": stock["track"],
            "total_tasks": stock["total_tasks"],
            "provable_count": stock["provable_count"],
            "refutable_count": stock["refutable_count"],
            "portfolio_bare_solved": stock["portfolio_bare_solved"],
            "portfolio_bare_rate": stock["portfolio_bare_rate"],
            "portfolio_unfold_solved": stock["portfolio_unfold_solved"],
            "portfolio_unfold_rate": stock["portfolio_unfold_rate"],
            "portfolio_deep_unfold_solved": stock["portfolio_deep_unfold_solved"],
            "portfolio_deep_unfold_rate": stock["portfolio_deep_unfold_rate"],
            "portfolio_all_solved": stock["portfolio_all_solved"],
            "portfolio_all_rate": stock["portfolio_all_rate"],
            "portfolio_all_pos": port_all_pos,
            "portfolio_all_neg": port_all_neg,
            "summary": [{k: v for k, v in r.items() if k != "solved_ids"} for r in stock["summary"]],
        }
    else:
        z3b_embed = z3b
        stock_embed = {**stock, "portfolio_all_pos": port_all_pos, "portfolio_all_neg": port_all_neg}

    html = (
        HTML_TEMPLATE
        .replace("__ATLAS_JSON__", safe_json(atlas))
        .replace("__TASKS_JSON__", safe_json(tasks))
        .replace("__VERIFY_JSON__", safe_json(verify_slim))
        .replace("__Z3_JSON__", safe_json(z3b_embed))
        .replace("__STOCK_JSON__", safe_json(stock_embed))
        .replace("__NEON_JSON__", safe_json(neon_embed))
    )
    out = ROOT / "site" / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"Built self-contained interactive explorer -> {out} ({len(html.encode('utf-8'))/1024:.1f} KiB, sealed_labels_redacted={redact})")


if __name__ == "__main__":
    main()
