::: {.widget name="quenchentropy" title="Entropy after a quench"}
After a quench the entropy of the chain grows with time. So an MPS needs a larger and larger bond dimension $\chi$ to hold the state.

$$H=-J\sum_n\sigma^z_n\sigma^z_{n+1}-h\sum_n\sigma^x_n$$

Here $h$ is the transverse field after the quench. This is the chain of [](#sch:s07:quench_entropy), with all the spins up at $t=0$. In a long chain each doubling of $\chi$ adds about the same time. The map is the entropy for each cut, which first grows in the same way for all of them. The fastest excitations move by $2\min(J,h)/\hbar$ sites per unit of time, which gives the dashed lines, called a light cone. After them a cut feels the closer end of the chain, and later its entropy stops growing.
:::
