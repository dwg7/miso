#!/usr/bin/env python3
"""Fail if a commit in a range uses the ID-less noreply address (standard library only).

`hfu@users.noreply.github.com` (without the numeric ID prefix) is tied to a different GitHub
account; commits with it are shown there as another person's. Use
`18297+hfu@users.noreply.github.com`. History before this check (4 early commits made on the
GitHub web UI) is left as it is.

Usage:  python3 scripts/check_authors.py <base> <head>      # commits in base..head
        python3 scripts/check_authors.py <head>             # that single commit
"""
import subprocess
import sys

BAD = 'hfu@users.noreply.github.com'


def main(argv):
    if len(argv) == 2:
        rng = ['%s..%s' % (argv[0], argv[1])]
    elif len(argv) == 1:
        rng = ['-1', argv[0]]
    else:
        print(__doc__)
        return 2
    out = subprocess.run(['git', 'log', '--format=%h %ae %ce'] + rng, capture_output=True, text=True, check=True).stdout
    bad = []
    for ln in out.split('\n'):
        if not ln:
            continue
        sha, author, committer = ln.split(' ')
        if author == BAD or committer == BAD:
            bad.append('%s author=%s committer=%s' % (sha, author, committer))
    for b in bad:
        print('BAD ADDRESS', b)
    print('%d commit(s) with the ID-less noreply address' % len(bad))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
