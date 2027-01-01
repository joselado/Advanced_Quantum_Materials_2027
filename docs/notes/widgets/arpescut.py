"""Session 2, Section 2.12. The states of the honeycomb lattice at one energy, as an ARPES map shows them, computed with pyqula."""
META = dict(
    id="arpescut", title="Graphene at one energy",
    params=[dict(name="E", label="energy *E* of the map in units of *t*", min=-3.2, max=0.0, step=0.1, value=-0.6, fmt=1),
            dict(name="D", label="onsite energy +-Delta of the two sublattices in units of *t*", values=[0.0, 0.5, 1.0],
                 value=0.0, fmt=1)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
)


def compute(p):
    import numpy as np
    from pyqula import geometry
    E, D = round(float(p["E"]), 6) + 0.0, float(p["D"])
    h = geometry.honeycomb_lattice().get_hamiltonian(has_spin=False)  # first-neighbor hopping t = 1
    h.add_sublattice_imbalance(D)                      # onsite energy +D on one sublattice and -D on the other

    nk, delta = 121, 0.1
    (kx, ky, w) = h.get_fermi_surface(e=E, delta=delta, nk=nk)        # weight of the states at the energy E
    k = 2 * np.pi / np.sqrt(3) * np.array(kx).reshape(nk, nk)[:, 0]   # momentum in units of 1/bond length
    w = np.array(w).reshape(nk, nk) * delta            # 1 for a state at the energy E
    c = np.abs(k) < 2.8                                # the window of the plot
    w = np.minimum(w[c][:, c].T, 1)                    # the first index is now ky

    G, K, M = np.array([0, 0, 0]), np.array([2/3, -1/3, 0]), np.array([1/2, -1/2, 0])   # in units of the reciprocal vectors
    nodes, steps = [G, K, M, G], [48, 24, 42]          # steps in proportion to the lengths
    path = [a + (b - a) * j / n for a, b, n in zip(nodes, nodes[1:], steps) for j in range(n)] + [G]
    bands = np.array(h.get_bands(kpath=path)[1]).reshape(-1, 2)
    s = np.arange(len(path))

    top, saddle, bottom = -D, -np.sqrt(1 + D**2), -np.sqrt(9 + D**2)  # the lower band at K, at M and at Gamma
    text = "*E*=%.1f *t* and Delta=%.1f *t*. " % (E, D)
    if E > top + 1e-6:
        text += ("This energy is in the gap, which goes from %.1f *t* to %.1f *t*, so there are no states. The color that "
                 "is left comes from the broadening." % (-D, D))
    elif abs(E - top) < 1e-6:
        text += ("The two bands touch here, and the only states are at the corners K and K' of the zone." if D == 0
                 else "This is the top of the lower band, and the only states are at the corners K and K' of the zone.")
    elif E < bottom - 1e-6:
        text += ("The lower band starts at %.2f *t*, so there are no states at this energy. The color that is left comes from "
                 "the broadening." % bottom)
    elif abs(E - bottom) < 1e-6:
        text += "This is the bottom of the lower band, and the only state is at the center \u0393 of the zone."
    elif abs(E - saddle) < 0.03:
        text += ("This is the energy where" if abs(E - saddle) < 1e-6 else "This is close to the energy %.2f *t*, where" % saddle)
        text += " the closed lines around K and K' join at the points M, the middle of each edge of the zone."
    elif E > saddle:
        text += "The states form one closed line around each corner K and K' of the zone. The lines join at %.2f *t*." % saddle
    else:
        text += "The states form one closed line around the center \u0393 of the zone, which shrinks to a point at %.2f *t*." % bottom
    if bottom + 1e-6 < E < bottom + 0.08 or (D == 0 and -0.15 < E < 0):
        text += " Here the line is smaller than the broadening, so the map shows a spot."

    a = np.pi / 6 + np.pi / 3 * np.arange(7)           # the corners of the first zone
    R = 4 * np.pi / 3 / np.sqrt(3)
    return dict(
        panels=[
            dict(title="States at the energy *E*", xlabel="*k*_x in units of 1/bond length", ylabel="*k*_y in units of 1/bond length",
                 square=True, xlim=[-2.8, 2.8], ylim=[-2.8, 2.8], xticks=[[-2, "-2"], [0, "0"], [2, "2"]],
                 yticks=[[-2, "-2"], [0, "0"], [2, "2"]],
                 map=dict(z=w, x=[k[c][0], k[c][-1]], y=[k[c][0], k[c][-1]], vmin=0, vmax=1, cmap="seq", smooth=True),
                 key=dict(cmap="seq", vmin=0, vmax=1, ticks=[[0, "0"], [1, "maximum"]]),
                 series=[dict(x=R * np.cos(a), y=R * np.sin(a), kind="dash", color=4, label="first zone")]),
            dict(title="Bands", xlabel="momentum along the path", ylabel="energy in units of *t*",
                 xlim=[0, s[-1]], ylim=[-3.4, 3.4], xticks=[[0, "\u0393"], [48, "K"], [72, "M"], [114, "\u0393"]],
                 series=[dict(x=s, y=bands[:, 0], kind="line", color=0, label="occupied"),
                         dict(x=s, y=bands[:, 1], kind="line", color=4, label="empty"),
                         dict(x=[0, s[-1]], y=[E, E], kind="dash", color=1, label="energy *E*")]),
        ],
        text=text,
    )
