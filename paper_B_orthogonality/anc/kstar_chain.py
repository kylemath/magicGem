#!/usr/bin/env python3
"""Proposition "Interleaved dipoles" of Section 3 (, n = 2h with h even): checks and the pigeonhole lower bounds.

* builds the square of the proposition (rows r and h+r complementary, row r with pairs in the columns
  (2q+p, 2q+p+1) mod n, p = r mod 2) and checks in exact integer arithmetic that it is a permutation of
  1..n^2 and semi-magic;
* for each dipole j (columns j, j+1; rows r = j mod 2 (mod 2), r < h) computes the exact number |F_j| of
  subset sums of the swap differences and checks the bound |F_j| >= q h^2/384 (q = floor(j/2), q >= 1)
  used in the proof;
* evaluates the pigeonhole criterion (box2) with the exact |F_j| and reports the largest K for which it holds,
  i.e. the lower bound k*(n) >= K; both for the exact |F_j| and for the bound q h^2/384.
Usage: python3 kstar_chain.py [n ...]      (default: 16 20 ... 100, 200, 400; about 2 minutes)
"""
import sys
from math import comb, log

def square(n):
    h = n // 2
    assert n % 4 == 0 and n >= 16
    N = n * n
    S = [[0] * n for _ in range(n)]
    for r in range(h):
        p = r % 2
        for q in range(h):
            th = q * h + r
            e = (-1) ** q
            a = (N + 1 + e * (4 * th + 1)) // 2
            b = (N + 1 - e * (4 * th + 3)) // 2
            c0, c1 = (2 * q + p) % n, (2 * q + p + 1) % n
            S[r][c0], S[r][c1] = a, b
            S[h + r][c0], S[h + r][c1] = N + 1 - a, N + 1 - b
    return S

def check(S):
    n = len(S); N = n * n; M = n * (N + 1) // 2
    assert sorted(x for row in S for x in row) == list(range(1, N + 1))
    assert all(sum(row) == M for row in S)
    assert all(sum(S[i][j] for i in range(n)) == M for j in range(n))
    h = n // 2
    assert all(S[r][j] + S[h + r][j] == N + 1 for r in range(h) for j in range(n))

def subset_sum_counts(S):
    n = len(S); h = n // 2
    out = []
    for j in range(n - 1):
        bits = 1
        for r in range(h):
            if r % 2 == j % 2:
                bits |= bits << abs(S[r][j + 1] - S[r][j])
        out.append(bin(bits).count("1"))
    return out

def best_K(n, F):
    """largest K with  prod_j F_j > prod_{s=0}^{K-2} ((N-1) sum_j r_j C(j,s) + 1),  r_j = h/2."""
    N = n * n; r = n // 4
    lhs = sum(log(f) for f in F)
    rhs, K = 0.0, 1
    for s in range(n):
        rhs += log((N - 1) * r * sum(comb(j, s) for j in range(n - 1)) + 1)
        if lhs > rhs:
            K = s + 2
        else:
            break
    return K

if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or [16, 20, 24, 28, 32, 36, 40, 60, 80, 100, 200, 400]
    print("n   K(exact |F_j|)  K(bound q h^2/384)  sqrt(12 n)")
    for n in ns:
        S = square(n); check(S); h = n // 2
        F = subset_sum_counts(S)
        assert all(F[j] * 384 >= (j // 2) * h * h for j in range(2, n - 1)), n   # bound of the proof
        Fb = [max(1, (j // 2) * h * h / 384) for j in range(n - 1)]
        print(n, best_K(n, F), best_K(n, Fb), round((12 * n) ** 0.5, 1), flush=True)
