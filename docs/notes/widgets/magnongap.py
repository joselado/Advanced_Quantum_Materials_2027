"""Session 6, Section 6.15. The magnons of a ferromagnet and of an antiferromagnet with an easy axis in the exchange."""
META = dict(
    id="magnongap", title="The gap of the magnons with an easy axis",
    params=[dict(name="r", label="ratio *J*_z/*J* of the exchange", min=1.0, max=1.1, step=0.005, value=1.05, fmt=3)],
    packages=["numpy"], pyqula=False, pack=True,
)


def ferromagnet(r, gamma):
    """Energy in units of |J|Sz. The onsite energy comes from the exchange along z, and the hopping from the one in the plane."""
    return r - gamma


def antiferromagnet(r, gamma):
    """Energy in units of |J|Sz, from the Bogoliubov matrix [[r, -gamma], [gamma, -r]]."""
    import numpy as np
    return np.sqrt(np.maximum(r ** 2 - gamma ** 2, 0))


def compute(p):
    import numpy as np
    r = round(float(p["r"]), 6)
    k = np.linspace(-np.pi / 2, np.pi / 2, 201)        # on the diagonal kx = ky = k, with k = 0 in the mesh
    gamma = (np.cos(k) + np.cos(k)) / 2                # (cos kx + cos ky)/2 of the square lattice
    rs = 1 + 0.1 * np.linspace(0, 1, 201) ** 2         # more points close to 1, where the square root is steep
    fm, afm = ferromagnet(r, 1.0), float(antiferromagnet(r, 1.0))     # the gaps, at k = 0 where gamma = 1

    text = "*J*_z/*J*=%.3f. " % r
    if r == 1:
        text += ("The exchange is isotropic. A rotation of all the spins costs no energy, so both magnons have zero energy "
                 "at *k*=0.")
    else:
        text += ("The gap of the ferromagnet is %.3f |*J*|*Sz*, and the gap of the antiferromagnet is %.3f |*J*|*Sz*, which is "
                 "%.1f times as large." % (fm, afm, afm / fm))
    pi = np.pi
    return dict(
        panels=[
            dict(title="Magnons near *k*=0", xlabel="*k* on the diagonal *k*_x=*k*_y=*k*", ylabel="energy in units of |*J*|*Sz*",
                 xlim=[-pi / 2, pi / 2], ylim=[0, 1.2], xticks=[[-pi / 2, "-pi/2"], [0, "0"], [pi / 2, "pi/2"]],
                 series=[dict(x=k, y=ferromagnet(1, gamma), kind="dash", color=4, label="isotropic, *J*_z=*J*"),
                         dict(x=k, y=antiferromagnet(1, gamma), kind="dash", color=4),
                         dict(x=k, y=ferromagnet(r, gamma), kind="line", color=0, label="ferromagnet"),
                         dict(x=k, y=antiferromagnet(r, gamma), kind="line", color=1, label="antiferromagnet")]),
            dict(title="Gap of the magnons", xlabel="ratio *J*_z/*J*", ylabel="gap in units of |*J*|*Sz*",
                 xlim=[0.997, 1.103], ylim=[-0.025, 0.5], xticks=[[1, "1"], [1.05, "1.05"], [1.1, "1.1"]],
                 series=[dict(x=rs, y=ferromagnet(rs, 1.0), kind="line", color=0, label="ferromagnet"),
                         dict(x=rs, y=antiferromagnet(rs, 1.0), kind="line", color=1, label="antiferromagnet")],
                 marks=[dict(x=r, y=fm), dict(x=r, y=afm)]),
        ],
        text=text,
    )
