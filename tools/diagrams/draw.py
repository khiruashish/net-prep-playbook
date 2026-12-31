#!/usr/bin/env python3
"""Draw the pictures in assets/diagrams again:  python3 tools/diagrams/draw.py
The logic circuits are checked against their truth tables before they are saved."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('circuits.py').read())
exec(open('others.py').read())
exec(open('practice.py').read())
for d in D.all: d.save()
print(len(D.all), 'diagrams drawn')
