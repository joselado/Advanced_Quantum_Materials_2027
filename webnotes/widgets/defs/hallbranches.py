"""Session 4, Section 4.5. The edge branches of a quantum Hall ribbon at the chemical potential, and the number of filled
Landau levels of the infinite lattice, computed with pyqula."""
META = dict(
    id="hallbranches", title="Edge branches and filled Landau levels",
    params=[dict(name="phi", label="flux phi per plaquette, in units of *h*/*e*", min=0.02, max=0.1, step=0.01, value=0.05, fmt=2),
            dict(name="mu", label="chemical potential mu in units of *t*", min=-4.0, max=-2.5, step=0.1, value=-2.8, fmt=1)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
    map=dict(x="phi", y="mu", title="Branches at each edge", xlabel="flux phi per plaquette",
             ylabel="chemical potential mu/*t*", vmin=-6, vmax=6, cmap="div", fine=8,
             key=[[-6, "at a level"], [0, "0"], [6, "6"]]),
)


def filled_levels(phi, mu):
    """Number of Landau levels of the infinite lattice below mu, and the distance from mu to the closest level."""
    import numpy as np
    from fractions import Fraction
    from pyqula import geometry
    f = Fraction(phi).limit_denominator(1000)          # the flux p/q needs a cell of q plaquettes
    g = geometry.square_lattice().get_supercell((1, f.denominator))
    h = g.get_hamiltonian(has_spin=False, tij=[-1.])
    h.add_orbital_magnetic_field(f.numerator / f.denominator)
    e = np.linalg.eigvalsh(h.get_hk_gen()([0., 0., 0.]))              # the levels are flat, so one momentum is enough
    return int(round(np.sum(e < mu) / f.numerator)), float(np.min(np.abs(e - mu)))   # each level holds p states


def map_value(p):
    (N, distance) = filled_levels(round(float(p["phi"]), 6), round(float(p["mu"]), 6))
    return -6 if distance < 0.05 else N                # -6 marks the points where the number is not defined


def compute(p):
    import numpy as np
    from pyqula import geometry
    phi, mu = round(float(p["phi"]), 6), round(float(p["mu"]), 6)
    g = geometry.square_ribbon(30)                     # ribbon of the square lattice, 30 sites wide
    h = g.get_hamiltonian(has_spin=False, tij=[-1.])   # hopping -t, with t = 1
    h.add_orbital_magnetic_field(phi)                  # flux per plaquette
    hk = h.get_hk_gen()                                # Bloch Hamiltonian
    ks = np.linspace(-0.5, 0.5, 321)                   # momentum along the ribbon, in units of 2 pi
    y = g.r[:, 1]
    edge = np.sign(y) * (np.abs(y) > np.max(y) - 5)    # 1 on the five sites of one edge, -1 on those of the other edge
    e, side = [], []
    for k in ks:
        (ek, v) = np.linalg.eigh(hk([k, 0., 0.]))
        e.append(ek)
        side.append(edge @ np.abs(v) ** 2)             # weight of each state at the two edges
    e, side, k = np.array(e), np.array(side), 2 * np.pi * ks

    (N, distance) = filled_levels(phi, mu)             # the infinite lattice
    text = "phi=%.2f and mu=%.1f *t*. " % (phi, mu)
    marks = []
    if distance < 0.05:
        text += ("The chemical potential is less than 0.05 *t* away from a Landau level. At the level the bulk is not an insulator, "
                 "so the number of edge branches is not defined there.")
    else:
        for n in range(e.shape[1]):                    # the branches of one edge cross mu with a positive velocity
            for i in np.where((e[:-1, n] < mu) & (e[1:, n] >= mu))[0]:
                marks.append(dict(x=float(np.interp(mu, e[i:i + 2, n], k[i:i + 2])), y=mu))
        if N == 0:
            text += "The chemical potential is below the lowest Landau level, so no state is occupied and no branch crosses it."
        else:
            text += "The bulk has %d filled Landau level%s, so |*C*|=%d. " % (N, "" if N == 1 else "s", N)
            text += ("The ring marks the branch of one edge that crosses the chemical potential." if len(marks) == 1 else
                     "The rings mark the %d branches of one edge that cross the chemical potential." % len(marks))
    shown = np.where(np.min(e, axis=0) < -2.1)[0]      # the bands that enter the plot
    return dict(
        panels=[dict(title="Bands of a ribbon", xlabel="momentum *k* along the ribbon", ylabel="energy *E*/*t*",
                     xlim=[-np.pi, np.pi], ylim=[-4.1, -2.1], xticks=[[-np.pi, "-pi"], [0, "0"], [np.pi, "pi"]],
                     series=[dict(x=k, y=e[:, n], c=side[:, n], kind="line") for n in shown]
                     + [dict(x=[-np.pi, np.pi], y=[mu, mu], kind="dash", color=4, label="chemical potential")],
                     marks=marks,
                     key=dict(cmap="edge", vmin=-1, vmax=1, ticks=[[-1, "other edge"], [0, "bulk"], [1, "one edge"]]))],
        text=text,
    )
