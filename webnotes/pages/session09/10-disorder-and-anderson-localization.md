## Disorder and Anderson localization {#sec-9-10 number="9.10a"}

What happens to the electronic states of a material when we put impurities everywhere in it? We will now see that one number, the inverse participation ratio (IPR), tells a state that is extended over the whole material from one that is localized in a small region. In the Aubry-André chain, which is quasiperiodic, all the states change from one to the other at the same strength of the potential.

A single impurity changes the ground state only a little. Many impurities, in particular when they are placed at random, can change it completely, because they break translational symmetry in the whole system. There are three regimes of translational symmetry to consider.

1.  **Periodic.** There is full translational symmetry. Every eigenstate is extended, with weight $\sim 1/N$ on each of $N$ sites.

2.  **Quasiperiodic.** The system is not periodic, since there is no repeating unit cell, but it is not random either, since the potential follows a fixed and deterministic rule that never repeats. Here the eigenstates can be extended, localized, or critical, which means neither of the two, depending on the strength of the potential.

3.  **Strongly (randomly) disordered.** The eigenstates are localized, and each of them has a finite localization length.

**Quasiperiodic case.** The standard model here is a 1D tight-binding chain with an onsite modulation at an irrational wavevector. It belongs to the Aubry-André-Harper family.

$$H = -t\sum_n \left(c_n^\dagger c_{n+1} + \text{h.c.}\right) + V_0 \sum_n \cos(2\pi q\, n + \phi)\, c_n^\dagger c_n, \qquad q \notin \mathbb{Q}.$$

Since $q$ is irrational, the potential never repeats, but its value at every site is fixed once we fix $q$ and $\phi$. As we increase $V_0$ from zero, the eigenstates are extended below the self-dual point of the model, which is $V_0 = 2t$ in the plain Aubry-André model. At this point they are critical, with a power law, and above it they are exponentially localized.

::: {.steps title="Why the transition is at V₀ = 2t"}
We take the simplest case first, the phase $\phi=0$. We write an eigenstate as a sum of plane waves, whose wavevectors are the multiples $2\pi qm$ of the wavevector of the potential,

$$\psi_n=\sum_m e^{2\pi i qmn}\,a_m .$$

The hopping does not mix the plane waves, since $\psi_{n+1}+\psi_{n-1}$ gives each of them the factor $2\cos(2\pi qm)$. The potential shifts $m$ by one, since

$$\cos(2\pi qn)\,e^{2\pi iqmn}=\frac12\left(e^{2\pi iq(m+1)n}+e^{2\pi iq(m-1)n}\right).$$

For an irrational $q$ the plane waves with different $m$ are independent. So the Schrödinger equation

$$-t\left(\psi_{n+1}+\psi_{n-1}\right)+V_0\cos(2\pi qn)\,\psi_n=E\,\psi_n$$

becomes an equation for the amplitudes $a_m$,

$$\frac{V_0}{2}\left(a_{m+1}+a_{m-1}\right)-2t\cos(2\pi qm)\,a_m=E\,a_m .$$

This is the same chain again, now in the index $m$, with the hopping $V_0/2$ in the place of $t$ and the potential $2t$ in the place of $V_0$. The two signs do not change the localization, since $a_m\to(-1)^ma_m$ changes the sign of the hopping, and a phase $\pi$ in the potential changes the sign of the cosine. A phase $\phi\neq0$ of the potential only gives the new hopping a phase. So the ratio $V_0/2t$ of the first chain becomes $2t/V_0$ in the second one.

A state that is localized in $n$ is a sum of many plane waves, so it is extended in $m$, and the other way round. So when all the states of the chain with $V_0$ are localized, all the states of the chain with $4t^2/V_0$ are extended. The transformation exchanges the two regimes, and the only strength that it maps onto itself is $V_0=2t$, which is the self-dual point. On the rings of [](#sch:s09:aah_ipr), where $q$ is a ratio of two Fibonacci numbers, the same transformation is a discrete Fourier transform. There the levels at $V_0$ are $V_0/2t$ times those at $4t^2/V_0$ up to a small difference. It comes from the bond that closes the ring, and at $V_0=3t$ and $\phi=0.3$ it is $0.0035t$ on $987$ sites.
:::

The tool that we use to distinguish these regimes is the **inverse participation ratio (IPR)**.

::: key
The inverse participation ratio of a normalized state $\psi$ is

$$\mathrm{IPR}(\psi) = \sum_i |\psi_i|^4, \qquad \sum_i |\psi_i|^2 = 1. \tag{9.12}$$

It falls as $1/N$ for a state that is extended over $N$ sites, it stays finite for a localized state, and at the critical point it falls with a power of $N$ between the two.
:::

You can think of the inverse of the $\mathrm{IPR}$ as roughly the number of sites where the state lives. An extended state with weight $\sim 1/N$ per site gives $\mathrm{IPR} \sim N\cdot(1/N)^2 = 1/N$, which vanishes as the system grows. A localized state, with $O(1)$ weight on $O(1)$ sites, gives $\mathrm{IPR} \sim O(1)$. A critical state has structure on every length scale, which is called multifractal, and its $\mathrm{IPR}$ follows a power law between these two. Figure [9.6](#fig:s09:localization) shows the three eigenstates side by side, together with the scaling of [(9.12)](#eq-9-12) with $N$.

In [](#sch:s09:aah_ipr) we compute the $\mathrm{IPR}$ of the quasiperiodic chain against $V_0$. All its eigenstates change at $V_0=2t$ at the same time. This means that the model has no mobility edge, which is an energy that separates extended states from localized ones.

![The three regimes of this page, shown with one eigenstate of a chain of $N=89$ sites, with the weight $|\psi_i|^2$ of each site as a column. (a) With a periodic potential every eigenstate is a Bloch wave, with weight exactly $1/N$ on every site. (b) At the self-dual point of the quasiperiodic model the state is critical, with large peaks and smaller copies of the same pattern between them. (c) With random disorder the state is concentrated on a few sites. *Note the three different vertical scales.* (d) The IPR against the system size, for $N=34$ to $610$. It goes as $\mathrm{IPR}\sim 1/N$ for extended states and as $\mathrm{IPR}\sim O(1)$ for localized ones, with a power $N^{-\tau}$ and $0<\tau<1$ for the critical state between them.](figures/s09f06_localization.svg){#fig:s09:localization number="9.6"}

![The mean $\mathrm{IPR}$ of [(9.12)](#eq-9-12) over all the eigenstates of the quasiperiodic chain, against $V_0$ in units of the hopping $t$, for rings of $N=55$, $233$ and $987$ sites, computed with pyqula. Below $V_0=2t$ the three curves are apart, and at $V_0=t$ the product $N\cdot\mathrm{IPR}$ is about $2$ for all of them, which is the $1/N$ of extended states. Above $V_0=2t$ the three curves fall on top of each other, at a value that does not depend on $N$, which is the signature of localized states.](figures/web/session09/aah_ipr.svg){#sch:s09:aah_ipr alt="The mean inverse participation ratio on a logarithmic scale against the strength of the potential, for three sizes. The three curves are apart on the left, rise steeply at two, and join on the right." script="g6_aah_ipr.py"}

::: quiz
The inverse participation ratio of a normalized state $\psi$ is

$$\mathrm{IPR}=\sum_i|\psi_i|^4 .$$

A state has the same weight on $10$ sites. On all the other sites it is zero. What is its $\mathrm{IPR}$, and does it change when the chain grows?

- [ ] $1/N$, and it decreases as the chain grows.

    This is false. The value $1/N$ is the IPR of an extended state. For $N=100$ our state has $0.1$, ten times more than $1/N=0.01$.

- [ ] $10/N$, and it decreases as the chain grows.

    This is false. The value $10/N$ would be $0.001$ for $N=10^4$. The state still sits on ten sites, so its IPR is $0.1$ and not smaller.

- [x] $1/10$, and it stays constant as the chain grows.

    This is true. For ten sites with $|\psi_i|^2=1/10$ the sum is $10\times(1/10)^2=0.1$. If the chain grows from $N=100$ to $10^4$ sites, the value stays $0.1$.
:::

::: quiz
The inverse participation ratio of a normalized state is

$$\mathrm{IPR}=\sum_i|\psi_i|^4 .$$

We double the length of the chain. The $\mathrm{IPR}$ of a state changes by a factor $0.7$. Which regime is this?

- [x] Critical, with $N^{-\tau}$ and $\tau\approx0.5$.

    This is true. The factor is $2^{-\tau}=0.7$, so $\tau\approx0.5$. Extended states give $\tau=1$ and a factor $0.5$, localized states give $\tau=0$ and a factor $1$, so this is between them.

- [ ] Extended, since the $\mathrm{IPR}$ decreases.

    This is false. An extended state has $\mathrm{IPR}=1/N$, so doubling $N$ gives a factor $0.5$. A factor $0.7$ is not this, even if the IPR decreases.

- [ ] Localized, since the $\mathrm{IPR}$ is finite.

    This is false. A localized state does not change at all, so its factor is $1$. The factor $0.7$ is not equal to one, and a finite IPR is not enough.
:::

::: quiz
The Aubry-André chain has the onsite energy $V_0\cos(2\pi qn+\phi)$ and the hopping $t$. Each picture shows $|\psi_n|^2$ of its lowest state on a ring of $233$ sites. The three pictures have three values of $V_0$. The vertical axis is logarithmic. The inverse participation ratio is

$$\mathrm{IPR}=\sum_n|\psi_n|^4 .$$

Which state keeps its $\mathrm{IPR}$ when the ring grows?

- [x] ![A logarithmic plot of the weight on each site, with one sharp peak near one and a steep fall on both sides of it.](figures/web/session09/g6_quiz_aah_v3.svg)

    This is true. Almost all the weight sits on one site, $0.91$ of it, and the $\mathrm{IPR}$ is $0.83$ on rings of $55$, $233$ and $987$ sites. This state is at $V_0=3t$, above the self-dual point, where every state is localized.

- [ ] ![A logarithmic plot of the weight on each site, which stays in a narrow band near the same value on all the sites of the ring.](figures/web/session09/g6_quiz_aah_v1.svg)

    This is false. The weight is spread over the whole ring, and $N\cdot\mathrm{IPR}=1.20$ on rings of $55$, $233$ and $987$ sites. So the $\mathrm{IPR}$ falls as $1/N$, from $0.0052$ on $233$ sites to $0.0012$ on $987$ sites. This state is at $V_0=t$, where every state is extended.

- [ ] ![A logarithmic plot of the weight on each site, which is spread over the whole ring with many spikes of very different heights.](figures/web/session09/g6_quiz_aah_v2.svg)

    This is false. This is a critical state, at the self-dual point $V_0=2t$. Its $\mathrm{IPR}$ is $0.23$, $0.099$ and $0.062$ on rings of $55$, $233$ and $987$ sites. It falls as the ring grows, but more slowly than $1/N$. From $233$ to $987$ sites, $1/N$ falls to $0.24$ of its value, and this $\mathrm{IPR}$ only to $0.62$ of its value.
:::

::: {.widget name="aahstates" title="Localization in a quasicrystal"}
For $V_0<2t$ the states of the quasicrystal extend over the whole chain, and for $V_0>2t$ they are localized. All of them change at the same $V_0$.

$$\begin{aligned}H&=-t\sum_n\left(c_n^\dagger c_{n+1}+\text{h.c.}\right)\\&\quad +V_0\sum_n\cos(2\pi qn+\phi)\,c_n^\dagger c_n\end{aligned}$$

Here $q=144/233$, which is close to the inverse of the golden ratio. The number of the state is counted from the lowest energy. The plot is the density of this state on a ring of $233$ sites, on a logarithmic axis. The map is $1/\mathrm{IPR}$ of [(9.12)](#eq-9-12) for the states from the lowest to the highest energy, in steps of four. It is roughly the number of sites where each state lives. All the states change at $V_0=2t$, for every energy. Above it the density falls as $e^{-2|n-n_0|/\xi}$ around its center $n_0$, with the same $\xi=1/\ln(V_0/2t)$ for all of them, and the dashed line has this slope. The size of the center is not the same for all the states. At $V_0=0$ most states are standing waves, which give $2/3$ of the sites and not all of them. The exercise *Extended and localized states in quasicrystals* of `session9.ipynb` gives the inverse localization length of every state against the potential.
:::

:::: problem
A localized state of an infinite chain has the amplitude $\psi_n\propto e^{-|n|/\xi}$. Compute its $\mathrm{IPR}$ [(9.12)](#eq-9-12) for $\xi=10$ sites. Then show that for a large $\xi$ it is about $1/(2\xi)$, with no size of the chain in it.

::: solution
We first normalize the state. The weight on site $n$ is $|\psi_n|^2=A^2e^{-2|n|/\xi}$, and the geometric series gives

$$\sum_{n=-\infty}^{\infty}e^{-2|n|/\xi}=\frac{1+e^{-2/\xi}}{1-e^{-2/\xi}}=\coth\frac1\xi ,$$

so $A^2=1/\coth(1/\xi)$. The $\mathrm{IPR}$ needs the same sum with $4|n|/\xi$ in the exponent, which is $\coth(2/\xi)$, so

$$\mathrm{IPR}=\frac{\coth(2/\xi)}{\coth^2(1/\xi)} .$$

For $\xi=10$ this is $5.066/10.033^2=0.0503$. For a large $\xi$ we use $\coth x\approx1/x$, which gives $\mathrm{IPR}\approx(\xi/2)/\xi^2=1/(2\xi)$, here $0.05$. The number of sites does not appear, since both sums are set by a few times $\xi$ sites around the center of the state.

This is why the $\mathrm{IPR}$ of a localized state stays finite when the sample grows, while an extended state on a chain of $N$ sites has $\mathrm{IPR}\sim1/N$, which goes to zero. For this pure exponential, with $\xi$ much longer than one site, the $\mathrm{IPR}$ also gives the localization length, $\xi\approx1/(2\,\mathrm{IPR})$. This does not hold for every localized state. The lowest state of the Aubry-André ring of $233$ sites at $V_0=3t$ and $\phi=0.3$ has more weight on its center than its tail suggests. It has $1/(2\,\mathrm{IPR})=0.6$ sites, while fits of its tail that reach $30$ to $60$ sites from the center give $\xi$ between $2.1$ and $2.4$ sites.
:::
::::

::: {.tryit notebook="session9.ipynb" cell="Extended and localized states in quasicrystals"}
Run the cell and look at the average of $1/\lambda$ on the left. It stays close to zero up to $v\approx2$ and then grows fast. This is the self-dual point $V_0=2t$ of the model. Change `np.sqrt(2)` to another irrational number and check that the point stays at $v\approx2$.
:::

The third regime, with random disorder, is the content of the next part.

::: comesback
- In Section [9.10b](#sec-9-10b) the disorder is random, and in one dimension every state is localized.
- In Section [10.7](#sec-10-7) disorder realizations are hidden variables that a Hamiltonian-learning network must average over.
:::
