## Numerical check of the Landau levels and edge states on the lattice {#sec-4-11 number="4.11"}

Do electrons on a lattice in a magnetic field have the Landau levels of the continuum? We will now see that a ribbon of the square lattice gives the equally spaced levels of parabolic electrons. A ribbon of the honeycomb lattice gives the $\sqrt{B}$ levels of Dirac electrons, and both have their edge branches. Then we build the ladder operators from the kinetic momentum $\boldsymbol\pi=\mathbf p-\mathbf A$. They give the oscillator [(4.8)](#eq-4-8) in any gauge, so the Landau levels do not come from the choice of the Landau gauge.

::: {.recall eq="4.4 4.6 4.7"}
The first equation is the Peierls substitution of Section [4.7](#sec-4-7), which puts the field on a lattice as a phase of each hopping $t_{ij}$ between the sites $\mathbf R_j$ and $\mathbf R_i$. The other two are the Landau levels of the continuum, for Schrödinger electrons with the cyclotron frequency $\omega_c=B/m$, from Section [4.9](#sec-4-9), and for Dirac electrons with the velocity $v_F$, from Section [4.10](#sec-4-10).
:::

We now check the continuum results on tight-binding lattices. The bulk Landau levels and the edge states of Section [4.5](#sec-4-5) then appear together in a single calculation. We take a ribbon of a square lattice with a finite width. The band bottom of this lattice is parabolic, so it plays the role of the Schrödinger 2DEG. We add a uniform orbital field with the Peierls substitution [(4.4)](#eq-4-4). We put the chemical potential near the bottom of the band, so that the lattice model describes a dilute electron gas that is almost free.

The band structure that we obtain shows what the continuum calculation predicted. There is a set of flat bulk bands, the Landau levels, together with dispersive edge bands. One branch is localized at each edge of the ribbon, and the two propagate in opposite directions, which is the chiral pair of Section [4.5](#sec-4-5).

Then we repeat the same construction on an armchair ribbon of the honeycomb lattice, where the low-energy physics is a real Dirac equation at the $K$ and $K'$ points. We obtain the $\sqrt{B}$ Landau levels of Section [4.10](#sec-4-10), together with their own chiral edge states. The level at zero energy is the one that only Dirac electrons have. The notebook box of Section [4.10](#sec-4-10) asks you to build both ribbons yourself, for example with the width `N = 30` of its Core cells.

The two ribbons computed with pyqula are in [](#sch:s04:lattice_ribbons). On the square lattice the lowest levels are at $-3.88\,t$, $-3.63\,t$ and $-3.40\,t$, just below the ones of the continuum, whose spacing is $\hbar\omega_c=0.25\,t$. On the honeycomb lattice they are at $0$, $\pm0.37\,t$ and $\pm0.52\,t$, close to $0$ and $\pm\sqrt{|n|}\,E_1$ with $E_1=0.38\,t$.

![The spectrum of the quantum Hall ribbon, as the numerical check of the continuum result. This panel is computed in the continuum with hard walls. The flat bulk levels are the equally spaced Landau levels of Section [4.9](#sec-4-9). The branches that bend up near the walls and cross the chemical potential are the edge states of Section [4.5](#sec-4-5). The ribbon of the notebook gives the same picture on the lattice.](figures/s04f01_ribbon.svg){panel="a" alt="Flat Landau levels of a ribbon with the edge branches that bend up and cross the gap."}

![The bands of two ribbons in a magnetic field. (a) The square lattice, $40$ sites wide, with the flux $0.02$ per plaquette. (b) The honeycomb lattice with armchair edges, $51$ bond lengths wide, with the flux $0.005$ per unit area. The fluxes are in units of $h/e$ and the lengths in units of the bond. The momentum $k$ along the ribbon, whose period is $a$, plays the role of $k_y$. The color is the position across the ribbon. The dashed lines are the levels [(4.6)](#eq-4-6) and [(4.7)](#eq-4-7) of the continuum. Look at the gap above the lowest level of (a), and at the middle of the gap above zero energy in (b), where one branch crosses at each edge.](figures/web/session04/lattice_ribbons.svg){#sch:s04:lattice_ribbons alt="Two ribbon spectra against the momentum along the ribbon, with flat levels on dashed lines and branches that bend away at the two ends of each level, blue at one edge and red at the other, and a flat level at zero energy in the honeycomb ribbon." script="g3_ribbons_in_field.py"}

::: quiz
In a ribbon, a Landau level bends up near a wall. The guiding center of the state is $x_0=\hbar k_y/B$. Why does the energy grow when $x_0$ comes close to the wall?

- [x] The wall squeezes the state and raises its kinetic energy.

    This is true. The wall cuts the oscillator well, so a state with the guiding center at the wall has part of its wavefunction removed. A squeezed wavefunction has a larger kinetic energy, and this is what gives the dispersive edge branches.

    ![The lowest level of the oscillator of one $k_y$ with a hard wall at $x=0$, with the energy in units of $\hbar\omega_c$ and the position in units of $\ell_B$. The energy grows from $0.50$ to $0.73$ and to $1.50$ as the center $x_0$ of the well goes from $3\,\ell_B$ to $\ell_B$ and to the wall.](figures/web/session04/wall_squeeze.svg){alt="Three oscillator wells with a wall at the left, the wavefunction squeezed against the wall as the center of the well comes closer, and the energy of the level growing."}

- [ ] The wall adds a magnetic field.

    This is false. The flux per plaquette is the same on the last row as in the bulk, since we use the same bond phases. The levels far from the wall stay flat at the same energies.

- [ ] The wall changes the cyclotron frequency in the bulk.

    This is false. The flat levels far from the wall stay at $\hbar\omega_c(n+\tfrac12)$ in a ribbon that is wider than a few $\ell_B$. Only the states within about $\ell_B$ of the wall move.
:::

::: quiz
Each picture shows the bands of a ribbon against the momentum $k$ along it. The color is the position across the ribbon. Which ribbon has Dirac electrons in a magnetic field?

- [ ] ![Flat levels at minus 3.88, minus 3.63 and minus 3.40 near the bottom of the band, each bending up into a blue branch at one end and a red branch at the other.](figures/web/session04/g3_quiz_ribbon_square.svg)

    This is false. The flat levels are at $-3.88\,t$, $-3.63\,t$ and $-3.40\,t$, spaced by about $0.24\,t$, close to $\hbar\omega_c=0.25\,t$, and the lowest one is half a spacing above the bottom of the band at $-4t$. This is the parabolic ladder $\hbar\omega_c(n+\tfrac12)$ of a square lattice in a field.

- [x] ![Flat levels symmetric around zero energy, with one flat level at zero and the next ones at plus and minus 0.37, each bending into a blue branch and a red branch.](figures/web/session04/g3_quiz_ribbon_honeycomb.svg)

    This is true. There is a flat level at zero energy, and the next ones are at $\pm0.37\,t$ and $\pm0.52\,t$, with the ratio $1.40$, close to $\sqrt2$ and far from $2$. These are the levels $0$ and $\pm\sqrt{|n|}\,E_1$ of Dirac electrons, here an armchair ribbon of the honeycomb lattice with the flux $0.005$ per unit area.

- [ ] ![Grey bands that disperse in a V shape above and below zero energy around the middle of the zone, with no flat level.](figures/web/session04/g3_quiz_ribbon_nofield.svg)

    This is false. No band is flat. The lowest band above zero energy goes from $0.03\,t$ at $k=0$ to $0.48\,t$ at $ka=1$, which is the Dirac cone of the same honeycomb ribbon with no field.
:::

::: {.widget name="butterfly" title="Hofstadter butterfly"}
The color shows the Hall conductivity in the gaps of the square lattice in a magnetic field. At small flux the thin lines with no color are the Landau levels.

$$H=-t\sum_{\langle ij\rangle}e^{i\theta_{ij}}\,c_i^\dagger c_j$$

Here $\theta_{ij}$ is the phase of the Peierls substitution [(4.4)](#eq-4-4) on each bond, and the phases around a plaquette add to $2\pi\phi$. The color is $C$ in the gaps, the Hall conductivity in units of $e^2/h$, with the sign of an electron as in Section [4.4](#sec-4-4). Points with no color are in a band, closer than $0.025\,t$ to one, or outside all the bands. At small flux the thin lines with no color are the Landau levels, of electrons at the bottom and of holes at the top. At larger flux they split into more bands, and this picture is called the **Hofstadter butterfly**. In a gap there are $n=s+C\phi$ electrons per site, with integers $s$ and $C$. The density of states has a broadening of $0.03\,t$, so it is not zero in a narrow gap. The exercise *Imaging the magnetic field dependence in the Landau levels* of `session4.ipynb` computes the corner at small flux.
:::


## Ladder operators and the Landau Hamiltonian {#sec-4-12 number="4.12"}

In Sections [4.9](#sec-4-9) and [4.10](#sec-4-10) we found the structure of a harmonic oscillator by working in a specific gauge. We can show this structure in a way that does not depend on the gauge, if we define the ladder operators directly from the kinetic momentum,

$$a = \frac{\ell_B}{\sqrt{2}\hbar}(\pi_x + i\pi_y), \qquad a^\dagger = \frac{\ell_B}{\sqrt{2}\hbar}(\pi_x-i\pi_y),$$

which satisfy the canonical bosonic commutation relation $[a,a^\dagger]=1$. In terms of these operators the *full* quantum Hall Hamiltonian for a Schrödinger electron becomes the harmonic oscillator.

::: key
For a Schrödinger electron in a uniform field, in any gauge,

$$H = \hbar\omega_c\left(a^\dagger a + \frac{1}{2}\right), \tag{4.8}$$

with $a$ and $a^\dagger$ built from the kinetic momentum $\boldsymbol\pi=\mathbf p-\mathbf A$, where $\mathbf p$ is the canonical momentum. It uses only the commutator $[\pi_x,\pi_y]=i\hbar^2/\ell_B^2$, which the field fixes and the gauge does not change.
:::

::: {.steps title="From the Hamiltonian in a field to the oscillator (4.8)"}
We start from $H=(\pi_x^2+\pi_y^2)/2m$ and from the commutator $[\pi_x,\pi_y]=i\hbar^2/\ell_B^2$, which the problem below shows in two gauges. The simplest step is the commutator of the ladder operators,

$$[a,a^\dagger]=\frac{\ell_B^2}{2\hbar^2}\,[\pi_x+i\pi_y,\pi_x-i\pi_y]=\frac{\ell_B^2}{2\hbar^2}\big(-2i\,[\pi_x,\pi_y]\big)=1.$$

Then we multiply the two operators in the other order,

$$a^\dagger a=\frac{\ell_B^2}{2\hbar^2}(\pi_x-i\pi_y)(\pi_x+i\pi_y)=\frac{\ell_B^2}{2\hbar^2}\big(\pi_x^2+\pi_y^2+i\,[\pi_x,\pi_y]\big)=\frac{\ell_B^2}{2\hbar^2}\big(\pi_x^2+\pi_y^2\big)-\frac12,$$

meaning that $\pi_x^2+\pi_y^2=(2\hbar^2/\ell_B^2)(a^\dagger a+\tfrac12)$. The last step is the prefactor,

$$H=\frac{\hbar^2}{m\ell_B^2}\Big(a^\dagger a+\frac12\Big)=\hbar\,\frac{B}{m}\Big(a^\dagger a+\frac12\Big)=\hbar\omega_c\Big(a^\dagger a+\frac12\Big),$$

with $\ell_B^2=\hbar/B$ and $\omega_c=B/m$. Since $[a,a^\dagger]=1$, the eigenvalues of $a^\dagger a$ are $n=0,1,2,\dots$, as for any oscillator, and we get [(4.6)](#eq-4-6) without any choice of gauge.
:::

So the oscillator is a property of any electron in a uniform field, and it is not an artifact of the Landau gauge. The operator $a^\dagger$ takes the electron one Landau level up and $a$ takes it one level down. As a result, the states of the lowest Landau level are the ones with $a\psi=0$, and in Section [4.13](#sec-4-13) we solve this equation.

::: quiz
Why does the form [(4.8)](#eq-4-8), $H=\hbar\omega_c(a^\dagger a+\tfrac12)$, not depend on the gauge?

- [x] Because it uses only the commutator of $\pi_x$ and $\pi_y$.

    This is true. The ladder operators are built from the kinetic momentum $\boldsymbol{\pi}$. The commutator $[\pi_x,\pi_y]=i\hbar^2/\ell_B^2$ is fixed by $\mathbf{B}$ and not by the choice of $\mathbf{A}$, so the oscillator structure is the same in every gauge.

- [ ] Because the Landau gauge is the only allowed gauge.

    This is false. The symmetric gauge $\mathbf{A}=(-By,Bx,0)/2$ is equally allowed, and we use it in the section on the lowest Landau level. It gives the same oscillator.

- [ ] Because $H$ commutes with $p_y$.

    This is false. In the symmetric gauge $H$ does not commute with $p_y$, since $A_x=-By/2$ depends on $y$. The form $\hbar\omega_c(a^\dagger a+\tfrac12)$ holds there too.
:::

:::: problem
With the charge $+e$ and $e=1$, the kinetic momentum is $\boldsymbol\pi=\mathbf p-\mathbf A$, where $\mathbf p=-i\hbar\nabla$ is the canonical momentum. Show that $[\pi_x,\pi_y]=i\hbar B$ for the Landau gauge $\mathbf A=(0,Bx,0)$ and for the symmetric gauge $\mathbf A=\tfrac B2(-y,x,0)$.

::: solution
We use $[x,p_x]=[y,p_y]=i\hbar$, and that $x$ commutes with $p_y$ and $y$ with $p_x$. In the Landau gauge $\pi_x=p_x$ and $\pi_y=p_y-Bx$, so

$$[\pi_x,\pi_y]=-B\,[p_x,x]=i\hbar B.$$

In the symmetric gauge $\pi_x=p_x+By/2$ and $\pi_y=p_y-Bx/2$, so

$$[\pi_x,\pi_y]=-\frac B2\,[p_x,x]+\frac B2\,[y,p_y]=\frac{i\hbar B}{2}+\frac{i\hbar B}{2}=i\hbar B.$$

For any $\mathbf A$ the same steps give $[\pi_x,\pi_y]=i\hbar(\partial_xA_y-\partial_yA_x)=i\hbar B$, which is the field and not the gauge. With $\ell_B^2=\hbar/B$ this is $i\hbar^2/\ell_B^2$, the commutator that gives $[a,a^\dagger]=1$ and the oscillator [(4.8)](#eq-4-8). So a calculation can take the Landau gauge, which keeps $k_y$ for a band structure, or the symmetric gauge, which keeps the rotation, and the Landau levels are the same.
:::
::::

::: {.tryit notebook="session4.ipynb" cell="Bands in the conventional quantum Hall state"}
Run the cell with `W = 40` and `B = 0.02`. The color gives the position across the ribbon. In the gap between the first two flat levels you should find one branch from each edge. The two have opposite slopes, as in the spectrum above.
:::

::: comesback
- In Section [4.19](#sec-4-19) the notebook follows the same edge branch while the magnetic field is replaced by the Haldane coupling.
- In Section [5.14](#sec-5-14) a ribbon of a chiral p-wave superconductor has edge branches of the same kind, and in Section [6.16](#sec-6-16) a ribbon of a topological magnet has chiral magnon edge modes.
- In Section [4.13](#sec-4-13) the ladder operators of [(4.8)](#eq-4-8) give the wavefunctions of the lowest Landau level.
:::
