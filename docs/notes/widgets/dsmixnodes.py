"""Session 5, Section 5.13. The nodes of a mixture of s-wave and d-wave pairing on the square lattice, from the BdG
energy (5.9) with Delta(k) = Delta_s + Delta_0 (cos kx - cos ky)."""
META = dict(
    id="dsmixnodes", title="The nodes of a mixture of s-wave and d-wave pairing",
    params=[dict(name="s", label="s-wave part Δ_s in units of Δ_0", min=0.0, max=2.0, step=0.25, value=0.75, fmt=2),
            dict(name="mu", label="chemical potential mu in units of *t*", min=-3.5, max=0.0, step=0.5, value=-1.0, fmt=1)],
    packages=["numpy"], pyqula=False, pack=True,
)


def compute(p):
    import numpy as np
    s, mu = float(p["s"]), round(float(p["mu"]), 6) + 0.0
    t, d0 = 1.0, 0.5                                   # hopping and d-wave part, the nodes depend only on s = Delta_s/Delta_0

    def eps(kx, ky):                                   # band of the metal, measured from the chemical potential
        return -2 * t * (np.cos(kx) + np.cos(ky)) - mu

    def gap(kx, ky):                                   # pairing Delta(k)
        return d0 * (s + np.cos(kx) - np.cos(ky))

    k = np.linspace(-np.pi, np.pi, 61)
    (kx, ky) = np.meshgrid(k, k)                       # the first index is ky
    energy = np.sqrt(eps(kx, ky) ** 2 + gap(kx, ky) ** 2)             # lowest excitation energy at each k

    # At a node cos kx + cos ky = -mu/2t, which is the Fermi surface, and cos kx - cos ky = -Delta_s/Delta_0.
    cx, cy = (-mu / (2 * t) - s) / 2, (-mu / (2 * t) + s) / 2
    nodes = []
    if cy < 1 + 1e-9:                                  # a cosine is at most 1, and beyond that there is no node
        (x, y) = np.arccos(np.clip([cx, cy], -1, 1))
        nodes = sorted({(a, b) for a in (x, -x) for b in (y + 0.0, 0.0 - y)})

    theta = np.linspace(0, 2 * np.pi, 241)             # direction from the center of the zone
    theta = np.sort(np.append(theta, [np.arctan2(b, a) % (2 * np.pi) for (a, b) in nodes]))
    c, d = np.cos(theta), np.sin(theta)
    lo, hi = 0 * theta, np.pi / np.maximum(np.abs(c), np.abs(d))      # from the center to the border of the zone
    for i in range(50):                                # the Fermi momentum in each direction, by bisection
        mid = (lo + hi) / 2
        inside = eps(mid * c, mid * d) < 0
        lo, hi = np.where(inside, mid, lo), np.where(inside, hi, mid)
    fx, fy = lo * c, lo * d
    deg = np.degrees(theta)

    text = "Δ_s=%.2f Δ_0 and mu=%.1f *t*. " % (s, mu)
    at = np.degrees(np.arctan2(abs(nodes[0][1]), abs(nodes[0][0]))) if nodes else 0
    if not nodes:
        text += ("The pairing has the same sign on the whole Fermi surface, so there is no node. The smallest energy on "
                 "the Fermi surface is %.2f Δ_0, at *θ*=0 and 180 degrees." % (s - 2 - mu / (2 * t)))
    elif cy > 1 - 1e-9:
        text += "The nodes have met in pairs at *θ*=0 and 180 degrees, and a larger Δ_s removes them. "
        text += ("For this mu the two directions end at the same momentum, the point X of the zone." if mu == 0
                 else "The pairing does not change its sign there, it only touches zero.")
    elif s == 0:
        text += "This is the pure d-wave, with four nodes on the diagonals of the zone, where the pairing changes its sign."
    else:
        text += ("The pairing changes its sign at four nodes, at *θ*=+-%.0f and 180 +- %.0f degrees. They are not on the "
                 "diagonals of the zone." % (at, at))
    pi = np.pi
    tk = [[-pi, "-pi"], [0, "0"], [pi, "pi"]]
    return dict(
        panels=[
            dict(title="Lowest excitation energy", xlabel="*k*_x", ylabel="*k*_y", square=True, xlim=[-pi, pi],
                 ylim=[-pi, pi], xticks=tk, yticks=tk,
                 map=dict(z=energy / d0, x=[-pi, pi], y=[-pi, pi], vmin=0, vmax=2, cmap="seq", smooth=True),
                 key=dict(cmap="seq", vmin=0, vmax=2, ticks=[[0, "0"], [1, "Δ_0"], [2, "2Δ_0 or more"]]),
                 series=[dict(x=fx, y=fy, kind="dash", color=1, label="Fermi surface of the metal")],
                 marks=[dict(x=a, y=b) for (a, b) in nodes]),
            dict(title="Energy on the Fermi surface", xlabel="angle *θ* in degrees", ylabel="energy *E*/Δ_0", xlim=[0, 360],
                 ylim=[-0.2, 4], xticks=[[v, str(v)] for v in (0, 90, 180, 270, 360)],
                 series=[dict(x=deg, y=np.abs(gap(fx, fy)) / d0, kind="line", color=0, label="this mixture"),
                         dict(x=deg, y=np.abs(gap(fx, fy) / d0 - s), kind="dash", color=4, label="d-wave alone")],
                 marks=[dict(x=np.degrees(np.arctan2(b, a) % (2 * np.pi)), y=0.) for (a, b) in nodes]),
        ],
        text=text,
    )
