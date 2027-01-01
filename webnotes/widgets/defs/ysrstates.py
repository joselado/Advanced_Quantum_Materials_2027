"""Session 9, Section 9.7. A magnetic impurity in an s-wave superconducting chain, computed with pyqula."""
META = dict(
    id="ysrstates", title="The bound state of a magnetic impurity",
    params=[dict(name="JS", label="exchange *JS* in units of *t*", min=0.0, max=4.0, step=0.25, value=1.0, fmt=2),
            dict(name="V", label="ordinary potential *V* in units of *t*", min=0.0, max=2.5, step=0.5, value=0.0, fmt=1)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
    map=dict(x="JS", y="V", title="Energy *E*_b of the bound state", xlabel="exchange *JS*/*t*",
             ylabel="potential *V*/*t*", vmin=-1, vmax=1, cmap="div", fine=5,
             key=[[-1, "−Δ"], [0, "0"], [1, "Δ, gap edge"]]),
)


def map_value(p):
    """Energy of the bound state in units of Delta. For V=0 this is the formula (9.10) of the page."""
    a, b = float(p["JS"]) / 2, float(p["V"]) / 2       # pi nu_0 JS and pi nu_0 V, with nu_0 = 1/(2 pi t) at half filling
    c = 1 - a**2 + b**2
    return c / (c**2 + 4 * a**2)**0.5


def compute(p):
    import numpy as np
    from pyqula import geometry, embedding
    JS, V = float(p["JS"]), float(p["V"])
    delta = 0.2                                        # s-wave pairing, in units of t
    eta = delta / 20                                   # broadening
    g = geometry.chain().get_supercell(3)              # three sites, the impurity is on the first one
    h0 = g.get_hamiltonian(tij=[-1.])                  # the normal chain at half filling, hopping -t with t = 1
    h = h0.copy()
    h.add_swave(delta)                                 # the superconductor
    hv = h.copy()                                      # the same cell with the impurity
    hv.add_exchange([[0., 0., JS], [0., 0., 0.], [0., 0., 0.]])       # +JS for spin up and -JS for spin down
    hv.add_onsite([V, 0., 0.])                         # the same energy in the two spin channels
    x = np.linspace(-1.5, 1.5, 241)                    # energy in units of Delta
    dos = embedding.Embedding(h, m=hv).multidos(es=x * delta, delta=eta, nk=400)[1]      # one impurity in an infinite chain
    normal = embedding.Embedding(h0, m=h0).multidos(es=[0.], delta=eta, nk=400)[1][0]
    dos = np.array(dos) / (2 * normal)                 # the superconductor counts each state as an electron and as a hole

    eb = map_value(p)
    text = "*JS*=%.2f *t* and *V*=%.1f *t*. " % (JS, V)
    if JS == 0:
        text += ("There is no state inside the gap. " + ("This is the superconductor with no impurity." if V == 0
                 else "An ordinary potential acts in the same way in the two spin channels, so it does not break a Cooper pair."))
    elif abs(eb) < 0.01:
        text += ("The bound state is at zero energy within 0.01 Δ, and the two peaks are on top of each other. This is the crossing, where the "
                 "ground state changes.")
    elif eb > 0:
        text += "The bound state has *E*_b=%.2f Δ. This is positive, so it is empty in the ground state, which has the electron spin 0." % eb
        if eb > 0.94:
            text += " It is so close to the gap edge that the plot does not show a separate peak."
    else:
        text += ("The bound state has *E*_b=%.2f Δ. This is negative, so the ground state has one bound quasiparticle and the "
                 "electron spin 1/2." % eb)
    if 0.01 <= abs(eb) < 0.029:
        text += " The plot shows one peak, since the broadening is larger than the distance between the two."
    top = 9.0
    series = [dict(x=x, y=dos, kind="line", color=0)]
    if JS > 0:
        series += [dict(x=[eb, eb], y=[0, top], kind="dash", color=1, label="*E*_b"),
                   dict(x=[-eb, -eb], y=[0, top], kind="dash", color=4, label="−*E*_b")]
    return dict(
        panels=[dict(title="Density of states at the impurity", xlabel="energy *E*/Δ", ylabel="in units of the normal state",
                     xlim=[-1.5, 1.5], ylim=[0, top], xticks=[[-1, "-1"], [0, "0"], [1, "1"]], series=series)],
        text=text,
    )
