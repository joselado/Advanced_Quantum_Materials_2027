::: {.widget name="cdwloop" title="The self-consistent loop"}
We follow the charges of the chain after each pass of the mean-field loop. For a small $V$ the loop needs many passes to converge.

$$\begin{aligned}H&=-t\sum_n\left(c_n^\dagger c_{n+1}+\text{h.c.}\right)\\&\quad +V\sum_nc_n^\dagger c_n\,c_{n+1}^\dagger c_{n+1}\end{aligned}$$

We take the infinite chain [(1.6)](#eq-1-6) at half filling and zero temperature, with only the Hartree terms. The guess is $0.6$ and $0.4$, as on the four sites of Figure [1.4](#fig:s01:mfloop), but the infinite chain gives other charges. At large $V$ a few passes are enough. At small $V$ the loop is slow, and if we stop too early the imbalance is wrong. The dashed lines solve the gap equation of the steps above. The exercise *Symmetry breaking in the spinless fermionic chain* of `session1.ipynb` scans $V$ and keeps only the end of the loop.
:::
