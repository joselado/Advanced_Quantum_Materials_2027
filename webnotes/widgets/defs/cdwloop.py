"""Session 1, Section 1.13. The self-consistent loop of the charge density wave of the infinite chain (1.6) at half filling, in
the Hartree mean field at zero temperature, with the hopping t = 1."""
META = dict(
    id="cdwloop", title="The loop of the charge density wave",
    params=[dict(name="V", label="repulsion *V* in units of *t*", min=0.0, max=4.0, step=0.25, value=1.0, fmt=2),
            dict(name="n", label="number of passes of the loop", min=0, max=20, step=1, value=2, fmt=0)],
    packages=["numpy"], pyqula=False, pack=True,
    map=dict(x="V", y="n", title="Charge imbalance *\u03b4n*", xlabel="repulsion *V*/*t*", ylabel="number of passes",
             vmin=0, vmax=1, cmap="seq", fine=3, key=[[0, "0"], [0.5, "0.5"], [1, "1"]]),
)


def one_pass(V, even, odd):
    """From the charges of the even and the odd sites to the new charges, which is one pass of the loop."""
    import numpy as np
    nk = 40000
    k = -np.pi / 2 + np.pi * (np.arange(nk) + 0.5) / nk               # momenta of the reduced zone
    e_even, e_odd = V * 2 * odd, V * 2 * even          # Hartree energy, each site feels its two neighbors
    d = (e_odd - e_even) / 2                           # H(k) = [[e_even, -2 cos k], [-2 cos k, e_odd]]
    weight = (1 + d / np.sqrt(d ** 2 + 4 * np.cos(k) ** 2)) / 2       # weight of the lower band on the even sites
    new = float(np.mean(weight))                       # the lower band is full and the upper band is empty
    return new, 1 - new


def loop(V, passes):
    """The charges of the even and the odd sites after 0, 1, 2, ... passes."""
    charges = [(0.6, 0.4)]                             # the guess
    for i in range(passes):
        charges.append(one_pass(V, *charges[-1]))
    return charges


def self_consistent(V):
    """The imbalance that solves the gap equation 1 = (V/pi) int dk / sqrt(d^2 + 4 cos^2 k), with d = V dn."""
    import numpy as np
    if V == 0:
        return 0.0
    lo, hi = -600.0, np.log(V)                         # bisection for log(d), since d is exponentially small at small V
    for i in range(100):
        mid = (lo + hi) / 2
        a, b = np.sqrt(4 + np.exp(2 * mid)), np.exp(mid)
        for j in range(30):                            # the integral is pi/a, with a the arithmetic-geometric mean
            a, b = (a + b) / 2, np.sqrt(a * b)
        lo, hi = (mid, hi) if V / a > 1 else (lo, mid)
    return float(np.exp(lo) / V)


def map_value(p):
    (even, odd) = loop(float(p["V"]), int(round(float(p["n"]))))[-1]
    return even - odd


def compute(p):
    import numpy as np
    V, n = round(float(p["V"]), 6) + 0.0, int(round(float(p["n"])))
    charges = np.array(loop(V, 21))
    dn = charges[:, 0] - charges[:, 1]                 # imbalance after each pass
    end = self_consistent(V)
    (even, odd) = charges[n]

    text = "*V*=%.2f *t*. " % V
    if n == 0:
        text += "This is the guess, with the charges 0.60 and 0.40 and *\u03b4n*=0.200. "
    else:
        text += "After %d pass%s the charges are %.2f and %.2f, and *\u03b4n*" % (n, "" if n == 1 else "es", even, odd)
        text += "=%.3f. " % dn[n] if dn[n] >= 0.001 or V == 0 else " is below 0.001. "
    if V == 0:
        text += ("Without the repulsion the next pass gives 1/2 on every site." if n == 0
                 else "Without the repulsion every site has the same charge, and the chain is a metal.")
    elif abs(dn[n] - end) < 0.01 * end:
        text += ("The loop has converged, since this is within 1 percent of the solution of the gap equation. The gap "
                 "of the solution is 2*V\u03b4n*=%.2f *t*." % (2 * V * end))
    elif end < 0.001:
        text += ("The imbalance becomes smaller at each pass, as if the chain were a metal. In mean field it does not go to zero, "
                 "and the loop ends at *\u03b4n*=%.1e." % end)
    elif abs(dn[n + 1] - dn[n]) < 0.002:
        text += ("The next pass changes *\u03b4n* by only %.4f, but the loop has not converged, since it ends at %.4f."
                 % (abs(dn[n + 1] - dn[n]), end))
    else:
        text += "The next pass gives %.3f, so these charges are not self-consistent. The loop ends at %.3f." % (dn[n + 1], end)

    sites = np.arange(8)
    c = np.where(sites % 2 == 0, even, odd)
    final = [(1 + end) / 2, (1 - end) / 2]             # the self-consistent charges
    return dict(
        panels=[
            dict(title="Charge on the sites", xlabel="site", ylabel="charge, electrons per site", xlim=[-0.5, 7.5], ylim=[0, 1.05],
                 xticks=[[i, str(i)] for i in range(8)],
                 series=[dict(x=np.repeat(sites, 3), y=np.ravel([0 * c, c, 0 * c], order="F"), kind="line", color=0),
                         dict(x=sites, y=c, kind="points", color=0, label="this pass"),
                         dict(x=[-0.5, 7.5], y=[final[0]] * 2, kind="dash", color=1, label="self-consistent"),
                         dict(x=[-0.5, 7.5], y=[final[1]] * 2, kind="dash", color=1)]),
            dict(title="Imbalance along the loop", xlabel="number of passes", ylabel="charge imbalance *\u03b4n*",
                 xlim=[-0.7, 20.7], ylim=[-0.04, 1.05],
                 series=[dict(x=np.arange(21), y=dn[:21], kind="both", color=0, label="loop"),
                         dict(x=[-0.7, 20.7], y=[end, end], kind="dash", color=1, label="gap equation")],
                 marks=[dict(x=n, y=dn[n])]),
        ],
        text=text,
    )
