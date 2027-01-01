"""Session 7, Section 7.8b. The entropy of a chain of 12 spins after a quench, by exact time evolution. The chain starts with all
the spins up along z and evolves with H = -J sum sigma^z sigma^z - h sum sigma^x, with J = 1 and the time in units of hbar/J."""
META = dict(
    id="quenchentropy", title="The entropy after a quench",
    params=[dict(name="h", label="transverse field *h* after the quench, in units of *J*", min=0.0, max=2.0, step=0.1, value=1.0, fmt=1),
            dict(name="chi", label="bond dimension chi", values=[2, 4, 8, 16], value=4, fmt=0)],
    packages=["numpy"], pack=True,
)


def evolve(h, L=12, T=6.0, nt=61, steps=5):
    """Entropy, in bits, for each cut of the chain (rows) and each time (columns)."""
    import numpy as np
    ts = np.linspace(0, T, nt)
    dt = (ts[1] - ts[0]) / steps
    sz = 1 - 2 * ((np.arange(2**L)[:, None] >> np.arange(L)[::-1]) & 1)               # sigma^z of each site in each state
    zz = np.sum(sz[:, :-1] * sz[:, 1:], axis=1)
    w = 1 / (2 - 2 ** (1 / 3))                         # a step of fourth order, made of three steps of second order
    psi = np.zeros(2**L, complex)
    psi[0] = 1                                         # all the spins up
    S = np.zeros((L - 1, nt))
    for i in range(nt):
        for cut in range(1, L):
            p = np.linalg.svd(psi.reshape(2**cut, -1), compute_uv=False)**2           # the Schmidt weights
            p = p[p > 1e-14]
            S[cut - 1, i] = abs(np.sum(p * np.log2(p)))
        for a in [w, 1 - 2 * w, w] * steps:
            half, c, s = np.exp(0.5j * a * dt * zz), np.cos(a * dt * h), 1j * np.sin(a * dt * h)
            psi = half * psi
            for site in range(L):                      # exp(i a dt h sigma^x) on each site
                m = psi.reshape(2**site, 2, -1)
                psi = (c * m + s * m[:, ::-1]).ravel()
            psi = half * psi
    return ts, S


def compute(p):
    import numpy as np
    h, chi = round(float(p["h"]), 6) + 0.0, int(round(p["chi"]))
    ts, S = evolve(h)
    L, T, half = len(S) + 1, ts[-1], S[len(S) // 2]    # the entropy of half of the chain
    limit = np.log2(chi)                               # log(chi) in bits
    passed = []                                        # the first time above the limit, for each cut
    for cut in range(1, L):
        i = int(np.argmax(S[cut - 1] > limit))
        if i > 0:
            passed.append((float(np.interp(limit, S[cut - 1, i - 1:i + 1], ts[i - 1:i + 1])), cut))
    at = [t for t, cut in passed if cut == L // 2]
    v = 2 * min(1.0, h)                                # largest velocity of the excitations, in sites per hbar/J
    front = L / 2 / v if h > 0 else np.inf             # time from an end of the chain to the middle
    top = ts[np.argmax(half)]                          # time of the largest entropy

    text = "*h*=%.1f *J* and chi=%d. " % (h, chi)
    if h == 0:
        text += "The state with all the spins up is an eigenstate of this Hamiltonian, so the entropy stays zero."
    elif at:
        text += "The entropy of half of the chain passes the limit log chi at *t*=%.1f hbar/*J*. At this time the state does not fit any more in an MPS with this chi. " % at[0]
        text += ("The growth stops at *t*=%.1f hbar/*J*, since the chain is finite." % top if top < T - 0.25
                 else "The middle of the chain feels the ends from about *t*=%.1f hbar/*J* on." % front)
    elif top < T - 0.25:
        text += "The entropy of half of the chain stops growing at *t*=%.1f hbar/*J*, since the chain is finite. " % top
        text += "It stays below the limit log chi here, but a longer chain passes this limit later."
    else:
        text += "The entropy of half of the chain is %.2g bits at *t*=6 hbar/*J*, below the limit log chi. In a longer chain it keeps growing and passes the limit later." % half[-1]

    lines = []
    if h > 0:
        t = np.array([0, min(front, T)])
        lines = [dict(x=t, y=v * t, kind="dash", color=4, label="signal from the ends"), dict(x=t, y=L - v * t, kind="dash", color=4)]
    if passed:
        lines.append(dict(x=[t for t, cut in passed], y=[cut for t, cut in passed], kind="both", color=1, label="limit passed"))
    return dict(
        panels=[
            dict(title="Entropy of half of the chain", xlabel="time *t* in units of hbar/*J*", ylabel="entropy *S*/log 2",
                 xlim=[0, T], ylim=[0, 4.3], yticks=[[v, str(v)] for v in range(5)],
                 series=[dict(x=ts, y=half, kind="line", color=0, label="12 spins"),
                         dict(x=[0, T], y=[limit, limit], kind="dash", color=1, label="limit log chi")],
                 marks=[dict(x=t, y=limit) for t in at]),
            dict(title="Entropy for each cut", xlabel="time *t* in units of hbar/*J*", ylabel="spins on the left of the cut",
                 xlim=[0, T], ylim=[0.5, L - 0.5], yticks=[[v, str(v)] for v in (1, 3, 6, 9, 11)],
                 map=dict(z=S, x=[0, T], y=[1, L - 1], vmin=0, vmax=3.6, cmap="seq"),
                 key=dict(cmap="seq", vmin=0, vmax=3.6, ticks=[[0, "0"], [1, "1"], [2, "2"], [3, "3 bits"]]), series=lines),
        ],
        text=text,
    )
