<!--
ARTICLE — MEDIUM PUBLISHING METADATA (not article prose)
Status: DRAFT (working draft, not reviewed, not approved)
Revision: 2026-12-09 — fourth draft — author comments incorporated; pending author approval
Medium title: Light That Warps Spacetime
Medium subtitle: Light curves spacetime, but so do the stresses that keep it confined.
Medium topics (choose up to five): Physics; General Relativity; Science
SEO title: Light That Warps Spacetime: Pressure, Tension and the Gravity of a Box of Light
SEO description: A box of light seems to gravitate twice as strongly as its energy. The container's wall tension cancels the extra pull.
Suggested preview title: Light That Warps Spacetime
Suggested preview subtitle: Why the container matters for the gravity of light
Publication: Science Spectrum (select at publishing time, if approved)
Canonical URL:
Featured image: feature.png
Suggested excerpt: Converting matter into trapped radiation seems to double its gravitational pull. The walls that hold the radiation in place account for the difference.
-->

# Light That Warps Spacetime
### Light curves spacetime, but so do the stresses that keep it confined.
 
![Feature image](feature.png)
> Caption: **Radiation pressure pushes outward on the spherical cavity, while tension acts along its metallic surface. Both contribute to gravity, but with opposite signs.**
> Alt text: A reflective metallic sphere against a dark background. Cyan arrows point radially outward, representing radiation pressure. Amber double-headed arrows follow the curved surface in two perpendicular directions, representing tangential wall tension.
> Source: Image by author, created using Python and PyVista.


Light has inertia and weight. Trap light with energy *E* inside a box, and the mass of the box increases by *E*/c². We feel it when we accelerate the box, and we see it when we put the box on a scale.

So, we know how light responds to external forces and to gravity. But how much gravity does the light itself produce?

We will see that looking at the radiation in isolation gives a surprising answer. The box around it turns out to play a crucial role.

## Three Roles of Mass

Mass does three different jobs. It resists acceleration, which is *inertial mass*. It responds to gravity, which is *passive gravitational mass*. And it produces gravity, which is *active gravitational mass*.

In Newtonian gravity, we normally assign the same numerical value to all three masses. Yet they describe different things. Why should the property that makes an object resist acceleration also determine how strongly it attracts another object?

Einstein made the equivalence of inertial and passive gravitational mass a starting point for general relativity. But his theory also changed our understanding of the third role: what produces gravity in the first place?

![Three roles of mass](figure_01.png)
> Caption: **Figure 1.** The three roles of mass: inertia (resisting a force), passive gravitational mass (responding to an external field) and active gravitational mass (producing a gravitational field). Only the third is the subject of this post.
> Alt text: Three panels. A square box with a horizontal arrow labelled F, a square in an external field arrow pointing down, and a square surrounded by inward and outward arrows.
> Source: Image by author.

## Pressure Also Gravitates

In Newton's theory, we need just one number at each point in space to describe the source of gravity: the mass density *ρ*. Newton's gravitational potential *Φ* obeys the Poisson equation:

$$
\nabla^2\Phi=4\pi G\rho
$$

The gravitational acceleration is the negative gradient of this potential. Einstein needs more. Not only how much energy is present, but also how it moves and how momentum is transported.

Imagine a small region of our box. Photons carry energy through its boundaries, but they also carry momentum. When a photon reflects from a mirror, its momentum changes and the mirror receives the opposite momentum change. Many such reflections produce radiation pressure. Pressure is therefore a measure of momentum transfer per unit area per unit time.

Even when there is no net flow of energy, as in a box of light in equilibrium, momentum is still transported in both directions. The pressure does not disappear.

Einstein collects this information in the stress-energy tensor. To see how it is organised, imagine first keeping just one spatial direction, *x*, and time. There are four entries: energy density, energy flux, momentum density and the flux of x-momentum in the x-direction (a normal stress). In units with time coordinate *ct*, the energy flux divided by *c* and momentum density multiplied by *c* have the same units as energy density.

![Stress-energy tensor in one spatial dimension](figure_02.png)
> Caption: **Figure 2.** A one-direction view of the stress-energy tensor. Oppositely moving photons can have zero net energy flux and momentum density while still producing a positive normal stress.
> Alt text: A two-by-two matrix with energy density, energy flux divided by c, momentum density multiplied by c, and normal stress.
> Source: Image by author.

In three spatial dimensions the tensor has four rows and four columns. The energy density *ε* sits in the time-time slot. Energy flux and momentum density fill the mixed slots. Normal stresses (pressures or tensions) sit on the spatial diagonal. Shear stresses describe momentum transported across a surface in a direction parallel to that surface.

![Stress-energy tensor](figure_03.png)
> Caption: **Figure 3.** Components of the stress-energy tensor in a local orthonormal frame. Heavy borders identify the four diagonal entries relevant to the static weak-field gravitational potential. The other entries also enter Einstein's equations.
> Alt text: A labelled four-by-four matrix with energy density, energy flux, momentum density, normal stresses and shear stresses, distinguished by labels, colour and borders.
> Source: Image by author.

Now we can look at Einstein's field equations:

$$
G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}
$$

The left-hand side describes spacetime curvature; the right-hand side describes energy, momentum and stresses. How do we recover Newton's equation from this?

Taking the trace of Einstein's equation and rearranging gives

$$
R_{\mu\nu}=\frac{8\pi G}{c^4}\left(T_{\mu\nu}-\frac{1}{2}g_{\mu\nu}T\right)
$$

Here *T* is the spacetime trace of the stress-energy tensor. With metric signature (−,+,+,+), in a local orthonormal frame it reads

$$
-\varepsilon+p_x+p_y+p_z
$$

with the normal stresses in the three spatial directions. In the static, weak-field limit, the time-time curvature component is approximately ∇²Φ/c². Substitution gives

$$
\nabla^2\Phi=4\pi G\,\frac{\varepsilon+p_x+p_y+p_z}{c^2}
$$

Compare this directly with Newton's equation. The equivalent mass density *ρ*ₑff now includes not only energy density divided by *c*², but also the three normal stresses. For isotropic pressure it becomes (*ε* + 3*p*)/c². The factor three counts the three spatial directions.

Tolman, Ehrenfest and Podolsky examined the gravitational field produced by light [1] in 1931. For ordinary matter under everyday conditions, the pressure contribution is negligible. For radiation, it is as large as the contribution from energy itself.

For the rest of our calculation we assume weak gravity, negligible gravitational self-interaction and stationary equilibrium before and after the conversion. The effective density above is not a general local mass density in arbitrary spacetimes.

## Turn Matter into Light

Let's do a thought experiment. Imagine a closed, reflecting spherical box containing matter and antimatter at nearly zero pressure. A distant observer monitors its gravitational attraction using a small test mass.

Now imagine converting the matter and antimatter entirely into trapped electromagnetic radiation. Nothing enters or leaves the box. Its total energy is conserved. But the light now exerts pressure on the walls. What will our observer measure?

First compare equal amounts of energy in matter and radiation, ignoring the container. Call that energy *E*. In the actual conversion the walls may also gain elastic energy, so the final radiation energy need not equal the initial matter energy. We will use *E* for the final radiation energy in the shell calculation and return to the total energy of the box afterwards.

For the matter, the integrated active mass is essentially *E*/c². For the radiation, the pressure is one third of the energy density, *p* = *ε*/3, for an isotropic photon gas, because the radiation's stress-energy tensor is traceless: −*ε* + 3*p* = 0. The integrated active mass is then

$$
M_{\mathrm{rad}}=\frac{E+3pV}{c^2}=\frac{2E}{c^2}
$$

where *V* is the box volume. Apparently, the same energy, held as light, contributes twice as much to gravity as the same energy held as matter.

This argument led Richard Chace Tolman (1881–1948) to state that disordered radiation in a fluid sphere contributes roughly twice as much to the gravitational field as the same energy in matter [2]. Charles W. Misner and Peter Putnam quote it as the starting point of their analysis in the paper "Active Gravitational Mass," published in 1959 [3].

> **Can an internal conversion increase the gravitational pull on a distant observer without adding any energy to the system?**

Our observer has not supplied any energy, yet our calculation seems to predict a stronger gravitational attraction. Before accepting that conclusion, look at what we left out: the box itself.

![Matter becomes radiation](figure_04.png)

> Caption: **Figure 4.** Comparing matter and radiation at equal contents energy, excluding the container. The radiation contributes twice the active mass of the same energy as matter, so the box as a whole seems to gain gravitational pull.
> Alt text: A circle of particles on the left, an arrow labelled Conversion, and a circle of wavy lines on the right. Labels below read Matter: E/c² and Radiation: 2E/c².
> Source: Image by author.

## The Container Carries Tension

The radiation pushes outward on the walls. The wall material develops tension, preventing the shell from expanding indefinitely. Model the container as a thin spherical shell of radius *R*, with radiation pressure *p* on its inside and tangential tension *τ* in the wall, measured as force per unit length.

Cut the shell along a plane through its centre and look at one hemisphere. The net upward force of the radiation pressure on the curved hemisphere equals the pressure times its projected cross-sectional area *πR²*. The wall tension acts along the rim, a length 2*πR*. Balance requires

$$
p\pi R^2=2\pi R\,\tau
$$

so that

$$
\tau=\frac{pR}{2}
$$

This is the familiar mechanical equilibrium condition for a thin spherical shell. So far, we have not needed general relativity at all.

![Pressure and wall tension](figure_05.png)

> Caption: **Figure 5.** Radiation pressure pushes the thin shell outward. The tangential tension in the wall balances the pressure. For a hemisphere, the pressure over the flat cross-section equals the tension along the rim.
> Alt text: A hemisphere with upward pressure resultant and downward rim forces; the equation gives tau equals pR over 2.
> Source: Image by author.

We have used nothing more than ordinary mechanics to calculate the tension. Einstein's equations now tell us that this very same tension has a gravitational consequence.

Return to the spatial part of the stress-energy tensor. Pressure is a positive normal stress; tension is a negative normal stress in our convention. Consider a small element of the spherical wall. Locally it has two independent tangential directions and one radial direction. The wall is stretched in both tangential directions.

![Two tangential stresses in a spherical cavity](figure_06.png)
> Caption: **Figure 6.** Outward radiation pressure and two independent tangential tensions on a local wall element. Double-headed arrows represent tension along the surface, not a net force on the element.
> Alt text: Three-dimensional spherical cavity with outward pressure arrows and an enlarged surface patch carrying two perpendicular double-headed tension arrows.
> Source: Image by author.

For a thin wall of thickness *h*, the tangential normal stresses are each −*τ*/*h*. The radial stress is negligible in the thin-shell limit. In local radial and tangential coordinates the spatial stress tensor is therefore approximately

$$
T^{\hat r\hat r}_{\rm wall}=0,\qquad T^{\hat\theta\hat\theta}_{\rm wall}=T^{\hat\phi\hat\phi}_{\rm wall}=-\frac{\tau}{h}.
$$

The spatial trace is −2*τ*/*h*. Integrating over the wall volume *Ah*, with *A* = 4π*R*², gives

$$
\int_{\rm wall}(p_r+p_\theta+p_\phi)\,dV=-2\tau A=-4\pi pR^3=-3pV=-E
$$

using *V* = 4π*R*³/3. The trace is independent of the orientation of our local axes. The two tangential tensions together contribute exactly the negative of the extra pressure term of the radiation.

## Wall Tension Cancels the Doubling

Add the contributions. The radiation gives +2*E*/c². The wall's stress gives −*E*/c². The wall's own energy adds its share. That energy is not zero, and it must be counted if it changes during the conversion. The total is

$$
M_{\mathrm{total}}=\frac{2E-E+E_{\mathrm{w}}}{c^2}=\frac{E+E_{\mathrm{w}}}{c^2}
$$

The extra factor has gone. The complete box gravitates according to its total energy, *E* + *E*₍w₎. Even if some of the original matter energy ends up as elastic energy in the walls rather than radiation, the total remains unchanged for an isolated system, to this order.

![Active mass accounting](figure_07.png)
> Caption: **Figure 7.** The active mass accounting for converting matter into radiation. The radiation adds twice the energy-equivalent mass. The wall's stress subtracts the same energy, so the net contribution shown is E/c². The wall’s own energy is not included in these bars.
> Alt text: Three bars. The first bar, hatched, rises to plus two E over c squared. The second bar, dotted and below the axis, falls to minus E over c squared. The third bar, solid, rises to plus one E over c squared.
> Source: Image by author.

Misner and Putnam resolved the paradox in 1959 [3]. Our spherical shell illustrates a more general result, known as the von Laue theorem: for a complete, isolated, stationary system with negligible gravitational self-interaction, stress-energy conservation implies 

$$
\int (T^{xx}+T^{yy}+T^{zz})\,dV=0.
$$

We chose a spherical box because it made the calculation easy. Nature does not require the box to be spherical. The integrated spatial stresses of the complete stationary system cancel. The positive pressure of the radiation must be balanced by stresses elsewhere in the system. Our distant observer measures the same leading gravitational attraction before and after conversion, even though the contributions from the contents and the walls have changed.

This does not require the stresses to cancel at every point. Nor does it imply that they cancel instantaneously during the conversion. For suitable bounded, time-dependent systems, an analogous cancellation holds under time averaging when the boundary terms vanish. Here we only need the two equilibrium states.

## What the Result Means

Pressure gravitates. The cancellation of the integrated contribution does not mean the interior is unaffected. The stresses inside the box still curve spacetime; what the integral shows is that the leading, monopole gravitational field measured by a distant observer is set by the total energy of the complete system.

Birkhoff’s theorem takes us beyond the weak-field approximation: every spherically symmetric vacuum solution of Einstein’s equations (with zero cosmological constant) is locally a Schwarzschild solution [4]. In particular, a spherical vacuum exterior is static wherever its Schwarzschild time direction is timelike, even if the matter inside moves radially. If two spherical boxes have the same total gravitational mass, their vacuum exterior geometries are identical, even if their interiors differ. In strong gravity, that mass corresponds to the total energy measured at infinity, including gravitational binding effects, rather than a simple sum of local energies.

> **The total energy determines the gravitational mass of the complete system. But to understand how that result emerges from Einstein's equations, we must account for both the radiation and the stresses that confine it.**

## What If We Remove the Box?

From our thought experiment we can conclude that the container holding the radiation has to be included in the description of the system. We need to account for the tension created by the radiation pressure to get to the right value of the active mass. 

But could we also imagine a way to confine light without a material container?

Imagine a small amount of radiation distributed over circular photon orbits around a non-rotating black hole. These circular orbits are unstable, but imagine the idealised configuration for a moment. No mirrors, no material walls, no mechanical tension. Spacetime itself guides the light.

The radiation still carries energy. It still transports momentum and has stresses. But there is no material container to compensate for their gravitational contribution.

Where has the missing half of the story gone?

That is a question for another post.

## References

1. R. C. Tolman, P. Ehrenfest and B. Podolsky, "On the Gravitational Field Produced by Light," *Physical Review* 37, 602 (1931). https://doi.org/10.1103/PhysRev.37.602
2. R. C. Tolman, *Relativity, Thermodynamics and Cosmology* (Clarendon Press, 1934), p. 272. [Original passage cited by Misner and Putnam; checked against their 1959 paper, not Tolman’s book.]
3. C. W. Misner and P. Putnam, "Active Gravitational Mass," *Physical Review* 116, 1045 (1959). https://doi.org/10.1103/PhysRev.116.1045
4. D. Tong, *General Relativity* lecture notes, §6.1.1. https://www.damtp.cam.ac.uk/user/tong/gr.html
