::: {.widget name="impurityldos" title="Waves around an impurity"}
An impurity makes waves in the density of states around it, which STM measures. Their period comes from the contour of the band at the energy $E$.

$$H=-t\sum_{\langle ij\rangle}c_i^\dagger c_j+v_0\,c_0^\dagger c_0$$

The impurity is one site with the onsite energy $v_0=3t$, and the map is the LDOS around it minus the LDOS of the clean lattice. Each square is one site. When the contour is curved, the change falls as $1/r$ far from the impurity, and the broadening of $0.03t$ damps it further. Another strength of the impurity changes only the amplitude and the phase. Compare $E=-3.4t$ with $E=-0.6t$, which have the same period along $x$ and very different contours. The exercise *Impurities in a 2d metal* of `session9.ipynb` computes the LDOS at one energy for a stronger impurity.
:::
