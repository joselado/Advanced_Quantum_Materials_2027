"""The concept maps of the web notes as PDF, figures/pdf/sNN_map.pdf, for \\sessionmap of preamble.tex.

It runs the script of each map in webnotes/figures/sessionNN/ and saves the figure as PDF. The web notes split some
sections in parts, such as 3.10b, and the PDF does not, so the letter is removed from these numbers.
Run from anywhere with python3 lecture_notes/src/figures/session_maps.py.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WEB = os.path.join(HERE, '..', '..', '..', 'webnotes', 'figures')


def draw(n):
    sys.path.insert(0, WEB)
    import style
    folder = os.path.join(WEB, 'session%02d' % n)
    name = next(f for f in ('session_map.py', 'concept_map.py') if os.path.exists(os.path.join(folder, f)))
    path = os.path.join(folder, name)
    source = re.sub(r'(\d+\.\d+)[a-c]\b', r'\1', open(path, encoding='utf-8').read())
    out = os.path.join(HERE, 'pdf', 's%02d_map.pdf' % n)
    style.save = lambda fig, *a, **k: fig.savefig(out, bbox_inches='tight', pad_inches=0.02,
                                                  metadata={'CreationDate': None})
    exec(compile(source, path, 'exec'), {'__file__': path, '__name__': '__main__'})


if len(sys.argv) > 1:
    draw(int(sys.argv[1]))
else:                       # one process per map, since two helpers of the web notes have the same name
    for n in range(1, 11):
        subprocess.run([sys.executable, os.path.abspath(__file__), str(n)], check=True)
