"""Session 2, Section 2.11b. The flat band of the kagome lattice with two kinds of triangles and a second-neighbor hopping."""
META = dict(
    id="kagomeflat", title="The flat band of the kagome lattice",
    params=[dict(name="t2", label="second-neighbor hopping *t*_2 in units of *t*", min=-0.15, max=0.15, step=0.05, value=0.1, fmt=2),
            dict(name="r", label="ratio *t*'/*t* of the two kinds of triangles", min=0.5, max=1.0, step=0.05, value=1.0, fmt=2)],
    packages=["numpy"], pyqula=False, pack=True,
)


def compute(p):
    import numpy as np
    t2, r = round(float(p["t2"]), 6) + 0.0, round(float(p["r"]), 6)   # in units of t = 1
    a, b = np.array([1, 0]), np.array([1/2, np.sqrt(3)/2])            # from site 1 to site 2, and from site 1 to site 3
    bonds = [(0, 1, a, 2*b - a), (0, 2, b, 2*a - b), (1, 2, b - a, a + b)]    # two sites, first and second neighbor

    def energies(k):                                   # the three bands at the momenta k
        H = np.zeros(k.shape[:-1] + (3, 3), complex)
        for (i, j, d, n) in bonds:
            H[..., i, j] = -np.exp(1j * k @ d) - r * np.exp(-1j * k @ d) - 2 * t2 * np.cos(k @ n)
            H[..., j, i] = np.conj(H[..., i, j])
        return np.linalg.eigvalsh(H)

    G, K, M = np.array([0, 0]), np.array([2*np.pi/3, 0]), np.array([np.pi/2, np.pi/2/np.sqrt(3)])
    nodes, steps = [G, K, M, G], [60, 30, 52]          # steps in proportion to the lengths
    path = [u + (v - u) * j / n for u, v, n in zip(nodes, nodes[1:], steps) for j in range(n)] + [G]
    e = energies(np.array(path))
    s = np.arange(len(path))

    q = np.linspace(-2.5, 2.5, 61)
    kx, ky = np.meshgrid(q, q)                         # the first index is ky
    z = energies(np.stack([kx, ky], axis=-1))[..., 2] - (1 + r)       # the top band from t + t'

    at_G, at_K, gap = e[0, 2], e[60, 2], e[60, 1] - e[60, 0]
    text = "*t*_2=%.2f *t* and *t*'=%.2f *t*. " % (t2, r)
    if t2 == 0:
        text += "The top band is flat, at *t*+*t*'=%.2f *t*. " % at_G
    else:
        text += ("The top band is not flat any more. It goes from %.2f *t* at \u0393 to %.2f *t* at K, so its width is %.2f *t*. "
                 % (at_G, at_K, abs(at_G - at_K)))
    text += ("The two other bands cross at K." if r == 1 else "The two other bands have a gap of %.2f *t* at K." % gap)

    c = np.pi / 3 * np.arange(7)                       # the corners of the first zone
    tk = [[-2, "-2"], [0, "0"], [2, "2"]]
    return dict(
        panels=[
            dict(title="Bands", xlabel="momentum along the path", ylabel="energy in units of *t*",
                 xlim=[0, s[-1]], ylim=[-5, 3], xticks=[[0, "\u0393"], [60, "K"], [90, "M"], [142, "\u0393"]],
                 series=[dict(x=s, y=e[:, 0], kind="line", color=0, label="two other bands"),
                         dict(x=s, y=e[:, 1], kind="line", color=0),
                         dict(x=s, y=e[:, 2], kind="line", color=1, label="top band")]),
            dict(title="Top band, measured from *t*+*t*'", xlabel="*k*_x in units of 1/bond length",
                 ylabel="*k*_y in units of 1/bond length", square=True, xlim=[-2.5, 2.5], ylim=[-2.5, 2.5], xticks=tk, yticks=tk,
                 map=dict(z=z, x=[-2.5, 2.5], y=[-2.5, 2.5], vmin=-0.6, vmax=0.6, cmap="div", smooth=True),
                 key=dict(cmap="div", vmin=-0.6, vmax=0.6, ticks=[[-0.6, "-0.6 *t*"], [0, "0"], [0.6, "0.6 *t*"]]),
                 series=[dict(x=2*np.pi/3*np.cos(c), y=2*np.pi/3*np.sin(c), kind="dash", color=4, label="first zone")]),
        ],
        text=text,
    )
