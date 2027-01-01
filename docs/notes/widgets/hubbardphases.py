"""Session 6, Section 6.5. The mean-field Hubbard chain against the interaction and the density, computed with pyqula."""
META = dict(
    id="hubbardphases", title="Magnetic order of the Hubbard chain",
    params=[dict(name="U", label="interaction *U* in units of *t*", min=0.0, max=8.0, step=0.5, value=4.0, fmt=1),
            dict(name="n", label="electrons per site *n*", min=0.1, max=1.0, step=0.05, value=1.0, fmt=2)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True,
    live=False,                                        # the loops take a few seconds per point
    map=dict(x="U", y="n", title="Moment of the lowest solution", xlabel="interaction *U*/*t*",
             ylabel="electrons per site *n*", vmin=-1, vmax=1, cmap="div",
             key=[[-1, "ferro, |m|=1"], [0, "0"], [1, "antiferro, |m|=1"]]),
)


def compute(p):
    import sys
    import numpy as np
    from pyqula import geometry
    from pyqula.scftk.convergence import MeanFieldConvergenceError
    U, n = float(p["U"]), float(p["n"])
    h = geometry.bichain().get_hamiltonian(tij=[-1.])  # two sites per cell, with spin, hopping -t with t = 1
    nk = 300                                           # k-mesh of the loop
    found = []
    for name in ["metal", "ferromagnet", "antiferromagnet"]:          # three guesses for the loop
        mf = h.copy()
        mf.clean()                                     # no hopping, only the field of the guess
        if name == "ferromagnet":
            mf.add_zeeman([0., 0., -U * n / 2])
        if name == "antiferromagnet":
            mf.add_antiferromagnetism(U * n / 2)
        if name == "metal":
            mf = h.copy()
        try:
            (hmf, etot) = h.get_mean_field_hamiltonian(U=U, filling=n / 2, mf=mf, nk=nk, mix=0.5, tol=1e-6,
                                                       maxiter=5000, return_total_energy=True)
        except MeanFieldConvergenceError:              # this guess finds no solution, and it is left out
            print("no solution from the guess", name, "at U =", U, "n =", n, file=sys.stderr)
            continue
        mz = np.array(hmf.get_vev("mz", nk=nk))        # n_up - n_dn on the two sites
        found.append((etot / 2, hmf, mz))              # energy per site
    (etot, hmf, mz) = min(found, key=lambda f: f[0])   # keep the state with the lowest energy
    m = float(np.mean(np.abs(mz)))
    if m < 0.01:
        m, state = 0.0, "metal"                        # this k-mesh does not resolve a smaller moment
    else:
        state = "ferromagnet" if mz[0] * mz[1] > 0 else "antiferromagnet"

    hk = hmf.get_hk_gen()                              # Bloch Hamiltonian, with the Fermi level at zero
    ks = np.linspace(-0.5, 0.5, 101)                   # momentum, in units of 2 pi over the cell
    hs = [np.array(hk([k, 0., 0.])) for k in ks]       # the basis is site 1 up, site 1 down, site 2 up, site 2 down
    up = np.array([np.linalg.eigvalsh(a[0::2, 0::2]) for a in hs])    # the moment is along z, so the spins do not mix
    dn = np.array([np.linalg.eigvalsh(a[1::2, 1::2]) for a in hs])
    k = np.pi * ks                                     # the cell has two sites

    text = "*U*=%.1f *t* and *n*=%.2f. " % (U, n)
    if state == "metal":
        text += "The lowest solution is the metal with no magnetic moment, and the band structure is the same in the two spin channels."
        if n > 0.999 and U > 0:
            text += " At half filling a moment exists for every *U*>0, but here it is too small for the k-mesh of the calculation."
    elif state == "ferromagnet":
        text += ("The lowest solution is a ferromagnet with |*m*|=%.2f on every site. The band structures of the two spin "
                 "channels are *U*|*m*|=%.2f *t* apart." % (m, U * m))
    else:
        text += "The lowest solution is an antiferromagnet with |*m*|=%.2f on every site, and its bands have a gap *U*|*m*|=%.2f *t*. " % (m, U * m)
        text += ("The Fermi level is in the gap, so it is an insulator." if n > 0.999
                 else "The Fermi level is below the gap, in the lower band, so it is a metal.")
    q = np.pi / 2
    series = []
    for (b, kind, color, label) in [(up, "line", 0, "spin up"), (dn, "dash", 1, "spin down")]:
        for j in range(2):
            series.append(dict(x=k, y=b[:, j], kind=kind, color=color, label=label if j == 0 else None))
    return dict(
        value=m if state == "antiferromagnet" else -m,
        panels=[dict(title="Band structure in the two spin channels", xlabel="momentum *k*", ylabel="energy from the Fermi level, in *t*",
                     xlim=[-q, q], ylim=[-5, 9], xticks=[[-q, "-pi/2"], [0, "0"], [q, "pi/2"]], series=series)],
        text=text,
    )
