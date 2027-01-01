"""Session 4, Section 4.17. Quasiholes at the origin of the Laughlin state (4.12) of 40 electrons, from a Monte Carlo sampling
of |Psi|^2: the density around them, and the number of electrons that they remove from a disc."""
META = dict(
    id="laughlinholes", title="The fractional charge of the quasiholes",
    params=[dict(name="m", label="exponent *m* of the Laughlin state", values=[1, 3, 5], value=3, fmt=0),
            dict(name="p", label="quasiholes *p* at the origin", min=0, max=6, step=1, value=1, fmt=0)],
    packages=["numpy"], pyqula=False, pack=True,
    live=False,                                        # the sampling takes about ten seconds per point
)
N = 40                                                 # number of electrons


def electrons_inside(m, p, R, walkers=200, sweeps=1000, skip=200):
    """Mean number of electrons inside each radius of R, for each walker, in the state prod_i z_i^p Psi_m. Lengths are in l_B.
    The walkers are independent, so their spread gives the statistical error."""
    import numpy as np
    rng = np.random.default_rng([m, p])                # a fixed seed
    z = np.sqrt(2 * (m * N + p) * rng.random((N, walkers))) * np.exp(2j * np.pi * rng.random((N, walkers)))
    inside = np.zeros((len(R), walkers))
    for sweep in range(skip + sweeps):
        for i in range(N):                             # a trial step of the electron i in each walker
            new = z[i] + np.sqrt(m / 2) * (rng.normal(size=walkers) + 1j * rng.normal(size=walkers))
            (a, b) = new - z, z[i] - z                 # distances to the other electrons, after and before
            a[i] = b[i] = 1
            ratio = np.prod((a.real ** 2 + a.imag ** 2) / (b.real ** 2 + b.imag ** 2), axis=0) ** m
            ratio *= np.abs(new / z[i]) ** (2 * p) * np.exp((np.abs(z[i]) ** 2 - np.abs(new) ** 2) / 2)
            ok = rng.random(walkers) < ratio           # the rule of Metropolis, with |Psi_new|^2 / |Psi_old|^2
            z[i, ok] = new[ok]
        if sweep >= skip:
            inside += np.sum(np.abs(z) < R[:, None, None], axis=1)
    return inside / sweeps


def compute(p):
    import numpy as np
    m, p = int(p["m"]), int(p["p"])
    R = np.arange(0, 17.6, 0.25)
    holes = electrons_inside(m, p, R)                  # with the p quasiholes
    missing = electrons_inside(m, 0, R) - holes if p > 0 else 0 * holes
    n = holes.mean(axis=1)
    density = 2 * np.diff(n) / np.diff(R ** 2)         # 2 pi l_B^2 times the density in each ring
    if p == 0:
        density[:4] = 2 * n[4] / R[4] ** 2             # few electrons are in the first rings, so we take their mean
    x = np.linspace(-12, 12, 81)
    z = np.interp(np.hypot(x[:, None], x[None, :]), (R[1:] + R[:-1]) / 2, density)

    (r1, r2) = {1: (5.5, 6.5), 3: (6, 10), 5: (7, 12)}[m]   # away from the holes and from the edge of the droplet
    far = missing[(R >= r1) & (R <= r2)].mean(axis=0)  # one number for each walker
    mean, error = far.mean(), np.ceil(100 * far.std() / np.sqrt(len(far))) / 100      # the error is rounded up
    share = "%d" % (p // m) if p % m == 0 else "%d/%d=%.2f" % (p, m, p / m)

    text = "*m*=%d and *p*=%d. " % (m, p)
    if p == 0:
        text += "There is no quasihole, and the density is close to 1/%d around the origin. No electron is missing." % m if m > 1 else \
                "There is no quasihole, and the density is close to 1 around the origin. No electron is missing."
    else:
        text += ("For *R* from %g to %g *\u2113*_B the mean number of missing electrons is %.2f, with a statistical error below "
                 "%.2f. " % (r1, r2, mean, error))
        text += "The expected number is *p*/*m*=%s, " % share
        text += ("since each hole of the filled level removes one electron." if m == 1 else
                 "so %d quasiholes together remove %s." % (p, "one electron" if p == m else "two electrons") if p % m == 0 else
                 "which is not a whole number of electrons.")
        if abs(mean - p / m) > error:
            text += " The difference comes from the oscillations of the curve around *p*/*m*."
    keep = R <= 12
    c = np.linspace(0, 2 * np.pi, 61)
    ring = [dict(x=np.sqrt(2 * p) * np.cos(c), y=np.sqrt(2 * p) * np.sin(c), kind="dash", color=1,
                 label="area of %d flux quant%s" % (p, "um" if p == 1 else "a"))] if p > 0 else []
    tk = [[-10, "-10"], [-5, "-5"], [0, "0"], [5, "5"], [10, "10"]]
    return dict(
        panels=[
            dict(title="Density of the electrons", xlabel="*x*/*\u2113*_B", ylabel="*y*/*\u2113*_B", square=True,
                 xlim=[-12, 12], ylim=[-12, 12], xticks=tk, yticks=tk, series=ring,
                 map=dict(z=z, x=[-12, 12], y=[-12, 12], vmin=0, vmax=1.5 / m, cmap="seq", smooth=True),
                 key=dict(cmap="seq", vmin=0, vmax=1.5 / m, ticks=[[0, "0"], [1 / m, "1" if m == 1 else "1/%d" % m]])),
            dict(title="Electrons missing inside the radius *R*", xlabel="radius *R*/*\u2113*_B", ylabel="number of electrons",
                 xlim=[0, 12], ylim=[-0.3 / m, 8 / m],
                 series=[dict(x=[0, 12], y=[p / m, p / m], kind="dash", color=1, label="*p*/*m*=" + share),
                         dict(x=R[keep], y=missing.mean(axis=1)[keep], kind="line", color=0, label="Monte Carlo")]),
        ],
        text=text,
    )
