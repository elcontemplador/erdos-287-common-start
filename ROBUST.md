# How many starts can the modular test tolerate?

Use the [same uniform patterns and fixed targets](README.md). For prime $q$ we say start $n$ hits $q$ if $F_A(n)\equiv z_{n,q}\pmod q$. The array of targets must be specified before seeing the pattern. The choice of starts and which primes they cover may depend on the pattern.

**Finite theorem.** At width 2000, among starts $2,\ldots,1331$, the probability that any one start hits at least 117 of the 233 test primes is less than $3\cdot10^{-62}$. In particular this bounds the probability that **two starts together** hit every prime, by the pigeonhole principle. The assertion includes the constant prescription 1.

**Asymptotic theorem.** Write $H(s)=\log S(s)$ as in the [support comparison](THEOREM.md), and take starts $2\le n\le\lfloor2s/3\rfloor$. For any positive integer $t=t(s)$ with $t=o(\sqrt{H(s)/\log s})$, the probability that at most $t$ starts together hit every prime in $(2s,3s]$ is at most

$$
\exp(-\Omega(H(s)/t^2)).
$$

For each fixed $t$, the maximum over prescriptions therefore has negative log of order $H(s)$, by the one-start lower bound. Also, for any fixed fraction $0<\rho\le1$, the same order holds for the maximum probability that a single start hits at least that fraction of the primes. For the upper bound in this last statement take a fixed $t$ with $1/t\le\rho$ in the single-start estimate below.

## A list bound for filling the marks

Fix a start $n$ and the pattern outside the marks. There are $m$ test primes. Suppose any two distinct marked subsets yield reciprocal sum vectors agreeing on at most $b$ coordinates. Let $h$ be the number of admissible fillings hitting at least $a$ coordinates, where $a^2>mb$. Choose exactly $a$ hits for each successful filling. Any two chosen sets have intersection size at most $b$, since at a shared hit the two sums agree with the same target.

Write $w_q$ for the number of chosen sets containing $q$. Cauchy–Schwarz and counting ordered pairs give

$$
(ah)^2\le m\sum_q w_q^2\le m(ah+bh(h-1)).
$$

For $h>0$ this yields

$$
h\le\left\lfloor\frac{m(a-b)}{a^2-mb}\right\rfloor.
$$

This is the elementary [Johnson bound argument](https://www.cs.cmu.edu/~venkatg/teaching/au18-coding-theory/lec-scribes/list-decoding.pdf#page=4). Only the hit sets matter, so the moduli need not have the same size. Filling all marks now has at most this many preimages per output, instead of just one.

## The finite certificate

Use [majority.json](majority.json) with the same block structure and cofactor tests as the [all-primes certificate](README.md). There are 419 to 450 marks per block. In each block the product of the **59 smallest** test primes exceeds the number of marks times their least common multiple. If two fillings with the same unmarked part agree at any 59 primes, their cleared difference is divisible by a product at least this large. It vanishes. The group checks force identical marked subsets.

Hence $m=233$, $a=117$, $b=58$. The list bound is $\lfloor13747/175\rfloor=78$. Denote by $U_{59}$ the sum over starts of the counts of patterns with all the new marks present. Then

$$
\Pr(\text{some start hits at least 117 primes})
\le 78 U_{59}/T(2000)<3\cdot10^{-62}.
$$

The generator and verifier both check the last inequality as integers. The verifier also rules out a list of 79 by minimizing the total pair overlap at fixed sum of the 233 multiplicities. Moving one unit from a larger to a smaller multiplicity if they differ by at least two strictly decreases the sum of their binomial coefficients of order two. Thus the minimum has multiplicities differing by at most one, and even this exceeds $58\binom{79}{2}$.

## Allowing more starts as the width grows

Let $m=\pi(3s)-\pi(2s)\sim s/\log s$, $a=\lceil m/t\rceil$, $k=\lceil m/(2t^2)\rceil$, and $b=k-1$. Any cover by at most $t$ starts has a start with at least $a$ hits. We will ensure that any $k$ test primes distinguish marked subsets. Then $b<m/(2t^2)\le a^2/(2m)$, and the preceding list bound is at most $2m/a\le2t$.

Take the prime groups of [Section 2](THEOREM.md), with at least $cH(s)$ marks in total, total prime weight $\sum_p\log p=O(s)$, and logarithm of the cofactor least common multiple $O(\log s)$. Pack whole groups in any order, starting a new packet whenever the next weight $\log p$ would make the current packet exceed $s/(8t^2)$. This threshold dominates $\log s$ because $H(s)\le s\log 2$ and $t^2=o(H(s)/\log s)$. Thus each completed packet except possibly the last has at least half the threshold weight, so there are $O(t^2)$ packets.

Keep a packet with the most marks. Its $B=\Omega(H(s)/t^2)$ marks are still dissociated. Their least common multiple $L$ satisfies

$$
\log(BL)\le s/(8t^2)+O(\log s).
$$

Any $k$ test primes have log product at least $k\log(2s)\ge (1-o(1))s/(2t^2)$. As in the finite case, agreement on $k$ coordinates implies equality of the marked subsets for a fixed unmarked part. The filling argument bounds the chance of at least $a$ hits at a fixed start by $2t(4/5)^B$. Sum over at most $s$ starts and absorb the factor $2ts$ using $H(s)/t^2\gg\log s$ with ratio tending to infinity. This proves the theorem.

**Limitation.** With target 1, an actual solution of the reciprocal equation passes every test with a single start. The present result quantifies how much one can relax that condition while retaining a small upper bound. It does not show that the number of exceptions is less than one, and it does not handle [independently chosen unrestricted local roots](https://erdosproblemaday.com/submission/nqjhwq).
