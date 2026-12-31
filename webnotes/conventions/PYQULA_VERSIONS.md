# What changed in pyqula and dmrgpy since the sheets were written

The sheets of 2026-11-21 hold for pyqula 0.0.95 at commit 7567127. On 2026-12-24 all the checks were run again. The
students install the release 0.0.98 of PyPI, and git means commit 5ac054c2 of the development tree. On 2027-01-01 they
were run with pyqula at b217ed96 and dmrgpy at a3f6035e, and the last list of this file has what changed after 5ac054c2.

In both versions the old keywords `maxite`, `maxerror` and `constrains` raise a `TypeError`. The names are `maxiter`,
`tol` and `constraints`. A field that is not periodic on the cell raises a `ValueError`.

The lines below hold on 0.0.98 and are different on git, so they will change with the next release.

- Session 1, `get_vev` with no `nk` takes the mesh of the loop on git and 30 cells before. The imbalance is 0.192 in
  place of 0.138, 0.1948 in place of 0.1417, and 0.125 in place of 0.100. The same `nk` in both calls is right on both.
- Session 1, `mf=None` reads `MF.pkl` on git only with `load_mf=True`.
- Session 2, the labeled path goes to the corner $(0,-4\pi/3\sqrt3)$ on git, in the same valley as before. The default
  path runs from 0 to 399/400, with M at step 200.
- Session 6, the default `mix` is 0.6 on git and 0.3 before. The values 0.0302, 0.0503 and the title 0.13 become 0.0299,
  no difference between the two meshes, and 0.09. The $m_z=\pm0.21$ becomes $\pm0.566$, along $z$. The values $-0.551$ and
  $+0.102$ become $-0.554$ and $+0.109$ with the default `nk`, while `nk=24` gives $-0.550$ and $+0.100$ on both.
- Session 7, the default `maxm` is 30 in dmrgpy 0.1.3 of PyPI and 64 in its git version.
- Session 8, `H2HFH` has the filling 0.500 on git and 0.529 before.
- Session 9, the values 0.756 and 1.408 become 0.596 and 1.260 on git, further from the exact 0.811 and 1.386.
- Session 10, the two loops with the moment $5\cdot10^{-7}$ and the energy $-61.79$ raise on git with these tolerances.
- The notebook of Session 5, cell 40, the triplet ribbon, raises on git and runs on 0.0.98 with a warning on the charge.
  With `nk=20` in the loop it runs on both, but the gap is not converged in the k-mesh.
- The notebook of Session 6, cell 27, needs `maxiter=20000` on 0.0.98, and on git only one of five seeds converged.
- The notebook of Session 9, cell 33, takes a few seconds for `get_gap()` on 0.0.98 and more than 40 s on git.

The lines below hold on 0.0.98 and on 5ac054c2, and are different on b217ed96. The checks pass on 5ac054c2 and b217ed96.

- Session 2, the default path writes "K'" and "K" in `BANDLINES.OUT` where it wrote "K" and "K'", now as `label2k` does.
- Session 3, `h.get_chern()` raises `GapClosedError` when the gap is closed, for example with `add_haldane(0.1)` and an
  imbalance of 0.45. Before it gave a number that depends on the k-mesh. The Berry curvature map has 83.93 at $K$ in place
  of 84.19, on a mesh of 120, and the exact value is 84.42.
- Session 5, `set_filling(0.2)` with no `nk` on the square lattice adds 1.861 in place of 2.236, and `nk=100` gives 1.866.
- Session 6, `h.get_dos()` with no `nk` and no `delta` is off by less than 3 percent close to the center of the band of the
  chain, in place of up to 18 percent, as the problem of 6.6 says. `h.get_chern()` of the magnon cell before
  `set_filling(0.0)` is $\pm1.450$ in place of $\pm1.019$, and the bands start at 0.500 in place of 0.499. The default `tol`
  of the loop is $10^{-5}$ in units of the hopping.
- Session 6, a Hamiltonian passed as `mf` is the full one of the first step, and before its matrices were added to the
  ones of the loop. So a seed made of a copy of `h` and a field works without `clean()`. With `clean()` the loop of the
  chain at $U=4.5t$ reaches the ferromagnet on every version.
- Session 7, DMRG from the ferromagnetic guess at $B_x=0.30$ stops at a mixture of the two lowest states, as the sheet says.
  The state of two sites, which comes from exact diagonalization, now has `get_bond_entropy`.
- Session 9, the bare `h.get_dos()` of the chain gives 0.157 in place of 0.18, and the exact value is 0.159. The mean of
  `h.get_tails()` in the quasiperiodic cell at $v=0.5$ is 0.0032 in place of 0.0012, still close to zero, since it no
  longer continues a state at the other end of the chain. At $v=3$ and 4 it changes by less than 0.005. The
  localization lengths of the disordered chain in the recipe grow by up to 4 percent.
