"""Session 5, Section 5.18. The edge of a quantum spin Hall insulator with an exchange field h and a pairing Delta: the
BdG levels against k, and the smallest energy with a sign that tells which of the two opens the gap."""
META = dict(
    id="edgetsc", title="A helical edge with a magnet and a superconductor",
    params=[dict(name="h", label="exchange field *h* in units of Δ", min=0.0, max=2.5, step=0.25, value=0.5, fmt=2),
            dict(name="mu", label="chemical potential mu in units of Δ", min=0.0, max=2.0, step=0.25, value=0.75, fmt=2)],
    packages=["numpy"], pyqula=False, pack=True,
    map=dict(x="h", y="mu", title="Smallest energy, with the sign of the phase", xlabel="exchange field *h*/Δ",
             ylabel="chemical potential mu/Δ", vmin=-1.5, vmax=1.5, cmap="div", fine=5,
             key=[[-1.5, "magnet, 1.5 Δ"], [0, "0"], [1.5, "pairing, 1.5 Δ"]]),
)


def levels(h, mu, vk):
    """The four levels of H(k) at every vk, with the energies in units of Delta."""
    import numpy as np
    s0, sx, sz = np.eye(2), np.array([[0., 1.], [1., 0.]]), np.diag([1., -1.])
    kinetic = np.kron(sz, sz)                          # tau_z sigma_z, the first factor is the electron and the hole
    rest = -mu * np.kron(sz, s0) + h * np.kron(s0, sx) + np.kron(sx, s0)        # the last term is the pairing, Delta = 1
    return np.linalg.eigvalsh(vk[:, None, None] * kinetic + rest)


def smallest(h, mu):
    """The smallest positive energy over k, the vk >= 0 where it is, and the sign of the phase."""
    import numpy as np
    vk = np.linspace(0, 2.5, 1001)                     # the levels are the same at k and -k
    e = levels(h, mu, vk)[:, 2]                        # the lowest level above zero
    i = int(np.argmin(e))
    side = np.sqrt(1 + mu ** 2) - h                    # the level that crosses zero at k=0
    return float(e[i]), float(vk[i]), 0 if abs(side) < 1e-6 else int(np.sign(side))


def map_value(p):
    (e, vk, sign) = smallest(float(p["h"]), float(p["mu"]))
    return sign * e                                    # positive when the pairing wins, negative when the magnet wins


def compute(p):
    import numpy as np
    h, mu = float(p["h"]), float(p["mu"])
    vk = np.linspace(-3, 3, 241)
    e = levels(h, mu, vk)
    (emin, k0, sign) = smallest(h, mu)

    text = "*h*=%.2f Δ and mu=%.2f Δ. " % (h, mu)
    if sign == 0:
        text += "A level crosses zero energy at *k*=0, so the edge has no gap. This is the transition between the two phases."
    else:
        where = "at *k*=0" if k0 == 0 else "at *vk*=+-%.2f Δ" % k0
        text += "The smallest energy is %s Δ, %s. " % ("%.3f" % emin if emin < 0.01 else "%.2f" % emin, where)
        if h == 0:
            text += "There is no magnet, and the gap comes from the pairing alone."
        else:
            text += "The gap comes from the %s." % ("pairing" if sign > 0 else "magnet")
    bare = [dict(x=vk[::240], y=(a * vk + b * mu)[::240], kind="dash", color=4,
                 label="edge with *h*=Δ=0" if (a, b) == (1, 1) else None) for a in (1, -1) for b in (1, -1)]
    marks = [dict(x=x, y=y) for x in sorted({k0, -k0}) for y in (emin, -emin)] if sign else [dict(x=0., y=0.)]
    return dict(
        panels=[dict(title="BdG levels of the edge", xlabel="*vk*/Δ", ylabel="energy *E*/Δ", xlim=[-3, 3], ylim=[-3, 3],
                     series=bare + [dict(x=vk, y=e[:, n], kind="line", color=0) for n in range(4)], marks=marks)],
        text=text,
    )
