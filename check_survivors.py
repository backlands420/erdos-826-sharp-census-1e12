#!/usr/bin/env python3
"""Exact certificate check for Erdos #826 sharp-constant census.
For each listed n, checks tau(n+k) <= 2k for every 1 <= k <= K0 by exact factorisation
(deterministic Miller-Rabin for < 3.3e24 + Pollard rho), then the tail k > K0 follows from
Nicolas-Robin (1983): tau(m) <= m^(1.54 log2 / loglog m) (sharp constant 1.53793986..., Nicolas-Robin) for m >= 3, plus tau(m) <= 2 sqrt(m).
Standard library only."""
import math, sys, random
def is_prime(n):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
def rho(n):
    if n % 2 == 0: return 2
    while True:
        c = random.randrange(1, n); f = lambda x: (x*x + c) % n
        x = y = random.randrange(2, n); d = 1
        while d == 1:
            x = f(x); y = f(f(y)); d = math.gcd(abs(x-y), n)
        if d != n: return d
def factor(n, out):
    if n == 1: return
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47):
        while n % p == 0: out[p] = out.get(p,0)+1; n//=p
    if n == 1: return
    if is_prime(n): out[n] = out.get(n,0)+1; return
    d = rho(n); factor(d, out); factor(n//d, out)
def tau(n):
    f = {}; factor(n, f); t = 1
    for e in f.values(): t *= e+1
    return t
def tail_ok(X, K0):
    # every m = n+k with n <= X and k > K0 has tau(m) <= 2k
    # case m <= 2X (+K0 margin): Nicolas-Robin bound at m=2X+2*K0 (bound increasing in m for m>=e^e^...)
    M = 2*X + 2*K0
    nr = M ** (1.54*math.log(2)/math.log(math.log(M)))
    # case m > 2X+2K0: then k > m/2, and tau(m) <= 2 sqrt(m) <= 2k as soon as sqrt(m) <= k (m <= k^2), true since m < 2k <= k^2.
    return nr <= 2*K0, nr
if __name__ == '__main__':
    X = int(sys.argv[1]); K0 = int(sys.argv[2]); ns = [int(x) for x in sys.argv[3:]]
    ok, nr = tail_ok(X, K0)
    print(f"tail bound: Nicolas-Robin gives tau(m) <= {nr:.1f} for m <= 2X+2K0; need <= 2K0={2*K0}: {ok}")
    allok = ok
    for n in ns:
        eq = []
        for k in range(1, K0+1):
            t = tau(n+k)
            if t > 2*k: print(f"n={n}: FAILS at k={k} tau={t}"); allok=False; break
            if t == 2*k: eq.append(k)
        else:
            print(f"n={n}: tau(n+k)<=2k for all k<={K0}; equality at k={eq[:20]}{'...' if len(eq)>20 else ''}")
    print("ALL OK" if allok else "NOT OK")
