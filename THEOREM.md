# Worst-case concentration with a common start

Use the [pattern model](README.md) with $2\le n\le\lfloor2s/3\rfloor$. Let $P_s$ denote the maximum over fixed arrays of target vectors of the probability that at least one start works simultaneously at all primes in $(2s,3s]$. Let $P_s^{\rm rat}$ be the analogous maximum for equality to a rational target depending on the start.

For real $x\ge1$ put $S(x)$ equal to the number of distinct rational reciprocal subset sums on the positive integers up to $x$, including the empty sum. Call a set of denominators dissociated if its reciprocal subset sums are all distinct. Write $R(x)$ for the largest size of such a set up to $x$ and $H(x)=\log S(x)$. All logs are natural.

**Theorem.** As $s\to\infty$ through integers,

$$
-\log P_s \asymp H(s),\qquad -\log P_s^{\rm rat}\asymp H(s).
$$

The constants are absolute. We give the support comparison explicitly so the argument needs only the prime number theorem (PNT) and elementary estimates. In particular we use $\pi(t)\sim t/\log t$ and $\theta(t)=\sum_{p\le t}\log p\sim t$. Also $\log\operatorname{lcm}(1,\ldots,\lfloor t\rfloor)\sim t$, since higher prime powers contribute at most $\sqrt t\log t$.

## 1. Comparing support and dissociated size

The order comparison between $R$ and $H$ is known in the literature surrounding [problem 320](https://erdosproblems.ai/wiki/problems/unit_fractions/E0320) and [problem 321](https://erdosproblems.ai/wiki/problems/unit_fractions/E0321). The argument below uses a large-prime decomposition and an additive correction in the induction.

Let $y=100x/\log x$ and take $x$ sufficiently large that $\sqrt x<y<x$. Every denominator with a prime factor exceeding $y$ has a unique such factor $p$, to the first power. The remaining denominators have least common multiple dividing

$$
L_0=\prod_{p\le y}p^{\lfloor\log x/\log p\rfloor}.
$$

Its log is at most $\theta(y)+\sqrt{x}\log x=O(x/\log x)$. Those remaining denominators give at most $1+(1+\log x)L_0$ different sums, by bounding their range and mesh. Each large prime group contributes at most $S(x/p)$ possibilities. Thus for an absolute $C_0$,

$$
H(x)\le C_0x/\log x+\sum_{y<p\le x}H(x/p). \tag{1}
$$

In the reverse direction,

$$
R(x)\ge\sum_{y<p\le x} R(x/p). \tag{2}
$$

Indeed, for each such $p$ take a largest dissociated set up to $x/p$ and multiply its denominators by $p$. Put $h=\lfloor\log x/100\rfloor$ and $M=\operatorname{lcm}(1,\ldots,h)$. A signed relation (coefficients in $\{-1,0,1\}$) among the resulting reciprocals, multiplied by $M$ and all the group primes, reduces modulo $p$ to the relation within its group multiplied by $M$ and a unit. The integer $M$ times the signed cofactor reciprocal sum has magnitude at most $hM<p$ for large $x$, since $\log M\le 2h$. It must vanish, and dissociation within each group proves (2).

To compare (1) and (2) put $f(x)=x/\log(2x)$. For all sufficiently large $x$,

$$
\sum_{y<p\le x} f(x/p)\ \ge\ (C_0+2)x/\log x. \tag{3}
$$

For any fixed $K$, the blocks $(x/2^{k+1},x/2^k]$, $0\le k\le K$, eventually lie within $(y,x]$. By PNT each has at least $x/(4\cdot2^k\log x)$ primes. Each summand there is at least $2^k/((k+2)\log 2)$. Choose the fixed $K$ so the sum of $1/(4(k+2)\log 2)$ exceeds $C_0+2$.

Now induct on $\lfloor x\rfloor$ to prove $H(x)\le C R(x)-f(x)$ for all $x\ge1$. Choose $C$ large enough on the bounded initial interval, possible since $R(x)\ge1$. Above it, insert the inductive bounds into (1) and apply (2) and (3). This proves the claimed upper comparison. The other direction $H(x)\ge R(x)\log 2$ is immediate.

## 2. A single set of marks for every start

We need dissociation in a specific interval with a small enough common denominator for the modular test. Let $r=6/5$. For each integer $j\ge0$ with $r^j\le\log s/100$, take a largest dissociated set $D_j$ of integers in $[r^j,r^{j+1})$ and put $B_j=|D_j|$. Empty sets are allowed. The first has size one.

By (1) and Section 1,

$$
H(s)\le C_0 s/\log s+C\sum_j B_j\pi(s/r^j).
$$

Indeed for $p>100s/\log s$, a dissociated set up to $s/p$ has at most $B_j$ elements from each intersecting interval, and an intersection requires $p\le s/r^j$. The first term is absorbed by the $j=0$ term using PNT.

For each $j$ and each prime $s/r^{j+2}<p\le s/r^{j+1}$ take every denominator $pd$ with $d\in D_j$. These prime intervals are disjoint. All resulting denominators lie strictly between $s/r^2>2s/3$ and $s$, so the marks are interior at every allowed start. The primes are all at least $100s/(r^2\log s)$, whereas the cofactors are at most $h'=\lfloor r\log s/100\rfloor$. For large $s$ the denominators are distinct, and the same reduction as in (2) gives dissociation since $h'\operatorname{lcm}(1,\ldots,h')$ is smaller than every group prime.

Uniformly in the indicated $j$, the number of primes in the interval is at least a fixed positive multiple of $\pi(s/r^j)$ by PNT. Indeed $t=s/r^j\ge100s/\log s\to\infty$ and $(\pi(t/r)-\pi(t/r^2))/\pi(t)\to 1/r-1/r^2>0$. Hence the number $b$ of marks is at least $cH(s)$ for some $c>0$.

Their least common multiple $L$ divides the product of the group primes times $\operatorname{lcm}(1,\ldots,h')$. Thus $\log L\le s/r+o(s)$. The product $Q$ of all test primes has $\log Q=\theta(3s)-\theta(2s)=s+o(s)$. Consequently $bL<Q$ for large $s$ since $b\le s$. As in the finite certificate, modular equality of marked subset sums implies rational equality after clearing $L$. This proves dissociation for the residue vectors as well.

## 3. From marked sums to probability

Fix a start and its target. By the filling map in the [finite proof](README.md), the number of successful patterns for that start is at most the number containing every mark. For completeness, condition on any previously required positions. Given a pattern containing a further interior position, remove it and insert both neighbours. This respects all previous requirements and creates an admissible pattern omitting the position. Each image has at most four preimages by restoring the two old neighbour bits. Hence requiring each further mark costs at most a factor $4/5$, even for adjacent marks. This is the [Guillerblues counting argument](https://erdosproblemaday.com/submission/zjgd29).

A union bound over starts gives $s(4/5)^b\le\exp(-c' H(s))$ for some $c'>0$ and all sufficiently large $s$. Indeed $H(s)\ge\pi(s)\log2$ by taking primes, so $\log s=o(H(s))$.

Conversely, at $n=2$ both endpoints are fixed. The interior sums take at most $S(s+1)\le2S(s)$ values. Adding $1/2+1/(s+2)$ translates them to the full sums $F_A(2)$ without changing their number. A most frequent full sum has probability at least $1/(2S(s))$. Prescribe that full sum there, or prescribe its residue vector, and set all other targets arbitrarily. This proves both lower bounds and completes the proof.

## Scope and related work

The lower bounds select a favourable target. They say nothing about attainability of the value 1. The proof does not treat local roots varying with the prime. Compare [Pardal's different-root condition](https://erdosproblemaday.com/submission/nqjhwq). Related work on harmonic subset sums includes [Bettin, Grenié, Molteni and Sanna](https://arxiv.org/abs/2509.10030) and [Chen, Theorem 1.1](https://hexagonmath.org/pdf/2611.01227v1) for independent labels. Here the no-adjacent-omissions constraint makes the bits dependent. The general upper bound needs both the common interior interval and the modular size estimate in Section 2.
