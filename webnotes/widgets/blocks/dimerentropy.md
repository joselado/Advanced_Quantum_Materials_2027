::: {.widget name="dimerentropy" title="Entropy of a dimerized chain"}
The coupling $J_2$ between the dimers changes the entropy of each cut of the chain. At $J_2=0$ only a cut through a dimer has entropy.

$$\begin{aligned}H&=J_1\sum_n\mathbf S_{2n}\cdot\mathbf S_{2n+1}\\&\quad +J_2\sum_n\mathbf S_{2n+1}\cdot\mathbf S_{2n+2}\end{aligned}$$

This is a Heisenberg chain with 12 spins, with $J_1=1$ inside the dimers and $J_2$ between them. We find the ground state by exact diagonalization and compute the entropy of the first $l$ spins. At $J_2=0$ this is the product of singlets of [(7.8)](#eq-7-8), and the entropy is $\log 2$ for a cut through a dimer and zero for a cut between dimers. Switch on $J_2$ and see how each cut changes.
:::
