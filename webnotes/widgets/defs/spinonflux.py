"""Session 8, Section 8.9. The spinons (8.15) on the square lattice, with a flux phi and -phi on alternate plaquettes and a stronger
bond, the one to the right of every A site, which is one bond of every four. The other hoppings are chi = 1."""
META = dict(
    id="spinonflux", title="Fermi surface, Dirac points or gap",
    params=[dict(name="phi", label="flux phi in units of *\u03c0*", min=0.0, max=1.0, step=0.125, value=0.5, fmt=3),
            dict(name="d", label="extra strength *d* of one bond", min=0.0, max=2.5, step=0.25, value=0.5, fmt=2)],
    packages=["numpy"], pyqula=False, pack=True,
    map=dict(x="phi", y="d", title="Gap in units of chi", xlabel="flux phi/*\u03c0*",
             ylabel="extra strength *d*", vmin=0, vmax=3, cmap="seq", fine=6, key=[[0, "0, no gap"], [3, "3 or more"]]),
)


def energy(phi, d, kx, ky):
    """The two bands are +energy and -energy. Two sites per cell, A and B, and the hopping from B to A sums over four bonds."""
    import numpy as np
    a = np.exp(1j * phi / 4)                           # four such phases around a plaquette give the flux phi
    return np.abs(a * (2 * np.cos(kx) + d * np.exp(1j * kx)) + np.conj(a) * 2 * np.cos(ky))


def dirac_points(phi, d):
    """The momenta of zero energy between -pi and pi, or an empty list when there is a gap."""
    import numpy as np
    # Zero energy needs (2+d) cos kx = -2 cos ky cos(phi/2) and d sin kx = 2 cos ky sin(phi/2).
    c, s = np.cos(phi / 2), np.sin(phi / 2)
    n = np.hypot(c * d, s * (2 + d))                   # cos^2 kx + sin^2 kx = 1 then gives |cos ky| = d (2+d)/2n
    if n < 1e-9 or d * (2 + d) > 2 * n + 1e-9:
        return []
    ky = np.arccos(min(1.0, d * (2 + d) / (2 * n)))
    kx = np.arctan2(s * (2 + d), -c * d)
    return sorted({(x, y) for (x, y0) in [(kx, ky), (kx - np.pi, np.pi - ky)] for y in (y0, -y0)})


def lowest(phi, d, kx):
    """The lowest positive energy at each kx, over all the ky."""
    import numpy as np
    A = (2 * np.cos(kx) + d * np.exp(1j * kx)) * np.exp(1j * phi / 2)
    ky = np.arccos(np.clip(-A.real / 2, -1, 1))        # |A + 2 cos ky| has its minimum where 2 cos ky = -Re A
    return energy(phi, d, kx, ky)


def gap(phi, d):
    """The gap between the two bands."""
    import numpy as np
    if d == 0 or dirac_points(phi, d):
        return 0.0
    return 2 * float(np.min(lowest(phi, d, np.linspace(np.pi / 2, np.pi, 20001))))


def map_value(p):
    import numpy as np
    return gap(np.pi * float(p["phi"]), float(p["d"]))


def compute(p):
    import numpy as np
    f, d = round(float(p["phi"]), 6) + 0.0, round(float(p["d"]), 6) + 0.0
    phi, pi = np.pi * f, np.pi
    k = np.linspace(-pi, pi, 61)
    (kx, ky) = np.meshgrid(k, k)                       # the first index is ky
    points = dirac_points(phi, d)
    half = np.linspace(pi / 2, pi, 1001)
    x0 = points[-1][0] if points else pi / 2 if d == 0 else half[np.argmin(lowest(phi, d, half))]    # the cut through the lowest energy
    q = np.sort(np.append(np.linspace(-pi, pi, 241), [y for (x, y) in points if x == x0]))
    cut = energy(phi, d, x0, q)

    text = "phi=%.3f *\u03c0* and *d*=%.2f. " % (f, d)
    if f == 0 and d == 0:
        text += ("The energy is zero on a whole line, which is a spinon Fermi surface. It is the same line as the border of the "
                 "zone of the two-site cell. The cut crosses it at two points.")
    elif points and abs(points[-1][1]) < 1e-3:
        text += ("The two Dirac points have met at one momentum, which the map of the upper band shows at *k*_y=0 and again at *k*_y=+-pi. This is the "
                 "transition, and a larger *d* opens a gap.")
    elif points:
        text += ("The four bonds are equal. The flux alone gives two Dirac points, drawn as rings, and no gap. " if d == 0 else
                 "The two bands touch at two Dirac points, drawn as rings, so the spinons have no gap. ")
        text += "The map of the upper band is larger than the zone of the two-site cell, so it shows each point twice."
    else:
        text += "No momentum has zero energy, so the spinons are gapped. The gap between the two bands is %.3f chi" % gap(phi, d)
        text += ", which is too small to see in the plots." if gap(phi, d) < 0.1 else "."
    return dict(
        panels=[
            dict(title="Upper band, *E*/chi", xlabel="*k*_x", ylabel="*k*_y", square=True, xlim=[-pi, pi],
                 ylim=[-pi, pi], xticks=[[-pi, "-pi"], [0, "0"], [pi, "pi"]], yticks=[[-pi, "-pi"], [0, "0"], [pi, "pi"]],
                 map=dict(z=energy(phi, d, kx, ky), x=[-pi, pi], y=[-pi, pi], vmin=0, vmax=3, cmap="seq", smooth=True),
                 key=dict(cmap="seq", vmin=0, vmax=3, ticks=[[0, "0"], [3, "3 or more"]]),
                 series=[dict(x=[-pi, 0, pi, 0, -pi], y=[0, pi, 0, -pi, 0], kind="dash", color=4, label="zone of the two-site cell"),
                         dict(x=[x0, x0], y=[-pi, pi], kind="line", color=1, label="cut")],
                 marks=[dict(x=x, y=y) for (x, y) in points]),
            dict(title="Bands on the cut", xlabel="*k*_y at the *k*_x of the cut", ylabel="energy in units of chi",
                 xlim=[-pi, pi], ylim=[-5.5, 5.5], xticks=[[-pi, "-pi"], [0, "0"], [pi, "pi"]],
                 series=[dict(x=q, y=cut, kind="line", color=0), dict(x=q, y=-cut, kind="line", color=0)]),
        ],
        text=text,
    )
