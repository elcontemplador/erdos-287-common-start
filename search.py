"""Generate a small, deterministic, integer-only certificate for width 2000."""
import json
from math import isqrt, lcm, prod
from pathlib import Path


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def select(p, low, high):
    # Keep a cofactor if adding its reciprocal doubles the residue set.
    residues = {0}
    chosen = []
    for k in range((low + p - 1) // p, high // p + 1):
        shifted = {(r + pow(k, -1, p)) % p for r in residues}
        if residues.isdisjoint(shifted):
            chosen.append(k)
            residues.update(shifted)
    return chosen


def paths(distance):
    # Count compositions of distance into parts 1 and 2.
    a, b = 1, 1
    for _ in range(distance):
        a, b = b, a + b
    return a


def generate(tests, hits, filename):
    primes = [p for p in range(4001, 6001) if prime(p)]
    assert len(primes) == 233 and 1 <= tests <= hits <= 233
    q = prod(primes[:tests])
    blocks = []
    total = 0
    for lo in range(2, 1332, 70):
        hi = min(1331, lo + 69)
        end = lo + 1999
        candidates = []
        for p in range(isqrt(end) + 1, end + 1):
            if prime(p):
                ks = select(p, hi + 1, end)
                if ks:
                    candidates.append((p, ks))
        groups, marks, den = [], [], 1
        for p, ks in sorted(candidates, key=lambda pair: (-len(pair[1]), pair[0])):
            new = [p * k for k in ks]
            updated = lcm(den, *new)
            if updated * 2000 < q:
                den = updated
                groups.append([p, ks])
                marks.extend(new)
        marks.sort()
        inside = prod(paths(b - a) for a, b in zip(marks, marks[1:]))
        total += inside * sum(paths(marks[0] - n) * paths(n + 2000 - marks[-1])
                              for n in range(lo, hi + 1))
        blocks.append([lo, hi, groups])
        print(lo, hi, len(groups), len(marks))
    dest = Path(__file__).with_name(filename)
    dest.write_text('[\n' + ',\n'.join(json.dumps(b) for b in blocks) + '\n]\n',
                    encoding='ascii')
    print('union numerator:', total)
    print('pattern count:', paths(2000))
    overlap = tests - 1
    excess = hits**2 - len(primes) * overlap
    assert excess > 0
    cap = len(primes) * (hits - overlap) // excess
    print('list size bound:', cap)
    num = total * cap
    den = paths(2000)
    print('hits required:', hits, 'exponent:', len(str((den - 1) // num)) - 1)
    return num, den


if __name__ == '__main__':
    a, b = generate(233, 233, 'certificate.json')
    assert 10**113 * a < 136 * b
    a, b = generate(59, 117, 'majority.json')
    assert 10**62 * a < 3 * b
