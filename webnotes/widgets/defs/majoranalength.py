"""Session 5, Section 5.16. The two end modes of an open Kitaev chain against its length and the chemical potential."""
META = dict(
    id="majoranalength", title="Majorana modes and the length of the chain",
    params=[dict(name="L", label="number of sites *L*", min=4, max=40, step=3, value=16, fmt=0),
            dict(name="mu", label="chemical potential mu in units of *t*", min=0.0, max=2.5, step=0.1, value=0.3, fmt=1)],
    packages=["numpy"], pack=True,
    map=dict(x="L", y="mu", title="Energy *E*_0 of the lowest level", xlabel="number of sites *L*",
             ylabel="chemical potential mu/*t*", vmin=-4, vmax=0, cmap="seq", fine=9,
             key=[[-4, "10^{-4} *t* or less"], [-2, "10^{-2} *t*"], [0, "*t*"]]),     # the color is the logarithm
)
DELTA = 0.1 * 2**0.5                                   # the pairing of the notebook, 0.14 t


def levels(L, mu):
    """Energies and eigenstates of the open chain of (5.19), with t = 1. The level L is the lowest one above zero."""
    import numpy as np
    right, left = np.eye(L, k=1), np.eye(L, k=-1)      # the bonds to the right and to the left neighbor
    h = -mu * np.eye(L) - right - left                 # chemical potential and hopping
    d = DELTA * (left - right)                         # pairing, antisymmetric for spinless electrons
    return np.linalg.eigh(np.block([[h, d], [d.T, -h]]))              # Nambu basis (c_1..c_L, c_1^+..c_L^+)


def map_value(p):
    import numpy as np
    L, mu = int(p["L"] + 0.5), round(float(p["mu"]), 6)               # the chain has an integer number of sites
    return round(max(-4.0, float(np.log10(abs(levels(L, mu)[0][L]) + 1e-99))), 2)


def compute(p):
    import numpy as np
    L, mu = int(round(p["L"])), round(float(p["mu"]), 6) + 0.0
    (e, v) = levels(L, mu)
    E0 = abs(float(e[L]))                              # the two lowest levels are at +E0 and -E0
    s = 1 - DELTA**2
    bulk = DELTA * np.sqrt(4 - mu**2 / s) if mu < 2 * s else abs(2 - mu)   # smallest energy of the infinite chain

    energies, delta = np.linspace(-1, 1, 201), 0.02
    peaks = delta / np.pi / ((energies[:, None] - e) ** 2 + delta**2)      # each level is a Lorentzian of width delta
    edge, middle = peaks @ v[0] ** 2, peaks @ v[L // 2] ** 2               # electron part on the first and the middle site

    Ls = np.arange(4, 41)                              # the lowest level of all the lengths at this mu
    E = np.array([abs(levels(n, mu)[0][n]) for n in Ls])
    low = -6.0                                         # a level at zero is drawn here
    lines = [dict(x=Ls, y=np.maximum(np.log10(E + 1e-99), low), kind="both", color=0, label="*E*_0")]
    xi = 1 / np.arctanh(DELTA)                         # decay length of the end modes
    if mu**2 < 4 * s:                                  # the overlap of the two end modes, without its oscillation
        top = 2 * DELTA * (4 - mu**2) / np.sqrt(4 * s - mu**2) * np.exp(-(Ls + 1) / xi)
        lines.append(dict(x=Ls, y=np.log10(top), kind="dash", color=1, label="decay exp(-*L*/xi)"))
    elif mu > 2:
        lines.append(dict(x=[4, 40], y=[np.log10(bulk)] * 2, kind="dash", color=4, label="infinite chain"))

    text = "*L*=%d and mu=%.1f *t*. " % (L, mu)
    if mu == 2:
        text += ("The gap of the infinite chain is closed. This is the transition. The lowest level is at *E*_0=%.3f *t*, and it goes "
                 "to zero slowly with the length." % E0)
    elif mu > 2:
        text += ("There are no end modes. The lowest level is at *E*_0=%.2f *t*, and a longer chain brings it down to %.2f *t* "
                 "and not to zero. The chain is almost full, so the electron states are at negative energy, from -*E*_0 down." % (E0, bulk))
    elif E0 >= bulk:
        text += ("The lowest level is at *E*_0=%.2f *t*, and the bulk states of a long chain start at %.2f *t*. This chain is too "
                 "short, and no level is inside the gap." % (E0, bulk))
    elif E0 < 1e-12:
        text += "The two lowest levels are exactly at zero. " + (
            "This happens at mu=0 for every odd *L*, also in a short chain." if mu == 0
            else "The overlap of the two end modes oscillates, and here it vanishes.")
    else:
        text += "The two lowest levels are at +-%.2g *t*, inside the gap. " % E0
        if E0 < delta / 2:
            text += "This is smaller than the broadening %.2f *t* of the peaks, so the edge shows one peak at zero." % delta
        else:
            text += "The two end modes overlap, and this moves them away from zero."
            if E0 < 1.5 * delta:
                text += (" The splitting is close to the broadening %.2f *t* of the peaks, so the two peaks at the edge can look "
                         "like one." % delta)
    return dict(
        panels=[
            dict(title="Density of states", xlabel="energy *E*/*t*", ylabel="electron states per site, in 1/*t*",
                 xlim=[-1, 1], ylim=[0, 6],
                 series=[dict(x=energies, y=edge, kind="line", color=0, label="edge"),
                         dict(x=energies, y=middle, kind="line", color=1, label="middle")]),
            dict(title="Lowest level against the length", xlabel="number of sites *L*", ylabel="energy *E*_0/*t*",
                 xlim=[2, 42], ylim=[low - 0.2, 0.3], yticks=[[low, "0"], [-4, "10^{-4}"], [-2, "10^{-2}"], [0, "1"]],
                 series=lines, marks=[dict(x=L, y=max(low, float(np.log10(E0 + 1e-99))))]),
        ],
        text=text,
    )
