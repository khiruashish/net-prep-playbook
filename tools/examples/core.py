"""Shared helpers for the worked example sets. Every set has exactly 20 examples."""
import random, itertools, math
from fractions import Fraction as F
SETS = {}
def S(page, title, intro, items):
    items = list(items); assert len(items) == 20, (title, len(items)); assert len({q for q, a in items}) == 20, ('repeat', title)
    SETS.setdefault(page, []).append((title, intro, items))
def gen(seed, f, n=20):
    r = random.Random(seed); out = []; seen = set(); tries = 0
    while len(out) < n:
        tries += 1; assert tries < 200000, seed
        x = f(r)
        if x and x[0] not in seen: seen.add(x[0]); out.append(x)
    return out
def num(x, d=2):
    x = F(x).limit_denominator(10**9) if isinstance(x, float) else F(x)
    if x.denominator == 1: return f'{x.numerator:,}'.replace('-', '−')
    v = round(float(x), d); s = f'{v:,.{d}f}'.rstrip('0').rstrip('.')
    return s.replace('-', '−')
def fr(x):
    x = F(x); return str(x.numerator).replace('-', '−') if x.denominator == 1 else f'{x.numerator}/{x.denominator}'.replace('-', '−')
SUP = str.maketrans('0123456789-n', '⁰¹²³⁴⁵⁶⁷⁸⁹⁻ⁿ'); SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
def sup(x): return str(x).translate(SUP)
def sub(x): return str(x).translate(SUB)
def seq(x, s=', '): return s.join(str(i) for i in x)
def st(x): return '{' + seq(x) + '}' if x else '∅'
def table(head, rows): return '| ' + ' | '.join(map(str, head)) + ' |\n|' + '---|' * len(head) + '\n' + '\n'.join('| ' + ' | '.join(map(str, r)) + ' |' for r in rows)
