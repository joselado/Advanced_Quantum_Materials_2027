# What changed in pyqula and dmrgpy since the sheets were written

The sheets of 2026-11-21 hold for pyqula 0.0.95 at commit 7567127. On 2026-12-24 all the checks were run again. The
students install the release 0.0.98 of PyPI, and git means commit 5ac054c2 of the development tree.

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
