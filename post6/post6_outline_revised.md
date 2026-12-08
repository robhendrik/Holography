# Light That Warps Spacetime

*Confined light curves spacetime. A careful balance between radiation and the stresses in its container resolves a nearly century-old paradox.*

Status: outline revision 2 (internal). Reviewed against the sources listed at the end. Not yet approved at Gate A. Unverified items are marked [unverified].

## Editorial direction

Build on the earlier posts about the inertia and weight of light. Move from passive gravitational mass to active gravitational mass. Use the optical cavity as the recurring physical object. Keep the mathematics accessible, with the spherical-shell calculation as the quantitative payoff.

## Pixar story arc

- Once upon a time: mass was a measure of inertia and gravitational interaction.
- Every day: we treated energy divided by c² as the mass of a box of light.
- Until one day: Einstein's equations revealed that pressure and stress also source gravity.
- Because of that: converting matter into radiation appears to double its gravitational contribution.
- Because of that: we must examine the container, not just its contents.
- Until finally: wall tension cancels the extra integrated pressure contribution.
- Ever since then: we understand that the gravitational mass belongs to the complete system, and can ask whether light could confine itself.

## 1. The third face of mass

- Recap the earlier posts: confined light resists acceleration and has weight.
- Distinguish inertial mass (response to force), passive gravitational mass (response to gravity), and active gravitational mass (source of gravity).
- Historical nuance: Newton's equation ∇²Φ = 4πGρ uses one density for both the response to gravity and the source of gravity, so the distinction is not visible in Newtonian theory. It becomes explicit in relativity, where pressure and stress also contribute to the source. Einstein's equivalence principle concerns inertial and passive mass; it says nothing about active mass.
- New question: does a box of light generate the same distant gravitational field as an equal-energy box of matter?

![Three roles of mass](01_three_masses.png)

## 2. More than energy curves spacetime

- Newton: ∇²Φ = 4πGρ.
- Einstein: Gμν = (8πG/c⁴) Tμν.
- Introduce the stress-energy tensor in a local orthonormal frame: energy density, energy flux/momentum density, normal stresses and shear stresses.
- Explain pressure as momentum transfer, familiar from photons reflecting off a mirror.
- For a static weak-field source, the leading active mass density is (ε + pₓ + pᵧ + p_z)/c². For isotropic pressure it becomes (ε + 3p)/c². Primary source: Tolman, Ehrenfest & Podolsky (1931), eq. (46), m = ∫(ρ₀₀ + 3p₀)e^{ν/2}dV₀ (verified against the page image). Secondary: Tong, GR notes §4.6.2, Eq. (4.67), gives the (ρ + 3P) combination in the cosmological acceleration equation; Tong §5.1.2 derives only the dust (pressureless) Newtonian limit. The pressure term should therefore be derived or cited from §4.6.2 together with Misner & Putnam, not from §5.1.2.
- This is not a universal local mass density formula for arbitrary dynamical or strongly gravitating spacetimes.

![Stress-energy tensor](02_tensor.png)

## 3. Tolman's argument: turn matter into light

- Imagine a closed spherical reflecting container, initially containing nearly pressureless matter (idealized particles and antiparticles).
- Convert their rest energy into trapped radiation; compare equilibrated states at equal total energy.
- Radiation has p = ε/3, so its integrated contribution to the weak-field active mass is (E + 3pV)/c² = 2E/c², versus approximately E/c² for pressureless matter.
- Apparent doubling: can an internal conversion increase the gravitational pull on a distant observer without increasing total energy? Tolman (1934, p. 272) states that disordered radiation contributes roughly twice as much to the gravitational field as the same energy in matter; Misner & Putnam quote this and cite p. 235, Eq. (92.3), for the energy–pressure relation. [Original wording of Tolman 1934 unverified.]
- Historical context: Tolman, Ehrenfest & Podolsky (1931), pp. 602–604, found that a test particle beside a steady pencil of light is accelerated toward it by twice the Newtonian amount. This pencil result concerns light's gravitational action on a particle. It is a different statement from the enclosed-box doubling above, and the text must keep them apart. p. 615 states that radiation in a sphere has a greater effect on the field than matter of the same density (3p₀ = ρ₀₀).
- Clarify that the factor of two refers to the radiation alone, not the complete box.

![Matter becomes radiation](03_tolman.png)

## 4. Misner and Putnam: the missing half of the story

- Misner & Putnam (1959) analyse exactly this apparent paradox, in the weak-self-gravity limit where internal gravitational fields are unimportant. Their conclusion: tensions in the container walls compensate the increase, so the net gravitational pull does not change. Their active mass is the energy of walls and other material plus the energy of radiation, divided by c², without the added factor of two.
- The mechanism is Misner & Putnam's Section III. For a quasi-static system the time-averaged integral of the spatial stress vanishes, because the pressure inside balances the tension in the walls. This is a Laue-type identity; the name "Laue condition" is not in the sources used here.
- Illustration (our calculation, not from Misner & Putnam): idealize the container as a thin spherical shell of radius R. Force balance across a hemisphere gives pπR² = 2πRτ, hence τ = pR/2 (τ is force per unit length).
- Two tangential tensile stresses contribute −2τA to the spatially integrated stress trace, with A = 4πR². Since V = 4πR³/3, −2τA = −3pV = −E for radiation.
- Radiation contribution: +2E/c². Wall stress contribution: −E/c². Combined contribution: E/c², plus the wall's own energy divided by c².
- The wall's energy is not assumed to be zero. If it changes during conversion, include that change in the conserved total energy. Ignore gravitational binding corrections at this order.

![Pressure and wall tension](04_shell.png)

![Active mass accounting](05_balance.png)

- Important distinction: the pressure really does gravitate. Cancellation of the integrated contribution does not imply identical interior curvature. Birkhoff's theorem (Tong §6.1.1): the exterior of any spherically symmetric, asymptotically flat vacuum region is Schwarzschild, with mass parameter fixed by the total mass. At equal total energy, the exteriors of the radiation box and the matter box are therefore identical.

## 5. Could light do without a container?

- Ask whether circulating light could form a self-contained object.
- Ordinary source-free Maxwell theory in flat spacetime does not provide a stationary, finite-energy localized radiation configuration of this kind. Simply drawing circular photon trajectories does not supply a confinement mechanism.
- Distinguish electromagnetic self-confinement through proposed nonlinear electrodynamics (for example Born–Infeld theory) from gravitational self-confinement in Einstein–Maxwell theory. Describe the nonlinear theories as proposed, not established.
- Wheeler (1955) coined "geon" for electromagnetic waves held together by their gravitational attraction. Brill & Hartle (1964) treated gravitational geons; Perry & Cooperstock (1999) questioned the stability of geons. Present geons as historical candidates whose stability is disputed, not as established particles. [Wheeler, Brill & Hartle, Perry & Cooperstock: taken from the reference list of Guiot et al. (2020), JHEP 11 (2020) 159; the original papers have not been inspected.]
- Any candidate must account for the entire stress-energy tensor, confinement, stability and total inertial/passive/active mass. Avoid implying that a particular extension of Maxwell's equations is necessary for gravitational confinement.
- Treat nonlinear electromagnetic solitons as a research direction, not a demonstrated solution.

## 6. Closing: what happens when we add more light?

- Return to the three roles of mass: the complete box has inertia, weight and an exterior gravitational field.
- The lesson is not that pressure fails to gravitate, but that one cannot ignore the stresses required to confine it.
- Bridge to the next post: what happens if we keep adding radiation until its own gravity is no longer negligible? This opens the route toward gravitational collapse. Whether later steps lead further is for the next post to decide.

## Figure production notes (to fix before Gate A)

- File paths: the PNGs are in the post6 folder. Either move them into a figures/ subfolder or update the paths in the draft.
- Figure 2 (tensor): use one subscript style throughout (pₓ, pᵧ, p_z currently mix styles; the pᵧ glyph renders oddly). Keep hatching from obscuring the matrix labels. State the convention once: the caption says "c = 1 for flux notation", but the text keeps c explicit.
- Figure 3 (Tolman): retitle "Tolman's argument" or "Apparent doubling" to match the revised text.
- Figure 4 (shell): make the dashed-versus-solid convention for tangential tension visible. Currently the tension arrows at the rim look solid and are cramped. Define τ on the figure.
- Figure 5 (balance): either add the wall's own energy as a term, or label the combined bar "stress contributions only" so it is not read as the full answer.
- The figures are outline illustrations, not final publication artwork. Colour is not used to carry meaning.

## Scientific grounding (status as of revision 3)

1. R. C. Tolman, *Relativity, Thermodynamics and Cosmology* (1934), pp. 235 (Eq. 92.3) and 272. Page references confirmed through Misner & Putnam's citations. Original wording [unverified].
2. C. W. Misner and P. Putnam, "Active Gravitational Mass," *Phys. Rev.* 116, 1045 (1959), https://doi.org/10.1103/PhysRev.116.1045. Full text reviewed: Sections II, III, IV, V. Supports Section 4. The thin-shell calculation is not in this paper. [DOI not independently resolved; citation taken from the PDF.]
3. R. C. Tolman, P. Ehrenfest and B. Podolsky, "On the Gravitational Field Produced by Light," *Phys. Rev.* 37, 602 (1931). Full text read from the uploaded scan (OCR) and eq. (46) checked against the page image. Pencil result pp. 602–604; enclosed-radiation statement p. 615.
4. D. Tong, *General Relativity* lecture notes: §4.5 (matter coupling), §4.6.2 Eq. (4.67) (the (ρ + 3P) combination), §5.1.2 (Newtonian limit, dust), §6.1.1 (Birkhoff's theorem). Reviewed from the uploaded chapters.
5. J. A. Wheeler, "Geons," *Phys. Rev.* 97, 511 (1955). Cited via Guiot et al. (2020) [original not inspected].
6. D. R. Brill and J. B. Hartle, *Phys. Rev.* 135, B271 (1964); P. R. Anderson and D. R. Brill, *Phys. Rev. D* 56, 4824 (1997); G. P. Perry and F. I. Cooperstock, *Class. Quant. Grav.* 16, 1889 (1999). Cited via Guiot et al. (2020) [original papers not inspected].

## Changes from revision 1

- Section 4: shell calculation credited to the author's illustration; cancellation attributed to Misner & Putnam Section III; Laue name qualified; McDonald dispute added.
- Section 3: "apparent paradox" language made consistent; Tolman 1931 added as abstract-only context.
- Section 1: Newtonian "all three roles" claim rephrased.
- Section 2: (ε + 3p) sourced to Tong §4.6.2 rather than §5.1.2.
- Section 5: Born–Infeld named as proposed; geon status qualified with the Brill–Hartle and Perry–Cooperstock references.
- Section 6: holography bridge removed.
- Birkhoff wording corrected to refer to the total mass parameter.
- Figure production notes updated.

## Revision 3 changes (Gate A approved, 2026-12-08)

- Section 4: McDonald dispute removed. The article focuses on the box.
- Grounding: McDonald (2018) removed.
- Section 2: eq. (46) of the 1931 paper is the primary source for (ε + 3p); Tong §4.6.2 is secondary.
- Section 3: pencil factor-of-two (pp. 602–604) separated from enclosed-box doubling; p. 615 cited for radiation.
- Central question as agreed at Gate A: does a confined box of light gravitate like its energy alone suggests, or does radiation pressure double its pull?
