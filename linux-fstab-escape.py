#!/usr/bin/env python3
"""Escape spaces and tabs in a Linux fstab mount path"""
import sys
path = sys.argv[1] if len(sys.argv)>1 else sys.stdin.readline().rstrip('\n')
if not path.startswith('/') or '\n' in path:
    sys.exit('Provide one absolute path')
print(path.replace('\\',r'\134').replace(' ',r'\040').replace('\t',r'\011'))
