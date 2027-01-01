"""Session 4, Section 4.11. The square lattice in a magnetic field of any strength, which is the Hofstadter butterfly: the
bands and the gaps against the flux per plaquette, and the Chern number in each gap."""
META = dict(
    id="butterfly", title="From Landau levels to the Hofstadter butterfly",
    params=[dict(name="phi", label="flux phi per plaquette, in units of *h*/*e*", min=1/60, max=0.5, step=1/60, value=0.1, fmt=3),
            dict(name="ef", label="Fermi energy *E*_F in units of *t*", min=-4.0, max=4.0, step=0.25, value=-3.0, fmt=2)],
    packages=["numpy"], pyqula=False, pack=True,
    map=dict(x="phi", y="ef", title="Chern number *C* in the gaps", xlabel="flux phi per plaquette",
             ylabel="Fermi energy *E*_F/*t*", vmin=-1, vmax=1, cmap="div", fine=6,
             key=[[-1, "\u2264\u22124"], [-0.55, "-1"], [0, "band or 0"], [0.55, "1"], [1, "\u22654"]]),
)


def harper(p, q, kx, ky):
    """Bloch Hamiltonian for the flux p/q in the Landau gauge, with q sites along x in the cell and the hopping -t, t = 1."""
    import numpy as np
    h = np.diag(-2 * np.cos(2 * np.pi * p / q * np.arange(q) + ky)).astype(complex)
    for n in range(q):
        h[n, (n + 1) % q] += -np.exp(1j * kx)          # hopping along x, with the momentum kx
        h[(n + 1) % q, n] += -np.exp(-1j * kx)
    return h


def gap_at(phi, ef):
    """Flux p/q, number r of bands below the Fermi energy, and the integers s and C of the gap, r/q = s + C p/q."""
    import numpy as np
    from fractions import Fraction
    f = Fraction(phi).limit_denominator(400)
    (p, q) = f.numerator, f.denominator
    # the energies depend on the momenta as cos(q kx) + cos(q ky), so these two momenta are the edges of each band
    e = np.array([np.linalg.eigvalsh(harper(p, q, k, k)) for k in [0., np.pi / q]])
    (low, high) = e.min(axis=0), e.max(axis=0)         # lower and upper edge of each of the q bands
    if np.any((low - 0.025 < ef) & (ef < high + 0.025)):
        return p, q, None, None, None                  # in a band, or closer than 0.025 t to one
    r = int(np.sum(high < ef))
    C = next(c for a in range(q) for c in (a, -a) if (r - p * c) % q == 0)    # the solution with the smallest |C|
    return p, q, r, (r - p * C) // q, C


def map_value(p):
    C = gap_at(float(p["phi"]), float(p["ef"]))[4]
    if not C:
        return 0.
    return (0.4 + 0.15 * min(abs(C), 4)) * (1 if C > 0 else -1)       # the color stops at |C| = 4


def compute(p):
    import numpy as np
    ef = round(float(p["ef"]), 6) + 0.0
    (p, q, r, s, C) = gap_at(float(p["phi"]), ef)

    nk = 2 * max(3, 120 // q)                          # density of states, from a mesh of momenta
    ks = 2 * np.pi / q * (np.arange(nk) + 0.5) / nk
    hs = np.array([harper(p, q, kx, ky) for kx in ks[:nk // 2] for ky in ks])    # kx and -kx have the same energies
    levels = np.linalg.eigvalsh(hs).ravel()
    energies, delta = np.linspace(-4.2, 4.2, 281), 0.03
    dos = np.array([np.mean(delta / ((x - levels) ** 2 + delta ** 2)) / np.pi for x in energies])

    text = "phi=%d/%d and *E*_F=%.2f *t*. " % (p, q, ef)
    if C is None:
        text += ("The Fermi energy is in a band or closer than 0.025 *t* to one. In a band the bulk is not an insulator, and its Hall "
                 "conductivity is not quantized.")
    elif r == 0:
        text += "The Fermi energy is below all the states, so there are no electrons and *C*=0."
    elif r == q:
        text += "The Fermi energy is above all the states, so the band is full and *C*=0."
    else:
        text += "The Fermi energy is in a gap with *C*=%d, and there are *n*=%.3f electrons per site. " % (C, r / q)
        if s == 0 and ef < 0:
            text += "This is *n*=*C*phi, as many electrons as %d filled Landau level%s." % (C, "" if C == 1 else "s")
        elif s == 1 and C < 0 and ef > 0:
            text += "This is *n*=1+*C*phi, the full band without the states of %d Landau level%s." % (-C, "" if C == -1 else "s")
        else:
            text += "This is *n*=*s*+*C*phi with *s*=%d, a gap that the continuum does not have." % s
    top = 1.8
    return dict(
        panels=[dict(title="Density of states at this flux", xlabel="states per site, in units of 1/*t*", ylabel="energy *E*/*t*",
                     xlim=[0, top], ylim=[-4.2, 4.2],
                     series=[dict(x=dos, y=energies, kind="line", color=0),
                             dict(x=[0, top], y=[ef, ef], kind="dash", color=1, label="Fermi energy")])],
        text=text,
    )
