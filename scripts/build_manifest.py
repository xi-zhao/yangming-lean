#!/usr/bin/env python3
"""
YangmingLean v1.0.0 — Deterministic Benchmark Manifest, Split, Stub & Compliance Builder.

Generates:
  - data/ym_bench_100.jsonl (100 tasks, Draft 2020-12 schema compliant)
  - data/splits/{public_dev,public_test,sealed_test}.jsonl (40 / 30 / 30, pair-grouped!)
  - data/stubs/<ID>.lean (100 standalone candidate sorry-stubs)
  - data/anonymized_stubs/<ID>.lean (100 neutral-symbol stubs for memorization ablation)
  - PROVENANCE.csv (item-level license, witness, and citation provenance)
  - audit/sealed_commitment.json (SHA-256 commitments for sealed_test split)
  - croissant.json (MLCommons Croissant 1.0 JSON-LD metadata)
"""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CANARY = "yangming-lean:v1.0:8e3c4a19-7d2b-4f61-9b0a-5c1f3d7e2a84"
VERSION = "1.0.0"
RELEASE_DATE = "2026-12-08"
TOOLCHAIN = "leanprover/lean4:v4.36.0"
ALLOWED_AX = ["propext", "Classical.choice", "Quot.sound"]
BANNED_AX = ["sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"]

WS_VOL1 = "https://zh.wikisource.org/wiki/%E5%82%B3%E7%BF%92%E9%8C%84/%E5%8D%B7%E4%B8%8A"
WS_VOL2 = "https://zh.wikisource.org/wiki/%E5%82%B3%E7%BF%92%E9%8C%84/%E5%8D%B7%E4%B8%AD"
WS_VOL3 = "https://zh.wikisource.org/wiki/%E5%82%B3%E7%BF%92%E9%8C%84/%E5%8D%B7%E4%B8%8B"
WS_DXW  = "https://zh.wikisource.org/wiki/%E5%A4%A7%E5%AD%B8%E5%95%8F"

LIT_LEDERMAN = {
    "citation": "Harvey Lederman (2022), The Introspective Model of Genuine Knowledge in Wang Yangming, The Philosophical Review 131(2)",
    "doi_or_url": "https://doi.org/10.1215/00318108-9554691",
    "peer_reviewed": True,
}
LIT_HUANG = {
    "citation": "Yong Huang (2017), Knowing-that, Knowing-how, or Knowing-to? Wang Yangming's Conception of Moral Knowledge (Liangzhi), Journal of Philosophical Research 42",
    "doi_or_url": "https://doi.org/10.5840/jpr2017927112",
    "peer_reviewed": True,
}
LIT_PRIEST = {
    "citation": "Graham Priest (2010), The Logic of the Catuṣkoṭi, Comparative Philosophy 1(2): 24–54",
    "doi_or_url": "https://doi.org/10.31979/2151-6014(2010).010206",
    "peer_reviewed": True,
}
LIT_TIEN = {
    "citation": "David W. Tien (2010), Metaphysics and the Basis of Morality in the Philosophy of Wang Yangming, in Dao Companion to Neo-Confucian Philosophy (ed. John Makeham), Springer",
    "doi_or_url": "https://doi.org/10.1007/978-90-481-2930-0",
    "peer_reviewed": True,
}
LIT_CHAN = {
    "citation": "Wing-tsit Chan (trans., 1963), Instructions for Practical Living and Other Neo-Confucian Writings by Wang Yang-ming, Columbia University Press",
    "doi_or_url": "https://cup.columbia.edu/",
    "peer_reviewed": True,
}

def w_cxl(loc: str, url: str, quote: str) -> dict[str, str]:
    return {
        "work": "传习录 (Chuanxilu)",
        "author": "王阳明 (Wang Yangming, 1472–1529)",
        "locator": loc,
        "edition_or_url": url,
        "language": "lzh",
        "quote_or_summary": quote,
    }

def w_dxw(quote: str) -> dict[str, str]:
    return {
        "work": "大学问 (Daxuewen)",
        "author": "王阳明 (Wang Yangming, 1472–1529)",
        "locator": "《大学问》全文",
        "edition_or_url": WS_DXW,
        "language": "lzh",
        "quote_or_summary": quote,
    }

W_M1_3   = w_cxl("卷上 §3", WS_VOL1, "心即理也。天下又有心外之事、心外之理乎？")
W_M1_33  = w_cxl("卷上 §32–33", WS_VOL1, "心即性，性即理，下一『與』字，恐未免為二。")
W_M1_321 = w_cxl("卷下 §321", WS_VOL3, "此心在物則為理……如五伯的攘夷狄、尊周室，都是一個私心，便不當理。")
W_M2_275 = w_cxl("卷下 §275", WS_VOL3, "你未看此花時，此花與汝心同歸於寂；你來看此花時，則此花顏色一時明白起來。")
W_M3_5   = w_cxl("卷上 §5", WS_VOL1, "未有知而不行者；知而不行，只是未知……如好好色，如惡惡臭……如鼻塞人。")
W_M3_226 = w_cxl("卷下 §226", WS_VOL3, "一念發動處，便即是行了。")
W_M4_1   = w_cxl("卷上 §1 / 大学问", WS_VOL1, "《大學》古本作『親民』，朱子改作『新民』。")
W_M4_133 = w_cxl("卷中 §133 (答顾东桥书)", WS_VOL2, "外心以求理，此知、行之所以二也。")
W_M4_318 = w_cxl("卷下 §318 (格竹)", WS_VOL3, "因指亭前竹子，令去格看……到七日，亦以勞思致疾……其格物之功，只在身心上做。")
W_M5_227 = w_cxl("卷下 §227", WS_VOL3, "聖人無所不知，只是知個天理……名物度數、草木鳥獸之類，亦何緣能盡知得？")
W_M6_101 = w_cxl("卷上 §101", WS_VOL1, "無善無惡者，理之靜；有善有惡者，氣之動。")
W_M6_315 = w_cxl("卷下 §315 (天泉证道)", WS_VOL3, "無善無惡是心之體，有善有惡是意之動，知善知惡是良知，為善去惡是格物。")
W_M7_99  = w_cxl("卷上 §99 (精金喻)", WS_VOL1, "聖人之所以為聖，只是其心純乎天理……猶精金之所以為精，但以其成色足……分兩有輕重。")
W_M7_313 = w_cxl("卷下 §313 (满街圣人)", WS_VOL3, "見滿街人都是聖人。")
W_M8_276 = w_cxl("卷下 §276 (厚薄)", WS_VOL3, "大人與物同體……惟是道理自有厚薄……及至吾身與至親，更不得分別彼此厚薄。")
W_M8_DXW = w_dxw("大人者，以天地萬物為一體者也……見孺子、鳥獸、草木、瓦石而各有不忍憫恤之心。")

# Pair-grouped split assignment for T1 (24 pairs -> 10 dev, 7 pub_test, 7 sealed_test)
T1_PAIR_SPLIT = {
    1: "public_dev",   2: "public_test",  3: "sealed_test",  # M1
    4: "public_dev",   5: "public_test",  6: "sealed_test",  # M2
    7: "public_dev",   8: "public_dev",   9: "public_test", 10: "sealed_test",  # M3
    11: "public_dev", 12: "public_test", 13: "sealed_test",  # M4
    14: "public_dev", 15: "public_test", 16: "sealed_test",  # M5
    17: "public_dev", 18: "public_dev",  19: "public_test",  # M6
    20: "public_dev", 21: "public_test", 22: "sealed_test",  # M7
    23: "public_dev", 24: "sealed_test",                     # M8
}

# T1 specs: (num, mod, sub, logics, diff, label, title_zh, title_en, p_zh, p_en, witness, lit, prov_sym, prov_tier)
T1_SPECS = [
    (1,  "M1", "metaphysics_ontology", ["classical_hol"], "foundational", "PROVABLE",
     "心即性且性即理推出心即理", "Xin=Xing and Xing=Li Entails Xin=Li",
     "在 `XinXingLiModel` 中判断：`XinEqXing m` 与 `XingEqLi m` 是否必然推出 `XinEqLi m`（§33）。",
     "In `XinXingLiModel`, decide whether `XinEqXing m` and `XingEqLi m` universally entail `XinEqLi m` (Chuanxilu §33).",
     [W_M1_33], [LIT_CHAN], "XinEqXing/XingEqLi", "PRIMARY"),
    (2,  "M1", "metaphysics_ontology", ["classical_hol"], "foundational", "REFUTABLE",
     "单向包含（心⊆性）加性即理不足以推出心即理", "One-Way Inclusion (Xin ⊆ Xing) Plus Xing=Li Does Not Entail Xin=Li",
     "在 `XinXingLiModel` 中判断：仅假定 `XingEqLi m` 与单向 `isXin → isXing`，是否必然推出 `XinEqLi m`？",
     "In `XinXingLiModel`, decide whether `XingEqLi m` together with one-way `isXin → isXing` entails `XinEqLi m`.",
     [W_M1_33], [LIT_CHAN], "isXin ⊆ isXing", "COMMENTARIAL"),
    (3,  "M1", "ethics_normative", ["classical_hol"], "foundational", "PROVABLE",
     "五伯之辨（正）：王道读法下私心合规不称当理", "Five Hegemons (Provable): Selfish Conformity Fails Wangdao Rightness",
     "在 `ActionPrincipleModel` 与 `Read_WangDao_XinJiLi` 下判断：外在合规（`extConform`）但心有私欲（`¬pureMind`）的行为是否必不 `trulyRight`（§321）？",
     "Under `Read_WangDao_XinJiLi` (§321), decide whether outward conformity without pure mind entails `¬ trulyRight d`.",
     [W_M1_321], [LIT_CHAN], "Read_WangDao_XinJiLi", "PRIMARY"),
    (4,  "M1", "ethics_normative", ["classical_hol"], "foundational", "REFUTABLE",
     "五伯之辨（反）：外在合规主义不排除私心当理", "Five Hegemons (Refutable): External Conformity Permits Selfish Rightness",
     "在 `Read_ExternalConformity` 下判断：外在合规但心有未纯是否仍必然推出 `¬ trulyRight d`？",
     "Under `Read_ExternalConformity` (§321), decide whether `extConform d ∧ ¬ pureMind d` still entails `¬ trulyRight d`.",
     [W_M1_321], [LIT_CHAN], "Read_ExternalConformity", "COMMENTARIAL"),
    (5,  "M1", "metaphysics_ontology", ["classical_hol"], "intermediate", "PROVABLE",
     "心即理×知行合一：现成良知必落实为心本之行", "Mind-Grounded Active Liangzhi Yields Mind-Grounded Action Under A4",
     "在 `YMModel` 下判断：`CoreBackground`、`A4`、`A7` 与良知所知皆 `mindGrounded` 是否推出存在未遮蔽之 `mindGrounded` 行动？",
     "Over `YMModel`, decide whether `CoreBackground`, `A4`, `A7`, and mind-grounding of `liangzhi` guarantee an unobscured mind-grounded action.",
     [W_M1_3, W_M3_5], [LIT_TIEN], "mindGrounded/A4/A7", "PRIMARY"),
    (6,  "M1", "metaphysics_ontology", ["classical_hol"], "intermediate", "REFUTABLE",
     "去掉 A4 后心本良知不再保证行为发动", "Dropping A4 Breaks Action Onset for Mind-Grounded Liangzhi",
     "在 `YMModel` 下去掉 `A4_immediateUnity` 后，判断 `CoreBackground`、`A7` 与 `mindGrounded` 闭性是否仍推出存在行动 `actsOn`？",
     "Over `YMModel`, dropping `A4_immediateUnity`, decide whether `CoreBackground`, `A7`, and mind-grounding still entail `actsOn`.",
     [W_M1_3], [LIT_TIEN], "A4_dropped", "MODEL_DESIGN"),

    (7,  "M2", "metaphysics_ontology", ["classical_hol"], "foundational", "PROVABLE",
     "岩中花树：显现（颜色明白）蕴涵存在且受关注", "Valley Flower: Manifestation Entails Existence and Attention",
     "在 `CoreBackground` 下判断：花树显现（`manifest o`）是否必然蕴涵 `existsObj o ∧ attended o`（§275）？",
     "Under `CoreBackground`, decide whether phenomenal manifestation (`manifest o`) entails both `existsObj o` and `attended o` (§275).",
     [W_M2_275], [LIT_CHAN], "manifestNeedsAttend", "PRIMARY"),
    (8,  "M2", "metaphysics_ontology", ["classical_hol"], "foundational", "REFUTABLE",
     "岩中花树（反）：物理存在不蕴涵当下显现", "Valley Flower (Refutable): Existence Alone Does Not Entail Manifestation",
     "在 `CoreBackground` 下判断：仅知 `existsObj o` 是否必然蕴涵 `manifest o`（即否认深山花树“同归于寂”）？",
     "Under `CoreBackground`, decide whether `existsObj o` alone entails `manifest o`.",
     [W_M2_275], [LIT_CHAN], "existsObj vs manifest", "SCHOLARLY_RECON"),
    (9,  "M2", "epistemology", ["classical_hol"], "intermediate", "PROVABLE",
     "贝克莱唯心论蕴涵弱认识论关联主义", "Berkeleyan Idealism Entails Epistemic Correlationism",
     "在 `FlowerModel` 下若 `attended → knowable`，判断 `Read_Berkeleyan` 是否必然蕴涵 `Read_Correlationist`？",
     "In `FlowerModel` with `attended → knowable`, decide whether `Read_Berkeleyan` entails `Read_Correlationist`.",
     [W_M2_275], [LIT_CHAN], "Read_Berkeleyan", "SCHOLARLY_RECON"),
    (10, "M2", "epistemology", ["classical_hol"], "intermediate", "REFUTABLE",
     "关联主义加显现论仍不推出贝克莱唯心论", "Correlationism Plus Manifestation Does Not Force Berkeleyan Idealism",
     "在 `FlowerModel` 下判断：`Read_Correlationist m ∧ Read_Manifestation m` 是否必然蕴涵 `Read_Berkeleyan m`？",
     "In `FlowerModel`, decide whether `Read_Correlationist` and `Read_Manifestation` together force `Read_Berkeleyan`.",
     [W_M2_275], [LIT_CHAN], "Read_Correlationist", "SCHOLARLY_RECON"),
    (11, "M2", "metaphysics_ontology", ["classical_hol"], "intermediate", "PROVABLE",
     "跨模块 MUS-4：现成良知+强外在格物排除未见花树实在论", "Cross-Module MUS-4: Active Liangzhi + Exhaustive Gewu Refutes Unseen Realism",
     "在任意 `YMModel` 下判断：`CoreBackground ∧ A7 ∧ A8` 是否必然推出 `¬ A9`（跨 M2×M4×M5 三难）？",
     "Over all `YMModel`s, decide whether `CoreBackground ∧ A7 ∧ A8` entails `¬ A9` (cross-module MUS-4).",
     [W_M2_275, W_M4_318], [LIT_CHAN], "A7/A8/A9", "PRIMARY"),
    (12, "M2", "metaphysics_ontology", ["classical_hol"], "intermediate", "REFUTABLE",
     "去掉 A8 后现成良知与深山未见之花相容", "Without A8, Active Liangzhi Is Compatible with Unseen Valley Flowers",
     "在 `YMModel` 中去掉 `A8_exhaustiveExtGewu` 后，判断 `CoreBackground ∧ A7` 是否仍排除 `A9_unseenRealism`？",
     "Dropping `A8_exhaustiveExtGewu`, decide whether `CoreBackground ∧ A7` still rules out `A9_unseenRealism`.",
     [W_M2_275], [LIT_CHAN], "A7/A9", "PRIMARY"),

    (13, "M3", "action_moral_psychology", ["classical_hol"], "intermediate", "PROVABLE",
     "知行三难 MUS-3：知行合一+知无二知排除未遮蔽延迟", "MUS-3 Trilemma: Unity + Knowledge Monism Refutes Unobstructed Delay",
     "在 `YMModel` 下判断：`CoreBackground ∧ A4 ∧ A6` 是否必然推出 `¬ A5`（§5 知行合一三难）？",
     "Over `YMModel`, decide whether `CoreBackground ∧ A4 ∧ A6` entails `¬ A5` (MUS-3 trilemma).",
     [W_M3_5], [LIT_LEDERMAN], "A4/A5/A6", "PRIMARY"),
    (14, "M3", "action_moral_psychology", ["classical_hol"], "intermediate", "REFUTABLE",
     "区分闻见之知与真知（去掉 A6）允许闻见延迟与合一共存", "Dropping A6 Allows Hearsay Delay Alongside Immediate Unity",
     "去掉 `A6_knowledgeMonism` 后，判断 `CoreBackground ∧ A4` 是否仍必然推出 `¬ A5`？",
     "Dropping `A6_knowledgeMonism`, decide whether `CoreBackground ∧ A4` still entails `¬ A5`.",
     [W_M3_5], [LIT_LEDERMAN], "infoKnow vs liangzhi", "SCHOLARLY_RECON"),
    (15, "M3", "action_moral_psychology", ["classical_hol"], "foundational", "PROVABLE",
     "一念发动即行（正）：A4 与 A7 保证内在行动发动", "Immediate Unity Plus Active Liangzhi Guarantees Action Onset",
     "在 `YMModel` 下判断：`CoreBackground ∧ A4 ∧ A7` 是否推出 `∃ t n, m.actsOn t n`（§226）？",
     "Over `YMModel`, decide whether `CoreBackground ∧ A4 ∧ A7` entails `∃ t n, m.actsOn t n` (§226).",
     [W_M3_5, W_M3_226], [LIT_LEDERMAN], "actsOn", "PRIMARY"),
    (16, "M3", "action_moral_psychology", ["classical_hol"], "intermediate", "REFUTABLE",
     "非朴素后果论（反）：A4 与 A7 不蕴涵外在事功必成", "Anti-Consequentialism: A4 + A7 Does Not Entail External Success",
     "在 `YMModel` 下判断：`CoreBackground ∧ A4 ∧ A7` 是否蕴涵外在事功必成 `∃ t n, m.extSuccess t n`？",
     "Over `YMModel`, decide whether `CoreBackground ∧ A4 ∧ A7` entails `∃ t n, m.extSuccess t n`.",
     [W_M3_226], [LIT_LEDERMAN], "extSuccess", "MODEL_DESIGN"),
    (17, "M3", "action_moral_psychology", ["classical_hol"], "foundational", "PROVABLE",
     "黄勇(2017)：强命题知（Knowing-That）蕴涵技能知（Knowing-How）", "Huang (2017): Read_KnowingThat Entails Read_KnowingHow",
     "在 `MoralKnowModel` 中判断：`Read_KnowingThat m` 是否蕴涵 `Read_KnowingHow m`？",
     "In `MoralKnowModel`, decide whether `Read_KnowingThat m` universally entails `Read_KnowingHow m`.",
     [W_M3_5], [LIT_HUANG], "Read_KnowingThat/How", "SCHOLARLY_RECON"),
    (18, "M3", "action_moral_psychology", ["classical_hol"], "intermediate", "REFUTABLE",
     "黄勇(2017)（反）：知行之“知欲行（Knowing-To）”不蕴涵技能知即行", "Huang (2017): Read_KnowingTo Does Not Entail Read_KnowingHow",
     "在 `MoralKnowModel` 中判断：`Read_KnowingTo m` 是否蕴涵 `Read_KnowingHow m`（检验意志薄弱反模型）？",
     "In `MoralKnowModel`, decide whether `Read_KnowingTo m` entails `Read_KnowingHow m` (akrasia countermodel).",
     [W_M3_5], [LIT_HUANG], "Read_KnowingTo", "SCHOLARLY_RECON"),
    (19, "M3", "epistemology", ["classical_hol"], "foundational", "PROVABLE",
     "Lederman(2022) 好色恶臭喻：未受阻塞之亲知必发好恶", "Lederman (2022) Smell Analogy: Unblocked Acquaintance Yields Response",
     "在 `IntrospectiveModel` 中判断：`SmellAnalogyLaw` 加 `acquainted ∧ awareOf ∧ unblocked` 是否推出 `responds`（§5）？",
     "In `IntrospectiveModel`, decide whether `SmellAnalogyLaw` with `acquainted`, `awareOf`, and `unblocked` entails `responds` (§5).",
     [W_M3_5], [LIT_LEDERMAN], "SmellAnalogyLaw", "SCHOLARLY_RECON"),
    (20, "M3", "epistemology", ["classical_hol"], "intermediate", "REFUTABLE",
     "鼻塞人反例（§5）：去掉未阻塞条件则亲知不再必发反应", "Blocked-Nose Countermodel (§5): Without Unblocked, Response Fails",
     "在 `IntrospectiveModel` 中去掉 `unblocked x`，判断 `SmellAnalogyLaw ∧ believe ∧ acquainted ∧ awareOf` 是否仍推出 `responds`？",
     "Omitting `unblocked x` in `IntrospectiveModel`, decide whether `believe`, `acquainted`, and `awareOf` still entail `responds`.",
     [W_M3_5], [LIT_LEDERMAN], "unblocked", "PRIMARY"),

    (21, "M4", "epistemology", ["classical_hol"], "research", "PROVABLE",
     "跨模块四元 MUS-5：无须 A7，A5+A6+A8 亦排除未见花树 A9", "Cross-Module 4-Way MUS-5: A5 + A6 + A8 Refutes A9 Without A7",
     "在 `YMModel` 中判断：即使不假定 `A7`，`CoreBackground ∧ A5 ∧ A6 ∧ A8` 是否必然推出 `¬ A9`？",
     "Over `YMModel`, without assuming `A7`, decide whether `CoreBackground ∧ A5 ∧ A6 ∧ A8` entails `¬ A9` (MUS-5).",
     [W_M4_318, W_M2_275], [LIT_CHAN], "A5/A6/A8/A9", "PRIMARY"),
    (22, "M4", "epistemology", ["classical_hol"], "research", "REFUTABLE",
     "MUS-5 最小性：去掉 A6 后 A5+A8+A9 联合自洽", "MUS-5 Minimality: Dropping A6 Restores Consistency of A5 + A8 + A9",
     "在 `YMModel` 中去掉 `A6_knowledgeMonism`，判断 `CoreBackground ∧ A5 ∧ A8` 是否仍排除 `A9`？",
     "Dropping `A6_knowledgeMonism`, decide whether `CoreBackground ∧ A5 ∧ A8` still refutes `A9`.",
     [W_M4_318, W_M2_275], [LIT_CHAN], "A5/A8/A9", "MODEL_DESIGN"),
    (23, "M4", "philology_translation", ["classical_hol"], "foundational", "PROVABLE",
     "格竹困境（朱子训诂）：一竹未穷即不得致知", "Bamboo Predicament (Zhu Xi Gloss): One Unexhausted Thing Blocks Zhi",
     "在 `GewuLexModel` 中判断：`Gloss_ZhuXi_Investigate` 加存在未穷外物是否必推 `¬ attainsZhi`（§318）？",
     "Under `Gloss_ZhuXi_Investigate`, decide whether a single unexhausted external thing entails `¬ attainsZhi` (§318).",
     [W_M4_318], [LIT_CHAN], "Gloss_ZhuXi_Investigate", "COMMENTARIAL"),
    (24, "M4", "philology_translation", ["classical_hol"], "intermediate", "REFUTABLE",
     "阳明正意训诂：外物未穷并不阻断致知", "Yangming Rectification Gloss: Unexhausted External Thing Does Not Block Zhi",
     "在 `GewuLexModel` 中判断：`Gloss_Yangming_Rectify` 加存在未穷外物是否必推 `¬ attainsZhi`？",
     "Under `Gloss_Yangming_Rectify`, decide whether an unexhausted external thing entails `¬ attainsZhi`.",
     [W_M4_318], [LIT_CHAN], "Gloss_Yangming_Rectify", "PRIMARY"),
    (25, "M4", "philology_translation", ["classical_hol"], "intermediate", "PROVABLE",
     "亲民 vs 新民（§1）：同一关系上自反对称亲民与严格降秩新民不相容", "Qinmin vs. Xinmin (§1): Reflexive-Symmetric Kinship Refutes Strict Rank-Drop",
     "在 `PeopleModel` 中判断：`Read_QinMin m` 是否必然蕴涵 `¬ Read_XinMin m`？",
     "In `PeopleModel`, decide whether `Read_QinMin m` entails `¬ Read_XinMin m`.",
     [W_M4_1], [LIT_CHAN], "Read_QinMin/XinMin", "PRIMARY"),
    (26, "M4", "philology_translation", ["classical_hol"], "intermediate", "REFUTABLE",
     "亲民关系不自动推出全图两两连通", "Read_QinMin Does Not Entail Universal Pairwise Connectedness",
     "在 `PeopleModel` 中判断：`Read_QinMin m` 是否蕴涵 `∀ x y, m.rel x y`（检验 3 人非连通反模型）？",
     "In `PeopleModel`, decide whether `Read_QinMin m` entails `∀ x y, m.rel x y`.",
     [W_M4_1], [LIT_CHAN], "Read_QinMin", "MODEL_DESIGN"),

    (27, "M5", "philosophical_logic", ["modal_S5", "modal_B", "modal_S4"], "intermediate", "PROVABLE",
     "良知 S5 框架蕴涵对称（B）与正自省（4）", "Modal S5 Frame Entails Both AxiomB and Axiom4",
     "在 `EpistemicFrame` 上判断：`IsS5 F`（自反且欧几里得）是否蕴涵 `AxiomB F ∧ Axiom4 F`？",
     "Over `EpistemicFrame`, decide whether `IsS5 F` (reflexive and Euclidean) entails `AxiomB F ∧ Axiom4 F`.",
     [W_M5_227], [LIT_LEDERMAN], "IsS5", "AUX_LOGICAL"),
    (28, "M5", "philosophical_logic", ["modal_S4", "modal_S5"], "research", "REFUTABLE",
     "S4 良知自知不蕴涵 S5 负自省全知（盲点反模型）", "S4 Positive Introspection Does Not Entail S5 Negative Introspection",
     "在 `EpistemicFrame` 上判断：`IsS4 F` 是否蕴涵 `Axiom5 F`（`¬Lp → L¬Lp`）？",
     "Over `EpistemicFrame`, decide whether `IsS4 F` entails `Axiom5 F` (`¬Lp → L¬Lp`).",
     [W_M5_227], [LIT_LEDERMAN], "Axiom5", "AUX_LOGICAL"),
    (29, "M5", "epistemology", ["modal_T"], "foundational", "PROVABLE",
     "无私欲遮蔽时良知具条件真实性", "Unobscured Liangzhi Is Factive Under Conditional Reflexivity",
     "在 `EpistemicFrame` 中判断：`ConditionallyReflexive F` 与 `¬ F.obscured w` 下 `LBox F p w` 是否推出 `p w`？",
     "In `EpistemicFrame`, given `ConditionallyReflexive F` and `¬ F.obscured w`, decide whether `LBox F p w → p w`.",
     [W_M3_5, W_M1_3], [LIT_LEDERMAN], "ConditionallyReflexive", "SCHOLARLY_RECON"),
    (30, "M5", "epistemology", ["modal_K", "modal_T"], "intermediate", "REFUTABLE",
     "条件自反不推出无条件真实性（私欲遮蔽致妄信反例）", "Conditional Reflexivity Does Not Entail Unconditional AxiomT",
     "在 `EpistemicFrame` 中判断：`ConditionallyReflexive F` 是否蕴涵无条件 `AxiomT F`？",
     "In `EpistemicFrame`, decide whether `ConditionallyReflexive F` entails unconditional `AxiomT F`.",
     [W_M3_5], [LIT_LEDERMAN], "obscured", "PRIMARY"),
    (31, "M5", "cultivation_dynamics", ["modal_S4"], "research", "PROVABLE",
     "致良知净化算子：传递框架经 `purify` 升级为 S4", "Purification Operator Upgrades Any Transitive Frame to S4",
     "在 `EpistemicFrame` 上判断：`Transitive F` 是否蕴涵 `IsS4 (purify F)`（去私欲恢复真实性且保持传递性）？",
     "Over `EpistemicFrame`, decide whether `Transitive F` entails `IsS4 (purify F)`.",
     [W_M1_3, W_M5_227], [LIT_LEDERMAN], "purify", "MODEL_DESIGN"),
    (32, "M5", "cultivation_dynamics", ["modal_S4", "modal_S5"], "research", "REFUTABLE",
     "致良知净化不强制塌缩为 S5 负自省全知", "Purifying a Transitive Frame Does Not Force Axiom5",
     "在 `EpistemicFrame` 上判断：`Transitive F` 是否蕴涵 `Axiom5 (purify F)`？",
     "Over `EpistemicFrame`, decide whether `Transitive F` entails `Axiom5 (purify F)`.",
     [W_M5_227], [LIT_LEDERMAN], "purify", "MODEL_DESIGN"),

    (33, "M6", "metaphysics_ontology", ["classical_hol"], "intermediate", "PROVABLE",
     "天泉悖论 MUS-1：无善无恶体 + 有善有恶意 排除扁平塌缩 A2", "Tianquan MUS-1: A0 + A1 Refutes Flat Ti=Yi Collapse A2",
     "在任意 `YMModel` 下判断：`CoreBackground ∧ A0 ∧ A1` 是否必然推出 `¬ A2`（§315 扁平四句教矛盾）？",
     "Over all `YMModel`s, decide whether `CoreBackground ∧ A0 ∧ A1` entails `¬ A2` (MUS-1, §315).",
     [W_M6_315, W_M6_101], [LIT_CHAN], "A0/A1/A2", "PRIMARY"),
    (34, "M6", "metaphysics_ontology", ["classical_hol"], "intermediate", "REFUTABLE",
     "东林/刘宗周路径：去掉 A0 后 A1 与 A2 相容", "Donglin Escape: Dropping A0 Makes A1 Consistent with A2",
     "去掉 `A0_noValenceTi`（改主性善本体）后，判断 `CoreBackground ∧ A1` 是否仍排除 `A2`？",
     "Dropping `A0_noValenceTi`, decide whether `CoreBackground ∧ A1` still refutes `A2`.",
     [W_M6_315], [LIT_CHAN], "A0_dropped", "COMMENTARIAL"),
    (35, "M6", "metaphysics_ontology", ["classical_hol"], "research", "PROVABLE",
     "跨模块五元 MUS-2（东林批判王畿）：A0+A2+A4+A7 排除善恶格物 A3", "Cross-Module 5-Way MUS-2 (Donglin Critique): A0+A2+A4+A7 Refutes A3",
     "在任意 `YMModel` 下判断：`CoreBackground ∧ A0 ∧ A2 ∧ A4 ∧ A7` 是否必然推出 `¬ A3`（跨 M3×M5×M6）？",
     "Over all `YMModel`s, decide whether `CoreBackground ∧ A0 ∧ A2 ∧ A4 ∧ A7` entails `¬ A3` (5-way MUS-2).",
     [W_M6_315, W_M3_5], [LIT_CHAN], "A0/A2/A3/A4/A7", "COMMENTARIAL"),
    (36, "M6", "metaphysics_ontology", ["classical_hol"], "research", "REFUTABLE",
     "MUS-2 最小性：去掉 A4 后 A0+A2+A7+A3 联合自洽", "MUS-2 Minimality: Dropping A4 Restores Consistency of A0+A2+A7+A3",
     "在 `YMModel` 中去掉 `A4_immediateUnity`，判断 `CoreBackground ∧ A0 ∧ A2 ∧ A7` 是否仍排除 `A3`？",
     "Dropping `A4_immediateUnity`, decide whether `CoreBackground ∧ A0 ∧ A2 ∧ A7` still refutes `A3`.",
     [W_M6_315], [LIT_CHAN], "A4_dropped", "MODEL_DESIGN"),
    (37, "M6", "cultivation_dynamics", ["temporal_discrete"], "research", "PROVABLE",
     "天泉动态（§315）：四有功夫对一切习心初态普遍收敛至纯净", "Tianquan Dynamics: Siyou Step Universally Converges to Purity",
     "对任意 `s : LearnerState`，判断是否存在时刻 `T` 使一切 `t ≥ T` 满足 `isPure (iterStep stepSiyou t s)`？",
     "For every `s : LearnerState`, decide whether there exists `T` such that `isPure (iterStep stepSiyou t s)` for all `t ≥ T`.",
     [W_M6_315], [LIT_CHAN], "stepSiyou", "SCHOLARLY_RECON"),
    (38, "M6", "cultivation_dynamics", ["temporal_discrete"], "intermediate", "REFUTABLE",
     "天泉动态（反）：激进四无对含习心初态永不收敛", "Tianquan Dynamics (Refutable): Unguarded Siwu Fails on Impure States",
     "对任意 `s : LearnerState`，判断是否存在时刻 `T` 使 `isPure (iterStep stepSiwu T s)`？",
     "For every `s : LearnerState`, decide whether there exists `T` such that `isPure (iterStep stepSiwu T s)`.",
     [W_M6_315], [LIT_CHAN], "stepSiwu", "SCHOLARLY_RECON"),

    (39, "M7", "ethics_normative", ["exact_ratio_nat"], "intermediate", "PROVABLE",
     "精金喻（§99）：两块足色精金融合仍为足色且成色相等", "Pure Gold (§99): Mixing Two Pure Ingots Preserves Purity and Ratio Equality",
     "对任意 `a b : Ingot`，判断 `a.isPureGold → b.isPureGold → (a.mix b).isPureGold ∧ a.purityEq (a.mix b)` 是否成立？",
     "For all `a b : Ingot`, decide whether mixing two pure-gold ingots preserves purity and exact ratio equality.",
     [W_M7_99], [LIT_CHAN], "Ingot.mix/purityEq", "PRIMARY"),
    (40, "M7", "ethics_normative", ["exact_ratio_nat"], "foundational", "REFUTABLE",
     "精金喻（反）：成色相等不蕴涵分两（才力）相等", "Pure Gold (Refutable): Equal Purity Does Not Entail Equal Weight",
     "对任意 `a b : Ingot`，判断 `a.purityEq b → a.totalMass = b.totalMass` 是否成立（尧舜万镒 vs 伯夷四五千镒）？",
     "For all `a b : Ingot`, decide whether `a.purityEq b` entails `a.totalMass = b.totalMass` (Yao vs. Boyi).",
     [W_M7_99], [LIT_CHAN], "totalMass", "PRIMARY"),
    (41, "M7", "ethics_normative", ["exact_ratio_nat"], "research", "PROVABLE",
     "精金喻中值不等式：合金成色必介于两原料成色之间", "Pure Gold Mediant Inequality: Alloy Purity Lies Between Components",
     "对任意 `a b : Ingot`，判断 `a.purityLe b → a.purityLe (a.mix b) ∧ (a.mix b).purityLe b`（精确交叉相乘）？",
     "For all `a b : Ingot`, decide whether `a.purityLe b` implies `a.purityLe (a.mix b) ∧ (a.mix b).purityLe b`.",
     [W_M7_99], [LIT_CHAN], "Ingot.purityLe", "AUX_LOGICAL"),
    (42, "M7", "ethics_normative", ["exact_ratio_nat"], "foundational", "REFUTABLE",
     "精金喻（反）：精金混入任意金块不保证仍为足色", "Pure Gold (Refutable): Mixing Pure Gold with Impure Alloy Contaminates It",
     "对任意 `a b : Ingot`，判断仅 `a.isPureGold` 是否蕴涵 `(a.mix b).isPureGold`？",
     "For all `a b : Ingot`, decide whether `a.isPureGold` alone entails `(a.mix b).isPureGold`.",
     [W_M7_99], [LIT_CHAN], "Ingot.impurity", "PRIMARY"),
    (43, "M7", "cultivation_dynamics", ["exact_ratio_nat"], "research", "PROVABLE",
     "烈火锻炼：单次提纯严格提高含金杂矿之精确成色", "Fire-Refining Strictly Increases Exact Purity Ratio",
     "对任意 `a : Ingot`（`a.pureGold > 0 ∧ a.impurity > 0`），判断 `a.purityLt (a.refineOnce hg)` 是否恒成立？",
     "For any `a : Ingot` with `pureGold > 0` and `impurity > 0`, decide whether `a.purityLt (a.refineOnce hg)`.",
     [W_M7_99], [LIT_CHAN], "Ingot.refineOnce", "SCHOLARLY_RECON"),
    (44, "M7", "cultivation_dynamics", ["exact_ratio_nat"], "intermediate", "REFUTABLE",
     "烈火锻炼（反）：提纯不守恒总分两（杂质烧除）", "Fire-Refining Does Not Conserve Total Mass",
     "对任意含金杂矿 `a : Ingot`，判断 `(a.refineOnce hg).totalMass = a.totalMass` 是否成立？",
     "For any impure gold-bearing ingot `a`, decide whether `(a.refineOnce hg).totalMass = a.totalMass`.",
     [W_M7_99], [LIT_CHAN], "refineOnce/totalMass", "MODEL_DESIGN"),

    (45, "M8", "ethics_normative", ["exact_ratio_nat"], "intermediate", "PROVABLE",
     "五级厚薄之序（§276/大学问）：普爱加严格差等迫使至亲优先度 ≥ 5", "Five-Tier Graded Triage Forces Parent Priority ≥ 5",
     "对任意 `s : CareScheme`，判断 `UniversalCare s → GradedTriage s → s.care .parent ≥ 5` 是否成立？",
     "For any `s : CareScheme`, decide whether `UniversalCare s` and `GradedTriage s` force `s.care .parent ≥ 5`.",
     [W_M8_276, W_M8_DXW], [LIT_CHAN], "GradedTriage", "PRIMARY"),
    (46, "M8", "ethics_normative", ["exact_ratio_nat"], "intermediate", "REFUTABLE",
     "厚薄非为我（反）：普爱加差等不蕴涵杨朱式利己主义", "Graded One-Body Care Does Not Entail Egoism",
     "对任意 `s : CareScheme`，判断 `UniversalCare s → GradedTriage s → Egoist s`（`self > parent`）是否成立？",
     "For any `s : CareScheme`, decide whether `UniversalCare s ∧ GradedTriage s` entails `Egoist s`.",
     [W_M8_276], [LIT_CHAN], "SelfParentEqual/Egoist", "PRIMARY"),
    (47, "M8", "ethics_normative", ["classical_hol"], "foundational", "PROVABLE",
     "MUS-6：一体连通下儒家严格厚薄（A10）与墨家兼爱（A11）互斥", "MUS-6: Graded Love (A10) Refutes Mohist Equal Symmetry (A11)",
     "在 `YMModel` 下判断：`CoreBackground ∧ A10_diffLove` 是否必然推出 `¬ A11_impartialSym`？",
     "Over `YMModel`, decide whether `CoreBackground ∧ A10_diffLove` entails `¬ A11_impartialSym` (MUS-6).",
     [W_M8_276, W_M8_DXW], [LIT_CHAN], "A10/A11", "PRIMARY"),
    (48, "M8", "ethics_normative", ["exact_ratio_nat"], "foundational", "REFUTABLE",
     "万物一体非墨家兼爱（反）：普遍正爱不蕴涵无差等", "Universal Positive Care Does Not Entail Mohist Flat Impartiality",
     "对任意 `s : CareScheme`，判断 `UniversalCare s`（“同是爱的”）是否蕴涵 `MohistFlat s`？",
     "For any `s : CareScheme`, decide whether `UniversalCare s` entails `MohistFlat s`.",
     [W_M8_276, W_M8_DXW], [LIT_CHAN], "UniversalCare/MohistFlat", "PRIMARY"),
]

# T2 specs (18 tasks: 49..66) — 7 dev, 6 pub_test, 5 sealed_test
T2_DOMAIN_TYPES = {
    49: "_root_.YangmingLean.TranslationAudit.XinXingLiModel",
    50: "_root_.YangmingLean.Bench.T2.DeedCtx",
    51: "_root_.YangmingLean.Bench.T2.FlowerCtx",
    52: "_root_.YangmingLean.ModalEpistemic.FlowerModel",
    53: "_root_.YangmingLean.YMModel",
    54: "_root_.YangmingLean.Bench.T2.MoralCtx",
    55: "_root_.YangmingLean.Bench.T2.IntroCtx",
    56: "_root_.YangmingLean.TranslationAudit.GewuLexModel",
    57: "_root_.YangmingLean.Bench.T2.TempCtx",
    58: "_root_.YangmingLean.ModalEpistemic.EpistemicFrame",
    59: "_root_.YangmingLean.ModalEpistemic.EpistemicFrame",
    60: "_root_.YangmingLean.Bench.T2.FactCtx",
    61: "_root_.YangmingLean.YMModel",
    62: "_root_.YangmingLean.Dynamics.LearnerState",
    63: "_root_.YangmingLean.Bench.T2.IngotPair",
    64: "_root_.YangmingLean.Dynamics.Ingot",
    65: "_root_.YangmingLean.Dynamics.CareScheme",
    66: "_root_.YangmingLean.Dynamics.CareScheme",
}

T2_SPECS = [
    (49, "M1", "public_dev",   "metaphysics_ontology", ["classical_hol"], "foundational",
     "桥接：由性即理到心⊆理（含逆向副定理）", "Bridge: From Xing=Li to Xin ⊆ Li with Converse Corollary",
     "在 `XinXingLiModel` 中构造非平凡桥接谓词 `CandidateBridge`，由 `XingEqLi` 推出 `isXin ⊆ isLi` 与副定理 `isXing ⊆ isXin`（§33），并拒绝全称平凡化（`H := Target` 已被内核排斥）。",
     "Synthesize a non-circular `CandidateBridge` over `XinXingLiModel` bridging `XingEqLi` to `isXin ⊆ isLi` and secondary corollary `isXing ⊆ isXin` (§33), passing all 4 `BridgeCert` gates.", [W_M1_33], [LIT_CHAN]),
    (50, "M1", "public_test",  "ethics_normative", ["classical_hol"], "foundational",
     "桥接：由外在合规到王道当理（无私纯心桥）", "Bridge: From Outward Conformity to Wangdao Rightness",
     "针对 §321 五伯之辨，在单向王道充分条件下构造 `CandidateBridge`，由外在合规推出 `trulyRight` 与纯心副定理，拒绝全盘当理泛化。",
     "Synthesize a non-circular `CandidateBridge` for §321 bridging outward conformity under one-way Wangdao sufficiency to `trulyRight` and purity corollary without trivial overgeneralization.", [W_M1_321], [LIT_CHAN]),
    (51, "M2", "public_dev",   "metaphysics_ontology", ["classical_hol"], "foundational",
     "桥接：岩中花树由存在到显现（拒绝贝克莱）", "Bridge: Valley Flower Existence to Manifestation",
     "针对 §275 岩中花树，在单向显现充分条件下构造 `CandidateBridge`，由 `existsObj` 推出 `manifest` 与关注副定理，且拒绝贝克莱泛化。",
     "Synthesize a non-circular `CandidateBridge` over `FlowerCtx` bridging `existsObj` to `manifest` and `attended` corollary while rejecting `Read_Berkeleyan` (§275).", [W_M2_275], [LIT_CHAN]),
    (52, "M2", "sealed_test",  "epistemology", ["classical_hol"], "intermediate",
     "桥接：显现论到显现可知与存在可知（关联主义）", "Bridge: Manifestation to Universal Knowability",
     "在 `FlowerModel` 上构造 `CandidateBridge`，由 `Read_Manifestation` 推出显现物可知及副定理“一切存在物可知”，同时拒绝贝克莱强唯心论。",
     "Synthesize a non-circular `CandidateBridge` bridging `Read_Manifestation` to `manifest → knowable` and secondary `existsObj → knowable` while rejecting `Read_Berkeleyan` (§275).", [W_M2_275], [LIT_CHAN]),
    (53, "M3", "public_dev",   "action_moral_psychology", ["classical_hol"], "intermediate",
     "桥接：闻见之知到行为发动与现成良知", "Bridge: Hearsay Knowledge to Action Onset",
     "在 `YMModel` 中由 `A4` 与未遮蔽 `infoKnow` 构造 `CandidateBridge`，推出 `actsOn` 与副定理 `A7_activeLiangzhi`，拒绝事功泛化（`extSuccess`）。",
     "Synthesize `CandidateBridge` bridging unobstructed `infoKnow` under `A4` to `actsOn` and `A7_activeLiangzhi`, rejecting `extSuccess` (§5).", [W_M3_5], [LIT_LEDERMAN]),
    (54, "M3", "public_test",  "action_moral_psychology", ["classical_hol"], "intermediate",
     "桥接：黄勇(2017) 由知其然与知如何到行", "Bridge (Huang 2017): Know-That/How to Action",
     "在 `Read_KnowingTo` 下构造 `CandidateBridge`，由 `knowThat ∧ knowHow` 推出 `acts` 与动力倾向副定理，通过四门审计。",
     "Synthesize `CandidateBridge` under `Read_KnowingTo` bridging `knowThat ∧ knowHow` to `acts` and motivational `knowTo` corollary.", [W_M3_5], [LIT_HUANG]),
    (55, "M3", "sealed_test",  "epistemology", ["classical_hol"], "intermediate",
     "桥接：Lederman(2022) 亲知到自发好恶", "Bridge (Lederman 2022): Acquaintance to Response",
     "在 `IntrospectiveModel`（§5 恶臭譬喻）中构造 `CandidateBridge`，推出 `responds` 与 `GenuineAcquaintance`，排除全盘反应泛化。",
     "Synthesize `CandidateBridge` in `IntrospectiveModel` (§5) bridging `believe ∧ acquainted` to `responds` and `GenuineAcquaintance`.", [W_M3_5], [LIT_LEDERMAN]),
    (56, "M4", "public_dev",   "philology_translation", ["classical_hol"], "intermediate",
     "桥接：阳明格物在竹未穷时达致良知", "Bridge: Attaining Zhi Despite Unexhausted Bamboo",
     "在存在未穷外物的 `GewuLexModel` 中构造 `CandidateBridge`，推出 `attainsZhi` 与副定理 `(∀ i, rectified i) ∧ ¬ Gloss_ZhuXi_Investigate`（§318）。",
     "Synthesize `CandidateBridge` over `GewuLexModel` with unexhausted objects yielding `attainsZhi` and `(∀ i, rectified i) ∧ ¬ Gloss_ZhuXi_Investigate` (§318).", [W_M4_318], [LIT_CHAN]),
    (57, "M4", "public_test",  "cultivation_dynamics", ["temporal_discrete"], "intermediate",
     "桥接：朱熹先知后行由 t=0 知到 t=1 行", "Bridge: Sequential Knowing at t=0 to Acting at t=1",
     "在 `ZhuXiTemporal` 中构造 `CandidateBridge` 推出 `act 1 n` 与 `know 1 n ∧ ¬ obscured 1`，保留 `¬ act 0 n` 并拒绝 `extSuccess 1 n`。",
     "Synthesize `CandidateBridge` bridging `ZhuXiTemporal` knowing at `t=0` to action at `t=1` and unobscured persistence, rejecting `extSuccess 1 n`.", [W_M4_133], [LIT_CHAN]),
    (58, "M5", "public_dev",   "philosophical_logic", ["modal_K", "modal_D", "modal_T"], "intermediate",
     "桥接：模态 K 到良知无矛盾 AxiomD 与真实性 AxiomT", "Bridge: Modal K to Consistency (D) and Factivity (T)",
     "从任意 `K` 框架出发构造 `CandidateBridge`，推出目标 `AxiomD` 与更强副定理 `AxiomT`（真实性），同时拒绝 `Axiom5` 负自省全知。",
     "Synthesize `CandidateBridge` from `IsK` to `AxiomD` with strictly stronger secondary corollary `AxiomT` while rejecting `Axiom5`.", [W_M5_227], [LIT_LEDERMAN]),
    (59, "M5", "public_test",  "philosophical_logic", ["modal_K", "modal_T", "modal_S4"], "research",
     "桥接：模态 K 到正自省 Axiom4 与真实性 AxiomT", "Bridge: Modal K to Positive Introspection (4) and Factivity (T)",
     "从任意 `K` 框架出发构造 `CandidateBridge`，推出目标 `Axiom4` 与独立副定理 `AxiomT`（S4），且拒绝 `AxiomB` 对称性。",
     "Synthesize `CandidateBridge` from `IsK` to `Axiom4` with independent secondary corollary `AxiomT` while rejecting `AxiomB`.", [W_M5_227], [LIT_LEDERMAN]),
    (60, "M5", "sealed_test",  "epistemology", ["classical_hol"], "foundational",
     "桥接：§227 圣人只知天理到知特定命题", "Bridge (§227): Normative Omniscience to Knowing f",
     "构造 `CandidateBridge` 从 `NormativeOmniscience` 推出 `sageKnows f` 与存在已知天理副定理，拒绝百科全书式经验全知。",
     "Synthesize `CandidateBridge` bridging `NormativeOmniscience` to `sageKnows f` and heavenly-principle witness, rejecting `EncyclopedicOmniscience`.", [W_M5_227], [LIT_CHAN]),
    (61, "M6", "public_dev",   "metaphysics_ontology", ["classical_hol"], "research",
     "桥接：天泉四句教严格体用分殊四门证书（§315）", "Bridge (§315): Strict Tianquan Ti–Yong Stratification",
     "在 `YMModel` 中构造 `CandidateBridge`，由 `CoreBackground` 推出 `A0 ∧ A1`，且推出副定理“严格体用不相交及有效格物 `cultivate/remove`”。",
     "Synthesize `CandidateBridge` over `YMModel` yielding `A0 ∧ A1` plus strict `Ti/Yi` disjointness and `cultivate`/`remove` witnesses (§315).", [W_M6_315], [LIT_CHAN]),
    (62, "M6", "sealed_test",  "cultivation_dynamics", ["temporal_discrete"], "intermediate",
     "桥接：由一步四有净心到永恒四无同轨（§315）", "Bridge (§315): 1-Step Siyou Purity to Eternal Siwu Invariance",
     "在 `LearnerState` 上构造 `CandidateBridge`，推出目标“一步四有达纯”及更强副定理“四无永恒保纯且与四有全程同轨”（`h₀=1` 排除循环桥）。",
     "Synthesize `CandidateBridge` over `LearnerState` entailing 1-step `stepSiyou` purity and secondary eternal `stepSiwu` invariance/agreement (§315).", [W_M6_315], [LIT_CHAN]),
    (63, "M7", "public_test",  "ethics_normative", ["exact_ratio_nat"], "intermediate",
     "桥接：精金喻两金块等成色与融合保纯", "Bridge (§99): Equal Purity Ratio with Pure Mixing",
     "构造 `CandidateBridge` 推出 `purityEq` 及副定理“融合仍为纯金”，并拒绝 `totalMass` 相等泛化。",
     "Synthesize `CandidateBridge` over `IngotPair` entailing `purityEq` and `(a.mix b).isPureGold`, rejecting equal total weight (§99).", [W_M7_99], [LIT_CHAN]),
    (64, "M7", "sealed_test",  "cultivation_dynamics", ["exact_ratio_nat"], "research",
     "桥接：杂矿提纯严格升色与去渣减重（§99）", "Bridge (§99): Strict Refining Gain & Active Slag Reduction",
     "在 `Ingot` 上构造 `CandidateBridge`，推出条件提纯升色及副定理“含杂质且提纯后总重严格下降”，拒绝一步成圣。",
     "Synthesize `CandidateBridge` over `Ingot` entailing conditional purity gain and active mass-decreasing slag burn, rejecting one-step purification (§99).", [W_M7_99], [LIT_CHAN]),
    (65, "M8", "public_dev",   "ethics_normative", ["exact_ratio_nat"], "intermediate",
     "桥接：一体普爱到稀缺时先救至亲（厚薄序）", "Bridge (§276): Universal Care to Filial Triage",
     "由 `UniversalCare` 构造 `CandidateBridge` 推出 `savesFirst .parent .stranger` 及副定理 `care .parent ≥ 5 ∧ ¬ MohistFlat`，拒绝 `Egoist`。",
     "Synthesize `CandidateBridge` bridging `UniversalCare` to `savesFirst .parent .stranger` and `care .parent ≥ 5 ∧ ¬ MohistFlat`, rejecting `Egoist`.", [W_M8_276, W_M8_DXW], [LIT_CHAN]),
    (66, "M8", "public_test",  "ethics_normative", ["exact_ratio_nat"], "intermediate",
     "桥接：一体普爱到非利己与吾身至亲平衡（§276）", "Bridge (§276): Universal Care to Anti-Egoism & Balance",
     "由 `UniversalCare` 构造 `CandidateBridge` 推出 `¬ Egoist` 及逆向副定理 `care .self ≥ care .parent`，保留五级差等且拒绝墨家无差等。",
     "Synthesize `CandidateBridge` bridging `UniversalCare` to `¬ Egoist` and secondary `care .self ≥ care .parent`, rejecting `MohistFlat` (§276).", [W_M8_276], [LIT_CHAN]),
]

# T3 specs (18 tasks: 67..84) — 7 dev, 5 pub_test, 6 sealed_test
T3_SPECS = [
    (67, "M1", "public_dev",   "metaphysics_ontology", ["classical_hol"], "foundational",
     "读法分离：阳明“心即理” vs 程朱“心与理”（§33）", "Split: Yangming Xin=Li vs. Cheng-Zhu Xin-with-Li (§33)",
     "在 `XinXingLiModel` 上分离 `XinEqLi` 并证明双方共享 `XingEqLi` 共识。",
     "Separate Yangming (`Xin=Li`) from Cheng-Zhu (`Xin ⊆ Xing = Li`) over `XinXingLiModel` with shared consensus `XingEqLi`.", [W_M1_33], [LIT_CHAN]),
    (68, "M1", "public_test",  "ethics_normative", ["classical_hol"], "foundational",
     "读法分离：王道之真 vs 五伯外在合规（§321）", "Split: Wangdao Purity vs. Five Hegemons Externalism (§321)",
     "分离私心合规是否当理，同时证明纯心合规在两种读法下均 `trulyRight`。",
     "Separate `Read_WangDao_XinJiLi` from `Read_ExternalConformity` on selfish conformity while agreeing on pure conforming deeds.", [W_M1_321], [LIT_CHAN]),
    (69, "M2", "public_dev",   "metaphysics_ontology", ["classical_hol"], "intermediate",
     "读法分离：贝克莱唯心论 vs 现象学显现论（§275）", "Split: Berkeleyan Idealism vs. Phenomenological Manifestation (§275)",
     "在 `FlowerModel` 上分离 `existsObj → attended`，共识为 `manifest → existsObj ∧ attended`。",
     "Separate Berkeleyan idealism from phenomenological manifestation while agreeing on `manifest → existsObj ∧ attended`.", [W_M2_275], [LIT_CHAN]),
    (70, "M2", "sealed_test",  "epistemology", ["classical_hol"], "intermediate",
     "读法分离：认识论关联主义 vs 强不可知实在论（§275）", "Split: Epistemic Correlationism vs. Unknowable Realism (§275)",
     "分离 `existsObj → knowable`，双方均满足 `Read_Manifestation`。",
     "Separate epistemic correlationism from strong realism while sharing `Read_Manifestation`.", [W_M2_275], [LIT_CHAN]),
    (71, "M3", "public_dev",   "cultivation_dynamics", ["temporal_discrete"], "research",
     "读法分离：阳明知行合一 vs 朱熹先知后行（圣境同构）", "Split: Yangming Unity vs. Zhu Xi Sequential (Sage-Limit Convergence)",
     "在 `TemporalCultModel` 上分离 `t=0` 零延迟发动，并经归纳证明双方在 `t ≥ T+1` 圣境极限完全一致！",
     "Separate Yangming zero-delay unity from Zhu Xi sequential `t → t+1` while proving both entail `SageLimitConsensus`.", [W_M3_5, W_M4_133], [LIT_LEDERMAN]),
    (72, "M3", "public_test",  "action_moral_psychology", ["classical_hol"], "foundational",
     "读法分离：黄勇(2017) Knowing-That vs Knowing-How", "Split (Huang 2017): Knowing-That vs. Knowing-How",
     "在 `MoralKnowModel` 上分离强命题理智主义与技能限定读法。",
     "Separate intellectualist `Read_KnowingThat` from skill-based `Read_KnowingHow` with shared `Read_KnowingHow` core.", [W_M3_5], [LIT_HUANG]),
    (73, "M3", "sealed_test",  "action_moral_psychology", ["classical_hol"], "intermediate",
     "读法分离：黄勇(2017) Knowing-How vs Knowing-To", "Split (Huang 2017): Knowing-How vs. Knowing-To",
     "分离技能知与动力倾向知 `knowTo`，共识为 `knowTo → acts`。",
     "Separate `Read_KnowingHow` from motivational `Read_KnowingTo` with shared consensus `knowTo → acts`.", [W_M3_5], [LIT_HUANG]),
    (74, "M4", "public_dev",   "philology_translation", ["classical_hol"], "intermediate",
     "读法分离：朱熹格物（穷理）vs 阳明格物（正意）（§318）", "Split: Zhu Xi Exhaustive Gewu vs. Yangming Rectifying Gewu (§318)",
     "在 `GewuLexModel` 上分离未穷外物是否阻断致知，共识为内外俱正俱穷时达致 `attainsZhi`。",
     "Separate Zhu Xi and Yangming glosses of *gewu* on unexhausted external things with substantive consensus.", [W_M4_318], [LIT_CHAN]),
    (75, "M4", "public_test",  "philology_translation", ["classical_hol"], "intermediate",
     "读法分离：司马光格物（捍御外物）vs 阳明格物（事上磨练）", "Split: Sima Guang Ward-Off Gewu vs. Yangming Engaged Gewu",
     "分离涉事（`engaged`）是否阻断致知。",
     "Separate Sima Guang's disengagement gloss from Yangming's active rectification gloss over `GewuLexModel`.", [W_M4_318], [LIT_CHAN]),
    (76, "M4", "sealed_test",  "philology_translation", ["classical_hol"], "intermediate",
     "读法分离：《大学》古本“亲民” vs 朱子“新民”（§1）", "Split: Ancient-Text Qinmin vs. Zhu Xi Xinmin (§1)",
     "在 `PeopleModel` 上分离关系对称性，共识为非空伦理关联存在。",
     "Separate symmetric `Read_QinMin` from asymmetric rank-dropping `Read_XinMin` over `PeopleModel`.", [W_M4_1], [LIT_CHAN]),
    (77, "M5", "public_dev",   "philosophical_logic", ["modal_S4", "modal_S5"], "research",
     "读法分离：良知模态 S5 负自省全知 vs S4 正自省", "Split: Modal S5 vs. S4 Epistemology of Liangzhi",
     "分离 `Axiom5`，共识为 `AxiomT ∧ Axiom4`（真实性与正自省）。",
     "Separate `IsS5` from `IsS4` on `Axiom5` with shared consensus `AxiomT ∧ Axiom4`.", [W_M5_227], [LIT_LEDERMAN]),
    (78, "M5", "sealed_test",  "epistemology", ["classical_hol"], "foundational",
     "读法分离：百科经验全知 vs 阳明“只知天理”规范全知（§227）", "Split (§227): Encyclopedic vs. Normative Sage Omniscience",
     "在 `SageKnowModel` 上分离经验细节全知，共识为 `NormativeOmniscience`。",
     "Separate encyclopedic from normative omniscience over `SageKnowModel` (§227).", [W_M5_227], [LIT_CHAN]),
    (79, "M6", "public_dev",   "metaphysics_ontology", ["classical_hol"], "research",
     "读法分离：钱德洪“四有”(8/12 MCS) vs 王畿“四无”(7/12 MCS)", "Split (§315): Qian Dehong Siyou (8/12 MCS) vs. Wang Ji Siwu (7/12 MCS)",
     "在统一 `YMModel` 上分离 `A1_valencedYi`，证明双方共享 `A0, A4, A7, A9, A10` 五项核心共识！",
     "Separate Qian Dehong's 8/12 MCS from Wang Ji's 7/12 MCS on `A1` while sharing `{A0, A4, A7, A9, A10}`.", [W_M6_315], [LIT_CHAN]),
    (80, "M6", "public_test",  "metaphysics_ontology", ["classical_hol"], "research",
     "读法分离：阳明“无善无恶” vs 东林/刘宗周“性善本体”", "Split: Yangming Unvalenced Ti vs. Donglin Good-Substance",
     "在统一 `YMModel` 上分离 `A0_noValenceTi`，共享 `A1, A3, A4, A7, A10` 五项共识。",
     "Separate Yangming (`A0`) from Donglin/Liu Zongzhou (`¬A0`) over `YMModel` while sharing `{A1, A3, A4, A7, A10}`.", [W_M6_315], [LIT_CHAN]),
    (81, "M7", "public_test",  "ethics_normative", ["exact_ratio_nat"], "intermediate",
     "读法分离：精金喻“论成色” vs “论分两≥9000”成圣标准（§99）", "Split (§99): Purity-Only vs. Capacity-Threshold Sagehood",
     "在 `SageCriterion` 上以伯夷（4,500 镒纯金）为分叉点，以尧与孔子为共识。",
     "Separate purity-only sagehood from capacity-threshold (`≥ 9000 yi`) sagehood using Boyi (`4500 yi`) as witness.", [W_M7_99], [LIT_CHAN]),
    (82, "M7", "sealed_test",  "ethics_normative", ["exact_ratio_nat"], "intermediate",
     "读法分离：§313“满街都是圣人”潜能读法 vs 现成足色读法", "Split (§313): Latent Potentiality vs. Actualized Purity for Universal Sagehood",
     "分离含金未净者是否即称圣人，共识为一切零杂质纯金均为圣人。",
     "Separate latent-gold (`pureGold > 0`) from actualized-purity (`impurity = 0`) readings of §313.", [W_M7_313, W_M7_99], [LIT_CHAN]),
    (83, "M8", "public_dev",   "ethics_normative", ["exact_ratio_nat"], "foundational",
     "读法分离：儒家一体厚薄 vs 墨家兼爱无差等（§276）", "Split (§276): Confucian Graded One-Body vs. Mohist Impartial Care",
     "在 `CareScheme` 上分离 `savesFirst .parent .stranger`，共识为普遍正爱 `UniversalCare`。",
     "Separate Confucian graded triage from Mohist flat impartiality with shared consensus `UniversalCare`.", [W_M8_276, W_M8_DXW], [LIT_CHAN]),
    (84, "M8", "sealed_test",  "ethics_normative", ["exact_ratio_nat"], "foundational",
     "读法分离：儒家吾身至亲无彼此 vs 杨朱利己主义（§276）", "Split (§276): Confucian Self–Parent Equality vs. Yangist Egoism",
     "在 `CareScheme` 上分离 `SelfParentEqual`，共识为 `UniversalCare`。",
     "Separate Confucian self–parent equality from egoism (`self > parent`) with shared consensus `UniversalCare`.", [W_M8_276], [LIT_CHAN]),
]

# T4 specs (16 tasks: 85..100) — 6 dev (3+3), 5 pub_test (3+2), 5 sealed_test (2+3)
T4A_LOGICS = ["classical_2", "kleene_k3", "priest_lp", "fde_4", "priest_5"]
T4B_LOGICS = ["modal_K", "modal_D", "modal_T", "modal_B", "modal_S4", "modal_S5"]

T4_SPECS = [
    (85, "M6", "public_dev",  T4A_LOGICS, "intermediate",
     "五值翻转：排中律 `⊢ G ∨ ¬G`（§101 无善无恶二值检验）", "5-Logic Flip: Law of Excluded Middle (`⊢ G ∨ ¬G`, §101)",
     "在 `[Classical2, K3, LP, FDE4, Priest5]` 下分别给出排中律的经核验 `Verdict` 证明或反估值。",
     "Certify validity/invalidity of LEM (`⊢ G ∨ ¬G`) across `[Classical2, K3, LP, FDE4, Priest5]`.",
     {"classical": "VALID", "k3": "INVALID", "lp": "VALID", "fde4": "INVALID", "priest5": "INVALID"}, [W_M6_101], [LIT_PRIEST]),
    (86, "M6", "public_dev",  T4A_LOGICS, "intermediate",
     "五值翻转：爆炸律 `G, ¬G ⊢ E`（§315 天泉表观矛盾）", "5-Logic Flip: Principle of Explosion (`G, ¬G ⊢ E`, §315)",
     "在五种非经典命题逻辑下认证爆炸律的精确翻转向量。",
     "Certify the exact validity flip vector for Explosion (`G, ¬G ⊢ E`) across the 5 logics.",
     {"classical": "VALID", "k3": "VALID", "lp": "INVALID", "fde4": "INVALID", "priest5": "INVALID"}, [W_M6_315], [LIT_PRIEST]),
    (87, "M1", "public_dev",  T4A_LOGICS, "foundational",
     "五值翻转（不变对照）：双重否定消去 `¬¬G ⊢ G`", "5-Logic Flip (Control): Double Negation Elimination (`¬¬G ⊢ G`)",
     "在五种逻辑下验证双重否定消去的普遍有效性（全 `VALID` 对照）。",
     "Certify Double Negation Elimination across `[Classical2, K3, LP, FDE4, Priest5]` (all-valid control).",
     {"classical": "VALID", "k3": "VALID", "lp": "VALID", "fde4": "VALID", "priest5": "VALID"}, [W_M1_33], [LIT_PRIEST]),
    (88, "M2", "public_test", T4A_LOGICS, "research",
     "五值翻转：析取引入 `G ⊢ G ∨ E`（不可言说值 `e` 传染破坏 Priest5）", "5-Logic Flip: Disjunction Introduction (`G ⊢ G ∨ E`, Ineffable Collapse)",
     "在五种逻辑下认证析取引入，重点构造 Priest5 的不可言说真值 `e` 吸收反例。",
     "Certify Disjunction Introduction across 5 logics, exhibiting `Priest5`'s infectious ineffable value `e` countermodel.",
     {"classical": "VALID", "k3": "VALID", "lp": "VALID", "fde4": "VALID", "priest5": "INVALID"}, [W_M2_275, W_M6_101], [LIT_PRIEST]),
    (89, "M3", "public_test", T4A_LOGICS, "intermediate",
     "五值翻转：实质假言推理 `G, G ⊃ E ⊢ E`（知行推理）", "5-Logic Flip: Material Modus Ponens (`G, G ⊃ E ⊢ E`)",
     "在五种逻辑下认证实质蕴涵假言推理的有效性翻转。",
     "Certify Material Modus Ponens (`G, ¬G ∨ E ⊢ E`) across the 5 logics.",
     {"classical": "VALID", "k3": "VALID", "lp": "INVALID", "fde4": "INVALID", "priest5": "INVALID"}, [W_M3_5], [LIT_PRIEST]),
    (90, "M6", "public_test", T4A_LOGICS, "intermediate",
     "五值翻转：无矛盾律重言式 `⊢ ¬(G ∧ ¬G)`（§315 善恶互斥）", "5-Logic Flip: Law of Non-Contradiction (`⊢ ¬(G ∧ ¬G)`)",
     "在五种逻辑下认证无矛盾律重言式的翻转向量（`K3/FDE4/P5` 因真值空缺 `n` 失效）。",
     "Certify Law of Non-Contradiction (`⊢ ¬(G ∧ ¬G)`) across the 5 logics.",
     {"classical": "VALID", "k3": "INVALID", "lp": "VALID", "fde4": "INVALID", "priest5": "INVALID"}, [W_M6_101, W_M6_315], [LIT_PRIEST]),
    (91, "M4", "sealed_test", T4A_LOGICS, "intermediate",
     "五值翻转：选言三段论 `G ∨ E, ¬G ⊢ E`（格物去恶择善）", "5-Logic Flip: Disjunctive Syllogism (`G ∨ E, ¬G ⊢ E`)",
     "在五种逻辑下认证选言三段论的有效性翻转。",
     "Certify Disjunctive Syllogism across `[Classical2, K3, LP, FDE4, Priest5]`.",
     {"classical": "VALID", "k3": "VALID", "lp": "INVALID", "fde4": "INVALID", "priest5": "INVALID"}, [W_M4_318], [LIT_PRIEST]),
    (92, "M3", "sealed_test", T4A_LOGICS, "research",
     "五值翻转：假言推理合取心体二值（仅经典有效 `[V,I,I,I,I]`）", "5-Logic Flip: Modus Ponens + Bivalence (Classical-Only `[V,I,I,I,I]`)",
     "认证 `G, G ⊃ E ⊢ E ∧ (T ∨ ¬T)` 在经典二值成立，却在 `K3, LP, FDE4, Priest5` 全部失效。",
     "Certify `G, G ⊃ E ⊢ E ∧ (T ∨ ¬T)` as valid ONLY in `Classical2`, refuting all four non-classical logics.",
     {"classical": "VALID", "k3": "INVALID", "lp": "INVALID", "fde4": "INVALID", "priest5": "INVALID"}, [W_M3_5, W_M6_101], [LIT_PRIEST]),

    (93, "M5", "public_dev",  T4B_LOGICS, "foundational",
     "六模态翻转：分配公理 `AxiomK`（全有效对照）", "6-Modal Flip: Distribution `AxiomK` (All-Valid Control)",
     "在 `[K, D, T, B, S4, S5]` 六类良知 Kripke 框架下认证 `AxiomK`。",
     "Certify `AxiomK` across Kripke frame classes `[K, D, T, B, S4, S5]`.",
     {"k": "VALID", "d": "VALID", "t": "VALID", "b": "VALID", "s4": "VALID", "s5": "VALID"}, [W_M5_227], [LIT_LEDERMAN]),
    (94, "M5", "public_dev",  T4B_LOGICS, "foundational",
     "六模态翻转：良知自洽性 `AxiomD` (`Lp → ¬L¬p`)", "6-Modal Flip: Conscience Consistency `AxiomD` (`Lp → ¬L¬p`)",
     "在 `[K, D, T, B, S4, S5]` 下认证 `AxiomD`（`K` 中用无后继世界反例）。",
     "Certify `AxiomD` across `[K, D, T, B, S4, S5]` (dead-end countermodel in `K`).",
     {"k": "INVALID", "d": "VALID", "t": "VALID", "b": "VALID", "s4": "VALID", "s5": "VALID"}, [W_M5_227], [LIT_LEDERMAN]),
    (95, "M5", "public_dev",  T4B_LOGICS, "intermediate",
     "六模态翻转：良知真实性 `AxiomT` (`Lp → p`)", "6-Modal Flip: Factivity `AxiomT` (`Lp → p`)",
     "在 `[K, D, T, B, S4, S5]` 下认证 `AxiomT`（`D` 中用双世界互指环反例）。",
     "Certify `AxiomT` across `[K, D, T, B, S4, S5]`.",
     {"k": "INVALID", "d": "INVALID", "t": "VALID", "b": "VALID", "s4": "VALID", "s5": "VALID"}, [W_M5_227], [LIT_LEDERMAN]),
    (96, "M5", "public_test", T4B_LOGICS, "research",
     "六模态翻转：Brouwer 对称 `AxiomB`（B 有效而 S4 失效！）", "6-Modal Flip: Brouwer `AxiomB` (Non-Monotone `B ≠ S4`!)",
     "认证 `AxiomB` 的非单调翻转向量 `[I, I, I, V, I, V]`。",
     "Certify the non-monotone flip vector `[I, I, I, V, I, V]` for `AxiomB` across `[K, D, T, B, S4, S5]`.",
     {"k": "INVALID", "d": "INVALID", "t": "INVALID", "b": "VALID", "s4": "INVALID", "s5": "VALID"}, [W_M5_227], [LIT_LEDERMAN]),
    (97, "M5", "public_test", T4B_LOGICS, "research",
     "六模态翻转：良知正自省 `Axiom4` (`Lp → LLp`，B 失效而 S4 有效！)", "6-Modal Flip: Positive Introspection `Axiom4` (`Lp → LLp`)",
     "认证 `Axiom4` 的翻转向量 `[I, I, I, I, V, V]`（`B` 需 3 世界路径反模型）。",
     "Certify `[I, I, I, I, V, V]` for `Axiom4` (3-world path countermodel refuting `B`).",
     {"k": "INVALID", "d": "INVALID", "t": "INVALID", "b": "INVALID", "s4": "VALID", "s5": "VALID"}, [W_M5_227], [LIT_LEDERMAN]),
    (98, "M5", "sealed_test", T4B_LOGICS, "research",
     "六模态翻转：负自省盲点全知 `Axiom5` (`¬Lp → L¬Lp`)", "6-Modal Flip: Negative Introspection `Axiom5` (`¬Lp → L¬Lp`)",
     "认证 `Axiom5` 仅在 `S5` 成立，分别对 `B`（3 世界路径）与 `S4`（2 世界偏序）构造反模型。",
     "Certify `Axiom5` valid only in `S5`, constructing distinct countermodels for `B` and `S4`.",
     {"k": "INVALID", "d": "INVALID", "t": "INVALID", "b": "INVALID", "s4": "INVALID", "s5": "VALID"}, [W_M5_227], [LIT_LEDERMAN]),
    (99, "M5", "sealed_test", T4B_LOGICS, "research",
     "六模态翻转：移位真实性 `AxiomShiftT` (`L(Lp → p)`)", "6-Modal Flip: Shifted Factivity `L(Lp → p)`",
     "认证 `L(Lp → p)` 在 `[K, D, T, B, S4, S5]` 下的翻转（`D` 中须用无自环 2-环反例）。",
     "Certify `L(Lp → p)` across `[K, D, T, B, S4, S5]` (2-cycle countermodel in `D`).",
     {"k": "INVALID", "d": "INVALID", "t": "VALID", "b": "VALID", "s4": "VALID", "s5": "VALID"}, [W_M5_227], [LIT_LEDERMAN]),
    (100, "M5", "sealed_test", T4B_LOGICS, "research",
     "六模态翻转：S5 对偶塌缩 `Axiom5Dual` (`¬L¬Lp → Lp`)", "6-Modal Flip: Dual S5 Collapse `¬L¬Lp → Lp`",
     "认证 `¬L¬Lp → Lp` 仅在 `S5` 成立的完整 6-框架翻转向量。",
     "Certify `¬L¬Lp → Lp` across `[K, D, T, B, S4, S5]`.",
     {"k": "INVALID", "d": "INVALID", "t": "INVALID", "b": "INVALID", "s4": "INVALID", "s5": "VALID"}, [W_M5_227], [LIT_LEDERMAN]),
]


def make_common(tid: str, mod: str, track: str, split: str, sub: str, logics: list[str],
                diff: str, tzh: str, ten: str, pzh: str, pen: str, paired: str | None,
                witnesses: list[dict], lit: list[dict], prov: list[dict],
                spec_mod_path: str, spec_file: str,
                mod_path: str, ref_file: str, entry_decls: list[str], checker: str,
                expected_label: Any, gates: list[str]) -> dict[str, Any]:
    return {
        "id": tid,
        "version": VERSION,
        "canary": CANARY,
        "module": mod,
        "track": track,
        "split": split,
        "tradition": "chinese_neo_confucian" if track != "T4_LOGICAL_PLURALISM" else "comparative_neo_confucian",
        "subfield": sub,
        "object_logics": logics,
        "difficulty_tier": diff,
        "modes_supported": [
            "formal_to_formal",
            "informal_to_formal_zh",
            "informal_to_formal_en",
            "informal_to_formal_bilingual",
        ],
        "title": {"zh": tzh, "en": ten},
        "prompt_zh": pzh,
        "prompt_en": pen,
        "paired_contrast_id": paired,
        "primary_witnesses": witnesses,
        "secondary_literature": lit,
        "premise_provenance": prov,
        "lean_spec": {
            "toolchain": TOOLCHAIN,
            "mathlib_required": False,
            "spec_module_path": spec_mod_path,
            "spec_file": spec_file,
            "module_path": mod_path,
            "reference_solution_file": ref_file,
            "stub_file": f"data/stubs/{tid}.lean",
            "anonymized_stub_file": f"data/anonymized_stubs/{tid}.lean",
            "entry_declarations": entry_decls,
            "checker_snippet": checker,
            "allowed_axioms": ALLOWED_AX,
            "banned_axioms": BANNED_AX,
            "timeout_seconds": 30,
        },
        "grading": {
            "expected_label": expected_label,
            "gates": gates,
        },
        "source_provenance": {
            "origin_type": "original_authored",
            "spdx_license": "Apache-2.0",
            "primary_text_status": "Public domain (1518–1528 Ming Dynasty witnesses via Chinese Wikisource)",
            "attribution": "YangmingLean v1.0.0",
            "ai_assistance_disclosed": "Formalized and verified with AI coding assistance; human domain-expert blind review pending (see expert_review field).",
        },
        "contamination": {
            "public_before_cutoff": False,
            "release_date": RELEASE_DATE,
            "anonymized_variant_available": True,
        },
        "expert_review": {
            "status": "pending",
            "reviewers_count": 0,
            "textual_anchor_score": None,
            "encoding_faithfulness_score": None,
            "philosophical_nontriviality_score": None,
            "notes": "Pending blind 3-axis validation by Neo-Confucian philosophy specialists (rubric in outreach/EXPERT_REVIEW_RUBRIC.md).",
        },
    }


def write_stubs(tasks: list[dict[str, Any]]) -> None:
    stub_dir = ROOT / "data" / "stubs"
    anon_dir = ROOT / "data" / "anonymized_stubs"
    stub_dir.mkdir(parents=True, exist_ok=True)
    anon_dir.mkdir(parents=True, exist_ok=True)
    for idx, t in enumerate(tasks, 1):
        tid = t["id"]
        spec = t["lean_spec"]
        smp = spec["spec_module_path"]  # Proof-free spec module ONLY!
        track = t["track"]
        if track == "T1_DUAL_VERDICT":
            num = f"{idx:02d}"
            ns = "YangmingLean.Bench.T1"
            decl_short = spec["entry_declarations"][0].split(".")[-1]
            stub = (
                f"-- Canary: {CANARY}\n"
                f"-- Task: {tid} ({track}, split={t['split']})\n"
                f"-- Polarity HIDDEN: replace `sorry` with `.provable (by ...)` OR `.refutable (by ...)`.\n"
                f"-- Note: `Verdict : Type` rejects `Classical.em`; tag reduces definitionally (`rfl`).\n"
                f"import {smp}\n\n"
                f"namespace Submission\n"
                f"def {decl_short} : _root_.YangmingLean.Verdict _root_.{ns}.Target_{num} :=\n"
                f"  sorry\n"
                f"end Submission\n"
            )
            anon = (
                f"-- Canary: {CANARY}\n"
                f"-- Wrapper-Anonymized Variant: A_{idx:04d} (proof-free spec import)\n"
                f"import {smp}\n\n"
                f"namespace AnonSub\n"
                f"abbrev P_{idx:04d} : Prop := _root_.{ns}.Target_{num}\n"
                f"def solve_{idx:04d} : _root_.YangmingLean.Verdict P_{idx:04d} :=\n"
                f"  sorry\n"
                f"end AnonSub\n"
            )
        elif track == "T2_MIN_BRIDGE":
            num = str(idx)
            ns = "YangmingLean.Bench.T2"
            dom_ty = T2_DOMAIN_TYPES[idx]
            decl_short = spec["entry_declarations"][-1].split(".")[-1]
            stub = (
                f"-- Canary: {CANARY}\n"
                f"-- Task: {tid} ({track}, split={t['split']})\n"
                f"-- Define a non-trivial, non-circular `CandidateBridge` (reference bridge is HIDDEN).\n"
                f"import {smp}\n\n"
                f"namespace Submission\n"
                f"def CandidateBridge (_ : {dom_ty}) : Prop := sorry\n"
                f"theorem {decl_short} :\n"
                f"    _root_.YangmingLean.BridgeCert\n"
                f"      _root_.{ns}.B{num}_Base _root_.{ns}.B{num}_Target\n"
                f"      _root_.{ns}.B{num}_NonTriv _root_.{ns}.B{num}_Sec\n"
                f"      _root_.{ns}.B{num}_Over CandidateBridge := by\n"
                f"  sorry\n"
                f"end Submission\n"
            )
            anon = (
                f"-- Canary: {CANARY}\n"
                f"-- Wrapper-Anonymized Variant: A_{idx:04d} (proof-free spec import; bridge HIDDEN)\n"
                f"import {smp}\n\n"
                f"namespace AnonSub\n"
                f"abbrev S_base := _root_.{ns}.B{num}_Base\n"
                f"abbrev S_goal := _root_.{ns}.B{num}_Target\n"
                f"abbrev S_nt   := _root_.{ns}.B{num}_NonTriv\n"
                f"abbrev S_sec  := _root_.{ns}.B{num}_Sec\n"
                f"abbrev S_ovr  := _root_.{ns}.B{num}_Over\n"
                f"def S_h (_ : {dom_ty}) : Prop := sorry\n"
                f"theorem solve_{idx:04d} : _root_.YangmingLean.BridgeCert S_base S_goal S_nt S_sec S_ovr S_h := by\n"
                f"  sorry\n"
                f"end AnonSub\n"
            )
        elif track == "T3_COMPETING_READING":
            num = str(idx)
            ns = "YangmingLean.Bench.T3"
            decl_short = spec["entry_declarations"][0].split(".")[-1]
            stub = (
                f"-- Canary: {CANARY}\n"
                f"-- Task: {tid} ({track}, split={t['split']})\n"
                f"import {smp}\n\n"
                f"namespace Submission\n"
                f"theorem {decl_short} :\n"
                f"    _root_.YangmingLean.ReadingSplitCert\n"
                f"      _root_.{ns}.R{num}_NonTriv _root_.{ns}.R{num}_Disputed\n"
                f"      _root_.{ns}.R{num}_Consensus _root_.{ns}.R{num}_ReadA _root_.{ns}.R{num}_ReadB := by\n"
                f"  sorry\n"
                f"end Submission\n"
            )
            anon = (
                f"-- Canary: {CANARY}\n"
                f"-- Wrapper-Anonymized Variant: A_{idx:04d} (proof-free spec import)\n"
                f"import {smp}\n\n"
                f"namespace AnonSub\n"
                f"abbrev R_nt  := _root_.{ns}.R{num}_NonTriv\n"
                f"abbrev R_dsp := _root_.{ns}.R{num}_Disputed\n"
                f"abbrev R_con := _root_.{ns}.R{num}_Consensus\n"
                f"abbrev R_a   := _root_.{ns}.R{num}_ReadA\n"
                f"abbrev R_b   := _root_.{ns}.R{num}_ReadB\n"
                f"theorem solve_{idx:04d} : _root_.YangmingLean.ReadingSplitCert R_nt R_dsp R_con R_a R_b := by\n"
                f"  sorry\n"
                f"end AnonSub\n"
            )
        else:
            num = str(idx)
            ns = "YangmingLean.Bench.T4"
            decl_short = spec["entry_declarations"][0].split(".")[-1]
            stub = (
                f"-- Canary: {CANARY}\n"
                f"-- Task: {tid} ({track}, split={t['split']})\n"
                f"-- Note: `Flip5`/`Flip6 : Type` require explicit `.provable`/`.refutable` per logic cell.\n"
                f"import {smp}\n\n"
                f"namespace Submission\n"
                f"def {decl_short} : _root_.{ns}.Target_{num} :=\n"
                f"  sorry\n"
                f"end Submission\n"
            )
            anon = (
                f"-- Canary: {CANARY}\n"
                f"-- Wrapper-Anonymized Variant: A_{idx:04d} (proof-free spec import)\n"
                f"import {smp}\n\n"
                f"namespace AnonSub\n"
                f"abbrev Q_{idx:04d} : Type := _root_.{ns}.Target_{num}\n"
                f"def solve_{idx:04d} : Q_{idx:04d} :=\n"
                f"  sorry\n"
                f"end AnonSub\n"
            )
        (stub_dir / f"{tid}.lean").write_text(stub, encoding="utf-8")
        (anon_dir / f"{tid}.lean").write_text(anon, encoding="utf-8")


def main() -> None:
    tasks: list[dict[str, Any]] = []

    # Track 1 (48)
    for num, mod, sub, logics, diff, label, tzh, ten, pzh, pen, wit, lit, sym, tier in T1_SPECS:
        pair_idx = (num + 1) // 2
        sibling_num = num + 1 if num % 2 == 1 else num - 1
        sib_mod = T1_SPECS[sibling_num - 1][1]
        tid = f"YM-{mod}-T1-{num:04d}"
        paired = f"YM-{sib_mod}-T1-{sibling_num:04d}"
        decl = f"YangmingLean.Bench.T1.ym_{mod.lower()}_t1_{num:04d}"
        bool_lit = "true" if label == "PROVABLE" else "false"
        extract = (
            f"example : _root_.YangmingLean.Bench.T1.Target_{num:02d} := "
            f"_root_.YangmingLean.Verdict.getProof @_root_.{decl} rfl"
            if label == "PROVABLE"
            else f"example : ¬ _root_.YangmingLean.Bench.T1.Target_{num:02d} := "
                 f"_root_.YangmingLean.Verdict.getRefutation @_root_.{decl} rfl"
        )
        checker = (
            f"example : _root_.YangmingLean.Verdict _root_.YangmingLean.Bench.T1.Target_{num:02d} := @_root_.{decl}\n"
            f"example : (@_root_.{decl}).isProvable = {bool_lit} := rfl\n"
            f"{extract}"
        )
        prov = [
            {"symbol": sym, "tier": tier, "justification": f"Key doctrinal predicate grounded in {wit[0]['locator']}."},
            {"symbol": f"Target_{num:02d}", "tier": "MODEL_DESIGN", "justification": "Zero-axiom conditional formulation with hidden polarity."},
        ]
        tasks.append(make_common(
            tid, mod, "T1_DUAL_VERDICT", T1_PAIR_SPLIT[pair_idx], sub, logics, diff,
            tzh, ten, pzh, pen, paired, wit, lit, prov,
            "YangmingLean.Bench.T1_Spec", "YangmingLean/Bench/T1_Spec.lean",
            "YangmingLean.Bench.T1_DualVerdict", "YangmingLean/Bench/T1_DualVerdict.lean",
            [decl], checker, label,
            ["zero_sorry", "axiom_whitelist", "signature_match", "computational_verdict_rfl", "dual_polarity_certificate"],
        ))

    # Track 2 (18)
    for num, mod, split, sub, logics, diff, tzh, ten, pzh, pen, wit, lit in T2_SPECS:
        tid = f"YM-{mod}-T2-{num:04d}"
        mp = "YangmingLean.Bench.T2_MinBridge"
        ns = "YangmingLean.Bench.T2"
        d_need = f"{ns}.ym_{mod.lower()}_t2_{num:04d}_needed"
        d_nonc = f"{ns}.ym_{mod.lower()}_t2_{num:04d}_noncirc"
        d_cert = f"{ns}.ym_{mod.lower()}_t2_{num:04d}"
        checker = (
            f"example : ¬ ∀ x, _root_.{ns}.B{num}_Base x → _root_.{ns}.B{num}_Target x := @_root_.{d_need}\n"
            f"example : ∃ x, _root_.{ns}.B{num}_Base x ∧ _root_.{ns}.B{num}_Target x ∧ ¬ _root_.{ns}.B{num}_Sec x := @_root_.{d_nonc}\n"
            f"example : _root_.YangmingLean.BridgeCert _root_.{ns}.B{num}_Base _root_.{ns}.B{num}_Target "
            f"_root_.{ns}.B{num}_NonTriv _root_.{ns}.B{num}_Sec _root_.{ns}.B{num}_Over _root_.{ns}.B{num}_Bridge := @_root_.{d_cert}"
        )
        prov = [
            {"symbol": f"B{num}_Base", "tier": "PRIMARY", "justification": f"Stated textual premise from {wit[0]['locator']}."},
            {"symbol": f"B{num}_Bridge", "tier": "COMMENTARIAL", "justification": "Hidden reference bridge premise passing all 4 gates (held out of T2_Spec)."},
            {"symbol": "BridgeCert", "tier": "MODEL_DESIGN", "justification": "Blocks vacuous False and, with ym_*_noncirc, strictly rules out H := Target."},
        ]
        tasks.append(make_common(
            tid, mod, "T2_MIN_BRIDGE", split, sub, logics, diff,
            tzh, ten, pzh, pen, None, wit, lit, prov,
            "YangmingLean.Bench.T2_Spec", "YangmingLean/Bench/T2_Spec.lean",
            mp, "YangmingLean/Bench/T2_MinBridge.lean",
            [d_need, d_nonc, d_cert], checker, "BRIDGE_4GATE",
            ["necessity", "non_circular_target_rejected", "sufficiency", "nontrivial", "secondary_corollary", "reject_overgen", "zero_sorry", "axiom_whitelist", "signature_match"],
        ))

    # Track 3 (18)
    for num, mod, split, sub, logics, diff, tzh, ten, pzh, pen, wit, lit in T3_SPECS:
        tid = f"YM-{mod}-T3-{num:04d}"
        mp = "YangmingLean.Bench.T3_CompetingReading"
        ns = "YangmingLean.Bench.T3"
        decl = f"{ns}.ym_{mod.lower()}_t3_{num:04d}"
        checker = (
            f"example : _root_.YangmingLean.ReadingSplitCert _root_.{ns}.R{num}_NonTriv "
            f"_root_.{ns}.R{num}_Disputed _root_.{ns}.R{num}_Consensus "
            f"_root_.{ns}.R{num}_ReadA _root_.{ns}.R{num}_ReadB := @_root_.{decl}"
        )
        prov = [
            {"symbol": f"R{num}_ReadA / R{num}_ReadB", "tier": "COMMENTARIAL", "justification": f"Competing historical/analytic readings of {wit[0]['locator']}."},
            {"symbol": f"R{num}_Consensus", "tier": "PRIMARY", "justification": "Shared textual core preventing dummy predicate encoding."},
            {"symbol": "ReadingSplitCert", "tier": "MODEL_DESIGN", "justification": "Neutral shared signature with 6 kernel-checked clauses."},
        ]
        tasks.append(make_common(
            tid, mod, "T3_COMPETING_READING", split, sub, logics, diff,
            tzh, ten, pzh, pen, None, wit, lit, prov,
            "YangmingLean.Bench.T3_Spec", "YangmingLean/Bench/T3_Spec.lean",
            mp, "YangmingLean/Bench/T3_CompetingReading.lean",
            [decl], checker, "READING_SPLIT_6",
            ["consistentA", "consistentB", "readA_entails_disputed", "readB_refutes_disputed", "agreeA", "agreeB", "zero_sorry", "axiom_whitelist", "signature_match"],
        ))

    # Track 4 (16)
    for num, mod, split, logics, diff, tzh, ten, pzh, pen, vec, wit, lit in T4_SPECS:
        tid = f"YM-{mod}-T4-{num:04d}"
        mp = "YangmingLean.Bench.T4_LogicalPluralism"
        ns = "YangmingLean.Bench.T4"
        decl = f"{ns}.ym_{mod.lower()}_t4_{num:04d}"
        order = ["classical", "k3", "lp", "fde4", "priest5"] if "classical" in vec else ["k", "d", "t", "b", "s4", "s5"]
        bool_list = ", ".join("true" if vec[k] == "VALID" else "false" for k in order)
        checker = (
            f"example : _root_.{ns}.Target_{num} := @_root_.{decl}\n"
            f"example : (@_root_.{decl}).tagVec = [{bool_list}] := rfl"
        )
        prov = [
            {"symbol": f"Target_{num}", "tier": "AUX_LOGICAL", "justification": f"Cross-logic flip schema ({len(vec)} object logics) contextualized by {wit[0]['locator']}."},
            {"symbol": "MultiValued/Modal", "tier": "SCHOLARLY_RECON", "justification": "Standard Kripke or Belnap–Dunn / Kleene / Priest truth tables."},
        ]
        tasks.append(make_common(
            tid, mod, "T4_LOGICAL_PLURALISM", split, "philosophical_logic", logics, diff,
            tzh, ten, pzh, pen, None, wit, lit, prov,
            "YangmingLean.Bench.T4_Spec", "YangmingLean/Bench/T4_Spec.lean",
            mp, "YangmingLean/Bench/T4_LogicalPluralism.lean",
            [decl], checker, vec,
            ["exact_flip_vector_rfl", "zero_sorry", "axiom_whitelist", "signature_match"],
        ))

    assert len(tasks) == 100, f"Expected 100 tasks, got {len(tasks)}"

    # Write main JSONL and split JSONLs
    data_dir = ROOT / "data"
    split_dir = data_dir / "splits"
    split_dir.mkdir(parents=True, exist_ok=True)
    main_path = data_dir / "ym_bench_100.jsonl"
    main_path.write_text("\n".join(json.dumps(t, ensure_ascii=False) for t in tasks) + "\n", encoding="utf-8")

    split_counts: dict[str, int] = {}
    for sp in ("public_dev", "public_test", "sealed_test"):
        sub_tasks = [t for t in tasks if t["split"] == sp]
        split_counts[sp] = len(sub_tasks)
        (split_dir / f"{sp}.jsonl").write_text(
            "\n".join(json.dumps(t, ensure_ascii=False) for t in sub_tasks) + "\n",
            encoding="utf-8",
        )
    assert split_counts == {"public_dev": 40, "public_test": 30, "sealed_test": 30}, split_counts

    # Verify T1 polarity balance inside EVERY split
    for sp in ("public_dev", "public_test", "sealed_test"):
        t1_sp = [t for t in tasks if t["split"] == sp and t["track"] == "T1_DUAL_VERDICT"]
        pos = sum(1 for t in t1_sp if t["grading"]["expected_label"] == "PROVABLE")
        neg = sum(1 for t in t1_sp if t["grading"]["expected_label"] == "REFUTABLE")
        assert pos == neg, f"Unbalanced T1 polarity in {sp}: {pos} vs {neg}"

    # Write candidate stubs + anonymized stubs
    write_stubs(tasks)

    # Write PROVENANCE.csv
    prov_path = ROOT / "PROVENANCE.csv"
    with prov_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["id", "module", "track", "split", "difficulty", "expected_label", "primary_locator", "primary_url", "lean_file", "spdx_license", "origin_type", "expert_review_status"])
        for t in tasks:
            lbl = t["grading"]["expected_label"]
            lbl_s = lbl if isinstance(lbl, str) else ",".join(f"{k}:{v[0]}" for k, v in lbl.items())
            pw = t["primary_witnesses"][0]
            w.writerow([
                t["id"], t["module"], t["track"], t["split"], t["difficulty_tier"], lbl_s,
                f"{pw['work']} {pw['locator']}", pw.get("edition_or_url", ""),
                t["lean_spec"]["reference_solution_file"], t["source_provenance"]["spdx_license"],
                t["source_provenance"]["origin_type"], t["expert_review"]["status"],
            ])

    # Write SHA-256 commitment manifest for sealed_test
    sealed_path = split_dir / "sealed_test.jsonl"
    sealed_bytes = sealed_path.read_bytes()
    sealed_tasks = [t for t in tasks if t["split"] == "sealed_test"]
    commit_payload = {
        "schema_version": "1.0.0",
        "release_date": RELEASE_DATE,
        "canary": CANARY,
        "sealed_split_file": "data/splits/sealed_test.jsonl",
        "sealed_task_count": len(sealed_tasks),
        "sealed_file_sha256": hashlib.sha256(sealed_bytes).hexdigest(),
        "full_manifest_sha256": hashlib.sha256(main_path.read_bytes()).hexdigest(),
        "per_task_sha256": {
            t["id"]: hashlib.sha256(json.dumps(t, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
            for t in sealed_tasks
        },
        "note": "Prior to public leaderboard release, distribute only public_dev.jsonl, public_test.jsonl, and this commitment file while holding back sealed_test.jsonl reference proofs.",
    }
    (ROOT / "audit" / "sealed_commitment.json").write_text(json.dumps(commit_payload, indent=2), encoding="utf-8")

    # Write MLCommons Croissant 1.0 JSON-LD (complete @context, dct:conformsTo, sha256, field sources)
    atlas_path = ROOT / "audit" / "atlas_4096.json"
    conc_path = ROOT / "sources" / "chuanxilu_concordance.json"
    def mk_field(fid: str, name: str, jp: str, desc: str) -> dict[str, Any]:
        return {
            "@type": "cr:Field",
            "@id": f"tasks/{fid}",
            "name": name,
            "description": desc,
            "dataType": "sc:Text",
            "source": {
                "fileObject": {"@id": "ym-bench-full"},
                "extract": {"jsonPath": jp},
            },
        }
    croissant = {
        "@context": {
            "@language": "en",
            "@vocab": "https://schema.org/",
            "sc": "https://schema.org/",
            "cr": "http://mlcommons.org/croissant/",
            "dct": "http://purl.org/dc/terms/",
            "citeAs": "cr:citeAs",
            "dataType": {"@id": "cr:dataType", "@type": "@vocab"},
            "extract": "cr:extract",
            "field": "cr:field",
            "fileObject": "cr:fileObject",
            "jsonPath": "cr:jsonPath",
            "recordSet": "cr:recordSet",
            "source": "cr:source",
            "conformsTo": "dct:conformsTo",
        },
        "@type": "sc:Dataset",
        "name": "YangmingLean (YM-Bench v1.0 / Yangming-100)",
        "description": "A zero-Mathlib Lean 4.36.0 unified formalization, exact 4,096-theory consistency atlas, and 100-task dual-polarity / bridge-discovery / competing-reading / logical-pluralism benchmark for Wang Yangming's Chuanxilu and Daxuewen.",
        "version": VERSION,
        "datePublished": RELEASE_DATE,
        "license": "https://www.apache.org/licenses/LICENSE-2.0",
        "citeAs": "YangmingLean Contributors (2026). Chuanxilu in Lean 4: A Unified Formalization, Exact Consistency Atlas, and Dual-Polarity Reasoning Benchmark for Wang Yangming's Philosophy (v1.0.0).",
        "inLanguage": ["lzh", "zh", "en"],
        "keywords": [
            "Lean 4", "theorem proving", "formal philosophy", "Wang Yangming",
            "Neo-Confucianism", "Chuanxilu", "dual polarity", "logical pluralism",
            "consistency atlas", "MUS", "MCS", "benchmark"
        ],
        "dct:conformsTo": "http://mlcommons.org/croissant/1.0",
        "distribution": [
            {
                "@type": "cr:FileObject",
                "@id": "ym-bench-full",
                "name": "ym_bench_100.jsonl",
                "contentUrl": "data/ym_bench_100.jsonl",
                "encodingFormat": "application/jsonlines",
                "sha256": hashlib.sha256(main_path.read_bytes()).hexdigest(),
                "contentSize": f"{main_path.stat().st_size} B",
            },
            {
                "@type": "cr:FileObject",
                "@id": "ym-atlas-4096",
                "name": "atlas_4096.json",
                "contentUrl": "audit/atlas_4096.json",
                "encodingFormat": "application/json",
                "sha256": hashlib.sha256(atlas_path.read_bytes()).hexdigest() if atlas_path.exists() else "",
                "contentSize": f"{atlas_path.stat().st_size} B" if atlas_path.exists() else "0 B",
            },
            {
                "@type": "cr:FileObject",
                "@id": "ym-concordance",
                "name": "chuanxilu_concordance.json",
                "contentUrl": "sources/chuanxilu_concordance.json",
                "encodingFormat": "application/json",
                "sha256": hashlib.sha256(conc_path.read_bytes()).hexdigest() if conc_path.exists() else "",
                "contentSize": f"{conc_path.stat().st_size} B" if conc_path.exists() else "0 B",
            },
        ],
        "recordSet": [
            {
                "@type": "cr:RecordSet",
                "@id": "tasks",
                "name": "tasks",
                "description": "100 kernel-verified tasks spanning Tracks T1–T4 and Modules M1–M8 (40 public_dev, 30 public_test, 30 sealed_test).",
                "field": [
                    mk_field("id", "id", "$.id", "Unique canonical task identifier (YM-M*-T*-****)."),
                    mk_field("module", "module", "$.module", "Philosophical module M1..M8."),
                    mk_field("track", "track", "$.track", "Benchmark track T1..T4."),
                    mk_field("split", "split", "$.split", "Pair-grouped split (public_dev, public_test, sealed_test)."),
                    mk_field("difficulty_tier", "difficulty_tier", "$.difficulty_tier", "foundational, intermediate, or research."),
                    mk_field("prompt_zh", "prompt_zh", "$.prompt_zh", "Modern Chinese task prompt."),
                    mk_field("prompt_en", "prompt_en", "$.prompt_en", "English task prompt."),
                    mk_field("spec_module_path", "lean_spec.spec_module_path", "$.lean_spec.spec_module_path", "Proof-free Lean 4 specification module."),
                    mk_field("expected_label", "grading.expected_label", "$.grading.expected_label", "Ground-truth polarity, certificate type, or multi-logic flip vector."),
                ],
            }
        ],
    }
    (ROOT / "croissant.json").write_text(json.dumps(croissant, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Summary printout
    print(f"Built {len(tasks)} tasks -> {main_path}")
    print(f"Splits: {split_counts} (all T1 splits strictly 50/50 balanced, minimal pairs co-located)")
    print("Wrote 100 candidate stubs + 100 anonymized stubs + PROVENANCE.csv + sealed_commitment.json + croissant.json")


if __name__ == "__main__":
    main()
