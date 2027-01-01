"""Session 9, Section 9.6a. The change of the local density of states around one impurity in the square lattice, against the
energy, computed with pyqula."""
META = dict(
    id="impurityldos", title="One impurity in a metal, as STM sees it",
    params=[dict(name="E", label="energy *E* in units of *t*", min=-3.8, max=0.0, step=0.1, value=-3.4, fmt=1)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
)


def compute(p):
    import numpy as np
    from pyqula import geometry, embedding, potentials
    E = round(float(p["E"]), 6) + 0.0
    g = geometry.square_lattice()
    h = g.get_hamiltonian(has_spin=False, tij=[-1.])   # the clean lattice, hopping -t with t = 1
    hv = h.copy()
    hv.add_onsite(potentials.impurity(g.r[0], v=3.))   # the same lattice with the onsite energy 3t on one site

    n, delta = 41, 0.03                                # sites on each side of the map, and broadening
    (x, y, ldos) = embedding.Embedding(h, m=hv).get_ldos(nsuper=n, energy=E, delta=delta)     # with the impurity
    clean = embedding.Embedding(h, m=h).get_ldos(nsuper=1, energy=E, delta=delta)[2][0]       # the same on every site
    order = np.lexsort((x, y))                         # the first index of the map is y
    change = 1e3 * (np.array(ldos)[order].reshape(n, n) - clean)      # in units of 10^-3/t
    top = 4.0
    change = np.clip(change, -top, top)                # the sites next to the impurity have much larger values

    nk, width = 161, 0.15
    (kx, ky, w) = h.get_fermi_surface(e=E, delta=width, nk=nk)        # weight of the states at the energy E
    k = 2 * np.pi * np.array(kx).reshape(nk, nk)[:, 0]                # from -2 pi to 2 pi
    c = np.abs(k) < 1.15 * np.pi                       # the window of the plot
    w = (np.array(w).reshape(nk, nk) * width)[c][:, c].T              # the first index is now ky, and the maximum is 1
    k = k[c]

    pi = np.pi
    kF = float(np.arccos(-E / 2 - 1))                  # the contour on the k_x axis, from -2 cos(k_F) - 2 = E
    hard = " This is less than 3 sites, so the rings are hard to see."
    text = "*E*=%.1f *t*. " % E
    if E == 0:
        text += ("The contour is a square with flat sides. The electrons of one side move perpendicular to it, so the change "
                 "runs along the two diagonals of the lattice. The vector (pi, pi) joins two opposite sides, and it gives the change of sign "
                 "from one site to the next along *x*.")
    elif E < -1.99:
        text += ("On the *k*_x axis the contour is at *k*_F=%.2f, so along *x* the change repeats every pi/*k*_F=%.2f sites."
                 % (kF, pi / kF))
        if E > -2.99:
            text += hard
    else:
        text += ("On the *k*_x axis the contour is at *k*_F=%.2f, so 2*k*_F is larger than pi. On the sites it gives "
                 "the same ripple as 2pi−2*k*_F, and along *x* the change repeats about every %.2f sites." % (kF, pi / (pi - kF)))
        if E < -1.01:
            text += hard
        if E > -1.25:
            text += " The four sides of the contour are almost flat, and the change is strongest along the diagonals."
    tk, half = [[-pi, "-pi"], [0, "0"], [pi, "pi"]], 1.15 * pi
    return dict(
        panels=[
            dict(title="States at the energy *E*", xlabel="*k*_x", ylabel="*k*_y", square=True,
                 xlim=[-half, half], ylim=[-half, half], xticks=tk, yticks=tk,
                 map=dict(z=w, x=[k[0], k[-1]], y=[k[0], k[-1]], vmin=0, vmax=1, cmap="seq", smooth=True),
                 key=dict(cmap="seq", vmin=0, vmax=1, ticks=[[0, "0"], [1, "maximum"]]),
                 series=[dict(x=[-pi, pi, pi, -pi, -pi], y=[-pi, -pi, pi, pi, -pi], kind="dash", color=4, label="first zone"),
                         dict(x=[-kF, kF], y=[0, 0], kind="both", color=1, label="2*k*_F") if E < 0 else
                         dict(x=[-pi / 2, pi / 2], y=[-pi / 2, pi / 2], kind="both", color=1, label="(pi, pi)")]),
            dict(title="Change of the LDOS", xlabel="*x* in sites", ylabel="*y* in sites", square=True,
                 xlim=[-20.5, 20.5], ylim=[-20.5, 20.5],
                 map=dict(z=change, x=[-20, 20], y=[-20, 20], vmin=-top, vmax=top, cmap="divr"),
                 key=dict(cmap="divr", vmin=-top, vmax=top, ticks=[[-top, "-4 or less"], [0, "0"], [top, "4 or more, 10^{-3}/*t*"]]),
                 series=[]),
        ],
        text=text,
    )
