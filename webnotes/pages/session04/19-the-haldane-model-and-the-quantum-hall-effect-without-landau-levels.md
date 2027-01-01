## The Haldane model and the quantum Hall effect without Landau levels {#sec-4-19 number="4.19"}

Does a quantized Hall conductance need a magnetic field? We will now see that it does not, since the Haldane model at zero field and a filled Landau level with the same Chern number are the same phase of matter.

This section is a recap of the Haldane model, which we built in Sections [3.10](#sec-3-10) and [3.10b](#sec-3-10b). We come back to it because it closes the argument of this session, where everything above needed a real magnetic field to give Landau levels.

We start from the honeycomb lattice with first-neighbor hopping, which has two Dirac cones at $K$ and $K'$. When a cone gets a mass, it gives half of a Chern number, with the sign of the mass times the chirality of the cone, equation [(3.8)](#eq-3-8). The chirality is opposite at $K$ and $K'$. A staggered onsite potential gives the same mass at both valleys, and then the two halves cancel and $C=0$. A purely imaginary second-neighbor hopping breaks time-reversal symmetry and gives masses of opposite sign at the two valleys. The two halves then add, which gives $C=\pm1$, an insulating bulk and a chiral edge state, all with $B=0$.

![The ribbon spectra of the two gapped honeycomb lattices of Section [3.10b](#sec-3-10b). On the left a staggered potential gives a gap with nothing inside. On the right the Haldane coupling gives one branch per edge that crosses the gap, with no magnetic field. Look at the dark and the light branch, which live on opposite edges.](figures/s03f05_masses.svg){panel="spec" alt="Two ribbon spectra, one with an empty gap and one with a branch from each edge crossing the gap."}

What this session adds is the **adiabatic connection** between the two routes. We start in the Haldane model at zero field, we switch on a real magnetic field, and then we switch off the Haldane coupling. For the parameters of the notebook, where the field and the Haldane coupling give the same Chern number, the bulk gap stays open at every step of this path and the chiral edge state survives. So the Chern insulator of the Haldane model and the quantum Hall state of the Landau levels are *topologically equivalent*. They are the same phase of matter, reached once with a magnetic field and once without it.

::: quiz
We start from the Haldane model at zero field. We switch on a magnetic field, and then we switch off the Haldane coupling. Which condition has to hold at every step?

- [x] The bulk gap stays open.

    This is true. The Chern number can change only if the gap closes. If the gap stays open all along the path, the two end points have the same Chern number.

- [ ] The magnetic field is zero.

    This is false. The path starts at zero field and then switches on a real magnetic field. At the end of the path the field is not zero.

- [ ] The Haldane coupling stays at the same value.

    This is false. The path ends by switching off the Haldane coupling, so at the end it is zero. If it stayed fixed, the end point would not be the ordinary quantum Hall state.
:::

::: notebookbox
**Notebook check-in:** [`session4.ipynb`](https://github.com/joselado/Advanced_Quantum_Materials_2027/blob/main/jupyter-notebooks/session4.ipynb), "Topological equivalence between the Quantum Hall state and a Chern insulator" (Challenge), and "Topological domains in the quantum Hall state" (Challenge)

Build the Haldane model and a quantum Hall ribbon, follow the straight line between the two Hamiltonians, and watch the bulk gap and the edge branches of the ribbon. The "topological domains" exercise puts the two halves of a ribbon in a field at onsite energies of opposite sign. The two halves then have Chern numbers of opposite sign, and the wall between them carries the chiral modes that the count of Section [4.5](#sec-4-5) gives.
:::

::: quiz
One system has a field and Landau levels, and the other has no field. Why do we call them the same phase?

- [ ] Because the magnetic field is only a gauge choice.

    This is false. The flux through a plaquette is gauge invariant, and the field cannot be removed by a gauge change. In the Haldane model the flux through the unit cell is zero while it is finite for the Landau levels, and the phase is the same.

- [ ] Because both have Landau levels.

    This is false. The Haldane model at zero field has dispersive bands and no flat Landau levels, yet its Chern number is $\pm1$, as the quantum Hall state with one filled level.

- [x] Because they have the same Chern number and edge states.

    This is true. A phase is defined by what cannot change without closing the gap. The Chern number is the same for both, and with it the chiral edge state. The field is only one of the two routes to it.
:::

::: {.widget name="halltochern" title="From the Chern insulator to the quantum Hall state"}
We go from the Chern insulator to the quantum Hall state without closing the gap of the bulk. One chiral branch stays at each edge all along the path.

$$\begin{aligned}H&=-t\sum_{\langle ij\rangle}e^{i\nu\theta_{ij}}c_i^\dagger c_j-0.2\,t\,\nu\sum_ic_i^\dagger c_i\\&\quad +i(1-\nu)\,t_2\sum_{\langle\langle ij\rangle\rangle}\eta_{ij}\,e^{i\nu\theta_{ij}}c_i^\dagger c_j\end{aligned}$$

Here $\theta_{ij}$ is the phase [(4.4)](#eq-4-4) of the field $B$ on each bond. The sign $\eta_{ij}$ is $+1$ when the second-neighbor path from $j$ to $i$ turns right and $-1$ when it turns left. We use $t_2=0.061t$, which is `add_haldane(0.07)`. The gap of the bulk never closes and $C=1$ on the whole path, so the two ends are the same phase. The second plot compares the bulk states of this ribbon of width 20 with the infinite lattice. The exercise *Topological equivalence between the Quantum Hall state and a Chern insulator* of `session4.ipynb` draws the ribbon at six values of $\nu$.
:::

::: {.tryit notebook="session4.ipynb" cell="Topological equivalence between the Quantum Hall state and a Chern insulator"}
Run the cell, which goes from the Chern insulator at `nu = 0` to the quantum Hall state at `nu = 1`. The field grows as $\nu$ and the Haldane coupling decreases as $1-\nu$, so the field is uniform at every step. Follow the branch that crosses the gap in the first panel. It stays connected to the edge branch of the last panel, and it does not disappear at any step of the path. Then make the ribbon wider with `W`, and the gap of the bulk stays open. Note that the sum $\nu H_\mathrm{QH}+(1-\nu)H_\mathrm{C}$ of the two matrices is another path. It does not describe a uniform field, and in a wide ribbon its gap closes.
:::

::: comesback
- In Section [4.20](#sec-4-20) the Chern insulator at zero field is realized in Cr-doped (Bi,Sb)$_2$Te$_3$ and in twisted graphene on boron nitride.
- In Section [6.16](#sec-6-16) the magnons of a honeycomb magnet get the Haldane coupling from a Dzyaloshinskii-Moriya interaction, with $t_2=DS$.
- In Section [9.8](#sec-9-8) a vacancy in the Haldane model binds a state inside the gap, which tells it apart from a trivial insulator with the same gap.
:::
