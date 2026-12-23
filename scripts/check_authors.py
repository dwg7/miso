#!/usr/bin/env python3
"""Fail if a commit in a range uses the ID-less noreply address (standard library only).

The owner's rule is to commit with `18297+hfu@users.noreply.github.com`, not with
`hfu@users.noreply.github.com` (without the numeric ID prefix), which has been shown as another
account's in the past. History before this check is left as it is.

Merge commits are not checked: a merge made with the GitHub web UI carries the ID-less address
(seen with the merge of pull request #2; GitHub's API linked that commit to `hfu`), and the
author cannot be chosen there. Squash and rebase merges on the web would still be reported.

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
    out = subprocess.run(['git', 'log', '--no-merges', '--format=%h %ae %ce'] + rng, capture_output=True, text=True, check=True).stdout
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
