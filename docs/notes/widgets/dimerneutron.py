"""Session 8, Section 8.5. The dynamical structure factor and the gap of a ring of 20 spins one half with the couplings J inside the
dimers and J' between them, by exact diagonalization with the Lanczos method. The spins sit at the positions 0, 1, 2, ..."""
META = dict(
    id="dimerneutron", title="The dimerized chain seen with neutrons",
    params=[dict(name="J2", label="coupling between the dimers *J*' in units of *J*", min=0.0, max=1.0, step=0.05, value=0.3, fmt=2)],
    packages=["numpy", "scipy"], pack=True, live=False,               # about half a minute per point
)


def hamiltonian(N, up):
    """States of a ring of N spins with `up` of them up, and the two parts of H, for the bonds J and for the bonds J'."""
    import numpy as np
    import scipy.sparse as sp
    s = np.arange(2**N)
    s = s[sum((s >> i) & 1 for i in range(N)) == up]   # bit i of a state is 1 for an up spin on site i
    H = [0, 0]
    for i in range(N):
        j = (i + 1) % N                                # the bond 0-1 is J, the bond 1-2 is J', and so on
        flip = np.where(((s >> i) ^ (s >> j)) & 1)[0]  # the states where the two spins are opposite
        to = np.searchsorted(s, s[flip] ^ ((1 << i) | (1 << j)))
        zz = np.full(len(s), 0.25)
        zz[flip] = -0.25
        H[i % 2] = H[i % 2] + sp.diags(zz) + sp.csr_matrix((np.full(len(flip), 0.5), (to, flip)), shape=(len(s), len(s)))
    return s, H[0].tocsr(), H[1].tocsr()


def lowest(H, tol=0):
    import numpy as np
    from scipy.sparse.linalg import eigsh
    e, v = eigsh(H, k=1, which="SA", tol=tol, v0=np.random.default_rng(0).normal(size=H.shape[0]))
    return float(e[0]), v[:, 0]


def lanczos(H, v, steps=60):
    """Energies, and weights of the vector v on them."""
    import numpy as np
    w = np.linalg.norm(v)
    if w < 1e-6:
        return np.zeros(1), np.zeros(1)                # at q=0 the operator is the total spin, which is zero
    v, old, a, b = v / w, 0 * v, [], [0.0]
    for k in range(steps):
        x = H @ v - b[-1] * old
        a.append(np.vdot(v, x).real)
        x = x - a[-1] * v
        b.append(np.linalg.norm(x))
        if b[-1] < 1e-8:
            break
        old, v = v, x / b[-1]
    off = b[1:len(a)]
    e, c = np.linalg.eigh(np.diag(a) + np.diag(off, 1) + np.diag(off, -1))
    return e, w**2 * c[0]**2


def gaps(N, ratios):
    """Energy from the ground state, with S^z=0, to the lowest triplet, which is the lowest state with S^z=1."""
    import numpy as np
    (_, A0, B0), (_, A1, B1) = hamiltonian(N, N // 2), hamiltonian(N, N // 2 + 1)
    return np.array([lowest(A1 + x * B1, 1e-6)[0] - lowest(A0 + x * B0, 1e-6)[0] for x in ratios])


def compute(p, N=20):
    import numpy as np
    x = round(float(p["J2"]), 6) + 0.0
    s, A, B = hamiltonian(N, N // 2)
    H = A + x * B
    E0, psi = lowest(H)
    w, sigma = np.linspace(0, 3.4, 86), 0.06           # energies, and the width of the Gaussian for each level
    S = np.zeros((N + 1, len(w)))
    for m in range(N // 2 + 1):                        # the momenta of the ring, q = 2 pi m/N
        q = 2 * np.pi * m / N
        Sz = sum(np.exp(1j * q * i) * (((s >> i) & 1) - 0.5) for i in range(N)) / np.sqrt(N)
        e, weight = lanczos(H, Sz * psi)
        S[m] = S[N - m] = np.exp(-(w[:, None] - e + E0)**2 / 2 / sigma**2) @ weight / sigma / np.sqrt(2 * np.pi)
    ratios = np.linspace(0, 1, 21)
    gap, short = gaps(N, ratios), gaps(12, ratios)     # the same ring, and a shorter one
    g, g12 = float(np.interp(x, ratios, gap)), float(np.interp(x, ratios, short))
    share = 100 * np.sum(weight[np.abs(e - E0 - g) < 1e-4]) / np.sum(weight)          # part of the lowest triplet at q = pi

    pi, k = np.pi, np.linspace(0, 2 * np.pi, 101)
    lines = []
    text = "*J*'=%.2f *J*. " % x
    if x == 0:
        text += "The dimers are decoupled. A triplet costs the energy *J* and it stays on its dimer, so the level is flat. The signal goes as 1\u2212cos *q*. It is zero at *q*=0, and at *q*=pi it is %.1f/*J*, while the color is full from 1/*J* on." % S.max()
    elif x == 1:
        text += "The gap of this ring is %.2f *J* and comes from its finite length, since an infinite chain has no gap. " % g
        text += "Most of the signal is between the dashed lines, where two spinons share the momentum *q*."
        lines = [dict(x=k, y=pi / 2 * np.abs(np.sin(k)), kind="dash", color=1, label="two spinons, infinite chain"),
                 dict(x=k, y=pi * np.sin(k / 2), kind="dash", color=1)]
    else:
        text += "The triplet moves from dimer to dimer, and its lowest energy is %.2f *J* at *q*=pi. " % g
        text += ("There it has almost all the signal." if share > 99 else
                 "There it has %.0f percent of the signal, and the rest is at higher energies, with more than one triplet." % share)
        if g12 - g > 0.005:
            text += " The gap still falls and the percentage still changes when the ring is longer."
        if x < 0.31:
            lines = [dict(x=k, y=1 - x / 2 * np.cos(2 * k), kind="dash", color=1, label="first order in *J*'")]
    return dict(
        panels=[
            dict(title="Structure factor *S*(*q*,omega)", xlabel="momentum *q*", ylabel="energy hbar omega/*J*",
                 xlim=[0, 2 * pi], ylim=[0, 3.4], xticks=[[0, "0"], [pi, "pi"], [2 * pi, "2pi"]],
                 map=dict(z=np.minimum(S.T, 1), x=[0, 2 * pi], y=[0, 3.4], vmin=0, vmax=1, cmap="seq"),
                 key=dict(cmap="seq", vmin=0, vmax=1, ticks=[[0, "0"], [1, "1/*J* or more"]]), series=lines),
            dict(title="Gap to the lowest triplet", xlabel="coupling *J*'/*J*", ylabel="gap/*J*", xlim=[-0.03, 1.03], ylim=[0, 1.05],
                 xticks=[[0, "0"], [0.25, "0.25"], [0.5, "0.5"], [0.75, "0.75"], [1, "1"]],
                 series=[dict(x=ratios, y=gap, kind="line", color=0, label="%d spins" % N),
                         dict(x=ratios, y=short, kind="dash", color=2, label="12 spins")],
                 marks=[dict(x=x, y=g)]),
        ],
        text=text,
    )
