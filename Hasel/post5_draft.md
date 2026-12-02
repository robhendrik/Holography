<!--
ARTICLE — MEDIUM PUBLISHING METADATA (not article prose)
Status: DRAFT / not yet reviewed
Revision: 2026-12-01 — first draft

Medium title: Why Isn't mc² = 4/3 E?
Medium subtitle: Revisiting Hasenöhrl's century-old puzzle about the inertia of light
Medium topics (choose up to five):
  - Physics
  - Special Relativity
  - History of Science
  - Science
SEO title: Why Isn't mc² = 4/3 E? Hasenöhrl, Stress, and the Inertia of Light
SEO description: In 1904 Fritz Hasenöhrl calculated the inertia of radiation in a cavity and got m = 4/3 E/c². Why not E/c²? The answer involves the stress-energy tensor and how tension propagates in a relativistic system.
Suggested preview title: Why Isn't mc² = 4/3 E?
Suggested preview subtitle: What Hasenöhrl's near-miss tells us about the stress-energy tensor
Publication: Science Spectrum (select at publishing time, if approved)
Canonical URL:
Featured image: feature.png
Featured-image caption: [TBD — feature image not yet decided]
Featured-image alt text: [TBD]
Featured-image source: [TBD]
Suggested excerpt: In 1904, one year before Einstein, Fritz Hasenöhrl calculated the inertia of radiation and got the wrong factor. The puzzle is not why he was wrong — it is what the right factor reveals about the physics of extended systems under acceleration.
-->

# Why Isn't *mc*² = ⁴⁄₃*E*?
### Revisiting Hasenöhrl's century-old puzzle about the inertia of light

![Feature image](cavity_feature.png)
>Caption: Light pushes the mirrors apart, while mechanical tension holds them together. Both contribute to the relativistic inertia of the cavity.
> Alt text: A 3D rendering of an optical cavity with blue electromagnetic waves confined between two circular mirrors, connected by glowing orange rods illustrating mechanical tension.
> Source: Illustration by the author, generated using Python and PyVista.

## Before Einstein

Einstein published the paper "Does the Inertia of a Body Depend Upon Its Energy-Content?", containing his most famous equation *E=mc2*, in 1905. According to this principle a cavity filled with light would have higher intertia than an empty cavity. But this idea was not discovered in 1905. Someone had already attempted to calculate it, one year earlier, and arrived at a different answer.

Fritz Hasenöhrl was an Austrian physicist who, in 1904, published a series of papers on the inertia of blackbody radiation in a reflecting cavity [1]. He had studied under Ludwig Boltzmann in Vienna, spent a year with Kamerlingh Onnes in Leiden, and returned to Vienna as one of the most admired physics lecturers of his generation. Schrödinger, attending his lectures as a student, later described him as the strongest intellectual influence of his early career. When Boltzmann died in 1906, Hasenöhrl succeeded him as professor of physics in Vienna.

His papers on radiation inertia won him the Haitinger Prize of the Austrian Academy of Sciences. They also produced a result that looked almost, but not quite, like the one Einstein would publish a year later. After correcting an algebraic error in his second paper, Hasenöhrl's mass-energy relation was:

$$
m = \frac{4}{3}\frac{E}{c^2}
$$

Hasenöhrl was killed fighting in first World War in 1915. 
His work has had a curious afterlife. After his death, it was appropriated by Philipp Lenard in his campaign against Einstein. Even today, early investigations of electromagnetic inertia are sometimes invoked to challenge Einstein's originality or the validity of relativity itself.

That is not our purpose here. Quite the opposite: by understanding why Hasenöhrl obtained a different answer, we can appreciate more deeply what *Einstein*'s relativity teaches us about energy, momentum and mechanical stress.

Hasenöhrl considered two thought experiments (Figure 1). In the first, he fills a moving cavity with radiation and calculates the work needed to maintain its velocity against the radiation pressure. In the second, he considers an already-filled cavity undergoing slow acceleration. Both calculations indicate a relation between energy and mass, but give a factor ⁴⁄₃ where it should be 1.

![Figure 1](figure_01.png)
> Caption: **Figure 1.** Hasenöhrl's two thought experiments. Left: a moving cavity is filled with radiation from the end caps; Doppler shifts mean the external forces needed to maintain constant velocity differ at the two ends. Right: an already-filled cavity undergoes slow acceleration; the radiation pushes differently on each mirror. In both cases the forces *F*₊ and *F*₋ are independent and act on separate end caps.
> Alt text: Two schematic diagrams side by side. Left: a rectangular cavity with two end caps labelled A and B; horizontal arrows labelled F+ and F- act outward on the end caps; wavy arrows representing photons cross between the caps. Right: an identical cavity with an acceleration arrow; orange force arrows on each mirror indicate radiation pressure, labelled F_top and F_bottom.
> Source: Image by author.

## How to get the wrong answer?

Let's do a simpler thought experiment. We do not look at thermal radiation, but at photons bouncing back and forth between two mirrors. The trajectories of the mirrors are maintained by independent actuators in constant proper acceleration. Each mirror has its own force gauge and its own clock. We ignore the forces needed to accelerate the empty mirrors themselves, so both gauges read only the radiation-induced forces.

Because at the bottom the photon is blue-shifted, and because the clock at the bottom mirror runs slower this mirror experiences a larger momentum kick per reflection and more reflections per local second. With *ε* = *ah*/c² we find:

$$
F_b = \frac{F_t}{(1-\varepsilon)^2}
$$

Both gauges are correct. Neither observer is wrong. For *ε* = 0.2, the top gauge reads 100 N and the bottom reads 156.25 N (Figure 2).

Their difference, in the weak-acceleration limit, is:

$$
F_b - F_t \simeq 2\frac{Ea}{c^2}
$$

Using *F* = *ma* we find

$$
E = 2 \cdot mc^2
$$

The factor of 2 is the one-dimensional version of Hasenöhrl's 4/3 (belonging to three dimensions). The conversion is geometrical: Light can bounce in three dimensions, and only the dimension in the direction of the acceleration obtains the factor 2. The total effect is 4/3.

> **The question is why this *2* of *4/3* is not unity, as we know it should be from Einstein**

![Figure 2](figure_02.png)
> Caption: **Figure 2.** Two independently actuated mirrors with local gauges and clocks. With *ε* = 0.2, the top gauge reads 100 N and the bottom reads 156.25 N. Both readings are correct in their respective local frames.
> Alt text: Diagram of two horizontal mirror plates separated by distance h inside a cavity with a rightward acceleration arrow. Each mirror has an independent actuator, a force gauge dial, and a clock. Blue sinusoidal arrows represent radiation bouncing between the mirrors. The top gauge is labelled 100 N and the bottom gauge 156.25 N.
> Source: Image by author.

## What Does It Mean to Add Two Forces?

Suppose the bottom observer transmits his gauge reading to the top observer. The number 156.25 N arrives unchanged — transmitting information does not change the measurement.

But the top observer can ask a different question: how much momentum is being transferred to the bottom mirror per second of *my* clock?
*N*(*x*) = 1 − *ax*/c²
The two clocks are related by

$$
d\tau_b = N(h)\,d\tau_t
$$

where we define N*(*x*) = 1 − *ax*/c².

A second at the bottom is shorter than a second at the top. The momentum-transfer rate at the bottom, referred to the top clock, is:

$$
F_b^{(t)} = N(h)\,F_b
$$

With *N*(*h*) = 0.8, that is 0.8 × 156.25 = 125 N. The net force, with both measurements referred to the top clock, is:

$$
F_{\mathrm{net}}^{(t)} = N(h)F_b - F_t = \frac{Ea}{c^2}
$$

Einstein's result, with no mechanical connection between the mirrors and no modification to the physics at either mirror.

The difference between 56.25 N and 25 N is not a correction to the measurement — it is a change of question. The force difference *F*ᵦ − *F*ₜ = 56.25 N is the rate of momentum transfer across two parallel inertial simultaneity surfaces: a moment in the lab frame sampled at both mirror positions at once. The value 25 N uses the comoving simultaneity surfaces that the accelerating observer actually inhabits. These surfaces are not parallel to inertial ones — the proper time elapsed between successive surfaces differs at each mirror height (Figure 3).

Hasenöhrl's force calculation had physical meaning. The problem was not the calculation but interpreting its result as an invariant mass.

![Figure 3](figure_03.png)
> Caption: **Figure 3.** Two definitions of simultaneity along the same pair of mirror worldlines. Left: parallel inertial simultaneity surfaces (horizontal dashed lines) sample both worldlines at the same coordinate time, giving different elapsed proper times at each mirror between successive surfaces. Right: comoving Born-rigid simultaneity surfaces (tilted dashed lines) sample equal proper-time intervals at each mirror. The same physical force difference takes different numerical values depending on which foliation is used.
> Alt text: Two spacetime diagrams side by side. Each shows two curved hyperbolic worldlines representing the top and bottom mirrors accelerating to the right. Left diagram: horizontal dashed lines (inertial simultaneity) cut both worldlines; unequal proper-time intervals are marked on each worldline between successive horizontal lines. Right diagram: tilted dashed lines (comoving simultaneity surfaces) cut both worldlines; equal proper-time intervals are marked.
> Source: Image by author.

## Let the Connecting Structure Do the Calculation

There is a second route to the same result that requires no argument about clocks.

Instead of independently supporting the bottom mirror, suspend it from the top fixture by a mechanical line. The top observer now has two gauges at the same location, using the same clock: one reading the radiation force on the top mirror directly, the other reading the tension in the suspension line supporting the bottom mirror. No clock translation is needed.

The question is what the tension gauge will actually read.

In Newtonian mechanics, a massless line transmits tension unchanged along its length. If that were also true in a relativistic accelerating frame, the tension gauge would read *F*ᵦ = 156.25 N, and subtracting *F*ₜ = 100 N would give Hasenöhrl's 56.25 N rather than Einstein's 25 N.

Does relativistic tension behave differently?

![Figure 4](figure_04.png)
> Caption: **Figure 4.** The suspension experiment. The bottom mirror is no longer independently actuated; it hangs from the top fixture by a mechanical line. Two gauges at the top — one measuring the radiation force on the top mirror directly, one measuring tension in the line — use the same clock. The radiation forces on both mirrors (orange arrows) are unchanged. A small isolated segment of the line is highlighted.
> Alt text: Diagram of an accelerating cavity. At the top, a fixture holds two force gauges. A vertical line labelled suspension connects the fixture to the bottom mirror. Blue sinusoidal arrows show radiation bouncing between the mirrors. Orange arrows on each mirror indicate radiation pressure. A small section of the suspension line is enclosed in a bracket.
> Source: Image by author.

## Meet the Stress-Energy Tensor

To answer this question we need a description that places radiation and mechanical matter on equal footing.

The relevant quantities are captured in the stress-energy tensor. For the longitudinal components in a local comoving orthonormal frame, it takes the form

$$
T^{\hat{\mu}\hat{\nu}} = \begin{pmatrix} u & 0 \\ 0 & p \end{pmatrix}
$$

The (0,0) entry is the energy density *u*. The (1,1) entry is the longitudinal stress *p*: positive for outward pressure, negative for inward tension.

For stationary one-dimensional radiation bouncing between the mirrors, the energy flux vanishes in the cavity rest frame, and the radiation pressure equals the energy density:

$$
T_{\mathrm{light}} = \begin{pmatrix} u & 0 \\ 0 & u \end{pmatrix}
$$

For the suspension line under tension *T* across cross-sectional area *A*:

$$
T_{\mathrm{line}} = \begin{pmatrix} u_s & 0 \\ 0 & -\mathcal{T}/A_s \end{pmatrix}
$$

Radiation pushes outward; the line pulls inward. The sign is the important difference between them.

Local energy-momentum conservation in the accelerating coordinate system gives:

$$
\frac{dp}{dx} = \frac{a}{c^2 N(x)}\,(u + p)
$$

The derivation involves the Christoffel symbols of the Rindler metric. The result has a direct physical interpretation: the combination *u* + *p* is the quantity that resists the effective gravitational field. For radiation, that is *u* + *u* = 2*u*. For the suspension line, it is *u*ₛ − *𝒯*/*A*ₛ.

We are still in flat spacetime. The covariant notation appears because we are using accelerating coordinates, not because space is curved.

## Follow the Tension

Apply the conservation equation to both.

**Radiation.** With *p* = *u*:

$$
\frac{du}{dx} = \frac{2au}{c^2 N(x)}
$$

Integrating:

$$
u(x) \propto \frac{1}{N(x)^2}
$$

This recovers the energy-density profile from *Light Is Heavy*. The radiation presses harder at the bottom because the energy density increases there.

**Suspension line.** We compare the same rope with and without the radiation load, and ask only how much extra tension Δ*𝒯* the radiation force introduces. Neglecting changes in the rope's elastic energy under the additional load, the incremental equilibrium equation is:

$$
\frac{d\,\Delta\mathcal{T}}{dx} = \frac{a}{c^2 N(x)}\,\Delta\mathcal{T}
$$

Integrating:

$$
N(x)\,\Delta\mathcal{T}(x) = \mathrm{constant}
$$

The product *N* times Δ*𝒯* is the same at every height. At the bottom (*x* = *h*), the extra tension balances the radiation force: Δ*𝒯*(*h*) = *F*ᵦ = 156.25 N. At the top (*x* = 0), where *N*(0) = 1:

$$
\Delta\mathcal{T}(0) = N(h)\,F_b = 0.8 \times 156.25 = 125\,\mathrm{N}
$$

The tension gauge reads 125 N. The net load on the fixture:

$$
\Delta\mathcal{T}(0) - F_t = 125 - 100 = 25\,\mathrm{N}
$$

The same 25 N we found by translating clocks — but now delivered by the mechanical structure itself, without any argument about simultaneity.

The two profiles are shown in Figure 5. Radiation pressure grows toward the bottom as *N*(*x*)⁻²; suspension tension grows more slowly, as *N*(*x*)⁻¹. The gap between them is precisely the factor that separates Hasenöhrl's result from Einstein's.

![Figure 5](figure_05.png)
> Caption: **Figure 5.** Radiation pressure and incremental suspension tension as functions of position in the cavity, normalised to the same bottom value, for *ε* = 0.2. Radiation pressure (blue) grows as *N*(*x*)⁻², faster than suspension tension (green), which grows as *N*(*x*)⁻¹. The key values — 156.25 N at the bottom, 125 N at the suspension gauge, 100 N at the direct mirror gauge, and 25 N net — are labelled.
> Alt text: Graph with horizontal axis labelled position x/h, running from 0 at left (top of cavity) to 1 at right (bottom). Vertical axis labelled force in Newtons, ranging from 95 to 165. A blue curve rises steeply from 100 N at x/h = 0 to 156.25 N at x/h = 1, labelled Radiation pressure. A green curve rises more gradually from 100 N to 125 N, labelled Suspension tension. Key values 156.25 N, 125 N, 100 N, and a brace marking 25 N net are labelled on the right side.
> Source: Image by author.

## Look at the Same Cavity from a Moving Inertial Frame

The stress-energy tensor provides a third perspective: the momentum of the system viewed from an inertial frame in which the cavity moves at a small velocity *v*.

For a system at rest, the momentum density acquired under a small boost is, to first order:

$$
g_x \simeq \frac{v}{c^2}(u + p)
$$

**Radiation alone.** For one-dimensional radiation with *p* = *u*:

$$
P_{\mathrm{rad}} \simeq \frac{v}{c^2}(E + pV) = 2\frac{Ev}{c^2}
$$

For isotropic three-dimensional radiation with *p* = *u*/3, the same formula gives 4*Ev*/3c². Both factors emerge from the same momentum formula applied to different equations of state. The difference is geometrical.

**Mechanical stress.** The suspension line is under tension, and its longitudinal stress is negative. It contributes momentum of the opposite sign:

$$
\Delta P_{\mathrm{stress}} = -\frac{Ev}{c^2}
$$

Adding:

$$
P_{\mathrm{total}} = 2\frac{Ev}{c^2} - \frac{Ev}{c^2} = \frac{Ev}{c^2}
$$

Einstein's result. But why must the stress contribution be exactly −*Ev*/c²?

For a complete, spatially bounded, stationary isolated system, energy-momentum conservation implies:

$$
\int T^{ki}\,dV = 0
$$

This is von Laue's theorem [2]. The integrated stress of the whole cavity is zero; the mechanical stress of the walls and suspension must cancel the radiation pressure. For one-dimensional radiation:

$$
\int p_{\mathrm{line}}\,dV = -E
$$

The cancellation is not an artificial correction introduced to fix the factor. It follows from the cavity being a closed, bounded system. A box of light already contains its own correction.

The two perspectives — accelerating frame and moving inertial frame — are shown side by side in Figure 6.

![Figure 6](figure_06.png)
> Caption: **Figure 6.** The same stress-energy tensor, two perspectives. Left: in the accelerating frame, the radiation pressure profile (*N*(*x*)⁻²) and the tension profile (*N*(*x*)⁻¹) determine what each physical gauge reads; the net result is 25 N. Right: in a slowly moving inertial frame, the same tensor components give a radiation momentum contribution of +2*Ev*/c² and a stress contribution of −*Ev*/c², summing to *Ev*/c² for the closed system.
> Alt text: Two side-by-side panels. Left panel labelled Accelerating frame: a vertical bar representing the cavity with a blue shaded radiation pressure region and a green shaded tension region; force values 156.25 N, 125 N, 100 N, and 25 N net are marked. Right panel labelled Moving inertial frame: a simple cavity outline with a blue annotation labelled Radiation plus 2Ev per c squared, a green annotation labelled Stress minus Ev per c squared, and an orange annotation labelled Total Ev per c squared.
> Source: Image by author.

## Perhaps Hasenöhrl Wasn't So Wrong After All

Hasenöhrl's result was not a failed attempt at Einstein's equation. It was the correct answer to a specific question: what is the net rate of momentum transfer to the radiation between successive parallel inertial simultaneity surfaces?

That question has a definite answer. It is simply not the right question for determining the inertia of a mechanically closed system.

The three calculations in this article return three different numbers from the same physical setup (Figure 7). The first — Hasenöhrl's — uses inertial simultaneity and finds a momentum-transfer rate of 2*Ea*/c² in the one-dimensional model. The second weights the bottom measurement by the clock ratio and finds *Ea*/c². The third measures the net load on a physical supporting structure and also finds *Ea*/c².

![Figure 7](figure_07.png)
> Caption: **Figure 7.** Three perspectives on momentum transfer in the accelerating cavity, in units of *Ea*/c² (one-dimensional model). The result depends on what is being measured; the last two agree because they both ask about the net load on a closed mechanical system.
> Alt text: Table-style figure with three rows and two columns. Column headers: Experiment, Result in units of Ea per c squared. Row 1: Independent forces, inertial simultaneity — 2. Row 2: Independent forces, comoving simultaneity — 1. Row 3: Mechanically connected mirrors, common support — 1.
> Source: Image by author.

The second and third results agree because they measure the same thing: the net load a closed system places on its support. A box of light is not just a collection of photons. It includes the mechanical stress of whatever confines the light, and that stress contributes to the total inertia. When the system is complete, the stresses cancel in the integrated sense, and the total momentum is *E*_total *v*/c².

The stress-energy tensor explains both. It carries the radiation pressure, the mechanical tension, and the relationship between them in a single object.

## A Question for Einstein

We introduced the stress-energy tensor to understand a force gauge. Its reach extends further.

In general relativity, the same tensor appears on the right-hand side of Einstein's field equations:

$$
G_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}
$$

Not energy alone, but pressure and tension too, curve spacetime. The cavity we have been studying is a simple system in flat spacetime. But if we were to allow it to generate gravity — to place it in curved spacetime rather than a Rindler frame — the stress terms in *T*_μν would contribute directly to the geometry.

What happens when pressure itself gravitates?

That is a question for the next article.

## References

1. Stephen Boughn and Tony Rothman, *Hasenöhrl and the Equivalence of Mass and Energy*, arXiv:1108.2250 [physics.hist-ph], 2011. https://arxiv.org/abs/1108.2250

2. M. von Laue, *Das Relativitätsprinzip*, Vieweg, Braunschweig, 1911. [Standard reference for von Laue's theorem; exact edition not independently verified.]

3. Stephen Boughn, *Hasenöhrl and the Equivalence of Mass and Energy*, arXiv:1303.7162, 2013. https://arxiv.org/abs/1303.7162 [Not independently verified; cited per brief.]

4. M. B. van der Mark and G. W. 't Hooft, *Light is Heavy*, arXiv:1508.06478, 2015. https://arxiv.org/abs/1508.06478 [Not independently verified; cited per brief.]

5. Rodrigo Medina, *The inertia of stress*, American Journal of Physics 74, 2006. https://doi.org/10.1119/1.2338550 [Not independently verified; cited per brief.]

6. E. Pérez and F. Ribisi, American Journal of Physics 90, 2022. https://doi.org/10.1119/10.0009156 [Not independently verified; cited per brief.]
