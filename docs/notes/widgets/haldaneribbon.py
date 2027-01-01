"""Session 3, Section 3.10b. The Haldane model with a staggered potential: the bands of a ribbon, and the gap times the
Chern number of the infinite lattice, computed with pyqula."""
META = dict(
    id="haldaneribbon", title="The edge states of the Haldane model",
    params=[dict(name="mh", label="Haldane mass *m*_H in units of *t*", min=-0.6, max=0.6, step=0.15, value=0.45, fmt=2),
            dict(name="M", label="staggered potential *M* in units of *t*", min=-0.6, max=0.6, step=0.15, value=0.0, fmt=2)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
    map=dict(x="mh", y="M", title="Gap of the bulk times *C*", xlabel="Haldane mass *m*_H/*t*",
             ylabel="staggered potential *M*/*t*", vmin=-1.2, vmax=1.2, cmap="div", fine=5,
             key=[[-1.2, "-1.2, C=-1"], [0, "C=0"], [1.2, "1.2, C=1"]]),
)


def bulk(mh, M):
    """Gap and Chern number of the infinite lattice."""
    import numpy as np
    from pyqula import geometry
    h = geometry.honeycomb_lattice().get_hamiltonian(has_spin=False)
    h.add_haldane(mh / 4.5)                            # add_haldane(x) gives the mass 4.5 x at the Dirac points
    h.add_sublattice_imbalance(M)
    hk = h.get_hk_gen()                                # Bloch Hamiltonian
    u = np.arange(30) / 30                             # this k-mesh holds the two Dirac points
    e = np.array([np.linalg.eigvalsh(hk([a, b, 0.])) for a in u for b in u])
    gap = float(np.min(e[:, 1]) - np.max(e[:, 0]))
    if gap < 1e-3:
        return gap, 0                                  # the gap is closed, and the Chern number is not defined
    return gap, int(round(float(h.get_chern(nk=40))))


def map_value(p):
    (gap, C) = bulk(round(float(p["mh"]), 6) + 0.0, round(float(p["M"]), 6) + 0.0)
    return C * gap


def compute(p):
    import numpy as np
    from pyqula import geometry
    mh, M = round(float(p["mh"]), 6) + 0.0, round(float(p["M"]), 6) + 0.0
    g = geometry.honeycomb_armchair_ribbon(20)         # ribbon with armchair edges
    h = g.get_hamiltonian(has_spin=False)
    h.add_haldane(mh / 4.5)                            # Haldane coupling
    h.add_sublattice_imbalance(M)                      # staggered potential
    nk = 49
    ks = np.linspace(-0.5, 0.5, nk)                    # momentum along the ribbon, in units of 2 pi
    (_, e, y) = h.get_bands(operator="yposition", kpath=[[k, 0., 0.] for k in ks])
    e, y = np.array(e).reshape(nk, -1), np.array(y).reshape(nk, -1)   # energy and position of each state
    side = y / np.max(g.r[:, 1])                       # -1 at one edge, 0 in the middle, 1 at the other edge
    shown = np.where(np.min(np.abs(e), axis=0) < 1.3)[0]              # the bands that enter the plot

    (gap, C) = bulk(mh, M)                             # the infinite lattice
    if gap > 1e-3:
        text = "*m*_H=%.2f *t* and *M*=%.2f *t*. The bulk has a gap of %.2f *t* and the Chern number is C=%d. " % (mh, M, gap, C)
        text += ("One branch at each edge crosses the gap, and the two have opposite velocities." if C != 0
                 else "No edge branch crosses the gap.")
    else:
        text = "*m*_H=%.2f *t* and *M*=%.2f *t*. The gap of the bulk is closed, so the Chern number is not defined. " % (mh, M)
        text += ("This is graphene, with no gap at the two Dirac points." if mh == 0 and M == 0
                 else "Only one of the two Dirac points has no gap. This is the transition. "
                 "The bands of the ribbon keep a small gap, since its width is finite.")
    k = 2 * np.pi * ks
    return dict(
        panels=[dict(title="Bands of a ribbon", xlabel="momentum *k* along the ribbon", ylabel="energy *E*/*t*",
                     xlim=[-np.pi, np.pi], ylim=[-1.3, 1.3], xticks=[[-np.pi, "-pi"], [0, "0"], [np.pi, "pi"]],
                     series=[dict(x=k, y=e[:, n], c=side[:, n], kind="line") for n in shown],
                     key=dict(cmap="edge", vmin=-1, vmax=1, ticks=[[-1, "one edge"], [0, "bulk"], [1, "other edge"]]))],
        text=text,
    )
