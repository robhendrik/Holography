# Light That Warps Spacetime

*Confined light curves spacetime. A careful balance between radiation and the stresses in its container resolves a nearly century-old paradox.*

## Editorial direction

Build on the earlier posts about the inertia and weight of light. Move from passive gravitational mass to active gravitational mass. Use the optical cavity as the recurring physical object. Keep the mathematics accessible, with the spherical-shell calculation as the quantitative payoff.

## Pixar story arc

- Once upon a time: mass was a measure of inertia and gravitational interaction.
- Every day: we treated energy divided by c² as the mass of a box of light.
- Until one day: Einstein's equations revealed that pressure and stress also source gravity.
- Because of that: converting matter into radiation appears to double its gravitational contribution.
- Because of that: we must examine the container, not just its contents.
- Until finally: wall tension cancels the extra integrated pressure contribution.
- Ever since then: we understand that the gravitational mass belongs to the complete system — and can ask whether light could confine itself.

## 1. The third face of mass

- Recap the earlier posts: confined light resists acceleration and has weight.
- Distinguish inertial mass (response to force), passive gravitational mass (response to gravity), and active gravitational mass (source of gravity).
- Historical nuance: Newtonian gravity already contains all three roles; Einstein elevated inertial/passive equivalence into the equivalence principle.
- New question: does a box of light generate the same distant gravitational field as an equal-energy box of matter?

![Three roles of mass](figures/01_three_masses.png)

## 2. More than energy curves spacetime

- Newton: ∇²Φ = 4πGρ.
- Einstein: Gμν = (8πG/c⁴) Tμν.
- Introduce the stress-energy tensor in a local orthonormal frame: energy density, energy flux/momentum density, normal stresses and shear stresses.
- Explain pressure as momentum transfer, familiar from photons reflecting off a mirror.
- For a static weak-field source, the leading active mass density is (ε + pₓ + pᵧ + p_z)/c². For isotropic pressure it becomes (ε + 3p)/c².
- This is not a universal local mass density formula for arbitrary dynamical or strongly gravitating spacetimes.

![Stress-energy tensor](figures/02_tensor.png)

## 3. Tolman's paradox: turn matter into light

- Imagine a closed spherical reflecting container, initially containing nearly pressureless matter (idealized particles and antiparticles).
- Convert their rest energy into trapped radiation; compare equilibrated states at equal total energy.
- Radiation has p = ε/3, so its integrated contribution to the weak-field active mass is (E + 3pV)/c² = 2E/c², versus approximately E/c² for pressureless matter.
- Apparent paradox: can an internal conversion increase the gravitational pull on a distant observer without increasing total energy?
- Clarify that the factor of two refers to the radiation alone, not the complete box.

![Matter becomes radiation](figures/03_tolman.png)

## 4. Misner and Putnam: the missing half of the story

- Introduce their 1959 paper *Active Gravitational Mass*, which explicitly resolves the matter-to-radiation version of Tolman's paradox in the weak-self-gravity limit.
- The radiation pushes outward; the wall must support tangential tension.
- Idealize the container as a thin spherical shell of radius R. Force balance across a hemisphere gives pπR² = 2πRτ, hence τ = pR/2 (τ is force per unit length).
- Two tangential tensile stresses contribute −2τA to the spatially integrated stress trace.
- Since A = 4πR² and V = 4πR³/3, −2τA = −3pV = −E for radiation.
- Radiation contribution: +2E/c². Wall stress contribution: −E/c². Combined contribution: E/c², plus the wall's own energy divided by c².
- More generally, the integrated spatial stress of a stationary, isolated, conserved system vanishes in flat spacetime (Laue condition); this explains why the cancellation is not a coincidence.
- Wall energy is not assumed to be zero. If it changes during conversion, include that change in the conserved total energy. Ignore gravitational binding corrections at this order.

![Pressure and wall tension](figures/04_shell.png)

![Active mass accounting](figures/05_balance.png)

- Important distinction: the pressure really does gravitate. Cancellation of the integrated contribution does not imply identical interior curvature. For spherical configurations with the same total gravitational mass, the vacuum exterior is Schwarzschild (Birkhoff's theorem).

## 5. Could light do without a container?

- Ask whether circulating light could form a self-contained object.
- Ordinary source-free Maxwell theory in flat spacetime does not provide a stationary, finite-energy localized radiation configuration of this kind. Simply drawing circular photon trajectories does not supply a confinement mechanism.
- Distinguish electromagnetic self-confinement through hypothetical nonlinear electrodynamics from gravitational self-confinement in Einstein–Maxwell theory.
- Wheeler's geons (1955) are a historical example of gravitationally confined field energy; do not present them as established permanently stable particles.
- Any candidate must account for the entire stress-energy tensor, confinement, stability and total inertial/passive/active mass. Avoid implying that a particular extension of Maxwell's equations is necessary for gravitational confinement.
- Treat nonlinear electromagnetic solitons as a research direction, not a demonstrated solution; additional literature needed before making specific claims.

## 6. Closing: what happens when we add more light?

- Return to the three roles of mass: the complete box has inertia, weight and an exterior gravitational field.
- The lesson is not that pressure fails to gravitate, but that one cannot ignore the stresses required to confine it.
- Bridge to the next post: what happens if we keep adding radiation until its own gravity is no longer negligible? This opens the route toward gravitational collapse and ultimately holography.

## Scientific grounding

1. R. C. Tolman, *Relativity, Thermodynamics and Cosmology* (1934), pp. 235, 272 (historical context; check original wording before quoting).
2. C. W. Misner and P. Putnam, “Active Gravitational Mass,” Physical Review 116, 1045 (1959). https://doi.org/10.1103/PhysRev.116.1045 — primary source for the paradox and its resolution.
3. J. A. Wheeler, “Geons,” Physical Review 97, 511 (1955). https://doi.org/10.1103/PhysRev.97.511 — historical gravitational confinement direction.
4. David Tong, *General Relativity*, chapters 4–6, https://www.damtp.cam.ac.uk/user/tong/gr.html — Einstein equations, linearized gravity and spherical vacuum solutions.

## Figure production notes

Draft PNGs are supplied in `figures/`. They use a dark background, high-contrast monochrome labels, line styles and patterns. No distinction relies on hue. The tensor uses labels and grouping; the shell diagram uses solid radial pressure arrows and dashed tangential tension arrows. The balance diagram shows contributions rather than physical negative-energy material. These are outline illustrations, not final publication artwork.
