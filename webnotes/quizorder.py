"""Puts the correct option of the quizzes at A, B and C equally often.

    python3 webnotes/quizorder.py            # counts, writes nothing
    python3 webnotes/quizorder.py --write    # moves the correct option of each quiz

The positions of a session are dealt from a balanced list with a fixed seed per session, so a second run with the same
quizzes changes nothing. Only the correct option moves, the two wrong ones keep their order, and every option block
(the option with its feedback and its figure) stays the same text. A text of a quiz therefore never says "the first
option" or lists the options in their order.
"""
import collections
import glob
import os
import random
import re
import sys

PAGES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pages')
QUIZ = re.compile(r'^::: quiz\n(.*?)^:::[ ]*$', re.S | re.M)


def split(body):
    """The question, the list of option blocks and the text after the options."""
    starts = [m.start() for m in re.finditer(r'^- \[[ x]\] ', body, re.M)]
    if not starts:
        return None
    end = len(body)
    for m in re.finditer(r'\n\n(?=[^ \n])', body[starts[-1]:]):
        end = starts[-1] + m.end()
        break
    cuts = starts + [end]
    return body[:starts[0]], [body[a:b].strip('\n') for a, b in zip(cuts, cuts[1:])], body[end:]


def main(write):
    total = collections.Counter()
    for sdir in sorted(glob.glob(os.path.join(PAGES, 'session*'))):
        files = {f: open(f, encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(sdir, '*.md')))}
        n = sum(len(QUIZ.findall(t)) for t in files.values())
        deal = [i % 3 for i in range(n)]
        random.Random(os.path.basename(sdir)).shuffle(deal)
        deal = iter(deal)
        count = collections.Counter()

        def move(m):
            target = next(deal)
            parts = split(m.group(1))
            if parts is None or len(parts[1]) != 3:
                return m.group(0)
            question, options, rest = parts
            right = [o for o in options if o.startswith('- [x]')]
            if len(right) != 1:
                return m.group(0)
            new = options
            if write:
                new = [o for o in options if o is not right[0]]
                new.insert(target, right[0])
                assert sorted(new) == sorted(options)
            count['ABC'[new.index(right[0])]] += 1
            body = question + '\n\n'.join(new) + '\n' + ('\n' + rest if rest.strip() else '')
            assert sorted(body.split()) == sorted(m.group(1).split())
            return '::: quiz\n' + body + ':::'

        for f, t in files.items():
            new = QUIZ.sub(move, t)
            if write and new != t:
                open(f, 'w', encoding='utf-8').write(new)
        total += count
        print(os.path.basename(sdir), ' '.join(f'{k} {count[k]}' for k in 'ABC'))
    print('all      ', ' '.join(f'{k} {total[k]}' for k in 'ABC'))


if __name__ == '__main__':
    main('--write' in sys.argv[1:])
