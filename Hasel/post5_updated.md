<!--
ARTICLE — MEDIUM PUBLISHING METADATA (not article prose)
Status: DRAFT / final copy-edit
Revision: 2026-12-05 — physics clarification and copy-edit

Medium title: Why Isn't mc² = 4/3 E?
Medium subtitle: Revisiting Hasenöhrl's century-old puzzle about the inertia of light
Medium topics (choose up to five):
  - Physics
  - Special Relativity
  - History of Science
  - Science
SEO title: Why Isn't mc² = 4/3 E? Hasenöhrl, Stress, and the Inertia of Light
SEO description: In 1904–1905 Fritz Hasenöhrl calculated the inertia of radiation in a cavity and obtained m = 4/3 E/c². Why not E/c²? The answer involves the stress-energy tensor and how tension propagates in a relativistic system.
Suggested preview title: Why Isn't mc² = 4/3 E?
Suggested preview subtitle: What Hasenöhrl's near-miss tells us about the stress-energy tensor
Publication: Science Spectrum (select at publishing time, if approved)
Canonical URL:
Featured image: cavity_feature.png
Featured-image caption: Light pushes the mirrors apart, while mechanical tension holds them together. Both contribute to the relativistic inertia of the cavity.
Featured-image alt text: A 3D rendering of an optical cavity with blue electromagnetic waves confined between two circular mirrors, connected by glowing orange rods illustrating mechanical tension.
Featured-image source: Illustration by the author, generated using Python and PyVista.
Suggested excerpt: In 1904–1905, before Einstein published his mass-energy relationship, Fritz Hasenöhrl calculated the inertia of radiation and obtained a puzzling extra factor. The puzzle is why the extra factor appears — and what its disappearance reveals about the physics of extended systems under acceleration.
-->

# Why Isn't *mc*² = ⁴⁄₃*E*?
### Revisiting Hasenöhrl's century-old puzzle about the inertia of light

![Feature image](cavity_feature.png)
> Caption: Light pushes the mirrors apart, while mechanical tension holds them together. Both contribute to the relativistic inertia of the cavity.
> Alt text: A 3D rendering of an optical cavity with blue electromagnetic waves confined between two circular mirrors, connected by glowing orange rods illustrating mechanical tension.
> Source: Illustration by the author, generated using Python and PyVista.

## Before Einstein

In 1905, Einstein published his paper "Does the Inertia of a Body Depend Upon Its Energy Content?", establishing a relationship between changes in energy and mass, now familiar as *E* = *mc*². According to this principle, a cavity filled with light has more inertia than an empty cavity. But another physicist had already attempted to calculate the inertia of radiation in and arrived at a different answer.

Fritz Hasenöhrl was an Austrian physicist who, in the year 1904–1905, published papers on the inertia of blackbody radiation in a reflecting cavity [1, 7, 8]. He had studied under Ludwig Boltzmann in Vienna, spent a year with Kamerlingh Onnes in Leiden, and returned to Vienna as one of the most admired physics lecturers of his generation. Erwin Schrödinger was among his students [1]. When Boltzmann died in 1906, Hasenöhrl succeeded him as professor of physics in Vienna.

His papers on radiation inertia won him the Haitinger Prize of the Austrian Academy of Sciences. His initial calculation in 1904 yielded a factor of 8/3. In early 1905, several months before Einstein published his mass-energy relationship, Hasenöhrl corrected it to the following apparent mass for the radiation [7, 8]:

$$
m = \frac{4}{3}\frac{E}{c^2}
$$

Hasenöhrl was killed fighting in the First World War in 1915. His work has had a curious afterlife. After his death, it was appropriated by Philipp Lenard in his campaign against Einstein. Even today, early investigations of electromagnetic inertia are sometimes invoked to challenge Einstein's originality or the validity of relativity itself.

That is not our purpose here. Quite the opposite: by understanding why Hasenöhrl obtained a different answer, we can appreciate more deeply what *Einstein's* relativity teaches us about energy, momentum and mechanical stress.

Hasenöhrl considered two thought experiments. In the first, he fills a moving cavity with radiation and calculates the work needed to maintain its velocity against the radiation pressure. In the second, he considers an already-filled cavity undergoing slow acceleration. His corrected calculations yielded an apparent radiation inertia with a factor of 4/3. Here we focus on the second experiment, using a simplified one-dimensional model (Figure 1).

![Figure 1](figure_01.png)
> Caption: **Figure 1.** Hasenöhrl's thermal radiation cavity (left) and our simplified one-dimensional model (right). Instead of radiation travelling in all directions, we consider light bouncing along the acceleration axis. The outward arrows represent radiation forces on the end caps.
> Alt text: Two accelerating cavities side by side: a reflecting cavity with radiation travelling in many directions, and two mirrors with light bouncing along a single axis.
> Source: Image by author.

## Where Does the Extra Factor Come From?

Let's do a simple thought experiment. We do not look at thermal radiation, but at photons bouncing back and forth between two mirrors. The trajectories of the mirrors are maintained by independent actuators with constant but different proper accelerations, so that their proper separation remains fixed (Born rigidity). Each mirror has its own force gauge and its own clock. We subtract the readings of the empty apparatus, assuming the same trajectories, so the gauges indicate only the radiation-induced forces.

At the bottom, the photon is blueshifted, so this mirror experiences a larger momentum kick per reflection. And because the bottom clock runs slower, there are more reflections per local second. With *a* the top acceleration, *h* the proper separation, and *ε* = *ah*/c² we find for the force at the bottom mirror:

$$
F_b = \frac{F_t}{(1-\varepsilon)^2}
$$

Both gauges measure local radiation forces (Figure 2).

Now, if we take the difference between these readings, in the weak-acceleration limit (ε ≪ 1), using *F*ₜ*h* ≃ *E*, we find:

$$
F_b - F_t \simeq 2\frac{Ea}{c^2}
$$

If we interpret this difference as *F* = *ma*, we find an apparent mass

$$
mc^2 = 2E
$$

The factor of 2 is the one-dimensional analogue of Hasenöhrl's 4/3. For isotropic radiation in three dimensions, the pressure along the acceleration direction is one third of the energy density, giving 1 + 1/3 instead of 1 + 1. We will see why later.

> **Why do we find a factor of 2 or 4/3 rather than the factor of one predicted by Einstein for a complete system?**

![Figure 2](figure_02.png)
> Caption: **Figure 2.** Two independently actuated mirrors, each equipped with a local force gauge and clock. The bottom mirror experiences a larger radiation force due to the blueshift of the light and the slower rate of its local clock. The orange arrows represent the outward radiation forces on the mirrors.
> Alt text: Two horizontal mirrors accelerating upwards, with light bouncing vertically between them. Each mirror has its own force gauge and clock. The bottom force exceeds the top force by a factor of (1 − ε)⁻².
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

Here *E* is the radiation energy integrated over the cavity in its instantaneous rest frame. As we derived in the earlier article in this series, *Light Is Heavy*, this energy satisfies *E* = *F*ₜ*h*/(1 − *ε*). The clock-weighted force-to-energy ratio above is exact within our idealised model, unlike the factor of two obtained for weak acceleration.

So why do the two calculations give different answers? In the first calculation, we simply subtracted the two local gauge readings. But each gauge measures momentum transfer per second of its own clock, and those clocks run at different rates. In the second calculation, we evaluated the momentum transfer at both mirrors using the clock of the top observer.

Neither gauge is wrong. The difference lies in how we combine their readings. If we want to determine the net momentum transfer from the perspective of the top observer, using successive instantaneous rest surfaces of the cavity, we must use that clock consistently. When we do that, we recover Einstein's force-to-energy ratio.

We chose the top clock because our common support will be located there. Had we used the bottom clock instead, the net momentum-transfer rate would be larger by a factor 1/(1 − *ε*), but so would the local proper acceleration. The ratio would again be *E*/c².

But this raises an interesting question. What if we could bring both force gauges to the top of the cavity? Would we then measure Einstein's result directly, without having to correct either reading?

## Let the Connecting Structure Do the Calculation

So far, the two mirrors have been supported independently. Now we modify the experiment: instead of supporting the bottom mirror with its own actuator, we suspend it from the top fixture by a mechanical cord. The top observer has two gauges at the same location, one measuring the radiation force on the top mirror directly and the other measuring the tension in the cord (Figure 3).

What will the tension gauge read? Will it simply reproduce the local radiation force at the bottom mirror, or will it reproduce the clock-corrected force we just calculated?

![Figure 3](figure_03.png)
> Caption: **Figure 3.** Instead of supporting the two mirrors independently, we suspend the bottom mirror from a common support. Two force gauges at the top measure the radiation force on the top mirror and the tension transmitted through the suspension cord. Will the tension gauge reproduce the radiation force at the bottom mirror?
> Alt text: Two horizontal mirrors accelerating upwards. The top mirror is connected directly to a force gauge, while a green suspension cord connects the bottom mirror to a second gauge at the same height. Both gauges use the same local clock.
> Source: Image by author.

## Follow the Tension

In Newtonian mechanics, the tension in a massless cord is the same everywhere. But is that also true in relativity?

Force is momentum transferred per unit of *local* time. If the clocks run at different rates along the cord, the same momentum flow corresponds to different local forces.

Imagine an idealised, massless, non-stretching cord connecting our bottom mirror to the force gauge at the top. Cut the cord in your mind at any position along its length. Across each of these imaginary interfaces, momentum is being transferred.

On each instantaneous rest surface, our idealised cord has zero momentum density. We also neglect its rest-frame energy density, so changing the comoving frame introduces no energy-density contribution to the longitudinal momentum balance. The impulses across its interfaces therefore balance when referred to the same clock. This does not mean that the cord has zero momentum in every inertial frame, as we will see later.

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

At the bottom, the additional tension balances the radiation force, so 𝒯ᵦ = *F*ᵦ. The net additional force measured by our two gauges at the top is therefore

$$
F_{\mathrm{net}}=(1-\varepsilon)F_b-F_t=\frac{Ea}{c^2}
$$

This is exactly the expression we obtained earlier by accounting for the different clock rates. But this time, both gauges are at the same location, and we can simply subtract their readings.

The suspension line has done the calculation for us. [4, 6]

*Technical note: A perfectly massless, non-stretching cord sustaining finite tension is a mathematical idealisation. For a real cord, the argument applies to the additional tension caused by the radiation, provided changes in its stored energy and geometry are negligible and its trajectories are unchanged.*

## Meet the Stress-Energy Tensor

We have been talking about two seemingly different physical phenomena: radiation pressure and mechanical tension. But we can now recognise what they have in common. Both describe the transfer of momentum across a surface.

In physics, we call the signed amount of momentum transferred per unit of time and per unit of area *momentum flux*. Pressure and tension are two manifestations of this same quantity, differing in sign.

This suggests an interesting way of describing a physical system. Rather than distinguishing between light and mechanical matter, we could describe both in terms of the energy and momentum they contain, and the energy and momentum they transfer.

And that is precisely what the stress-energy tensor does.

We need four quantities for our one-dimensional problem:

- **Contained per unit volume:** energy density (*u*) and momentum density (*g*).
- **Transferred per unit time and area:** energy flux (*S*) and momentum flux (*p*).

In a local inertial frame, we can arrange these quantities in the time and longitudinal components of the stress-energy tensor:

$$
T^{\mu\nu}=\begin{pmatrix}u&S/c\\cg&p\end{pmatrix}
$$

The factors of *c* give all four entries the same units.

Let us interpret these four quantities for the radiation inside our cavity. The light contains energy, so the energy density is positive. But, averaging over the optical oscillations, equal amounts of light travel in opposite directions. Their momenta cancel, as do their energy fluxes. Both *g* and *S* are therefore zero.

What about momentum flux? Here something interesting happens. Light travelling in one direction transports positive momentum in the positive direction, while light travelling in the opposite direction transports negative momentum in the negative direction. Both contribute positively to the momentum flux.

This is the radiation pressure we have been discussing throughout this article.

The mechanical tension in our cords also represents a momentum flux, but with the opposite sign.

In the local rest frame, the stress-energy tensor for either the radiation or the stationary cords therefore takes the simple form:

$$
T^{\mu\nu}=\begin{pmatrix}u&0\\0&p\end{pmatrix}
$$

For the radiation, *p* is positive. For the cords, *p* is negative.

We have found a common language for describing light and mechanical matter. But the real power of this description becomes apparent when we change our reference frame.

## Look at the Same Cavity from a Moving Inertial Frame

Let us now explore what happens to our stress-energy tensor when we change reference frames.

For a moment, consider the cavity in non-accelerating equilibrium, moving at a constant velocity along its axis. Alice travels alongside the cavity, while Bob observes it moving past him at a velocity *v*.

What do Alice and Bob measure?

For Alice, the cavity is at rest. She observes an energy density and a momentum flux, but no net energy flux or momentum density.

Her stress-energy tensor takes the familiar form:

$$
T_A^{\mu\nu}=\begin{pmatrix}u&0\\0&p\end{pmatrix}
$$

This description applies to both the radiation and the mechanical structure. The difference is that the radiation pressure is positive, while the mechanical tension is negative.

For Bob, the cavity is moving. He therefore observes an energy flux: the energy contained in the cavity is being transported at velocity *v*.

To first order in *v/c*, we might expect this energy flux to be simply

$$
S=uv
$$

But there is something else happening.

Consider an imaginary section of one of our suspension cords. For Alice, the tension at either end of this section does no work, because the cord is stationary.

For Bob, however, both ends move to the right (Figure 4). The force on the right does positive work at a rate 𝒯*v*, while the force on the left does negative work at the same rate. Energy enters the section at the right and leaves it at the left.

The tension itself is now associated with an energy flux, directed opposite to the motion of the cord. With *p* = −𝒯/*A*, where *A* is the cord cross-sectional area, this contribution is *pv*.

The same applies to pressure, but with the opposite sign. In addition to the energy being transported by the moving material, there is energy being transferred through the work done by its internal forces.

To first order in *v*, the total energy flux is therefore

$$
S\simeq uv+pv=v(u+p)
$$

For the symmetric stress-energy tensor, energy flux and momentum density are related:

$$
g=\frac{S}{c^2}
$$

So Bob observes a momentum density of

$$
g\simeq\frac{v}{c^2}(u+p)
$$

Remarkably, the momentum density depends not only on the energy density, but also on the internal pressure or tension.

We can obtain the same result to first order by applying a Lorentz transformation to Alice's stress-energy tensor [5].

To first order in *β* = *v/c*, Bob's tensor becomes

$$
T_B^{\mu\nu}\simeq
\begin{pmatrix}
u&\beta(u+p)\\
\beta(u+p)&p
\end{pmatrix}
$$

What appeared to Alice purely as energy density and momentum flux now also contributes to energy flux and momentum density for Bob.

![Figure 4](figure_04.png)
> Caption: **Figure 4.** One cord, two observers. Alice moves with the cord, while Bob sees it moving at velocity *v*. For Alice, neither force does work. For Bob, the same forces transfer energy through the cord. The stress-energy tensor captures this change of perspective through the mixing of its components. The blue arrow shows only the stress contribution to energy flux, while the highlighted tensor entries include both contributions, to first order in *v/c*.
> Alt text: Two views of the same cord under tension, accompanied by their respective stress-energy tensors. The comoving observer measures no energy flux or momentum density. For Bob, the off-diagonal components are highlighted in blue and the stress contribution to energy flux points opposite to the motion.
> Source: Image by author.

This is one of the powerful features of the stress-energy tensor: it describes how these seemingly different physical quantities are related when we change reference frames.

## Hasenöhrl's Factor Reappears

Let us now return to our accelerating cavity. As its velocity changes, so does its momentum density. We choose Bob's inertial frame so that the entire cavity is momentarily at rest. Taking the time derivative of our momentum-density expression gives

$$
\frac{\partial g}{\partial t}=-\frac{a(x)}{c^2}(u+p)
$$

The minus sign appears because our coordinate *x* points downwards, while the acceleration points upwards. To maintain the rigidity of the cavity, different parts must accelerate at different rates. As we discussed in the earlier article in this series, *Light Is Heavy*, the local acceleration increases towards the bottom of the cavity:

$$
a(x)=\frac{a}{1-ax/c^2}
$$

But where does this additional momentum come from?

Consider a small volume inside our cavity. The difference between the incoming and outgoing momentum flux changes the momentum stored inside. In Bob's inertial frame, conservation of momentum gives

$$
\frac{\partial g}{\partial t}=-\frac{\partial p}{\partial x}
$$

Combining these two equations, we find

$$
\frac{dp}{dx}=\frac{a(x)}{c^2}(u+p)
$$

And here we reconnect with our force gauges. Momentum flux multiplied by the cross-sectional area gives the signed force transmitted across an interface. For radiation pressure the gauge reads *pA*; for tension it reads the magnitude of the negative stress multiplied by the cord area.

For our one-dimensional radiation, *p* = *u*, so

$$
\frac{dp}{dx}=\frac{2a(x)}{c^2}p
$$

Integrating from the top to the bottom of the cavity gives

$$
\frac{F_b}{F_t}=\frac{1}{(1-\varepsilon)^2}
$$

This is exactly the force ratio we obtained earlier in this article by following individual photons bouncing between the mirrors.

For small accelerations, the difference between the two local force readings is therefore

$$
F_b-F_t\simeq 2\frac{Ea}{c^2}
$$

For isotropic three-dimensional radiation, *p* = *u*/3, and the same argument gives Hasenöhrl's factor of 4/3.

We now understand where the extra factor comes from. When we accelerate the radiation, its internal momentum flux contributes to the change in its momentum density, and therefore to the difference between the local forces.

But we have not yet accounted for the mechanical structure that confines the light.

### The Missing Force

The beauty of the stress-energy tensor is that we can apply exactly the same reasoning to our suspension cords.

For our idealised massless cord, the energy density is zero, but the momentum flux is not. Equivalently, for a real cord we consider only the radiation-induced change in stress, neglecting the change in stored energy. The cord is under tension, so its stress is negative. Remember that the cord had zero momentum density on its instantaneous rest surfaces. In Bob’s inertial frame, however, its changing velocity produces a changing momentum density through the stress term alone. This is precisely why the local tensions need not be equal.

Our momentum conservation equation now becomes

$$
\frac{dp}{dx}=\frac{a(x)}{c^2}p
$$

Integrating over the length of the cord gives

$$
\frac{\mathcal{T}_b}{\mathcal{T}_t}=\frac{1}{1-\varepsilon}
$$

Again, a familiar result. Earlier in this article, we obtained precisely this relationship by considering the different rates of the clocks along the cord.

At the bottom, the tension balances the radiation force. The force gauge at the top therefore reads

$$
\mathcal{T}_t=(1-\varepsilon)F_b
$$

Subtracting the radiation force on the top mirror, we find

$$
F_{\mathrm{net}}=(1-\varepsilon)F_b-F_t
$$

And, once again, we recover Einstein's result:

$$
F_{\mathrm{net}}=\frac{Ea}{c^2}
$$

## Coming Full Circle

We have now approached Hasenöhrl's problem in three different ways.

First, we measured the radiation forces locally at the two mirrors. Simply subtracting these force readings, in the weak-acceleration limit, gives us the extra factor that Hasenöhrl encountered: a factor of two for our one-dimensional cavity, or 4/3 for isotropic radiation.

Second, we considered the momentum transferred at both mirrors using the clock and successive instantaneous rest surfaces of a single comoving observer. By accounting for the different rates of the clocks, we recovered Einstein's result.

Third, we considered the cavity as a complete mechanical entity. The radiation pressure is opposed by mechanical tension in the structure that confines the light. The stress-energy tensor tells us that both contribute to the momentum density when the cavity moves, but with opposite signs. When we accelerate the cavity, both contributions must therefore be included in the force balance. The net additional load on the common support is again *Ea*/c².

In a non-accelerating, stationary, isolated cavity, the integrated longitudinal mechanical stress cancels the integrated radiation pressure, an example of von Laue's theorem [2]. In other words, the volume integral of the total longitudinal stress vanishes, leaving only the total energy in the first-order momentum of the closed system. A related cancellation occurs in the historical electromagnetic electron 4/3 problem, although Hasenöhrl’s original experiments are not identical to that problem [1].

Perhaps the most remarkable observation is that these approaches, which initially appear quite different, can all be understood through the same physical description: the stress-energy tensor and the conservation of momentum.

Hasenöhrl's extra factor is not without physical meaning. It reveals something that Newtonian mechanics does not prepare us for: internal momentum flux contributes to the inertia of a system's individual components.

> **To understand the inertia of light in a box, we must also account for the stress in the box itself. Subtracting the local radiation forces alone gives Hasenöhrl's extra factor. Including the mechanical stress of the complete system brings us back to Einstein.**

## A Question for Einstein

We introduced the stress-energy tensor to understand a force gauge. This same tensor appears on the right-hand side of Einstein's field equations:

$$
G_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}
$$

The cavity we have been studying is a simple system in flat spacetime. But the right-hand side of Einstein's equation contains not just energy density, but also momentum density, energy flux, pressure and tension.

We have seen how pressure and tension contribute to inertia. What happens when we consider the gravity generated by the cavity itself? Does radiation pressure gravitate? And what about the tension that holds the mirrors together? Will their contributions cancel again when we consider the complete system? That is a question for another article.

Thank you for reading. Leave a comment with your thoughts, and do not forget to subscribe.

## References

1. Stephen Boughn and Tony Rothman, *Hasenöhrl and the Equivalence of Mass and Energy*, arXiv:1108.2250 [physics.hist-ph], 2011. https://arxiv.org/abs/1108.2250

2. M. von Laue, *Das Relativitätsprinzip*, Vieweg, Braunschweig, 1911.

3. Stephen Boughn, *Fritz Hasenöhrl and E = mc²*, arXiv:1303.7162, 2013. https://arxiv.org/abs/1303.7162

4. M. B. van der Mark and G. W. 't Hooft, *Light is Heavy*, arXiv:1508.06478, 2015. https://arxiv.org/abs/1508.06478

5. Rodrigo Medina, *The inertia of stress*, American Journal of Physics 74, 1031–1034 (2006). https://doi.org/10.1119/1.2338550

6. E. Pérez and F. Ribisi, American Journal of Physics 90, 2022. https://doi.org/10.1119/10.0009156

7. F. Hasenöhrl, *Zur Theorie der Strahlung in bewegten Körpern*, Annalen der Physik 15 (series volume; cumulative volume 320), 344–370 (1904).

8. F. Hasenöhrl, *Zur Theorie der Strahlung in bewegten Körpern, Berichtigung*, Annalen der Physik 16 (series volume; cumulative volume 321), 589–592 (1905).
