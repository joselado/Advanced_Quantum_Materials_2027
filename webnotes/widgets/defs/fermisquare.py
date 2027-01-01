"""Session 2, Section 2.9. The Fermi surface of the square lattice against the filling, computed with pyqula."""
META = dict(
    id="fermisquare", title="The Fermi surface of the square lattice",
    params=[dict(name="nu", label="filling of the band", min=0.05, max=0.95, step=0.05, value=0.5,
                 fmt=2)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
)


def compute(p):
    import numpy as np
    from pyqula import geometry
    nu = float(p["nu"])
    g = geometry.square_lattice()
    h = g.get_hamiltonian(has_spin=False, tij=[-1.])   # hopping -t, with t = 1

    hk = h.get_hk_gen()                                # Bloch Hamiltonian
    u = (np.arange(200) + 0.5) / 200
    e = np.sort([hk([a, b, 0.])[0, 0].real for a in u for b in u])    # the band on a k-mesh
    n = int(round(nu * len(e)))
    ef = float(e[n - 1] + e[n]) / 2                    # Fermi energy, half way between the last filled and the first empty
    ef = round(ef, 6) + 0.0

    nk, delta = 161, 0.15
    (kx, ky, w) = h.get_fermi_surface(e=ef, delta=delta, nk=nk)       # weight of the states at the Fermi energy
    kx = 2 * np.pi * np.array(kx).reshape(nk, nk)[:, 0]               # from -2 pi to 2 pi
    w = np.array(w).reshape(nk, nk) * delta            # 1 for a state at the Fermi energy
    c = np.abs(kx) < 1.5 * np.pi + 1e-6                # the window of the plot
    w = w[c][:, c].T                                   # the first index is now ky

    energies = np.linspace(-5., 5., 101)
    (en, dos) = h.get_dos(energies=energies, delta=0.05, nk=300)      # states per site, for one spin
    at = float(np.interp(ef, en, dos))

    text = "The filling is %.2f, and the Fermi energy is *E*_F=%.2f *t*. " % (nu, ef)
    if abs(ef) < 1e-3:
        text += ("The Fermi surface is a square. The shift by (pi, pi) takes each side to the opposite one, and the density of "
                 "states has its peak.")
    elif ef < 0:
        text += "The Fermi surface is a closed line around the center of the zone, with the occupied states inside."
    else:
        text += "The Fermi surface is a closed line around the corner (pi, pi) of the zone, with the empty states inside."
    pi, half = np.pi, 1.5 * np.pi
    tk = [[-pi, "-pi"], [0, "0"], [pi, "pi"]]
    return dict(
        panels=[
            dict(title="States at the Fermi energy", xlabel="phi_x", ylabel="phi_y", square=True,
                 xlim=[-half, half], ylim=[-half, half], xticks=tk, yticks=tk,
                 map=dict(z=w, x=[kx[c][0], kx[c][-1]], y=[kx[c][0], kx[c][-1]], vmin=0, vmax=1, cmap="seq", smooth=True),
                 key=dict(cmap="seq", vmin=0, vmax=1, ticks=[[0, "0"], [1, "maximum"]]),
                 series=[dict(x=[-pi, pi, pi, -pi, -pi], y=[-pi, -pi, pi, pi, -pi], kind="dash", color=4, label="first zone")]),
            dict(title="Density of states", xlabel="energy in units of *t*", ylabel="states per site, in units of 1/*t*",
                 xlim=[-5, 5], ylim=[0, 0.32],
                 series=[dict(x=en, y=dos, kind="line", color=0),
                         dict(x=[ef, ef], y=[0, 0.32], kind="dash", color=1, label="Fermi energy")],
                 marks=[dict(x=ef, y=at)]),
        ],
        text=text,
    )
