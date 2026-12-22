#!/usr/bin/env python3
"""Find broken internal file references in this repository's Markdown (standard library only).

Checks, outside code fences:
  - relative Markdown links  [text](path): the file must exist
  - URLs of this repository (github.com/dwg7/miso/blob|tree|raw/main/..., raw.githubusercontent.com/...):
    the file must exist
  - repository paths written in backticks (examples/..., scripts/..., .github/..., or a root file
    such as `CONCEPT.md`): reported only if the path EXISTED in this repository's history and is
    gone now, i.e. it was renamed or deleted. Planned files and files of other repositories were
    never here, so they are not reported.

A reference that is kept on purpose although the file is gone (an old name kept as a record) is
listed in scripts/link-allowlist.txt, one path per line, with a comment saying why.
Needs the full history (in CI: fetch-depth 0).

Usage:  python3 scripts/check_links.py          (run from anywhere; the repository root is
                                                  the parent of scripts/)
Exit status 1 if a reference is broken.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
MDLINK = re.compile(r'\]\(([^)\s]+)\)')
BACKTICK = re.compile(r'`((?:examples|scripts|\.github)/[\w./\-]+|[A-Z][A-Z0-9\-]*\.md)`')
REPOURL = re.compile(r'(?:github\.com/dwg7/(?:miso|kcaim)/(?:blob|tree|raw)/[\w.\-]+/|raw\.githubusercontent\.com/dwg7/(?:miso|kcaim)/[\w.\-]+/)([\w./\-]+)')


def tracked_markdown():
    out = subprocess.run(['git', 'ls-files', '*.md'], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    return [p for p in out.split('\n') if p]


def history_paths():
    out = subprocess.run(['git', 'log', '--all', '--name-only', '--format='], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout
    return {p for p in out.split('\n') if p}


def load_allowlist():
    allow = set()
    path = os.path.join(ROOT, 'scripts', 'link-allowlist.txt')
    if os.path.exists(path):
        for ln in open(path, encoding='utf-8'):
            ln = ln.split('#', 1)[0].strip()
            if ln:
                allow.add(ln)
    return allow


def lines_outside_fences(text):
    fence = None
    for n, ln in enumerate(text.split('\n'), 1):
        m = FENCE.match(ln)
        if m:
            marker, rest = m.groups()
            if fence is None and not (marker[0] == '`' and '`' in rest):
                fence = (marker[0], len(marker))
                continue
            if fence and marker[0] == fence[0] and len(marker) >= fence[1] and not rest.strip():
                fence = None
                continue
        if fence is None:
            yield n, ln


def clean(ref):
    ref = ref.split('#', 1)[0].split('?', 1)[0]
    ref = re.sub(r':\d+$', '', ref)
    return ref.rstrip('.,;:)')


def main():
    allow = load_allowlist()
    ever = history_paths()
    problems = []
    for rel in tracked_markdown():
        base = os.path.dirname(rel)
        text = open(os.path.join(ROOT, rel), encoding='utf-8').read()
        for n, ln in lines_outside_fences(text):
            cands, soft = [], []
            for m in MDLINK.finditer(ln):
                ref = m.group(1)
                if re.match(r'^[a-z][a-z0-9+.\-]*:', ref) or ref.startswith('#'):
                    continue
                cands.append(os.path.normpath(os.path.join(base, clean(ref))))
            for m in BACKTICK.finditer(ln):
                soft.append(os.path.normpath(clean(m.group(1))))
            for m in REPOURL.finditer(ln):
                cands.append(os.path.normpath(clean(m.group(1))))
            for c in cands + [x for x in soft if x in ever]:
                if c in ('', '.') or c in allow:
                    continue
                if not os.path.exists(os.path.join(ROOT, c)):
                    problems.append('%s:%d: %s does not exist' % (rel, n, c))
    for p in problems:
        print('BROKEN', p)
    print('%d broken reference(s)' % len(problems))
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
