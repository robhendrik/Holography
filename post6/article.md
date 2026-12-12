The Einstein tensor, Gμν, describes aspects of the local curvature of spacetime, while the stress-energy tensor, Tμν, describes the local distribution and transport of energy and momentum.The Einstein tensor, Gμν, describes aspects of the local curvature of spacetime, while the stress-energy tensor, Tμν, describes the local distribution and transport of energy and momentum.The Einstein tensor, Gμν, describes aspects of the local curvature of spacetime, while the stress-energy tensor, Tμν, describes the local distribution and transport of energy and momentum.<!--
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
> Caption: **Radiation pressure pushes outward on the spherical cavity, while tension acts along its surface. Both contribute to gravity, but with opposite signs.**
> Alt text: A translucent, glass-like sphere against a dark background. Cyan arrows point radially outward, representing radiation pressure. Amber double-headed arrows follow the curved surface in two perpendicular directions, representing tangential wall tension.
> Source: Image by author, created using Python and PyVista.


Light has inertia and weight. Trap light with energy *E* inside a box, and the mass of the box increases by *E*/c². We feel it when we accelerate the box, and we see it when we put the box on a scale.

So, we know how light responds to external forces and to gravity. But how much gravity does the light itself produce?

We will see that looking at the radiation in isolation gives a surprising answer. The box around it turns out to play a crucial role.

## Three Roles of Mass

Mass does three different jobs. It resists acceleration, which is *inertial mass*. It responds to gravity, which is *passive gravitational mass*. And it produces gravity, which is *active gravitational mass*.

In Newtonian gravity, we normally assign the same numerical value to all three masses. Yet they describe different things. Why should the property that makes an object resist acceleration also determine how strongly it attracts another object?

Einstein made the equivalence of inertial and passive gravitational mass a starting point for general relativity. But his theory also changed our understanding of the third role: what produces gravity in the first place?

![Three roles of mass](figure_01.png)
> Caption: **Figure 1.** The three roles of mass: inertia (resisting a force), passive gravitational mass (responding to an external field) and active gravitational mass (producing a gravitational field). 
> Alt text: Three panels. A square box with a horizontal arrow labelled F, a square in an external field arrow pointing down, and a square surrounded by inward and outward arrows.
> Source: Image by author.

## Pressure Also Gravitates

In Newton's theory, gravity needs one number at each point: the mass density *ρ*. The gravitational potential *Φ* obeys the Poisson equation

$$
\nabla^2\Phi=4\pi G\rho
$$

where *ρ* is the only source. The acceleration is the negative gradient of this potential.

Einstein's theory asks more of the source. Energy density alone is not enough, because the field equations couple curvature to the full stress-energy tensor:

$$
G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}
$$
The Einstein tensor, Gμν, describes aspects of the local curvature of spacetime, while the stress-energy tensor, Tμν, describes the local distribution and transport of energy and momentum.

Energy flux, momentum density, pressure and stresses all enter stress-energy tensor. Pressure is a flux of momentum. Picture an imaginary plane inside the box, perpendicular to the x-axis. The stress component Tˣˣ measures how much x-momentum crosses this plane per unit area per unit time. A photon moving to the right carries positive x-momentum to the right. A photon moving to the left carries negative x-momentum to the left. For the momentum balance, these two have the same effect: the region on the right gains x-momentum in both cases. So the two contributions add.

Energy behaves differently. The right-moving photon carries energy to the right, and the left-moving photon carries energy to the left. With equal numbers moving each way, the energy flows cancel. That is why a photon gas moving equally in all directions has no net energy flux and no momentum density, but it still has a positive pressure.

At a wall, this momentum flux becomes a force. Each reflected photon reverses its momentum and gives the wall twice the momentum it carried. Adding these transfers per unit area per unit time gives the radiation pressure.

![Stress-energy tensor in one spatial dimension](figure_02.png)
> Caption: **Figure 2.** A view of the stress-energy tensor with only one spatial dimension. Oppositely moving photons can have zero net energy flux and momentum density while still producing a positive normal stress.
> Alt text: A two-by-two matrix with energy density, energy flux divided by c, momentum density multiplied by c, and normal stress.
> Source: Image by author.

With three spatial dimensions the stress-energy tensor has four rows and four columns. The energy density *ε* sits in the time-time slot. Energy flux and momentum density fill the mixed slots. Normal stresses (pressures or tensions) sit on the spatial diagonal. Shear stresses describe momentum transported across a surface in a direction parallel to that surface.

![Stress-energy tensor](figure_03.png)
> Caption: **Figure 3.** Components of the stress-energy tensor in a local orthonormal frame. Heavy borders identify the four diagonal entries relevant to the static weak-field gravitational potential. The other entries also enter Einstein's equations.
> Alt text: A labelled four-by-four matrix with energy density, energy flux, momentum density, normal stresses and shear stresses, distinguished by labels, colour and borders.
> Source: Image by author.

In the static, weak-field limit, Newton's gravitational potential Φ is directly related to the time-time component of the Ricci curvature tensor:

$$
R_{00}\approx\frac{\nabla^2\Phi}{c^2}
$$

We might therefore expect that we only need the time-time component of the stress-energy tensor, the energy density.

But there is a subtlety. Einstein's equations contain the Einstein tensor, not the Ricci tensor. The difference between the two involves the Ricci scalar, which combines curvature contributions from both time and space.

When we rewrite Einstein's equations to isolate R₀₀, something interesting happens: the spatial components of the stress-energy tensor enter the equation for the gravitational potential.

We recover Newton's familiar equation,

$$
\nabla^2\Phi=4\pi G\rho_{\mathrm{eff}}
$$

but with a new effective mass density:

$$
\rho_{\mathrm{eff}}=\frac{\varepsilon+p_x+p_y+p_z}{c^2}
$$

Energy density is no longer the only source. Pressure and tension in all three spatial directions contribute as well.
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

using *V* = 4π*R*³/3. The trace is independent of the orientation of our local axes. 

Notice something interesting here. We are integrating the tension over a surface, yet the result scales with the volume. Two factors of R come from the surface area. The third comes from the curvature of the shell: the larger the sphere, the greater the tangential tension needed to counteract the same radial pressure. It is this geometric relationship that allows the stresses on the surface to compensate for the pressure throughout the volume.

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

Pressure gravitates. The cancellation of the integrated contribution does not mean that the interior is unaffected. The radiation pressure and the tension in the walls still contribute to the curvature of spacetime. But for a distant observer, the leading contribution to the gravitational field remains unchanged.

So, can an observer outside our spherical box tell whether it contains matter or radiation by measuring its gravitational field? And is our conclusion limited to weak gravity?

General relativity gives us a remarkably powerful answer through Birkhoff's theorem [4]. The theorem states that any spherically symmetric vacuum solution of Einstein's equations, with zero cosmological constant, is locally described by the Schwarzschild solution. The geometry outside our spherical box is therefore characterized by a single parameter: its gravitational mass.

As long as we preserve spherical symmetry and the total gravitational mass, the observer outside the box cannot distinguish between matter and radiation by measuring the exterior gravitational field. This holds even in strong gravity, where the gravitational mass corresponds to the total energy measured at infinity, including gravitational binding effects.

The distribution of energy and stresses inside the box has changed, but the spacetime geometry outside has not.

> **The total energy determines the gravitational mass of the complete system. But to understand how that result emerges from Einstein's equations, we must account for both the radiation and the stresses that confine it.**

## Could Light Do Without a Box?

Our calculation needed the container. The question now is whether light could be confined without one.

Ordinary Maxwell theory in flat spacetime does not give a stationary, localised, finite-energy configuration of light alone. Drawing photon paths that close on themselves does not supply the force that keeps them closed. Gravity is the only other ingredient, and its self-interaction can, in principle, hold field energy together. Wheeler named such objects geons in 1955 [5]. Whether any of them is stable is still disputed, so we do not yet know whether light can confine itself.

## References

1. R. C. Tolman, P. Ehrenfest and B. Podolsky, "On the Gravitational Field Produced by Light," *Physical Review* 37, 602 (1931). https://doi.org/10.1103/PhysRev.37.602
2. R. C. Tolman, *Relativity, Thermodynamics and Cosmology* (Clarendon Press, 1934), p. 272. [Original passage cited by Misner and Putnam; checked against their 1959 paper, not Tolman’s book.]
3. C. W. Misner and P. Putnam, "Active Gravitational Mass," *Physical Review* 116, 1045 (1959). https://doi.org/10.1103/PhysRev.116.1045
4. D. Tong, *General Relativity* lecture notes, §6.1.1. https://www.damtp.cam.ac.uk/user/tong/gr.html
5. J. A. Wheeler, "Geons," *Physical Review* 97, 511 (1955). https://doi.org/10.1103/PhysRev.97.511
