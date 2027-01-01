"""Session 9, Section 9.10a. The eigenstates of the Aubry-Andre chain, on a ring of 233 sites."""
META = dict(
    id="aahstates", title="The states of the Aubry-André chain",
    params=[dict(name="V0", label="potential *V*_0 in units of *t*", min=0.0, max=4.0, step=0.25, value=2.5, fmt=2),
            dict(name="m", label="number of the state", min=1, max=233, step=8, value=113, fmt=0)],
    packages=["numpy"], pack=True,
    map=dict(x="V0", y="m", title="1/IPR of the states", xlabel="strength *V*_0/*t*",
             ylabel="number of the state", vmin=0, vmax=2.3674, cmap="seq", fine=2,
             key=[[0, "1 site"], [1, "10"], [2.3674, "233 sites"]]),      # the color is the logarithm
)


def states(V0):
    """Energies and eigenstates of the ring, and the number of sites where each state lives."""
    import numpy as np
    N = 233
    n = np.arange(N)
    h = np.diag(V0 * np.cos(2 * np.pi * 144 / 233 * n + 0.3))         # potential, with q = 144/233 and the phase 0.3
    h[n, (n + 1) % N] = h[(n + 1) % N, n] = -1.0       # hopping -t with t = 1, and the last bond closes the ring
    e, psi = np.linalg.eigh(h)
    for i in range(N - 1):                             # a pair k and -k with the same energy can be mixed in any way
        a, b = psi[0, i], psi[0, i + 1]
        if e[i + 1] - e[i] < 1e-9 and np.hypot(a, b) > 1e-9:          # we take the pair where the first one is zero on site 0
            psi[:, [i, i + 1]] = psi[:, [i, i + 1]] @ np.array([[b, a], [-a, b]]) / np.hypot(a, b)
    return e, psi, 1 / np.sum(psi**4, axis=0)          # the last one is 1/IPR, with the IPR of (9.12)


def map_value(p):
    import numpy as np
    return float(np.log10(states(float(p["V0"]))[2][int(round(p["m"])) - 1]))


def compute(p):
    import numpy as np
    V0, m = float(p["V0"]), int(round(p["m"]))
    e, psi, sites = states(V0)
    w = psi[:, m - 1]**2                               # density of the state
    n, N, P = np.arange(len(w)), len(w), sites[m - 1]
    low = -12.0
    series = [dict(x=n, y=np.maximum(np.log10(w + 1e-99), low - 1), kind="line", color=0, label="|*ψ*_n|^2")]

    text = "*V*_0=%.2f *t*, state %d of %d with the energy *E*=%.2f *t*. " % (V0, m, N, e[m - 1])
    text += "It lives on about 1/IPR=%s sites. " % ("%.0f" % P if P >= 10 else "%.1f" % P)
    if V0 == 0:
        text += "There is no potential, and the state is " + ("the same on all the sites." if m == 1 else "a standing wave, which gives 2/3 of the sites.")
    elif abs(V0 - 2) < 1e-6:
        text += "This is the self-dual point, where every state is critical."
    elif V0 < 2:
        text += "It is extended over the ring, and so are all the other states."
    else:
        xi = 1 / np.log(V0 / 2)                        # localization length, |psi| falls as exp(-|n-n0|/xi)
        n0 = int(np.argmax(w))
        d = N / 2 * np.array([0, 1, 0, 1, 0])          # distance to the center, which is at most N/2 on a ring
        series.append(dict(x=n0 + N / 2 * np.arange(-2, 3), y=np.log10(w[n0]) - 2 * d / xi / np.log(10), kind="dash", color=1,
                           label="decay with *ξ*"))
        text += "It is localized, and so are all the other states, with the same length *ξ*=1/ln(*V*_0/2*t*)=%.1f sites." % xi
    return dict(
        panels=[dict(title="Density of the state", xlabel="site *n*", ylabel="|*ψ*_n|^2",
                     xlim=[0, N - 1], ylim=[low, 0.3], yticks=[[-12, "10^{-12}"], [-8, "10^{-8}"], [-4, "10^{-4}"], [0, "1"]],
                     series=series)],
        text=text,
    )
