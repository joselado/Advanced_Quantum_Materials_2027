// Shared script of the notes pages.
// The build writes the fenced divs of the Markdown as plain HTML, so that every block reads without this
// script. Here the quiz gets its buttons, and every widget div gets its sliders and its plots.
(function () {
  'use strict';
  document.documentElement.classList.add('js');
  var BASE = (document.currentScript && document.currentScript.src || '').replace(/[^\/]*$/, '');

  // Quiz. The page holds <div class="quiz" data-correct="B"> with an <ol> of options in .quiz-options and a closed
  // <details>. Without this script the options stay a list and the details gives the answer. In the form with
  // feedback (data-fb) the details also holds, for every option, its verdict and its feedback (.quiz-fbs). Here the
  // options become buttons, and a click shows "True" or "False" and the feedback of that option under it.
  // The math inside a button must not be a second tab stop (the MathJax explorer makes it one, and Enter on it opens
  // the MathJax menu), so its tabindex is set to -1 after every typeset.
  function untab() {
    var m = document.querySelectorAll('.quiz-opt mjx-container');
    for (var i = 0; i < m.length; i++) m[i].setAttribute('tabindex', '-1');
  }
  function typeset(el) {
    if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([el]).then(untab).catch(function () {});
  }
  document.addEventListener('focusin', function (e) {
    if (e.target && e.target.tagName === 'MJX-CONTAINER' && e.target.closest('.quiz-opt')) {
      var b = e.target.closest('.quiz-opt'); untab(); b.focus();
    }
  });
  (function wait() {
    if (window.MathJax && MathJax.startup && MathJax.startup.promise) MathJax.startup.promise.then(untab);
    else setTimeout(wait, 200);
  })();

  function initQuiz(q) {
    var correct = (q.getAttribute('data-correct') || '').charCodeAt(0) - 65;
    var items = q.querySelectorAll('.quiz-options > ol > li');
    if (!items.length || correct < 0) return;
    var status = document.createElement('div');
    status.className = 'quiz-status';
    status.setAttribute('role', 'status');
    status.setAttribute('aria-live', 'polite');
    var withFb = q.hasAttribute('data-fb');
    var pics = q.classList.contains('quiz-pics');   // picture options: the feedback sits under the row, so it names its option
    var fbs = [];
    if (withFb) {
      q.querySelectorAll('.quiz-fbs > ul > li').forEach(function (li) {
        li.removeChild(li.firstElementChild);          // the verdict line, the script writes its own
        fbs.push(li);
      });
      var det = q.querySelector('details.quiz-answer');
      var expl = q.querySelector('.quiz-expl');
      q.querySelector('.quiz-fbs').remove();
      if (expl) det.querySelector('summary').textContent = 'Show the explanation';
      else det.remove();
    }
    var buttons = [];
    var tried = {};
    items.forEach(function (li, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'quiz-opt';
      var letter = document.createElement('span');
      letter.className = 'quiz-letter';
      letter.textContent = String.fromCharCode(65 + i);
      var body = document.createElement('span');
      body.className = 'quiz-text';
      while (li.firstChild) body.appendChild(li.firstChild);
      b.appendChild(letter);
      b.appendChild(body);
      li.appendChild(b);
      buttons.push(b);
      var fb = null, verdict = null;
      if (withFb && fbs[i]) {
        fb = document.createElement('div');
        fb.className = 'quiz-fb ' + (i === correct ? 'right' : 'wrong');
        fb.hidden = true;
        fb.id = 'fb-' + Math.random().toString(36).slice(2, 9);
        var tag = document.createElement('p');
        tag.className = 'quiz-tag';
        tag.textContent = (pics ? String.fromCharCode(65 + i) + '. ' : '') + (i === correct ? 'Why it is correct' : 'Counterexample');
        fb.appendChild(tag);
        while (fbs[i].firstChild) fb.appendChild(fbs[i].firstChild);
        li.appendChild(fb);
        b.setAttribute('aria-expanded', 'false');
        b.setAttribute('aria-controls', fb.id);
        verdict = document.createElement('span');
        verdict.className = 'quiz-verdict';
        b.appendChild(verdict);
      }
      b.addEventListener('click', function () {
        var ok = i === correct;
        if (fb) {
          var open = fb.hidden;
          fb.hidden = !open;
          b.setAttribute('aria-expanded', String(open));
          b.classList.toggle('right', open && ok);
          b.classList.toggle('wrong', open && !ok);
          verdict.textContent = open ? (ok ? '✓ True' : '✗ False') : '';
          if (open) {
            typeset(fb);
            status.textContent = 'Option ' + String.fromCharCode(65 + i) + ' is ' + (ok ? 'true. The reason is below it.'
                                 : 'false. A counterexample is below it.');
            if (ok && expl) det.open = true;
          }
          return;
        }
        // old form: no feedback per option, a wrong option is marked, the right one opens the explanation
        if (tried.done) return;
        if (ok) {
          tried.done = true;
          b.classList.add('right');
          buttons.forEach(function (x) { x.disabled = true; });
          status.textContent = 'This is correct. The explanation is below.';
          var d = q.querySelector('details.quiz-answer');
          if (d) d.open = true;
        } else {
          b.classList.add('wrong');
          b.disabled = true;
          status.textContent = 'This is not the one. Try another option, or open the answer below.';
        }
      });
    });
    q.querySelector('.quiz-options').appendChild(status);
  }

  // ---------------------------------------------------------------------------------------------------------------
  // Widgets. <div class="widget" data-widget="ID"> holds the introduction written in the Markdown. This script adds
  // the sliders and the plots. The curves come from widgets/ID.js, computed by webnotes/widgets/precompute.py with
  // the code of widgets/ID.py, so that they appear at once and without network, also in a page opened from a file.
  // The button "Run live" loads Pyodide from the CDN, installs what ID.py needs, and runs the same code in the
  // browser for any value of the sliders.
  // ---------------------------------------------------------------------------------------------------------------
  var PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/';
  var PYQULA = 'pyqula==0.0.98';
  var SVGNS = 'http://www.w3.org/2000/svg';

  var GLUE = [
    'import json, numpy as np',
    '_W = {}',
    'def _clean(o):',
    '    if isinstance(o, dict): return {k: _clean(v) for k, v in o.items() if v is not None}',
    '    if isinstance(o, (list, tuple)): return [_clean(v) for v in o]',
    '    if isinstance(o, np.ndarray): return _clean(o.tolist())',
    '    if isinstance(o, (float, np.floating)):',
    '        x = float("%.5g" % float(o))',
    '        return 0.0 if x == 0 else x',
    '    if isinstance(o, np.integer): return int(o)',
    '    return o',
    'def _w_load(name, src):',
    '    ns = {}',
    '    exec(compile(src, name + ".py", "exec"), ns)',
    '    _W[name] = ns',
    'def _w_run(name, params):',
    '    return json.dumps(_clean(_W[name]["compute"](json.loads(params))))'
  ].join('\n');

  // pyqula asks for numba and jax at import. Pyodide has neither, so two small stand-ins are put in their place.
  // They are enough for the band structures and the finite systems of the widgets, where no jit code is needed.
  var SHIMS = [
    'import sys, types, numpy',
    'def _jit(*a, **k):',
    '    if len(a) == 1 and callable(a[0]) and not k: return a[0]',
    '    return lambda f: f',
    'nb = types.ModuleType("numba")',
    'nb.jit = nb.njit = _jit; nb.prange = range',
    'nb.config = types.SimpleNamespace(NUMBA_NUM_THREADS=1)',
    'jx = types.ModuleType("jax")',
    'jx.config = types.SimpleNamespace(update=lambda *a, **k: None)',
    'jx.jit = _jit; jx.grad = lambda f: f; jx.numpy = numpy; jx.devices = lambda *a, **k: []',
    'sys.modules.update({"numba": nb, "jax": jx, "jax.numpy": numpy})'
  ].join('\n');

  var pyPromise = null, pyInstalled = {};

  function loadScript(src) {
    return new Promise(function (ok, bad) {
      var s = document.createElement('script');
      s.src = src; s.onload = ok;
      s.onerror = function () { bad(new Error('the script ' + src + ' did not load')); };
      document.head.appendChild(s);
    });
  }

  function getPyodide(say) {
    if (!pyPromise) {
      pyPromise = (async function () {
        say('Loading Pyodide from the CDN');
        await loadScript(PYODIDE + 'pyodide.js');
        var py = await loadPyodide({ indexURL: PYODIDE });
        say('Loading numpy');
        await py.loadPackage('numpy');
        py.runPython(GLUE);
        return py;
      })();
      pyPromise.catch(function () { pyPromise = null; });
    }
    return pyPromise;
  }

  async function preparePython(meta, say) {
    var py = await getPyodide(say);
    var pk = (meta.packages || []).filter(function (p) { return !pyInstalled[p]; });
    if (pk.length) {
      say('Loading ' + pk.join(', '));
      await py.loadPackage(pk);
      pk.forEach(function (p) { pyInstalled[p] = true; });
    }
    if (meta.pyqula && !pyInstalled.pyqula) {
      say('Installing pyqula');
      await py.loadPackage('micropip');
      py.runPython(SHIMS);
      await py.runPythonAsync('import micropip\nawait micropip.install(["dill", "threadpoolctl", "multiprocess", "' +
                              PYQULA + '"], deps=False)');
      pyInstalled.pyqula = true;
    }
    return py;
  }

  // ----- text of the plots, the sliders and the readout -----
  // The strings of a widget are plain text with a small markup: *x* is italic, _F and _{10} a subscript, ^2 and ^{-3}
  // a superscript. The names of the Greek letters, hbar, +- and 1.2e-05 are written as symbols, a minus sign is a minus
  // sign, and a single letter before "=" is italic.
  var GREEK = [[/\bhbar\b/g, '\u0127'], [/\bphi(?=\b|_)/g, '\u03c6'], [/\bpsi(?=\b|_)/g, '\u03c8'], [/\bDelta(?=\b|_)/g, '\u0394'], [/\bomega(?=\b|_)/g, '\u03c9'],
               [/\bgamma(?=\b|_)/g, '\u03b3'], [/\bmu(?=\b|_)/g, '\u03bc'], [/\bchi(?=\b|_)/g, '\u03c7'], [/\bxi(?=\b|_)/g, '\u03be'], [/\btheta(?=\b|_)/g, '\u03b8'],
               [/\balpha(?=\b|_)/g, '\u03b1'], [/\blambda(?=\b|_)/g, '\u03bb'], [/\bGamma\b/g, '\u0393'], [/\bpi\b/g, '\u03c0'], [/(\d)pi\b/g, '$1\u03c0'], [/\+-/g, '\u00b1'],
               [/\u0127 (?=\u03c9)/g, '\u0127']];
  function pretty(s) {
    GREEK.forEach(function (g) { s = s.replace(g[0], g[1]); });
    s = s.replace(/(\d)(\.\d+)?e([+-])0*(\d+)/g, function (all, m, frac, sign, n) {
      n = (sign === '-' ? -1 : 1) * n;
      var dec = frac ? frac.length - 1 : 0;
      if (Math.abs(n) <= 2) return parseFloat(all).toFixed(Math.max(0, dec - n));
      return (m === '1' && !dec ? '' : m + (frac || '') + '\u00a0\u00d7\u00a0') + '10^{' + n + '}';
    });
    s = s.replace(/(^|[^\w*|)])([A-Za-z])(?=\s*=)/g, '$1*$2*');
    s = s.replace(/\s*([=<>])\s*/g, '\u00a0$1\u00a0');
    return s.replace(/(^|[\s(,{])-(?=[\d.\u03c0\u03c6\u0394]|\*[A-Za-z]\*)/g, '$1\u2212');
  }
  // [text, 'i' | 'sub' | 'sup' | ''] for every piece of a string
  function pieces(s) {
    var out = [], last = 0, m, re = /\*([^*]+)\*|_\{([^}]*)\}|_(\w)|\^\{([^}]*)\}|\^(\w)|([\u03b1\u03b3\u03b8\u03bb\u03bc\u03be\u03c6\u03c7\u03c8\u03c9])/g;
    s = pretty(s);
    while ((m = re.exec(s))) {
      if (m.index > last) out.push([s.slice(last, m.index), '']);
      if (m[1] || m[6]) out.push([m[1] || m[6], 'i']);
      else if (m[2] || m[3]) out.push([m[2] || m[3], 'sub']);
      else out.push([m[4] || m[5], 'sup']);
      last = re.lastIndex;
    }
    if (last < s.length) out.push([s.slice(last), '']);
    return out;
  }
  function plain(s) { return pieces(s).map(function (p) { return p[0]; }).join(''); }
  function richHtml(node, s) {
    node.textContent = '';
    pieces(s).forEach(function (p) {
      var c = p[1] ? document.createElement(p[1]) : document.createTextNode(p[0]);
      if (p[1]) c.textContent = p[0];
      node.appendChild(c);
    });
  }

  // ----- packed data -----
  // precompute.py stores the long arrays of a widget with pack=True once each, in data.pool, as base64 integers between
  // lo and hi. Here {"$": i} becomes the array again, so that the plots get the same thing as from a live run.
  function unpacked(data, i) {
    var e = data.pool[i];
    if (Array.isArray(e)) return e;
    var s = atob(e.b), two = e.t === 16, n = two ? s.length / 2 : s.length, top = two ? 65535 : 255, a = new Array(n);
    for (var j = 0; j < n; j++)
      a[j] = e.lo + (e.hi - e.lo) * (two ? s.charCodeAt(2 * j) + 256 * s.charCodeAt(2 * j + 1) : s.charCodeAt(j)) / top;
    if (e.n.length === 2) {
      var rows = [];
      for (var k = 0; k < e.n[0]; k++) rows.push(a.slice(k * e.n[1], (k + 1) * e.n[1]));
      a = rows;
    }
    return (data.pool[i] = a);
  }
  function unpack(data, o) {
    if (!o || typeof o !== 'object') return o;
    if (o.$ != null) return unpacked(data, o.$);
    if (Array.isArray(o)) return typeof o[0] === 'number' ? o : o.map(function (v) { return unpack(data, v); });
    var out = {};
    for (var k in o) out[k] = unpack(data, o[k]);
    return out;
  }

  // ----- color scales -----
  // "seq" goes from the background to blue, "div" from red over the background to blue, and "edge", for lines, from
  // blue over grey to red, as the ribbons of the figures. They take the colors of the theme, light or dark.
  function rgb(name) {
    var v = getComputedStyle(document.documentElement).getPropertyValue(name).trim().replace('#', '');
    if (v.length === 3) v = v.replace(/./g, '$&$&');
    return [0, 2, 4].map(function (i) { return parseInt(v.slice(i, i + 2), 16); });
  }
  function scale(cmap) {
    var stops = (cmap === 'seq' ? ['--bg', '--w0'] : cmap === 'edge' ? ['--w0', '--wgrey', '--wred'] : cmap === 'divr' ? ['--w0', '--bg', '--wred']
                                                                     : ['--wred', '--bg', '--w0']).map(rgb);
    return function (t) {                            // t from 0 to 1
      t = Math.max(0, Math.min(1, t)) * (stops.length - 1);
      var i = Math.min(stops.length - 2, Math.floor(t)), f = t - i;
      return [0, 1, 2].map(function (c) { return Math.round(stops[i][c] + f * (stops[i + 1][c] - stops[i][c])); });
    };
  }
  function css(c) { return 'rgb(' + c.join(',') + ')'; }
  function mapImage(M) {                             // one pixel per number, the browser makes it as large as the plot
    var ny = M.z.length, nx = M.z[0].length, col = scale(M.cmap), cv = document.createElement('canvas');
    var none = rgb('--wgrey');                       // a point of a preview that is not computed
    cv.width = nx; cv.height = ny;
    var ctx = cv.getContext('2d'), im = ctx.createImageData(nx, ny);
    for (var j = 0; j < ny; j++) for (var i = 0; i < nx; i++) {
      var c = M.z[j][i] == null ? none : col((M.z[j][i] - M.vmin) / (M.vmax - M.vmin)), q = 4 * ((ny - 1 - j) * nx + i);
      im.data[q] = c[0]; im.data[q + 1] = c[1]; im.data[q + 2] = c[2]; im.data[q + 3] = 255;
    }
    ctx.putImageData(im, 0, 0);
    return cv.toDataURL();
  }

  // ----- plots -----
  function el(tag, attrs, text) {
    var e = document.createElementNS(SVGNS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }
  function richSvg(attrs, s) {
    var t = el('text', attrs), off = 0;
    pieces(s).forEach(function (p) {
      var want = p[1] === 'sub' ? 3 : p[1] === 'sup' ? -5 : 0, a = {};
      if (want !== off) a.dy = want - off;
      off = want;
      if (p[1]) a['class'] = 'w' + p[1];
      t.appendChild(el('tspan', a, p[0]));
    });
    return t;
  }

  function niceStep(raw) {
    var p = Math.pow(10, Math.floor(Math.log10(raw))), f = raw / p;
    return (f < 1.5 ? 1 : f < 3.5 ? 2 : f < 7.5 ? 5 : 10) * p;
  }
  function ticksOf(lo, hi, n) {
    var st = niceStep((hi - lo) / n), out = [];
    for (var v = Math.ceil(lo / st - 1e-9) * st; v <= hi + st * 1e-6; v += st) out.push(Math.abs(v) < st * 1e-9 ? 0 : v);
    var dec = Math.max(0, -Math.floor(Math.log10(st) + 1e-9));
    return out.map(function (v) { return [v, v.toFixed(dec)]; });
  }

  // The width in px of a text of the plot, measured in a hidden plot, so that nothing is cut and nothing overlaps.
  var ruler = null;
  function widthOf(s, cls) {
    if (!ruler) {
      ruler = el('svg', { 'class': 'wplot', width: 1, height: 1, 'aria-hidden': 'true',
                          style: 'position:absolute;left:0;top:0;visibility:hidden;overflow:hidden' });
      document.body.appendChild(ruler);
    }
    var t = richSvg({ 'class': cls }, s);
    ruler.appendChild(t);
    var w = t.getComputedTextLength();
    ruler.removeChild(t);
    return w;
  }

  // One panel, W px wide. The plot is drawn at its size on the screen, so the font of notes.css is the font that is read.
  var plotId = 0;
  function drawPanel(P, W) {
    var ph = Math.round(Math.min(300, Math.max(200, 0.62 * W))), R = 14, T = 32, map = P.map;
    if (P.square) ph = Math.min(320, W - 78);
    var xs = [], ys = [];
    (P.series || []).forEach(function (s) {
      s.x.forEach(function (v) { xs.push(v); });
      s.y.forEach(function (v) { ys.push(v); });
    });
    (P.marks || []).forEach(function (m) { xs.push(m.x); ys.push(m.y); });
    function span(a, lim) {
      if (lim) return lim;
      var lo = Math.min.apply(null, a), hi = Math.max.apply(null, a);
      if (hi - lo < 1e-12) { lo -= 1; hi += 1; }
      var pad = 0.06 * (hi - lo);
      return [lo - pad, hi + pad];
    }
    var xl = span(xs, P.xlim), yl = span(ys, P.ylim), yt, L, pw;
    function left() {                                // the margin at the left follows the widest number of the y axis
      yt = P.yticks || ticksOf(yl[0], yl[1], ph / 45);
      L = 35 + Math.ceil(Math.max.apply(null, yt.map(function (t) { return widthOf(t[1], 'wtick'); })));
      pw = W - L - R;
      if (P.square) pw = Math.min(pw, ph);
    }
    left();
    if (P.equal) {                                   // the same length for one unit on x and on y
      var sx = pw / (xl[1] - xl[0]), sy = ph / (yl[1] - yl[0]), s = Math.min(sx, sy);
      var cx = (xl[0] + xl[1]) / 2, cy = (yl[0] + yl[1]) / 2;
      xl = [cx - pw / 2 / s, cx + pw / 2 / s]; yl = [cy - ph / 2 / s, cy + ph / 2 / s];
      yt = ticksOf(yl[0], yl[1], ph / 45);
    }
    // the legend goes under the axis, in as many rows as it needs
    var legend = [], lx = L, row = 0;
    (P.series || []).forEach(function (s) {
      if (!s.label) return;
      var w = 24 + widthOf(s.label, 'wleg');
      if (lx > L && lx + w > W - 4) { lx = L; row++; }
      legend.push({ label: s.label, col: 'var(--w' + (s.color || 0) + ')', kind: s.kind || 'line', x: lx, row: row });
      lx += w + 16;
    });
    var key = P.key, legH = legend.length ? 20 * (row + 1) + 4 : 0;
    var B = 48 + legH + (key ? 42 : 0), Hh = T + ph + B;
    var svg = el('svg', { viewBox: '0 0 ' + W + ' ' + Hh, width: W, height: Hh, role: 'img', 'class': 'wplot',
                          'aria-label': plain(P.title || '') });
    function X(v) { return L + (v - xl[0]) / (xl[1] - xl[0]) * pw; }
    function Y(v) { return T + ph - (v - yl[0]) / (yl[1] - yl[0]) * ph; }
    var cid = 'wc' + (++plotId);
    var clip = el('clipPath', { id: cid });
    clip.appendChild(el('rect', { x: L, y: T, width: pw, height: ph }));
    svg.appendChild(clip);
    svg.appendChild(el('rect', { x: L, y: T, width: pw, height: ph, 'class': 'wframe' }));
    if (map) {                                       // the first and the last number sit at the ends of map.x and map.y
      var dx = (map.x[1] - map.x[0]) / (map.z[0].length - 1) / 2, dy = (map.y[1] - map.y[0]) / (map.z.length - 1) / 2;
      var mg = el('g', { 'clip-path': 'url(#' + cid + ')' });
      mg.appendChild(el('image', { href: mapImage(map), x: X(map.x[0] - dx), y: Y(map.y[1] + dy),
        width: X(map.x[1] + dx) - X(map.x[0] - dx), height: Y(map.y[0] - dy) - Y(map.y[1] + dy),
        preserveAspectRatio: 'none', style: map.smooth ? '' : 'image-rendering:pixelated' }));
      svg.appendChild(mg);
      svg.appendChild(el('rect', { x: L, y: T, width: pw, height: ph, 'class': 'wframe over' }));
    }
    var xt = P.xticks || ticksOf(xl[0], xl[1], pw / 55);
    xt.forEach(function (t) {
      svg.appendChild(el('line', { x1: X(t[0]), x2: X(t[0]), y1: map ? T + ph - 4 : T, y2: T + ph, 'class': map ? 'waxis' : 'wgrid' }));
      svg.appendChild(richSvg({ x: X(t[0]), y: T + ph + 19, 'class': 'wtick', 'text-anchor': 'middle' }, t[1]));
    });
    yt.forEach(function (t) {
      svg.appendChild(el('line', { x1: L, x2: map ? L + 4 : L + pw, y1: Y(t[0]), y2: Y(t[0]), 'class': map ? 'waxis' : 'wgrid' }));
      svg.appendChild(richSvg({ x: L - 6, y: Y(t[0]) + 4.5, 'class': 'wtick', 'text-anchor': 'end' }, t[1]));
    });
    if (!map && xl[0] < 0 && xl[1] > 0) svg.appendChild(el('line', { x1: X(0), x2: X(0), y1: T, y2: T + ph, 'class': 'waxis' }));
    if (!map && yl[0] < 0 && yl[1] > 0) svg.appendChild(el('line', { x1: L, x2: L + pw, y1: Y(0), y2: Y(0), 'class': 'waxis' }));
    var g = el('g', { 'clip-path': 'url(#' + cid + ')' });
    // The lines with one color value per point are drawn as one path per color, 13 colors, with the edges on top.
    // One element per segment would be thousands of them at each move of a slider.
    var NB = 13, bins = [], anyc = false;
    for (var b = 0; b < NB; b++) bins.push('');
    (P.series || []).forEach(function (s) {
      if (!s.c) return;
      anyc = true;
      var v0 = key ? key.vmin : -1, v1 = key ? key.vmax : 1, last = -1;
      for (var i = 0; i + 1 < s.x.length; i++) {
        if ((s.y[i] < yl[0] && s.y[i + 1] < yl[0]) || (s.y[i] > yl[1] && s.y[i + 1] > yl[1])) { last = -1; continue; }
        var q = Math.round((NB - 1) * Math.max(0, Math.min(1, ((s.c[i] + s.c[i + 1]) / 2 - v0) / (v1 - v0))));
        bins[q] += (q === last ? '' : 'M' + X(s.x[i]).toFixed(1) + ' ' + Y(s.y[i]).toFixed(1)) +
                   'L' + X(s.x[i + 1]).toFixed(1) + ' ' + Y(s.y[i + 1]).toFixed(1);
        last = q;
      }
    });
    if (anyc) {
      var ccol = scale(key ? key.cmap : 'edge'), mid = (NB - 1) / 2;
      bins.map(function (d, q) { return [d, q]; }).sort(function (a, b) { return Math.abs(a[1] - mid) - Math.abs(b[1] - mid); })
        .forEach(function (o) { if (o[0]) g.appendChild(el('path', { d: o[0], 'class': 'wline thin', stroke: css(ccol(o[1] / (NB - 1))) })); });
    }
    (P.series || []).forEach(function (s) {
      if (s.c) return;
      var col = 'var(--w' + (s.color || 0) + ')', kind = s.kind || 'line';
      if (kind !== 'points') {
        var d = '';
        for (var i = 0; i < s.x.length; i++) d += (i ? 'L' : 'M') + X(s.x[i]).toFixed(1) + ' ' + Y(s.y[i]).toFixed(1);
        var path = el('path', { d: d, 'class': 'wline' + (kind === 'dash' ? ' dash' : ''), stroke: col });
        g.appendChild(path);
      }
      if (kind === 'points' || kind === 'both') {
        var r = kind === 'both' ? 2.2 : 2.8;
        for (var j = 0; j < s.x.length; j++)
          g.appendChild(el('circle', { cx: X(s.x[j]).toFixed(1), cy: Y(s.y[j]).toFixed(1), r: r, fill: col }));
      }
    });
    svg.appendChild(g);
    (P.marks || []).forEach(function (m) {           // over the frame, so that a ring at the border is not cut
      var far = 1e-6, fx = (m.x - xl[0]) / (xl[1] - xl[0]), fy = (m.y - yl[0]) / (yl[1] - yl[0]);
      if (fx < -far || fx > 1 + far || fy < -far || fy > 1 + far) return;
      if (map) svg.appendChild(el('circle', { cx: X(m.x), cy: Y(m.y), r: 7, 'class': 'wmark halo' }));
      svg.appendChild(el('circle', { cx: X(m.x), cy: Y(m.y), r: map ? 7 : 5.5, 'class': 'wmark' }));
    });
    legend.forEach(function (l) {
      var ly = T + ph + 64 + 20 * l.row;
      if (l.kind !== 'points') svg.appendChild(el('line', { x1: l.x, x2: l.x + 18, y1: ly - 4, y2: ly - 4, stroke: l.col,
                                                            'class': 'wline' + (l.kind === 'dash' ? ' dash' : '') }));
      if (l.kind === 'points' || l.kind === 'both') svg.appendChild(el('circle', { cx: l.x + 9, cy: ly - 4, r: 2.8, fill: l.col }));
      svg.appendChild(richSvg({ x: l.x + 24, y: ly, 'class': 'wleg' }, l.label));
    });
    if (key) {                                       // the color scale, under the legend, with its names
      var kw = Math.min(pw, 260), kx = L + (pw - kw) / 2, ky = T + ph + 52 + legH, kc = scale(key.cmap), n = 40;
      for (var q = 0; q < n; q++) svg.appendChild(el('rect', { x: kx + kw * q / n, y: ky, width: kw / n + 0.5, height: 9,
                                                               fill: css(kc((q + 0.5) / n)) }));
      svg.appendChild(el('rect', { x: kx, y: ky, width: kw, height: 9, 'class': 'wframe over' }));
      key.ticks.forEach(function (t) {
        var f = (t[0] - key.vmin) / (key.vmax - key.vmin), half = widthOf(t[1], 'wtick') / 2;
        var tx = Math.max(half + 2, Math.min(W - half - 2, kx + kw * f));
        svg.appendChild(richSvg({ x: tx, y: ky + 25, 'class': 'wtick', 'text-anchor': 'middle' }, t[1]));
      });
    }
    svg._at = function (px, py) {                    // from a point of the picture to the axes, for a tap on a map
      if (px < L || px > L + pw || py < T || py > T + ph) return null;
      return [xl[0] + (px - L) / pw * (xl[1] - xl[0]), yl[1] - (py - T) / ph * (yl[1] - yl[0])];
    };
    if (P.title) svg.appendChild(richSvg({ x: Math.max(2, Math.min(L, W - 4 - widthOf(P.title, 'wtitle'))), y: 19, 'class': 'wtitle' }, P.title));
    if (P.xlabel) svg.appendChild(richSvg({ x: L + pw / 2, y: T + ph + 39, 'class': 'wlabel', 'text-anchor': 'middle' }, P.xlabel));
    if (P.ylabel) svg.appendChild(richSvg({ x: 17, y: T + ph / 2, 'class': 'wlabel', 'text-anchor': 'middle',
                                            transform: 'rotate(-90 17 ' + (T + ph / 2) + ')' }, P.ylabel));
    return svg;
  }

  // ----- one widget -----
  function initWidget(root) {
    var id = root.getAttribute('data-widget');
    // The first paragraph of the block stays above the sliders. The other ones go to a fold below the plots.
    var more = document.createElement('details'), ps = Array.prototype.filter.call(root.children, function (c) { return c.tagName === 'P'; });
    more.className = 'widget-code widget-more';
    more.innerHTML = '<summary>More about this plot</summary>';
    ps.slice(1).forEach(function (q) { more.appendChild(q); });
    var box = document.createElement('div');
    box.className = 'widget-ui';
    root.appendChild(box);
    var controls = document.createElement('div'); controls.className = 'widget-controls';
    var plots = document.createElement('div'); plots.className = 'widget-plots';
    var readout = document.createElement('p'); readout.className = 'widget-text';
    readout.setAttribute('role', 'status'); readout.setAttribute('aria-live', 'polite');
    var actions = document.createElement('div'); actions.className = 'widget-actions';
    var live = document.createElement('button'); live.type = 'button'; live.className = 'widget-live'; live.hidden = true;
    var say = document.createElement('span'); say.className = 'widget-status';
    var code = document.createElement('details'); code.className = 'widget-code';
    code.innerHTML = '<summary>Show the Python code</summary><pre><code></code></pre>';
    actions.appendChild(live); actions.appendChild(say);
    box.appendChild(controls); box.appendChild(plots); box.appendChild(readout); box.appendChild(actions);
    if (ps.length > 1) box.appendChild(more);
    box.appendChild(code);
    plots.textContent = 'Loading the curves.';

    var shown = null, shownW = 0;                    // the result on the screen and the width it was drawn for
    var data = null, meta = null, liveReady = false, seq = 0, timer = null, srcText = null;
    var inputs = [], outputs = [];

    // A slider with a list of values moves over the index of the list.
    function val(p, k) { var v = parseFloat(inputs[k].value); return p.values ? p.values[Math.round(v)] : v; }
    function values() { return meta.params.map(val); }
    function key() {
      return meta.params.map(function (p, k) {
        return p.values ? Math.round(parseFloat(inputs[k].value)) : Math.round((parseFloat(inputs[k].value) - p.min) / p.step);
      }).join(',');
    }
    function show(res) {
      shown = res;
      draw();
      richHtml(readout, res.text || '');
    }
    function draw() {                                // two panels side by side when each one gets 300 px, else one per row
      var avail = shownW = plots.clientWidth || 340, n = shown.panels.length + (data.map ? 1 : 0);
      var W = n > 1 && avail >= 608 ? Math.floor((avail - 8 * (n - 1)) / n) : Math.min(avail, 560);
      plots.textContent = '';
      shown.panels.forEach(function (P) { plots.appendChild(drawPanel(P, W)); });
      if (data.map) plots.appendChild(phaseMap(W));
    }
    // The heat map of META["map"], one number per value of the two sliders, with a ring at the present values. A tap
    // or a click on it moves the sliders there, which is easier on a phone than two sliders.
    function phaseMap(W) {
      var m = meta.map, names = meta.params.map(function (p) { return p.name; });
      var ix = names.indexOf(m.x), iy = names.indexOf(m.y), px = meta.params[ix], py = meta.params[iy], v = values(), fine = m.fine || 1;
      var svg = drawPanel({ title: m.title, xlabel: m.xlabel, ylabel: m.ylabel,
        xlim: [px.min - px.step / 2 / fine, px.max + px.step / 2 / fine], ylim: [py.min - py.step / 2 / fine, py.max + py.step / 2 / fine],
        map: { z: data.map, x: [px.min, px.max], y: [py.min, py.max], vmin: m.vmin, vmax: m.vmax, cmap: m.cmap },
        key: { cmap: m.cmap, vmin: m.vmin, vmax: m.vmax, ticks: m.key }, marks: [{ x: v[ix], y: v[iy] }] }, W);
      svg.classList.add('wtap');
      svg.addEventListener('click', function (e) {
        var r = svg.getBoundingClientRect(), at = svg._at((e.clientX - r.left) * W / r.width, (e.clientY - r.top) * W / r.width);
        if (!at) return;
        [[ix, px, at[0]], [iy, py, at[1]]].forEach(function (a) {
          var k = Math.round((a[2] - a[1].min) / a[1].step), kmax = Math.round((a[1].max - a[1].min) / a[1].step);
          inputs[a[0]].value = a[1].min + Math.max(0, Math.min(kmax, k)) * a[1].step;
        });
        refresh();
      });
      return svg;
    }
    if (window.matchMedia) {                         // the maps are painted with the colors of the theme
      var dark = window.matchMedia('(prefers-color-scheme: dark)'), again = function () { if (shown) draw(); };
      if (dark.addEventListener) dark.addEventListener('change', again);
    }
    if ('ResizeObserver' in window) new ResizeObserver(function () {
      if (shown && plots.clientWidth && plots.clientWidth !== shownW) draw();
    }).observe(plots);
    function refresh() {
      meta.params.forEach(function (p, k) { outputs[k].textContent = val(p, k).toFixed(p.fmt).replace('-', '\u2212'); });
      if (liveReady) {
        var mine = ++seq, par = {};
        meta.params.forEach(function (p, k) { par[p.name] = val(p, k); });
        clearTimeout(timer);
        timer = setTimeout(function () {
          try {
            var res = JSON.parse(window.__aqmPy.globals.get('_w_run')(id, JSON.stringify(par)));
            if (mine === seq) show(res);
          } catch (e) { say.textContent = 'The live run failed (' + e.message.trim().split('\n').slice(-1)[0] + '). Back to the precomputed curves.'; goOffline(); }
        }, 60);
        return;
      }
      var r = data.grid[key()];
      if (r) show(data.pool ? unpack(data, r) : r);
      else readout.textContent = 'This point is not computed yet.';
    }
    function goOffline() {
      liveReady = false;
      meta.params.forEach(function (p, k) { inputs[k].step = p.values ? 1 : p.step; });
      live.disabled = false; live.textContent = 'Run live in the browser';
      refresh();
    }
    function build() {
      meta.params.forEach(function (p, k) {
        var row = document.createElement('label'); row.className = 'widget-row';
        var name = document.createElement('span'); name.className = 'widget-name'; richHtml(name, p.label);
        var inp = document.createElement('input');
        inp.type = 'range';
        if (p.values) { inp.min = 0; inp.max = p.values.length - 1; inp.step = 1; inp.value = p.values.indexOf(p.value); }
        else { inp.min = p.min; inp.max = p.max; inp.step = p.step; inp.value = p.value; }
        var out = document.createElement('output'); out.className = 'widget-value';
        inp.addEventListener('input', refresh);
        row.appendChild(name); row.appendChild(inp); row.appendChild(out);
        controls.appendChild(row);
        inputs.push(inp); outputs.push(out);
      });
      var seconds = meta.pyqula ? 25 : 8;
      live.hidden = false; live.textContent = 'Run live in the browser';
      live.title = 'Loads Python (Pyodide) from the CDN, about ' + seconds + ' s the first time';
      say.textContent = data.map ? 'A tap on the map moves the sliders.' : '';
      if (meta.live === false) {                     // a calculation that does not run in the browser
        live.hidden = true;
      }
      if (meta.partial) say.textContent = 'Preview, with ' + meta.partial[0] + ' of ' + meta.partial[1] + ' points computed.';
      live.addEventListener('click', function () {
        live.disabled = true;
        preparePython(meta, function (m) { say.textContent = m + '.'; }).then(async function (py) {
          window.__aqmPy = py;
          say.textContent = 'Running the code once.';
          py.globals.get('_w_load')(id, srcText);
          var par = {};
          meta.params.forEach(function (p, k) { par[p.name] = val(p, k); });
          py.globals.get('_w_run')(id, JSON.stringify(par));
          liveReady = true;
          meta.params.forEach(function (p, k) { if (!p.values && p.step < 1) inputs[k].step = p.step / 5; });
          live.textContent = 'Live: Python runs in your browser';
          say.textContent = 'Any value of the sliders is computed with the code below.';
          refresh();
        }).catch(function (e) {
          say.textContent = navigator.onLine === false
            ? 'The live run needs an internet connection, since Python is loaded from the CDN. The precomputed curves still work.'
            : 'Python could not start here (' + (e && e.message ? e.message.trim().split('\n').slice(-1)[0] : e) +
              '). The precomputed curves still work.';
          live.disabled = false;
        });
      });
      code.addEventListener('toggle', function () {
        if (!code.open || code.getAttribute('data-done')) return;
        code.querySelector('code').textContent = srcText;
        code.setAttribute('data-done', '1');
      });
      refresh();
    }
    function start() {
      // widgets/ID.js puts the data and the code in window.__aqmWidgets[ID]. A script tag also loads when the page
      // is opened from a file, where fetch() of a neighbor file is refused.
      loadScript(BASE + 'widgets/' + id + '.js').then(function () {
        var w = window.__aqmWidgets[id];
        data = w.data; meta = data.meta; srcText = w.src; build();
      }).catch(function () {
        plots.textContent = 'The data of this widget could not be loaded.';
      });
    }
    if ('IntersectionObserver' in window) {
      var io = new IntersectionObserver(function (es) {
        if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); start(); }
      }, { rootMargin: '400px' });
      io.observe(root);
    } else start();
  }

  function init() {
    document.querySelectorAll('.quiz').forEach(initQuiz);
    document.querySelectorAll('.widget[data-widget]').forEach(initWidget);
  }
  // On paper every fold is open. The folds that the reader had closed are closed again after printing.
  var folded = [];
  window.addEventListener('beforeprint', function () {
    folded = Array.prototype.filter.call(document.querySelectorAll('details'), function (d) { return !d.open; });
    folded.forEach(function (d) { d.open = true; });
  });
  window.addEventListener('afterprint', function () {
    folded.forEach(function (d) { d.open = false; });
    folded = [];
  });

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
