"""Session 4, Section 4.19. The path of the notebook from a Chern insulator to a quantum Hall state, with a uniform field at
every step, on a ribbon and in the infinite lattice, computed with pyqula."""
META = dict(
    id="halltochern", title="From the Chern insulator to the quantum Hall state",
    params=[dict(name="nu", label="position *\u03bd* on the path, 0 for *H*_C and 1 for *H*_{QH}", min=0.0, max=1.0, step=0.05,
                 value=0.5, fmt=2)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
)
B, SHIFT, HALDANE = 0.01, -0.2, 0.07                   # field, onsite energy and Haldane coupling of the notebook


def add_terms(h, nu):
    """Haldane coupling, field and onsite energy of the step nu, as in the notebook."""
    h.add_haldane(HALDANE * (1 - nu))
    h.add_orbital_magnetic_field(B * nu)               # a uniform field, which acts also on the Haldane bonds
    h.add_onsite(SHIFT * nu)
    return h


def infinite(nu):
    """Gap and Chern number of the infinite lattice with the uniform field nu*B and the Haldane coupling (1-nu)*HALDANE."""
    import numpy as np
    from pyqula import geometry
    if nu == 0:                                        # no field, so the cell has two sites
        h = geometry.honeycomb_lattice().get_hamiltonian(has_spin=False)
        h.add_haldane(HALDANE)
        hk = h.get_hk_gen()
        e = np.array([np.linalg.eigvalsh(hk([x, x, 0.])) for x in [1/3, -1/3]])      # the gap is at the two Dirac points
        return float(np.min(e[:, 1]) - np.max(e[:, 0])), int(round(float(h.get_chern(nk=40))))
    F = int(np.ceil(4 * nu))                           # flux quanta in a cell of 4 n sites
    n = int(round(F / (3 * np.sqrt(3) * nu * B)))
    g = geometry.honeycomb_lattice_square_cell().rotate(90).get_supercell((n, 1))
    h = g.get_hamiltonian(has_spin=False)
    h.add_haldane(HALDANE * (1 - nu))
    h.add_periodic_peierls(F)                          # the field acts on every bond, also on those of the Haldane coupling
    h.add_onsite(SHIFT * nu)
    e = np.linalg.eigvalsh(np.array(h.get_hk_gen()([0., 0., 0.])))    # the levels are flat, so one momentum is enough
    C = (np.sum(e < 0) - 2 * n) / F                    # each flux quantum adds C states below the gap
    return float(np.min(e[e >= 0]) - np.max(e[e < 0])), int(round(C))


def ribbon(nu, nk):
    """Energies of the ribbon of the notebook, the position of each state, and the gap of the states in the middle."""
    import numpy as np
    from pyqula import geometry
    g = geometry.honeycomb_armchair_ribbon(20)         # ribbon with armchair edges
    hk = add_terms(g.get_hamiltonian(has_spin=False), nu).get_hk_gen()
    y = g.y / np.max(g.y)                              # from -1 at one edge to 1 at the other edge
    e, side, middle = [], [], []
    for k in np.linspace(-0.5, 0.5, nk):               # momentum along the ribbon, in units of 2 pi
        (ek, v) = np.linalg.eigh(np.array(hk([k, 0., 0.])))
        w = np.abs(v) ** 2
        e.append(ek)
        side.append(y @ w)
        middle.append(np.sum(w[np.abs(y) < 0.5], axis=0) > 0.5)       # more than half of the state is in the middle half
    e, side, middle = np.array(e), np.array(side), np.array(middle)
    return e, side, float(np.min(e[middle & (e >= 0)]) - np.max(e[middle & (e < 0)]))


def compute(p):
    import numpy as np
    nu = round(float(p["nu"]), 6)
    nk = 121
    (e, side, _) = ribbon(nu, nk)
    k = np.linspace(-np.pi, np.pi, nk)
    shown = np.where(np.min(np.abs(e), axis=0) < 0.7)[0]              # the bands that enter the plot

    nus = np.round(np.linspace(0., 1., 21), 6)         # the whole path
    narrow = [ribbon(x, 61)[2] for x in nus]
    (wide, C) = np.transpose([infinite(x) for x in nus])
    (a, b, chern) = [float(np.interp(nu, nus, z)) for z in (narrow, wide, C)]

    text = "*\u03bd*=%.2f. One branch at each edge of the ribbon crosses the gap, and the two have opposite velocities. " % nu
    text += {0: "This is the Chern insulator with no field. ", 1: "This is the quantum Hall state with no Haldane coupling. "}.get(nu, "")
    text += "The gap of the infinite lattice is %.2f *t* and *C*=%d. The bulk states of the ribbon have a gap of %.2f *t*." % (b, chern, a)
    return dict(
        panels=[dict(title="Bands of the ribbon", xlabel="momentum *k* along the ribbon", ylabel="energy *E*/*t*",
                     xlim=[-np.pi, np.pi], ylim=[-0.7, 0.7], xticks=[[-np.pi, "-pi"], [0, "0"], [np.pi, "pi"]],
                     series=[dict(x=k, y=e[:, n], c=side[:, n], kind="line") for n in shown]
                     + [dict(x=[-np.pi, np.pi], y=[0, 0], kind="dash", color=4, label="chemical potential")],
                     key=dict(cmap="edge", vmin=-1, vmax=1, ticks=[[-1, "one edge"], [0, "bulk"], [1, "other edge"]])),
                dict(title="Gap of the bulk at the chemical potential", xlabel="position *\u03bd* on the path",
                     ylabel="gap in units of *t*", xlim=[0, 1], ylim=[-0.03, 0.75],
                     series=[dict(x=nus, y=wide, kind="line", color=0, label="infinite lattice"),
                             dict(x=nus, y=narrow, kind="dash", color=2, label="bulk states of this ribbon")],
                     marks=[dict(x=nu, y=a), dict(x=nu, y=b)])],
        text=text,
    )
