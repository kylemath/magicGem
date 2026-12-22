"""Generate Figure 1 (fig_kstar.pdf) for "Polynomial Moments of Magic Squares and the Permutation Threshold"."""

import json, math, os, re, sys
import numpy as np
import matplotlib.pyplot as plt
import figstyle as fs
from figstyle import *

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, '..', 'figures')
os.makedirs(FIG, exist_ok=True)


def lower_bound_34(n):
    """Precursor non-overlapping-dipole bound (superseded by lower_bound_chain for Proposition 3.10; uses Lemma B.1)."""
    from math import comb
    if n % 2 == 0:
        h = n // 2
        if h % 2 == 1 and h < 7:
            return None
        r = [n // 2] * (n // 2)
    else:
        if n < 9:
            return None
        Q = (n - 3) // 2
        r = [min(2 * q, n - 4 - 2 * q, (n - 9) // 2) + 1 for q in range(Q)]
    N = n * n; lhs = 1
    for rq in r:
        lhs *= -(-rq // 2) + 1
    best = None; K = 2
    while True:
        rhs = 1
        for s in range(K - 1):
            rhs *= (N - 1) * sum(r[q] * comb(q, s) for q in range(len(r))) + 1
        if lhs > rhs:
            best = K; K += 1
        else:
            return best


def fig_kstar():
    """k*(n): (a) exact values (n<=40), computer-assisted upper bounds U(n) (41<=n<=100), Theorem 3.3(a) bound, n-1,
    the lower bounds given by eq. (5) (Lemma 3.8) for the interleaved-dipole squares of Proposition 3.10 across
    all residue classes (exact |F_j| and analytical bound q m^2/96, kstar_chain.py), and sqrt(12n);
    (b) the same values divided by sqrt(n) and by sqrt(n log n)."""
    from kstar_chain import lower_bound_chain, lower_bound_chain_analytic
    jp = os.path.join(HERE, 'kstar_verify.json')
    if os.path.exists(jp):
        d = json.load(open(jp))
    else:  # partial run: parse the log
        U = {int(m.group(1)): int(m.group(2)) for m in re.finditer(r'^(\d+) U\(n\) = (\d+)', open(os.path.join(HERE, 'kstar_verify.log')).read(), re.M)}
        d = {'upper_bounds': U, 'exact': {n: U[n] for n in U if n <= 40}}
    exact = {int(k): v for k, v in d['exact'].items()}
    for n in range(3, 14): exact[n] = n - 1
    up = {int(k): v for k, v in d['upper_bounds'].items() if int(k) > 40}
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(TEXTWIDTH, 2.35), gridspec_kw=dict(width_ratios=[1.35, 1]))
    nmax = max(up) if up else 40
    ns = np.arange(3, nmax + 1)
    ax.plot(ns, ns - 1, color=GREY, lw=0.9, ls='--', label=r'$n-1$ (real $z$)')
    A = np.floor(np.sqrt(2 * (ns - 1) * np.log(ns ** 4 / 4.0)))
    ax.plot(ns, A, color=VERM, lw=1.0, label=r'upper bound, Thm. (a)')
    la = {n: lower_bound_chain_analytic(n) for n in range(8, nmax + 1)}
    xa = [n for n in sorted(la) if la[n] is not None and la[n] >= 2]
    ax.plot(xa, [la[n] for n in xa], 's', color=GREEN, ms=2.0, mfc='white', mew=0.55, label=r'(5), bound $qm^2/96$')
    lc = {n: lower_bound_chain(n) for n in range(8, nmax + 1)}
    xc = [n for n in sorted(lc) if lc[n] is not None and lc[n] >= 2]
    ax.plot(xc, [lc[n] for n in xc], 'x', color=GREEN, ms=2.4, mew=0.65, label=r'(5), exact $|F_j|$')
    ax.plot(ns, np.sqrt(12 * ns), color=GREEN, lw=1.0, ls=':', label=r'$\sqrt{12n}$')
    xe = sorted(exact); ax.plot(xe, [exact[n] for n in xe], 'o', color=BLUE, ms=3.0, label=r'$k^*(n)$, exact')
    xu = sorted(up); ax.plot(xu, [up[n] for n in xu], 'o', color=BLUE, ms=3.0, mfc='white', mew=0.7, label=r'$U(n)$, not certified')
    ax.set_xlim(0, nmax + 2); ax.set_ylim(0, 0.78 * nmax)
    ax.set_xlabel('$n$'); ax.set_ylabel('degree $k$')
    ax.legend(loc='upper left', fontsize=5.4, handlelength=1.5, labelspacing=0.14, borderaxespad=0.25, frameon=False)
    ax.grid(True, color=LGREY, lw=0.5); ax.set_axisbelow(True)
    panel_label(ax, '(a)', x=-0.13)
    # (b) normalised values
    vals = dict(exact); vals.update(up)
    xx = sorted(vals)
    r1 = [vals[n] / math.sqrt(n) for n in xx]; r2 = [vals[n] / math.sqrt(n * math.log(n)) for n in xx]
    fe = [n <= 40 for n in xx]
    for r, col, lab in ((r1, BLUE, r'$k/\sqrt{n}$'), (r2, VERM, r'$k/\sqrt{n\log n}$')):
        bx.plot([n for n, f in zip(xx, fe) if f], [v for v, f in zip(r, fe) if f], 'o', color=col, ms=2.4, label=lab + ', exact')
        bx.plot([n for n, f in zip(xx, fe) if not f], [v for v, f in zip(r, fe) if not f], 'o', color=col, ms=2.4, mfc='white', mew=0.6, label=lab + r', $U(n)$')
    bx.axhline(2 * math.sqrt(2), color=VERM, lw=0.8, ls='--', label=r'$2\sqrt2$ (\textrm{Thm.\ (a)})' if plt.rcParams.get('text.usetex') else r'$2\sqrt{2}$, bound (a)')
    bx.set_xlim(0, nmax + 2); bx.set_ylim(0, 5.2)
    bx.set_xlabel('$n$'); bx.set_ylabel('scaled threshold')
    bx.legend(loc='lower right', fontsize=5.6, handlelength=1.4, labelspacing=0.15, ncol=1)
    bx.grid(True, color=LGREY, lw=0.5); bx.set_axisbelow(True)
    panel_label(bx, '(b)', x=-0.13)
    fig.subplots_adjust(left=0.065, right=0.99, top=0.91, bottom=0.17, wspace=0.22)
    fig.savefig(os.path.join(FIG, 'fig_kstar.pdf'))
    plt.close(fig)
    print('kstar figure written; analytic:', {n: la[n] for n in xa if n in (24, 35, 40, 60, 80, 99, 100)},
          ' exact |F_j|:', {n: lc[n] for n in xc if n in (8, 18, 25, 39, 40, 41, 42, 99, 100)})
    r2 = {n: vals[n] / math.sqrt(n * math.log(n)) for n in range(20, nmax + 1)}
    print('  k/sqrt(n): %.2f at n = 14, %.2f at n = %d;  k/sqrt(n log n) over 20 <= n <= %d: min %.3f (n = %d), max %.3f (n = %d)'
          % (vals[14] / math.sqrt(14), vals[nmax] / math.sqrt(nmax), nmax, nmax, min(r2.values()), min(r2, key=r2.get),
             max(r2.values()), max(r2, key=r2.get)))
    for n in (13, 20, 30, 40, 50, 60, 70, 80, 90, 100):
        print('  n = %3d  k = %2d  k/sqrt(n) = %.3f  k/sqrt(n log n) = %.3f' % (n, vals[n], vals[n] / math.sqrt(n), vals[n] / math.sqrt(n * math.log(n))))


if __name__ == '__main__':
    fig_kstar()
