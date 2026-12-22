# Point-by-Point Response to Adversarial Referees & Handling Editor

- **Manuscript:** *Polynomial Moments of Magic Squares and the Permutation Threshold* (34 pages, 3 figures, 4 tables)
- **Author:** Kyle Elliott Mathewson
- **Addressed Reports:**
  - Handling Editor Synthesis ([editorial_decision_deloera.md](file:///Users/kylemathewson/MagicGem/paper_B_orthogonality/review_notes/adversarial_round_2026/editorial_decision_deloera.md))
  - Referee 1 — Erdélyi tradition ([referee_1_erdelyi.md](file:///Users/kylemathewson/MagicGem/paper_B_orthogonality/review_notes/adversarial_round_2026/referee_1_erdelyi.md))
  - Referee 2 — Beck tradition ([referee_2_beck.md](file:///Users/kylemathewson/MagicGem/paper_B_orthogonality/review_notes/adversarial_round_2026/referee_2_beck.md))
  - Referee 3 — McKay tradition ([referee_3_mckay.md](file:///Users/kylemathewson/MagicGem/paper_B_orthogonality/review_notes/adversarial_round_2026/referee_3_mckay.md))
  - Referee 4 — Mossinghoff tradition ([referee_4_mossinghoff.md](file:///Users/kylemathewson/MagicGem/paper_B_orthogonality/review_notes/adversarial_round_2026/referee_4_mossinghoff.md))

---

## 1. Response to Tier 1 Mandatory Mathematical, Statistical & Code Fixes

1. **Erroneous final sentence of Corollary 4.5's proof (`sections/random.tex`, line 149; Ref. 3):**
   - *Action:* Deleted the stray sentence claiming a joint limit law for $(N^3\Efour(Z_\pi), N^3\Efull(Z_\pi))$, and connected Bolthausen's Berry–Esseen bound (`bolthausen1984`) explicitly to the $O(n^{-1/2})$ normal-approximation rate of the diagonal terms.

2. **Lattice covolume-$1$ proof (`sections/computations.tex`, Section 5.1; Refs. 2, 3):**
   - *Action:* Replaced the flawed single-swap argument with an explicit, rigorous proof for every $n \ge 3$. For $n \ge 4$, using $w(i,j) = (j, i, \mathbf{1}_{i=j}, \mathbf{1}_{i+j=n-1})$, the explicit off-diagonal adjacent pairs $w(0,2)-w(0,1)=e_1$ and $w(2,0)-w(1,0)=e_2$ yield $e_1, e_2$ directly, after which $w(0,0)-w(0,1) = (-1,0,1,0) \equiv e_3 \pmod{\Z e_1}$ and $w(0,n-1)-w(0,n-2) = (1,0,0,1) \equiv e_4 \pmod{\Z e_1}$ generate $e_3, e_4$. For $n = 3$ (where no two off-diagonal cells are adjacent), we exhibit four explicit weight differences of determinant $\pm 1$, and note covolume $1$ for the 2D projections $(U_1,U_2)$ and $(U_3,U_4)$ as well.

3. **Interval-endpoint logical gap in Appendix B (`sections/appendix.tex`, odd-$n$ proof; Refs. 1, 2):**
   - *Action:* Explicitly proved that all four endpoints $\mu_1 \pm W_1$ and $sn^2 - (\mu_2 \pm W_2)$ are **integers congruent to $k_1 a_1 \pmod 3$** (since $\mu_1 - W_1 = k_1 a_1 + 3\binom{k_1}{2}$, $2W_1 \in 3\Z$, and $sn^2 - (\mu_2 \mp W_2) \equiv sn^2 - k_2 a_2 \equiv k_1 a_1 \pmod 3$), closing the real-endpoint gap completely.

4. **Statistical attribution in Remark 4.6 & genuine local-limit conjecture in Section 6 (`sections/random.tex`, `sections/discussion.tex`; Ref. 3):**
   - *Action:* Rewrote Remark 4.6 by dividing eq. (16) by $V_{\chi^2}$ and comparing directly against i.i.d. uniform entries drawn *with* replacement ($\Var_{\mathrm{iid}}(z^{\mathsf T}Az) = 2\sigma^4\tr(A^2) + \kappa_4\sigma^4\sum_a A_{aa}^2$, $\kappa_4 \to -6/5$). This separates marginal uniform platykurtosis ($60\%$ of the $-2/n$ deficit for $\Efull$ and $51\%$ of the $-82/(25n^2)$ deficit for $\Efour$) from negative correlations under sampling without replacement, and attributes the $O(n^{-1})$ vs. $O(n^{-2})$ contrast accurately to the effective-rank ratio $r_{\mathrm{eff}}/N$. In Section 6, the local-limit open problem now states $|L_n| = (1 + o(1))\, N!\,(2\pi)^{-2}\det(\Sigma_U)^{-1/2}$ ($|L_n|/G_n \to 1$).

5. **Amoroso (1995) discrepancy, Bombieri–Vaaler (1987), Mignotte (1982), and Erdélyi (2016) (`sections/theory.tex`, Section 3.3; Ref. 1):**
   - *Action:* Removed Footnote 1 and integrated the exact regime discussion transparently into the main text of Section 3.3 (eliminating all unhedged `"as stated"` invocations across `introduction.tex`, `theory.tex`, and `discussion.tex`). Clarified that Bombieri–Vaaler's Siegel-lemma determinant bound alone gives the same constant $\sqrt{12}$ as Dirichlet's box principle, whereas Amoroso's exponent $\frac14$ ($\sqrt{24}$) relies on cyclotomic vanishing in an auxiliary proof regime $\sqrt{D\log D}/K \to 0$ above $K \asymp \sqrt{D}$. Added the symmetrisation explanation for Mignotte's $(4+o(1))\sqrt{n\log n}$ bound, discussed feeding the $\ell^2$/$\ell^\infty$ bounds of Lemma 3.9 into Coppersmith–Rivlin $\ell^p$ upper bounds, and accurately credited `erdelyi2016` (Thms. 2.1–2.2) for sharp $\ell^p$ Coppersmith–Rivlin upper bounds alongside matching real-polynomial constructions.

6. **Computer-assisted proof hardening & epistemic hedging (`anc/kstar_check_certificates.py`, `anc/kstar_upper_second/lattice.py`, `sections/theory.tex`, `anc/README.md`; Ref. 4):**
   - *Action:*
     - Hardened `anc/kstar_check_certificates.py` with strict `type(x) is int` and `len(b) == n` checks, `type(p) is int and 1 <= p < n`, `len(J) == p == len(set(J))`, and `0 <= j < n` assertions (verified by 4 negative tamper unit tests), and added end-to-end sub-second exact verification of every lower-bound witness for $5 \le n \le 13$ and $14 \le n \le 40$.
     - Added an exact rational Gram-determinant unimodularity assertion inside `lll(B)` in `anc/kstar_upper_second/lattice.py`.
     - Uniformly hedged all $n > 40$ values as uncertified candidates $U(50)=30$, $U(80)=39$, $U(100)=45$ in `sections/theory.tex` (lines 121 & 398).
     - Reconciled the odd-$n$ threshold ($n \ge 35$ in Proposition 3.15 vs. the verified $25 \le n \le 33$ computational extension using $D = H-5$ for $25 \le n \le 31$ and $D = H-3$ for $n = 33$) consistently across Figure 2's caption, Appendix A, Appendix B, and `anc/README.md`.

---

## 2. Response to Tier 2 Substantive Structural, Geometric & Probabilistic Improvements

1. **Unified Two-Track Filtration ($\mathcal{Z}_k(n)$ and $\mathcal{M}_k(n)$) & Complete $n=3, 4$ Filtration Ladders (Path A; Editor, Refs. 1, 2):**
   - *Action:* Introduced the parallel diagonal-sliced filtration $\mathcal{M}_k(n) = \mathcal{Z}_k(n) \cap \{\delta_{\mathrm m} = \delta_{\mathrm a} = 0\}$ and its magic permutation threshold $k_{\mathrm{mag}}^*(n) \le k^*(n)$ across Sections 1, 2, 3.2, 3.5, 5.1, and 6.
   - Exhibited the row-permuted $4\times 4$ witness in Section 3.5 with $\rho = 0$, $\delta_{\mathrm m} = \delta_{\mathrm a} = 0$, and $\gamma = (1,-3,3,-1)$, proving by hand that $k_{\mathrm{mag}}^*(4) = 3 = k^*(4)$ (in contrast to $k_{\mathrm{mag}}^*(3) = 1 < 2 = k^*(3)$ from Proposition 5.1).
   - Extended both `anc/lowmode_enum.c` (C, pthreads) and `anc/lowmode_recount.py` (independent NumPy) with modes `Z2` and `M2`, computing and cross-verifying the exact intermediate $k=2$ counts $|\mathcal{Z}_2(4)| = 11{,}088{,}656$ and $|\mathcal{M}_2(4)| = 92{,}832$ (Proposition 5.3), and explaining why every member of $\mathcal{Z}_2(4)$ and $\mathcal{M}_2(4)$ has either $0$ or $4$ balanced rows.
   - Removed the standalone tangential `Subsection 5.2 (Single swaps)`, folding the single-transposition increment formula concisely into Section 2.2.

2. **Fourth-Cumulant Edgeworth Expansion via Proposition 4.3 (`sections/computations.tex`, `anc/gaussian_estimate.py`; Editor, Ref. 3):**
   - *Action:* Expressed the 4-variate fourth-cumulant Edgeworth factor at $0$ directly via the whitened Mahalanobis quadratic form $Q = (U - \mu_U)^{\mathsf T} \Sigma_U^{-1} (U - \mu_U) = z^{\mathsf T} A_{\mathrm{mah}} z$ as $c_n^{\mathrm{Edg}} = 1 + \frac{\Var(Q) - 8}{8}$, and applied Proposition 4.3 symbolically in `anc/gaussian_estimate.py` to obtain exact rational closed forms for odd and even $n$ ($1 - \frac{3}{10n} - \frac{207}{50n^2} + O(n^{-3})$ for odd $n$ and $1 - \frac{3}{10n} - \frac{96}{25n^2} + O(n^{-3})$ for even $n$), matching the $n=5, 6$ Monte Carlo ratios within standard error ($0.771$ vs. $0.760 \pm 0.045$ at $n=5$).

3. **Permutohedron $\Pi(v)$ & Inside-Out Polytope Positioning (`sections/introduction.tex`, `sections/background.tex`, `sections/theory.tex`; Editor, Ref. 2):**
   - *Action:* Separated non-negative magic-square Ehrhart cones/polytopes (`stanley1973magic`, `ehrhart1973magic`, `ahmed2003polyhedral`) from distinct-entry inside-out polytopes (`beck2006insideout`, `beck2010enumeration`, accurately crediting Beck–van Herick's inside-out Ehrhart quasipolynomial in Section 2.4), and identified the column-feasibility region \eqref{eq:col_feasible} via Rado's theorem as the permutohedron $\Pi(v) = \operatorname{conv}\{\pi(v) : \pi \in S_n\}$, formulating $U(n)$ and Conjecture 3.16 cleanly via $\Lambda_{n,k} \cap \Pi(v)$.

4. **Critical Realisability Discussion for Conjecture 3.16 (`sections/theory.tex`, Section 3.5; Refs. 1, 4):**
   - *Action:* Added a candid analysis after Conjecture 3.16 examining near-extremal tight-slack obstructions (highlighting $n=42$, unique vector in $(\Lambda_{42,26}\cap\Pi(v))\setminus\{0\}$ up to sign with slack $7$ at $p=3$), realisability of at least one vs. every vector, and the role of $\rho = 0$ vs. nonzero $\rho \in \Lambda_{n,U(n)-1}\cap\Pi(v)$.

5. **Parity Invariant $K_0 \equiv -n \pmod 8$ & Symbol Cleanup in Appendix B (`sections/appendix.tex`; Refs. 2, 4):**
   - *Action:* Derived up front why even weight sum on $[w_0, w_{\mathrm{end}}]$ combined with odd $H = (n - K_0)/2$ uniquely forces $K_0 n \equiv -1 \pmod 8 \iff K_0 \equiv -n \pmod 8$ (hence $K_0 \in \{7,5,3,9\}$), and renamed local variables ($K \to K_0$, $x \to z$, $S \to s_0$, $n = 8q_0 + r_0$, $\sigma \to d_{\mathrm{rem}}$) to eliminate every symbol collision.

---

## 3. Response to Tier 3 Minor Technical & Documentation Polish

- Fixed `\Cref{prop:chain}` $\to$ `\Cref{thm:perm_threshold}(a),(b)` in `introduction.tex`; wrote $\alpha \in (0,\sqrt{12})$, justified $\sum_{t=1}^k t\log t \ge \int_1^k x\log x\,dx > \int_0^k x\log x\,dx$, specified real/complex polynomials in Lemma 3.10, noted the $j=2D-2$ pairing in Theorem 3.8(b), added the sharp $n=17$ Parseval note ($\max_j|\gamma_j|=2002\le 2312$) in Theorem 3.8(c), removed the repeated majorisation proof in Theorem 3.8(d), and added the $p=0$ parenthetical in Appendix B.
- Fixed the row-major grid identification with $S_{n^2}$ in Section 2.1, noted entry-complementation symmetry $S \mapsto 17-S$ for Table 4, stated the refinement order on $\Pi_4$ and $N = n^2 \ge 9 \ge 4$ in Section 4.2, noted exact $\det(\Sigma_U)^{1/2}$ evaluation and $1\sigma$ Poisson standard errors in Section 5.1, clarified macOS vs. Linux provenance in Appendix A, added constant-sign and `12 | n^5(n^2-1)` guards in `anc/kstar_chain.py` and `anc/kstar_beyond40.py`, and fixed the stale title and broken Markdown table in `anc/README.md`.
