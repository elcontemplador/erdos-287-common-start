// Standalone Node verifier. No generator imports or external packages.
"use strict";
const fs = require("node:fs");
const assert = require("node:assert/strict");
const path = require("node:path");
const primes = new Set();
const sieve = new Uint8Array(6001);
const tests = [];
for (let p = 2; p <= 6000; ++p) {
  if (sieve[p]) continue;
  for (let d = p*p; d <= 6000; d += p) sieve[d] = 1;
  primes.add(p);
  if (p > 4000) tests.push(BigInt(p));
}
function gcd(a,b) { return b ? gcd(b,a%b) : a; }
function checkGroup(p, ks) {
  assert(primes.has(p) && ks.length > 0 && ks.length <= 12);
  // Use products of all OTHER cofactors instead of inverses.
  const coeff = ks.map((_,i) => ks.reduce((v,k,j) => i===j ? v : v*k%p, 1));
  const seen = new Set();
  for (let mask=0; mask < 2**ks.length; ++mask) {
    let value = 0;
    for (let i=0; i<ks.length; ++i) if ((mask>>i)&1) value += coeff[i];
    assert(!seen.has(value%p), "residue collision");
    seen.add(value%p);
  }
}
function count(width, start, required) {
  // States after each position: present, absent. Both endpoints required.
  let present = 1n, absent = 0n;
  for (let i=1; i<=width; ++i)
    [present, absent] = [present+absent, required.has(start+i) ? 0n : present];
  return present;
}
checkGroup(7,[1,2]);
assert.throws(()=>checkGroup(7,[1,6]), /collision/);
assert.equal(count(4,2,new Set()),5n);
assert.equal(count(4,2,new Set([3,4])),2n);
assert.equal(tests.length,233);
function verify(filename, testCount) {
  const data = JSON.parse(fs.readFileSync(path.join(__dirname, filename), "utf8"));
  const Q = tests.slice(0,testCount).reduce((a,b)=>a*b,1n);
  let next = 2, upper = 0n, min=2000, max=0;
  for (const [lo,hi,groups] of data) {
    assert(lo===next && Number.isInteger(hi) && hi>=lo && hi<=1331);
    next = hi+1;
    const marks = new Set(), used = new Set();
    let L = 1n;
    for (const [p,ks] of groups) {
      assert(!used.has(p) && primes.has(p) && p*p>lo+1999);
      used.add(p);
      for (const k of ks) {
        assert(Number.isInteger(k) && k>=1 && k*k<=lo+1999);
        const d = p*k;
        assert(d>hi && d<lo+2000 && !marks.has(d));
        marks.add(d);
        L = L/gcd(L,BigInt(d))*BigInt(d);
      }
      checkGroup(p,ks);
    }
    assert(Q > BigInt(marks.size)*L);
    min=Math.min(min,marks.size);
    max=Math.max(max,marks.size);
    for(let n=lo; n<=hi; ++n) upper += count(2000,n,marks);
  }
  assert.equal(next,1332);
  assert(upper>0n);
  console.log(filename, "1330 starts, marks per block:", min, "to", max);
  console.log("union numerator:", upper.toString());
  return upper;
}
const total=count(2000,2,new Set());
assert(primes.has(997) && primes.has(1993));
const full=verify("certificate.json",233);
assert(full*10n**113n<136n*total);
const partial=verify("majority.json",59);
// For 79 candidates, even the smallest possible sum of pair overlaps
// exceeds the budget. Any longer list would contain 79 candidates.
const pairs = x => x*(x-1)/2;
const u=Math.floor(79*117/233), v=79*117%233;
assert((233-v)*pairs(u)+v*pairs(u+1)>58*pairs(79));
assert(partial*78n*10n**62n<3n*total);
console.log("pattern count:", total.toString());
console.log("PASS. All 233: <1.36e-111. At least 117: <3e-62.");
