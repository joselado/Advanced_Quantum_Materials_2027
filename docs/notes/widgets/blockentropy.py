"""Session 7, Section 7.8a. The entropy of a block inside an infinite chain of free spinless fermions at half filling, against
the largest entropy of a matrix product state. The hopping is 1+delta on the strong bonds and 1-delta on the weak ones."""
META = dict(
    id="blockentropy", title="The entropy of a block and the limit of a matrix product state",
    params=[dict(name="d", label="dimerization *δ* of the hoppings 1+-*δ*", values=[0.0, 0.005, 0.007, 0.01, 0.015, 0.02, 0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3, 1.0],
                 value=0.01, fmt=3),
            dict(name="chi", label="bond dimension chi", values=[2, 3, 4, 8], value=3, fmt=0)],
    packages=["numpy"], pack=True,
)

CELLS = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512]      # cells of two sites in the block


def entropy(inside, between):
    """Entropy, in bits, of blocks of whole cells, with the hopping `inside` a cell and `between` two cells."""
    import numpy as np
    nk = 2**16
    k = 2 * np.pi * (np.arange(nk) + 0.5) / nk         # shifted k-mesh, without the point where the gap closes
    f = inside + between * np.exp(1j * k)
    r = np.arange(-CELLS[-1], CELLS[-1] + 1)           # distance between two cells
    g = (np.fft.ifft(f / np.abs(f))[r] * np.exp(1j * np.pi * r / nk)).real              # twice <A^+ B> between two sites
    S = []
    for n in CELLS:
        m = np.arange(n)
        s = np.linalg.svd(g[m[:, None] - m + CELLS[-1]], compute_uv=False)
        p = np.clip([(1 + s) / 2, (1 - s) / 2], 1e-15, 1)             # the occupations (1+s)/2 and (1-s)/2 of the block
        S.append(-2 * float(np.sum(p * np.log2(p))))
    return np.array(S) + 0.0


def compute(p):
    import numpy as np
    d, chi = float(p["d"]), int(round(p["chi"]))
    ell = 2 * np.array(CELLS)
    x = np.log2(ell)                                   # the axis of the plots is logarithmic
    strong, weak = entropy(1 - d, 1 + d), entropy(1 + d, 1 - d)       # blocks that cut two strong or two weak bonds
    limit = 2 * np.log2(chi)                           # log(chi) for each of the two ends, in bits

    rows = np.linspace(np.log10(0.003), 0, 31)         # the map, for the blocks that cut strong bonds
    X = np.linspace(1, 10, 37)
    Z = np.array([np.interp(X, x, entropy(1 - 10**y, 1 + 10**y)) for y in rows])
    over = [(np.interp(limit, z, X), y) for z, y in zip(Z, rows) if z[-1] > limit + 1e-6]       # where the limit is passed
    n = len(over)
    if 0 < n < len(rows) - 3:                          # the flat part of this line, up to the longest block
        over += [(u, np.interp(limit, Z[n - 1:n + 1, j][::-1], rows[n - 1:n + 1][::-1])) for j, u in enumerate(X) if u > over[-1][0]]

    text = "*δ*=%.3g and chi=%d. " % (d, chi)
    if d == 0:
        const = strong[-1] - x[-1] / 3                 # the constant of (7.12), in bits
        at = 2 ** (3 * (limit - const)) if strong[-1] < limit else 2 ** np.interp(limit, strong, x)
        text += "This chain has no gap and the entropy grows with the logarithm of the length. "
        text += "It passes the limit of this chi at about %s sites%s, so longer blocks need a larger chi." % (
            "%.0f" % at if at < 999 else "%.0e" % at, "" if strong[-1] > limit else ", by (7.12)")
    elif d == 1:
        text += "The chain is a product of pairs. A block that cuts two pairs has 2 bits and a block that cuts none has 0. "
        text += "This state is exact with chi=2" + (", and it reaches the limit." if chi == 2 else ", so this chi is more than enough.")
    else:
        text += "The entropy stops growing when the block is longer than about 1/*δ*=%.0f sites. " % (1 / d)
        if strong[-1] > limit:
            text += "The larger one stops at %.2f bits, above the limit of %.2f bits, so this chi is too small for the blocks that cut strong bonds, from about %.0f sites on." % (
                strong[-1], limit, 2 * np.ceil(2 ** np.interp(limit, strong, x) / 2))
            if weak[-1] > limit:
                text += " Longer blocks that cut weak bonds pass the limit too."
        else:
            text += "The larger one stops at %.2f bits, below the limit of %.2f bits, so the limit does not exclude this chi for any length." % (
                strong[-1], limit)

    tk = [[1, "2"], [3, "8"], [5, "32"], [7, "128"], [9, "512"]]
    lines = [dict(x=x, y=strong, kind="both", color=0, label="ends cut strong bonds" if d else "all bonds equal")]
    if d:
        lines.append(dict(x=x, y=weak, kind="both", color=2, label="ends cut weak bonds"))
    lines.append(dict(x=[1, 10], y=[limit, limit], kind="dash", color=1, label="limit 2 log chi"))
    over_map = []
    if over:
        over_map.append(dict(x=[o[0] for o in over], y=[o[1] for o in over], kind="line", color=1, label="limit 2 log chi"))
    if d:
        over_map.append(dict(x=[1, 10], y=[np.log10(d)] * 2, kind="dash", color=4, label="*δ* of the slider"))
    return dict(
        panels=[
            dict(title="Entropy of a block", xlabel="length of the block in sites", ylabel="entropy *S*/log 2",
                 xlim=[1, 10], ylim=[0, 6.5], xticks=tk, yticks=[[v, str(v)] for v in (0, 2, 4, 6)], series=lines,
                 marks=[dict(x=np.interp(limit, strong, x), y=limit)] if strong[-1] > limit + 1e-6 else []),
            dict(title="Entropy when the ends cut strong bonds", xlabel="length of the block in sites", ylabel="dimerization *δ*",
                 xlim=[1, 10], ylim=[rows[0], 0], xticks=tk, yticks=[[-2, "0.01"], [-1, "0.1"], [0, "1"]],
                 map=dict(z=Z, x=[1, 10], y=[rows[0], 0], vmin=1, vmax=3.5, cmap="seq", smooth=True),
                 key=dict(cmap="seq", vmin=1, vmax=3.5, ticks=[[1, "1 bit"], [2, "2"], [3, "3 bits"]]), series=over_map),
        ],
        text=text,
    )
