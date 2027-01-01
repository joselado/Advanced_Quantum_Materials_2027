"""Session 6, Section 6.15. The transverse spin response of the half-filled Hubbard chain on top of its mean-field
antiferromagnet, against the interaction, computed with pyqula."""
META = dict(
    id="spinresponse", title="Spin response of the Hubbard chain",
    params=[dict(name="U", label="interaction *U* in units of *t*", min=0.0, max=6.0, step=0.25, value=3.0, fmt=2)],
    packages=["numpy", "scipy", "matplotlib"], pyqula=True, pack=True, live=False,
)
nk = 301                                               # k-mesh, the same one in the loop and in the response


def mean_field(U):
    """Mean-field Hamiltonian, moment of a site, and lower edge of the electron-hole continuum at the momenta q."""
    import numpy as np
    from pyqula import geometry
    h = geometry.bichain().get_hamiltonian(tij=[-1.])  # two sites per cell, with spin, hopping -t with t = 1
    guess = h.copy()
    guess.add_antiferromagnetism(0.5)                  # the loop starts from an antiferromagnet along z
    hmf = h.get_mean_field_hamiltonian(U=U, filling=0.5, mf=guess, nk=nk, tol=1e-7, maxiter=5000)
    m = float(np.mean(np.abs(hmf.get_vev("mz", nk=nk))))              # n_up - n_dn
    k = np.linspace(-np.pi, np.pi, 2001)
    E = lambda k: np.sqrt(4 * np.cos(k) ** 2 + (U * m / 2) ** 2)      # the bands are -E and E
    return hmf, m, lambda q: float(np.min(E(k) + E(k + q)))           # an electron and a hole cost E(k) + E(k+q)


def magnon(hmf, q):
    """Energy of the magnon at the momentum q, the lowest spin flip of time-dependent Hartree-Fock."""
    import numpy as np
    return float(np.min(np.real(hmf.get_magnon_energies(q=[q / np.pi, 0., 0.], nk=nk))))


def compute(p):
    import numpy as np
    U, pi = round(float(p["U"]), 6), np.pi
    (hmf, m, edge) = mean_field(U)
    qs = np.linspace(0, pi, 121)                       # momentum of the chain
    energies = np.linspace(0, 6.2, 125)
    response = []
    for q in qs:
        (_, chi) = hmf.get_spinchi_ladder(q=[q / pi, 0., 0.], nk=nk, energies=energies, delta=0.05, imode="mesh")
        v = np.array([1, np.exp(1j * q)])              # the phases of the two sites of the cell
        response.append([(v.conj() @ c @ v).imag / 2 for c in chi])
    z = np.sqrt(np.clip(response, 0, 4)).T             # the root shows the weak and the strong parts, the first index is the energy

    half, low = pi / 2, edge(pi / 2)
    Us, magnons, edges = np.arange(1, 6.01, 0.25), [], [2.]           # the edge is 2t at U = 0
    for u in Us:                                       # the energies at q = pi/2 against U
        (hu, _, eu) = mean_field(u)
        magnons.append(magnon(hu, half))
        edges.append(eu(half))

    text = "*U*=%.2f *t*. " % U
    lines = [dict(x=qs, y=[edge(q) for q in qs], kind="line", color=3, label="edge of the continuum")]
    marks = [dict(x=U, y=low)]
    if U == 0:
        text += ("There is no moment and no magnon. The response is the continuum of electron-hole pairs, which at *q*=pi/2 "
                 "goes from %.2f *t* to %.2f *t*." % (low, 4 * np.sin(pi / 4)))
    elif m < 0.01:
        text += ("At half filling the mean field has a moment for every *U*>0, but here it is too small for the k-mesh. "
                 "The map shows the continuum, and the magnon is too close to its edge to be seen.")
    else:
        w = magnon(hmf, half)
        marks.append(dict(x=U, y=w))
        text += ("The moment is |*m*|=%.2f. At *q*=pi/2 the magnon has the energy %.2f *t*, and the continuum starts at %.2f *t*. "
                 % (m, w, low))
        if low - w < 0.15:
            text += "They are so close that the map hardly separates them."
        else:
            text += "The spin wave with *J*=4*t*^2/*U* has the energy %.2f *t* there" % (4 / U)
            text += "." if U >= 3 else ", which is too high, since *U* is not large enough."
    if U >= 3:                                         # here the spin wave is within 7 percent of the magnon
        lines.append(dict(x=qs, y=4 / U * np.sin(qs), kind="dash", color=1, label="spin wave, *J*=4*t*^2/*U*"))
    return dict(
        panels=[
            dict(title="Spin response", xlabel="momentum *q*", ylabel="energy in units of *t*",
                 xlim=[0, pi], ylim=[0, 6.2], xticks=[[0, "0"], [half, "pi/2"], [pi, "pi"]],
                 map=dict(z=z, x=[0, pi], y=[0, 6.2], vmin=0, vmax=2, cmap="seq", smooth=True),
                 key=dict(cmap="seq", vmin=0, vmax=2, ticks=[[0, "0"], [1, "1/*t*"], [2, "4/*t* or more"]]),
                 series=lines),
            dict(title="Energies at *q*=pi/2", xlabel="interaction *U*/*t*", ylabel="energy in units of *t*",
                 xlim=[0, 6.1], ylim=[0, 6.2],
                 series=[dict(x=np.append(0, Us), y=edges, kind="line", color=3, label="edge of the continuum"),
                         dict(x=Us, y=magnons, kind="line", color=0, label="magnon"),
                         dict(x=Us, y=4 / Us, kind="dash", color=1, label="spin wave, *J*=4*t*^2/*U*")],
                 marks=marks),
        ],
        text=text,
    )
