#!/usr/bin/env python3
"""wdiff-lite: word-level diff between two files (stand-in for GNU wdiff).

Usage: python3 wdiff.py file1 file2
Shows which words were added/removed/changed using <<< >>> markers.
"""
import sys
import re
import difflib


def words(text):
    """Split text into words, keeping whitespace/newlines as separators."""
    return re.findall(r'\S+|\s+', text)


def main():
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} file1 file2", file=sys.stderr)
        sys.exit(2)

    f1, f2 = sys.argv[1], sys.argv[2]

    with open(f1, 'r', encoding='utf-8', errors='replace') as fh:
        t1 = fh.read()
    with open(f2, 'r', encoding='utf-8', errors='replace') as fh:
        t2 = fh.read()

    w1 = words(t1)
    w2 = words(t2)

    sm = difflib.SequenceMatcher(a=w1, b=w2, autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            out.append(''.join(w1[i1:i2]))
        elif tag == 'delete':
            out.append('[-' + ''.join(w1[i1:i2]) + '-]')
        elif tag == 'insert':
            out.append('{+' + ''.join(w2[j1:j2]) + '+}')
        elif tag == 'replace':
            out.append('[-' + ''.join(w1[i1:i2]) + '-]{+' + ''.join(w2[j1:j2]) + '+}')
    sys.stdout.write(''.join(out))


if __name__ == '__main__':
    main()
