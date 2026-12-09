# 多圈层传播与发布手册 (`YangmingLean` / `YM-Bench v1.0`)

> **铁律（学术与传播严格隔离）**：  
> - `paper/main.tex`（学术论文正文）保持**完全克制、严谨、条件化**的顶会学术语体；  
> - 本文件仅供开源发布后的公众科普、知乎/小红书/B站/即刻、X/Twitter、Hacker News 与学界交流使用；  
> - **绝对禁止的说法**：*"AI/Lean 证明了王阳明是对的/错的"*、*"朱熹被定理证明器打败了"*、*"AI 解决了 500 年哲学难题"*。  
> - **始终坚持的说法**：*"在零全局哲学公理、显式标注前提来源（`PRIMARY / COMMENTARIAL / SCHOLARLY_RECON`）的条件下，Lean 4.36.0 内核精确给出了 4,096 种公理组合的一致性地图、6 个极小矛盾核（MUS）、48 个极大自洽学派（MCS），以及 100 道经核验的推理基准题。"*

---

## 一、面向普通人 & 哲学爱好者（小红书 / 即刻 / 公众号 / B站）

### 6 张高颜值图文信息卡脚本（可直接搭配 `site/index.html` 截图 + `paper/figures/`）

1. **封面卡 — 钩子**  
   - **主标题**：我们把王阳明《传习录》写进了数学定理证明器 Lean 4  
   - **副标题**：穷举 **4,096** 种“心学公理组合”：1,989 个自洽，2,107 个矛盾，精确算出 **6 个不可调和的矛盾核** 和 **48 个极大自洽学派**。  
   - **配图**：`site/index.html` 交互式「阳明心学 4,096 理论罗盘」截图（宣纸+朱砂+青绿配色）。

2. **卡片 2 — 天泉证道 500 年公案（`MUS-1` & `MUS-2`）**  
   - **金句**：*“无善无恶心之体，有善有恶意之动……”*  
   - **核心发现**：
     - 如果把“心之体”和“意之动”压平（`A2`），四句教在 3 行 Lean 代码里直接导出矛盾（`MUS-1`）；
     - 更惊人的是一个**跨模块五元矛盾核（`MUS-2`）**：王畿（龙溪）的“四无”最多只能同时保留 **7/12** 条公理（是 8 个 7 维极大自洽点之一！），**只要再把“具体为善去恶功夫”（`A3`）接回去，立刻自相矛盾**——这在形式逻辑上精确重现了明末东林学派与刘宗周对激进“四无”的批判！
     - 而王阳明/钱德洪的“四有”分层读法恰好是 **8/12** 理论上限的极大自洽学派！

3. **卡片 3 — 为什么王阳明“格竹七日”会病倒？（`MUS-4` & `MUS-5`）**  
   - **核心发现**：`现成良知 (A7)` + `必须穷尽天下外物 (A8)` + `深山存在未看之花 (A9)` = **直接矛盾（`MUS-4`）**！  
   - 甚至不用假定 `A7`，只要承认 `闻见之知延迟 (A5)` + `知无二知 (A6)` + `强外在穷理 (A8)` + `未见之花 (A9)` 同样矛盾（`MUS-5`）。  
   - 结论很直观：**想保住“人人可得良知”又不变成“闭眼花就不存在”，就必须把“格物”从穷尽外物转向“正念头”（§318）！**

4. **卡片 4 — “你未看此花时”不是主观唯心主义（§275）**  
   - 很多人以为王阳明说“不看花花就不存在”（贝克莱式唯心论）。  
   - 我们在 Lean 4 里把 **`existsObj`（存在）**、**`knowable`（可知）**、**`manifest`（颜色一时明白起来）** 三者严格拆开，构造显式有限模型证明：**“显现依赖观看”完全兼容“深山花树客观自开自落”**！

5. **卡片 5 — “精金喻”（§99）：为什么普通人也能成圣？**  
   - 尧舜 10,000 镒、孔子 9,000 镒、大禹 7,500 镒、伯夷 4,500 镒。  
   - 用**无浮点/无取整误差的精确交叉相乘有理比代数**证明：**成色（纯净度 = 无杂质）与分两（才力大小）严格正交**；而且每一次“烈火锻炼（去私欲）”，成色严格上升，总重量反而因杂质烧除而下降！

6. **卡片 6 — 自己上手玩！**  
   - 引导打开交互式网页 `site/index.html`：*“点亮/关闭 12 个哲学开关，看看你自己的价值观更接近王阳明、王畿、朱熹、东林学派、苏格拉底，还是墨子——或者不小心点出了哪个经典悖论！”*

---

## 二、面向中国哲学 / 宋明理学学界（严肃学术沟通）

### 致同行的核心定位说明（3 点消除误解）
1. **方法论定位**：本项目**不是**用形式逻辑替代文献考据、工夫论体验或诠释学，而是延续 Benzmüller & Zalta（计算形而上学）与 Nakamura（2026，斯宾诺莎《伦理学》Lean 4 反模型）的**条件化推理审计（conditional inferential auditing）**路线，并显式引入多译法敏感性对照审计。
2. **零全局公理与五级来源标注**：代码中**没有任何一条全局哲学 `axiom`**。所有命题均为显式谓词，并按 `PRIMARY / COMMENTARIAL / SCHOLARLY_RECON / AUX_LOGICAL / MODEL_DESIGN` 五级标注；对《传习录》卷上/中/下及《大学问》的 17 处核心文本均给出 Wikisource/陈荣捷（Wing-tsit Chan 1963）编号对照。
3. **尊重诠释分歧**：当一段经典（如“格物”“亲民/新民”“四有/四无”“知行合一 vs 先知后行”“岩中花树”）存在多个有力读法时，我们通过 **Track 3（`ReadingSplitCert`）** 在同一中性签名上同时证成双方各自自洽、标定分叉命题、并保留共享共识内核。
4. **诚邀盲审合作**：100 道题目前标记为 `expert_review.status = pending`，我们已备好三轴盲审评分表（`outreach/EXPERT_REVIEW_RUBRIC.md`），欢迎宋明理学与分析中哲学者审阅打分并共同署名/致谢。

---

## 三、面向 AI / 定理证明 / 开源社区（English Launch Drafts）

### Hacker News (`Show HN`) Draft
- **Title**: `Show HN: YangmingLean – Compiling Wang Yangming's philosophy into Lean 4 (4,096-theory atlas + 100-task benchmark)`
- **Body**:
  > Math Lean 4 benchmarks (`miniF2F`, etc.) mostly test single-polarity theorem proving in classical logic. Real normative/philosophical reasoning requires deciding whether to **prove OR construct a countermodel**, discovering **non-trivial hidden bridge premises**, separating **competing readings** over a shared signature, and handling **validity flips across non-classical & modal logics**.
  >
  > We formalized Wang Yangming's 16th-century Neo-Confucian classic *Chuanxilu* (《传习录》) and *Daxuewen* in **zero-Mathlib Lean 4.36.0** (compiles in ~2s on CPU, verified by external `leanchecker`, zero `sorry`, zero custom axioms, 97/100 constructive without `Classical.choice`).
  >
  > Key technical highlights:
  > - **Constructive 4,096-theory classification** (`consistent_iff_musFree`, unbounded domains): exactly **1,989 SAT / 2,107 UNSAT**, **6 strictly minimal MUSes** (including a 5-way cross-module core reproducing the late-Ming Donglin critique of Wang Ji's radical *Siwu*), and **48 MCSes** (40 of size 8, 8 of size 7) — proved inside the Lean 4 kernel *without* `native_decide` and independently cross-checked by native Z3 4.15.4 across 5 carrier cardinalities (proving our `(3,2,2)` finite model is strictly minimal).
  > - **YM-Bench (`Yangming-100`)**: 100 kernel-verified tasks across 4 tracks (`T1` 48 paired dual-polarity 24+/24-, `T2` 18 4-gate bridge certs, `T3` 18 6-clause reading splits, `T4` 16 multi-logic flip vectors = 88 certified cells across `[Cl, K3, LP, FDE4, Priest5]` and `[K, D, T, B, S4, S5]`).
  > - **Hardened harness**: Physical proof-free `T*_Spec.lean` split, computational `Verdict`/`Flip5`/`Flip6 : Type` (blocking `Classical.em` trivialization!), isolated `.olean` grading with kernel `Expr.getUsedConstants` anti-leak, and 19/19 adversarial red-team exploit tests (including Lean 4.36's `._native.native_decide.` axioms, char-literal/guillemet/raw-string quote blinding, and `s!"..."`/`dbg_trace` interpolated-string attacks).
  > - **Important caveat**: We evaluate *conditional entailment* relative to explicit definitions — never claiming Lean proves any philosophy "true" or "false". External commercial LLM baselines and blind philosopher peer-review are clearly marked pending (we include exact stock-tactic and native Z3 4.15.4 baselines plus a ready-to-run API evaluation script).

### X / Twitter 6-Tweet Thread Draft
1. **1/6**: We compiled 500-year-old Neo-Confucian philosophy — Wang Yangming's *Chuanxilu* (《传习录》) — into zero-Mathlib **Lean 4.36.0**, mapping **all 4,096** combinations of 12 doctrinal switches with kernel-verified completeness. 🧵 (Attach `fig1_atlas.png` + disclaimer: conditional auditing, zero global axioms!)
2. **2/6**: Exact theorem (`consistent_iff_musFree`, `[]`/constructive axioms, NO `native_decide`): **1,989 SAT**, **2,107 UNSAT**, **6 strictly minimal conflicts (MUSes)**, **48 maximal consistent schools (MCSes)** — 40 of size 8/12, 8 of size 7/12, and *zero* consistent theories with ≥ 9 switches!
3. **3/6**: Our favorite historical surprise: `MUS-2` is a **5-way cross-module contradiction** (`M3×M5×M6`). Wang Ji's radical *Siwu* (四无) is strictly maximal at **7/12** — re-attaching concrete moral praxis (`A3`) triggers contradiction, reproducing the late-Ming Donglin critique in 6 lines of Lean! (Attach `fig2_mcs_schools.png`)
4. **4/6**: From the kernel we built **YM-Bench (`Yangming-100`)**: 100 zero-Mathlib tasks across 4 tracks: `T1` 48 paired dual-polarity (50% provable / 50% countermodel), `T2` 18 4-gate bridge discovery, `T3` 18 rival-reading splits, `T4` 16 multi-logic flip matrices (**88 certified cells** across Classical/K3/LP/FDE4/Priest5 & K/D/T/B/S4/S5). (Attach `fig3_bench_t4.png`)
5. **5/6**: Verified honestly on CPU right now: `lake build` + external `leanchecker` PASS; 19/19 red-team cheats blocked (including `Classical.em` on `Verdict : Type`, `._native.native_decide.`, and interpolated-string/guillemet lexer attacks); Lean stock tactics (`deep+grind`: 18/24 pos, 0/24 neg!) vs. native **Z3 4.15.4** (46/48 in 309.5 ms, 0% over-claim; 2 recursive `Nat`-induction tasks unsupported). (Attach `fig4_baselines_dynamics.png`)
6. **6/6**: Built an interactive 4,096-theory web switchboard (`site/index.html`) where you can toggle all 12 switches and compare your philosophical profile against Wang Yangming, Zhu Xi, Wang Ji, Donglin, Socrates, Berkeley, and Mozi. Apache-2.0 code + public-domain texts. External LLM API runs & blind philosopher reviews next!
