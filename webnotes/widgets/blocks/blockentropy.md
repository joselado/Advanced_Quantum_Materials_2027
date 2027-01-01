::: {.widget name="blockentropy" title="Entropy of a block"}
With a gap the entropy of a block stops growing with its length. Without a gap it always grows, and a fixed bond dimension $\chi$ is not enough.

$$\begin{aligned}H&=-\sum_nt_n\left(c_n^\dagger c_{n+1}+\text{h.c.}\right)\\t_n&=1+(-1)^n\,\delta\end{aligned}$$

The chain is infinite, with free spinless fermions at half filling and the hoppings $1\pm\delta$, which is also an XX chain of spins. A block has two ends, so an MPS holds at most $2\log\chi$, and $\chi$ has to be large enough for the blocks that cut strong bonds too. With a gap the entropy saturates. At $\delta=0$ the length of the longest block that fits grows as $\chi^6$. Note that the limit is necessary and not sufficient, since the error depends on the weights that we drop. The exercise *Bond dimension dependence of the entanglement entropy* of `session7.ipynb` shows for the Heisenberg chain how a small $\chi$ limits the entropy.
:::
