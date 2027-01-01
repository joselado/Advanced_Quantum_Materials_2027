## Fractional filling and the Laughlin wavefunction {#sec-4-16 number="4.16"}

How do we fill only a fraction of the lowest Landau level and still keep the electron gas uniform? We will now see that the answer is the Laughlin wavefunction [(4.12)](#eq-4-12), whose filling is $\nu=1/m$ with an odd integer $m$. Its excitations, the quasiholes of Section [4.17](#sec-4-17), carry a charge of magnitude $e/m$.

::: {.recall eq="4.11"}
This is the state of the filled lowest Landau level of Section [4.14](#sec-4-14), with $z_i=x_i+iy_i$ the position of the electron $i$ written as a complex number. It is the Slater determinant of the orbitals $z^0$ to $z^{N-1}$, and its density is flat, with one electron per flux quantum.
:::

Let us say that we want to occupy only a fraction of the orbitals of the lowest Landau level (LLL), for example one out of every three. We want to do it in a way that keeps the electron gas uniform. If we leave the orbitals empty in an irregular way, we obtain a density that is clearly not uniform and has lumps, since each empty orbital is at its own fixed radius. We look for a many-body wavefunction with three properties. First, it still lives only in the LLL, so it is built only from the coordinates $z_i$ and never from $\bar z_i$. Second, it is still antisymmetric, since the particles are still electrons. Third, it keeps the electrons far from each other, since this is what the Coulomb repulsion favors.

The construction that satisfies the three conditions at the same time is very simple. We take the wavefunction of the filled LLL [(4.11)](#eq-4-11) and we raise the Vandermonde factor to a power $m$. This is what is called the **Laughlin wavefunction**.

::: key
The Laughlin wavefunction of $N$ electrons is

$$\Psi_m(z_1,\dots,z_N) = \prod_{i<j}(z_i-z_j)^m\; \exp\!\left(-\sum_i \frac{|z_i|^2}{4\ell_B^2}\right), \tag{4.12}$$

with $m$ an odd integer. It stays in the lowest Landau level, it is antisymmetric, and it fills the fraction $\nu=1/m$ of the level, which is [(4.13)](#eq-4-13).
:::

The exponent $m$ must be an odd integer, since an even power would make the wavefunction *symmetric* and not antisymmetric under exchange, and this is not allowed for fermions. A larger exponent makes the electrons avoid each other more, since the wavefunction now vanishes as the power $m$ of their distance, and not only linearly, when two electrons come together. This is the correlation effect that we wanted. When we compute the electron density that follows from it, we obtain the filling factor

$$\nu = \frac{1}{m}, \tag{4.13}$$

which we can also see directly by counting. The maximum power of any single coordinate in the fully expanded polynomial [(4.12)](#eq-4-12) is $m(N-1)$, so the wavefunction uses the angular-momentum orbitals up to $m(N-1)$. This means that $N$ electrons are spread over $\approx m(N-1)+1 \approx
mN$ available LLL orbitals, which gives a filling fraction of $N/(mN)=1/m$, in agreement with [(4.13)](#eq-4-13). You can think of each electron as taking the room of $m$ flux quanta, while in the filled level it takes only one.

We started only from the single-particle LLL orbitals, the Pauli exclusion principle and a heuristic argument about correlations. The state that we found is an exact ground state of a repulsion of very short range, and it is the densest of its states of zero energy. For the Coulomb repulsion and $m=3$ it is very close to the ground state but not equal to it. At the same total angular momentum the overlap of the two is $0.99$ for three electrons and $0.98$ for four on a disc.

::: {.steps title="From the highest power of the polynomial to the filling (4.13)"}
Let us take two electrons first. The polynomial of [(4.12)](#eq-4-12) is

$$(z_1-z_2)^m=\sum_{k=0}^{m}\binom{m}{k}\,z_1^{\,k}\,(-z_2)^{m-k},$$

so each electron appears with every power from $0$ to $m$, and the two electrons use the orbitals $z^0$ to $z^m$ of [(4.10)](#eq-4-10). These are $m+1$ orbitals for $2$ electrons, which for $m=3$ is $2/4=1/2$ electron per orbital.

For $N$ electrons the coordinate $z_1$ appears in the $N-1$ factors $(z_1-z_j)^m$ with $j\neq1$. Its highest power is then $m(N-1)$, and its lowest power is $0$. The state is antisymmetric, so the same holds for every $z_i$, and the droplet uses the orbitals $0$ to $m(N-1)$. The orbital $z^M$ sits on the ring that encloses $M$ flux quanta, as Section [4.15](#sec-4-15) says, so the droplet holds about one flux quantum per orbital. Its filling is then the number of electrons per orbital,

$$\nu_N=\frac{N}{m(N-1)+1}.$$

For $m=3$ this is $1/2$ for $N=2$ and $20/58=0.345$ for $N=20$. This is a mean over the whole droplet, and for $20$ electrons the density in the bulk is already $1/3$, as the problem below says. For large $N$ the terms $1$ and $-m$ are small against $mN$, so $\nu_N\to1/m$, which is [(4.13)](#eq-4-13).
:::

The statement that a larger $m$ keeps the electrons apart can be seen already for two electrons, in [](#sch:s04:laughlin_pair).

![The probability of the distance $|z_1-z_2|$ of two electrons in the state $(z_1-z_2)^m e^{-(|z_1|^2+|z_2|^2)/4\ell_B^2}$, for $m=1,3,5$. It is proportional to $r^{2m+1}e^{-r^2/4\ell_B^2}$, and the dotted lines mark its maximum at $r=\sqrt{2(2m+1)}\,\ell_B$. Look at how the curve is pushed away from $r=0$ when $m$ grows, since this is the correlation that the exponent builds in.](figures/web/session04/laughlin_pair.svg){#sch:s04:laughlin_pair alt="Three bell-shaped curves of the probability of the distance between two electrons, which move to larger distance and start more slowly from zero when the exponent grows."}

::: quiz
Why must the exponent $m$ of the Laughlin wavefunction [(4.12)](#eq-4-12) be an odd integer?

- [ ] An even power would give a filling factor larger than one.

    This is false. The filling factor is $\nu=1/m$. For $m=2$ it is $1/2$, which is smaller than one.

- [x] An even power would make the wavefunction symmetric under exchange.

    This is true. A symmetric wavefunction is not allowed for fermions. Exchanging two electrons changes the sign of $(z_i-z_j)$, and so $(z_i-z_j)^m$ changes sign only for odd $m$. This is the antisymmetry that fermions need.

- [ ] An even power would take the wavefunction out of the lowest Landau level.

    This is false. The factor $(z_i-z_j)^2$ is still a polynomial in $z$, so the state stays in the lowest Landau level. It is a valid state for bosons at $\nu=1/2$.
:::

::: quiz
Each polynomial below multiplies the Gaussian $e^{-\sum_i|z_i|^2/4\ell_B^2}$ of $N$ electrons. Which state has the filling $\nu=1/5$?

- [ ] $\prod_{i<j}(z_i-z_j)^{1/5}$

    This is false. When $z_1$ goes once around $z_2$, the factor $(z_1-z_2)^{1/5}$ gets the phase $e^{2\pi i/5}$ and does not come back to itself. So it is not a wavefunction, and a smaller filling needs a higher power and not a lower one.

- [x] $\prod_{i<j}(z_i-z_j)^{5}$

    This is true. The power $5$ is odd, so the state is antisymmetric. The highest power of $z_1$ is $5(N-1)$, so $N$ electrons use $5(N-1)+1$ orbitals, and the filling goes to $1/5$ for large $N$.

- [ ] $\prod_{i<j}(z_i-z_j)^{4}$

    This is false. The exchange of $z_1$ and $z_2$ gives $(z_2-z_1)^4=(z_1-z_2)^4$ with no minus sign, so this is a state of bosons. The highest power of $z_1$ is $4(N-1)$, so its filling goes to $1/4$.
:::

:::: problem
Take $N=3$ electrons in the Laughlin state [(4.12)](#eq-4-12) with $m=3$. What is the highest power of $z_1$ in the polynomial? How many orbitals of the lowest Landau level does the state use, and what is its filling? What happens for large $N$?

::: solution
The coordinate $z_1$ appears in the two factors $(z_1-z_2)^3$ and $(z_1-z_3)^3$, so its highest power is $3+3=6$, which is $m(N-1)$. Its lowest power is $0$, from the term $(-z_2)^3(-z_3)^3(z_2-z_3)^3$. The state uses the orbitals $z^0$ to $z^6$, which are $7$ orbitals, and the $7$ flux quanta of the droplet hold $3$ electrons, so the filling, the number of electrons per orbital, is $3/7=0.43$.

For $N$ electrons the same counting gives $N/(3N-2)$, which goes to $1/3$ for large $N$. For $20$ electrons there are $20/58=0.345$ electrons per orbital, above $1/3$ by a correction of order $1/N$. This is a mean over the whole droplet. The density in the bulk is already $1/3$, as the grey curve of [](#sch:s04:quasihole_dimple) shows, and the difference comes from the edge, where the density has a bump above $1/3$. So a calculation on a disc with a few electrons counts the orbitals as $m(N-1)+1$ and not as $mN$.
:::
::::

## Quasiholes and quasielectrons {#sec-4-17 number="4.17"}

*The notebook `session4.ipynb` has no exercise on the quasiholes, the fractional charge and the anyonic statistics, which we study from here to the end of Section [4.18](#sec-4-18).*

The excitations above the Laughlin ground state [(4.12)](#eq-4-12) also have a simple construction in these coordinates. A **quasihole** at the origin is obtained when we multiply the wavefunction by an extra overall factor $z_i$ for every electron. For a quasihole at an arbitrary position $w$ we insert instead a factor $(z_i-w)$ for each electron. This factor vanishes when an electron is at $w$, so all the electrons avoid this point.

::: key
A quasihole of the Laughlin state at the position $w$ is

$$\Psi_{\text{qh}}(w) = \prod_i (z_i-w) \; \Psi_m(z_1,\dots,z_N). \tag{4.14}$$

It pushes the electrons away from $w$ and leaves a region with $1/m$ of an electron less. So the quasihole has the charge $e/m$ in size, with the sign opposite to the charge of the electrons.
:::

This extra factor raises by one the effective power of every orbital. With the relation between angular momentum and radius of Section [4.15](#sec-4-15), this moves the charge density outward, away from $w$, and leaves a region with less charge there, which is the quasihole.

How much charge is missing? When we insert $m$ quasiholes at the same position $w$, we get the factor that one more electron at $w$ would give in [(4.12)](#eq-4-12), but there is no electron there. So $m$ quasiholes remove in total the charge of one electron, and each of them removes a fraction $1/m$ of it. We will confirm this fraction directly with the Berry phase in Section [4.18](#sec-4-18). [](#sch:s04:quasihole_dimple) shows the region with less charge for $m=3$ and $20$ electrons.

![The Laughlin state with $m=3$ and $N=20$ electrons, sampled with a Monte Carlo method, without a quasihole (grey) and with a quasihole at the origin (blue). (a) The density times $2\pi\ell_B^2$. With the quasihole it drops to zero at the origin, and a few $\ell_B$ away it is back at $1/3$. (b) The number of electrons $\Delta N(R)$ that the quasihole removes from the disc of radius $R$ around it, one curve per run. In the grey band, $R$ from $5$ to $8\,\ell_B$, its mean is $0.32$ to $0.34$. Look at this plateau, since its height is the magnitude of the charge of the quasihole in units of $e$. For larger $R$ the disc reaches the edge.](figures/web/session04/g4_quasihole_dimple.svg){#sch:s04:quasihole_dimple alt="Two panels. Above, two density profiles against the radius, flat at one third, one of them with a dip to zero at the origin. Below, four curves of the number of removed electrons against the radius of the disc, with a plateau near one third between 5 and 8 and a return to zero at the edge."}

In the same language, a **quasielectron** is the inverse operation. Instead of raising the power with the factor $z_i-w$, we lower it with the derivative $\partial/\partial z_i$, which acts on the polynomial part. This moves charge inward instead of outward, and it gives an excitation with the opposite fractional charge, which has the sign of the charge of the electrons.

![The picture of the droplet used for the quasihole. In (a) every orbital is a ring, and a larger angular momentum moves the ring outward. In (b) the Laughlin state at $\nu=1/3$ is as flat as the filled level, but it uses orbitals up to $m=3(N-1)$. A factor $(z_i-w)$ raises the angular momentum of every electron by one. Look at how this pushes charge outward, which leaves the dimple of the quasihole.](figures/s04f05_droplet.svg){alt="Nested rings of growing radius, and two flat density profiles of different radius for the filled level and for the Laughlin state."}

::: lab
The charge of the quasiparticles can be read from the shot noise of a current. In a two-dimensional electron system in a high magnetic field, at the filling factor $1/3$, the shot noise of the tunneling current gives the charge of the quasiparticles directly, and it is $e^*=e/3$. In our reading, the noise of a current grows with the charge of each particle that carries it. So this current is carried by pieces of charge $e/3$ and not $e$, which is the charge $e/m$ of a quasihole for $m=3$. The measurement is in [this article](https://arxiv.org/abs/cond-mat/9706307).
:::

::: quiz
The Laughlin state has $m=3$. We insert three quasiholes at three different places,

$$\Psi=\prod_i(z_i-w_1)(z_i-w_2)(z_i-w_3)\,\Psi_3 .$$

Together they remove the charge of one electron. What is the magnitude of the charge of one quasihole?

- [ ] $e$.

    This is false. If one quasihole removed the charge $e$, three of them would remove $3e$ and not the charge of one electron.

- [x] $e/3$.

    This is true. Three identical quasiholes remove the charge $e$ together, so each one removes $e/3$. This agrees with $q=e/m$, which we confirm with the Berry phase in the next section.

- [ ] $e/9$.

    This is false. Three quasiholes with $e/9$ remove $e/3$. This is a third of the charge of one electron and not the full charge.
:::

::: quiz
Each picture is the density $2\pi\ell_B^2\rho$ of $20$ electrons against the radius $r$. A quasihole at the origin multiplies the state by $\prod_iz_i$. Which picture has a quasihole at the origin?

- [x] ![A density curve that starts at zero at the origin, rises to one third, and has a bump near 9 before it drops to zero.](figures/web/session04/g4_quiz_density_quasihole.svg)

    This is true. The factor $\prod_iz_i$ vanishes when an electron sits at the origin, so the density is zero there. Away from the dip the density is back at $1/3$, and the dip holds about $1/3$ of an electron less, counted in a disc of radius $5$ to $8\,\ell_B$.

- [ ] ![A density curve that is flat at one from the origin and drops to zero near 6.](figures/web/session04/g4_quiz_density_filled.svg)

    This is false. The density is flat at $1$ from the origin to the edge, with no dip. This is the filled lowest Landau level, with $\nu=1$.

- [ ] ![A density curve that is flat at one third from the origin, with a bump near 9 before it drops to zero.](figures/web/session04/g4_quiz_density_laughlin.svg)

    This is false. The density is flat at $1/3$ down to the origin, with no dip. This is the Laughlin state with $m=3$ and no quasihole, and the bump near $9\,\ell_B$ is the edge of the droplet.
:::

::: {.widget name="laughlinholes" title="Fractional charge of a quasihole"}
A quasihole in the Laughlin state removes $1/m$ of an electron. The map shows the density of the electrons around $p$ of them.

The $p$ quasiholes at the origin put the factor $\prod_i z_i^{\,p}$ in the Laughlin state. We sample the state of $40$ electrons with Monte Carlo. The map is $2\pi\ell_B^2$ times the density, and the dashed circle has the area of $p$ flux quanta. The curve is the number of electrons that the holes remove from a disc of radius $R$. Away from the holes it is flat at $p$ for $m=1$, and it oscillates around $p/m$ for $m=3$ and $5$. At the edge of the droplet it goes back to zero, which the plot shows for $m=1$. The dark ring in the corners of the map for $m=3$ is this edge.
:::

::: comesback
- In Section [4.18](#sec-4-18) a Berry phase confirms that the charge of the quasihole has the magnitude $e/m$, and gives its anyonic statistics.
- In Section [4.20](#sec-4-20) fractional Chern states appear at zero field in twisted MoTe$_2$.
- In Section [5.1](#sec-5-1) the fractional quantum Hall state is contrasted with a superconductor, and in Section [7.1](#sec-7-1) fractional Chern insulators are an example where mean-field theory fails.
:::
