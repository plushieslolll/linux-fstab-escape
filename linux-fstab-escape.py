#!/usr/bin/env python3
"""Escape spaces and tabs in a Linux fstab mount path"""
import sys

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 linux-fstab-escape.py [PATH]")
    print(__doc__)
    print('Pass a quoted path or pipe a single line. Prints one escaped field without writing to /etc/fstab.')
    print('Example: python3 linux-fstab-escape.py "/mnt/My Drive"')
    sys.exit(0)

if len(sys.argv) == 3 and sys.argv[1] == "--":
    del sys.argv[1]

if len(sys.argv) > 2:
    sys.exit('Quote paths with spaces and pass one argument')
path = sys.argv[1] if len(sys.argv)>1 else sys.stdin.readline().rstrip('\n')
if not path.startswith('/') or any(c in path for c in '\n\r\0'):
    sys.exit('Provide one absolute path')
print(path.replace('\\',r'\134').replace(' ',r'\040').replace('\t',r'\011'))
