# Manifest — "Why Isn't mc² = 4/3 E?"

Article: post5
Revision: 2026-12-01 — first reviewed draft
Gate A status: **Approved** (author approval received; feature image deferred)
Gate B status: **Presented for human review** — awaiting author approval
Publication authorization: **Not granted** — do not publish without explicit instruction

---

## Artifact Status

| Artifact | File | Status | Notes |
|---|---|---|---|
| Article draft | post5_draft.md | Drafted, internally reviewed | ~3340 words; 9 sections; 7 figures; 20 display equations; feature image TBD |
| Scientific review | post5_review.md | Completed (internal) | Verdict: READY FOR HUMAN REVIEW; no blockers |
| Figure 1 | figure_01.png / figure_01.py | Executed, inspected | Hasenöhrl's two thought experiments |
| Figure 2 | figure_02.png / figure_02.py | Executed, inspected | Two independent mirrors with gauges |
| Figure 3 | figure_03.png / figure_03.py | Executed, inspected | Spacetime diagrams, two simultaneity surfaces |
| Figure 4 | figure_04.png / figure_04.py | Executed, inspected | Suspension experiment schematic |
| Figure 5 | figure_05.png / figure_05.py | Executed, inspected | Radiation and tension profiles |
| Figure 6 | figure_06.png / figure_06.py | Executed, inspected | Accelerating frame / moving frame side by side |
| Figure 7 | figure_07.png / figure_07.py | Executed, inspected | Table-as-figure: three perspectives |
| Feature image | feature.png | **Deferred** | Author decision pending |
| Dependencies | — | Matplotlib 3.x, Python 3.x, NumPy | No scipy required |
| Medium importer test | — | **Not tested** | Format compatibility unverified against live importer |
| Preflight | — | Manual review only; preflight.py not run | |

---

## Unresolved Items for Author Decision

1. **Feature image**: The TBD placeholder is in the article header. What image, if any, should appear? A cavity schematic, an equation graphic, or another concept illustration?
2. **References [3]–[6]**: Listed in the references section as "not independently verified." Include as-is, or remove until verifiable?
3. **Von Laue ref [2]**: "Exact edition not independently verified." A modern secondary citation (e.g., Tolman 1934 *Relativity, Thermodynamics and Cosmology*, or a GR textbook) could supplement this.
4. **Word count**: Current draft is approximately 3,340 words. Within 1,400–2,000-word default range? Author may wish to trim, particularly in §1 biographical section or §8.

---

## Dependencies

Python figure scripts require: `matplotlib`, `numpy`. No other packages needed. All scripts saved alongside figures in the project folder.
