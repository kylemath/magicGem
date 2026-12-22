# Referee Report — Round 2 Re-Review (Simulated Peer Review)

- **Simulated Referee Persona:** Research tradition of **Brendan D. McKay** *(combinatorial probability, asymptotic enumeration of matrices with prescribed margins, and rigorous local limit theorems; simulated Round 2 peer review in this scholar's methodology and standards, not an actual letter from the living individual)*
- **Domain Focus:** Sections 4–5 (random arrangements, exact permutation variances, limit laws, local-limit heuristic, and fourth-cumulant Edgeworth expansion), Appendices A & C, `anc/gaussian_estimate.py`, and related framing in Sections 1, 2, and 6
- **Manuscript Title:** *Polynomial Moments of Magic Squares and the Permutation Threshold*
- **Round 1 Recommendation $\to$ Round 2 Recommendation:** **Major Revision $\to$ Minor Revision** *(all structural and conceptual concerns are resolved, and the new Edgeworth derivation is mathematically sound; however, three localized mathematical errors—one remaining from Round 1 and two newly introduced during revision—must be corrected and verified by the editor before acceptance)*

---

## Executive Summary

The author has responded constructively and substantively to the Round 1 reports. Within my probabilistic and enumerative remit, the most serious Round 1 flaws have been addressed well: the erroneous final sentence of Corollary 4.5 has been removed, the prose interpretation of the finite-$n$ variance deficit in Remark 4.6 now properly separates discrete-uniform excess kurtosis from sampling without replacement and effective-rank scaling, the local-limit conjecture in Section 6 is now accurately stated with $|L_n|/G_n \to 1$, and the introduction of the parallel diagonal-sliced filtration $\mathcal{M}_k(n)$ alongside the complete $n=3,4$ filtration ladders and the newly added fourth-cumulant Edgeworth derivation substantially elevates the depth and internal cohesion of Sections 4–5.

In particular, I audited the new **Mahalanobis quadratic-form derivation** of the fourth-cumulant Edgeworth factor (`sections/computations.tex`, lines 102–116; `anc/gaussian_estimate.py`) from first principles—checking the multivariate Hermite contraction, the exact whitening identity with no omitted cross-covariance terms, symbolic rational simplifications for both parities, individual standardized fourth cumulants, and a brute-force enumeration over all $9! = 362{,}880$ permutations at $n=3$. That entire derivation and every exact rational formula in `computations.tex` lines 105–115 are **completely correct** and genuinely elegant.

Nevertheless, a line-by-line adversarial audit uncovered **three concrete mathematical errors** in the revised text that prevent immediate acceptance:

1. **Spurious $N^{-1/2}$ factor (and omitted $b$-dependence) in Bolthausen's Berry–Esseen bound (`sections/background.tex`, line 132 — *newly introduced*):** Writing $O(N^{-1/2}\max|a_i-\bar a|/\|a-\bar a\|_2)$ with the Euclidean norm $\|\cdot\|_2$ is off by a factor of $N^{1/2}=n$ and directly contradicts the parenthetical $O(n^{-1/2})$ and $O(n^{-1})$ rates stated in the same sentence.
2. **Factor-of-$2$ algebra error in the exact variance-ratio identity of Remark 4.6 (`sections/random.tex`, line 165 — *newly introduced*):** The displayed equation writes $-\frac{2(2N+3)}{5N(N+1)}\frac{(\tr A)^2}{\tr(A^2)}$ instead of $-\frac{2N+3}{5N(N+1)}\frac{(\tr A)^2}{\tr(A^2)}$, contradicting line 167 of the very same remark.
3. **Invalid unimodularity witness for $n=3$ in the lattice covolume-$1$ proof (`sections/computations.tex`, line 93 — *unresolved from Round 1*):** While the $n\ge 4$ covolume-$1$ proof is now rigorous, the four explicit $n=3$ weight differences claimed to have determinant $\pm 1$ actually have **determinant $-2$** (spanning only an index-$2$ sublattice of $\Z^4$). *(In full transparency, this quadruple was copied from an unchecked parenthetical illustration in my own Round 1 report; it must still be replaced with a genuine determinant-$\pm 1$ basis.)*

Because every one of these three errors admits an immediate, localized one-line fix—accompanied by a handful of minor notational and asymptotic-precision polish items detailed below—I recommend **Minor Revision**, subject to editorial verification of the corrected formulas.

---

## Audit of Round 1 Issues

### Round 1 Major Critiques (Referee 3)

| # | Round 1 Issue | Status | Verification & Exact Line Evidence |
| :--- | :--- | :--- | :--- |
| **M1** | False, undefined, and self-contradictory final sentence in proof of Corollary 4.5 (`random.tex`, old line 149) | **Resolved** | Verified in `sections/random.tex`, lines 137–150. The stray sentence asserting a joint limit law for $(N^3\Efour(Z_\pi), N^3\Efull(Z_\pi))$ has been deleted. Every remaining step (Hoeffding's condition \eqref{eq:hoeffding_max}, $\tau_\ell$-normalisation, $C_n \to I_4$, Slutsky, Cramér–Wold, and continuous mapping on $\R^4$ giving $\Efour/\E[\Efour]\xrightarrow{d}\mathrm{Exp}(1)$) was re-checked and is completely rigorous. |
| **M2** | Flawed proof of lattice covolume $1$ in Section 5.1 (`computations.tex`, now line 93) | **Partially Resolved** | **For $n \ge 4$, Resolved:** With $w(i,j)=(j,i,\mathbf 1_{i=j},\mathbf 1_{i+j=n-1})$, cells $(0,1),(0,2),(1,0),(2,0),(0,n-2)$ are strictly off both diagonals for all $n\ge 4$, so $w(0,2)-w(0,1)=e_1$, $w(2,0)-w(1,0)=e_2$, $w(0,0)-w(0,1)=(-1,0,1,0)\equiv e_3 \pmod{\Z e_1}$, and $w(0,n-1)-w(0,n-2)=(1,0,0,1)\equiv e_4 \pmod{\Z e_1}$ rigorously span $\Z^4$ (determinant $+1$).<br>**For $n = 3$, Unresolved (still false):** Line 93 claims that $w(0,1)-w(0,0)=(1,0,-1,0)$, $w(1,0)-w(0,0)=(0,1,-1,0)$, $w(0,2)-w(0,1)=(1,0,0,1)$, and $w(2,1)-w(1,0)=(1,1,0,0)$ have determinant $\pm 1$. Direct expansion along the fourth coordinate yields $\det = -2 \ne \pm 1$! (I acknowledge candidly that this quadruple came from an unchecked parenthetical suggestion in my Round 1 report; nevertheless, as printed in the manuscript the $n=3$ proof fails.) Replacing $w(2,1)-w(1,0)$ by $w(1,1)-w(0,0)=(1,1,0,1)$—or using the four differences relative to $(0,0)$: $(1,0,-1,0)$, $(0,1,-1,0)$, $(2,0,-1,1)$, $(1,1,0,1)$—yields $\det = -1$ and closes the proof cleanly. |
| **M3** | Misstated local-limit conjecture in Section 6 (`discussion.tex`, line 13) & missing fourth-cumulant Edgeworth correction (`computations.tex`, lines 102–116) | **Resolved** *(minor polish)* | `sections/discussion.tex`, line 13 now states the genuine local-limit conjecture $|L_n|=(1+o(1))\,N!\,(2\pi)^{-2}\det(\Sigma_U)^{-1/2}$ ($|L_n|/G_n\to 1$), together with the open growing-dimension CLT for $(\Efull-\E[\Efull])/\sqrt{\Var(\Efull)}\xrightarrow{d}\mathcal N(0,1)$. `sections/computations.tex`, lines 102–116 and `anc/gaussian_estimate.py` give a complete, verified fourth-cumulant Edgeworth derivation (audited in detail below). Two small expository polish items remain (the $n=4$ wording in `discussion.tex` line 13 and a one-sentence caveat about $O(n^{-2})$ sixth-cumulant/squared-fourth-cumulant terms). |
| **M4** | Statistical misattribution of the variance deficit in Remark 4.6 (`random.tex`, lines 162–168) | **Partially Resolved** | **Prose attribution (line 167), Resolved:** Clearly separates discrete-uniform excess kurtosis ($\sum_a A_{aa}^2$, giving $60\%$ of $-2/n$ for $\Efull$ and $51\%$ of $-82/(25n^2)$ for $\Efour$, present even under i.i.d. sampling with replacement) from without-replacement negative correlations, and accurately explains the $O(n^{-1})$ vs.\ $O(n^{-2})$ scaling via $r_{\mathrm{eff}}/N$.<br>**Displayed equation (line 165), Newly Introduced Bug:** Line 165 displays $-\frac{2(2N+3)}{5N(N+1)}\frac{(\tr A)^2}{\tr(A^2)}$, which is **off by a factor of $2$** (see Newly Introduced Issue #2 below). |
| **M5** | Modest probabilistic depth & structural cohesion of Sections 4–5 | **Resolved** | Adopting Path A—the parallel filtration $\mathcal{M}_k(n)$, exact $n=4$ ladder counts $|\mathcal{Z}_2(4)|=11{,}088{,}656$ and $|\mathcal{M}_2(4)|=92{,}832$, the Mahalanobis-form Edgeworth derivation reusing Proposition 4.3, and folding the tangential Section 5.2 into one verified sentence in `background.tex` line 83—noticeably tightens cohesion and raises the technical substance of Sections 4–5. |

### Round 1 Minor Comments (Referee 3) & Cross-Cutting Items

| # | Round 1 Minor / Cross-Cutting Item | Status | Verification & Exact Line Evidence |
| :--- | :--- | :--- | :--- |
| **m1** | State refinement order on $\Pi_4$ (`random.tex`, line 86) | **Resolved** | Line 86 explicitly defines refinement from $1\|2\|3\|4$ up to $1234$ ("so $\nu\ge\nu'$ means $\nu$ merges blocks of $\nu'$"). |
| **m2** | Clarify exact vs.\ asymptotic $\det(\Sigma_U)^{1/2}$ in Section 5.1 (`computations.tex`, line 100) | **Resolved** | Line 100 explicitly states "with the *exact* determinant $\det(\Sigma_U)^{1/2}$ from \eqref{eq:ww_identity}" and reports exact-determinant values $G_3\approx 13.62$ ($0.588$) and $G_4\approx 1.824\times 10^7$ ($0.803$), all verified. |
| **m3** | Note 2D covolume $1$ for $(U_1,U_2)$ and $(U_3,U_4)$ (`computations.tex`, line 93) | **Resolved** | Added parenthetically on line 93 (follows immediately once 4D covolume $1$ is established for all $n\ge 3$; also checked by SNF in `anc/gaussian_estimate.py` through $n=8$). |
| **m4** | Clarify $N=n^2\ge 9\ge 4$ in Theorem 4.4 (`random.tex`, line 119) | **Resolved** | Line 119 now opens "Substituting $N=n^2\ge 9\ge 4$...". |
| **m5** | Connect or trim Bolthausen \cite{bolthausen1984} (`background.tex`, line 132; `random.tex`, line 152) | **Partially Resolved** | Connected to the $O(n^{-1/2})$ diagonal rate and $O(n^{-1})$ first-moment rate in `random.tex` line 152 (those rates are right), **but** the newly added rate formula on `background.tex` line 132 contains a **spurious $N^{-1/2}$ factor** and omits the dependence on $b$ (see Newly Introduced Issue #1 below). |
| **m6** | Clarify $1\sigma$ Poisson standard errors for $n=5,6$ MC (`computations.tex`, line 100) | **Resolved** *(tiny rounding note)* | Line 100 now explicitly identifies $1\sigma$ Poisson standard errors from $328$ hits in $10^{10}$ samples and $62$ hits in $2\times 10^{10}$ samples. Note a minor rounding discrepancy: $328$ hits gives relative $1\sigma$ SE $1/\sqrt{328}=5.52\%$, so the $1\sigma$ SE on the ratio $0.7599$ is $0.0420$ (not $0.045$, which appears to come from multiplying $0.760$ by the rounded $6\%$); similarly $62$ hits gives $0.7756\pm 0.0985$ (rounded to $0.776\pm 0.100$). |
| **X1** | Cross-referee checks: row-major $S_{n^2}$ (`background.tex`, line 7); folded single-swap formula (`background.tex`, line 83); Appendix C factorisations (`appendix.tex`, lines 175–176); $4\times 4$ witness for $k_{\mathrm{mag}}^*(4)=3$ (`computations.tex`, line 56) | **Resolved** | All four independently verified: row-major map $c\leftrightarrow ni+j+1$ is bijective; the single-swap identity $N^2(\Efull(S^{ab})-\Efull(S))=d^2\lambda(a,b)+2d(u_S(a)-u_S(b))$ with $\lambda(a,b)\in\{2,\dots,6\}$ is exact; the polynomial factorisations of $3p_2^2-6p_4$, $2p_4-p_2^2$, $\theta(12\|34)$, and $\theta(1234)$ in Appendix C check out identically in SymPy; and the $4\times 4$ witness in `theory.tex` line 327 has $\rho=0$, $\gamma=(1,-3,3,-1)$, and $\delta_{\mathrm m}=\delta_{\mathrm a}=0$, proving $k_{\mathrm{mag}}^*(4)=3$. |

---

## Audit of Newly Added Material & Newly Introduced Issues

### 1. Verification of the Fourth-Cumulant Edgeworth Derivation (`computations.tex`, lines 102–116; `anc/gaussian_estimate.py`)

I audited every step of the newly added Mahalanobis-form Edgeworth calculation both analytically and via independent Python/SymPy scripts:

1. **Vanishing third cumulants:** Under entry complementation $s \mapsto N+1-s$, we have $z \mapsto -z$ and hence $U-\mu_U = \widetilde W z \mapsto -(U-\mu_U)$. By uniformity on $S_N$, $U-\mu_U \stackrel{d}{=} -(U-\mu_U)$, so all odd joint moments and cumulants vanish identically. **Verified.**
2. **Exact Mahalanobis-form reduction (`computations.tex`, line 105):** For any zero-mean whitened vector $W = \Sigma_U^{-1/2}(U-\mu_U) \in \R^4$ with $\Cov(W) = I_4$ (so $\E[W_i W_j] = \delta_{ij}$ holds identically for *both* odd and even $n$, even though $U_3$ and $U_4$ are correlated at even $n$), inverting the cumulant-generating expansion $\varphi_W(t) = e^{-\|t\|_2^2/2}\bigl(1 + \frac{1}{24}\sum_{a,b,c,e}\kappa_{abce}t_a t_b t_c t_e + \cdots\bigr)$ at $0$ via Isserlis's theorem ($\E[Z_a Z_b Z_c Z_e] = \delta_{ab}\delta_{ce}+\delta_{ac}\delta_{be}+\delta_{ae}\delta_{bc}$ for $Z\sim\mathcal N(0,I_4)$) yields
   \[
   c_n^{\mathrm{Edg}} = 1 + \frac{3}{24}\sum_{i,j=1}^4 \kappa_{iijj} = 1 + \frac{1}{8}\sum_{i=1}^4 \kappa_{iiii} + \frac{1}{4}\sum_{1\le i < j \le 4}\kappa_{iijj}.
   \]
   Since $\kappa_{iijj} = \E[W_i^2 W_j^2] - \E[W_i^2]\E[W_j^2] - 2(\E[W_i W_j])^2 = \E[W_i^2 W_j^2] - 1 - 2\delta_{ij}$, there is **no missing cross-covariance term** $2(\E[W_i W_j])^2$ for $i\ne j$. Summing over all $1\le i,j\le 4$ gives
   \[
   \sum_{i,j=1}^4 \kappa_{iijj} = \E\!\left[\Bigl(\sum_{i=1}^4 W_i^2\Bigr)^2\right] - 3(4) - 4(3) = \E[Q^2] - 24 = \Var(Q) - 8
   \]
   (as $\E[Q] = \tr(\Cov(W)) = 4$). Notice also that this trace contraction is invariant under orthogonal rotations $W\mapsto OW$, so $c_n^{\mathrm{Edg}}$ is independent of the choice of square root $\Sigma_U^{-1/2}$. Moreover, writing $U-\mu_U = \widetilde W z$ with $\widetilde W\mathbf 1 = 0$, the matrix $A_{\mathrm{mah}} = \widetilde W^{\mathsf T}\Sigma_U^{-1}\widetilde W$ is symmetric with zero row sums, so Proposition 4.3 (`prop:var_identity`) applies directly to $Q = z^{\mathsf T}A_{\mathrm{mah}}z$. **Verified.**
3. **Closed-form rational formulas, Laurent expansions, and numerical checks:** Independently computing every individual $\kappa_{iiii}$ and $\kappa_{iijj}$ directly from the exact joint fourth moments on $S_N$ (without calling `anc/gaussian_estimate.py`) for $3\le n\le 10$, and additionally checking $n=3$ by brute-force enumeration of all $9! = 362{,}880$ permutations ($\E[Q]=4$, $\Var(Q)=3.36$, $\kappa_{iiii}=-0.48$, $\kappa_{iijj}=-17/75$ for $i<j$, yielding $c_3^{\mathrm{Edg}}=21/50=0.42$), confirms exact agreement with both rational formulas in `computations.tex` lines 109–112:
   - Odd $n$: $1 - \dfrac{3(5n^5+69n^4+5n^3+13n^2-96)}{50n^2(n^4-1)} = 1 - \dfrac{3}{10n} - \dfrac{207}{50n^2} - \dfrac{3}{10n^3} + O(n^{-4})$.
   - Even $n$: $1 - \dfrac{3(5n^6+54n^5-123n^4+8n^3-21n^2-86n+187)}{50n^2(n-2)(n^4-1)} = 1 - \dfrac{3}{10n} - \dfrac{96}{25n^2} - \dfrac{3}{10n^3} + O(n^{-4})$.
   - Exact numerical values: $c_3^{\mathrm{Edg}}=0.4200$, $c_4^{\mathrm{Edg}}=91693/136000\approx 0.6742$, $c_5^{\mathrm{Edg}}=50099/65000\approx 0.7708$ (reported `0.771`), $c_6^{\mathrm{Edg}}=2613581/3108000\approx 0.8409$ (reported `0.841`), $c_{10}^{\mathrm{Edg}}\approx 0.9312$ (reported "climbs past `0.93`").
   - Exact Gaussian counts and ratios: $G_3 \approx 13.6176$ ($|L_3|/G_3 \approx 0.5875$, reported `0.588`), $G_4 \approx 1.8235\times 10^7$ ($|L_4|/G_4 \approx 0.8028$, reported `0.803`).
   - Under the *symmetric positive-definite* square root $\Sigma_U^{-1/2}$, symbolic expansion confirms $\kappa_{3333}=\kappa_{4444}=-\frac{6}{5n}-\frac{6}{5n^3}+O(n^{-5})$ for odd $n$ and $-\frac{6}{5n}-\frac{3}{5n^3}+O(n^{-5})$ for even $n$, while $\kappa_{1111}=\kappa_{2222}=-\frac{114}{25n^2}+O(n^{-4})$.
   - Executing `anc/gaussian_estimate.py` passes all internal symbolic-vs.-matrix assertions for $3\le n\le 8$ and SNF covolume checks with zero discrepancy. **Verified.**

---

### 2. Newly Introduced Mathematical Errors (Must Fix Before Acceptance)

#### Bug 1: Wrong Berry–Esseen Formula for Bolthausen (1984) (`sections/background.tex`, line 132)
Line 132 reads:
> *"Motoo \cite{motoo1957} gives a Lindeberg-type condition and Bolthausen \cite{bolthausen1984} an $O(N^{-1/2}\max|a_i-\bar a|/\|a-\bar a\|_2)$ Berry--Esseen bound (yielding an $O(n^{-1/2})$ normal-approximation rate for a single line or diagonal sum and $O(n^{-1})$ for $\langle x,z\rangle$)."*

This contains **two errors**:
1. **Spurious factor of $N^{-1/2}$:** In the manuscript's own notation (`background.tex`, line 27; `random.tex`, line 141), $\|a-\bar a\|_2 = \bigl(\sum_{i=1}^N (a_i-\bar a)^2\bigr)^{1/2}$ is the Euclidean norm (not the normalised RMS norm $\|f\| = N^{-1/2}\|f\|_2$). For a single line indicator $\mathbf 1_L$, $\max|a_i-\bar a| = 1-1/n$ and $\|a-\bar a\|_2 = \sqrt{n-1}$, so $\max|a_i-\bar a|/\|a-\bar a\|_2 = \Theta(n^{-1/2})$ *already*; for $x$, $\max|x_c|=(n-1)/2$ and $\|x\|_2 = n\sqrt{(n^2-1)/12}$, so $\max|x_c|/\|x\|_2 = \Theta(n^{-1})$ *already*. Multiplying by $N^{-1/2} = n^{-1}$ yields $O(n^{-3/2})$ and $O(n^{-2})$, directly contradicting the parenthetical $O(n^{-1/2})$ and $O(n^{-1})$ rates in the same sentence!
2. **Omitted $b$-dependence in the general setting of line 127:** For general centred vectors $a,b \in \R^N$ ($\Phi_a = \sum_i a_i b_{\pi(i)}$, $\sigma^2 = \frac{1}{N-1}\|a-\bar a\|_2^2\|b-\bar b\|_2^2$), Bolthausen's theorem \cite{bolthausen1984} gives a Kolmogorov-distance bound of
   \[
   O\!\left(\frac{1}{N\sigma^3}\sum_{i,j=1}^N |a_i-\bar a|^3|b_j-\bar b|^3\right)
   = O\!\left(\sqrt{N}\,\frac{\sum_i |a_i-\bar a|^3}{\|a-\bar a\|_2^3}\,\frac{\sum_j |b_j-\bar b|^3}{\|b-\bar b\|_2^3}\right)
   \le O\!\left(\sqrt{N}\,\frac{\max_i|a_i-\bar a|}{\|a-\bar a\|_2}\,\frac{\max_j|b_j-\bar b|}{\|b-\bar b\|_2}\right),
   \]
   which is literally the square root of Hoeffding's quotient \eqref{eq:hoeffding_max}. Only upon specialising to the uniform values $b_v = v - \frac{N+1}{2}$ (where $\max_j|b_j-\bar b|/\|b-\bar b\|_2 \sim \sqrt{3/N}$) does the $N^{1/2}$ cancel, leaving $O(\max_i|a_i-\bar a|/\|a-\bar a\|_2)$ (or equivalently $O(N^{-1/2}\max_i|a_i-\bar a|/\|a-\bar a\|)$ in the RMS norm $\|f\|$).

**Required fix:** State Bolthausen's bound accurately as $O\!\left(\sqrt{N}\,\frac{\max_i|a_i-\bar a|}{\|a-\bar a\|_2}\,\frac{\max_j|b_j-\bar b|}{\|b-\bar b\|_2}\right)$ (reducing to $O(\max_i|a_i-\bar a|/\|a-\bar a\|_2)$ for $b_v = v - \frac{N+1}{2}$), so that it actually yields the claimed $O(n^{-1/2})$ and $O(n^{-1})$ rates.

---

#### Bug 2: Factor-of-$2$ Error in Remark 4.6 (`sections/random.tex`, line 165)
Line 165 states:
\[
\frac{\Var(z^{\mathsf T}Az)}{V_{\chi^2}}
= 1 - \frac{4N+6}{5N(N+1)} - \frac{2(2N+3)}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)} - \frac{3}{5}\,\frac{\sum_a A_{aa}^2}{\tr(A^2)}.
\]
Dividing Proposition 4.3 (\eqref{eq:var_identity}) by $V_{\chi^2} = \frac{N^2(N+1)^2}{72}\tr(A^2)$ gives
\[
-\frac{N(N+1)(2N+3)/360}{N^2(N+1)^2/72}\,\frac{(\tr A)^2}{\tr(A^2)}
= -\frac{2N+3}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)}
\]
because $72/360 = 1/5$, **not** $2/5$. The stray factor of $2$ outside $(2N+3)$ makes the leading $(\tr A)^2$ term $-\frac{4}{5N}\frac{(\tr A)^2}{\tr(A^2)}$ instead of $-\frac{2}{5N}\frac{(\tr A)^2}{\tr(A^2)}$, yielding $-\frac{8}{5n}$ for $\Efull$ and $-\frac{8}{5n^2}$ for $\Efour$ in direct contradiction to line 167 of the same remark ($-\frac{4}{5n}$ and $-\frac{4}{5n^2}$).

**Required fix:** Replace $-\frac{2(2N+3)}{5N(N+1)}$ by $-\frac{2N+3}{5N(N+1)}$ on `random.tex` line 165. *(Minor precision note on line 167: for i.i.d.\ discrete-uniform entries, $\Var_{\mathrm{iid}}(z^{\mathsf T}Az)/(2\sigma^4\tr(A^2))$ has diagonal coefficient $\frac{\kappa_4}{2} = -\frac{3}{5}\frac{N^2+1}{N^2-1} = -\frac{3}{5} + O(N^{-2})$, which agrees with the exact permutation coefficient $-\frac{3}{5}$ to leading order, up to an $O(N^{-2})$ difference from $\sigma_n^2 = \frac{N}{N-1}\sigma^2$ and without-replacement coupling; wording line 167 as "contributes $\frac{\kappa_4}{2}\sum_a A_{aa}^2/\tr(A^2) = (-\frac{3}{5}+O(N^{-2}))\sum_a A_{aa}^2/\tr(A^2)$, matching the final term to leading order" makes the finite-$N$ comparison completely exact.)*

---

#### Bug 3: Determinant $-2$ (Not $\pm 1$) at $n=3$ in the Covolume-$1$ Proof (`sections/computations.tex`, line 93)
As documented under **M2** above, the four explicit $n=3$ difference vectors on line 93 have determinant $-2$, not $\pm 1$.

**Required fix:** Replace $w(2,1)-w(1,0)=(1,1,0,0)$ by $w(1,1)-w(0,0)=(1,1,0,1)$ (giving determinant $-1$), or use $w(0,1)-w(0,0)=(1,0,-1,0)$, $w(1,0)-w(0,0)=(0,1,-1,0)$, $w(0,2)-w(0,0)=(2,0,-1,1)$, $w(1,1)-w(0,0)=(1,1,0,1)$ (also determinant $-1$).

---

### 3. Minor Newly Introduced Polish Items

1. **Set-inclusion symbol `\supset` placed between integers (`sections/introduction.tex`, line 53; `sections/computations.tex`, line 47):** Both lines write expressions such as `$|\mathcal{Z}_1(3)|=760\supset|\mathcal{Z}_2(3)|=72$` and `$|\mathcal{Z}_1(4)|=6{,}697{,}177{,}424\supset|\mathcal{Z}_2(4)|=11{,}088{,}656\supset|\mathcal{Z}_3(4)|=549{,}504$`. Replace `\supset` by `>` when comparing cardinalities (or state the set containment separately from the sizes).
2. **Asymptotic precision of the $O(n^{-2})$ term and $n=4$ match in the Edgeworth commentary (`sections/computations.tex`, lines 103, 114; `sections/discussion.tex`, line 13):**
   - In `computations.tex` line 103, `"(which has zero row sums and $\E[Q]=4$)"` grammatically attaches "zero row sums" to the scalar $Q$ rather than the symmetric matrix $A_{\mathrm{mah}}$; write `"where $A_{\mathrm{mah}}$ is symmetric with zero row sums and $\E[Q]=4$"`.
   - In `computations.tex` line 114, specify that $\Sigma_U^{-1/2}$ is the *symmetric positive-definite* square root when asserting $\kappa_{3333}=\kappa_{4444}=-\frac{6}{5n}+O(n^{-2})$ for even $n$ (since an eigenvector rotation $(U_3\pm U_4)/\sqrt{2}$ mixes $\kappa_{3333},\kappa_{4444},\kappa_{3344}$ while leaving $Q$ and $c_n^{\mathrm{Edg}}$ invariant).
   - It is also worth adding one candid sentence noting that while $c_n^{\mathrm{Edg}}$ gives the exact $O(n^{-1})$ Edgeworth term $1-\frac{3}{10n}$, the *full* $O(n^{-2})$ asymptotic expansion of $|L_n|/G_n$ also receives $O(n^{-2})$ contributions from the diagonal sixth cumulants ($-2\cdot\frac{15}{720}\cdot\frac{48}{7n^2} = -\frac{2}{7n^2}$) and the squared fourth cumulants ($\frac{1}{1152}(105+105+18)(-\frac{6}{5n})^2 = +\frac{57}{200n^2}$)—which happen to cancel to within $\frac{57}{200}-\frac{2}{7}=-\frac{1}{1400}$! That remarkable near-cancellation explains why $c_n^{\mathrm{Edg}}$ stays faithful well past order $n^{-1}$.
   - In `discussion.tex` line 13, writing *"matching the exact and Monte Carlo ratios across $4\le n\le 6$ ($0.803$ at $n=4$, and $0.760\pm 0.045$ vs.\ $0.771$ at $n=5$)"* overstates the numerical match at $n=4$, where $c_4^{\mathrm{Edg}}=0.674$ undershoots $0.803$ by $16\%$ (due to higher-order terms at small $n$). State explicitly that $c_n^{\mathrm{Edg}}$ explains the downward bias at $n=4$ ($0.674$ vs.\ $0.803$) and matches the $n=5,6$ Monte Carlo ratios within $1\sigma$ ($0.771$ vs.\ $0.760\pm 0.042$ and $0.841$ vs.\ $0.776\pm 0.099$).
3. **Minor rounding and docstring hygiene (`sections/computations.tex`, line 100; `anc/gaussian_estimate.py`, lines 14, 179):** Reconcile the $n=5$ Poisson $1\sigma$ standard error on the ratio ($0.760/\sqrt{328}\approx 0.042$ vs.\ printed $0.045$, and $0.776/\sqrt{62}\approx 0.099$ vs.\ $0.100$), and avoid the hardcoded equation number `(16)` in the docstring of `anc/gaussian_estimate.py` (line 14).

---

## Final Round 2 Recommendation & Remaining Conditions

**Recommendation: Minor Revision** *(no further referee round needed once the Handling Editor verifies the corrections below).*

The probabilistic and enumerative halves of the manuscript have improved dramatically in Round 2—the Mahalanobis-form Edgeworth analysis in Section 5.1 is a particularly nice addition that ties Appendix C directly to the asymptotic enumeration of $|L_n|$—and the paper is very close to publication-ready. Acceptance is conditioned on fixing the following three concrete mathematical errors plus the minor polish items above:

1. **Fix Bolthausen's Berry–Esseen formula (`sections/background.tex`, line 132):** Remove the spurious $N^{-1/2}$ factor when using $\|\cdot\|_2$ and include the $b$-dependence in the general statement (reducing to $O(\max|a_i-\bar a|/\|a-\bar a\|_2)$ for $b_v = v - \frac{N+1}{2}$).
2. **Fix the factor-of-$2$ error in Remark 4.6 (`sections/random.tex`, line 165):** Change $-\frac{2(2N+3)}{5N(N+1)}$ to $-\frac{2N+3}{5N(N+1)}$ (and clarify the $O(N^{-2})$ leading-order agreement with $\kappa_4/2$ on line 167).
3. **Fix the $n=3$ unimodularity quadruple (`sections/computations.tex`, line 93):** Replace the determinant-$-2$ fourth difference $w(2,1)-w(1,0)$ by $w(1,1)-w(0,0)=(1,1,0,1)$ (giving determinant $-1$).
4. **Apply the minor polish items:** Replace `\supset` by `>` between cardinalities (`introduction.tex` line 53; `computations.tex` line 47), clarify $A_{\mathrm{mah}}$, symmetric $\Sigma_U^{-1/2}$, and the omitted $O(n^{-2})$ sixth-cumulant/squared-fourth-cumulant terms (`computations.tex` lines 103, 114), temper the $n=4$ numerical-match wording (`discussion.tex` line 13), and reconcile the $n=5,6$ Monte Carlo ratio $1\sigma$ SEs (`0.042`, `0.099`) and the hardcoded equation number in `anc/gaussian_estimate.py`.
