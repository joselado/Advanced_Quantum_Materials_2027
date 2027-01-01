::: {.widget name="aahstates" title="Localization in a quasicrystal"}
For $V_0<2t$ the states of the quasicrystal extend over the whole chain, and for $V_0>2t$ they are localized. All of them change at the same $V_0$.

$$\begin{aligned}H&=-t\sum_n\left(c_n^\dagger c_{n+1}+\text{h.c.}\right)\\&\quad +V_0\sum_n\cos(2\pi qn+\phi)\,c_n^\dagger c_n\end{aligned}$$

Here $q=144/233$, which is close to the inverse of the golden ratio. The number of the state is counted from the lowest energy. The plot is the density of this state on a ring of $233$ sites, on a logarithmic axis. The map is $1/\mathrm{IPR}$ of [(9.12)](#eq-9-12) for the states from the lowest to the highest energy, in steps of four. It is roughly the number of sites where each state lives. All the states change at $V_0=2t$, for every energy. Above it the density falls as $e^{-2|n-n_0|/\xi}$ around its center $n_0$, with the same $\xi=1/\ln(V_0/2t)$ for all of them, and the dashed line has this slope. The size of the center is not the same for all the states. At $V_0=0$ most states are standing waves, which give $2/3$ of the sites and not all of them. The exercise *Extended and localized states in quasicrystals* of `session9.ipynb` gives the inverse localization length of every state against the potential.
:::
