#!/usr/bin/env python3
"""Proposition 3.16 ("Interleaved dipoles", n = 2h with h >= 4 even): exact checks and pigeonhole lower bounds.

* builds the square of Proposition 3.16(i) (rows r and h+r complementary, row r with pairs in the columns
  (2q+p, 2q+p+1) mod n, p = r mod 2) and checks in exact integer arithmetic that it is a permutation of
  1..n^2 and semi-magic;
* for each dipole j in {0, ..., n-2} (columns j, j+1; rows r < h with r = j (mod 2)) verifies the exact
  swap-difference formula, computes the exact number |F_j| of subset sums, verifies every counting step
  in the proof of Proposition 3.16(ii), and checks the bound |F_j| >= q h^2 / 384 (q = floor(j/2), q >= 1);
* evaluates the pigeonhole criterion (13) of Lemma 3.17 in exact integer/rational arithmetic and reports
  the largest K >= 2 for which it holds (i.e. k*(n) >= K), both for exact |F_j| and for q h^2 / 384.

Usage: python3 kstar_chain.py [n ...]      (default: 8 12 ... 100, 200, 400; a few seconds)
"""
import sys
from fractions import Fraction
from math import comb


def square(n):
    h = n // 2
    assert n % 4 == 0 and h >= 4
    N = n * n
    S = [[0] * n for _ in range(n)]
    for r in range(h):
        p = r % 2
        for q in range(h):
            th = q * h + r
            e = 1 if q % 2 == 0 else -1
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


def check_counting(S, F):
    """Verify the swap-difference formula and every inequality in the proof of Proposition 3.16(ii)."""
    n = len(S); h = n // 2; m = h // 2
    for j in range(n - 1):
        p = j % 2; q = j // 2; e = 1 if q % 2 == 0 else -1
        for u in range(m):
            r = p + 2 * u
            assert S[r][j + 1] - S[r][j] == -2 * e * (2 * q * h + 2 * r + 1)
        if q >= 1:
            c = 2 * q * h + 2 * p + 1
            assert c > 2 * q * h
            lam = -(-h // (8 * q))                      # ceil(h / (8q))
            assert 8 * q * lam < 9 * h
            k0 = -(-m // 4)                             # ceil(m / 4)
            kappas = [k for k in range(k0, m + 1, lam) if 4 * k <= 3 * m]
            intervals = [(k * c + 2 * k * (k - 1), k * c + 2 * k * (k - 1) + 4 * k * (m - k)) for k in kappas]
            assert all(a[1] < b[0] for a, b in zip(intervals, intervals[1:]))
            assert all(16 * k * (m - k) >= 3 * m * m for k in kappas)
            assert 4 * lam * len(kappas) > 2 * m - 3
            assert 9 * h * (2 * m - 3) > 8 * q * lam * (h - 3)
            lb = sum(k * (m - k) + 1 for k in kappas)
            assert F[j] >= lb
            assert 96 * lb > q * h * (h - 3)
            assert F[j] * 384 >= q * h * h


def best_K(n, F):
    """Largest K >= 2 with prod_j F_j > prod_{s=0}^{K-2} ((N-1) sum_j r_j C(j,s) + 1), r_j = h/2, or None.

    Uses exact arbitrary-precision integer arithmetic when F contains ints, and exact rational
    arithmetic (Fraction) otherwise.
    """
    N = n * n; r = n // 4
    exact_int = all(isinstance(f, int) for f in F)
    lhs = 1 if exact_int else Fraction(1)
    for f in F:
        lhs *= f
    rhs = 1
    best = None
    for s in range(n - 1):
        rhs *= (N - 1) * r * comb(n - 1, s + 1) + 1    # sum_{j=0}^{n-2} C(j, s) = C(n-1, s+1)
        if lhs > rhs:
            best = s + 2
        else:
            break
    return best


def lower_bound_chain(n):
    """Exact K >= 2 given by Lemma 3.17 for the interleaved-dipole square of Proposition 3.16 (4 | n, n >= 8)."""
    if n % 4 or n < 8:
        return None
    return best_K(n, subset_sum_counts(square(n)))


if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1:]] or list(range(8, 101, 4)) + [200, 400]
    print("n   K(exact |F_j|)  K(bound q h^2/384)  sqrt(12 n)")
    for n in ns:
        S = square(n); check(S); h = n // 2
        F = subset_sum_counts(S)
        check_counting(S, F)
        Fb = [max(Fraction(1), Fraction((j // 2) * h * h, 384)) for j in range(n - 1)]
        ke = best_K(n, F)
        kb = best_K(n, Fb)
        print(f"{n:3d}  {str(ke):>14s}  {str(kb):>18s}  {(12 * n) ** 0.5:10.1f}", flush=True)
