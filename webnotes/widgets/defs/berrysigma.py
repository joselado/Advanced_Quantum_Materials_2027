"""Session 3, Section 3.5. The Haldane model with a staggered potential: the Berry curvature of the lower band, and the Hall
conductivity against the chemical potential, computed with pyqula."""
META = dict(
    id="berrysigma", title="Berry curvature and Hall conductivity",
    params=[dict(name="M", label="staggered potential *M* in units of *t*", min=0.0, max=0.9, step=0.15, value=0.0, fmt=2),
            dict(name="mu", label="chemical potential mu in units of *t*", min=-1.5, max=1.5, step=0.25, value=0.0, fmt=2)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
)


def compute(p):
    import numpy as np
    from pyqula import geometry
    M, mu = round(float(p["M"]), 6) + 0.0, round(float(p["mu"]), 6) + 0.0
    h = geometry.honeycomb_lattice().get_hamiltonian(has_spin=False)  # first-neighbor hopping t = 1
    h.add_haldane(0.1)                                 # Haldane coupling, the mass m_H = 0.45 at the Dirac points
    h.add_sublattice_imbalance(M)                      # staggered potential
    hk = h.get_hk_gen()                                # Bloch Hamiltonian
    edge = min(np.linalg.eigvalsh(hk([x, x, 0.]))[1] for x in [1/3, -1/3])    # the upper band at the two Dirac points
    closed = edge < 1e-6                               # the transition

    nk = 100
    (kx, ky, b) = h.get_berry_curvature(nk=nk, operator=np.identity(2))   # of the lower band, with the sites at their positions
    b = np.array(b).reshape(nk, nk) / (2 * np.pi)      # its average over the zone is the Chern number
    unit = 2 * np.pi / np.sqrt(3)                      # kx and ky in units of 1/bond length
    x = unit * np.array(kx).reshape(nk, nk)[:, 0]
    y = unit * np.array(ky).reshape(nk, nk)[0]
    (Lx, Ly) = nk * (x[1] - x[0]), nk * (y[1] - y[0])  # the map repeats after these momenta
    x, y, b = np.concatenate([x - Lx, x, x + Lx]), np.concatenate([y - Ly, y, y + Ly]), np.tile(b, (3, 3))
    (cx, cy) = np.abs(x) < 3, np.abs(y) < 3            # the window of the plot
    x, y, b = x[cx], y[cy], np.clip(b[cx][:, cy].T, -5, 5)            # the first index is now ky

    mus = np.linspace(-3.5, 3.5, 141)
    sigma = np.array(h.get_anomalous_hall_conductivity(fermi=mus, T=0.02, nk=200))    # in units of e^2/h
    at = float(np.interp(mu, mus, sigma))
    value = "*\u03c3*_{xy}=%.2f *e*^2/*h*" % (round(at, 2) + 0.0)

    text = "*M*=%.2f *t* and mu=%.2f *t*. " % (M, mu)
    if closed:
        text += "The gap is closed at three of the six corners, so the curvature at these points and the Chern number are not defined. "
        text += ("With mu at this touching point " + value + ", half way between the two insulators." if mu == 0
                 else "The chemical potential is in a band, and " + value + ".")
    else:
        C = int(round(float(h.get_chern(nk=40))))
        text += ("The curvature has the same sign at the six corners, and C=%d. " % C if C != 0
                 else "The curvature has opposite signs at the two kinds of corners, they cancel, and C=0. ")
        text += ("The chemical potential is in the gap, so " + value + "." if abs(mu) < edge
                 else "The chemical potential is in a band, so " + value + " is not quantized.")

    c = np.pi / 6 + np.pi / 3 * np.arange(7)           # the corners of the first zone
    R = 4 * np.pi / 3 / np.sqrt(3)
    lines = [dict(x=mus, y=sigma, kind="line", color=0)]
    if not closed:
        lines += [dict(x=[-edge, -edge], y=[-1, 2], kind="dash", color=4, label="edges of the gap"),
                  dict(x=[edge, edge], y=[-1, 2], kind="dash", color=4)]
    tk = [[-2, "-2"], [0, "0"], [2, "2"]]
    return dict(
        panels=[
            dict(title="Berry curvature of the lower band", xlabel="*k*_x in units of 1/bond length",
                 ylabel="*k*_y in units of 1/bond length", square=True, xlim=[-3, 3], ylim=[-3, 3], xticks=tk, yticks=tk,
                 map=dict(z=b, x=[x[0], x[-1]], y=[y[0], y[-1]], vmin=-5, vmax=5, cmap="divr", smooth=True),
                 key=dict(cmap="divr", vmin=-5, vmax=5, ticks=[[-5, "-5 or less"], [0, "0"], [5, "5 or more"]]),
                 series=[dict(x=R * np.cos(c), y=R * np.sin(c), kind="dash", color=4, label="first zone")]),
            dict(title="Hall conductivity", xlabel="chemical potential mu in units of *t*",
                 ylabel="*\u03c3*_{xy} in units of *e*^2/*h*", xlim=[-3.5, 3.5], ylim=[-0.1, 1.1],
                 yticks=[[0, "0"], [0.5, "0.5"], [1, "1"]],
                 series=lines, marks=[dict(x=mu, y=at)]),
        ],
        text=text,
    )
