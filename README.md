# A common-start sieve for Erdős problem 287

**elcontemplador · 26 December 2026 · Partial result, AI-assisted**

[Erdős problem 287](https://erdosproblemaday.com/problem/287) asks whether distinct integers $1<d_1<\cdots<d_k$ with $k\ge2$ and $\sum 1/d_j=1$ must have a consecutive gap at least three. This note studies a necessary test for a counterexample. **The existence question remains open.**

## What the bound measures

Choose $A$ uniformly from the subsets of $\{0,\ldots,s\}$ containing both endpoints and missing no two consecutive integers. Equivalently, choose a uniform composition of $s$ into ones and twos. Write $F_A(n)=\sum_{i\in A}1/(n+i)$. Before drawing $A$, specify for each allowed start $n$ an arbitrary vector $z_n$ with one residue for each prime $2s<q\le3s$. Success means that **one and the same** $n$ gives $F_A(n)\equiv z_{n,q}\pmod q$ for every such $q$. Each fraction is reduced using its denominator's modular inverse.

* **Majority and multiple starts.** Even if only **117 of 233 primes** must match at a single start, the probability for $s=2000$, $2\le n\le1331$ is below $3\cdot10^{-62}$. This also bounds the chance that two starts together cover every prime. [ROBUST.md](ROBUST.md) proves both statements and treats a growing number of starts for large widths.
* **All primes.** For $s=2000$ and $2\le n\le1331$, the probability of success for **any fixed prescription** is less than $1.36\cdot10^{-111}$. This strengthens the $10^{-20}$ modular upper bound in [Guillerblues, 21 December 2026](https://erdosproblemaday.com/submission/zjgd29) for exactly the same event. The number reported is an upper bound obtained by summing over starts.
* **General result.** For $2\le n\le\lfloor2s/3\rfloor$, the negative logarithm of the **maximum** success probability over prescriptions has order $\log S(s)$ as $s$ grows. Here $S(s)$ counts distinct rational subset sums of $1,1/2,\ldots,1/s$. The same order holds for arbitrary prescribed rational targets. See the [proof](THEOREM.md). The matching lower bound concerns a worst-case prescription, never a specified target such as 1.

These claims allow dependence of the targets on the start. The multiple-start extension limits the total number of different starts. None of the bounds estimates the probability that the conjecture is true.

## Why the modular version matters

An actual counterexample with width $s=d_k-d_1$ and start $n=d_1$ has $F_A(n)=1$. Integration gives $1\le\sum_{j=n}^{n+s}1/j<\log((n+s)/(n-1))$. Since $e>8/3$, this forces $5n<3s+8$, within the ranges above for $s\ge24$.

At width 2000 the rational target 1 is already easy to exclude. The range ends at most at 3331. The consecutive integers 1993 and 1994 are strictly interior for every allowed start. The prime 1993 has only one multiple in the possible range, so cannot occur in a sum equal to 1. For the prime 997, possible multiples have cofactors 1, 2, 3. Multiplication by $6\cdot997$ and reduction modulo 997 would require a nonempty subsum of 6, 3, 2 to vanish, which is impossible. Thus $1994=2\cdot997$ cannot occur either. Here reduction after multiplying cancels the prime in the affected denominators, and all other terms reduce to zero. This argument leaves **arbitrary modular prescriptions** untreated. We claim no new finite exclusion range for the original problem.

## Proof of the finite result

For a block of starts $u\le n\le v$, the certificate gives groups $(p,K_p)$ with distinct primes $p$. Mark denominators $D=\{pk:k\in K_p\}$, all in $[v+1,u+1999]$. Each $p>\sqrt{u+1999}$, and every cofactor is at most that square root. Thus a group prime divides just its own group and occurs to exponent one there.

1. For each group check that all subset sums of $1/k$ for $k\in K_p$ are distinct modulo $p$. The verifier multiplies by the product of the cofactors and enumerates every subset. This product is a unit modulo $p$.
2. Write $L=\operatorname{lcm}(D)$ and $Q=\prod_{4000<q\le6000,\ q\ \mathrm{prime}}q$. Check $Q>|D|L$. If two subsets of $D$ give equal reciprocal residue vectors, their difference multiplied by $L$ is an integer divisible by $Q$, with absolute value at most $|D|L$. It is zero. Reducing this equality modulo each $p$ cancels all other groups and leaves the within-group difference times the unit $L/p$. Step 1 forces identical subsets.
3. For fixed $n$, fill in all offsets $d-n$ with $d\in D$ in each successful pattern. This preserves admissibility and is injective on the successful patterns for that start. The image determines the unmarked part, which together with the target determines the marked residue vector. Step 2 recovers every marked bit.
4. Count the image from above by **all** patterns containing those marks. Write $T(0)=T(1)=1$ and $T(t)=T(t-1)+T(t-2)$ for $t\ge2$. With endpoints and marks in sorted denominator order $a_0=n<\cdots<a_m=n+2000$, the count is $\prod_{j=1}^m T(a_j-a_{j-1})$ by independent choices of compositions on the intervals. Sum this over all 1330 starts to get $U$. The integer comparison is $10^{113}U<136T(2000)$.

## Reproduce

From this directory, with standard Python 3.13 and Node.js (no packages or network needed):

~~~sh
node verify.js
python search.py
node verify.js
python audit.py
~~~

The first command checks the supplied [certificate](certificate.json). Each row stores the inclusive start limits and pairs of a prime and its cofactor list. The [generator](search.py) regenerates it greedily in 19 blocks of 70 starts. It uses trial division, modular inverses and the product formula. The [verifier](verify.js) uses a prime sieve, products with one factor removed, exhaustive subset enumeration within groups, and a separate recurrence tracking whether the previous offset was present or absent. It checks both positive and negative controls. Small integer operations in the verifier stay exact, with BigInt for large arithmetic.

The all-primes checks give 727 to 808 marks per block and $U/T(2000)\approx1.358514\cdot10^{-111}$. The second file [majority.json](majority.json) uses the 59 smallest test primes in the size check and a list-size bound of 78. No floating-point comparison is used for the bounds.

The [extra audit](audit.py) recomputes the coefficients after clearing the full least common multiple, counts by binomial coefficients, compares against all 2047 forced sets at widths 1 to 11, and tests six corrupted certificate variants in a temporary directory.

## Attribution and review

On 26 December 2026, [Erdős Problem a Day](https://erdosproblemaday.com/submission/f5chix) marked **the two finite probability bounds VERIFIED** at [commit 60fce78](https://github.com/elcontemplador/erdos-287-common-start/tree/60fce7860ed84fa91459a5e96a8be029d112ba4c). Its AI referee reran both checkers, tested the six corrupted certificates and independently rederived the list bound. The asymptotic arguments were read without a line-by-line check. This verdict concerns the sieve. Problem 287 remains open.

The common-start model and filling map come from [Guillerblues](https://erdosproblemaday.com/submission/zjgd29). Earlier pattern work includes [Ecam70](https://erdosproblemaday.com/submission/y4m3gx) and [David Pardal](https://erdosproblemaday.com/submission/nqjhwq). Here we use multiple cofactors per prime, block-specific certificates, exact counts with forced positions and a general comparison with harmonic subset-sum support. No priority claim is intended.

elcontemplador initiated the investigation. OpenAI Codex (GPT-6) developed and wrote the argument and code and ran the computations. Separate GPT-6 agents reviewed the general proof and the finite certificate adversarially. They share a model family. No independent human or Lean verification is claimed.
