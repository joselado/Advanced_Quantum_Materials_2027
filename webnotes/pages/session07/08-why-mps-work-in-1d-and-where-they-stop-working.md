## Why MPS work in 1D {#sec-7-8 number="7.8a"}

Why are small matrices of a fixed size enough to describe a gapped chain of any length? We will now see that an MPS of bond dimension $\chi$ can hold at most $\log \chi$ of entanglement entropy across a bond. The area law says that a gapped chain needs only a fixed amount, so a fixed $\chi$ is enough.

::: {.recall eq="7.5 7.9"}
The first equation is the matrix product state of Section [7.4](#sec-7-4), where each coefficient of the state is a product of $L$ matrices of size $\chi\times \chi$, and $\chi$ is the bond dimension. On an open chain the two ends are vectors. The second is the area law of Section [7.7](#sec-7-7). For the ground state of a gapped and local Hamiltonian, the entanglement entropy of a region $A$ grows with the size $|\partial A|$ of its boundary. In one dimension this boundary is one or two points.
:::

The area law is the missing piece that explains why the ansatz [(7.5)](#eq-7-5) is a good one. Let us cut an MPS at one bond, into a left part $A$ and a right part $B$. The two parts are joined only by the index of that bond, also called virtual index, which takes $\chi$ values. So the state is a sum of at most $\chi$ products of a state of $A$ and a state of $B$.

$$|\Psi\rangle = \sum_{\alpha=1}^{\chi} \lambda_\alpha\, |\alpha\rangle_A \otimes |\alpha\rangle_B.$$

Written with orthonormal states $|\alpha\rangle_A$ on the left and $|\alpha\rangle_B$ on the right, this sum is called the Schmidt decomposition. The numbers $\lambda_\alpha^2$ are the Schmidt weights, which add up to one. Therefore the reduced density matrix $\rho_A = \sum_\alpha
\lambda_\alpha^2 |\alpha\rangle_A
\langle\alpha|_A$ has rank at most $\chi$. Among all density matrices with rank $\le \chi$, the entropy [(7.6)](#eq-7-6) is maximal when all the eigenvalues are equal, $\lambda_\alpha^2 = 1/\chi$, and this gives the bound on the entanglement of an MPS.

::: key
An MPS with bond dimension $\chi$ holds across any bond an entanglement entropy of at most

$$S \;\le\; \log \chi. \tag{7.10}$$

Only $\chi$ equal Schmidt weights reach this value. A gapped chain longer than its correlation length needs the same $\chi$ for any length, for the same error at each bond. A state with a volume law would need $\chi\sim2^{L/2}$.
:::

::: {.steps title="From the rank of the reduced density matrix to the bound (7.10)"}
We write $p_\alpha=\lambda_\alpha^2$ for the eigenvalues of $\rho_A$. They are positive and $\sum_\alpha p_\alpha=1$, and the entropy [(7.6)](#eq-7-6) is $S=-\sum_\alpha p_\alpha\log p_\alpha$. Let us take the simplest case first, $\chi=2$, with the two weights $p$ and $1-p$,

$$S(p) = -p\log p-(1-p)\log(1-p), \qquad \frac{dS}{dp}=\log\frac{1-p}{p}.$$

The derivative vanishes only at $p=\tfrac12$, where $S=\log 2$, and $S$ goes to zero at $p=0$ and $p=1$. So two Schmidt terms hold at most $\log 2$, which is the singlet [(7.7)](#eq-7-7).

For $\chi$ weights we look for the largest $S$ with the condition $\sum_\alpha p_\alpha=1$, and we add it with a Lagrange multiplier $\mu$,

$$\frac{\partial}{\partial p_\alpha}\Big[-\sum_\beta p_\beta\log p_\beta-\mu\Big(\sum_\beta p_\beta-1\Big)\Big]=-\log p_\alpha-1-\mu=0.$$

This gives the same value for every $p_\alpha$, so $p_\alpha=1/\chi$. The second derivative of $S$ is $-1/p_\alpha<0$, meaning that this point is the maximum, and its value is

$$S=-\sum_{\alpha=1}^{\chi}\frac1\chi\log\frac1\chi=\log \chi.$$

A density matrix of rank lower than $\chi$ has fewer nonzero weights, and its largest entropy is the logarithm of its rank, which is smaller. So every MPS of bond dimension $\chi$ has $S\le\log \chi$, which is [(7.10)](#eq-7-10).
:::

Let us compare this bound with the area law [(7.9)](#eq-7-9). A 1D gapped ground state has an entanglement entropy that *saturates* at a finite value, which does not depend on the size of the subsystem. So a moderate and fixed bond dimension is already enough to describe it with a very small error. This is the quantitative reason why matrix product states are such a good ansatz in one dimension.

Geometrically, we can think of the full many-body Hilbert space as a large set, and MPS describe only a very small part of it, which is the part of area-law states. This part is reached with a bond dimension that stays moderate ($\chi \sim 10$, $100$) as long as we stay in the area-law regime. To reach a general state with a volume law, the bond dimension would have to become very large, $\chi \sim 2^{L/2}$, which is exponential in $L$. Figure [7.3](#fig:s07:ceiling) shows this comparison directly. It shows the upper limit $\log \chi$ given by [(7.10)](#eq-7-10) and the entropy that a gapped, a critical and a general state need when the subsystem grows. The critical chain is in between, since there $\chi$ must grow with the system, slowly but without bound.

![The bond dimension is an upper limit on the entanglement. The two horizontal bars are the largest entropy $\log \chi$ of an MPS, for $\chi=4$ and $\chi=16$, and $\ell$ is the size of the subsystem. The gapped curve saturates, so it stays below a fixed bar for any chain length. The critical curve is [(7.12)](#eq-7-12) with $c=1$ for a block with two ends, which cuts two bonds. Its limit is twice the bar, and the curve goes above this limit too at some size. The volume law, $S=\ell\log 2$, goes above both bars after a few sites. The entropy is drawn in bits, $S/\log 2$, and the curves are schematic. The labels of the drawing write the bond dimension as $M$.](figures/s07f03_entropyceiling.svg){#fig:s07:ceiling number="7.3"}

The bound [(7.10)](#eq-7-10) is reached only if all the Schmidt weights are equal, and in a real ground state they are not. The weights across the central bond of a chain with 16 sites, which we can still solve exactly, are shown in [](#sch:s07:schmidt_spectrum). They fall quickly, and they fall faster for the dimerized chain than for the uniform one, as we expect for a gapped state. Keeping the $\chi$ largest weights therefore gives an almost exact state.

![The Schmidt weights $\lambda_\alpha^2$ at the central bond of the ground state of an open Heisenberg chain with 16 sites, from exact diagonalization. The bonds alternate between $J_1=1$ and $J_2$, and the central bond is a $J_2$ bond. The weights fall by orders of magnitude, so a moderate $\chi$ keeps almost everything. Look at the dashed line at $\chi=16$, where the weight that we remove is $2\times10^{-7}$ for the uniform chain and $3\times10^{-11}$ for the dimerized one.](figures/web/session07/schmidt_spectrum.svg){#sch:s07:schmidt_spectrum alt="The Schmidt weights on a logarithmic scale against their index for a uniform and a dimerized chain, falling by many orders of magnitude, with a dashed line at index 16."}

::: quiz
A gapped chain of 50 sites is described accurately with a bond dimension $\chi$. What do we need for a gapped chain of 500 sites in the same phase?

- [x] About the same $\chi$, since the entropy saturates.

    This is true. In a gapped state the entropy across a bond is set by the correlation length and not by the length of the chain. The bound [(7.10)](#eq-7-10) then asks for the same $\chi$.

- [ ] About ten times larger $\chi$.

    This is false. The AKLT chain is exact with $\chi=2$ both for 50 and for 500 sites. The length of the chain does not enter in a gapped state.

- [ ] A smaller $\chi$, since the chain is longer.

    This is false. The central bond of the chain of 500 sites has the same entropy as the one of 50 sites, once both are longer than the correlation length. A smaller $\chi$ would drop weights that the first calculation had to keep.
:::

::: quiz
An MPS has the bond dimension $\chi=16$. Across one bond its entanglement entropy obeys

$$S\le\log \chi.$$

What is the largest entropy that one bond can hold?

- [x] $S=\log 16=4\log 2$

    This is true. The bound $S\le\log \chi$ is reached when the 16 weights are equal, and $\log 16=4\log 2$. The number of Schmidt terms is 16 but the entropy grows only as its logarithm.

- [ ] $S=16\log 2$

    This is false. The entropy of 16 equal weights is $\log16=4\log2$. The value $16\log2=\log65536$ would need $65536$ Schmidt terms.

- [ ] $S=8\log 2$

    This is false. The value $8\log2=\log256$ needs 256 equal Schmidt terms, and the MPS has only 16. The entropy is a logarithm of the number of terms and not a fraction of it.
:::

::: {.widget name="blockentropy" title="Entropy of a block"}
With a gap the entropy of a block stops growing with its length. Without a gap it always grows, and a fixed bond dimension $\chi$ is not enough.

$$\begin{aligned}H&=-\sum_nt_n\left(c_n^\dagger c_{n+1}+\text{h.c.}\right)\\t_n&=1+(-1)^n\,\delta\end{aligned}$$

The chain is infinite, with free spinless fermions at half filling and the hoppings $1\pm\delta$, which is also an XX chain of spins. A block has two ends, so an MPS holds at most $2\log\chi$, and $\chi$ has to be large enough for the blocks that cut strong bonds too. With a gap the entropy saturates. At $\delta=0$ the length of the longest block that fits grows as $\chi^6$. Note that the limit is necessary and not sufficient, since the error depends on the weights that we drop. The exercise *Bond dimension dependence of the entanglement entropy* of `session7.ipynb` shows for the Heisenberg chain how a small $\chi$ limits the entropy.
:::

:::: problem
A cut of a state has four Schmidt weights, $\lambda_\alpha^2=\tfrac12,\tfrac14,\tfrac18,\tfrac18$. Compute the entanglement entropy and compare it with the bound [(7.10)](#eq-7-10) for $\chi=4$. Then we keep only the two largest weights, which is an MPS with $\chi=2$ at this bond. Find the weight that we drop.

::: solution
The entropy is $S=-\sum_\alpha\lambda_\alpha^2\log\lambda_\alpha^2$, and each weight is a power of $\tfrac12$, so every term is a multiple of $\log 2$,

$$S=\tfrac12\log2+\tfrac14\log4+2\cdot\tfrac18\log8=\Big(\tfrac12+\tfrac12+\tfrac34\Big)\log2=1.75\log2=1.21.$$

The bound for $\chi=4$ is $\log4=2\log2=1.39$. The state stays below it, since its four weights are not equal.

With $\chi=2$ we keep $\tfrac12$ and $\tfrac14$, and we drop $\tfrac18+\tfrac18=0.25$ of the weight. The state that we keep, before we normalize it, differs from the exact one by a vector whose squared norm is this dropped weight. After we normalize it, the square of its overlap with the exact state is $1-0.25=0.75$. So the error of a truncation is set by the weights that we drop, and not by how close $S$ is to $\log \chi$. This is why the fast fall of the weights in [](#sch:s07:schmidt_spectrum) is what makes a moderate $\chi$ enough.
:::
::::

::: notebookbox
**Notebook check-in:** [`session7.ipynb`](https://github.com/joselado/Advanced_Quantum_Materials_2027/blob/main/jupyter-notebooks/session7.ipynb), "Near linear scaling with system size with matrix product states" (Core) and "The role of the bond dimension in tensor networks" (Core)

In the first exercise you check that the cost of the DMRG ground-state calculation in `dmrgpy` grows linearly with the system size. This is the linear growth in $L$ of [(7.5)](#eq-7-5) and not the $2^L$ scaling of [(7.4)](#eq-7-4). In the second exercise you change the bond dimension and see how the ground-state energy saturates, while its fluctuation keeps becoming smaller. The energy saturates once the Schmidt weights that $\chi$ drops are negligible, and this happens well above the smallest $\chi$ that the bound [(7.10)](#eq-7-10) allows.
:::

::: {.tryit notebook="session7.ipynb" cell="Entanglement entropy of the ground state"}
Run the loop over `maxm` in `[2,4,8,20]` and look at the bond entropy. For `maxm=2` the curve cannot go above $\ln 2\approx0.69$, while for `maxm=20` it follows the true ground state. Check that the largest entropy sits on the two bonds next to the central bond, and not on the central bond itself.
:::

::: comesback
- In Section [7.8b](#sec-7-8b) the same bound [(7.10)](#eq-7-10) tells us where MPS fail, in long-time dynamics and in two dimensions.
- In Section [7.10](#sec-7-10) DMRG optimizes the MPS at a fixed bond dimension, and the error of the energy stops at a level set by $\chi$.
- In Section [10.3b](#sec-10-3b) matrix product states are the innermost family of the variational states of the course, inside PEPS and neural network quantum states.
:::
