"""Extra checks. Run with Python 3 and Node.js, using only standard libraries."""
from bisect import bisect_right
from decimal import Decimal
from functools import cache
from itertools import combinations
import json
from math import comb, isqrt, lcm, prod
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


@cache
def ways(d):
    # Choose the locations of the twos among the d-j parts.
    return sum(comb(d-j, j) for j in range(d//2 + 1))


def count(length, required):
    points = [0, *sorted(required), length]
    return prod(ways(b-a) for a, b in zip(points, points[1:]))


def enumeration():
    cases = 0
    for s in range(1, 12):
        all_bits = range(1 << (s-1))
        valid = [bits for bits in all_bits if not (bits & (bits >> 1))]
        for mask in all_bits:
            forced = [i+1 for i in range(s-1) if mask & (1 << i)]
            assert count(s, forced) == sum(not (bits & mask) for bits in valid)
            cases += 1
    print("Exhaustive sets of required positions checked:", cases)


def check(name, k, cap):
    data = json.loads((ROOT / name).read_text())
    primes = [i for i in range(2, 6001) if all(i % j for j in range(2, isqrt(i)+1))]
    tests = primes[bisect_right(primes, 4000):]
    assert len(tests) == 233
    qmin = prod(tests[:k])
    starts, numerator, groups_checked, slack = [], 0, 0, qmin
    for low, high, groups in data:
        marks = sorted(p*j for p, ks in groups for j in ks)
        assert len(set(marks)) == len(marks)
        assert high < min(marks) and max(marks) < low+2000
        den = lcm(*marks)
        assert qmin > den*len(marks)
        slack = min(slack, qmin//(den*len(marks)))
        for p, ks in groups:
            assert p in primes
            # Recompute the actual surviving coefficients of the full LCM.
            nonzero = {d: (den//d) % p for d in marks if (den//d) % p}
            assert set(nonzero) == {p*j for j in ks}
            values = {sum(c) % p for r in range(len(ks)+1)
                      for c in combinations(nonzero.values(), r)}
            assert len(values) == 2**len(ks)
            groups_checked += 1
        for n in range(low, high+1):
            starts.append(n)
            numerator += count(2000, [d-n for d in marks])
    assert starts == list(range(2, 1332))
    print(name, "groups", groups_checked, "min floor ratio", slack,
          "bound", Decimal(cap*numerator) / Decimal(ways(2000)))
    return cap*numerator


def mutants():
    with tempfile.TemporaryDirectory() as work:
        target = Path(work)
        for file in ("verify.js", "certificate.json"):
            shutil.copyfile(ROOT / file, target / file)
        original = (ROOT / "majority.json").read_text()
        for kind in ("missing block", "repeated cofactor", "no marks", "wrong prime",
                     "insufficient product", "collision"):
            rows = json.loads(original)
            if kind == "missing block":
                rows.pop()
            elif kind == "repeated cofactor":
                ks = rows[0][2][0][1]
                ks.append(ks[0])
            elif kind == "no marks":
                rows[0][2] = []
            elif kind == "wrong prime":
                rows[0][2][0][0] = 100
            elif kind == "insufficient product":
                rows[0] = json.loads((ROOT / "certificate.json").read_text())[0]
            else:
                # 1/2 = 1/3 + 1/6. All three are in range for p=47.
                rows[0][2] = [[47, [2,3,6]]]
            (target / "majority.json").write_text(json.dumps(rows))
            run = subprocess.run(["node", "verify.js"], cwd=target, capture_output=True)
            assert run.returncode != 0 and b"AssertionError" in run.stderr, kind
            if kind == "collision":
                assert b"residue collision" in run.stderr
            print("Rejected:", kind)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    enumeration()
    assert 117**2 - 233*58 == 175
    assert (233*(117-58))//175 == 78
    assert check("certificate.json", 233, 1)*10**113 < 136*ways(2000)
    assert check("majority.json", 59, 78)*10**62 < 3*ways(2000)
    mutants()
