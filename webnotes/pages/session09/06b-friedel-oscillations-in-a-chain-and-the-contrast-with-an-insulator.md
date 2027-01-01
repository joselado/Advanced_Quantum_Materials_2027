## Friedel oscillations in a chain, and the contrast with an insulator {#sec-9-6b number="9.6b"}

What does the Friedel oscillation look like in a chain, and what changes when the chain has a gap? In a metallic chain the density oscillates with the period $\pi/k_F$ under an envelope $1/x$. With a gap the change of the density decays as $e^{-x/\xi}$ instead, over a length $\xi$ that is set by the gap.

::: {.recall eq="9.9"}
This is the Friedel oscillation of Section [9.6a](#sec-9-6), the change of the density at a distance $|x|$ from one impurity in a metal of dimension $d$. It comes from the singularity of $\chi_0(q)$ at $q=2k_F$, and the amplitude $A(v_0)$ and the phase $\varphi_0$ depend on the impurity.
:::

For a concrete example, let us take a one-dimensional tight-binding chain with an impurity at site $0$. The density and the local density of states (LDOS) at the Fermi energy oscillate around the impurity with the wavelength $\pi/k_F$, which is half of the Fermi wavelength $\lambda_F=2\pi/k_F$. If we raise the chemical potential from the bottom of the band up to half filling, $k_F$ grows and the oscillation becomes faster. In [](#sch:s09:friedel) we see this in the density along the chain at two fillings. It is the same quasiparticle interference that an STM measures in two dimensions, as in [](#sch:s09:friedel2d) of the first part.

Let us now open a gap in the chain, and put the Fermi level inside it. No state propagates at the energies inside the gap. You can think that the effect of the impurity can only leak into the chain over a finite length, so far from the impurity the change decays exponentially. This is a first view of the diagnostic that separates gapped and gapless systems, which we will make fully general in Section [9.9](#sec-9-9) and draw in Figure [9.5](#fig:s09:decay).

::: key
One impurity changes the density of a chain in two different ways, without and with a gap,

$$\delta n(x)\sim\frac{\cos(2k_Fx)}{x}\quad\text{(metal)},\qquad\qquad \delta n(x)\sim e^{-x/\xi}\quad\text{(gap)}.$$

The decay law tells whether there is a Fermi surface. A power law needs the singularity of $\chi_0(q)$ at $2k_F$, and a gap gives an exponential, whose length $\xi$ grows as the gap closes.
:::

::: {.steps title="Why a gap gives an exponential"}
Let us start with the simplest function that has no singularity on the real axis, $f(q)=1/(q^2+\kappa^2)$ with $\kappa>0$. For $x>0$ we close the integration contour in the upper half plane, where the only pole is at $q=i\kappa$, with the residue $e^{-\kappa x}/(2i\kappa)$, so

$$\int_{-\infty}^{\infty}\frac{dq}{2\pi}\,\frac{e^{iqx}}{q^2+\kappa^2}=\frac{e^{-\kappa|x|}}{2\kappa}.$$

The decay rate $\kappa$ is the distance of the pole from the real axis.

In a chain with a gap, the Fermi level sits in the gap, and the Lindhard sum only joins a state of a filled band to a state of an empty band. Each energy denominator is then at least the gap $E_g$ and never vanishes, so $\chi_0(q)$ stays analytic when $q$ gets a small imaginary part. We call $1/\xi$ the half width of the strip $|\mathrm{Im}\,q|<1/\xi$ where this holds. For any $\kappa'<1/\xi$ we can move the integration line from the real axis to $\mathrm{Im}\,q=\kappa'$, which gives

$$\left|\int\frac{dq}{2\pi}\,e^{iqx}\,\chi_0(q)\right|\le e^{-\kappa'x}\int\frac{dq}{2\pi}\,\big|\chi_0(q+i\kappa')\big| .$$

So the density change decays at least as $e^{-\kappa'x}$ for every $\kappa'<1/\xi$, meaning that it decays as $e^{-x/\xi}$, up to a slower factor in front. In a metal the logarithm at $q=2k_F$ sits on the real axis, so the line cannot be moved, and the transform decays only as a power.

As an example, we take the chain with the hopping $t$ and the onsite energies $+m$ and $-m$ on the two sublattices, which has the gap $E_g=2m$ at half filling. Here $1/\xi=2\,\mathrm{asinh}(m/2t)$, which is close to $m/t$ for a small gap. This is $E_g/\hbar v_F$, with the Fermi velocity $v_F=2ta/\hbar$ of the chain without the gap and the lattice constant $a=1$, so $\xi$ grows as the gap closes. For $m=0.3t$ this gives $\xi=3.3$ sites. We put one impurity of $0.1t$ in this chain and compute the density by exact diagonalization. From $x=10$ to $x=20$, and from $x=11$ to $x=21$, it falls by a factor between $21$ and $29$, on either sublattice. This is a little more than $e^{10/\xi}=20$, because of the slower factor in front.
:::

![The density induced by one impurity of strength $v_0=t$ in a long spinless chain with the hopping $-t$, from exact diagonalization. The chemical potential is $\mu=-1.6t$ on the left and $\mu=-t$ on the right, and $x$ is in sites. The period is $\pi/k_F$, so the lower filling on the left gives the longer period. The grey lines are an envelope $1/x$, as [(9.9)](#eq-9-9) gives for $d=1$, and the points follow it after the first few sites. The impurity site, and the first site on the left with $\delta n=-0.07$, are outside the drawn range.](figures/web/session09/friedel.svg){#sch:s09:friedel alt="Two plots of the density change along a chain, on the sites x from 1 to 60, an oscillation with a decaying envelope, slower in the left plot and faster in the right plot."}

::: quiz
One impurity sits in a chain with a gap. How does the envelope of the density change $\delta n(x)$ fall far from it?

- [ ] $1/x$

    This is false. This is the envelope of a metallic chain, where the two Fermi points give the singularity at $2k_F$. In the chain with the gap $0.6t$, $\delta n$ falls by more than a factor $20$ from $x=10$ to $x=20$, while $1/x$ gives $2$.

- [x] $e^{-x/\xi}$

    This is true. In a chain with the onsite energies $\pm0.3t$, which has the gap $0.6t$, an impurity of $0.1t$ gives a $\delta n$ that falls by more than a factor $20$ from $x=10$ to $x=20$. The length $\xi$ is set by the gap.

- [ ] $1/x^2$

    This is false. This is the envelope of a metal in two dimensions. The chain with the gap $0.6t$ gives more than a factor $20$ from $x=10$ to $x=20$, while $1/x^2$ gives $4$.
:::

::: quiz
In a chain with a gap, the density change around an impurity decays as $e^{-x/\xi}$. Why is there no slowly decaying oscillation?

- [ ] The impurity is screened completely by the electrons at the Fermi level.

    This is false. A metal screens the impurity well, and it still has Friedel oscillations at $2k_F$. Screening does not remove the tail, and in the gap there are no electrons at the Fermi level to screen.

- [x] There is no Fermi surface, so $\chi_0(q)$ has no singularity.

    This is true. A gap makes $\chi_0(q)$ analytic for all $q$, so its Fourier transform decays as $e^{-x/\xi}$. For $\xi\approx2.5$ sites the response at ten sites is $e^{-4}\approx0.02$ of its starting value.

- [ ] A gapped chain has no translational symmetry.

    This is false. A dimerized chain with hoppings $t_1\neq t_2$ is gapped and has translational symmetry with a two-site cell. Its density change around an impurity still decays exponentially. For $t_1=t$, $t_2=0.6t$ and an impurity of $0.1t$, beyond ten sites it falls by more than a factor $100$ every ten sites.
:::

::: {.widget name="friedel" title="Friedel oscillations"}
The density oscillates around an impurity with the period $\pi/k_F$. The period changes with the number of electrons $N_e$.

$$H=-t\sum_n\left(c_n^\dagger c_{n+1}+\text{h.c.}\right)+v_0\,c_0^\dagger c_0$$

This is a ring with 201 sites and one impurity of strength $v_0=1.5t$ at site 0. The period is the one of [(9.9)](#eq-9-9), and the dashed envelope decays as $1/x$. An STM map at low bias around a single impurity shows the same period. Note that it is the same $2k_F$ that gave the singularity of $\chi_0(q)$.
:::

:::: problem
In a chain with a gap the response to one impurity decays as $e^{-x/\xi}$, with $\xi=2.5$ sites. In a metallic chain it decays as $1/x$. For each of the two, at which distance $x$ is the response below $1\%$ of its value at $x=1$?

::: solution
For the chain with the gap the ratio to the value at $x=1$ is $e^{-(x-1)/\xi}$. It equals $0.01$ when

$$x-1=\xi\ln100=2.5\times4.61=11.5,$$

so below $1\%$ beyond $x\approx12.5$ sites. For the metal the ratio is $1/x$, and it equals $0.01$ at $x=100$ sites. At $x=15$ the exponential is at $0.4\%$ of its value at $x=1$, while the power law is still at $7\%$.

This is why the decay law, and not the size of the response close to the impurity, tells a metal from an insulator. Over a few tens of sites the two laws differ by orders of magnitude, so a map of the density of this size is enough to tell them apart.
:::
::::

::: {.tryit notebook="session9.ipynb" cell="Impurity in a 1d metal"}
The cell uses `mus = [1.95,1.7]`. The Fermi level is close to the bottom of the band, so $k_F$ is measured from the minimum. The ripples have a period of about 14 sites for `1.95` and about 5.7 sites for `1.7`, which is $\pi/k_F$. Replace `1.7` by `1.0` and check that the period becomes 3 sites.
:::

::: notebookbox
**Notebook check-in:** [`session9.ipynb`](https://github.com/joselado/Advanced_Quantum_Materials_2027/blob/main/jupyter-notebooks/session9.ipynb), "Impurity in a 1d metal" (Core), "Impurities in a 2d metal" (Core), and "Impurity in an electronic insulator" (Core)

Place a single impurity in a 1D chain, and then in a 2D square lattice, and look at how the LDOS oscillates with the period of [(9.9)](#eq-9-9). Change the chemical potential and check that the wavelength of the oscillation follows $\pi/k_F$, as predicted. The third section repeats the exercise with the chemical potential inside a gap, instead of in a partially filled band. Check that the change of the LDOS now decays exponentially, over about $10$ sites for the gap $0.2$ and about $3.3$ sites for the gap $0.6$, without an oscillating tail that decays slowly. This is the contrast between gapped and gapless systems that Section [9.9](#sec-9-9) makes fully general.
:::

::: comesback
- In Section [9.9](#sec-9-9) the contrast between the metal and the insulator becomes a general diagnostic, a power law for a gapless state and an exponential for a gapped one.
- In Section [9.10](#sec-9-10) a quasiperiodic or random onsite potential on every site changes the eigenstates of the chain themselves.
:::
