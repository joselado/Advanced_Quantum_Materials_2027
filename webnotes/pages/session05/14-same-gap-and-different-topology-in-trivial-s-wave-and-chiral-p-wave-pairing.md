## Same gap and different topology in trivial s-wave and chiral p-wave pairing {#sec-5-14 number="5.14"}

Can two superconductors with the same gap on the same Fermi surface be two different phases of matter? They can, since for a single Fermi pocket the Chern number of the BdG bands is $0$ for s-wave pairing and $\pm2$ for chiral p-wave pairing. Only the second one has states at its edges.

::: {.recall eq="3.4"}
This is the Chern number of Section [3.5](#sec-3-5), the integral of the Berry curvature $\Omega_n(k)$ over the Brillouin zone divided by $2\pi$, summed over the filled bands $n$. For a superconductor the filled bands are the BdG bands below zero energy, and here we use only the integer $C$, computed in the same way from these bands.
:::

This is the central point of the whole session. Let us compare plain s-wave pairing, $\Delta(\mathbf k) = \Delta_0$, with **chiral p-wave** pairing.

::: key
The chiral p-wave pairing is

$$\Delta_{p+ip}(\mathbf k) = \Delta_0\left(\sin k_x + i \sin k_y\right). \tag{5.15}$$

It can gap the same Fermi surface as the s-wave pairing $\Delta_0$. For a single Fermi pocket around one zero of $\Delta_{p+ip}(\mathbf k)$, as for $0<|\mu|<4t$ on the square lattice, the BdG bands below zero have $C=\pm2$, one unit from each spin block. For s-wave pairing $C=0$, and the chiral pairing also gives $C=0$ when the Fermi level is outside the band.
:::

This pairing is an odd-parity, spin-triplet order, in agreement with [(5.12)](#eq-5-12) since $\Delta_{p+ip}(-\mathbf k) = -\Delta_{p+ip}(\mathbf k)$. A measurement of the bulk gap alone cannot distinguish it from the s-wave pairing. What distinguishes them is the winding of the *phase* of $\Delta(\mathbf k)$ when $\mathbf k$ goes once around the Fermi surface. This phase is constant for s-wave, and it makes one full turn for $p+ip$, as shown in Figure [5.4](#fig:s05:topology).

You can think of the Chern number as a count of this winding, as the fold below shows. The trivial s-wave state has Chern number $0$, while the chiral p-wave state has Chern number $\pm 2$. For a pocket around $\Gamma$ or $(\pi,\pi)$ the sign is set by the chirality, $p_x + ip_y$ or $p_x - ip_y$, together with the side of the Fermi surface, filled or empty states inside the pocket.

::: {.steps title="Why the winding of Δ gives one Chern unit per block"}
Each spin block of the BdG Hamiltonian has the form [(5.8)](#eq-5-8), a $2\times2$ matrix that we write with the Pauli matrices $\tau$ that act on the electron and the hole,

$$h_{\text{BdG}}(\mathbf k) = \begin{pmatrix} b_z & b_x - i b_y \\ b_x + i b_y & -b_z\end{pmatrix} = \mathbf b(\mathbf k)\cdot\boldsymbol\tau, \qquad \mathbf b = \left(\mathrm{Re}\,\Delta,\ -\mathrm{Im}\,\Delta,\ \varepsilon\right).$$

The two energies are $\pm|\mathbf b|$, which is [(5.9)](#eq-5-9), and the eigenvectors depend only on the direction $\hat{\mathbf b}=\mathbf b/|\mathbf b|$, which is a point on the unit sphere. As $\mathbf k$ covers the Brillouin zone, $\hat{\mathbf b}$ covers the sphere a whole number of times, and the Chern number of the lower band counts these times, with a sign for the orientation. This is the same counting as for the gapped Dirac cone [(3.7)](#eq-3-7) of Section [3.10](#sec-3-10), where the plane of momenta around one Dirac point covers half of the sphere and gives the half-integer [(3.8)](#eq-3-8).

The simplest case is s-wave pairing, with a real $\Delta=\Delta_0$. Then $b_y=0$ everywhere, so $\hat{\mathbf b}$ stays on the half circle of the sphere with $b_y=0$ and $b_x>0$. It covers no area, and $C=0$.

For the chiral p-wave we take a pocket of filled states around $\Gamma$, such as the square lattice with $\varepsilon(\mathbf k)=-2t(\cos k_x+\cos k_y)-\mu$ and $-4t<\mu<0$. Inside the pocket $\varepsilon<0$, so $\hat{\mathbf b}$ is on the southern half of the sphere, and on the Fermi surface $\varepsilon=0$, so $\hat{\mathbf b}$ is on the equator. Since the phase of $\Delta_{p+ip}$ winds once around the Fermi surface, $\hat{\mathbf b}$ goes once around the equator. To count the coverings we take one point of the sphere, the south pole, and count the momenta that reach it. It needs $\Delta=0$ and $\varepsilon<0$. The pairing [(5.15)](#eq-5-15) vanishes only at $\Gamma$, $(\pi,0)$, $(0,\pi)$ and $(\pi,\pi)$, and only $\Gamma$ is inside the pocket, so the south pole is reached once and $|C|=1$.

The chiral p-wave of the notebook and of pyqula is a spin triplet whose pairs have one spin up and one spin down. Such a triplet enters the basis [(5.6)](#eq-5-6) with $\Delta(\mathbf k)$ in one spin block and $-\Delta(\mathbf k)$ in the other. The change $\Delta\to-\Delta$ turns $\mathbf b$ by $\pi$ around the axis $b_z$, which changes neither the covering nor its sign, so the two blocks have the same $C$ and together they give $\pm2$. With the Berry curvature of Session 3 and a pocket of filled states around $\Gamma$, the block of $p_x+ip_y$ has $C=+1$ and the block of $p_x-ip_y$ has $C=-1$. A pocket of empty states, around $(\pi,\pi)$ for $0<\mu<4t$, reverses both signs. The ribbon of [](#sch:s05:g4_pwave_ribbon) also has a Fermi surface that encloses empty states, around $\Gamma$, and its pairing is $p_x+ip_y$ close to $\Gamma$, so there the total is $C=-2$.
:::

![Two gaps that a spectroscopy experiment cannot distinguish, seen from above. Each dial is the phase of $\Delta(\mathbf k)$, an arrow in the complex plane, drawn at the point of the Fermi pocket where it is evaluated. (a) For $s$-wave pairing this phase is the same everywhere, with winding number zero. (b) For chiral $p$-wave pairing [(5.15)](#eq-5-15) the phase instead follows the direction of $\mathbf k$, so $\Delta$ draws a loop that encircles the origin once. (c) The consequence in a finite sample. The trivial state is gapped also at its boundary. The chiral state must have $|C|$ gapless branches on each edge, all going in the same direction, and in the opposite direction on the opposite edge.](figures/s05f04_topology.svg){#fig:s05:topology number="5.4"}

This has the consequence that we expect from the bulk-boundary correspondence. In a finite system, the s-wave superconductor stays gapped everywhere, both in the bulk and at the edge, in the same way as a trivial insulator with Chern number zero. The chiral p-wave superconductor, on the other hand, is gapped in the bulk but has gapless *chiral* edge modes. On one edge there are $|C|$ branches that all propagate in the same direction. Here there are two, one from each of the two spin blocks. The opposite edge has the same number of branches, which propagate in the opposite direction, as a state with Chern number $\pm 2$ must have.

The two ribbons are computed with pyqula in [](#sch:s05:g4_pwave_ribbon), for the triangular lattice with `h.add_onsite(-3.0)`, as in the notebook, and with `delta=0.4` for both pairings. For the bulk, `h.get_chern()` gives $C=0$ for the s-wave and $C=-2$ for the chiral p-wave. The edge modes of the chiral p-wave turn out to be fractions of an electron in a very specific and exact sense, since they are Majorana modes. The rest of this session is about what this means.

![The BdG spectrum of a ribbon of the triangular lattice with (a) s-wave and (b) chiral p-wave pairing, computed with pyqula. The ribbon is 20 sites wide and periodic along $x$, with the energy in units of the hopping $t$. The color is the mean position $y$ of each state across the ribbon, red at one edge and blue at the other. The two gaps do not have the same size here. Look at the states inside the gap, since they tell the two panels apart. In (a) there are none. In (b) two lines cross the gap in opposite directions, one at each edge, and each line is two branches, one from each spin block.](figures/web/session05/g4_pwave_ribbon.svg){#sch:s05:g4_pwave_ribbon alt="Two band structures of a ribbon against the momentum. On the left all the bands are grey and leave an empty gap around zero energy. On the right a red line and a blue line cross the gap and meet at zero momentum." script="g4_pwave_ribbon.py"}

The edge of a Chern insulator, which we built in Section [3.10](#sec-3-10) and Section [3.10b](#sec-3-10b), is the model for what we expect here. The figure below shows it again.

![The chiral edge states of a Chern insulator. The chiral $p$-wave superconductor has the same structure, with Majorana branches instead of electron branches.](figures/s03f01_chiraledge.svg){alt="A gapped bulk with a chiral channel running along its edge, and a channel that goes around an impurity."}

::: quiz
Two pairings act on the same band,

$$\Delta_s=\Delta_0, \qquad \Delta_{p+ip}(\mathbf k)=\Delta_0\left(\sin k_x+i\sin k_y\right).$$

Both open a full gap, and $\Delta_0$ can have any size. Which quantity tells us that they are two different phases?

- [ ] The smallest energy of the bulk bands.

    This is false. Take the square lattice with $\varepsilon(\mathbf k)=-2t(\cos k_x+\cos k_y)-\mu$, $\mu=-2t$ and $\Delta_0=0.2t$. The smallest energy is $0.2t$ for both pairings, so a spectroscopy of the bulk does not tell them apart.

- [ ] The number of Fermi pockets.

    This is false. The pockets belong to the normal state $\varepsilon(\mathbf k)$, which is the same for both pairings. On the square lattice at $\mu=-2t$ both have one pocket, around $\Gamma$.

- [x] The Chern number of the BdG bands below zero.

    This is true. The phase of $\Delta_{p+ip}$ winds once around the Fermi surface, and the phase of $\Delta_s$ does not. So on a single pocket $C=\pm2$ for the chiral pairing, one unit from each spin block, and $C=0$ for the s-wave pairing.
:::

::: quiz
We replace $p_x+ip_y$ by $p_x-ip_y$, and the bulk gap does not change. What happens to the edge modes of a ribbon?

- [ ] They disappear, since the order is no longer chiral.

    This is false. The order $p_x-ip_y$ is chiral too, with the opposite winding. Its Chern number has the opposite sign and the same size $2$, so it is not $0$, and two edge branches are still required.

- [x] They stay, and each of them runs in the opposite direction.

    This is true. The Chern number changes sign, for example from $+2$ to $-2$ for a pocket of filled states around $\Gamma$. The number $|C|=2$ of branches does not change, and their direction on a given edge flips.

- [ ] They stay the same, since the gap is the same.

    This is false. The same gap does not fix the direction. The sign of the Chern number sets it, so a branch that moves right on the top edge now moves left.
:::

::: quiz
Each picture is the BdG spectrum of a ribbon, for one of three pairings. The color is the position of a state across the ribbon. Blue and red are the two edges, and grey is the middle. Which ribbon comes from a bulk with $C=\pm2$?

- [ ] ![A ribbon spectrum with grey bands only, where the bands above and below zero energy almost touch at three momenta.](figures/web/session05/g4_quiz_ribbon_fwave.svg)

    This is false. This is the nodal f-wave pairing. Its gap vanishes on the lines from $\Gamma$ to $M$, which cross the Fermi surface, so the bulk has no gap. The grey bulk states come close to zero near $k=0$ and $k=\pm1.3$, and no state sits at an edge. Without a gap the Chern number is not defined.

- [x] ![A ribbon spectrum with grey bands and a red line and a blue line that cross the gap and meet at zero momentum.](figures/web/session05/g4_quiz_ribbon_chiral.svg)

    This is true. This is the chiral p-wave pairing. The red line and the blue line cross the gap at the two edges, in opposite directions, and each line is two branches. The bulk has $C=-2$, which gives $|C|=2$ branches at each edge.

- [ ] ![A ribbon spectrum with grey bands only and an empty gap around zero energy.](figures/web/session05/g4_quiz_ribbon_swave.svg)

    This is false. This is the s-wave pairing. The gap of the ribbon is empty, with the smallest energy $0.40$, which is the $\Delta$ of the bulk, and the bulk has $C=0$.
:::

::: {.widget name="pwavemix" title="From topological to trivial pairing"}
With a small s-wave part $\Delta_s$ the p-wave superconductor keeps its edge branches. When $\Delta_s$ is large enough the gap closes, and they disappear.

$$\begin{gathered}H(\mathbf k)=\begin{pmatrix}\varepsilon(\mathbf k)&\Delta(\mathbf k)\\\Delta(\mathbf k)^*&-\varepsilon(\mathbf k)\end{pmatrix}\\[3pt]\Delta(\mathbf k)=\Delta_0\left(\sin k_x+i\sin k_y\right)+i\Delta_s\end{gathered}$$

Here $\varepsilon(\mathbf k)=-2t(\cos k_x+\cos k_y)-\mu$. This is one spin block, and in the other one $\Delta_0$ has the opposite sign. This mixture of a triplet and a singlet is an example that we add, and it needs a crystal without inversion symmetry. The map is the smallest energy of the infinite lattice times the Chern number. The gap closes when a zero of the pairing is on the Fermi surface, at $\Delta_s=\Delta_0|\sin k_F|$ with $\cos k_F=|\mu|/2t-1$. This holds for $|\mu|<4t$. For $\mu<0$ this $k_F$ is the Fermi momentum on the $k_y$ axis, and for $\mu>0$ it is measured from $(\pi,\pi)$ and not from $\Gamma$. For a smaller $\Delta_s$ we have $|C|=2$, and the edge branches cross zero energy. For a larger $\Delta_s$ we have $C=0$, and no edge branch does. We use $\Delta_0=0.8t$. The exercise *Trivial and topological superconducting order parameters, edge spectra* of `session5.ipynb` compares the two pairings alone, on the triangular lattice.
:::

:::: problem
On a small Fermi pocket around $\Gamma$ we take the circle $\mathbf k=0.3\,(\cos\theta,\sin\theta)$. Show that the phase of $\Delta_{p+ip}(\mathbf k)=\Delta_0(\sin k_x+i\sin k_y)$ winds once around the origin as $\theta$ goes from $0$ to $2\pi$, and minus once for $p_x-ip_y$. Then find the smallest and the largest $|\Delta_{p+ip}|$ on the circle.

::: solution
On the circle the pairing is

$$\frac{\Delta_{p+ip}}{\Delta_0}=\sin(0.3\cos\theta)+i\sin(0.3\sin\theta).$$

Since $\sin x$ has the sign of $x$ for $|x|<\pi$, the real part has the sign of $\cos\theta$ and the imaginary part the sign of $\sin\theta$. So $\Delta_{p+ip}$ is always in the same quadrant of the complex plane as $\mathbf k$, and it crosses the two axes at the same angles $\theta=0,\pi/2,\pi,3\pi/2$. As $\theta$ goes once around, the phase goes once around in the same direction, which is the winding $+1$. For $p_x-ip_y$ the imaginary part changes sign, the phase turns in the opposite direction, and the winding is $-1$.

For the modulus we use $\sin^2x\approx x^2-x^4/3$, which gives

$$\frac{|\Delta_{p+ip}|^2}{\Delta_0^2}=\sin^2(0.3\cos\theta)+\sin^2(0.3\sin\theta)\approx 0.09-\frac{0.3^4}{3}\left(\cos^4\theta+\sin^4\theta\right).$$

The last factor is $1$ on the axes and $1/2$ on the diagonals. So the smallest value is at $\theta=0$, with $\sin^2 0.3=0.0873$, and the largest at $\theta=\pi/4$, with $2\sin^2(0.3/\sqrt2)=0.0887$. The modulus $|\Delta_{p+ip}|$ goes from $0.2955\Delta_0$ to $0.2978\Delta_0$, within $2\%$ of $0.3\Delta_0$.

STM and ARPES measure $|\Delta|$ and not its phase. For a weak pairing, with $\Delta_0$ much smaller than $tk_F=0.3t$, they see on such a pocket an almost uniform gap, close to that of an s-wave pairing $0.3\Delta_0$. The winding, which gives the Chern number, does not show up in the size of the gap, and it shows up in the states at the edge.
:::
::::

::: notebookbox
**Notebook check-in:** [`session5.ipynb`](https://github.com/joselado/Advanced_Quantum_Materials_2027/blob/main/jupyter-notebooks/session5.ipynb), "Trivial and topological superconducting order parameters, bulk spectra" (Core), and "\...edge spectra" (Core)

Build the s-wave and chiral p-wave BdG Hamiltonians next to each other, and check that their bulk spectra look similar, since both are gapped with a comparable gap size. Then move to a ribbon geometry and check that only the p-wave case has gapless chiral edge states, with branches of opposite velocity on the two edges of the ribbon. This is the distinction that the Chern number makes.
:::

::: {.tryit notebook="session5.ipynb" cell="Trivial and topological superconducting order parameters, bulk spectra"}
In the cell, `plot_case("chiral_pwave",0.4)` writes the Chern number in the title. Change `0.4` to `0.8`. The Chern number keeps its magnitude 2 as long as the gap stays open, and the $s$-wave case keeps zero.
:::

::: comesback
- In Section [5.16](#sec-5-16) the one-dimensional version of a topological superconductor, the Kitaev chain, has a Majorana zero mode at each end.
- In Section [6.16](#sec-6-16) the Chern number of a band is computed once more, now for magnons, which also have chiral edge modes.
- In Section [9.8](#sec-9-8) a vacancy in a chiral spin-triplet superconductor gives a mode inside the gap, which tells it apart from a trivial $s$-wave state with a full gap on the same Fermi surface.
:::
