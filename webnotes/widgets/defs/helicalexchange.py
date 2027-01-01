"""Session 3, Section 3.11b. One helical edge of a quantum spin Hall ribbon with a Rashba coupling and an in-plane
exchange field, computed with pyqula."""
META = dict(
    id="helicalexchange", title="What opens a gap in the helical edge",
    params=[dict(name="lr", label="Rashba coupling in units of *t*", min=0.0, max=0.24, step=0.03, value=0.15, fmt=2),
            dict(name="b", label="exchange field along *x* in units of *t*", min=-0.2, max=0.2, step=0.05, value=0.1, fmt=2)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
    map=dict(x="lr", y="b", title="Gap of the edge at *k*=pi, in units of *t*", xlabel="Rashba coupling/*t*",
             ylabel="exchange field/*t*", vmin=0, vmax=0.4, cmap="seq", fine=4, key=[[0, "0"], [0.2, "0.2"], [0.4, "0.4"]]),
)


def ribbon(lr, b):
    """Bloch Hamiltonian of the ribbon, and the sites close to the edge that we draw and to the other edge."""
    import numpy as np
    from pyqula import geometry
    g = geometry.honeycomb_zigzag_ribbon(12)           # ribbon with zigzag edges along x
    h = g.get_hamiltonian()
    h.add_soc(0.2 / 3 ** 0.5)                          # intrinsic spin-orbit coupling, t_2=0.1, the gap of the bulk is 1.04
    h.add_rashba(lr)                                   # mixes the spins and keeps time reversal
    h.add_exchange([b, 0., 0.])                        # breaks time reversal
    low, high = np.min(g.r[:, 1]), np.max(g.r[:, 1])
    h.add_onsite(lambda r: 0.001 * (high - r[1]))      # small bias, to tell the two edges apart
    y = np.repeat(g.r[:, 1], 2)                        # the basis is site 1 up, site 1 down, site 2 up, ...
    return h.get_hk_gen(), y > high - 5, y < low + 5


def crossing(hk, edge):
    """The energies at k=pi of the two states of the edge, which are degenerate with time-reversal symmetry."""
    import numpy as np
    (e, v) = np.linalg.eigh(hk([0.5, 0., 0.]))
    e = e[edge @ np.abs(v) ** 2 > 0.5]                 # only the states of this edge
    return np.sort(e[np.argsort(np.abs(e))[:2]])       # the two that are closest to zero energy


def map_value(p):
    (hk, edge, other) = ribbon(float(p["lr"]), float(p["b"]))
    (e1, e2) = crossing(hk, edge)
    return float(e2 - e1)


def pieces(shown, x, y, c):
    """Cuts a band where its states are not shown, and returns one line for each piece."""
    import numpy as np
    cuts = np.flatnonzero(np.diff(np.r_[0, shown, 0]))
    return [dict(x=x[i:j], y=y[i:j], c=c[i:j], kind="line") for (i, j) in zip(cuts[0::2], cuts[1::2]) if j > i + 1]


def compute(p):
    import numpy as np
    lr, b = round(float(p["lr"]), 6) + 0.0, round(float(p["b"]), 6) + 0.0
    (hk, edge, other) = ribbon(lr, b)
    (e1, e2) = crossing(hk, edge)
    ks = np.append(np.linspace(0.28, 0.5 - 1e-6, 30), np.linspace(0.5 + 1e-6, 0.72, 30))   # up to k=pi, and from k=pi
    x = 2 * np.pi * ks
    e, bulk, branch = [], [], []
    for k in ks:
        (ek, v) = np.linalg.eigh(hk([k, 0., 0.]))
        weight = np.abs(v) ** 2
        mine = edge @ weight > 0.5                     # states of the edge that we draw
        sz = weight[0::2].sum(axis=0) - weight[1::2].sum(axis=0)      # twice the expectation value of S_z
        e.append(ek)
        bulk.append(~mine & ~(other @ weight > 0.5))   # the states of the other edge are left out
        for side in (-1, 1):                           # the edge state below the crossing, and the one above it
            d = np.where(mine & (np.abs(ek) < 0.6), side * (ek - (e1 + e2) / 2), -1)
            n = np.argmin(np.where(d > 0, d, np.inf))  # the closest one, within the window of the plot
            branch.append([d[n] > 0, ek[n], sz[n]])    # it does not exist where the edge has merged with the bulk
    e, bulk, branch = np.array(e), np.array(bulk), np.array(branch, float)
    series = []
    for n in np.where(np.min(np.abs(e), axis=0) < 0.75)[0]:
        series += pieces(bulk[:, n] & (np.abs(e[:, n]) < 0.8), x, e[:, n], 0 * x)         # the bulk in grey
    for (shown, y, sz) in [branch[0::2].T, branch[1::2].T]:
        series += pieces(shown, x, y, sz)              # the edge with the color of S_z

    text = "The Rashba coupling is %.2f *t* and the exchange field is %.2f *t*. " % (lr, b)
    if b == 0:
        text += "Time-reversal symmetry holds, so the two branches of the edge cross at *k*=pi with no gap."
        text += " Here *S*_z is conserved." if lr == 0 else " The Rashba coupling does not conserve *S*_z, but it does not open a gap."
    else:
        text += "The exchange field breaks time-reversal symmetry and opens a gap of %.2f *t* at *k*=pi." % (e2 - e1)
    pi = np.pi
    return dict(
        panels=[dict(title="Bands of one edge of the ribbon", xlabel="momentum *k* along the edge", ylabel="energy *E*/*t*",
                     xlim=[0.56 * pi, 1.44 * pi], ylim=[-0.7, 0.7], xticks=[[2 * pi / 3, "2pi/3"], [pi, "pi"], [4 * pi / 3, "4pi/3"]],
                     series=series,
                     key=dict(cmap="edge", vmin=-1, vmax=1, ticks=[[-1, "*S*_z=-1/2"], [0, "0"], [1, "*S*_z=1/2"]]))],
        text=text,
    )
