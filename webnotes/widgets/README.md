# Widgets

A widget is a small interactive calculation inside a page of the notes. The student moves one or two sliders, and the
plots and one or two sentences of text follow. Thirteen of them exist, each tied to one section. All of them work on a
phone with the stored data, with no Python.

## What the student sees

The page shows the introduction written in the Markdown, the sliders, the plots and a readout sentence. The curves
come from a JSON computed in advance on the grid of the slider, so that they appear at once, also without network
and in a page opened from a file.
The button "Run live in the browser" loads Pyodide (Python in WebAssembly) from the jsDelivr CDN, installs what the
widget needs and runs the same code for any value of the slider. The Python code is shown under "Show the Python
code". Pyodide is loaded only when the button is pressed, so a page with a widget costs only `notes.js` and one script with
the JSON, which is loaded when the widget is about to come into view.

## The block in the Markdown

```
::: {.widget name="chainband"}
Move the second-neighbor hopping $t_2$ of [(2.9)](#eq-2-9). For small $t_2$ the band keeps one minimum ...
:::
```

The text is the introduction, with the usual math and links. The blocks of the course are in `blocks/ID.md`, ready
to be pasted at the end of the section that is named in the table below.

| id | section | what it shows | packages |
|---|---|---|---|
| `island` | 1.10 | eigenstates of a finite chain against N, with PyQula | numpy, scipy, matplotlib, PyQula |
| `cdwloop` | 1.13 | the loop of the charge density wave pass by pass, and the map of the imbalance against V and the pass | numpy |
| `chainband` | 2.5 | band of the chain with second-neighbor hopping t2 | numpy |
| `fermisquare` | 2.9 | Fermi surface and density of states of the square lattice against the filling, heat map | PyQula, stored only |
| `kagomeflat` | 2.11b | bands of the kagome lattice and the map of its flat band, against t2 and the ratio of the two hoppings | numpy |
| `arpescut` | 2.12 | states of graphene at one energy, heat map, against the energy and the sublattice imbalance | PyQula, stored only |
| `berrysigma` | 3.5 | Berry curvature and Hall conductivity of the Haldane model against M and mu | PyQula, stored only |
| `sshwinding` | 3.9 | winding of d(k) and the levels of the open SSH chain | numpy |
| `haldaneribbon` | 3.10b | bands of a Haldane ribbon colored by the edge, and the map of the gap times C | PyQula, stored only |
| `helicalexchange` | 3.11b | one helical edge colored by S_z, and the map of its gap against Rashba coupling and exchange | PyQula, stored only |
| `hallbranches` | 4.5 | ribbon in a magnetic field, and the map of the number of edge branches against flux and mu | PyQula, stored only |
| `butterfly` | 4.11 | Hofstadter butterfly with the Hall conductivity of the gaps, and the density of states | numpy |
| `laughlinholes` | 4.17 | density and missing charge of p quasiholes of the Laughlin state, Monte Carlo | numpy, stored only |
| `halltochern` | 4.19 | ribbon between the quantum Hall state and the Chern insulator, and the gap along two paths | PyQula, stored only |
| `landaufan` | none now | lowest Landau bands of the lattice against the flux 1/q, replaced by `butterfly` | numpy |
| `dsmixnodes` | 5.13 | lowest energy over the zone for s-wave plus d-wave pairing, against the s-wave part and mu | numpy |
| `pwavemix` | 5.14 | ribbon with p-wave plus s-wave pairing, and the map of the gap times C | PyQula, stored only |
| `majoranalength` | 5.16 | density of states at the edge and in the middle of the open Kitaev chain, and the map of its lowest level against the length and mu | numpy |
| `kitaevbdg` | 5.17 | BdG levels and zero-mode weight of the open Kitaev chain against mu | numpy |
| `edgetsc` | 5.18 | BdG bands of the edge with pairing and exchange, and the map of the gap with the sign of the phase | numpy |
| `hubbardphases` | 6.5 | mean-field bands of the Hubbard chain, and the map of the moment against U and n | PyQula, stored only |
| `stoner` | 6.6 | gap equation and magnetization against U | numpy |
| `magnongap` | 6.15 | magnon gap of the two magnets against an easy-axis exchange | numpy |
| `spinresponse` | 6.15 | spin response of the mean-field Hubbard chain against U, heat map in momentum and energy | PyQula, stored only |
| `dimerentropy` | 7.6 | entanglement entropy of 12 dimerized spins against J2 | numpy, scipy |
| `blockentropy` | 7.8a | entropy of a block against its length, with the limit of the bond dimension | numpy |
| `quenchentropy` | 7.8b | entropy after a quench against the time and the cut, with the limit of the bond dimension | numpy |
| `dimerneutron` | 8.5 | dynamical structure factor of the dimerized Heisenberg ring of 20 spins | numpy, scipy, stored only |
| `spinonflux` | 8.9 | spinon bands with a staggered flux and one stronger bond, and the map of the gap | numpy |
| `kondospectral` | 8.13 | spectral weight of the conduction electrons, and the map of the indirect gap against gamma_K and chi | numpy |
| `kondobands` | none now | hybridized bands and gap against gamma_K, replaced by `kondospectral` | numpy |
| `lindhardq` | 9.4b | Lindhard function over the plane of q against mu and T | numpy |
| `impurityldos` | 9.6a | contour and change of the LDOS around an impurity of the square lattice against the energy | PyQula, stored only |
| `friedel` | 9.6b | density around an impurity against the filling | numpy |
| `ysrstates` | 9.7 | density of states at a magnetic impurity, and the map of E_b against exchange and potential | PyQula, stored only |
| `vacancybound` | 9.8 | LDOS next to an impurity in the Haldane model, and the map of its bound state against M and 1/W | numpy |
| `aahstates` | 9.10a | one state of the Aubry-Andre chain, and the map of 1/IPR of the states against V0 | numpy |
| `netfit` | 10.2 | one-hidden-layer network fitting sin(3 pi x) against H | numpy |
| `isingsnap` | 10.6a | snapshots and absolute magnetization of the Ising model against the temperature and the size, Monte Carlo | numpy, scipy, stored only |

## Files

- `defs/ID.py`, the widget. It has `META`, a dictionary with the title, the sliders and the packages, and
  `compute(p)`, which takes the slider values as a dictionary and returns the plots. The same file runs on the machine
  and in Pyodide, so every import is inside `compute`.
- `data/ID.json`, written by `python3 webnotes/widgets/precompute.py [ID ...]`. It holds `META` with the hash of
  `defs/ID.py`, and the result of `compute` for every value on the grid of the sliders. `build.py` stops with an error
  when the hash does not match, so a changed def needs a new precompute.
- `blocks/ID.md`, the Markdown block of the widget.
- `notes.js`, the sliders, the plots and the Pyodide loader. `notes.css`, the look.

For every widget a page uses, `build.py` writes two files in `docs/notes/widgets/`. `ID.py` is the code, for the
reader. `ID.js` holds the JSON and the code as one script that puts them in `window.__aqmWidgets[ID]`. `notes.js`
loads it with a script tag and not with `fetch()`, since a page opened from a file is not allowed to fetch its
neighbors, and the notes can be downloaded as a zip.

## META and the result of compute

```python
META = dict(id="chainband", title="...",
            params=[dict(name="t2", label="second-neighbor hopping *t*_2", min=0.0, max=1.0, step=0.05, value=0.3, fmt=2)],
            packages=["numpy"],      # Pyodide packages, any of numpy, scipy, matplotlib
            pyqula=False)            # True installs PyQula from PyPI, pinned in notes.js
```

`compute` returns `dict(panels=[...], text="...")` with one or two panels. A panel has `title`, `xlabel`, `ylabel`,
optional `xlim`, `ylim`, `xticks` (a list of `[value, label]`), `equal` for the same scale on both axes, `series` and
`marks`. A series is `dict(x=..., y=..., kind=..., color=0 to 4, label=...)` with `kind` one of `line`, `dash`, `points`,
`both`. A mark is `dict(x=..., y=...)`, drawn as a ring. Arrays can be numpy arrays, `precompute.py` and the Pyodide
glue convert them and keep five significant digits.

Four more things are for heat maps and for larger data.

- `c` in a series is one number per point, and the line takes its color from it, as for the position of a state.
- `map=dict(z=..., x=[first, last], y=[first, last], vmin=..., vmax=..., cmap=...)` in a panel is a heat map under the
  series. The first index of `z` is y. `cmap` is `seq` for a positive quantity, `div` for a signed one (red is negative), `divr` for the
  opposite colors and `edge` for lines.
  `smooth=True` interpolates between the points, and `square=True` in the panel makes the two axes equally long.
- `key=dict(cmap=..., vmin=..., vmax=..., ticks=[[value, name], ...])` in a panel draws the color scale.
- `map=dict(x=..., y=..., title=..., xlabel=..., ylabel=..., vmin=..., vmax=..., cmap=..., key=[...])` in `META` is a heat map over
  the two sliders, with a ring at the present values. A tap on it moves the sliders. Its numbers are the `value` that
  `compute` returns, or with `fine=n` those of `map_value(p)` of the def, on a mesh n times finer than the sliders.

A slider can move over a list, with `values=[2, 4, 8, 16]` in place of `min`, `max` and `step`, and `value` one of them.
Such a slider cannot be an axis of the map over the sliders.

`pack=True` in `META` stores each different array once, as integers of 8 or 16 bits in base64. `live=False` hides the button
of the live run. The widgets with PyQula that are not `island` have it, since PyQula 0.0.98 stops in Pyodide with "high is
out of bounds for int32", and since a mean-field loop is slow there.

The titles, the axis names, the legends, the slider names and the readout are written with a small markup, which
`notes.js` draws in the page and in the SVG. The rules are in the functions `pretty` and `pieces`.

- `*t*` is italic, `*E*_F` and `*t*_{12}` have a subscript, `*k*^2` and `10^{-3}` have a superscript.
- `phi`, `psi`, `mu`, `pi`, `omega`, `gamma`, `alpha`, `theta`, `lambda`, `xi`, `chi`, `Delta`, `Gamma`, `hbar` and `+-` become the letters and the symbols.
- A number such as `1.2e-05` is written as 1.2 x 10 to the power -5, and a hyphen before a number is a minus sign.
- A single letter before `=` is italic without the stars.

An axis name says the quantity and its unit, for example `energy in units of *t*`. `notes.js` draws the plot at the
width that it has on the screen and draws it again when the width changes, so the text is 13 px also on a phone. Two
plots stand next to each other only when the box is at least 608 px wide.

A change of a label changes the hash of the def, so it needs a new precompute. Compare the new JSON with the committed
one after that, since only the strings should differ.

The grid has one JSON entry per value of the sliders, so a widget with two sliders needs the product of their values.
Keep the grid small, the JSON of a widget is between 10 and 180 kB.

## How the live part works

`notes.js` loads `pyodide.js` from `https://cdn.jsdelivr.net/pyodide/v0.27.7/full/` (the version is pinned), loads
numpy and the packages of `META`, and for a widget with `pyqula=True` it also does the following.

- It puts two stand-in modules in place of `numba` and `jax`, which PyQula imports and Pyodide does not have. They only
  make `jit` do nothing, which is enough for the band structures and the finite systems of the widgets.
- It installs `dill`, `threadpoolctl`, `multiprocess` and `pyqula==0.0.98` with `micropip`, without the dependencies.

Then it runs the code of `widgets/ID.js` once and calls `compute` at each move of the slider. If anything fails,
the status line says so and the precomputed curves stay. Offline, the widget works from the precomputed curves alone,
and the status line says that the live run needs a connection.

## A new widget

1. Write `defs/ID.py` and test `compute` for a few values on the machine.
2. Run `python3 webnotes/widgets/precompute.py ID`. A calculation with PyQula runs on Triton, with a batch script that stays local, one array
   task per widget. Copy `precompute.py`, `defs/` and this script there, submit, and copy `data/ID.json` back.
3. Write `blocks/ID.md` and paste it at the end of the section. It has a short title, `title="Hofstadter butterfly"`. After the first paragraph comes the Hamiltonian that the widget computes, as a `$$...$$` paragraph of its own with at most three short lines and the symbols of the sliders. It stays above the sliders, and a longer one goes to the fold. The first paragraph has one or two sentences, at most 40 words,
   that say what the plot shows and what to look for. It is the only text above the sliders. Everything else, such as
   the model, the parameters, the broadening and the exercise of the notebook, goes to a second paragraph, which
   `notes.js` puts in the fold "More about this plot" below the plots. The build stops on a longer text. This is a
   rule of the lecturer of 2027-01-01, so that one can look at the plots, move the sliders, read a couple of
   sentences and understand what it is.
4. Build privately, `python3 webnotes/build.py --out DIR`, and look at the widget in a browser, with the button too.
   For a first look `precompute.py --some 6 ID` computes six points, and a build of `docs/` refuses such a file.
   In a preview the points of a map that are not computed are grey.
   `python3 webnotes/widgets/shoot.py PAGE.html ID OUT --width 390 --dark --set 0.3,0.1` moves the sliders in headless Chrome,
   writes a picture of the widget for each `--set`, and prints the readout and the JavaScript errors.

Physics to check against the section. The numbers in the readout come from the same arrays as the plots, never typed.
