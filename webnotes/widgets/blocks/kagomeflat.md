::: {.widget name="kagomeflat" title="Flat band of the kagome lattice"}
The top band of the kagome lattice stays flat when the two kinds of triangles have different hoppings $t$ and $t'$. A second-neighbor hopping $t_2$ gives it a width.

$$\begin{aligned}H&=-t\sum_{\langle ij\rangle\in\triangle}c_i^\dagger c_j-t'\sum_{\langle ij\rangle\in\triangledown}c_i^\dagger c_j\\&\quad -t_2\sum_{\langle\langle ij\rangle\rangle}c_i^\dagger c_j\end{aligned}$$

Each site of the kagome lattice belongs to two triangles, which are of two kinds. We take the hopping $-t$ in the triangles of one kind and $-t'$ in the other, and a second-neighbor hopping $-t_2$. For $t_2=0$ the top band is flat at $t+t'$ for any ratio $t'/t$, since the two paths to a site outside the hexagon belong to the same triangle and still cancel. The ratio only opens a gap at $K$ between the two other bands. With $t_2$ an electron has a path out of the hexagon that does not cancel, and the top band gets a width of $6|t_2|$. The map is the energy of this band measured from $t+t'$, so it has no color when the band is flat. The exercise *Infinite two-dimensional graphene* of `session2.ipynb` also gives the kagome bands, for $t_2=0$ and $t'=t$ and with the opposite sign of the hopping.
:::
