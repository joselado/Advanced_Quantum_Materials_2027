"""Session 9, Section 9.8. The bound state of an impurity or a vacancy in the Haldane model with a staggered potential, from
the Green function of the infinite lattice. The impurity W is on a site with the onsite energy +M."""
META = dict(
    id="vacancybound", title="The bound state of an impurity in a Chern insulator",
    params=[dict(name="M", label="staggered potential *M* in units of *t*", min=0.0, max=0.8, step=0.05, value=0.3, fmt=2),
            dict(name="w", label="inverse strength *t*/*W*, 0 is the vacancy", min=-0.5, max=0.5, step=0.1, value=0.0, fmt=1)],
    packages=["numpy"], pack=True,
    map=dict(x="M", y="w", title="Distance of *E*_b from the band, in *t*", xlabel="*M*/*t*, and *C* changes at 0.52",
             ylabel="inverse strength *t*/*W*", vmin=-0.3, vmax=0.3, cmap="div", fine=5,
             key=[[-0.3, "0.3, C=0"], [0, "0"], [0.3, "0.3 or more, C=1"]]),
)
T2 = 0.1                                               # second-neighbor hopping, with the phase pi/2
ETA = 0.015                                            # broadening, and a state closer than this to the edge has no separate peak


def lattice(M, nk=300):
    """The Bloch Hamiltonian is [[m, f], [f*, -m]] in units of t. This gives m and |f|^2 on a k-mesh that holds K and K'."""
    import numpy as np
    k = 2 * np.pi * np.arange(nk) / nk
    a, b = np.meshgrid(k, k)
    f2 = np.abs(1 + np.exp(1j * a) + np.exp(1j * b))**2                # first neighbors
    m = M + 2 * T2 * (np.sin(a) - np.sin(b) - np.sin(a - b))           # staggered potential and second neighbors
    return m, f2


def bound_state(M, w):
    """Edge of the gap, which goes from -edge to edge, and energy of the bound state. The energy is None with no state."""
    import numpy as np
    m, f2 = lattice(M)
    edge = float(np.sqrt(np.min(m**2 + f2)))

    def G(E):                                          # Green function of the clean lattice on the site of the impurity
        return float(np.mean((E + m) / (E**2 - m**2 - f2)))

    lo, hi = -edge * (1 - 1e-6), edge * (1 - 1e-6)
    chern = M < 3 * 3**0.5 * T2
    if w >= G(lo):                                     # G falls with E, so w = G(E) has one solution or none
        return edge, (-edge if chern else None)        # for C=1 G diverges at -edge, and the state is there
    if w <= G(hi):
        return edge, (edge if not chern or M == 0 else None)           # for C=0 G diverges at +edge
    for _ in range(40):                                # bisection
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if G(mid) > w else (lo, mid)
    return edge, (lo + hi) / 2


def map_value(p):
    M, w = round(float(p["M"]), 6), round(float(p["w"]), 6)
    edge, E = bound_state(M, w)
    d = 0.0 if E is None else edge - abs(E)
    return 0.0 if d < ETA else d if M < 3 * 3**0.5 * T2 else -d      # the sign tells the Chern number


def compute(p):
    import numpy as np
    M, w = round(float(p["M"]), 6) + 0.0, round(float(p["w"]), 6) + 0.0
    m, f2 = lattice(M)
    energies = np.linspace(-1.2, 1.2, 301)
    clean, dos = [], []
    for E in energies + 1j * ETA:
        D = E**2 - m**2 - f2
        G00, Gnn = np.mean((E + m) / D), np.mean((E - m) / D)          # on the site of the impurity, and on a neighbor
        G0n = np.mean(f2 / D) / 3                      # from the site to one of its three neighbors
        T = 1 / (w - G00)                              # T-matrix, and w = 1/W = 0 removes the site
        clean.append(-3 * Gnn.imag / np.pi)            # sum over the three neighbors
        dos.append(-3 * (Gnn + G0n * T * G0n).imag / np.pi)

    edge, E = bound_state(M, w)
    C = 1 if M < 3 * 3**0.5 * T2 else 0
    name = "vacancy" if w == 0 else "impurity"
    text = "*M*=%.2f *t* and %s. The Chern number is C=%d and the gap goes from %.2f *t* to %.2f *t*. " % (
        M, "*W* is infinite" if w == 0 else "*W*=%.1f *t*" % (1 / w), C, -edge, edge)
    peak = E is not None and edge - abs(E) >= ETA
    if peak:
        text += "The %s binds a state at *E*_b=%.2f *t*." % (name, round(E, 2) + 0.0)
        if C == 0:
            text += " So an attractive impurity can give a peak in the gap also when C=0."
    elif E is not None:
        text += "The bound state is less than 0.015 *t* from the %s edge of the gap, so with this broadening the plot cannot tell it from the edge of the band" % (
            "lower" if E < 0 else "upper")
        text += ", although C=1." if C == 1 else "."
    else:
        text += "There is no bound state in the gap" + (", although C=1. This attractive impurity is too weak." if C == 1 else ".")
        if max(np.array(dos) - np.array(clean)) > 1.5:
            text += " The peak is at an energy inside the band, so it is a resonance and it is not a bound state."
    top = 9.0
    series = [dict(x=energies, y=clean, kind="line", color=3, label="no impurity"),
              dict(x=energies, y=dos, kind="line", color=0, label="with the %s" % name),
              dict(x=[-edge, -edge], y=[0, top], kind="dash", color=4, label="edges of the gap"),
              dict(x=[edge, edge], y=[0, top], kind="dash", color=4)]
    return dict(
        panels=[dict(title="Density of states on the three neighbors", xlabel="energy in units of *t*", ylabel="states per unit of energy, in 1/*t*",
                     xlim=[-1.2, 1.2], ylim=[0, top], series=series)],
        text=text,
    )
