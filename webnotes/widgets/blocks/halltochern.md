::: {.widget name="halltochern" title="From the Chern insulator to the quantum Hall state"}
We go from the Chern insulator to the quantum Hall state without closing the gap of the bulk. One chiral branch stays at each edge all along the path.

$$\begin{aligned}H&=-t\sum_{\langle ij\rangle}e^{i\nu\theta_{ij}}c_i^\dagger c_j-0.2\,t\,\nu\sum_ic_i^\dagger c_i\\&\quad +i(1-\nu)\,t_2\sum_{\langle\langle ij\rangle\rangle}\eta_{ij}\,e^{i\nu\theta_{ij}}c_i^\dagger c_j\end{aligned}$$

Here $\theta_{ij}$ is the phase [(4.4)](#eq-4-4) of the field $B$ on each bond. The sign $\eta_{ij}$ is $+1$ when the second-neighbor path from $j$ to $i$ turns right and $-1$ when it turns left. We use $t_2=0.061t$, which is `add_haldane(0.07)`. The gap of the bulk never closes and $C=1$ on the whole path, so the two ends are the same phase. The second plot compares the bulk states of this ribbon of width 20 with the infinite lattice. The exercise *Topological equivalence between the Quantum Hall state and a Chern insulator* of `session4.ipynb` draws the ribbon at six values of $\nu$.
:::
