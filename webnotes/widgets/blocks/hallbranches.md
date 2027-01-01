::: {.widget name="hallbranches" title="Edge branches and Landau levels"}
At each edge, the number of branches that cross $\mu$ is the number of filled Landau levels. It changes by one when $\mu$ goes through a level.

$$H=-t\sum_{\langle ij\rangle}e^{i\theta_{ij}}\,c_i^\dagger c_j$$

Here $\theta_{ij}$ is the phase of the Peierls substitution [(4.4)](#eq-4-4) on each bond, and the phases around a plaquette add to $2\pi\phi$. This is a ribbon of the square lattice with the magnetic flux $\phi$ per plaquette and the chemical potential $\mu$. The flat parts of the bands are the Landau levels, and the colored parts are the states close to one edge or to the other edge. The map counts the filled Landau levels of the infinite lattice, which is $|C|$ of the bulk and also the number of branches that cross $\mu$ at each edge. This number changes by one when $\mu$ goes through a level. In the red lines $\mu$ is closer than $0.05\,t$ to a level. At the level the bulk is not an insulator, and the number is not defined. A larger flux moves the levels up and away from each other, so fewer branches cross the same $\mu$. For the lowest flux the orbits are large, so some edge states reach far into the ribbon and have a pale color. The exercise *Bands in the conventional quantum Hall state* of `session4.ipynb` computes this ribbon at $\phi=0.02$.
:::
