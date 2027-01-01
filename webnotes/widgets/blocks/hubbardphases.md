::: {.widget name="hubbardphases" title="Magnetic order of the Hubbard chain"}
In mean field the Hubbard chain at half filling is an antiferromagnet. Far from half filling, a large $U$ gives a ferromagnet.

$$\begin{aligned}H&=-t\sum_{n\sigma}\left(c_{n\sigma}^\dagger c_{n+1,\sigma}+\text{h.c.}\right)\\&\quad +U\sum_nc_{n\uparrow}^\dagger c_{n\uparrow}c_{n\downarrow}^\dagger c_{n\downarrow}\end{aligned}$$

For each point we solve the mean field from three guesses, a metal, a ferromagnet and an antiferromagnet, and we keep the solution with the lowest energy. At $n=1$ it is the antiferromagnet, which is an insulator. Far from half filling the chain goes from the metal to the saturated ferromagnet with a jump. Note that our cell has two sites, so we only compare states that repeat after one or two sites. Away from $n=1$ a magnetic wave with the momentum $2k_F=\pi n$ joins the two Fermi points and can have a lower energy, and this map leaves it out. The exercise *Magnetic order driven by interactions in a chain* of `session6.ipynb` compares the two magnets at $U=6t$.
:::
