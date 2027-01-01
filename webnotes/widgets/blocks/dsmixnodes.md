::: {.widget name="dsmixnodes" title="Nodes with s-wave and d-wave pairing"}
An s-wave part $\Delta_s$ moves the nodes of a d-wave superconductor along the Fermi surface. When they meet in pairs, a gap opens.

$$\begin{aligned}H(\mathbf k)&=\varepsilon(\mathbf k)\,\tau_z+\Delta(\mathbf k)\,\tau_x\\\Delta(\mathbf k)&=\Delta_s+\Delta_0\left(\cos k_x-\cos k_y\right)\end{aligned}$$

Here $\varepsilon(\mathbf k)=-2t(\cos k_x+\cos k_y)-\mu$. We take the sum of two terms of [(5.14)](#eq-5-14) with real weights, which is an example that we add. The symmetry of the square lattice keeps the two terms apart, so the mixture needs a distortion that makes $x$ and $y$ different. The nodes, drawn as rings, leave the diagonals and move along the Fermi surface towards the $k_x$ axis. There they meet in pairs, and a larger $\Delta_s$ opens a gap on the whole Fermi surface. The smaller the Fermi surface is, the smaller is the $\Delta_s$ that removes them. We use $\Delta_0=0.5t$, larger than in the figure above, which does not move the nodes. The exercise *Unconventional singlet superconducting orders* of `session5.ipynb` plots the two terms separately.
:::
