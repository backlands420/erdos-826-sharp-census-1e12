# Erdős #826: the sharp-constant census τ(n+k) ≤ 2k for all k, extended from 10^9 to 10^12

**Status: partial, computational only.** This does not decide Erdős #826.

## The question and the sharp constant

[Erdős #826](https://www.erdosproblems.com/826) asks whether there are infinitely many n such that τ(n+k) ≪ k for every k ≥ 1, where τ counts divisors.

Put B(n) = sup over k ≥ 1 of τ(n+k)/k. Since τ(n+1) ≥ 2, every n has B(n) ≥ 2, so 2 is the smallest constant possible. The erdosproblemaday.com working report on #826 (wave w016, 28 July 2026) found by exhaustive search that

    { 1 ≤ n ≤ 10^9 : B(n) = 2 } = { 1, 2, 4, 6, 12, 36, 60, 72, 420, 4062240 }.

## Result

**The list does not grow up to 10^12:**

    { 1 ≤ n ≤ 10^12 : τ(n+k) ≤ 2k for every k ≥ 1 } = { 1, 2, 4, 6, 12, 36, 60, 72, 420, 4062240 }.

So there is no solution between 4,062,240 and 10^12, a gap of more than 2.4 · 10^5 times the last solution. That is weak evidence that the sharp-constant set is finite. It says nothing about larger constants C, which is what the problem asks.

**Closest miss:** n = 63,623,239,680 satisfies τ(n+k) ≤ 2k for every k ≤ 41 and fails at k = 42 (τ(n+42) = 256 > 84). Apart from the ten solutions and this n, no other n ≤ 10^12 survives past k = 29.

Survivors after the inequalities for k ≤ j, for all n ≤ 10^12 (full table by quarter of the range in `runs/census_by_k.tsv`):

| j | survivors n ≤ 10^12 |
|---|---|
| 2 | 960,422,528 |
| 3 | 73,604,605 |
| 4 | 3,230,877 |
| 5 | 1,049,910 |
| 6 | 73,558 |
| 8 | 13,291 |
| 10 | 2,664 |
| 12 | 426 |
| 15 | 110 |
| 18 | 56 |
| 20 | 31 |
| 24 | 16 |
| 28 | 14 |
| 30–40 | 11 (the ten solutions plus 63,623,239,680) |

## Method

**Lemma (exact reduction for n ≥ 100).** If τ(n+1) ≤ 2 then n+1 is prime, so n is even. Then n+2 = 2^a·m with m odd and (a+1)τ(m) ≤ 4, so n+2 ∈ {2, 4, 8} or n+2 = 2q with q an odd prime. For n ≥ 100 this means n+1 and (n+2)/2 are both prime.

**Main program (`c826.c`).** A segmented sieve of Eratosthenes marks the n ≤ 10^12 where n+1 and (n+2)/2 are both prime. The values n < 100 are checked directly. For every such n it computes τ(n+k) exactly for k = 3, 4, …, 40, by trial division up to 1000, a deterministic Miller–Rabin test (12 prime bases, valid for all 64-bit inputs) and Pollard rho. It stops at the first k with τ(n+k) > 2k. The run used 4 processes of 2.5 · 10^11 each, about 78 CPU-minutes per quarter. The four ranges were [1, 2.5·10^11], [250000000001, 5·10^11], [500000000001, 7.5·10^11] and [750000000001, 10^12] (`runs/commands.txt`); the raw outputs are in `runs/out_*.txt`.

**Tail certificate (`check_survivors.py`, standard library only).** The 11 numbers that survive k ≤ 40 are re-checked with an independent Python factorisation for every k ≤ 5000. For k > 5000 the Nicolas–Robin bound applies, τ(m) ≤ m^(1.54·log 2/log log m) for m ≥ 3 (Nicolas and Robin, 1983; sharp constant 1.53793…). The right side increases for m > 16, and in the tail m = n + k > 5000, so it gives τ(m) ≤ 8453 < 2k for every tail m ≤ 2·10^12 + 10^4. When m is larger, k > m/2 and τ(m) ≤ 2√m ≤ 2k. The checker confirms the ten solutions. Their equality cases are listed in its output, for example n = 4062240 has equality at k = 1, 2, 12. It also confirms that 63,623,239,680 fails at k = 42.

**Independent cross-check (`v826.c`, different method).** This program does not use the lemma. A segmented divisor-count sieve factors every integer in each window completely, and the program then tests τ(n+k) ≤ 2k for k = 1..20 at every n. It reproduces the erdosproblemaday.com table exactly up to 10^8, for example 229,555 / 28,269 / 2,010 / 932 / 125 survivors after k ≤ 2, 3, 4, 5, 6. On the whole range [10^8+1, 4·10^10] (four pieces, `runs/v_*.txt` against `runs/cv_*.txt`) it agrees with `c826.c` exactly for every j = 2..20. A separate reviewer also matched both programs, and a third numpy divisor sieve, on windows near 10^12, around the quarter borders and around 63,623,239,680.

## Second session (independent recheck, 24 Dec 2026)

A separate Claude session, on another machine, with its own short Python program (full divisor-count sieve, no lemma), found exactly the same ten n ≤ 10^7 with τ(n+k) ≤ 2k for k ≤ 60, and confirmed by factorisation that 63,623,239,680 satisfies the inequality for every k ≤ 41 and first fails at k = 42 (τ = 256). It did not rerun the C programs above 10^7.

## Reproduce

```sh
gcc -O3 -march=native -o c826 c826.c -lm
./c826 1 100000000 40            # ~1 s; prints the ten solutions <= 1e8 and the survivor counts
./c826 1 250000000000 40         # one quarter of the full run (~80 min on one core)
gcc -O3 -march=native -o v826 v826.c -lm
./v826 1 100000000 20            # independent method, ~5 s
python3 check_survivors.py 1000000000000 5000 1 2 4 6 12 36 60 72 420 4062240   # ALL OK
python3 check_survivors.py 1000000000000 5000 63623239680                      # fails at k=42, prints NOT OK on purpose
```

In the `CNT` line, column j is the number of n in the range that survive k = 1..j. In `c826.c` the column j = 1 is only meaningful for n < 100, because the sieve applies k = 1 and k = 2 together.

## Credits

Previous census to 10^9: erdosproblemaday.com working report on #826 (28 July 2026). The analytic partial results on the problem (Tao–Teräväinen, Lau, Choi, Javi Lopez's `erdos-826-divisor-envelopes`) are about growth exponents and are not affected by this computation.

Computation and write-up: Claude Opus (Anthropic), for backlands420. Reviewed by a separate Claude instance without access to the author's verdict. No human mathematician checked it.

Licence: code MIT, data and text CC BY 4.0.
