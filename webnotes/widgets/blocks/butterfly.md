::: {.widget name="butterfly" title="Hofstadter butterfly"}
The color shows the Hall conductivity in the gaps of the square lattice in a magnetic field. At small flux the thin lines with no color are the Landau levels.

$$H=-t\sum_{\langle ij\rangle}e^{i\theta_{ij}}\,c_i^\dagger c_j$$

Here $\theta_{ij}$ is the phase of the Peierls substitution [(4.4)](#eq-4-4) on each bond, and the phases around a plaquette add to $2\pi\phi$. The color is $C$ in the gaps, the Hall conductivity in units of $e^2/h$, with the sign of an electron as in Section [4.4](#sec-4-4). Points with no color are in a band, closer than $0.025\,t$ to one, or outside all the bands. At small flux the thin lines with no color are the Landau levels, of electrons at the bottom and of holes at the top. At larger flux they split into more bands, and this picture is called the **Hofstadter butterfly**. In a gap there are $n=s+C\phi$ electrons per site, with integers $s$ and $C$. The density of states has a broadening of $0.03\,t$, so it is not zero in a narrow gap. The exercise *Imaging the magnetic field dependence in the Landau levels* of `session4.ipynb` computes the corner at small flux.
:::
