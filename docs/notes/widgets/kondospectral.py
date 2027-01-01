"""Session 8, Section 8.13. The conduction electrons of a Kondo lattice on a chain, with a hopping of the spinons."""
META = dict(
    id="kondospectral", title="The gap of the Kondo lattice",
    params=[dict(name="g", label="hybridization gamma_K in units of *t*", min=0.0, max=1.0, step=0.1, value=0.5, fmt=1),
            dict(name="chi", label="spinon hopping *χ* in units of *t*", min=-0.2, max=0.2, step=0.05, value=0.0, fmt=2)],
    packages=["numpy"], pyqula=False, pack=True,
    map=dict(x="g", y="chi", title="Indirect gap, in units of *t*", xlabel="hybridization gamma_K/*t*",
             ylabel="spinon hopping *χ*/*t*", vmin=-1.5, vmax=1.5, cmap="div", fine=5,
             key=[[-1.5, "-1.5, overlap"], [0, "0"], [1.5, "1.5, gap"]]),
)


def bands(g, chi, k):
    """The lower band, the upper band, and the weight of the upper band on the conduction electrons."""
    import numpy as np
    eps = -2 * np.cos(k)                               # conduction band, with t = 1
    f = 2 * chi * np.cos(k)                            # spinon band
    r = np.sqrt((eps - f) ** 2 / 4 + g ** 2)           # from H(k) = [[eps, -g], [-g, f]]
    ratio = np.divide(eps - f, 2 * r, out=np.zeros_like(r), where=r > 1e-9)
    return (eps + f) / 2 - r, (eps + f) / 2 + r, (1 + ratio) / 2


def indirect_gap(g, chi):
    """Bottom of the upper band minus top of the lower band. It is negative when the two bands overlap in energy."""
    import numpy as np
    (lower, upper, w) = bands(g, chi, np.linspace(0, np.pi, 2001))
    return float(np.min(upper) - np.max(lower))


def map_value(p):
    return indirect_gap(float(p["g"]), float(p["chi"]))


def compute(p):
    import numpy as np
    g, chi = round(float(p["g"]), 6) + 0.0, round(float(p["chi"]), 6) + 0.0
    k = np.linspace(0, np.pi, 61)                      # the bands at -k are the same
    omega = np.linspace(-2.6, 2.6, 81)
    (lower, upper, w) = bands(g, chi, k)
    delta = 0.1                                        # half width of each level
    def level(e):
        return delta ** 2 / ((omega[:, None] - e) ** 2 + delta ** 2)  # Lorentzian with the maximum 1
    weight = w * level(upper) + (1 - w) * level(lower)                # the first index is the energy

    gap = indirect_gap(g, chi)
    text = "gamma_K=%.1f *t* and *χ*=%.2f *t*. " % (g, chi)
    if g == 0:
        text += ("The conduction electrons do not mix with the spinons. Their band crosses the Fermi level with no gap, so the "
                 "system is a metal.")
    elif abs(gap) < 1e-4:
        text += ("The top of the lower band and the bottom of the upper band have the same energy, so the indirect gap closes "
                 "here. The direct gap is still 2 gamma_K=%.1f *t*." % (2 * g))
    elif gap > 0:
        text += ("The indirect gap is %.3f *t*, and the direct gap is 2 gamma_K=%.1f *t*. The lower band is full, so the system is "
                 "a Kondo insulator." % (gap, 2 * g))
    else:
        text += ("The two bands overlap in energy by %.3f *t* and both of them cross the Fermi level, so the system is a metal. "
                 "The direct gap is still 2 gamma_K=%.1f *t*." % (-gap, 2 * g))
    return dict(
        panels=[dict(title="Spectral weight of the conduction electrons", xlabel="momentum *k*", ylabel="energy in units of *t*",
                     xlim=[0, np.pi], ylim=[-2.6, 2.6], xticks=[[0, "0"], [np.pi / 2, "pi/2"], [np.pi, "pi"]],
                     map=dict(z=weight, x=[0, np.pi], y=[-2.6, 2.6], vmin=0, vmax=1, cmap="seq", smooth=True),
                     key=dict(cmap="seq", vmin=0, vmax=1, ticks=[[0, "0"], [1, "maximum"]]),
                     series=[dict(x=k, y=lower, kind="dash", color=4, label="the two bands"),
                             dict(x=k, y=upper, kind="dash", color=4),
                             dict(x=[0, np.pi], y=[0, 0], kind="line", color=1, label="Fermi level")])],
        text=text,
    )
