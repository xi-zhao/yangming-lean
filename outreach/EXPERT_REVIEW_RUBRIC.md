# Blind Domain-Expert Fidelity Validation Protocol & Rubric (`YM-Bench v1.0`)

> **Purpose**: Rigorous, humanities-credible quality control for the semantic faithfulness of `YangmingLean` (`YM-Bench v1.0` / `Yangming-100`).  
> **Target Panel**: ≥ 2 specialists in Song–Ming Neo-Confucianism / Chinese analytic philosophy + 1 specialist in formal / philosophical logic.  
> **Current Status**: Protocol finalized (`2026-12-08`); blind annotation round pending prior to camera-ready submission.

---

## 1. Non-Dogmatic Review Principle

Reviewers are **NOT** asked whether Wang Yangming, Zhu Xi, Wang Ji, or Liu Zongzhou was *ultimately right*. Rather, reviewers evaluate whether each Lean 4 formalization is a **faithful, non-distortive conditional encoding** of one explicitly named historical or analytic reading, given its declared `MODEL_DESIGN` assumptions and primary-text locator.

---

## 2. Three-Axis Scoring Rubric (1–5 Likert + Binary Gate)

For each assigned task (`YM-M*-T*-****`), reviewers receive:
1. Primary *Chuanxilu* / *Daxuewen* passage (`lzh`) + section locator;
2. Bilingual problem description (`prompt_zh`, `prompt_en`);
3. Plain-language gloss of the Lean 4 predicate signature + `premise_provenance` tags (`PRIMARY`, `COMMENTARIAL`, `SCHOLARLY_RECON`, `AUX_LOGICAL`, `MODEL_DESIGN`);
4. Formal statement (with ground-truth `T1` polarity initially **blinded** during Axis 1–2 inspection, then unblinded for Axis 3 if needed).

| Axis | Score 1 (Reject) | Score 3 (Revise) | Score 5 (Exemplary) |
|---|---|---|---|
| **A1. Textual Anchor Accuracy** | Cited *Chuanxilu* section does not discuss this concept or misquotes witness. | Relevant section, minor anachronism or missing companion passage. | Exact canonical passage & context; faithful citation with no anachronism. |
| **A2. Conditional Encoding Faithfulness** | Predicates fatally distort the named reading (strawman presented as standard). | Acceptable core idea, but a hidden `MODEL_DESIGN` tag is missing or over-strong. | Clean, transparent conditional capture of the named reading with all choices tagged. |
| **A3. Philosophical Non-Triviality** | Pure verbal tautology unrelated to any genuine doctrinal distinction. | Modest sanity check; useful mainly as a minimal-pair control. | Illuminates a real Song–Ming debate, tension, or contemporary analytic distinction. |

### Binary Fatal-Objection Gate
- `PASS`: No fatal philological/logical distortion.
- `FLAG_REVISE`: Minor revision to prose gloss, `premise_provenance` tier, or secondary citation.
- `FLAG_SPLIT_T3`: Equally plausible rival reading exists → **promote/convert to `T3_COMPETING_READING`** rather than discarding the tension!
- `FLAG_REJECT`: Unsalvageable anachronism or distortion → replace task.

---

## 3. Acceptance Thresholds & Inter-Annotator Agreement (IAA)

- **Overlap design**: At least **20% stratified overlap** (20 tasks spanning all 8 modules `M1–M8` and all 4 tracks `T1–T4`) double-annotated independently without reviewer discussion prior to initial scoring.
- **IAA metrics**: Report **Krippendorff's $\alpha$ (ordinal)** (target $\alpha \ge 0.70$) and quadratic-weighted Cohen's $\kappa$, plus exact adjudication log.
- **Item acceptance threshold**: Mean score **$\ge 4.0 / 5.0$** on all three axes (`A1, A2, A3`) AND **zero** unresolved `FLAG_REJECT` flags.

---

## 4. Machine-Readable Rating Template (CSV / JSONL)

```csv
task_id,reviewer_id,a1_textual_anchor,a2_encoding_faithfulness,a3_nontriviality,gate_flag,suggested_alternative_reading,comments
YM-M6-T1-0033,R1,5,5,5,PASS,"","Clean capture of Tianquan flat-reading contradiction (§315)."
YM-M6-T3-0079,R1,5,4,5,PASS,"","Accurate split of Qian Dehong (四有) vs Wang Ji (四无)."
```

### Priority 20-Item Stratified Overlap Sample (Double-Annotated)
Covers all 8 modules (`M1`–`M8`) and all 4 tracks (`T1`: 7, `T2`: 4, `T3`: 6, `T4`: 3 = 20):
- `T1` (7): `YM-M1-T1-0001`, `YM-M2-T1-0011`, `YM-M3-T1-0013`, `YM-M4-T1-0021`, `YM-M5-T1-0028`, `YM-M6-T1-0035`, `YM-M7-T1-0041`
- `T2` (4): `YM-M3-T2-0054`, `YM-M5-T2-0058`, `YM-M6-T2-0061`, `YM-M8-T2-0065`
- `T3` (6): `YM-M1-T3-0068`, `YM-M2-T3-0069`, `YM-M3-T3-0071`, `YM-M4-T3-0074`, `YM-M6-T3-0079`, `YM-M8-T3-0083`
- `T4` (3): `YM-M6-T4-0085`, `YM-M2-T4-0088`, `YM-M5-T4-0096`
