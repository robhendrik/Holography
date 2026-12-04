<!--
ARTICLE — MEDIUM PUBLISHING METADATA (not article prose)
Status: DRAFT / not yet reviewed
Revision: 2026-12-04 — momentum-flux revision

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
Featured image: cavity_feature.png
Featured-image caption: Light pushes the mirrors apart, while mechanical tension holds them together. Both contribute to the relativistic inertia of the cavity.
Featured-image alt text: Blue electromagnetic waves between circular mirrors connected by glowing orange tension rods.
Featured-image source: Illustration by the author, generated using Python and PyVista.
Suggested excerpt: In 1904, one year before Einstein, Fritz Hasenöhrl calculated the inertia of radiation and got the wrong factor. The puzzle is not why he was wrong — it is what the right factor reveals about the physics of extended systems under acceleration.
-->

# Why Isn't *mc*² = ⁴⁄₃*E*?
### Revisiting Hasenöhrl's century-old puzzle about the inertia of light

![Feature image](cavity_feature.png)
>Caption: Light pushes the mirrors apart, while mechanical tension holds them together. Both contribute to the relativistic inertia of the cavity.
> Alt text: A 3D rendering of an optical cavity with blue electromagnetic waves confined between two circular mirrors, connected by glowing orange rods illustrating mechanical tension.
> Source: Illustration by the author, generated using Python and PyVista.

## Before Einstein

Einstein published the paper "Does the Inertia of a Body Depend Upon Its Energy-Content?", establishing a relationship between changes in energy and mass, now familiar as *E = mc²*, in 1905. According to this principle a cavity filled with light would have higher inertia than an empty cavity. But this idea was not discovered in 1905. Someone had already attempted to calculate it, one year earlier, and arrived at a different answer.

Fritz Hasenöhrl was an Austrian physicist who, in 1904, published a series of papers on the inertia of blackbody radiation in a reflecting cavity [1]. He had studied under Ludwig Boltzmann in Vienna, spent a year with Kamerlingh Onnes in Leiden, and returned to Vienna as one of the most admired physics lecturers of his generation. Schrödinger, attending his lectures as a student, later described him as the strongest intellectual influence of his early career. When Boltzmann died in 1906, Hasenöhrl succeeded him as professor of physics in Vienna.

His papers on radiation inertia won him the Haitinger Prize of the Austrian Academy of Sciences. They also produced a result that looked almost, but not quite, like the one Einstein would publish a year later. After correcting an algebraic error in his second paper, Hasenöhrl's mass-energy relation was:

$$
m = \frac{4}{3}\frac{E}{c^2}
$$

Hasenöhrl was killed fighting in the First World War in 1915. 
His work has had a curious afterlife. After his death, it was appropriated by Philipp Lenard in his campaign against Einstein. Even today, early investigations of electromagnetic inertia are sometimes invoked to challenge Einstein's originality or the validity of relativity itself.

That is not our purpose here. Quite the opposite: by understanding why Hasenöhrl obtained a different answer, we can appreciate more deeply what *Einstein's* relativity teaches us about energy, momentum and mechanical stress.

Hasenöhrl considered two thought experiments (Figure 1). In the first, he fills a moving cavity with radiation and calculates the work needed to maintain its velocity against the radiation pressure. In the second, he considers an already-filled cavity undergoing slow acceleration. Both calculations led him to an apparent radiation inertia with a factor ⁴⁄₃. Here we focus on the second experiment.

![Figure 1](figure_01.png)
> Caption: **Figure 1.** Hasenöhrl's two thought experiments. Left: a moving cavity is filled with radiation from the end caps; Doppler shifts mean the external forces needed to maintain constant velocity differ at the two ends. Right: an already-filled cavity undergoes slow acceleration; the radiation pushes differently on each mirror. In both cases the forces *F*₊ and *F*₋ are independent and act on separate end caps.
> Alt text: Two schematic diagrams side by side. Left: a rectangular cavity with two end caps labelled A and B; horizontal arrows labelled F+ and F- act outward on the end caps; wavy arrows representing photons cross between the caps. Right: an identical cavity with an acceleration arrow; orange force arrows on each mirror indicate radiation pressure, labelled F_top and F_bottom.
> Source: Image by author.

## How to get to the extra factor?

Let's do a simple thought experiment. We do not look at thermal radiation, but at photons bouncing back and forth between two mirrors. The trajectories of the mirrors are maintained by independent actuators with constant but different proper accelerations, so that their proper separation remains fixed (Born rigidity). Each mirror has its own force gauge and its own clock. We subtract the readings of the empty apparatus, assuming the same trajectories, so the gauges indicate only the radiation-induced forces.

At the bottom the photon is blueshifted, so this mirror experiences a larger momentum kick per reflection. And because the bottom clock runs slower, there are more reflections per local second. With *a* the top acceleration, *h* the proper separation, and *ε* = *ah*/c² we find for the force at the bottom mirror:

$$
F_b = \frac{F_t}{(1-\varepsilon)^2}
$$

Both gauges are correct. Neither observer is wrong (Figure 2).

Now, if we take the difference between these readings, in the weak-acceleration limit (ε ≪ 1), using *F*ₜ*h* ≃ *E*, we find:

$$
F_b - F_t \simeq 2\frac{Ea}{c^2}
$$

If we interpret this difference as *F* = *ma*, we find an apparent mass

$$
mc^2 = 2E
$$

The factor of 2 is the one-dimensional analogue of Hasenöhrl's 4/3. For isotropic radiation in three dimensions, the pressure along the acceleration direction is one third of the energy density, giving 1 + 1/3 instead of 1 + 1. We will see why later.

> **The question is why the ratio of *mc*² to *E* is  *2* or *4/3* and not unity, as we know it should be from Einstein**

![Figure 2](figure_02.png)
> Caption: **Figure 2.** Two independently actuated mirrors with local gauges and clocks. With *ε* = 0.2, the top gauge reads 100 N and the bottom reads 156.25 N. Both readings are correct in their respective local frames.
> Alt text: Diagram of two horizontal mirror plates separated by distance h inside a cavity with a rightward acceleration arrow. Each mirror has an independent actuator, a force gauge dial, and a clock. Blue sinusoidal arrows represent radiation bouncing between the mirrors. The top gauge is labelled 100 N and the bottom gauge 156.25 N.
> Source: Image by author.

## What Does It Mean to Add Two Forces?

The top observer can ask a different question: how much momentum is transferred at each mirror per second of *my* clock?

The photon delivers a larger momentum kick at the bottom, by a factor 1/(1 − *ε*). But during each round trip it hits each mirror once. Counting kicks using a single clock therefore removes one of the two factors in the local force ratio.

The clock at the bottom advances by a factor 1 − *ε* relative to the top:

$$
d\tau_b=(1-\varepsilon)d\tau_t
$$

The momentum-transfer rate at the bottom, referred to the top clock, is therefore

$$
F_b^{(t)}=(1-\varepsilon)F_b=\frac{F_t}{1-\varepsilon}
$$

The difference is

$$
F_b^{(t)}-F_t=\frac{Ea}{c^2}
$$

Here *E* is the radiation energy integrated over the cavity in its instantaneous rest frame. This is the force-to-energy ratio we found in *Light Is Heavy*.

So why do the two calculations give different answers? In the first calculation, we simply subtracted the two local gauge readings. But each gauge measures momentum transfer per second of its own clock, and those clocks run at different rates. In the second calculation, we evaluated the momentum transfer at both mirrors using the clock of the top observer.

Neither gauge is wrong. The difference lies in how we combine their readings. If we want to determine the net momentum transfer from the perspective of the top observer, using successive instantaneous rest surfaces of the cavity (Figure 3), we must use his clock consistently. When we do that, we recover Einstein's force-to-energy ratio.

But this raises an interesting question. What if we could bring both force gauges to the top of the cavity? Would we then measure Einstein's result directly, without having to correct either reading?

![Figure 3](figure_03.png)
> Caption: **Figure 3.** Two definitions of simultaneity. Parallel inertial time slices sample equal infinitesimal proper-time intervals at the instant both mirrors are at rest. Successive comoving slices sample unequal intervals, with the bottom clock advancing by a factor 1 − *ε* relative to the top.
> Alt text: Two spacetime diagrams showing accelerating mirror worldlines and parallel inertial versus tilted comoving simultaneity surfaces.
> Source: Image by author.

## Let the Connecting Structure Do the Calculation

So far, the two mirrors have been supported independently. Now we modify the experiment: instead of supporting the bottom mirror with its own actuator, we suspend it from the top fixture by a mechanical cord. The top observer has two gauges at the same location, one measuring the radiation force on the top mirror directly and the other measuring the tension in the cord.

What will the tension gauge read? Will it simply reproduce the local radiation force at the bottom mirror, or will it reproduce the clock-corrected force we just calculated?

![Figure 4](figure_04.png)
> Caption: **Figure 4.** The suspension experiment. The bottom mirror is no longer independently actuated; it hangs from the top fixture by a mechanical line. Two gauges at the top — one measuring the radiation force on the top mirror directly, one measuring tension in the line — use the same clock. The radiation forces on both mirrors (orange arrows) are unchanged. A small section of the cord is highlighted to indicate an imaginary interface through which momentum flows.
> Alt text: Diagram of an accelerating cavity. At the top, a fixture holds two force gauges. A vertical line labelled suspension connects the fixture to the bottom mirror. Blue sinusoidal arrows show radiation bouncing between the mirrors. Orange arrows on each mirror indicate radiation pressure. A small section of the suspension line is enclosed in a bracket.
> Source: Image by author.

## Follow the Tension

In Newtonian mechanics, the tension in a massless cord is the same everywhere. But is that also true in relativity?

Force is momentum transferred per unit of *local* time. If the clocks run at different rates along the cord, the same momentum flow corresponds to different local forces.

Imagine an idealised, massless, non-stretching cord connecting our bottom mirror to the force gauge at the top. Cut the cord in your mind at any position along its length. Across each of these imaginary interfaces, momentum is being transferred.

Since our idealised cord cannot accumulate momentum, the same amount of momentum must be transferred across every interface during a given infinitesimal interval of the top observer's clock, using the same instantaneous rest surfaces as before.

In particular, the momentum transferred at the top must equal the momentum transferred at the bottom:

$$
\mathcal{T}_t\,d\tau_t=\mathcal{T}_b\,d\tau_b
$$

But we already know how the two clocks relate:

$$
d\tau_b=(1-\varepsilon)d\tau_t
$$

So the tension at the top of the cord is

$$
\mathcal{T}_t=(1-\varepsilon)\mathcal{T}_b
$$

Remarkably, even in our idealised massless, non-stretching cord, the tension varies along its length. The momentum flow is constant when referred to a common clock, but the local force is not.

At the bottom, the tension balances the radiation force, so 𝒯ᵦ = *F*ᵦ. The net additional force measured by our two gauges at the top is therefore

$$
F_{\mathrm{net}}=(1-\varepsilon)F_b-F_t=\frac{Ea}{c^2}
$$

This is exactly the expression we obtained earlier by accounting for the different clock rates. But this time, both gauges are at the same location, and we can simply subtract their readings.

The suspension line has done the calculation for us.

*Technical note: A perfectly massless, non-stretching cord sustaining finite tension is a mathematical idealisation. For a real cord, the argument applies to the additional tension caused by the radiation, provided changes in its stored energy and geometry are negligible and its trajectories are unchanged.*

![Figure 5](figure_05.png)
> Caption: **Figure 5.** Radiation pressure expressed as force on a fixed mirror area (blue) and additional suspension tension (green), for *ε* = 0.2. Both reach 156.25 N at the bottom; at the top the radiation force is 100 N and the suspension tension is 125 N.
> Alt text: Graph of force versus position x/h. The blue curve rises from 100 to 156.25 N as [1 − εx/h]⁻²; the green curve rises from 125 to 156.25 N as [1 − εx/h]⁻¹. Their difference at the top is 25 N.
> Source: Image by author.

## Meet the Stress-Energy Tensor

We have been talking about two seemingly different physical phenomena: radiation pressure and mechanical tension. But we can now recognise what they have in common. Both describe the transfer of momentum across a surface.

In physics, we call the signed amount of momentum transferred per unit of time and per unit of area *momentum flux*. Pressure and tension are two manifestations of this same quantity, differing in sign.

This suggests an interesting way of describing a physical system. Rather than distinguishing between light and mechanical matter, we could describe both in terms of the energy and momentum they contain, and the energy and momentum they transfer.

And that is precisely what the stress-energy tensor does.

We need four quantities for our one-dimensional problem: energy density *u*, momentum density *g*, energy flux *S*, and momentum flux *p*. In a local inertial frame we can arrange them in a matrix:

$$
T^{\mu\nu}=\begin{pmatrix}u&S/c\\cg&p\end{pmatrix}
$$

The factors of *c* give all four entries the same units. For the symmetric stress-energy tensor, *S* = *c*²*g*. In the stationary local rest frame there is no net energy flow or momentum density, so the off-diagonal entries vanish.

For light bouncing between the mirrors, the longitudinal pressure equals the energy density. For a cord under tension 𝒯 with cross-sectional area *A*, the longitudinal stress is negative. Thus:

$$
T_{\mathrm{light}}=\begin{pmatrix}u&0\\0&u\end{pmatrix}
$$

$$
T_{\mathrm{cord}}=\begin{pmatrix}u_s&0\\0&-\mathcal{T}/A\end{pmatrix}
$$

The light pushes outward; the cord pulls inward. Both are described by the same kind of momentum flux, with opposite signs. The energy density *u*ₛ includes the cord's rest energy.

Why put these quantities together in a tensor? Because when we change reference frames, energy and momentum mix — and so do their densities and fluxes. Can this explain Hasenöhrl's extra factor from yet another perspective?

## Look at the Same Cavity from a Moving Inertial Frame

The stress-energy tensor provides a third perspective: the momentum of the system viewed from an inertial frame in which the cavity moves at a small velocity *v*.

Now switch to a non-accelerating, mechanically closed cavity in stationary equilibrium. For material moving at a small velocity *v* relative to an inertial observer, a Lorentz transformation mixes the energy and stress entries of the tensor into the momentum entry. To first order:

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
\Delta P_{\mathrm{total}} = 2\frac{Ev}{c^2} - \frac{Ev}{c^2} = \frac{Ev}{c^2}
$$

This is the additional momentum relative to the empty cavity, neglecting extra elastic energy. But why must the stress contribution be exactly −*Ev*/c²?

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
> Caption: **Figure 6.** The same stress-energy tensor, two perspectives. Left: in the accelerating frame, the radiation pressure profile and the tension profile determine what each physical gauge reads; the net result is 25 N. Right: in a slowly moving inertial frame, the same tensor components give a radiation momentum contribution of +2*Ev*/c² and a stress contribution of −*Ev*/c², summing to *Ev*/c² for the closed system.
> Alt text: Two side-by-side panels. Left panel labelled Accelerating frame: a vertical bar representing the cavity with a blue shaded radiation pressure region and a green shaded tension region; force values 156.25 N, 125 N, 100 N, and 25 N net are marked. Right panel labelled Moving inertial frame: a simple cavity outline with a blue annotation labelled Radiation plus 2Ev per c squared, a green annotation labelled Stress minus Ev per c squared, and an orange annotation labelled Total Ev per c squared.
> Source: Image by author.

## Perhaps Hasenöhrl Wasn't So Wrong After All

In the slowly accelerating case, the extra factor has a legitimate modern interpretation: it describes the momentum-transfer rate to the radiation on parallel inertial simultaneity surfaces, to leading order. This does not resolve every aspect of Hasenöhrl's original moving-and-filling experiment [1].

The unweighted force difference is meaningful, but it does not determine the invariant mass of a mechanically closed system.

The three calculations in this article return two different force-to-energy ratios from related physical setups (Figure 7). The first — our analogue of Hasenöhrl's acceleration calculation — subtracts the local gauge readings and finds a momentum-transfer rate of 2*Ea*/c² in the one-dimensional model. The second weights the bottom measurement by the clock ratio and finds *Ea*/c². The third measures the net load on a physical supporting structure and also finds *Ea*/c².

![Figure 7](figure_07.png)
> Caption: **Figure 7.** Three perspectives on momentum transfer in the accelerating cavity, in units of *Ea*/c² (one-dimensional model). The result depends on what is being measured; the last two agree because the suspension transmits the clock-weighted load under our stated assumptions.
> Alt text: Table-style figure with three rows and two columns. Column headers: Experiment, Result in units of Ea per c squared. Row 1: Independent local gauge readings — 2. Row 2: Independent forces, common clock — 1. Row 3: Mechanically connected mirrors, common support — 1.
> Source: Image by author.

The second is a clock-weighted boundary impulse rate for independently supported mirrors; the third is an actual load on a common support. They agree under our stated assumptions. A box of light is not just a collection of photons. It includes the mechanical stress of whatever confines the light, and that stress contributes to the total inertia. When the system is complete, the stresses cancel in the integrated sense, and the total momentum is *E*_total *v*/c².

The stress-energy tensor brings both kinds of momentum flux together. It describes radiation pressure and mechanical tension in the same language.

## A Question for Einstein

We introduced the stress-energy tensor to understand a force gauge. Its reach extends further.

In general relativity, the same tensor appears on the right-hand side of Einstein's field equations:

$$
G_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}
$$

Not energy alone, but pressure and tension too, curve spacetime. The cavity we have been studying is a simple system in flat spacetime. But if we were to include the gravity generated by the cavity itself, the stress terms in *T*_μν would contribute directly to the geometry.

What happens when pressure itself gravitates?

That is a question for the next article.

## References

1. Stephen Boughn and Tony Rothman, *Hasenöhrl and the Equivalence of Mass and Energy*, arXiv:1108.2250 [physics.hist-ph], 2011. https://arxiv.org/abs/1108.2250

2. M. von Laue, *Das Relativitätsprinzip*, Vieweg, Braunschweig, 1911. [Standard reference for von Laue's theorem; exact edition not independently verified.]

3. Stephen Boughn, *Hasenöhrl and the Equivalence of Mass and Energy*, arXiv:1303.7162, 2013. https://arxiv.org/abs/1303.7162 [Not independently verified; cited per brief.]

4. M. B. van der Mark and G. W. 't Hooft, *Light is Heavy*, arXiv:1508.06478, 2015. https://arxiv.org/abs/1508.06478 [Not independently verified; cited per brief.]

5. Rodrigo Medina, *The inertia of stress*, American Journal of Physics 74, 2006. https://doi.org/10.1119/1.2338550 [Not independently verified; cited per brief.]

6. E. Pérez and F. Ribisi, American Journal of Physics 90, 2022. https://doi.org/10.1119/10.0009156 [Not independently verified; cited per brief.]
