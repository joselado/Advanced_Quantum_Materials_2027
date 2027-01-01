"""Session 5, Section 5.14. A chiral p-wave superconductor on the square lattice with an s-wave part: the BdG bands of a
ribbon, and the smallest energy of the bulk times the Chern number, computed with pyqula."""
META = dict(
    id="pwavemix", title="An s-wave part removes the topology of the chiral p-wave",
    params=[dict(name="mu", label="chemical potential mu in units of *t*", min=-5.0, max=5.0, step=1.0, value=-2.0, fmt=1),
            dict(name="s", label="s-wave part Δ_s in units of Δ_0", min=0.0, max=1.25, step=0.25, value=0.25, fmt=2)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
    map=dict(x="mu", y="s", title="Smallest energy of the bulk times *C*", xlabel="chemical potential mu/*t*",
             ylabel="s-wave part Δ_s/Δ_0", vmin=-1.6, vmax=1.6, cmap="div", fine=5,
             key=[[-1.6, "-1.6, C=-2"], [0, "C=0"], [1.6, "1.6, C=2"]]),
)
D0 = 0.8                                               # chiral p-wave part Delta_0, in units of t


def superconductor(g, mu, s):
    """The BdG Hamiltonian of the geometry g, with the hopping -t and t = 1."""
    h = g.get_hamiltonian(tij=[-1.])
    h.add_onsite(-mu)
    h.add_pairing(mode="chiral_pwave", delta=D0 / 2)   # this is -i Delta_0 (sin kx + i sin ky), with Delta_0 = 2 delta
    h.add_swave(s * D0)
    return h


def bulk(mu, s):
    """Smallest energy and Chern number of the infinite lattice."""
    import numpy as np
    from pyqula import geometry
    (x, y) = (0., 0.)
    for w in (np.pi, 0.1, 0.003):                      # a mesh over the zone, then two finer ones around the minimum
        (kx, ky) = np.meshgrid(x + np.linspace(-w, w, 201), y + np.linspace(-w, w, 201))
        eps = -2 * (np.cos(kx) + np.cos(ky)) - mu
        pairing = s * D0 - 1j * D0 * (np.sin(kx) + 1j * np.sin(ky))   # one spin block, the other one has the same energies
        e = np.sqrt(eps ** 2 + np.abs(pairing) ** 2)   # the energy (5.9)
        i = np.argmin(e)
        (x, y) = (kx.flat[i], ky.flat[i])
    if e.min() < 1e-3:
        return 0.0, 0                                  # the gap is closed, and the Chern number is not defined
    return float(e.min()), int(round(float(superconductor(geometry.square_lattice(), mu, s).get_chern(nk=40))))


def map_value(p):
    (emin, C) = bulk(round(float(p["mu"]), 6) + 0.0, float(p["s"]))
    return C * emin


def compute(p):
    import numpy as np
    from pyqula import geometry
    mu, s = round(float(p["mu"]), 6) + 0.0, float(p["s"])
    g = geometry.square_ribbon(30)                     # 30 sites wide, periodic along x
    h = superconductor(g, mu, s)
    ks = np.linspace(-0.499, 0.499, 64)                # momentum in units of 2 pi
    ks = np.sort(np.append(ks, [-0.001, 0.001]))       # close to 0 and pi, but not there, since the two edges can mix
    nk = len(ks)
    (_, e, y) = h.get_bands(operator="yposition", kpath=[[k, 0., 0.] for k in ks])
    e, y = np.array(e).reshape(nk, -1, 2), np.array(y).reshape(nk, -1, 2)
    e, y = e[:, :, 0], np.mean(y, axis=2)              # every band is there twice, once for each spin block
    side = y / np.max(g.r[:, 1])                       # -1 at one edge, 0 in the middle, 1 at the other edge
    shown = np.where(np.min(np.abs(e), axis=0) < 1.5)[0]              # the bands that enter the plot

    (emin, C) = bulk(mu, s)
    text = "mu=%.1f *t* and Δ_s=%.2f Δ_0. " % (mu, s)
    if emin == 0:
        text += "The smallest energy of the bulk is zero, so the Chern number is not defined. This is a transition."
        text += " The bands of the ribbon keep a small gap, since its width is finite."
    else:
        text += "The smallest energy of the bulk is %.2f *t*, and the Chern number is C=%d. " % (emin, C)
        if C != 0:
            text += "Two branches at each edge go through the gap, one from each spin block, and they are on top of each other."
            if emin < 0.25:
                text += " Close to the transition the edge states are wide, and the two edges of this ribbon mix and leave a small gap at zero energy."
        else:
            text += "No edge branch crosses zero energy. "
            text += ("The chemical potential is outside the band of the metal." if abs(mu) > 4
                     else "For this mu the chiral p-wave alone has no gap, and any s-wave part gives C=0." if mu in (0, -4, 4)
                     else "Here the s-wave part wins over the chiral p-wave.")
    k = 2 * np.pi * ks
    return dict(
        panels=[dict(title="BdG bands of a ribbon", xlabel="momentum *k* along the ribbon", ylabel="energy *E*/*t*",
                     xlim=[-np.pi, np.pi], ylim=[-1.5, 1.5], xticks=[[-np.pi, "-pi"], [0, "0"], [np.pi, "pi"]],
                     series=[dict(x=k, y=e[:, n], c=side[:, n], kind="line") for n in shown],
                     key=dict(cmap="edge", vmin=-1, vmax=1, ticks=[[-1, "one edge"], [0, "bulk"], [1, "other edge"]]))],
        text=text,
    )
