"""Renders the web Markdown master in webnotes/pages/ to docs/notes/ and runs the checks.

    python3 webnotes/build.py [--session N] [--out DIR] [--serve] [--check-only] [--math] [--freeze]
    python3 webnotes/build.py --verify [--session N]       # only the check scripts of webnotes/checks/, no build

Two passes. The first reads every page of every converted session and writes labels.json, the map from
each anchor (section, numbered equation, figure) to the page that holds it. The second renders each page
with pandoc and filters/web.lua, which resolves the links with that map, also across sessions. The build is
idempotent, a file is written only when its content changes.

With --out DIR the pages, labels.json, the figures and notes.js are written in DIR instead of docs/notes/ and
webnotes/labels.json, and the checks run on DIR. Several people can build in parallel, each in a DIR of their own.
"""
import argparse
import hashlib
import glob
import html
import json
import os
import re
import shutil
import subprocess
import sys

import template as T
import check

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOCS = os.path.join(ROOT, 'docs')
NOTES = os.path.join(DOCS, 'notes')
FIGPDF = os.path.join(ROOT, 'lecture_notes', 'src', 'figures', 'pdf')
OVERLAYS = os.path.join(ROOT, 'lecture_notes', 'src', 'figures', 'overlays')
NOTEBOOKS = os.path.join(ROOT, 'jupyter-notebooks')
WEBFIG = os.path.join(HERE, 'figures')
LABELS = os.path.join(HERE, 'labels.json')
SITE = 'https://joselado.github.io/Advanced_Quantum_Materials_2027/notes/'
PRIVATE = False           # set by --out


def write(path, text):
    """Writes only when the content changes, so that a second build leaves git status as it was."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        with open(path) as f:
            if f.read() == text:
                return False
    with open(path, 'w') as f:
        f.write(text)
    return True


def pandoc_ok():
    out = subprocess.run(['pandoc', '--version'], capture_output=True, text=True).stdout
    m = re.search(r'pandoc (\d+)\.', out)
    if not m or int(m.group(1)) < 3:
        sys.exit('pandoc 3 or newer is needed')


def manifests():
    out = {}
    for p in sorted(glob.glob(os.path.join(HERE, 'manifest', 'session*.json'))):
        m = json.load(open(p))
        out[m['session']] = m
    return out


def page_url(n, p):
    """notes-relative URL of a page of the manifest."""
    if p['file'] == 'index.md':
        return f'session{n}/index.html'
    return f'session{n}/{p["file"][:-3]}.html'


def md_path(n, p):
    return os.path.join(HERE, 'pages', f'session{n:02d}', p['file'])


def walk(x, f):
    if isinstance(x, dict):
        f(x)
        for v in x.values():
            walk(v, f)
    elif isinstance(x, list):
        for v in x:
            walk(v, f)


def attrs(a):
    """[id, classes, [[k, v], ...]] of the pandoc JSON as (id, classes, dict)."""
    return a[0], a[1], dict(a[2])


def find_image(blocks):
    found = []

    def v(d):
        if d.get('t') == 'Image':
            found.append(d)
    walk(blocks, v)
    return found[0] if found else None


def notebook_cells(nb):
    """Plain text of the markdown cells of a notebook, for the check of the cell heading of a try-it box."""
    try:
        d = json.load(open(os.path.join(NOTEBOOKS, nb)))
    except (OSError, ValueError):
        return None
    return '\n'.join(''.join(c['source']) for c in d.get('cells', []) if c['cell_type'] == 'markdown').lower()


CACHE = os.path.join(HERE, '.cache', 'ast')


def page_ast(path):
    """The pandoc AST of one Markdown page, as the first pass needs it. It is kept in webnotes/.cache/ast/ under a
    name made of the path, the size and the date of the file, so an unchanged page does not go through pandoc
    again. The cache is local and git ignores it, and it can be deleted at any time."""
    st = os.stat(path)
    key = hashlib.sha1(f'{os.path.abspath(path)}|{st.st_size}|{st.st_mtime_ns}'.encode()).hexdigest()[:20]
    cached = os.path.join(CACHE, key + '.json')
    if os.path.exists(cached):
        try:
            return json.load(open(cached))
        except ValueError:
            pass
    r = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'json', path], capture_output=True, text=True, check=True)
    os.makedirs(CACHE, exist_ok=True)
    tmp = f'{cached}.{os.getpid()}.tmp'
    with open(tmp, 'w') as f:
        f.write(r.stdout)
    os.replace(tmp, cached)
    return json.loads(r.stdout)


def collect_labels(mans):
    """First pass. Sections, figures and numbered equations of every page, as anchor -> page.

    It also numbers the web schematics ("Schematic 2.1", one counter per session), finds the figures that are
    shown again (a figure of the PDF notes without an id, whose id is that of its first display), and checks
    the manifest (ids of the pages, of the sections of a merged page) and the notebooks of the try-it boxes.
    Returns a dict with anchors, numbers, figsrc, webfigs (the files figures/web/...), pdffigs (names) and
    panels ((name, panel) pairs)."""
    anchors, tags = {}, {}
    equations = {}          # anchor of a numbered equation -> its TeX, to show it again in a quiz or a recall box
    numbers, figsrc, recycled = {}, {}, []
    webfigs, pdffigs, panels = set(), set(), set()
    scripts = {}            # (session, NAME.py) of a downloadable pyqula script -> the figures that use it
    nsch = {}
    cells = {}
    for n, m in mans.items():
        for p in m['pages']:
            url = page_url(n, p)
            ast = page_ast(md_path(n, p))

            inquiz = set()      # the figures inside a quiz: no number, no id

            def visit(d):
                t = d.get('t')
                if t == 'Div' and 'quiz' in d['c'][0][1]:
                    def mark(x):
                        if x.get('t') == 'Figure':
                            inquiz.add(id(x))
                    walk(d['c'][1], mark)
                if t in ('Header', 'Figure'):
                    ident = d['c'][1][0] if t == 'Header' else d['c'][0][0]
                    if ident:
                        if t == 'Figure' and ident in anchors:
                            check.ERRORS.append(f'{url}: the figure id {ident} is already used')
                        anchors[ident] = url
                if t == 'Figure':
                    _, _, kv = attrs(d['c'][0])
                    img = find_image(d['c'][2])
                    if img is None:
                        return
                    src = img['c'][2][0]
                    iid, icls, ikv = attrs(img['c'][0])
                    ident = d['c'][0][0]
                    sname = ikv.get('script') or kv.get('script')
                    if sname:
                        scripts.setdefault((n, sname), []).append((url, src))
                    mm = re.match(r'figures/web/(session\d+/[A-Za-z0-9_]+)\.svg$', src)
                    if mm and id(d) in inquiz:
                        webfigs.add(src)      # a schematic in a quiz has no number and needs no id
                        return
                    if mm:
                        webfigs.add(src)
                        if not re.match(r'sch:s\d+:[A-Za-z0-9_]+$', ident):
                            check.ERRORS.append(f'{url}: the schematic {src} needs an id such as {{#sch:s{n:02d}:name}}')
                        else:
                            if int(ident.split(':')[1][1:]) != n:
                                check.ERRORS.append(f'{url}: the id {ident} is not of session {n}')
                            nsch[n] = nsch.get(n, 0) + 1
                            numbers[ident] = f'{n}.{nsch[n]}'
                        return
                    mm = re.match(r'figures/([A-Za-z0-9_]+)\.svg$', src)
                    if not mm:
                        return
                    name = mm.group(1)
                    pdffigs.add(name)
                    if id(d) in inquiz and ident:
                        check.ERRORS.append(f'{url}: the figure {ident} is inside a quiz, where a figure is only shown again (no id)')
                        return
                    if ident:
                        figsrc[name] = ident
                        numbers.setdefault('~' + ident, ikv.get('number') or kv.get('number') or '')
                    else:
                        recycled.append((name, ikv.get('panel'), url))
                        if ikv.get('panel'):
                            panels.add((name, ikv['panel']))
                elif t == 'Div':
                    i, cl, kv = attrs(d['c'][0])
                    if 'tryit' in cl:
                        nb = kv.get('notebook', '')
                        if not nb or not os.path.exists(os.path.join(NOTEBOOKS, nb)):
                            check.ERRORS.append(f'{url}: try-it box with a missing notebook, "{nb}" is not in jupyter-notebooks/')
                        elif kv.get('cell'):
                            if nb not in cells:
                                cells[nb] = notebook_cells(nb)
                            if cells[nb] is None or kv['cell'].lower() not in cells[nb]:
                                check.ERRORS.append(f'{url}: the cell "{kv["cell"]}" is not a heading of {nb}')
                elif t == 'Math' and d['c'][0]['t'] == 'DisplayMath':
                    for tag in re.findall(r'\\tag\{([^}]*)\}', d['c'][1]):
                        a = 'eq-' + tag.replace('.', '-')
                        if tags.get(a, 0):
                            print(f'error: the equation number {tag} is used twice (page {url})')
                            check.ERRORS.append(f'equation number {tag} used twice')
                        anchors[a] = url
                        tags[a] = tags.get(a, 0) + 1
                        equations[a] = d['c'][1].strip()
                elif t == 'Image':
                    # a schematic used as the option of a quiz is an inline image and not a Figure
                    if re.match(r'figures/web/session\d+/[A-Za-z0-9_]+\.svg$', d['c'][2][0]):
                        webfigs.add(d['c'][2][0])
            walk(ast, visit)
    # the manifest: a page holds its own id and the ids of its other sections
    for n, m in mans.items():
        for p in m['pages'][1:]:
            url = page_url(n, p)
            for s in [p] + p.get('also', []):
                if anchors.get(s['id']) != url:
                    check.ERRORS.append(f'{url}: the manifest lists the section {s["id"]}, which is not a heading of the page')
    # the figures shown again need their first display
    need, nums = {}, {}
    for name, panel, url in recycled:
        if name not in figsrc:
            check.ERRORS.append(f'{url}: the figure {name} is shown again, but no page holds it with an id')
            continue
        need[name] = figsrc[name]
        nums[figsrc[name]] = numbers.get('~' + figsrc[name], '')
    for k in [k for k in numbers if k.startswith('~')]:
        del numbers[k]
    numbers.update(nums)
    return dict(anchors=anchors, numbers=numbers, figsrc=need, webfigs=webfigs, pdffigs=pdffigs, panels=panels,
                equations=equations, scripts=scripts)


def labels_json(built, info):
    d = {'built': sorted(built), 'anchors': info['anchors']}
    if info['numbers']:
        d['numbers'] = info['numbers']
    if info['figsrc']:
        d['figsrc'] = info['figsrc']
    if info.get('equations'):
        d['equations'] = info['equations']
    return json.dumps(d, indent=1, sort_keys=True) + '\n'


def convert_figures(names):
    """pdftocairo of the PDF figures used. A private build copies the SVG of docs/notes/ when it is up to date."""
    os.makedirs(os.path.join(NOTES, 'figures'), exist_ok=True)
    done = 0
    for nm in sorted(names):
        pdf, svg = os.path.join(FIGPDF, nm + '.pdf'), os.path.join(NOTES, 'figures', nm + '.svg')
        if not os.path.exists(pdf):
            check.ERRORS.append(f'figure PDF missing: {nm}.pdf')
            continue
        if not os.path.exists(svg) or os.path.getmtime(svg) < os.path.getmtime(pdf):
            ref = os.path.join(DOCS, 'notes', 'figures', nm + '.svg')
            if PRIVATE and os.path.exists(ref) and os.path.getmtime(ref) >= os.path.getmtime(pdf):
                shutil.copyfile(ref, svg)
            else:
                subprocess.run(['pdftocairo', '-svg', pdf, svg], check=True)
            done += 1
    return done


def panel_suffixes(name):
    """Panels of a PDF figure in the order of the images in the SVG, from the overlay of the figure:
    s06f02_dimer gives ['a', 'b'], s09f05_decay gives ['chains', 'log']."""
    path = os.path.join(OVERLAYS, name + '.tex')
    if not os.path.exists(path):
        return []
    tex = open(path).read()
    files = re.findall(r'\{\.\./blender/out/([A-Za-z0-9_]+)\.(?:jpg|png)\}', tex)
    return [f[len(name) + 1:] if f.startswith(name + '_') else '' for f in files]


SVGNS = '{http://www.w3.org/2000/svg}'
XLINK = '{http://www.w3.org/1999/xlink}href'


def _box(d, m=(1, 0, 0, 1, 0, 0)):
    """Bounding box of the numbers of a path d (absolute commands, as pdftocairo writes them), moved by a matrix."""
    v = [float(x) for x in re.findall(r'-?\d+\.?\d*(?:e-?\d+)?', d)]
    xs, ys = v[0::2], v[1::2]
    if not xs or not ys:
        return None
    a, dd, e, f = m[0], m[3], m[4], m[5]
    return (a * min(xs) + e, dd * min(ys) + f, a * max(xs) + e, dd * max(ys) + f)


def _matrix(el):
    t = el.get('transform') or ''
    mm = re.match(r'matrix\(([^)]*)\)', t)
    return tuple(float(x) for x in mm.group(1).split(',')) if mm else (1, 0, 0, 1, 0, 0)


def crop_panel(svg_text, index):
    """The SVG of the whole figure cut to the window of its image number index, as (svg text, window width, width).

    pdftocairo writes each embedded render as one <image> in <defs> and one <use> of it with a matrix, and
    it writes the labels (glyph outlines) and the strokes in the order of the TikZ file, which draws a panel as
    its image first and its labels after. So everything between the image k and the image k+1 belongs to
    panel k. The new file keeps the elements of this panel only, with a window that is the box around them,
    which is the render and the labels around it. The weight of the file is that of one panel."""
    import xml.etree.ElementTree as ET
    ET.register_namespace('', SVGNS[1:-1])
    ET.register_namespace('xlink', XLINK[1:XLINK.index('}')])
    root = ET.fromstring(svg_text)
    W, H = float(root.get('width')), float(root.get('height'))
    defs = root.find(SVGNS + 'defs')
    images = {i.get('id'): (float(i.get('width')), float(i.get('height'))) for i in defs.iter(SVGNS + 'image')}
    glyph = {}
    for g in defs.iter(SVGNS + 'g'):
        if g.get('id', '').startswith('glyph-'):
            p = g.find(SVGNS + 'path')
            if p is not None and p.get('d'):
                glyph[g.get('id')] = _box(p.get('d'))
    owner, k = None, -1
    items = []                       # (element, panel or None, boxes)
    sources = []
    for el in list(root):
        if el is defs or el.tag == SVGNS + 'defs':
            continue
        boxes = []
        for u in el.iter():
            h = (u.get(XLINK) or '')[1:]
            if u.tag == SVGNS + 'use' and h in images:
                k += 1
                sources.append(h)
                w, hh = images[h]
                m = _matrix(u)
                boxes.append((m[4], m[5], m[4] + m[0] * w, m[5] + m[3] * hh))
                owner = k
            elif u.tag == SVGNS + 'use' and h in glyph and glyph[h]:
                g = glyph[h]
                x, y = float(u.get('x', 0)), float(u.get('y', 0))
                boxes.append((x + g[0], y + g[1], x + g[2], y + g[3]))
            elif u.tag == SVGNS + 'path' and u.get('d') and el.tag != SVGNS + 'clipPath':
                bb = _box(u.get('d'), _matrix(u))
                if bb:
                    boxes.append(bb)
        items.append((el, owner, boxes))
    if index >= len(sources):
        raise ValueError('the figure has fewer panels')
    x0, y0, x1, y1 = W, H, 0.0, 0.0
    for el, ow, boxes in items:
        if ow != index:
            root.remove(el)
            continue
        for b in boxes:
            x0, y0, x1, y1 = min(x0, b[0]), min(y0, b[1]), max(x1, b[2]), max(y1, b[3])
    for sid in (s for i, s in enumerate(sources) if i != index):
        for im in list(defs):
            if im.get('id') == sid:
                defs.remove(im)
    pad = 3.0
    x0, y0, x1, y1 = max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)
    scale = 860.0 / W                              # the width in px of the whole figure on a page
    scale *= min(1.6, max(1.0, 320.0 / ((x1 - x0) * scale)))     # a narrow panel alone is too small to read at that scale
    root.set('width', '%.2f' % ((x1 - x0) * scale))
    root.set('height', '%.2f' % ((y1 - y0) * scale))
    root.set('viewBox', '%.2f %.2f %.2f %.2f' % (x0, y0, x1 - x0, y1 - y0))
    return ET.tostring(root, encoding='unicode', xml_declaration=False) + '\n', x1 - x0, W


def make_panels(panels):
    """Writes figures/panel/NAME_PANEL.svg for every (name, panel) used. Returns the number written."""
    done = 0
    for name, panel in sorted(panels):
        sfx = panel_suffixes(name)
        if panel not in sfx:
            check.ERRORS.append(f'figure {name} has no panel "{panel}", the panels are {", ".join(sfx) or "none (one image)"}')
            continue
        src = os.path.join(NOTES, 'figures', name + '.svg')
        if not os.path.exists(src):
            continue
        out, _, _ = crop_panel(open(src).read(), sfx.index(panel))
        out = '<?xml version="1.0" encoding="UTF-8"?>\n' + out
        done += write(os.path.join(NOTES, 'figures', 'panel', f'{name}_{panel}.svg'), out)
    return done


SCRIPTS = os.path.join(HERE, 'scripts')
SCRIPT_MAXLINES = 40


def copy_scripts(scripts):
    """The downloadable pyqula scripts, webnotes/scripts/sessionNN/NAME.py, named by the attribute script="NAME.py"
    of a figure. A script is only a calculation: it parses, it imports pyqula, it has no plotting, no function and
    no class of its own, and at most SCRIPT_MAXLINES lines. The figure that names it must draw from it, with
    style.run_script('sessionNN/NAME.py') in its own script. The script is copied to notes/scripts/sessionNN/."""
    import ast
    done = 0
    for (n, name), users in sorted(scripts.items()):
        rel = f'session{n:02d}/{name}'
        path = os.path.join(SCRIPTS, rel)
        where = users[0][0]
        if not re.match(r'[A-Za-z0-9_]+\.py$', name) or not os.path.exists(path):
            check.ERRORS.append(f'{where}: the script "{name}" of a figure is not a file of webnotes/scripts/session{n:02d}/')
            continue
        text = open(path, encoding='utf-8').read()
        try:
            tree = ast.parse(text)
        except SyntaxError as e:
            check.ERRORS.append(f'script {rel}: it does not parse, {e.msg} in line {e.lineno}')
            continue
        mods = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                mods.update(a.name.split('.')[0] for a in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                mods.add(node.module.split('.')[0])
            elif isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.Lambda)):
                check.ERRORS.append(f'script {rel}: it defines a function or a class in line {node.lineno}, '
                                    'a script to download only calls pyqula')
        if 'pyqula' not in mods:
            check.ERRORS.append(f'script {rel}: it does not import pyqula')
        for m in sorted(mods & {'matplotlib', 'pylab', 'seaborn', 'plotly'}):
            check.ERRORS.append(f'script {rel}: it imports {m}, a script to download has no plotting')
        nlines = len([l for l in text.splitlines() if l.strip()])
        if nlines > SCRIPT_MAXLINES:
            check.ERRORS.append(f'script {rel}: it has {nlines} lines, at most {SCRIPT_MAXLINES}')
        for url, src in users:
            mm = re.match(r'figures/web/(session\d+/[A-Za-z0-9_]+)\.svg$', src)
            py = mm and os.path.join(WEBFIG, mm.group(1) + '.py')
            if not py or not os.path.exists(py) or f"run_script('{rel}')" not in open(py).read():
                check.ERRORS.append(f"{url}: the figure {src} names the script {name} but does not draw from it, "
                                    f"its own script needs style.run_script('{rel}')")
        done += write(os.path.join(NOTES, 'scripts', rel), text)
    return done


REDRAW = False            # set by --redraw: every figure of the build is drawn again


def figure_helpers(py):
    """The files _NAME.py of the folder of a figure script that the script imports, and those that they import."""
    folder, seen, todo = os.path.dirname(py), [], [py]
    while todo:
        text = open(todo.pop(), encoding='utf-8').read()
        for name in re.findall(r'^\s*(?:import|from)\s+(_[A-Za-z0-9_]+)', text, re.M):
            h = os.path.join(folder, name + '.py')
            if os.path.exists(h) and h not in seen:
                seen.append(h)
                todo.append(h)
        # the shared physics module of figures/, which a figure script may import by its name
        shared = os.path.join(WEBFIG, 'physcheck.py')
        if re.search(r'^\s*(?:import|from)\s+physcheck\b', text, re.M) and shared not in seen:
            seen.append(shared)
    return seen


def build_web_figures(webfigs, scripts=None):
    """Runs the stale scripts webnotes/figures/sessionNN/NAME.py and copies NAME.svg to figures/web/. A script is
    stale when its SVG is missing or older than the script, than a helper _NAME.py that it imports, or than the
    pyqula script that the figure draws from. A change of figures/style.py does not make a figure stale, since it
    would redraw every figure of the ten sessions: after such a change the option --redraw draws them all again."""
    done = 0
    dep = {}
    for (n, name), users in (scripts or {}).items():
        for url, src in users:
            dep.setdefault(src, []).append(os.path.join(SCRIPTS, f'session{n:02d}', name))
    for src in sorted(webfigs):
        rel = src[len('figures/web/'):]
        py, svg = os.path.join(WEBFIG, rel[:-4] + '.py'), os.path.join(WEBFIG, rel)
        if os.path.exists(py):
            deps = [py] + figure_helpers(py) + [d for d in dep.get(src, []) if os.path.exists(d)]
            # a helper may run a pyqula script too, as the pictures of a quiz do
            for f in [py] + figure_helpers(py):
                for rel_s in re.findall(r"run_script\('([^']+)'\)", open(f, encoding='utf-8').read()):
                    if os.path.exists(os.path.join(SCRIPTS, rel_s)):
                        deps.append(os.path.join(SCRIPTS, rel_s))
            if REDRAW or not os.path.exists(svg) or os.path.getmtime(svg) < max(os.path.getmtime(d) for d in deps):
                r = subprocess.run([sys.executable, os.path.basename(py)], cwd=os.path.dirname(py),
                                   capture_output=True, text=True)
                # style.save prints a line AXES-WARNING for a plot without axes, the build lists it
                check.WARNINGS.extend(l.strip() for l in r.stdout.splitlines() if l.startswith('AXES-WARNING'))
                if r.returncode:
                    check.ERRORS.append(f'schematic script {rel[:-4]}.py failed: {r.stderr.strip().splitlines()[-1:]}')
                    continue
                done += 1
        if not os.path.exists(svg):
            check.ERRORS.append(f'schematic {rel} has no script and no SVG in webnotes/figures/')
            continue
        write(os.path.join(NOTES, 'figures', 'web', rel), open(svg).read())
    return done


def render(n, p, url, labels_path, kind):
    r = subprocess.run(['pandoc', '-f', 'markdown', '-t', 'html5', '--mathjax', '--wrap=none', '--lua-filter',
                        os.path.join(HERE, 'filters', 'web.lua'), '-M', f'labels={labels_path}',
                        '-M', f'page={url}', '-M', f'kind={kind}', md_path(n, p)],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'pandoc failed on {md_path(n, p)}: {r.stderr[:1500]}')
    for line in r.stderr.splitlines():
        if line.startswith('PENDING'):
            check.PENDING.add(line.split()[1])
        elif line.strip():
            check.ERRORS.append(f'{url}: {line.strip()}')
    return r.stdout


title_html = T.title_html


def opening_question(n, p):
    """The question that opens a section of a page, as HTML, or None when the first paragraph does not start with one. The math
    stays TeX for MathJax, and a question with a link or another markup is left out."""
    text = open(os.path.join(HERE, 'pages', f'session{n:02d}', p['file']), encoding='utf-8').read()
    m = re.search(r'^#+ .*\{#' + re.escape(p['id']) + r'\b[^\n]*\n+([^\n]+)', text, re.M)
    q = re.search(r'(?:^|(?<=[.?] ))([A-Z][^.?]*\?)(\s|$)', m.group(1)) if m else None
    if not q or re.search(r'[\[\]`<]', q.group(1)):
        return None
    q = html.escape(q.group(1), quote=False)
    q = re.sub(r'\*\*?([^*$]+)\*\*?', r'<em>\1</em>', q)
    return re.sub(r'\$([^$]+)\$', r'<span class="math inline">\\(\1\\)</span>', q)


def toc(pages, prefix='', questions=None):
    """The list of the pages of a session. A merged page lists its other sections, with the anchor of each. With
    questions=N, the number of the session, each section shows under its title the question that it opens with."""
    def row(sec, file, href, cls=''):
        q = opening_question(questions, {'file': file, 'id': sec['id']}) if questions else None
        q = f'<span class="q">{q}</span>' if q else ''
        return f'<li{cls}><span class="n">{sec["number"]}</span><span><a href="{href}">{title_html(sec["title"])}</a>{q}</span></li>'
    rows = []
    for p in pages[1:]:
        href = f'{prefix}{p["file"][:-3]}.html'
        rows.append(row(p, p['file'], href))
        rows += [row(x, p['file'], f'{href}#{x["id"]}', ' class="also"') for x in p.get('also', [])]
    return '<nav class="toc"><ol>' + ''.join(rows) + '</ol></nav>'


def pager_link(p):
    return (f'{p["file"][:-3]}.html', f'{p["number"]} {title_html(p["title"])}')


def build_session(n, m, sessions, built, labels_path, page=None):
    titles = {s['session']: s['title'] for s in sessions}
    pages = m['pages']
    intro = pages[0]
    sdir = os.path.join(NOTES, f'session{n}')
    links = (f'  <p class="links">Exercises <a href="{T.REPO}/blob/main/jupyter-notebooks/session{n}.ipynb">session{n}.ipynb</a> · '
             f'<a href="{T.REPO}/blob/main/lecture_notes/main.pdf">PDF of the notes</a></p>\n')
    out = {}
    if not page or intro['file'] == page:
        body = T.top(sessions, built, n, 2) + T.session_head(n, titles[n], 2) + links
        body += '  <div class="withside">\n' + T.secnav(n, pages, 0) + '  <article>\n'
        body += render(n, intro, page_url(n, intro), labels_path, 'index')
        body += '\n  <h2>Contents, with the question of each page</h2>\n  ' + toc(pages, questions=n) + '\n'
        body += T.site.pager(('../index.html', 'Contents of the notes'), pager_link(pages[1]))
        body += '  </article>\n  </div>\n'
        out[os.path.join(sdir, 'index.html')] = T.shell(f'Session {n}, lecture notes', body, 2)
    for i, p in enumerate(pages[1:], start=1):
        url = page_url(n, p)
        if page and p['file'] != page:
            continue
        pv = ('index.html', f'Session {n}, introduction') if i == 1 else pager_link(pages[i - 1])
        if i + 1 < len(pages):
            nv = pager_link(pages[i + 1])
        elif n + 1 in built:
            nv = (f'../session{n + 1}/index.html', f'Session {n + 1}. {esc_t(titles[n + 1])}')
        else:
            nv = None
        b = T.top(sessions, built, n, 2) + T.session_head(n, titles[n], 2, h1=False)
        b += '  <div class="withside">\n' + T.secnav(n, pages, i) + '  <article>\n'
        b += f'  <p class="crumb">Page {i} of {len(pages) - 1} of this session</p>\n'
        b += render(n, p, url, labels_path, 'section')
        b += '\n' + T.site.pager(pv, nv) + '  </article>\n  </div>\n'
        out[os.path.join(NOTES, url)] = T.shell(f'{p["number"]} {re.sub(r"[$]", "", p["title"])}, session {n}', b, 2)
    if not page:
        for r in m.get('redirects', []):
            out[os.path.join(sdir, r['from'])] = redirect_stub(n, r, pages)
    return out


def redirect_stub(n, r, pages):
    """The page that stands at a retired URL. It has a meta refresh, a canonical link to the new page, and the
    link as text for a browser that does not refresh."""
    to = r['to']
    page = to.split('#')[0]
    title = next((p['title'] for p in pages if p['file'][:-3] + '.html' == page), page)
    return (f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>Moved</title>\n'
            f'<link rel="canonical" href="{SITE}session{n}/{to}">\n'
            f'<meta http-equiv="refresh" content="0; url={to}">\n<meta name="robots" content="noindex">\n</head>\n'
            f'<body>\n<p>This page has moved to <a href="{to}">{esc_t(re.sub(r"[$]", "", title))}</a>.</p>\n</body>\n</html>\n')


def esc_t(s):
    return html.escape(s, quote=False)


def course_index(sessions, mans):
    b = T.top(sessions, set(mans), 0, 1)
    b += '  <h1>Lecture notes</h1>\n'
    b += ('  <p>The lecture notes of the course, one page per section, with the equations numbered as in the PDF '
          'of the notes.</p>\n'
          '  <p>You can start in the middle, since the equations that a page takes from earlier pages are shown again in its '
          'box <strong>From before</strong>. The main result of a page is in the blue box <strong>To remember</strong>, '
          'and the box <strong>Where this comes back</strong> links to the later pages that use it.</p>\n')
    b += '  <div class="coursecontents">\n'
    for s in sessions:
        n = s['session']
        if n in mans:
            pages = mans[n]['pages']
            b += f'  <h2><a href="session{n}/index.html">Session {n}. {esc_t(s["title"])}</a></h2>\n'
            b += '  ' + toc(pages, f'session{n}/') + '\n'
        else:
            b += f'  <h2 class="soon">Session {n}. {esc_t(s["title"])} <span class="note">(not on the page yet)</span></h2>\n'
    b += '  </div>\n'
    return T.shell('Lecture notes, Advanced Quantum Materials 2027', b, 1)


def copy_widgets(outputs):
    """For every widget the pages use (data-widget="ID"), checks that widgets/defs/ID.py and widgets/data/ID.json exist
    and match, and writes notes/widgets/ID.py, the code to read, and notes/widgets/ID.js, the data and the code that
    notes.js loads. The JSON is made by widgets/precompute.py."""
    import hashlib
    ids = sorted({m for t in outputs.values() for m in re.findall(r'data-widget="([^"]+)"', t)})
    for t in outputs.values():                         # the text above the sliders is one or two short sentences
        for wid, text in re.findall(r'data-widget="([^"]+)".*?<p>(.*?)</p>', t, re.S):
            text = re.sub(r'<[^>]+>', '', re.sub(r'\\\(.*?\\\)', 'x', text, flags=re.S)).strip()
            n, k = len(text.split()), len(re.findall(r'[.?](?=\s+[A-Z]|$)', text))
            title = re.search(r'data-widget="%s">\s*<div class="widget-label">.*?</div>\s*<div class="widget-title">' % wid, t, re.S)
            if not title:
                check.ERRORS.append(f'widget {wid}: the block has no title="..."')
            if n > 40 or k > 2:
                check.ERRORS.append(f'widget {wid}: the first paragraph has {k} sentences and {n} words, and the limit is 2 and 40. '
                                    'Put the rest in a second paragraph, which goes to the fold below the plots')
    for wid in ids:
        py = os.path.join(HERE, 'widgets', 'defs', wid + '.py')
        js = os.path.join(HERE, 'widgets', 'data', wid + '.json')
        if not os.path.exists(py) or not os.path.exists(js):
            check.ERRORS.append(f'widget {wid}: needs widgets/defs/{wid}.py and widgets/data/{wid}.json (run widgets/precompute.py {wid})')
            continue
        sha = hashlib.sha1(open(py, 'rb').read()).hexdigest()[:12]
        if json.load(open(js))['meta'].get('sha') != sha:
            check.ERRORS.append(f'widget {wid}: widgets/defs/{wid}.py changed after its JSON, run widgets/precompute.py {wid}')
        part = json.load(open(js))['meta'].get('partial')
        if part and not PRIVATE:
            check.ERRORS.append(f'widget {wid}: only {part[0]} of {part[1]} points are computed, run precompute.py {wid} with no --some')
        write(os.path.join(NOTES, 'widgets', wid + '.py'), open(py).read())
        write(os.path.join(NOTES, 'widgets', wid + '.js'), widget_js(wid, open(js).read(), open(py).read()))
        old = os.path.join(NOTES, 'widgets', wid + '.json')     # the form before the pages worked from a file
        if os.path.exists(old):
            os.unlink(old)


def widget_js(wid, data, src):
    """The data and the code of a widget as one script. notes.js loads it with a script tag and not with fetch(),
    since a page opened from a file (the notes downloaded as a zip) is not allowed to fetch its neighbors."""
    body = json.dumps({'data': json.loads(data), 'src': src}, separators=(',', ':')).replace('</', '<\\/')
    return f'(window.__aqmWidgets = window.__aqmWidgets || {{}})[{json.dumps(wid)}] = {body};\n'


# What the pages can ask of MathJax: the bundle, the TeX extensions that it loads when a macro needs them, the fonts,
# and the accessibility tools of its menu with the speech rules.
MATHJAX_PARTS = ['tex-chtml.js', 'input/tex/extensions', 'output/chtml/fonts/woff-v2', 'a11y', 'sre']


def copy_mathjax():
    """Copies MathJax to notes/mathjax/, so that the pages need no CDN and work without network. The master is the
    package of the math check (mathcheck/node_modules), the same version. Without it the copy of docs/notes/ is
    used, which is what a private build on a machine without node gets."""
    dst = os.path.join(NOTES, 'mathjax')
    src = os.path.join(HERE, 'mathcheck', 'node_modules', 'mathjax-full', 'es5')
    licence = os.path.join(os.path.dirname(src), 'LICENSE')
    if not os.path.isdir(src):
        src = os.path.join(DOCS, 'notes', 'mathjax')
        licence = os.path.join(src, 'LICENSE')
    if not os.path.exists(os.path.join(src, 'tex-chtml.js')):
        check.ERRORS.append('MathJax: no copy to put in notes/mathjax/ (run npm install in webnotes/mathcheck/)')
        return
    if os.path.abspath(src) == os.path.abspath(dst):
        return
    pairs = [(licence, 'LICENSE')]
    for part in MATHJAX_PARTS:
        a = os.path.join(src, part)
        files = [a] if os.path.isfile(a) else [os.path.join(r, f) for r, _, fs in os.walk(a) for f in fs]
        pairs += [(f, os.path.relpath(f, src)) for f in sorted(files)]
    for f, rel in pairs:
        out = os.path.join(dst, rel)
        data = open(f, 'rb').read()
        if os.path.exists(out) and open(out, 'rb').read() == data:
            continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, 'wb') as g:
            g.write(data)


def build(only=None, page=None):
    pandoc_ok()
    sessions = json.load(open(os.path.join(DOCS, 'sessions.json')))
    mans = manifests()
    built = set(mans)
    info = collect_labels(mans)
    write(LABELS, labels_json(built, info))
    nfig = convert_figures(info['pdffigs'])
    nfig += make_panels(info['panels'])
    nweb = build_web_figures(info['webfigs'], info['scripts'])
    copy_scripts(info['scripts'])
    written, outputs = 0, {}
    for n, m in mans.items():
        if only and n != only:
            continue
        outputs.update(build_session(n, m, sessions, built, LABELS, page))
    outputs[os.path.join(NOTES, 'index.html')] = course_index(sessions, mans)
    for path, text in outputs.items():
        written += write(path, text)
    write(os.path.join(NOTES, 'notes.js'), open(os.path.join(HERE, 'widgets', 'notes.js')).read())
    if any(T.CSS_LINK in t for t in outputs.values()):
        write(os.path.join(NOTES, 'notes.css'), open(os.path.join(HERE, 'widgets', 'notes.css')).read())
    copy_widgets(outputs)
    copy_mathjax()
    # a page of a built session that the manifest does not know is stale
    if not only:
        known = set(outputs)
        for n in mans:
            for f in glob.glob(os.path.join(NOTES, f'session{n}', '*.html')):
                if f not in known:
                    os.unlink(f)
                    print('removed stale page', os.path.relpath(f, NOTES))
    print(f'{len(outputs)} pages, {written} written, {nfig} figures converted, {nweb} schematics run, '
          f'labels.json has {len(info["anchors"])} anchors')


def frozen_urls(mans):
    """Every URL of the notes today, relative to notes/: index.html, sessionN/index.html and the pages."""
    urls = {'index.html'}
    for n, m in mans.items():
        urls.update(page_url(n, p) for p in m['pages'])
    return urls


def freeze():
    """Adds the URLs of today to manifest/frozen_urls.txt. The list only grows, check.py needs each one to stay."""
    path = os.path.join(HERE, 'manifest', 'frozen_urls.txt')
    old = set(open(path).read().split()) if os.path.exists(path) else set()
    new = old | frozen_urls(manifests())
    write(path, ''.join(u + '\n' for u in sorted(new)))
    print(f'frozen_urls.txt has {len(new)} URLs, {len(new - old)} added')


def mathcheck():
    """Runs mathcheck/check.js on the notes folder. Skipped with a warning when node or its packages are missing."""
    d = os.path.join(HERE, 'mathcheck')
    if not shutil.which('node') or not os.path.isdir(os.path.join(d, 'node_modules', 'mathjax-full')):
        print('math check skipped: needs node and `npm install` in webnotes/mathcheck/')
        return True
    return subprocess.run(['node', os.path.join(d, 'check.js'), NOTES]).returncode == 0


CHECKS = os.path.join(HERE, 'checks')     # the kept check scripts that --verify runs
VERIFY_TIMEOUT = 2400                     # s, the time limit of one check script; 900 s was too short with ~20 agents on the machine


def check_scripts(folder, session=None):
    """The check scripts under folder, NAME.py at any depth. With a session, only those directly in folder and those
    under sessionNN/. A file _NAME.py is a helper that the checks import, and it is not run on its own."""
    out = []
    for d, dirs, files in os.walk(folder):
        top = os.path.abspath(d) == os.path.abspath(folder)
        dirs[:] = sorted(x for x in dirs if not x.startswith(('.', '_'))
                         and not (top and session and x != f'session{session:02d}'))
        out += [os.path.join(d, f) for f in sorted(files) if f.endswith('.py') and not f.startswith('_')]
    return out


def last_line(text):
    lines = [l.strip() for l in (text or '').splitlines() if l.strip()]
    return lines[-1] if lines else ''


def verify(session=None, folder=None, timeout=VERIFY_TIMEOUT):
    """Runs every check script, each in a temporary working folder of its own, so that the files a check writes stay
    out of the tree, and with a time limit. A check passes when it exits with code 0. Prints one line per script,
    OK or FAILED with the last line of its error, then a count, and returns True when every check passed."""
    import tempfile
    import time
    folder = os.path.abspath(folder or CHECKS)
    scripts = check_scripts(folder, session) if os.path.isdir(folder) else []
    if not scripts:
        print(f'verify: no check script in {folder}' + (f' for session {session}' if session else ''))
        return True
    failed = 0
    for path in scripts:
        rel = os.path.relpath(path, folder)
        t0 = time.time()
        with tempfile.TemporaryDirectory(prefix='verify-') as d:
            try:
                r = subprocess.run([sys.executable, path], cwd=d, capture_output=True, text=True, timeout=timeout,
                                   env=dict(os.environ, MPLBACKEND='Agg', PYTHONDONTWRITEBYTECODE='1'))
                why = r.returncode and (last_line(r.stderr) or last_line(r.stdout) or f'exit code {r.returncode}')
            except subprocess.TimeoutExpired:
                why = f'no result within the time limit of {timeout} s'
        if why:
            failed += 1
            print(f'FAILED {rel} ({time.time() - t0:.0f} s): {why}')
        else:
            print(f'OK     {rel} ({time.time() - t0:.0f} s)')
    print(f'verify: {len(scripts)} scripts, {len(scripts) - failed} OK, {failed} FAILED')
    return failed == 0


def main():
    global NOTES, LABELS, PRIVATE, REDRAW
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--session', type=int, help='build the pages of this session only')
    ap.add_argument('--out', metavar='DIR', help='private build: write everything in DIR instead of docs/notes/ '
                    'and webnotes/labels.json, and check DIR')
    ap.add_argument('--serve', action='store_true', help='serve docs/ (or DIR) on localhost:8000 after the build')
    ap.add_argument('--check-only', action='store_true', help='run the checks on the existing build without building')
    ap.add_argument('--math', action='store_true', help='also render every math fragment with MathJax (mathcheck/)')
    ap.add_argument('--page', metavar='FILE', help='with --session: render only this page, by the name of its '
                    'Markdown file, on top of an earlier build of the session in the same folder')
    ap.add_argument('--redraw', action='store_true', help='draw every schematic of the build again, '
                    'for instance after a change of figures/style.py')
    ap.add_argument('--freeze', action='store_true', help='add the URLs of today to manifest/frozen_urls.txt and stop')
    ap.add_argument('--verify', action='store_true', help='run the check scripts of webnotes/checks/ and stop, '
                    'without a build; with --session N only checks/sessionNN/ and the scripts directly in checks/')
    ap.add_argument('--checks-dir', metavar='DIR', help=argparse.SUPPRESS)     # another folder for --verify, for a test
    a = ap.parse_args()
    if a.freeze:
        freeze()
        return
    if a.verify:
        sys.exit(0 if verify(a.session, a.checks_dir) else 1)
    if a.out:
        NOTES = os.path.abspath(a.out)
        LABELS = os.path.join(NOTES, 'labels.json')
        PRIVATE = True
        T.PRIVATE = True
    REDRAW = a.redraw
    if a.page:
        if not a.session:
            sys.exit('--page needs --session N')
        a.page = os.path.basename(a.page)
        if not os.path.exists(os.path.join(HERE, 'pages', f'session{a.session:02d}', a.page)):
            sys.exit(f'--page: {a.page} is not a file of pages/session{a.session:02d}/')
    if not a.check_only:
        build(a.session, a.page)
    skip = set(range(1, 100)) - {a.session} if (a.out and a.session) else set()
    ok = check.run(DOCS, HERE, notes=NOTES, skip_sessions=skip)
    if a.math:
        ok = mathcheck() and ok
    if a.serve:
        root = NOTES if a.out else DOCS
        print(f'serving {root} at http://localhost:8000/' + ('index.html' if a.out else 'notes/index.html'))
        os.chdir(root)
        subprocess.run([sys.executable, '-m', 'http.server', '8000'])
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
