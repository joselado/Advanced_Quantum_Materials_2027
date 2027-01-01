"""Pictures of a widget in headless Chrome: python3 webnotes/widgets/shoot.py PAGE.html ID OUT [--width 1000] [--dark] --set v1,v2 ...

Opens the page of a private build from its file, moves the sliders of the widget ID to the values of each --set (the
start values with no --set), writes OUT_0.png, OUT_1.png, ... and prints for each one the readout, and at the end the
width of the page and the JavaScript errors. A width below 600 is a phone with a touch screen. Needs google-chrome and the
Python package websockets.
"""
import argparse
import asyncio
import base64
import json
import os
import shutil
import socket
import subprocess
import tempfile
import time
import urllib.request

import websockets


async def shoot(a):
    with socket.socket() as s:                         # a free port, so that several runs can go together
        s.bind(('127.0.0.1', 0))
        port = s.getsockname()[1]
    profile = tempfile.mkdtemp()
    chrome = subprocess.Popen(['google-chrome', '--headless=new', '--no-sandbox', '--hide-scrollbars',
                               f'--remote-debugging-port={port}', f'--user-data-dir={profile}', 'about:blank'],
                              stderr=subprocess.DEVNULL)
    try:
        for _ in range(100):
            try:
                tabs = json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json'))
                break
            except OSError:
                time.sleep(0.2)
        url = [t for t in tabs if t['type'] == 'page'][0]['webSocketDebuggerUrl']
        ws = await websockets.connect(url, max_size=None)
        n, errors = 0, []

        async def call(method, **params):
            nonlocal n
            n += 1
            mine = n
            await ws.send(json.dumps(dict(id=mine, method=method, params=params)))
            while True:
                r = json.loads(await ws.recv())
                if r.get('method') == 'Runtime.exceptionThrown':
                    d = r['params']['exceptionDetails']
                    errors.append(d.get('exception', {}).get('description', d.get('text', ''))[:300])
                if r.get('id') == mine:
                    return r.get('result', r)

        async def ev(js):
            r = await call('Runtime.evaluate', expression=js, awaitPromise=True, returnByValue=True)
            if 'exceptionDetails' in r:
                errors.append(str(r['exceptionDetails'].get('exception', {}).get('description'))[:300])
            return r.get('result', {}).get('value')

        phone = a.width < 600
        await call('Page.enable')
        await call('Runtime.enable')
        await call('Emulation.setDeviceMetricsOverride', width=a.width, height=900, deviceScaleFactor=2 if phone else 1, mobile=phone)
        if phone:
            await call('Emulation.setTouchEmulationEnabled', enabled=True)
        await call('Emulation.setEmulatedMedia', features=[dict(name='prefers-color-scheme', value='dark' if a.dark else 'light')])
        await call('Page.navigate', url='file://' + os.path.abspath(a.page))
        await asyncio.sleep(2)
        w = f"document.querySelector('[data-widget=\"{a.id}\"]')"
        for _ in range(80):                            # a busy computer needs more than the two seconds
            if await ev(f'!!{w}'):
                break
            await asyncio.sleep(0.25)
        await ev(w + '.scrollIntoView()')
        for _ in range(80):
            if await ev(f"!!{w}.querySelector('.widget-plots svg')"):
                break
            await asyncio.sleep(0.25)
        await asyncio.sleep(1)
        for k, s in enumerate(a.set or ['']):
            vals = [float(v) for v in s.split(',') if v]
            print(k, s, '|', await ev(f'''(() => {{
                const w = {w}, I = [...w.querySelectorAll('input')], P = window.__aqmWidgets['{a.id}'].data.meta.params;
                {json.dumps(vals)}.forEach((v, i) => {{ I[i].value = P[i].values ? P[i].values.indexOf(v) : v; }});
                I[0].dispatchEvent(new Event('input'));
                return w.querySelector('.widget-text').textContent; }})()'''))
            await asyncio.sleep(0.3)
            b = await ev(f'(() => {{ const r = {w}.getBoundingClientRect(); return [r.x + scrollX, r.y + scrollY, r.width, r.height]; }})()')
            c = await call('Page.captureScreenshot', captureBeyondViewport=True,
                           clip=dict(x=max(0, b[0] - 4), y=b[1] - 4, width=b[2] + 8, height=b[3] + 8, scale=1))
            with open(f'{a.out}_{k}.png', 'wb') as f:
                f.write(base64.b64decode(c['data']))
        print('page', await ev('document.documentElement.scrollWidth'), 'px wide in a window of', a.width, 'px, errors:', errors or 'none')
    finally:
        chrome.terminate()
        chrome.wait()
        shutil.rmtree(profile, ignore_errors=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('page')
    ap.add_argument('id')
    ap.add_argument('out')
    ap.add_argument('--width', type=int, default=1000)
    ap.add_argument('--dark', action='store_true')
    ap.add_argument('--set', action='append', metavar='V1,V2', help='as in --set=-0.3,0.1')
    asyncio.run(shoot(ap.parse_args()))
