"""Precomputes the JSON of every widget: python3 webnotes/widgets/precompute.py [id ...]

Each webnotes/widgets/defs/ID.py has META (the parameters) and compute(p). This script runs compute on the grid of the
sliders with the Python of this machine and writes data/ID.json, which notes.js plots at once and when Pyodide is not
loaded. The file records the sha1 of ID.py, and build.py stops when a def is newer than its JSON.

With pack=True in META the long arrays are stored as base64 integers and each different array is stored once. With
map=dict(...) in META the number `value` of each result goes to one heat map over the two sliders. See README.md.
The points of the grid run on --jobs processes, 6 by default.
"""
import argparse
import base64
import contextlib
import hashlib
import importlib.util
import io
import itertools
import json
import multiprocessing
import os
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DEFS = os.path.join(HERE, 'defs')
DATA = os.path.join(HERE, 'data')


def sha(path):
    return hashlib.sha1(open(path, 'rb').read()).hexdigest()[:12]


def clean(o):
    """Same rounding and conversion as the Python glue of notes.js: lists, 5 significant digits."""
    import numpy as np
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items() if v is not None}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, np.ndarray):
        return clean(o.tolist())
    if isinstance(o, (float, np.floating)):
        x = float(f'{float(o):.5g}')
        return 0.0 if x == 0 else x
    if isinstance(o, np.integer):
        return int(o)
    return o


def load(wid):
    path = os.path.join(DEFS, wid + '.py')
    spec = importlib.util.spec_from_file_location('widget_' + wid, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, path


def values(par):
    if par.get('values'):                              # a slider over a list, such as 2, 4, 8, 16
        return list(par['values'])
    n = int(round((par['max'] - par['min']) / par['step'])) + 1
    return [par['min'] + i * par['step'] for i in range(n)]


class Packer:
    """Puts the long arrays of the results in one list, each different array once, and leaves {"$": i} in their place.
    An array is {"b": base64, "t": 8 or 16, "lo", "hi", "n": shape}, little-endian unsigned integers between lo and hi.
    The maps and the colors of the bands take 8 bits and the rest 16, which is finer than a pixel of the plot."""

    def __init__(self):
        self.pool, self.where = [], {}

    def add(self, a, bits):
        import numpy as np
        a = np.asarray(a, float)
        assert np.isfinite(a).all(), 'an array of a panel has a NaN or an infinity'
        lo, hi = float(a.min()), float(a.max())
        top = 2 ** bits - 1
        q = np.round((a - lo) / ((hi - lo) or 1.0) * top).astype('<u%d' % (bits // 8))
        e = dict(b=base64.b64encode(q.tobytes()).decode(), t=bits, lo=clean(lo), hi=clean(hi), n=list(a.shape))
        k = json.dumps(e)
        if k not in self.where:
            self.where[k] = len(self.pool)
            self.pool.append(e)
        return {'$': self.where[k]}

    def walk(self, o, name=''):
        import numpy as np
        if isinstance(o, dict):
            return {k: self.walk(v, k) for k, v in o.items() if v is not None}
        if name in ('x', 'y', 'c', 'z') and isinstance(o, (list, tuple, np.ndarray)) and np.size(o) >= 16:
            return self.add(o, 8 if name in 'cz' else 16)
        if isinstance(o, (list, tuple)):
            return [self.walk(v) for v in o]
        return clean(o)


def point(job):
    """One point of the grid. pyqula writes files in the folder where it runs, so each process has its own."""
    wid, p = job
    if not point.__dict__.get('ready'):
        os.chdir(tempfile.mkdtemp(prefix='aqm_widget_'))
        point.ready = True
    with contextlib.redirect_stdout(io.StringIO()):
        return load(wid)[0].compute(p)


def map_point(job):
    wid, p = job
    return float(load(wid)[0].map_value(p))


def finer(par, n):
    """The values of a slider with n steps in place of each one."""
    m = int(round((par['max'] - par['min']) / par['step'])) * n
    return [par['min'] + i * par['step'] / n for i in range(m + 1)]


def run(wid, jobs, some=0, force=False, at=()):
    """With some=n only n points of the grid, the start of the sliders among them, to look at a widget before the full
    run. The JSON is then marked as partial and build.py --out accepts it, while the build of docs/ does not."""
    mod, path = load(wid)
    meta = dict(mod.META)
    out = os.path.join(DATA, wid + '.json')
    if some and not force and os.path.exists(out) and 'partial' not in json.load(open(out))['meta']:
        raise SystemExit(f'{wid}: data/{wid}.json is a full run, and a preview would replace it. Use --force if this is fine.')
    pars = meta['params']
    t0 = time.time()
    index = list(itertools.product(*[range(len(values(p))) for p in pars]))
    full = len(index)
    if some and some < full:
        start = tuple(min(range(len(values(p))), key=lambda i: abs(values(p)[i] - p['value'])) for p in pars)
        order = sorted(range(full), key=lambda j: (j * 0.6180339887) % 1)           # spread over all the sliders
        near = {tuple(min(range(len(values(p))), key=lambda i: abs(values(p)[i] - v)) for p, v in zip(pars, pt)) for pt in at}
        index = sorted({index[j] for j in order[:some - 1]} | {start} | near)
        meta['partial'] = [len(index), full]
    todo = [(wid, {par['name']: values(par)[i] for par, i in zip(pars, idx)}) for idx in index]
    fine, axes, more = (meta.get('map') or {}).get('fine'), None, []
    if fine and some:                                  # the preview has the whole map, but only on the mesh of the sliders
        fine = 1
        meta['map'] = dict(meta['map'], fine=1)
    if fine:                                           # the map has its own mesh, from map_value(p) of the def
        by = {p['name']: p for p in pars}
        axes = [finer(by[meta['map'][a]], fine) for a in 'yx']
        more = [(wid, {meta['map']['y']: y, meta['map']['x']: x}) for y in axes[0] for x in axes[1]]
    with multiprocessing.Pool(min(jobs, len(todo))) as pool:
        found = pool.map(point, todo, chunksize=1)
        zs = pool.map(map_point, more, chunksize=8)
    extra = {}
    vals = [r.pop('value', None) for r in found]
    convert = clean
    if meta.get('pack'):
        packer = Packer()
        convert, extra['pool'] = packer.walk, packer.pool
    grid = {','.join(map(str, idx)): convert(r) for idx, r in zip(index, found)}
    if fine:
        nx = len(axes[1])
        extra['map'] = clean([zs[i:i + nx] for i in range(0, len(zs), nx)])
    elif meta.get('map'):                                # z[row of the y slider][column of the x slider]
        names = [p['name'] for p in pars]
        ix, iy = names.index(meta['map']['x']), names.index(meta['map']['y'])
        assert len(pars) == 2, 'the heat map over the sliders needs two sliders'
        assert not any(p.get('values') for p in pars), 'the heat map over the sliders needs sliders with min, max and step'
        z = [[None] * len(values(pars[ix])) for _ in values(pars[iy])]    # None only in a preview, drawn in grey
        for idx, v in zip(index, vals):
            assert v is not None, f'{wid}: compute gives no value for the map at {idx}'
            z[idx[iy]][idx[ix]] = float(v)
        extra['map'] = clean(z)
    meta['sha'] = sha(path)
    os.makedirs(DATA, exist_ok=True)
    text = json.dumps(dict(meta=meta, grid=grid, **extra), separators=(',', ':'), allow_nan=False)
    with open(out, 'w') as f:
        f.write(text)
    print(f'{wid}: {len(grid)} points, {len(text) / 1024:.0f} kB, {time.time() - t0:.1f} s', flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('ids', nargs='*', help='the widgets, all of them by default')
    ap.add_argument('--some', type=int, default=0, metavar='N', help='only N points of the grid, for a preview')
    ap.add_argument('--at', action='append', default=[], metavar='V1,V2', help='with --some, also this point, as in --at=-0.3,0.1')
    ap.add_argument('--force', action='store_true', help='a preview may replace the JSON of a full run')
    ap.add_argument('--jobs', type=int, default=6, help='processes at the same time (default 6)')
    a = ap.parse_args()
    for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMBA_NUM_THREADS'):
        os.environ.setdefault(v, '1')                  # one thread per process
    for wid in a.ids or sorted(f[:-3] for f in os.listdir(DEFS) if f.endswith('.py')):
        run(wid, a.jobs, a.some, a.force, [[float(v) for v in s.split(',')] for s in a.at])


if __name__ == '__main__':
    main()
