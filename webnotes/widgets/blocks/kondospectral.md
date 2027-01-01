::: {.widget name="kondospectral" title="Gap of the Kondo lattice"}
The hybridization $\gamma_K$ mixes the conduction electrons with the spinons and separates the two bands. ARPES measures this weight.

$$H(k)=\begin{pmatrix}-2t\cos k&-\gamma_K\\-\gamma_K&2\chi\cos k\end{pmatrix}$$

The hybridization $\gamma_K$ is the one of [(8.21)](#eq-8-21), and $\chi$ is the hopping of the spinons of [(8.15)](#eq-8-15). We take the chain, where the conduction band is $-2t\cos k$ and the spinon band is $2\chi\cos k$. The color is the weight of the conduction electrons, with a broadening of $0.1\,t$, and ARPES measures the part below the Fermi level. For $\chi=0$ every $\gamma_K>0$ gives a gap. For $\chi<0$ the spinon band grows with $k$ as the conduction band does, and the indirect gap closes at $\chi=-\gamma_K^2/4t$. For $\chi>0$ the two bands have opposite slopes, and the gap becomes larger with $\chi$. Here $\gamma_K$ and $\chi$ are two free parameters, and we do not compute them self-consistently. The exercise *Quantum magnetism in the Kondo lattice* of `session8.ipynb` computes this weight on the triangular lattice.
:::
