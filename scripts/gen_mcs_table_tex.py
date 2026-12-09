#!/usr/bin/env python3
"""Generate paper/mcs_table.tex (all 48 Maximal Consistent Subsets) directly from audit/atlas_4096.json."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
atlas = json.loads((ROOT / "audit" / "atlas_4096.json").read_text(encoding="utf-8"))

def tex_escape(s: str) -> str:
    return (s.replace("_", "\\_").replace("&", "\\&").replace("¬", "$\\neg$").replace("|", "$\\mid$"))

lines = [
    r"\begin{table}[htbp]",
    r"\centering",
    r"\scriptsize",
    r"\setlength{\tabcolsep}{2.9pt}",
    r"\caption{Complete enumeration of all 48 Maximal Consistent Subsets (MCSes) of the 12-switch \texttt{YMModel} space (40 of size $8/12$ and 8 of size $7/12$), kernel-verified by \texttt{countMCS\_eq} (\texttt{[]}\ axioms) and cross-checked by native Z3 4.15.4. Named historical/comparative profiles are shown in bold.}",
    r"\label{tab:all_mcs}",
    r"\begin{tabular}{@{}lrrll@{}}",
    r"\toprule",
    r"\textbf{ID} & \textbf{Size} & \textbf{Mask} & \textbf{Dropped Switches} & \textbf{Structural / Historical Classification} \\",
    r"\midrule",
]
for m in atlas["mcses"]:
    drops = ", ".join(m["dropped_short"])
    cls = tex_escape(m["classification"])
    if not m["classification"].startswith("Hybrid:"):
        cls = r"\textbf{" + cls + "}"
    lines.append(f"\\texttt{{{m['id']}}} & {m['size']}/12 & \\texttt{{{m['mask']}}} & \\texttt{{{drops}}} & {cls} \\\\")
lines += [
    r"\bottomrule",
    r"\end{tabular}",
    r"\end{table}",
]
out = ROOT / "paper" / "mcs_table.tex"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Wrote {out} ({len(atlas['mcses'])} rows)")
