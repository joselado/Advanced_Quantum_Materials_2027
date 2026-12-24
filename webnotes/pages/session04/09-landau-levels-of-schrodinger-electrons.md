## Landau levels of Schrödinger electrons {#sec-4-9 number="4.9"}

What is the spectrum of a free electron in a uniform magnetic field? We will now see that each momentum $k_y$ gives the same harmonic oscillator, only placed at another position. So the levels [(4.6)](#eq-4-6) are flat bands, and each of them holds one state per flux quantum through the sample.

::: {.recall eq="4.3"}
This is minimal coupling, from Section [4.7](#sec-4-7). The magnetic field $\mathbf B=\nabla\times\mathbf A$ enters the Hamiltonian through the kinetic momentum $\boldsymbol\pi$, also called the mechanical momentum, where $\mathbf p$ is the canonical momentum and $\mathbf A$ the vector potential. The carriers have the charge $+e$.
:::

Let us start with the simplest case. These are free electrons with the dispersion $p^2/2m$ before we switch on the field, with no lattice and no other potential. With minimal coupling and the Landau gauge $\mathbf{A}=(0,Bx,0)$ we have

$$H = \frac{\pi_x^2+\pi_y^2}{2m} = \frac{p_x^2}{2m} + \frac{(p_y-Bx)^2}{2m}. \tag{4.5}$$

The carriers have the charge $+e$, and we set $e=1$ in all this session, while we keep $\hbar$ explicit.

Since $\mathbf{A}$ does not depend on $y$, we have $[H,p_y]=0$, so we can look for eigenstates of the form $\psi(x,y) = e^{ik_y y}\phi(x)$. With the replacement $p_y\to\hbar k_y$, the Hamiltonian [(4.5)](#eq-4-5) becomes a one-dimensional problem in $x$,

$$H\phi(x) = \left[\frac{p_x^2}{2m} + \frac{B^2}{2m}\Big(x-\frac{\hbar k_y}{B}\Big)^2\right]\phi(x),$$

which is exactly the Hamiltonian of a quantum harmonic oscillator centered at $x_0 = \hbar
k_y/B$, with frequency $\omega_c = B/m$, the cyclotron frequency. You can think of it as the frequency of a classical electron that goes around its circle in the field. The momentum $k_y$ only sets the center $x_0$ of the well, which is called the guiding center. The shift of the center is removed with the change of variable $x\to x-x_0$, so for every $k_y$ we obtain the levels of the ordinary harmonic oscillator, which are the Landau levels.

::: key
The Landau levels of Schrödinger electrons are

$$E_n = \hbar\omega_c\left(n+\frac{1}{2}\right), \qquad n=0,1,2,\dots, \tag{4.6}$$

with $\omega_c=B/m$. The energy does not depend on $k_y$, so each level is a flat band, and in a sample of area $A$ it holds $BA/(h/e)$ states, one for each flux quantum $h/e$ through the sample.
:::

::: {.steps title="From the Hamiltonian (4.5) to the Landau levels (4.6)"}
Let us take first $k_y=0$. The term $(p_y-Bx)^2$ becomes $B^2x^2$, and [(4.5)](#eq-4-5) is

$$H=\frac{p_x^2}{2m}+\frac{B^2}{2m}\,x^2=\frac{p_x^2}{2m}+\frac12\,m\omega_c^2\,x^2, \qquad \omega_c=\frac{B}{m},$$

since $B^2/2m=\tfrac12m(B/m)^2$. This is the harmonic oscillator with the frequency $\omega_c$, centered at $x=0$, so its levels are $\hbar\omega_c(n+\tfrac12)$.

For any $k_y$ we complete the square,

$$(\hbar k_y-Bx)^2=B^2\Big(x-\frac{\hbar k_y}{B}\Big)^2=B^2(x-x_0)^2,$$

meaning that the oscillator keeps its frequency and only its center moves, to $x_0=\hbar k_y/B=k_y\ell_B^2$ with $\ell_B^2=\hbar/B$. The change of variable $x'=x-x_0$ does not change $p_x=-i\hbar\,\partial_x$, so the levels are the same as for $k_y=0$, which is [(4.6)](#eq-4-6) for every $k_y$. The state of the level $n$ is $e^{ik_yy}\phi_n(x-x_0)$, with $\phi_n$ the oscillator state, and for $n=0$ it is the Gaussian $e^{-(x-x_0)^2/2\ell_B^2}$.
:::

Figure [4.3](#fig:s04:guidingcenter) shows this mechanism, with the same well placed at different positions. The energy of an electron does not depend on where it sits in the sample. A larger sample has more positions, and this is why each level has a macroscopic degeneracy that is proportional to the area. When we put in the real physical constants for a field typical of GaAs, we obtain the millielectronvolt scale that we gave in Section [4.1](#sec-4-1).

![Why the Landau levels are flat. (a) In the Landau gauge each $k_y$ gives the same harmonic oscillator in $x$, centred on its own guiding centre $x_0=\hbar k_y/B$. The horizontal lines are the ladder $E_n=\hbar\omega_c(n+\tfrac 12)$, which is common to all the wells, and the red bumps are the ground states. (b) The same levels as a function of $k_y$ are bands with no dispersion. The three balls are the three values of $k_y$ of (a). Look at how the whole well moves to the right when $k_y$ increases, with the same curvature and the same levels.](figures/s04f03_guidingcenter.svg){#fig:s04:guidingcenter number="4.3"}

On a lattice the same levels appear at the bottom of a band, where the dispersion is parabolic, and [](#sch:s04:g3_landau_fan) shows them for the square lattice. This plot is called a Landau fan. The levels grow linearly with the field, as [(4.6)](#eq-4-6) says. At strong field they fall below the straight lines, since the band of the lattice is parabolic only close to its bottom.

![The Landau levels of the square lattice against the flux $\phi$ through one plaquette, in units of the flux quantum $h/e$. The energy is in units of the hopping $t$, and the bottom of the band is at $-4t$. The dots are the lowest levels below $-2.5\,t$, computed with pyqula. The dashed lines are the levels [(4.6)](#eq-4-6) measured from the bottom of the band, $-4t+\hbar\omega_c(n+\tfrac12)$, with $\hbar\omega_c=4\pi\phi\,t$ of Section [3.6b](#sec-3-6b). At $\phi=0.05$, the dotted line, the two lowest levels are at $-3.70\,t$ and $-3.12\,t$, against $-3.69\,t$ and $-3.06\,t$ of the lines. Look at how the dots leave the lines for the higher levels and the larger flux.](figures/web/session04/g3_landau_fan.svg){#sch:s04:g3_landau_fan alt="Dots of the lowest Landau levels of the square lattice against the flux per plaquette, on straight dashed lines that start at the bottom of the band, with the dots of the higher levels bending below their lines at large flux." script="g3_landau_fan_square.py"}

The sign of the charge is a choice, and here we take $+e$. It fixes $[\pi_x,\pi_y]=+i\hbar^2/\ell_B^2$, with the magnetic length $\ell_B=\sqrt{\hbar/B}$. The operators of Section [4.10](#sec-4-10) and the wavefunctions of Section [4.13](#sec-4-13) are built on this commutator. An electron has the charge $-e$. Its Landau levels are the same, but every cyclotron orbit and every edge channel goes around in the other direction. Its states in Section [4.13](#sec-4-13) are functions of $\bar z$ and not of $z$, and its zero mode in Section [4.10](#sec-4-10) is in the lower component of the spinor and not in the upper one.

::: quiz
The energy [(4.6)](#eq-4-6) does not depend on $k_y$. What does $k_y$ fix instead?

- [ ] The cyclotron frequency.

    This is false. The frequency $\omega_c=B/m$ depends on the field and the mass. Two states with $k_y=0$ and $k_y=5/\ell_B$ have the same $\omega_c$.

- [ ] The Landau level index $n$.

    This is false. For a fixed $n$ all the values of $k_y$ give the same energy, which is the degeneracy of the level. Then $k_y$ cannot decide $n$.

- [x] The center $x_0$ of the oscillator.

    This is true. The center is at $x_0=\hbar k_y/B$. A change of $k_y$ shifts the oscillator well along $x$ and does not change its curvature. The same ladder of levels is then found at every position.
:::

::: quiz
A sample has the area $A$. How does the number of states in one Landau level depend on $A$ and $B$?

- [ ] It is proportional to $A$ and independent of $B$.

    This is false. For $A=1\,\mu\mathrm{m}^2$ there are about 242 flux quanta at 1 T and about 484 at 2 T. The number of states doubles when the field doubles.

- [x] It is proportional to $AB$.

    This is true. A stronger field gives more flux quanta through the same area, and every flux quantum adds one orbital. This is why the degeneracy grows with the area and with the field.

- [ ] It is proportional to $A/B$.

    This is false. This law gives half of the states when the field doubles, about 121 instead of 484 for the sample of $1\,\mu\mathrm{m}^2$ going from 1 T to 2 T. A stronger field gives more flux quanta.
:::

::: quiz
The flux quantum is $h/e$. How many states does one Landau level hold per unit area?

- [ ] $h/eB$

    This is false. This is an area, $4136\,\mathrm{nm}^2$ at $1$ T, and it gets smaller when the field grows. It is the area that one state takes, and not the number of states per unit area.

- [x] $eB/h$

    This is true. The flux per unit area is $B$, and we divide it by the flux quantum $h/e$. At $1$ T this is $241.8$ states per $\mu\mathrm m^2$, the same for every mass.

- [ ] $eB/2\pi m$

    This is false. This is $\omega_c/2\pi$, a frequency, which is $418$ GHz for the mass $0.067\,m_e$ of GaAs at $1$ T. It depends on the mass, while the number of states of a level does not.
:::

:::: problem
A sample has the size $L_x\times L_y$ and is periodic along $y$, so $k_y=2\pi j/L_y$ with $j$ an integer. In the Landau gauge each $k_y$ gives one state of a level, centered at $x_0=\hbar k_y/B$. Count the values of $k_y$ whose guiding center lies inside the sample, $0\le x_0<L_x$, and give the number for an area of $1\,\mu\mathrm m^2$ at $1$ T.

::: solution
The guiding center is inside the sample when $0\le k_y<BL_x/\hbar$. The values of $k_y$ are spaced by $2\pi/L_y$, so their number is

$$N=\frac{BL_x/\hbar}{2\pi/L_y}=\frac{BL_xL_y}{2\pi\hbar}=\frac{BA}{h},$$

with $A=L_xL_y$ the area. With the charge written again, $N=BA/(h/e)$, which is the flux through the sample in units of the flux quantum $h/e=4.14\times10^{-15}$ T m$^2$. For $A=1\,\mu\mathrm m^2$ and $B=1$ T we get $N=241.8$, and the count of the integers $j$ gives $242$. The mass does not enter, so every Landau level of every parabolic band holds the same number of states.

This is the number of electrons that one filled level holds. A sample with the density $n$ then fills $\nu=nh/(eB)$ levels, and this filling is what the Hall plateaus count when the field is swept.
:::
::::

::: {.tryit notebook="session4.ipynb" cell="Magnetic field dependence of Landau levels"}
Run the cell, which shows the density of states of the bulk for the three fields. Measure the distance between the first two peaks in each panel. It grows roughly in proportion to `B`, as the cyclotron energy of [(4.6)](#eq-4-6) does.
:::

::: comesback
- In Section [4.12](#sec-4-12) the same oscillator appears without any choice of gauge, as [(4.8)](#eq-4-8).
- In Section [4.16](#sec-4-16) the large degeneracy of a Landau level, one orbital per flux quantum, is what lets a fractional filling form the Laughlin state.
- In Section [6.6](#sec-6-6) a flat band, with its large density of states, makes the Stoner criterion easy to satisfy.
:::
