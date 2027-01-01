::: {.widget name="majoranalength" title="Majorana modes and the length of the chain"}
The two Majorana modes at the ends of a short chain overlap and move away from zero energy. In a longer chain they come back to zero.

$$\begin{aligned}H&=-t\sum_n\left(c_n^\dagger c_{n+1}+\text{h.c.}\right)\\&\quad -\mu\sum_nc_n^\dagger c_n\\&\quad +\Delta\sum_n\left(c_nc_{n+1}+\text{h.c.}\right)\end{aligned}$$

The number of sites $L$ is the $N$ of [(5.21)](#eq-5-21). This is the chain of [(5.19)](#eq-5-19) with $\Delta=0.14t$. For $\mu<2t$, the topological phase of [(5.22)](#eq-5-22) in the next section, the two end modes have tails, so they overlap and move away from zero energy. The overlap falls as $e^{-L/\xi}$ with $\xi=7$ sites. It also oscillates with $L$ and $\mu$, and it vanishes along the narrow lines of the map. The exercise *Emergence of Majorana modes as a function of the size of the superconductor* of `session5.ipynb` computes the densities of states for even $L$ at $\mu=-0.3t$. They are the ones at $\mu=0.3t$ with $E$ replaced by $-E$.
:::
