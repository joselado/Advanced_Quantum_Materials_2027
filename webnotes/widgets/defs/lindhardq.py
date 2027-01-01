"""Session 9, Section 9.4b. The static Lindhard function of the square lattice over the plane of q, for one spin."""
META = dict(
    id="lindhardq", title="The Lindhard function of the square lattice",
    params=[dict(name="mu", label="chemical potential mu in units of *t*", min=-3.5, max=0.0, step=0.25, value=0.0, fmt=2),
            dict(name="T", label="temperature *T* in units of *t*", values=[0.1, 0.15, 0.2, 0.3, 0.5], value=0.1, fmt=2)],
    packages=["numpy"], pack=True,
)


def compute(p):
    import numpy as np
    mu, T = round(float(p["mu"]), 6) + 0.0, float(p["T"])
    pi, nk = np.pi, 80
    k = 2 * pi * (np.arange(nk) + 0.5) / nk            # k-mesh
    kx, ky = np.meshgrid(k, k)

    def band(kx, ky):
        return -2 * (np.cos(kx) + np.cos(ky)) - mu     # energy from the chemical potential, with t = 1

    def fermi(e):
        return 1 / (np.exp(e / T) + 1)

    e1, f1 = band(kx, ky), fermi(band(kx, ky))

    def chi(qx, qy):                                   # the Lindhard function (9.4)
        e2 = band(kx + qx, ky + qy)
        d = e2 - e1
        same = np.abs(d) < 1e-5                        # two equal energies give the derivative of the Fermi function
        return float(np.mean(np.where(same, f1 * (1 - f1) / T, (f1 - fermi(e2)) / np.where(same, 1.0, d))))

    n = 20                                             # the map, from -3 pi/2 to 3 pi/2 in steps of pi/20
    tri = {(i, j): chi(pi * i / n, pi * j / n) for i in range(n + 1) for j in range(i + 1)}
    back = [abs((i + n) % (2 * n) - n) for i in range(-3 * n // 2, 3 * n // 2 + 1)]      # back to 0 <= q <= pi
    z = np.array([[tri[max(i, j), min(i, j)] for i in back] for j in back])              # the symmetry of the square

    s = np.arange(81) / 40                             # the cut, from 0 to 1 is Gamma to X, from 1 to 2 is X to M
    cut = np.array([chi(pi * min(a, 1), pi * max(a - 1, 0)) for a in s])
    c0, best = cut[0], int(np.argmax(cut))
    top = max(cut[best], float(z.max()))
    at = ("(pi, 0)" if best == 40 else "(%.2f pi, 0)" % s[best] if best < 40 else "(pi, %.2f pi)" % (s[best] - 1))

    text = "mu=%.2f *t* and *T*=%.2f *t*, with %.2f electrons per site for one spin. " % (mu, T, np.mean(f1))
    flat = top < 1.15 * c0
    if flat:
        text += ("The response is almost flat around *q*=0, with *χ*_0(0)=%.3f/*t*, and it falls to %.3f/*t* at (pi, pi). "
                 "The Fermi surface is close to a circle, and no single vector joins long parts of it." % (c0, cut[80]))
        if top > 1.05 * c0:
            text += " Before it falls it has a weak maximum of %.3f/*t*, close to *q*=%s." % (top, at)
    elif best == 80:
        text += "The maximum is at (pi, pi), with %.3f/*t*, which is %.1f times the value at *q*=0. " % (top, top / c0)
        text += ("This vector joins the opposite sides of the Fermi surface, and the temperature keeps the peak finite." if mu == 0
                 else "Away from mu=0 this vector does not join the Fermi surface to itself, but at this temperature the peak stays there.")
    else:
        text += "The maximum is close to *q*=%s, with %.3f/*t*, which is %.1f times the value at *q*=0. " % (at, top, top / c0)
        text += "The vector (pi, pi) does not join the Fermi surface to itself, and the response at (pi, pi) is %.3f/*t*." % cut[80]
    tk, h = [[-pi, "-pi"], [0, "0"], [pi, "pi"]], 1.5 * pi
    return dict(
        panels=[
            dict(title="*χ*_0(*q*) over the plane of *q*", xlabel="*q*_x", ylabel="*q*_y", square=True,
                 xlim=[-h, h], ylim=[-h, h], xticks=tk, yticks=tk,
                 map=dict(z=z, x=[-h, h], y=[-h, h], vmin=0, vmax=top, cmap="seq", smooth=True),
                 key=dict(cmap="seq", vmin=0, vmax=top, ticks=[[0, "0"], [top, "maximum, %.3f/*t*" % top]]),
                 series=[dict(x=[-pi, pi, pi, -pi, -pi], y=[-pi, -pi, pi, pi, -pi], kind="dash", color=4, label="first zone"),
                         dict(x=[0, pi, pi], y=[0, 0, pi], kind="line", color=1, label="the cut")]),
            dict(title="Cut along Γ, X and M", xlabel="*q* along the cut", ylabel="*χ*_0(*q*), in units of 1/*t*",
                 xlim=[-0.05, 2.05], ylim=[0, 0.72], xticks=[[0, "Γ"], [1, "X"], [2, "M"]],
                 series=[dict(x=s, y=cut, kind="line", color=1)], marks=[] if top <= 1.05 * c0 else [dict(x=s[best], y=cut[best])]),
        ],
        text=text,
    )
