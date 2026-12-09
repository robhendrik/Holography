<!--
ARTICLE — MEDIUM PUBLISHING METADATA (not article prose)
Status: DRAFT (working draft, not reviewed, not approved)
Revision: 2026-12-08 — second draft — scientific and narrative revision; pending author approval
Medium title: Light That Warps Spacetime
Medium subtitle: Pressure gravitates, so what keeps a box of light from doubling its pull?
Medium topics (choose up to five): Physics; General Relativity; Science
SEO title: Light That Warps Spacetime: Pressure, Tension and the Gravity of a Box of Light
SEO description: A box of light seems to gravitate twice as strongly as its energy. The container's wall tension cancels the extra pull.
Suggested preview title: Light That Warps Spacetime
Suggested preview subtitle: Why the container matters for the gravity of light
Publication: Science Spectrum (select at publishing time, if approved)
Canonical URL:
Featured image: [not yet produced — open item]
Suggested excerpt: Converting matter into trapped radiation seems to double its gravitational pull. The walls that hold the radiation in place account for the difference.
-->

# Light That Warps Spacetime
### Pressure gravitates, so what keeps a box of light from doubling its pull?
<-- improve subtitle closer to central arc --> 

Light has inertia and weight. Enclose light with energy *E* into a box, and the mass of the box increases by *E*/c². We feel it when we accelerate the box, and we see it when we put the box on a scale.

So, we know how light responds to external forces and to gravity. But how much gravity does the light itself produce?

We will see that we cannot answer this question by looking at the radiation in isolation, the box around it plays a crucial role.

## Three Roles of Mass

Mass does three different jobs. It resists acceleration, which is *inertial mass*. It responds to gravity, which is *passive gravitational mass*. And it sources gravity, which is *active gravitational mass*.

In Newtonian gravity, we normally assign the same numerical value to all three masses. Yet they describe different things. Why should the property that makes an object resist acceleration also determine how strongly it attracts another object?

Einstein made the equivalence of inertial and passive gravitational mass a starting point for general relativity. But his theory also changed our understanding of the third role: what produces gravity in the first place?

![Three roles of mass](01_three_masses.png)
<-- change the arrows in the image and make them more clear. 'Sourcing' is a strange word -->
> Caption: **Figure 1.** The three roles of mass: inertia (resisting a force), passive gravitational mass (responding to an external field) and active gravitational mass (sourcing a field). Only the third is the subject of this post.
> Alt text: Three panels. A square box with a horizontal arrow labelled F, a square in an external field arrow pointing down, and a square surrounded by inward and outward arrows.
> Source: Image by author.

## Pressure Also Gravitates

In Newton's theory, we need just one number at each point in space to describe the source of gravity: the mass density. 
<-- add formula with rho --> 
Einstein needs more. Not only how much energy is present, but also how it moves, how momentum is transported, and how neighbouring parts of a material push or pull on one another.

These quantities are collected in a four-by-four matrix called the stress-energy tensor. Einstein's equations relate this tensor to spacetime curvature:

$$
G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}
$$
<-- needs more time, explain tensor first and then field equation -->
The tensor has four kinds of entry. The energy density *ε* sits in the time-time slot. Energy flux and momentum density fill the mixed slots. Normal stresses, which are pressures and tensions, sit on the spatial diagonal. Shear stresses fill the off-diagonal spatial slots.

![Stress-energy tensor](02_tensor.png)
<-- Make this colored and more friendly to look at, it shoudl be inviting. Shoudl we add a picture for the tensor with one spatial dimension> To be considered. -->
> Caption: **Figure 2.** The stress-energy tensor in a local frame. The energy density and the three diagonal spatial stresses determine the active mass density in the static, weak-field approximation used here. The other entries also enter Einstein’s equations.
> Alt text: A four-by-four bracketed matrix with rows and columns labelled 0, x, y and z. Diagonal cells for energy density and normal stresses are shaded grey; off-diagonal cells are patterned by type.
> Source: Image by author.

For a static source in weak gravity, the effective mass density sourcing the Newtonian-like gravitational potential is

$$
\frac{\varepsilon+p_x+p_y+p_z}{c^2}
$$

<-- compare to rho, what would an equivalent rho be -->
For isotropic pressure this becomes (*ε* + 3*p*)/c². The factor three counts the three spatial directions in which the pressure acts.

Tolman, Ehrenfest and Podolsky examined the gravitational field produced by light [1] in 1931. For ordinary matter under everyday conditions, the pressure contribution is negligible. For radiation, it is as large as the contribution from energy itself.

This is a weak-field, static result. It is not a general local mass density for arbitrary dynamical or strongly gravitating spacetimes.

## Turn Matter into Light
<-- more time on paradox -->
Let's do a thought experiment to clarify how the pressure component as source of gravity plays a a role. We start with a closed, reflecting box containing matter and antimatter at nearly zero pressure. The resulting gravity from the content of the box relates to the energy alone. Now, convert matter and antimatter entirely into trapped electromagnetic radiation. The energy of that radiation will be the energy of the original matter (the total energy is conserved). The radiation does create a pressure on the walls of the box. Does this mean that the gravitational pull from the content of the box has increased?

Let *E* denote the energy of the contents in either state. To isolate the apparent paradox, first compare the contributions of matter and radiation at equal contents energy. We will account for the energy of the walls separately.

For the matter, the integrated active mass is essentially *E*/c². For the radiation, the pressure is one third of the energy density, *p* = *ε*/3, for an isotropic photon gas, because the radiation's stress-energy tensor is traceless. The integrated active mass is then

$$
M_{\mathrm{rad}}=\frac{E+3pV}{c^2}=\frac{2E}{c^2}
$$

where *V* is the box volume. Apparently, the same energy, held as light, contributes twice as much to gravity as the same energy held as matter.

This argument led Richard Chace Tolman (1881–1948) to state that disordered radiation in a fluid sphere contributes roughly twice as much to the gravitational field as the same energy in matter [2]. Charles W. Misner and Peter Putnam quote it as the starting point of their analysis in the paper "Active Gravitational Mass," published in 1959[3].

> **Can an internal conversion increase the gravitational pull on a distant observer without adding any energy to the system?**

The factor of two we found belongs to the radiation alone. The box is not included. Let's see what impact that has on the apparent paradox.

![Matter becomes radiation](03_tolman.png)
<-- emphasize paradox-->
> Caption: **Figure 3.** Comparing matter and radiation at equal contents energy, excluding the container. The radiation contributes twice the active mass of the same energy as matter, so the box as a whole seems to gain gravitational pull.
> Alt text: A circle of particles on the left, an arrow labelled Conversion, and a circle of wavy lines on the right. Labels below read Matter: E/c² and Radiation: 2E/c².
> Source: Image by author.

## The Container Carries Tension

The radiation pushes outward on the walls. The walls cannot stay at rest unless something pulls back on them. Model the container as a thin spherical shell of radius *R*, with radiation pressure *p* on its inside and tangential tension *τ* in the wall, measured as force per unit length.

Cut the shell along a plane through its centre and look at one hemisphere. The net upward force of the radiation pressure on the curved hemisphere equals the pressure times its projected cross-sectional area *πR²*. The wall tension acts along the rim, a length 2*πR*. Balance requires

$$
p\pi R^2=2\pi R\,\tau
$$

so that

$$
\tau=\frac{pR}{2}
$$

This is the familiar mechanical equilibrium condition for a thin spherical shell. So far, we have not needed general relativity at all.

![Pressure and wall tension](04_shell.png)
<-- double sided arrows to indicate wall stress -->
> Caption: **Figure 4.** Radiation pressure pushes the thin shell outward. The tangential tension in the wall balances the pressure. For a hemisphere, the pressure over the flat cross-section equals the tension along the rim.
> Alt text: A circle with solid arrows pointing outward showing pressure, and dashed arrows along the rim showing tangential tension. The label reads tau equals pR over 2.
> Source: Image by author.

Now comes the crucial step. Pressure is a positive normal stress; tension is a negative normal stress. Both enter the gravitational source, but with opposite signs.

The wall's tension also enters the active mass. Its two tangential components, each acting over the shell area *A* = 4π*R*², contribute to the integrated stress trace
<-- use the tensor to make this argument -->
$$
-2\tau A=-4\pi pR^3=-3pV=-E
$$

using *V* = 4π*R*³/3. For the radiation this is exactly the extra *E* in the radiation term. The tension cancels it.

## Wall Tension Cancels the Doubling

Add the contributions. The radiation gives +2*E*/c². The wall's stress gives −*E*/c². The wall's own energy adds its share. That energy is not zero, and it must be counted if it changes during the conversion. The total is

$$
M_{\mathrm{total}}=\frac{2E-E+E_{\mathrm{w}}}{c^2}=\frac{E+E_{\mathrm{w}}}{c^2}
$$

The extra factor has gone. The complete box gravitates according to its total energy, *E* + *E*₍w₎. Even if some of the original matter energy ends up as elastic energy in the walls rather than radiation, the total remains unchanged for an isolated system, to this order.

![Active mass accounting](05_balance.png)
> Caption: **Figure 5.** The active mass accounting for converting matter into radiation. The radiation adds twice the energy-equivalent mass. The wall's stress subtracts the same energy, so the net contribution shown is E/c². The wall’s own energy is not included in these bars.
> Alt text: Three bars. The first bar, hatched, rises to plus two E over c squared. The second bar, dotted and below the axis, falls to minus E over c squared. The third bar, solid, rises to plus one E over c squared.
> Source: Image by author.

Our spherical shell illustrates a more general result: for a complete, isolated, stationary system with negligible gravitational self-interaction, stress-energy conservation implies <-- shoudl we not make the point that an external observer (under the right limits) cannot feel whether there is still matter, or whether it has converted to radiation, for the components (radiation/box) it changes, but for the total system it remains the same -->

$$
\int (T^{xx}+T^{yy}+T^{zz})\,dV=0.
$$

We chose a spherical box because it made the calculation easy. Nature does not require the box to be spherical. The integrated spatial stresses of the complete stationary system cancel. The positive pressure of the radiation must be balanced by stresses elsewhere in the system.

This does not require the stresses to cancel at every point. Nor does it imply that they cancel instantaneously during the conversion. For suitable bounded, time-dependent systems, an analogous cancellation holds under time averaging when the boundary terms vanish. Here we only need the two equilibrium states.

## What the Result Means

Pressure gravitates. The cancellation of the integrated contribution does not mean the interior is unaffected. The stresses inside the box still curve spacetime; what the integral shows is that the net pull on a distant observer is set by the total energy of the complete system.
<-- formulate Birkhoff’s theorem exactlt, what is it? -->
Birkhoff’s theorem takes us beyond the weak-field approximation. The spherically symmetric vacuum exterior is Schwarzschild, characterized by a single mass parameter [4]. If two spherical boxes have the same total gravitational mass, their vacuum exterior geometries are identical, even if their interiors differ. In strong gravity, that mass corresponds to the total energy measured at infinity, including gravitational binding effects, rather than a simple sum of local energies.

> **The total energy determines the gravitational mass of the complete system. But to understand how that result emerges from Einstein's equations, we must account for both the radiation and the stresses that confine it.**

## What If We Remove the Box?

From our thought experiment we can conclude that the container holding the radiation has to be included in the description of the system. We need to account for the tension created by the radiation pressure to get to the right value of the active mass. 

But could we also imagine a way to contain light, without and encapsulating container?

Imagine a small amount of radiation distributed over circular photon orbits around a non-rotating black hole. No mirrors, no material walls, no mechanical tension. Spacetime itself guides the light.

The radiation still carries energy. It still transports momentum and has stresses. But there is no material container to compensate for their gravitational contribution.

Where has the missing half of the story gone?

That is a question for another post.

## References

1. R. C. Tolman, P. Ehrenfest and B. Podolsky, "On the Gravitational Field Produced by Light," *Physical Review* 37, 602 (1931). https://doi.org/10.1103/PhysRev.37.602
2. R. C. Tolman, *Relativity, Thermodynamics and Cosmology* (Clarendon Press, 1934), p. 272. [Quoted through reference 3; original wording not checked.]
3. C. W. Misner and P. Putnam, "Active Gravitational Mass," *Physical Review* 116, 1045 (1959). https://doi.org/10.1103/PhysRev.116.1045
4. D. Tong, *General Relativity* lecture notes, §6.1.1. https://www.damtp.cam.ac.uk/user/tong/gr.html
