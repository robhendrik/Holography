<!--
ARTICLE — MEDIUM PUBLISHING METADATA (not article prose)
Status: DRAFT (working draft, not reviewed, not approved)
Revision: 2026-12-08 — first draft from approved Gate A plan (outline revision 3)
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

A box of light weighs what its energy says it weighs. Put a pulse of light into a mirrored box and the balance reads E/c² more than before. Inertia follows the energy directly, and so does the weight of the box on Earth. Gravity looks like it should follow the same rule.

It doesn't quite, once pressure enters the picture.

## Three Roles of Mass

Mass does three different jobs. It resists acceleration, which is inertial mass. It responds to gravity, which is passive gravitational mass. And it sources gravity, which is active gravitational mass.

In Newtonian gravity these three roles never separate. The equation ∇²Φ = 4πGρ uses a single density for the source and for the response, so the distinction is invisible. Relativity makes it visible. The source of gravity is no longer just energy, and the question becomes whether a box of light sources the same distant field as a box of matter with the same energy.

![Three roles of mass](01_three_masses.png)
> Caption: **Figure 1.** The three roles of mass: inertia (resisting a force), passive gravitational mass (responding to an external field) and active gravitational mass (sourcing a field). Only the third is the subject of this post.
> Alt text: Three panels. A square box with a horizontal arrow labelled F, a square in an external field arrow pointing down, and a square surrounded by inward and outward arrows.
> Source: Image by author.

## Pressure Also Gravitates

Einstein's equations relate spacetime curvature to the full stress-energy tensor, not to energy density alone:

$$
G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}
$$

The tensor has four kinds of entry. The energy density *ε* sits in the time-time slot. Energy flux and momentum density fill the mixed slots. Normal stresses, which are pressures and tensions, sit on the spatial diagonal. Shear stresses fill the off-diagonal spatial slots.

![Stress-energy tensor](02_tensor.png)
> Caption: **Figure 2.** The stress-energy tensor in a local frame. The energy density, the normal stresses and the shear stresses are the components that matter for the active mass of a static, weak-field source.
> Alt text: A four-by-four bracketed matrix with rows and columns labelled 0, x, y and z. Diagonal cells for energy density and normal stresses are shaded grey; off-diagonal cells are patterned by type.
> Source: Image by author.

For a static, weak-field source, the density that sources gravity is

$$
\frac{\varepsilon+p_x+p_y+p_z}{c^2}
$$

For isotropic pressure this becomes (*ε* + 3*p*)/c². The factor three counts the three spatial directions in which the pressure acts.

Tolman, Ehrenfest and Podolsky wrote the same structure in 1931. Their weak-field mass of a perfect-fluid sphere is

$$
m=\int(\rho_{00}+3p_0)\,e^{\nu/2}\,dV_0
$$

where the integral runs over the proper volume of the sphere [1]. The pressure term is there, and it is not small for radiation.

This is a weak-field, static result. It is not a general local mass density for arbitrary dynamical or strongly gravitating spacetimes.

## Turn Matter into Light

Take a closed, reflecting box containing matter at nearly zero pressure. Let the matter annihilate, so that its rest energy becomes trapped radiation. Compare the two states at the same total energy *E*.

For the matter, the integrated active mass is essentially *E*/c². For the radiation, the pressure is one third of the energy density, *p* = *ε*/3, because the radiation's stress tensor is traceless. The integrated active mass is then

$$
M_{\mathrm{rad}}=\frac{E+3pV}{c^2}=\frac{2E}{c^2}
$$

where *V* is the box volume. The same energy, held as light, pulls twice as hard as the same energy held as matter.

Tolman's statement of this result is that disordered radiation in a fluid sphere contributes roughly twice as much to the gravitational field as the same energy in matter [2]. Misner and Putnam quote it as the starting point of their analysis [3].

Now the question is sharp. Can an internal conversion increase the gravitational pull on a distant observer without adding any energy to the system? The factor of two belongs to the radiation alone. The box as a whole still has to be accounted for.

![Matter becomes radiation](03_tolman.png)
> Caption: **Figure 3.** Converting matter to radiation at fixed total energy. The radiation contributes twice the active mass of the same energy as matter, so the box as a whole seems to gain gravitational pull.
> Alt text: A circle of particles on the left, an arrow labelled Conversion, and a circle of wavy lines on the right. Labels below read Matter: E/c² and Radiation: 2E/c².
> Source: Image by author.

## The Container Carries Tension

The radiation pushes outward on the walls. The walls cannot stay at rest unless something pulls back on them. Model the container as a thin spherical shell of radius *R*, with radiation pressure *p* on its inside and tangential tension *τ* in the wall, measured as force per unit length.

Cut the shell along a plane through its centre and look at one hemisphere. The pressure pushes out across the flat cross-section of area *πR²*. The wall tension acts along the rim, a length 2*πR*. Balance requires

$$
p\pi R^2=2\pi R\,\tau
$$

so that

$$
\tau=\frac{pR}{2}
$$

This is the hoop-stress balance for a thin shell. It is our own illustration of the force balance, not a calculation taken from the literature.

![Pressure and wall tension](04_shell.png)
> Caption: **Figure 4.** Radiation pressure pushes the thin shell outward. The tangential tension in the wall balances the pressure. For a hemisphere, the pressure over the flat cross-section equals the tension along the rim.
> Alt text: A circle with solid arrows pointing outward showing pressure, and dashed arrows along the rim showing tangential tension. The label reads tau equals pR over 2.
> Source: Image by author.

The wall's tension also enters the active mass. Its two tangential components, each acting over the shell area *A* = 4π*R*², contribute to the integrated stress trace

$$
-2\tau A=-4\pi pR^3=-3pV=-E
$$

using *V* = 4π*R*³/3. For the radiation this is exactly the extra *E* in the radiation term. The tension cancels it.

## Wall Tension Cancels the Doubling

Add the contributions. The radiation gives +2*E*/c². The wall's stress gives −*E*/c². The wall's own energy adds its share. That energy is not zero, and it must be counted if it changes during the conversion. The total is

$$
M_{\mathrm{total}}=\frac{2E-E+E_{\mathrm{w}}}{c^2}=\frac{E+E_{\mathrm{w}}}{c^2}
$$

The extra factor has gone. Converting matter into radiation leaves the gravitational pull of the complete box unchanged, to this order.

![Active mass accounting](05_balance.png)
> Caption: **Figure 5.** The active mass accounting for converting matter into radiation. The radiation adds twice the energy-equivalent mass. The wall's stress subtracts the same energy, so the net is the energy of the system.
> Alt text: Three bars. The first bar, hatched, rises to plus two E over c squared. The second bar, dotted and below the axis, falls to minus E over c squared. The third bar, solid, rises to plus one E over c squared.
> Source: Image by author.

Misner and Putnam showed this in 1959 for a quasi-static, isolated system in the weak-self-gravity limit. In that regime the integrated spatial stress of the whole system vanishes, so the walls compensate exactly the increase Tolman had identified [3]. The shell calculation above is a concrete instance of that identity, not a separate proof.

The cancellation depends on the system being quasi-static. If the box is changing, the time-averaged argument carries the result. The result is therefore a statement about equilibrium states at equal total energy.

## What the Result Means

Pressure gravitates. The cancellation of the integrated contribution does not mean the interior is unaffected. The stresses inside the box still curve spacetime; what the integral shows is that the net pull on a distant observer is set by the total energy of the complete system.

Outside a spherical object, the exterior spacetime is fixed by the total mass. Birkhoff's theorem says the exterior is Schwarzschild with a mass parameter set by that total [4]. A radiation box and a matter box with the same total energy therefore produce the same field outside, even though their interiors differ.

The lesson is that the container is part of the source. One cannot compute the gravity of confined light by counting its energy alone, and one cannot ignore the stresses needed to hold it in place.

That also raises the next question. The radiation's own gravity was negligible here, which is why the weak-field calculation worked. Add more radiation and that stops being true. At what point does the weak-field description fail, and what happens when a box of light is heavy enough to affect its own container?

## References

1. R. C. Tolman, P. Ehrenfest and B. Podolsky, "On the Gravitational Field Produced by Light," *Physical Review* 37, 602 (1931). https://doi.org/10.1103/PhysRev.37.602
2. R. C. Tolman, *Relativity, Thermodynamics and Cosmology* (Clarendon Press, 1934), p. 272. [Quoted through reference 3; original wording not checked.]
3. C. W. Misner and P. Putnam, "Active Gravitational Mass," *Physical Review* 116, 1045 (1959). https://doi.org/10.1103/PhysRev.116.1045
4. D. Tong, *General Relativity* lecture notes, §4.6.2 and §6.1.1. https://www.damtp.cam.ac.uk/user/tong/gr.html
