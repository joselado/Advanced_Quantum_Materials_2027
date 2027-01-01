## Nodal singlet order, d-wave pairing in the cuprates and the angular-momentum expansion {#sec-5-13 number="5.13"}

Can the gap of a superconductor vanish on a part of the Fermi surface, and how do we name the patterns of sign of the pairing? We arrive at the d-wave gap [(5.13)](#eq-5-13), whose nodes sit on the diagonals of the zone, and at the expansion [(5.14)](#eq-5-14), where we name an order by counting its lobes. On the triangular lattice the same counting gives an f-wave order, which is odd and so a spin triplet.

::: {.recall eq="5.9 5.12"}
The first equation is the spectrum of the BdG Hamiltonian of Section [5.8](#sec-5-8). At a point of the Fermi surface, where $\varepsilon(\mathbf k)=0$, the smallest quasiparticle energy is $|\Delta(\mathbf k)|$. The second is the triplet line of the classification of Section [5.11](#sec-5-11), and its other line says that a spin singlet is even in $\mathbf k$.
:::

Inside the spin-singlet, even-parity order there is a further useful distinction, since a singlet gap can be uniformly nonzero, as in the s-wave case of Section [5.9](#sec-5-9), or it can be nodal. The standard example of the second case is **d-wave** order on the square lattice.

::: key
The d-wave gap of the square lattice is

$$\Delta_{d}(\mathbf k) = \Delta_0\left(\cos k_x - \cos k_y\right). \tag{5.13}$$

It vanishes on the diagonals of the zone, $k_x=\pm k_y$, so a superconductor with this gap is gapless where its Fermi surface crosses these diagonals.
:::

This is a nodal singlet superconductor, and it is the pairing symmetry of the cuprate high-temperature superconductors. They have critical temperatures up to about 130 K at ambient pressure, above the boiling point of liquid nitrogen, and they are spin-singlet but clearly *not* s-wave. You can think of a d-wave pair as two electrons on neighboring sites, which are never on the same site, so they avoid the strong onsite repulsion.

::: {.steps title="From pairing on the bonds to the d-wave gap (5.13)"}
Let us start with a chain, where an $\uparrow$ electron on site $n$ pairs with a $\downarrow$ electron on the two neighboring sites $n\pm1$, with the same amplitude $\Delta_1$ on both bonds,

$$\Delta_1\sum_n\sum_{\delta=\pm1}c_{n\uparrow}^\dagger c_{n+\delta,\downarrow}^\dagger.$$

The amplitude is even in the bond $\delta$, so the pair is a singlet. With $c_n^\dagger=N^{-1/2}\sum_k e^{-ikn}c_k^\dagger$ the sum over $n$ sets the second momentum to $-k$, and each bond gives the phase $e^{ik\delta}$. The two bonds together give $e^{ik}+e^{-ik}=2\cos k$, so the term is

$$\sum_k 2\Delta_1\cos k\;c_{k\uparrow}^\dagger c_{-k\downarrow}^\dagger,$$

which is the onsite pairing of [(5.4)](#eq-5-4) written in momentum space, with the constant $\Delta$ replaced by $\Delta(k)=2\Delta_1\cos k$. This is the extended $s$-wave pairing of the chain. The sign of the transform does not enter, since both bonds are there.

On the square lattice the bonds point along $\pm\hat x$ and $\pm\hat y$, and the same steps give $2\Delta_1\cos k_x$ from the bonds along $x$ and $2\Delta_1\cos k_y$ from the bonds along $y$. With the same amplitude on the four bonds the result is $2\Delta_1(\cos k_x+\cos k_y)$, which is the extended $s$-wave. With the amplitude $+\Delta_1$ on the bonds along $x$ and $-\Delta_1$ on the bonds along $y$ it is

$$\Delta(\mathbf k) = 2\Delta_1\left(\cos k_x-\cos k_y\right),$$

which is [(5.13)](#eq-5-13) with $\Delta_0=2\Delta_1$. Only the relative sign of the two kinds of bonds enters. An overall sign of $\Delta_1$ is a choice of gauge, as for any $\Delta$, and it does not move the zeros, which are where $\cos k_x=\cos k_y$, meaning $k_x=\pm k_y$ inside the zone. In pyqula `h.add_pairing(mode="dx2y2", delta=x)` gives this $\Delta(\mathbf k)$ with $\Delta_1=x$, so $\Delta_0=2x$.
:::

![The $d$-wave gap [(5.13)](#eq-5-13) on the Fermi surface of the square lattice, computed with pyqula for $t=1$, $\mu=-t$ and $\Delta_0=0.2t$, with the momenta in units of the inverse lattice constant. (a) The map of $\Delta_d(\mathbf k)/\Delta_0$ in reciprocal space, with the first Brillouin zone dashed and the Fermi surface as a black line. The four dots are the nodes, where the Fermi surface crosses the white diagonals. (b) The smallest quasiparticle energy [(5.9)](#eq-5-9) along each direction from $\Gamma$, at the angle $\theta$, in units of $\Delta_0$. For $s$-wave pairing it is $\Delta_0$ in every direction, and for $d$-wave pairing it goes to zero at the four nodes.](figures/web/session05/dwave_nodes.svg){#sch:s05:dwave_nodes alt="On the left, a color map of the d-wave pairing over reciprocal space, red along k y and blue along k x, with the dashed square zone, a rounded Fermi surface and four dots where it crosses the white diagonals. On the right, the smallest energy against the angle, flat at one for s-wave and touching zero four times for d-wave." script="g3_dwave_square.py"}

There is a general way to organize the possible cases, which is analogous to the expansion of an atomic orbital wave function in spherical harmonics. We expand the superconducting gap on the Fermi surface in functions $Y_L$ of angular momentum $L$, with the weights $\Delta_L$,

$$\Delta(\mathbf k) \;\sim\; \sum_L \Delta_L\, Y_L(\mathbf k), \tag{5.14}$$

$$\begin{aligned}
L=0:\quad &\text{s-wave (conventional, typically phonon-driven)},\\
L=1:\quad &\text{p-wave (spin-triplet, proposed to be ferromagnetic-magnon-driven)},\\
L=2:\quad &\text{d-wave (spin-singlet, proposed to be}\\
&\text{antiferromagnetic-magnon-driven; cuprates)}.
\end{aligned}$$

The fastest way to identify an order is to count its lobes around the Fermi surface. Two lobes mean $L=1$, four mean $L=2$ and six mean $L=3$. The s-wave order is constant, with no momentum dependence at all. The $d_{x^2-y^2}$ order of [(5.13)](#eq-5-13) has four lobes with the signs $+,-,+,-$, the same structure as an atomic $d$ orbital.

There is also a third possibility, which is called *extended s-wave*. It is still $L=0$, meaning that it has the same overall symmetry as plain s-wave under the lattice point group. However, it is nodal along the *radial* direction, since it is positive near the zone center $\Gamma$, goes through a node and is negative further out. Only the position of this node ring relative to the Fermi surface decides whether the spectrum has nodes. Figure [5.3](#fig:s05:gapsymmetry) shows these sign structures over the Brillouin zone, together with the p- and f-wave cases below.

The same classification into three cases, uniform s-wave, a nodal order and extended s-wave, can be repeated on the triangular lattice. There the nodal case has six lobes of alternating sign around the Fermi surface, and it is an **f-wave order, $L=3$**. Note that this order is outside the singlet family of this section. Six lobes with alternating sign mean that the gap changes sign under a half turn, so $\Delta(-\mathbf k) =
-\Delta(\mathbf k)$. By [(5.12)](#eq-5-12) an $L=3$ order has odd parity, so it is necessarily *spin-triplet*, and not singlet like the s-, extended-s- and d-wave cases above.

![The sign structure of $\Delta(\mathbf k)$ over the Brillouin zone, ordered by angular momentum $L$ as in [(5.14)](#eq-5-14). The positive regions are raised and the negative ones are sunk, in two colors, and the nodes are where the two colors meet. A half turn of a panel sends $\mathbf k\to-\mathbf k$. Panels with even $L$ do not change and are spin singlets, and panels with odd $L$ come back with every sign flipped and are spin triplets, as in [(5.12)](#eq-5-12). Look at the number of lobes in (c), (d) and (e), and at the node of the extended $s$-wave (b), which is a ring around $\Gamma$. The overall sign of $\Delta$ is a gauge choice, and only the sign *changes* are physical.](figures/s05f03_gapsymmetry.svg){#fig:s05:gapsymmetry number="5.3"}

::: notebookbox
**Notebook check-in:** [`session5.ipynb`](https://github.com/joselado/Advanced_Quantum_Materials_2027/blob/main/jupyter-notebooks/session5.ipynb), "Unconventional singlet superconducting orders" (Challenge), and "Gapped and nodal superconducting orders" (Core)

Implement the $d_{x^2-y^2}$ gap of [(5.13)](#eq-5-13) on the square lattice and plot $\Delta(\mathbf k)$ over the Brillouin zone. Check the pattern of four lobes with alternating sign, and the position of its nodes relative to a given Fermi surface. The nodal $L=3$ (f-wave) case of the triangular lattice discussed above is in the second of these sections, where its bands touch zero energy at a node between $M$ and $\Gamma$.
:::

::: lab
Rings of the cuprate YBa$_2$Cu$_3$O$_{7-\delta}$ were made with 0, 2 and 3 grain-boundary Josephson junctions, and the magnetic flux through each ring was measured at $4.2$ K with a scanning SQUID microscope. A spontaneous half flux quantum, $\Phi_0/2=h/4e$, was observed in the ring with 3 junctions and not in the rings with 2 junctions, and the authors write that these results are consistent with d-wave pairing symmetry. The measurement is in [this article](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.73.593). Our own reading is that a junction between two grains can join lobes of $\Delta_d$ of opposite sign. An odd number of such sign changes around the ring adds a phase $\pi$ to the winding of the phase of the condensate, so the flux quantization [(5.1)](#eq-5-1) becomes $\Phi=(n+\tfrac12)\Phi_0$. This holds for a ring whose inductance times the critical current of its junctions is large compared with $\Phi_0$.
:::

::: quiz
On the triangular lattice a gap goes around the Fermi surface as

$$\Delta(\theta)\propto\cos3\theta,$$

with $\theta$ the angle around $\Gamma$. It has six lobes of alternating sign. What are its parity, its angular momentum and its spin?

- [ ] Even parity, $L=2$, spin singlet.

    This is false. A $d$-wave gap such as $\cos k_x-\cos k_y$ has four lobes. Six lobes of alternating sign cannot be even, because a half turn moves each lobe by three places and flips its sign.

- [x] Odd parity, $L=3$, spin triplet.

    This is true. A half turn moves every lobe by three places, and the sign alternates, so $\Delta(-\mathbf k)=-\Delta(\mathbf k)$. By [(5.12)](#eq-5-12) this is odd parity and a spin triplet, and six lobes mean $L=3$.

- [ ] Even parity, $L=3$, spin singlet.

    This is false. A function $\cos3\theta$ has $L=3$ and six lobes. Under $\theta\to\theta+\pi$ it becomes $\cos(3\theta+3\pi)=-\cos3\theta$, so it is odd and an odd $L$ cannot be a singlet.
:::

::: quiz
Each plot shows the BdG bands of the triangular lattice along $\Gamma$, $K$, $M$, $\Gamma$. The Fermi level is at $E=0$. Which one is a nodal superconductor?

- [ ] ![BdG bands along Gamma, K, M, Gamma, where two pairs of bands cross at zero energy, once between Gamma and K and once between M and Gamma.](figures/web/session05/g3_quiz_tri_metal.svg)

    This is false. Here there is no pairing, so the bands are $\varepsilon(\mathbf k)$ and $-\varepsilon(\mathbf k)$, and they cross at $E=0$ wherever the Fermi surface crosses the path, between $\Gamma$ and $K$ and between $M$ and $\Gamma$. This is the metal.

- [ ] ![BdG bands along Gamma, K, M, Gamma, with a gap around zero energy at both places where the bands come close to zero.](figures/web/session05/g3_quiz_tri_swave.svg)

    This is false. This is $s$-wave pairing with `delta=0.4` of pyqula. The smallest quasiparticle energy is $|\Delta|=0.4t$ on the Fermi surface, so the spectrum has a gap everywhere.

- [x] ![BdG bands along Gamma, K, M, Gamma, with the bands at about plus and minus 0.9 between Gamma and K, and a crossing at zero energy between M and Gamma.](figures/web/session05/g3_quiz_tri_fwave.svg)

    This is true. This is the nodal $f$-wave pairing with `delta=0.2` of pyqula. The smallest quasiparticle energy between $\Gamma$ and $K$ is $0.91t$, but the pairing vanishes on the line from $\Gamma$ to $M$. The bands still cross at $E=0$ two thirds of the way from $\Gamma$ to $M$, which is a node.
:::

::: {.widget name="dsmixnodes" title="Nodes with s-wave and d-wave pairing"}
An s-wave part $\Delta_s$ moves the nodes of a d-wave superconductor along the Fermi surface. When they meet in pairs, a gap opens.

$$\begin{aligned}H(\mathbf k)&=\varepsilon(\mathbf k)\,\tau_z+\Delta(\mathbf k)\,\tau_x\\\Delta(\mathbf k)&=\Delta_s+\Delta_0\left(\cos k_x-\cos k_y\right)\end{aligned}$$

Here $\varepsilon(\mathbf k)=-2t(\cos k_x+\cos k_y)-\mu$. We take the sum of two terms of [(5.14)](#eq-5-14) with real weights, which is an example that we add. The symmetry of the square lattice keeps the two terms apart, so the mixture needs a distortion that makes $x$ and $y$ different. The nodes, drawn as rings, leave the diagonals and move along the Fermi surface towards the $k_x$ axis. There they meet in pairs, and a larger $\Delta_s$ opens a gap on the whole Fermi surface. The smaller the Fermi surface is, the smaller is the $\Delta_s$ that removes them. We use $\Delta_0=0.5t$, larger than in the figure above, which does not move the nodes. The exercise *Unconventional singlet superconducting orders* of `session5.ipynb` plots the two terms separately.
:::

:::: problem
The extended $s$-wave gap is $\Delta_{\text{ext}}(\mathbf k)=\Delta_0(\cos k_x+\cos k_y)$, and the Fermi surface of the square lattice is $\varepsilon(\mathbf k)=-2t(\cos k_x+\cos k_y)-\mu=0$. Find $\Delta_{\text{ext}}$ on the Fermi surface for $\mu=-t$ and for $\mu=0$.

::: solution
On the Fermi surface $\cos k_x+\cos k_y=-\mu/2t$, so the gap there is $\Delta_{\text{ext}}=-\Delta_0\mu/2t$, the same at every point of the Fermi surface. For $\mu=-t$ this is $\Delta_0/2$ at every point, so the spectrum [(5.9)](#eq-5-9) has no node on this Fermi surface. For $\mu=0$ it is zero at every point. The Fermi surface is then the square $|k_x|+|k_y|=\pi$, where $\cos k_x+\cos k_y=0$, which is the node ring of the gap.

So the same order is gapped on the whole Fermi surface at one filling and gapless on the whole Fermi surface at another. Only the position of the node ring relative to the Fermi surface decides it. Both ARPES and STM see this difference, while the symmetry of the order is the same. ARPES measures the gap at each point of the Fermi surface. STM measures the density of states, which has a full gap at $\mu=-t$ and states down to zero energy at $\mu=0$.
:::
::::

::: {.tryit notebook="session5.ipynb" cell="Gapped and nodal superconducting orders"}
In the cell, compare the bands along the path `G`, `K`, `M`, `G` for the two orders. The $s$-wave bands keep a smallest quasiparticle energy $|\Delta|=0.4$ at the Fermi surface. The nodal $f$-wave bands touch zero energy, even though `delta=0.2` is nonzero.
:::

::: comesback
- In Section [5.14](#sec-5-14) two superconductors with the same gap on the Fermi surface are told apart by the winding of the phase of $\Delta(\mathbf k)$, and not by its nodes.
- In Section [7.4](#sec-7-4) the doped two-dimensional Hubbard model, which is related to the unconventional superconductivity of the cuprates, is one of the hard problems where matrix product states give the most accurate results.
- In Session 9 impurities are used to read what kind of superconductor we have, with the magnetic impurity of Section [9.7](#sec-9-7).
:::
