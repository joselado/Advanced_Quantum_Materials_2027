"""Session 10, Section 10.6a. Snapshots of the Ising model (10.9) on L x L sites from Monte Carlo with cluster updates, and
their magnetization next to the exact result of the infinite lattice."""
META = dict(
    id="isingsnap", title="Snapshots of the Ising model",
    params=[dict(name="T", label="temperature *k*_B*T* in units of *J*", value=2.27, fmt=2,
                 values=[1.0, 1.5, 1.8, 2.0, 2.1, 2.2, 2.25, 2.27, 2.3, 2.35, 2.4, 2.5, 2.7, 3.0, 3.5]),
            dict(name="L", label="sites *L* along each side", values=[16, 32, 64, 128], value=64, fmt=0)],
    packages=["numpy", "scipy"], pyqula=False, pack=True,
    live=False,                                        # 2000 updates take up to ten seconds
)


def sample(L, T, updates, seed):
    """Spins after each update of Swendsen and Wang, which flips whole clusters, for J = 1 and periodic boundaries."""
    import numpy as np
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    rng = np.random.default_rng(seed)
    site = np.arange(L * L).reshape(L, L)
    i = np.concatenate([site.ravel(), site.ravel()])   # the 2 L^2 bonds join the sites i and j
    j = np.concatenate([np.roll(site, -1, axis=0).ravel(), np.roll(site, -1, axis=1).ravel()])
    s = np.ones(L * L, dtype=int)
    for n in range(updates):
        join = (s[i] == s[j]) & (rng.random(2 * L * L) < 1 - np.exp(-2 / T))    # parallel neighbors join with this probability
        (nc, label) = connected_components(coo_matrix((np.ones(join.sum()), (i[join], j[join])), shape=(L * L, L * L)))
        s = rng.choice([-1, 1], size=nc)[label]        # each cluster takes a new random sign
        yield s.reshape(L, L)


def exact(T):
    """|m| of the infinite lattice."""
    import numpy as np
    return max(0., 1 - np.sinh(2 / T) ** -4) ** 0.125


def compute(p):
    import numpy as np
    T, L = float(p["T"]), int(p["L"])
    Tc = 2 / np.log(1 + np.sqrt(2))
    snaps = [s.copy() for s in sample(L, T, 2000, [L, round(1000 * T)])][200:]    # without the first 200 updates
    m = np.array([s.mean() for s in snaps])            # magnetization per site of each snapshot
    spins, some = snaps[-1], np.abs(m[:-1:45])         # the last snapshot, and |m| of 40 others

    text = "*k*_B*T*=%.2f *J* and *L*=%d. This snapshot has *m*=%.2f. " % (T, L, round(m[-1], 2) + 0.0)
    (mean, spread) = np.abs(m).mean(), np.abs(m).std()
    text += "Over all the snapshots |*m*| has the mean %.2f and a standard deviation " % mean
    text += "of %.2f. " % spread if spread >= 0.005 else "below 0.01. "
    if abs(T - Tc) < 0.01:
        text += ("This is the transition, with clusters of all sizes up to the size of the lattice, and |*m*| is very different from "
                 "one snapshot to the next.")
    elif T < Tc:
        text += "The temperature is below *T*_c, and the infinite lattice has |*m*|=%.2f." % exact(T)
    else:
        text += "The temperature is above *T*_c, where the infinite lattice has *m*=0, so |*m*| comes from the finite size."
    t = np.sort(np.concatenate([np.linspace(0.8, 3.7, 146), Tc - np.array([0., 1e-6, 1e-4, 1e-3, 5e-3])]))
    return dict(
        panels=[
            dict(title="Snapshot, blue up and red down", xlabel="site along *x*", ylabel="site along *y*", square=True,
                 xlim=[0.5, L + 0.5], ylim=[0.5, L + 0.5],
                 xticks=[[1, "1"], [L // 2, str(L // 2)], [L, str(L)]], yticks=[[1, "1"], [L // 2, str(L // 2)], [L, str(L)]],
                 map=dict(z=spins, x=[1, L], y=[1, L], vmin=-1, vmax=1, cmap="div")),
            dict(title="Magnetization |*m*| of the snapshots", xlabel="temperature *k*_B*T*/*J*", ylabel="|*m*| per site",
                 xlim=[0.8, 3.7], ylim=[0, 1.05], yticks=[[0, "0"], [0.5, "0.5"], [1, "1"]],
                 series=[dict(x=t, y=np.array([exact(a) for a in t]), kind="line", color=4, label="exact, infinite lattice"),
                         dict(x=np.full(len(some), T), y=some, kind="points", color=0, label="40 other snapshots")],
                 marks=[dict(x=T, y=abs(m[-1]))]),
        ],
        text=text,
    )
