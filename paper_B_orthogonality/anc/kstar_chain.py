#!/usr/bin/env python3
"""Universal interleaved-dipole squares (Section 3.4 and Appendix B): exact checks and pigeonhole lower bounds.

Covers all residue classes modulo 4:
  * 4 | n, n >= 8:              H = h = n/2, D = h
  * n = 2 (mod 4), n >= 18:     H = h = n/2, D = h - 7
  * n odd, n >= 33 (D = H - 3)  and  n in {25, 27, 29, 31} (D = H - 5):
      K in {7, 5, 3, 9} for n = 1, 3, 5, 7 (mod 8), H = (n - K)/2 odd.

For each n, the script:
  * builds the square in exact integer arithmetic and checks it is a permutation of 1..n^2,
    semi-magic, and complementary on rows (r, H+r) for all 0 <= r < H and all columns;
  * checks for every dipole j in {0, ..., 2D-2} that the swap differences over
    R_j = {r < H : r = j (mod 2)} have constant sign, their absolute values form an arithmetic
    progression with step 8 and first term a_j > 8 q m (q = floor(j/2) >= 1, m = floor(H/2)),
    and verifies every step of the subset-sum counting lemma giving |F_j| > q m^2 / 96;
  * evaluates the overlapping-dipole pigeonhole criterion in exact integer/rational arithmetic,
    both with the exact |F_j| and with the proved bound q m^2 / 96.

Usage: python3 kstar_chain.py [n ...]   (default: 8,12,16,18,20,22,24, 25..102, 199..202, 400)
"""
import sys
from fractions import Fraction
from math import comb


def _ap_ksubset_sum(a, d, L, k, target):
    """Exact k-subset of {a + d*t : 0 <= t < L} summing to target."""
    rem = target - k * a
    assert rem % d == 0
    t_target = rem // d
    lo = k * (k - 1) // 2
    hi = lo + k * (L - k)
    assert lo <= t_target <= hi
    sel = list(range(k))
    cur = lo
    while cur < t_target:
        for idx in range(k - 1, -1, -1):
            limit = L - (k - idx)
            if sel[idx] < limit and (idx == k - 1 or sel[idx] + 1 < sel[idx + 1]):
                step = min(t_target - cur, (limit if idx == k - 1 else sel[idx + 1] - 1) - sel[idx])
                sel[idx] += step
                cur += step
                break
    assert sum(a + d * i for i in sel) == target
    return set(sel)


def _core_3xn_strip(n, s):
    """3 x n zero-sum rectangle on centred Strip 0 U Strip s (s in {1, 2}, odd n >= 25)."""
    b = (n - 1) // 2
    S = s * n - b
    a1, L1 = 2 * S + b, b + 1
    a2, L2 = 2 * S + 1, b
    target = s * n * n
    q1, q2 = (b + 1) // 2, b // 2
    if s == 1:
        k2 = q2
        k1 = next(k for k in (q1 - 1, q1, q1 + 1) if (k * a1 + k2 * a2) % 3 == target % 3)
    else:
        k1 = q1
        k2 = next(k for k in (q2 - 1, q2, q2 + 1) if (k1 * a1 + k * a2) % 3 == target % 3)
    lo1 = k1 * a1 + 3 * k1 * (k1 - 1) // 2
    hi1 = lo1 + 3 * k1 * (L1 - k1)
    lo2 = k2 * a2 + 3 * k2 * (k2 - 1) // 2
    hi2 = lo2 + 3 * k2 * (L2 - k2)
    t1_lo = max(lo1, target - hi2)
    t1 = t1_lo + (k1 * a1 - t1_lo) % 3
    assert t1 <= min(hi1, target - lo2)
    sel1 = _ap_ksubset_sum(a1, 3, L1, k1, t1)
    sel2 = _ap_ksubset_sum(a2, 3, L2, k2, target - t1)
    R = [[0] * n for _ in range(3)]
    for t in range(b + 1):
        p, q = S + 2 * t, S + b + t
        R[1][t] = b - t
        R[0][t], R[2][t] = (-q, p) if t in sel1 else (p, -q)
    for t in range(b):
        j = b + 1 + t
        p, q = S + 1 + 2 * t, S + t
        R[1][j] = b - j
        R[0][j], R[2][j] = (-q, p) if t in sel2 else (p, -q)
    return R


def _signed_strip(n, s):
    """Zero-sum signed row on Strip s (s in {2, 4}, odd n >= 17)."""
    b = (n - 1) // 2
    a = s * n - b
    sel = _ap_ksubset_sum(a, 1, n, b, s * n * n // 2)
    return [(a + i) if i in sel else -(a + i) for i in range(n)]


def _signed_swapped_s1_s3(n):
    """Zero-sum signed rows on Strips 1 and 3 after swapping (3n-1)/2 with (5n+3)/2."""
    b = (n - 1) // 2
    sel1 = _ap_ksubset_sum(b + 1, 1, 2 * b, b, (n * n + n + 2) // 2)
    r1 = [(b + 1 + i) if i in sel1 else -(b + 1 + i) for i in range(2 * b)] + [-(5 * b + 4)]
    sel3 = _ap_ksubset_sum(5 * b + 5, 1, 2 * b - 1, b - 1, (3 * n * n - n - 2) // 2 - (5 * b + 3))
    r3 = [5 * b + 3, -(3 * b + 1)] + [(5 * b + 5 + i) if i in sel3 else -(5 * b + 5 + i) for i in range(2 * b - 1)]
    return r1, r3


def square(n):
    """Build the interleaved-dipole semi-magic square of order n; returns (S, H, D)."""
    N = n * n
    if n % 4 == 0:
        h = n // 2
        assert h >= 4
        H = D = h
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
        return S, H, D

    if n % 4 == 2:
        h = n // 2
        assert h >= 9
        H, D = h, h - 7
        base = 12 * h - 6
        used = set()
        tail_rows = [[] for _ in range(h)]
        for r in range(h):
            spec = [(4 * r, 1), (4 * r + 1, 1), (4 * r + 2, 1), (4 * r + 3, -1),
                    (5 * h - 1 - r, 1), (5 * h + 7 * r, -1)]
            tail_rows[r].extend(spec)
            for ix, _ in spec:
                used.add(ix)
        for q in range(D):
            for r in range(h):
                ix = base + 2 * (q * h + r)
                used.add(ix)
                used.add(ix + 1)
        rest = [x for x in range(2 * h * h) if x not in used]
        doms = [(rest[i], rest[i + 1]) for i in range(0, len(rest), 2)]
        assert len(doms) == 4 * h and all(b == a + 1 for a, b in doms)
        for r in range(h):
            for k in range(4):
                a, b = doms[4 * r + k]
                sg = 1 if k % 2 == 0 else -1
                tail_rows[r].extend([(a, sg), (b, -sg)])
        S = [[0] * n for _ in range(n)]
        for r in range(h):
            p = r % 2
            for q in range(D):
                th = q * h + r
                ix = base + 2 * th
                e = 1 if q % 2 == 0 else -1
                a = (N + 1 + e * (2 * ix + 1)) // 2
                b = (N + 1 - e * (2 * (ix + 1) + 1)) // 2
                c0, c1 = (2 * q + p) % (2 * D), (2 * q + p + 1) % (2 * D)
                S[r][c0], S[r][c1] = a, b
                S[h + r][c0], S[h + r][c1] = N + 1 - a, N + 1 - b
            for idx, (ix, sg) in enumerate(tail_rows[r]):
                col = 2 * D + idx
                v = (N + 1 + sg * (2 * ix + 1)) // 2
                S[r][col] = v
                S[h + r][col] = N + 1 - v
        return S, H, D

    assert n >= 25
    h = (n - 1) // 2
    c = (N + 1) // 2
    K = {1: 7, 3: 5, 5: 3, 7: 9}[n % 8]
    H = (n - K) // 2
    m = (H - 1) // 2
    w0 = (K * n + 1) // 2
    delta = 0 if H % 4 == 3 else 1
    D = H - 3 if n >= 33 else H - 5
    slack = (h - 1) - D

    bot = []
    if K == 3:
        bot.extend(_core_3xn_strip(n, 1))
    elif K == 5:
        bot.extend(_core_3xn_strip(n, 1))
        r2 = _signed_strip(n, 2)
        bot.extend([r2, [-x for x in r2]])
    elif K == 7:
        bot.extend(_core_3xn_strip(n, 2))
        r1, r3 = _signed_swapped_s1_s3(n)
        bot.extend([r1, [-x for x in r1], r3, [-x for x in r3]])
    else:
        bot.extend(_core_3xn_strip(n, 2))
        r1, r3 = _signed_swapped_s1_s3(n)
        r4 = _signed_strip(n, 4)
        bot.extend([r1, [-x for x in r1], r3, [-x for x in r3], r4, [-x for x in r4]])

    triples = [(u, m + u, m + 2 * u) for u in range(m + 1)] + [(m + 1 + u, u, m + 1 + 2 * u) for u in range(m)]
    A_blk = [w0 + a for a, b, c_ in triples]
    B_blk = [w0 + H + b for a, b, c_ in triples]
    C_blk = [2 * w0 + H + delta + c_ for a, b, c_ in triples]
    w_end = w0 + H * n - 1
    used = set(A_blk) | set(B_blk) | set(C_blk)
    w_base = 2 * w0 + H + delta + 3 * m + 1
    main_used = set(range(w_base, w_base + 2 * D * H))
    rest = [w for w in range(w0, w_end + 1) if w not in used and w not in main_used]
    doms = [(rest[i], rest[i + 1]) for i in range(0, len(rest), 2)]
    assert len(doms) == H * slack and all(b == a + 1 for a, b in doms)

    top = [[0] * n for _ in range(H)]
    for r in range(H):
        p = r % 2
        for q in range(D):
            th = q * H + r
            w = w_base + 2 * th
            e = 1 if q % 2 == 0 else -1
            c0, c1 = (2 * q + p) % (2 * D), (2 * q + p + 1) % (2 * D)
            top[r][c0] = e * w
            top[r][c1] = -e * (w + 1)
        tail = [A_blk[r], B_blk[r], -C_blk[r]]
        for k in range(slack):
            a, b = doms[r * slack + k]
            if k < delta:
                tail.extend([-a, b])
            else:
                sg = 1 if (k - delta) % 2 == 0 else -1
                tail.extend([sg * a, -sg * b])
        for idx, val in enumerate(tail):
            top[r][2 * D + idx] = val

    S = ([[x + c for x in row] for row in top]
         + [[-x + c for x in row] for row in top]
         + [[x + c for x in row] for row in bot])
    return S, H, D


def check(S, H):
    n = len(S)
    N = n * n
    M = n * (N + 1) // 2
    assert sorted(x for row in S for x in row) == list(range(1, N + 1))
    assert all(sum(row) == M for row in S)
    assert all(sum(S[i][j] for i in range(n)) == M for j in range(n))
    assert all(S[r][j] + S[H + r][j] == N + 1 for r in range(H) for j in range(n))


def subset_sum_counts(S, H, D):
    """Return (F, r_list) for J = {0, ..., 2D-2}, asserting constant sign per dipole."""
    F = []
    r_list = []
    for j in range(2 * D - 1):
        bits = 1
        cnt = 0
        diffs = [S[r][j + 1] - S[r][j] for r in range(H) if r % 2 == j % 2]
        assert all(d > 0 for d in diffs) or all(d < 0 for d in diffs), f"mixed signs in dipole j={j}"
        for d in diffs:
            bits |= bits << abs(d)
            cnt += 1
        F.append(bin(bits).count("1"))
        r_list.append(cnt)
    return F, r_list


def check_counting(S, H, D, F):
    """Verify the shifted-AP hypothesis and every counting inequality of the unified AP lemma."""
    m = H // 2
    for j in range(2 * D - 1):
        p = j % 2
        q = j // 2
        Rs = [r for r in range(H) if r % 2 == p]
        diffs = [S[r][j + 1] - S[r][j] for r in Rs]
        assert all(d > 0 for d in diffs) or all(d < 0 for d in diffs)
        abs_d = [abs(d) for d in diffs]
        assert all(abs_d[u + 1] - abs_d[u] == 8 for u in range(len(abs_d) - 1))
        if 1 <= q < 2 * m:
            a = abs_d[0]
            assert a > 8 * q * m
            lam = -(-m // (4 * q))                      # ceil(m / (4q))
            assert 4 * q * lam < 9 * m
            k0 = -(-m // 4)                             # ceil(m / 4)
            kappas = [k for k in range(k0, m + 1, lam) if 4 * k <= 3 * m]
            intervals = [(k * a + 4 * k * (k - 1), k * a + 4 * k * (k - 1) + 8 * k * (m - k)) for k in kappas]
            assert all(x[1] < y[0] for x, y in zip(intervals, intervals[1:]))
            assert all(16 * k * (m - k) >= 3 * m * m for k in kappas)
            assert 4 * lam * len(kappas) > 2 * m - 3
            lb = sum(k * (m - k) + 1 for k in kappas)
            assert F[j] >= lb
            assert 48 * lb > q * m * (2 * m - 3)
            assert 96 * F[j] > q * m * m


def best_K(n, F, r_list):
    """Largest K >= 2 with prod_j F_j > prod_{s=0}^{K-2} ((N-1) sum_j r_j C(j,s) + 1), or None."""
    N = n * n
    exact_int = all(isinstance(f, int) for f in F)
    lhs = 1 if exact_int else Fraction(1)
    for f in F:
        lhs *= f
    rhs = 1
    best = None
    L = len(F)
    for s in range(n - 1):
        rhs *= (N - 1) * sum(r_list[j] * comb(j, s) for j in range(L)) + 1
        if lhs > rhs:
            best = s + 2
        else:
            break
    return best


def lower_bound_chain(n):
    """Exact K >= 2 from the interleaved-dipole construction for any supported n, else None."""
    if n % 4 == 0 and n >= 8:
        pass
    elif n % 4 == 2 and n >= 18:
        pass
    elif n % 2 == 1 and n >= 25:
        pass
    else:
        return None
    S, H, D = square(n)
    F, r_list = subset_sum_counts(S, H, D)
    return best_K(n, F, r_list)


def lower_bound_chain_analytic(n):
    """Exact K >= 2 from eq. (11) using the analytical bound |F_j| > q m^2 / 96, else None.
    Note: includes j = 2D-2 (q = D-1 < 2m, which satisfies Lemma 3.14) and extends to odd 25 <= n <= 33
    using D = H-5 for 25 <= n <= 31 and D = H-3 for n = 33."""
    if n % 4 == 0 and n >= 8:
        H = D = n // 2
    elif n % 4 == 2 and n >= 18:
        H = n // 2
        D = H - 7
    elif n % 2 == 1 and n >= 25:
        K_bot = {1: 7, 3: 5, 5: 3, 7: 9}[n % 8]
        H = (n - K_bot) // 2
        D = H - 3 if n >= 33 else H - 5
    else:
        return None
    m = H // 2
    r_list = [sum(1 for r in range(H) if r % 2 == j % 2) for j in range(2 * D - 1)]
    Fb = [max(Fraction(1), Fraction((j // 2) * m * m, 96)) if (1 <= j // 2 < 2 * m) else Fraction(1)
          for j in range(2 * D - 1)]
    return best_K(n, Fb, r_list)


if __name__ == "__main__":
    if sys.argv[1:]:
        ns = [int(a) for a in sys.argv[1:]]
    else:
        ns = [8, 12, 16, 18, 20, 22, 24] + list(range(25, 103)) + [199, 200, 201, 202, 400]
    print("  n  mod4    H    D  K(exact |F_j|)  K(bound q m^2/96)  sqrt(12 n)")
    for n in ns:
        S, H, D = square(n)
        check(S, H)
        F, r_list = subset_sum_counts(S, H, D)
        check_counting(S, H, D, F)
        m = H // 2
        Fb = [max(Fraction(1), Fraction((j // 2) * m * m, 96)) if (1 <= j // 2 < 2 * m) else Fraction(1)
              for j in range(2 * D - 1)]
        ke = best_K(n, F, r_list)
        kb = best_K(n, Fb, r_list)
        print(f"{n:3d}  {n % 4:4d}  {H:3d}  {D:3d}  {str(ke):>14s}  {str(kb):>17s}  {(12 * n) ** 0.5:10.1f}",
              flush=True)
