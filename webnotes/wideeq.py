"""Lists the display equations that are wider than the column and are cut behind a scroll bar on a desktop screen.

    python3 webnotes/wideeq.py BUILD_DIR [--session N ...] [--width 1200] [--jobs 5]

BUILD_DIR is the folder of a private build (build.py --out BUILD_DIR). One headless Chrome per session loads its pages in a
frame of the given width, opens the folds, waits for MathJax and compares the width of each display with the block that
scrolls. A numbered equation scrolls in the block around the MathJax container and an unnumbered one in the container, so
all the blocks up to the page are looked at. An equation that is listed is broken into lines with aligned inside the same
$$...\\tag{}$$, with no change of a symbol. The recall boxes and the quizzes take their copy from the page of the equation.
On a phone a wide equation still scrolls, which is intended. The exit code is 1 when an equation is cut.
"""
import argparse
import concurrent.futures
import glob
import html
import json
import os
import re
import subprocess
import sys
import tempfile

JS = '''<!doctype html><body><pre id=o></pre><iframe id=f style="width:%dpx;height:900px;border:0"></iframe><script>
const P=%s,out=[];const sl=t=>new Promise(r=>setTimeout(r,t));
(async()=>{for(const p of P){const f=document.getElementById('f');await new Promise(r=>{f.onload=r;f.src=p});
const w=f.contentWindow,d=w.document;for(let i=0;i<200&&!(w.MathJax&&w.MathJax.startup&&w.MathJax.startup.promise);i++)await sl(50);
try{await w.MathJax.startup.promise}catch(e){out.push([p,'ERR',''+e])}
d.querySelectorAll('details').forEach(e=>e.open=true);
try{const n=[...d.querySelectorAll('details')];if(n.length)await w.MathJax.typesetPromise(n)}catch(e){}
await sl(50);let n=0;d.querySelectorAll('mjx-container[display="true"]').forEach(m=>{n++;let e=null;for(let k=m;k&&k!==d.body;k=k.parentElement){if(/auto|scroll/.test(w.getComputedStyle(k).overflowX)&&(!e||k.scrollWidth-k.clientWidth>e.scrollWidth-e.clientWidth))e=k}
if(e&&e!==d.body&&e.clientWidth>0&&e.scrollWidth-e.clientWidth>0){const b=m.closest('.quiz,.recall,.keybox,.fold-details,.problem,.lab');
const a=m.querySelector('mjx-assistive-mml');out.push([p,e.scrollWidth-e.clientWidth,e.clientWidth,b?b.className:'text',(a?a.textContent:'').replace(/\\s+/g,' ').slice(0,70)])}});out.push([p,'N',n])}
document.getElementById('o').textContent=JSON.stringify(out);document.body.id='done'})()</script>'''


def measure(root, n, width):
    pages = [os.path.relpath(p, root) for p in sorted(glob.glob(f'{root}/session{n}/*.html'))
             if 'http-equiv="refresh"' not in open(p, encoding='utf-8').read(3000)]
    wrapper = os.path.join(root, f'_wideeq{n}.html')
    with open(wrapper, 'w', encoding='utf-8') as f:
        f.write(JS % (width, json.dumps(pages)))
    try:
        with tempfile.TemporaryDirectory() as profile:
            dom = subprocess.run(
                ['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--allow-file-access-from-files',
                 f'--user-data-dir={profile}', '--window-size=1400,1000', '--virtual-time-budget=600000', '--dump-dom',
                 'file://' + wrapper], capture_output=True, text=True, timeout=300).stdout
    finally:
        os.remove(wrapper)
    m = re.search(r'<pre id="o">(.*?)</pre>', dom, re.S)
    return len(pages), json.loads(html.unescape(m.group(1))) if m and m.group(1) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('build')
    ap.add_argument('--session', type=int, nargs='*', default=list(range(1, 11)))
    ap.add_argument('--width', type=int, default=1200)
    ap.add_argument('--jobs', type=int, default=5)
    a = ap.parse_args()
    root = os.path.abspath(a.build)
    bad = 0
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as pool:
        for n, (pages, rows) in zip(a.session, pool.map(lambda n: measure(root, n, a.width), a.session)):
            if rows is None:
                print(f'session {n}: NOT MEASURED')
                bad += 1
                continue
            total = sum(r[2] for r in rows if r[1] == 'N')
            cut = [r for r in rows if r[1] != 'N']
            bad += len(cut)
            print(f'session {n}: {pages} pages, {total} displays, {len(cut)} cut')
            for r in cut:
                print(f'  {r[0]}: {r[1]} px over {r[2]} in {r[3]}: {r[4]}' if r[1] != 'ERR' else f'  {r[0]}: {r[2]}')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
