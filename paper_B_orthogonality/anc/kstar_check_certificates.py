#!/usr/bin/env python3
"""Check kstar_certificates.json and archived lower-bound witnesses (exact arithmetic, standard library only):
    python3 kstar_check_certificates.py

1. Upper-bound certificates (14 <= n <= 40, kstar_certificates.json):
   Every basis vector and listed lattice vector is checked to consist of exact Python ints of length n,
   to lie in Lambda_{n,k}, and to preserve the exact rational Gram determinant of the standard basis
   {t^i (t-1)^{k+1}} (certifying index 1). The vector list of each n is checked to be complete: empty if
   min |b_i*|^2 > R^2, else equal to the exact rational Fincke--Pohst enumeration of all nonzero lattice
   vectors (v and -v both listed) with |v|^2 <= R^2; and each listed vector violates eq. (10) on a valid
   subset J subset {0,...,n-1} of size p (1 <= p < n) with no duplicate or out-of-range indices.

2. Lower-bound witnesses (5 <= n <= 13 in data_witnesses_variances.json; 14 <= n <= 40 in kstar_witnesses.json):
   Every witness is checked in exact integer arithmetic to be a permutation of {1,...,n^2} with all row sums
   equal to M(n), nonzero column-deviation vector gamma, and exact binomial-moment vanishing (t-1)^{k*(n)} | P_gamma,
   matching the certified upper bound k*(n) for every 14 <= n <= 40 (and n - 1 for 5 <= n <= 13)."""
import json, os
from fractions import Fraction as F
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))


def is_int_vec(v, n):
    return isinstance(v, list) and len(v) == n and all(type(x) is int for x in v)


def gso(B):  # exact Gram--Schmidt: squared norms |b_i*|^2 and coefficients mu[i][j], j < i
    Bs, out, mu = [], [], []
    for b in B:
        v, mu_i = [F(x) for x in b], []
        for u, nu in zip(Bs, out):
            m = sum(a * c for a, c in zip(b, u)) / nu
            v = [a - m * c for a, c in zip(v, u)]
            mu_i.append(m)
        Bs.append(v); out.append(sum(a * a for a in v)); mu.append(mu_i)
    return out, mu


gs_norms = lambda B: gso(B)[0]


def ball(B, R2):  # Fincke--Pohst: every nonzero v = sum x_i b_i with |v|^2 = sum_i (x_i - c_i)^2 |b_i*|^2 <= R2, exact
    nrm, mu = gso(B); d, found = len(B), []
    def rec(i, x, rem):  # x = (x_{i+1}, ..., x_{d-1}) fixed; rem = R2 minus their contribution
        if i < 0:
            if any(x):
                found.append(tuple(sum(xi * b[j] for xi, b in zip(x, B)) for j in range(len(B[0]))))
            return
        c = -sum(mu[j][i] * x[j - i - 1] for j in range(i + 1, d))
        for step in (-1, 1):  # all integers t with (t - c)^2 |b_i*|^2 <= rem: walk outward from floor(c)
            t = c.numerator // c.denominator + (step > 0)
            while (t - c) ** 2 * nrm[i] <= rem:
                rec(i - 1, [t] + x, rem - (t - c) ** 2 * nrm[i]); t += step
    rec(d - 1, [], F(R2))
    return found


def prod(xs):
    p = F(1)
    for x in xs:
        p *= x
    return p


def in_lattice(g, k, n):
    return is_int_vec(g, n) and all(sum(comb(j, r) * g[j] for j in range(n)) == 0 for r in range(k + 1))


def check_witness_square(S, n, k_req):
    assert isinstance(S, list) and len(S) == n and all(is_int_vec(row, n) for row in S), f"malformed square at n={n}"
    N = n * n; M = n * (N + 1) // 2
    assert sorted(v for row in S for v in row) == list(range(1, N + 1)), f"not a permutation at n={n}"
    rho = [sum(row) - M for row in S]
    gam = [sum(S[i][j] for i in range(n)) - M for j in range(n)]
    assert not any(rho), f"nonzero row deviation at n={n}"
    assert any(gam), f"semi-magic (gamma == 0) cannot be a witness at n={n}"
    assert in_lattice(gam, k_req - 1, n), f"witness fails degree-{k_req - 1} conditions at n={n}"
    return gam


def verify_all(cert, wit_small, wit_14_40):
    assert set(cert.keys()) == {str(n) for n in range(14, 41)}, "certificate keys must be canonical '14'..'40'"
    certified_k = {}
    for key, c in sorted(cert.items(), key=lambda t: int(t[0])):
        assert type(c['k']) is int and isinstance(c['R2'], (int, str)) and type(c['R2']) is not bool
        n, k, B, N = int(key), c['k'], c['basis'], int(key) ** 2
        assert 1 <= k <= n - 2
        assert isinstance(B, list) and len(B) == n - k - 1 and all(in_lattice(b, k, n) for b in B)
        R2, nrm = F(c['R2']), gs_norms(B)
        std = [[0] * i + [(-1) ** (k + 1 - j) * comb(k + 1, j) for j in range(k + 2)] + [0] * (n - k - 2 - i)
               for i in range(n - k - 1)]
        assert R2 == F(n ** 5 * (n * n - 1), 12)
        assert prod(nrm) == prod(gs_norms(std)), 'basis does not generate Lambda_{n,k}'
        assert [str(t) for t in nrm] == c['gs_norms_sq']
        assert isinstance(c['vectors'], list)
        if min(nrm) > R2:
            assert not c['vectors']
        else:
            found = ball(B, R2)
            assert len(found) == len(set(found)) == len(c['vectors']) and set(found) == {tuple(v['gamma']) for v in c['vectors']}
        for v in c['vectors']:
            g, p, J, sgn = v['gamma'], v['p'], v['J'], v['sign']
            assert is_int_vec(g, n) and in_lattice(g, k, n) and any(g) and sum(x * x for x in g) <= R2
            assert type(p) is int and 1 <= p < n and sgn in ('+', '-')
            assert isinstance(J, list) and len(J) == p and len(set(J)) == p and all(type(j) is int and 0 <= j < n for j in J)
            s = sum(g[j] for j in J) * (1 if sgn == '+' else -1)
            assert 2 * s > p * n * (N - p * n), 'listed vector satisfies (10)'
        certified_k[n] = k
        tail = ', each violates (10)' if c['vectors'] else ''
        print('n=%d k=%d: basis of Lambda_{n,k} ok, min|b*|^2/R^2 = %.3f, %d vectors in the ball (%s)%s'
              % (n, k, float(min(nrm) / R2), len(c['vectors']),
                 'min |b*|^2 > R^2' if min(nrm) > R2 else 'complete by enumeration', tail))

    small_sq = wit_small['witnesses_k_star_n_minus_1']['squares']
    assert set(small_sq.keys()) == {str(n) for n in range(5, 14)}, "small witnesses must be canonical '5'..'13'"
    for n in range(5, 14):
        gam = check_witness_square(small_sq[str(n)], n, n - 1)
        assert gam == [(-1) ** j * comb(n - 1, j) for j in range(n)]

    assert set(wit_14_40.keys()) == {str(n) for n in range(14, 41)}, "14..40 witnesses must be canonical '14'..'40'"
    for n in range(14, 41):
        rec = wit_14_40[str(n)]
        assert type(rec['n']) is int and rec['n'] == n and type(rec['kstar']) is int and rec['kstar'] == certified_k[n]
        gam = check_witness_square(rec['square'], n, certified_k[n])
        expected_g = rec['gamma'] if isinstance(rec['gamma'], list) else json.loads(rec['gamma'])
        assert is_int_vec(expected_g, n) and gam == expected_g

    print('all upper-bound certificates (14 <= n <= 40) and lower-bound witnesses (5 <= n <= 40) verified')


if __name__ == '__main__':
    cert = json.load(open(os.path.join(HERE, 'kstar_certificates.json')))
    wit_small = json.load(open(os.path.join(HERE, 'data_witnesses_variances.json')))
    wit_14_40 = json.load(open(os.path.join(HERE, 'kstar_witnesses.json')))
    verify_all(cert, wit_small, wit_14_40)
