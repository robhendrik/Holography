# Internal Scientific and Editorial Review — post5
## "Why Isn't mc² = 4/3 E?"

Review date: 2026-12-01
Reviewer: Physics Ghostwriter (internal — not independent peer review)
Verdict: **READY FOR HUMAN REVIEW**

---

## Findings

| ID | Severity | Location | Problem and evidence | Minimal repair | Status |
|---|---|---|---|---|---|
| R01 | minor | §2 "Haven't We Seen This Before?" | F_b − F_t ≃ 2Ea/c² is an approximation valid to first order in ε. The article labels it correctly with ≃ and "weak-acceleration limit," but the numerical example uses ε = 0.2, where the exact value is 56.25 N and the first-order estimate would give 2 × 25 = 50 N. No contradiction in the text, but a reader might notice the discrepancy. | Add a brief inline note, e.g. "(exactly 56.25 N at ε = 0.2, confirming the formula is approximate)" — or leave as is; the exact numbers are shown in Figure 2 and are consistent. | No action required; noted for author awareness. |
| R02 | minor | §3 "What Does It Mean to Add Two Forces?" | "With N(h) = 0.8, that is 0.8 × 156.25 = 125 N" — the connection N(h) = 1 − ε = 0.8 is not restated here; a reader returning after the ε = 0.2 setup in §2 may need to reestablish this. | Optionally add "N(h) = 1 − ε = 0.8" to the sentence. | Optional. |
| R03 | minor | References | Ref [2] (von Laue 1911) is cited with "exact edition not independently verified." Von Laue's theorem is a well-established result; the specific edition cannot be confirmed from available sources. | Disclosure already in place. Consider adding a modern secondary citation (e.g., Tolman 1934, or a GR textbook) alongside von Laue. | Disclosed; author's choice. |
| R04 | minor | References | Refs [3]–[6] are not independently verified; this is disclosed in the references. The article text does not cite [3]–[6] in the body (only [1] and [2] are inline citations). These appear in the references for completeness per the brief. | Either remove unreferenced entries from body text or add brief inline citations where the sources are relevant. | Disclosed; author's choice. |
| R05 | optional | §1 "Before Einstein" | Biographical paragraph is detailed (Boltzmann, Onnes, Schrödinger, Haitinger Prize). Consistent with the brief's intent; sets historical stakes clearly. | None required. Flag only if word count needs reduction. |
| R06 | optional | §5 "Meet the Stress-Energy Tensor" | "We are still in flat spacetime. The covariant notation appears because we are using accelerating coordinates, not because space is curved." — excellent guardrail line; retain exactly. | Retain. |

---

## Claim Ledger

| ID | Claim | Type | Source | Status |
|---|---|---|---|---|
| C01 | Hasenöhrl (1904, corrected) obtained m = 4/3 E/c² | Established/historical | Boughn & Rothman 2011 (PDF inspected) | Verified |
| C02 | F_b = F_t / N(h)² for Born-rigid two-mirror cavity | Derived | *Light Is Heavy* (prev. article); derivable from radiation pressure ∝ 1/N² | Verified by independent derivation |
| C03 | F_b − F_t ≃ 2Ea/c² (weak field) | Derived (approximate) | First-order expansion of C02; exact is (1+N₁)/N₁ · Ea/c² | Verified numerically: (1.8/0.8)×25 = 56.25 N ✓ |
| C04 | N(h) F_b − F_t = Ea/c² (exact) | Derived (exact) | Computed: N₁·(u₀A/N₁²) − u₀A = u₀A(1−N₁)/N₁ = Ea/c² using E = u₀A(c²/a)(1−N₁)/N₁ | Verified analytically and numerically: 125−100=25 N ✓ |
| C05 | dτ_b = N(h) dτ_t (gravitational time dilation) | Established | Standard Rindler metric result | Verified |
| C06 | dp/dx = (a/c²N)(u+p) in Rindler coordinates | Derived | Rindler metric Christoffel symbols → ∇_μ T^{μx} = 0; equivalent to TOV in 1+1D | Verified against standard GR result |
| C07 | u(x) ∝ N(x)^{−2} | Derived | Integrating C06 with p=u | Verified: separable ODE, closed-form solution ✓ |
| C08 | N(x) Δ𝒯(x) = constant | Derived | Integrating linearised C06 with p=−Δ𝒯/A | Verified: same ODE form, closed-form integration ✓ |
| C09 | Δ𝒯(0) = N(h) F_b = 125 N | Derived | Applying C08 with boundary Δ𝒯(h) = F_b | Verified numerically ✓ |
| C10 | Net load = 25 N (both routes) | Derived | C04 and C09 give identical result | Verified ✓ |
| C11 | g_x ≃ v(u+p)/c² under small boost | Established | Standard Lorentz transformation of T^{0x} | Verified |
| C12 | P_rad = 2Ev/c² (1D); 4Ev/3c² (3D isotropic) | Derived | C11 with p=u and p=u/3 respectively | Verified |
| C13 | ∫T^{ki}dV = 0 for closed bounded stationary system (von Laue) | Established | von Laue 1911 [not independently verified — standard result] | Qualified |
| C14 | ∫p_line dV = −E for one-dimensional radiation cavity | Derived | C13 + ∫p_rad dV = E (using p=u) | Verified conditionally on C13 |
| C15 | P_total = Ev/c² for closed system | Derived | C12 + C14: 2Ev/c² − Ev/c² | Verified ✓ |

---

## Physics Correctness — Key Checks

**Dimensions**: All force expressions in Newtons; N(x) dimensionless; a/c²N has units m⁻¹; u+p has units J/m³. Dimensional balance confirmed throughout.

**Signs**: Radiation pressure positive (outward); tension negative (inward). Sign of von Laue cancellation correct (−E). The dp/dx equation has correct sign for increased pressure at lower potential. ✓

**Limiting cases**: 
- ε → 0: N(h) → 1, F_b → F_t, and Ea/c² → first-order expression. ✓
- N(h)F_b − F_t exact at all ε, not approximate. ✓

**1D vs 3D**: The article correctly states the 4/3 → 2 conversion is geometric (p = u/3 → p = u). ✓

**Flat-spacetime note**: Correctly stated in §5. The TOV-form ODE in Rindler coordinates is not GR. ✓

**von Laue's theorem scope**: The article applies it correctly to a "complete, spatially bounded, stationary isolated system." A partially-filled or dynamically filling cavity would not satisfy these conditions; Hasenöhrl's first experiment (filling case) did not constitute such a system, which is consistent with the article's focus on the already-filled, accelerating case. ✓

---

## Narrative and Voice

The invisible PIXAR arc is maintained: familiar setup (Light Is Heavy mirrors) → new question (what did Hasenöhrl get?) → three successive arguments converging on 25 N → resolution (closed system). No manufactured paradox. The historical framing in §1 earns its length by grounding the reader in why the factor matters.

Each section advances a physical argument. No sentences announcing what will be explained. The ending (§9 GR hook) is brief and appropriate given Gate A guidance.

---

## Figures — Status

| Figure | Script | Rendered | Inspected | Assessment |
|---|---|---|---|---|
| figure_01.png | figure_01.py | ✓ | ✓ | Two-panel: filling vs accelerating cavity. Correct. |
| figure_02.png | figure_02.py | ✓ | ✓ | Two independent mirrors, gauges, correct numerical labels. |
| figure_03.png | figure_03.py | ✓ | ✓ | Spacetime diagrams with two simultaneity foliations. Right panel: intersection dots appear only on bottom worldline for one surface — cosmetic only, physics conveyed. |
| figure_04.png | figure_04.py | ✓ | ✓ | Suspension experiment schematic. Correct. |
| figure_05.png | figure_05.py | ✓ | ✓ | Radiation vs tension profiles, normalized. Correct. |
| figure_06.png | figure_06.py | ✓ | ✓ | Two-panel accelerating frame / moving frame. Correct. |
| figure_07.png | figure_07.py | ✓ | ✓ | Table-as-figure, three rows. Correct. |

---

## Unresolved Items

1. **Feature image**: Deferred by author at Gate A. TBD fields remain in article metadata. Not a blocker for review; must be resolved before publication.
2. **References [3]–[6]**: Not independently verified (arXiv egress blocked). Disclosed in references. Not blockers; author decides whether to include.
3. **Medium importer**: Format compatibility not tested against the actual live importer. The contract records this as a known uncertainty. The article uses validator-confirmed syntax.
4. **Ref [1] arXiv URL**: arxiv.org is on the egress blocklist; the URL is cited per brief but was not fetched live. The PDF was read from the uploaded file; content was verified.

---

## Verdict

**READY FOR HUMAN REVIEW.** No blockers. No major findings. The physics is correct and consistent. The numerical example is self-consistent. The article can be presented at Gate B.
