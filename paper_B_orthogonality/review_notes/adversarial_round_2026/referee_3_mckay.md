# Referee Report (Simulated Peer Review)

- **Simulated Referee Persona:** In the research tradition of **Brendan D. McKay** (combinatorial probability, asymptotic enumeration of matrices with prescribed margins, and rigorous local limit theorems)
- **Domain Focus:** Sections 4–5 (Random arrangements, exact permutation variances, limit laws, local-limit heuristic), Appendix C, and related discussion in Sections 1, 2, and 6
- **Manuscript Title:** *Polynomial Moments of Magic Squares and the Permutation Threshold*
- **Overall Recommendation:** **Major Revision**

---

## Executive Summary

This manuscript investigates the nested filtration $S_{n^2} \supseteq \mathcal{Z}_1(n) \supseteq \dots \supseteq \mathcal{Z}_{n-1}(n)$ of $n \times n$ permutation arrangements defined by vanishing axial polynomial moments, combining an extremal/number-theoretic analysis of the collapse threshold $k^*(n)$ (Section 3) with a probabilistic and enumerative study of the $k=1$ relaxation $\Efour$ versus the full line-sum energy $\Efull$ (Sections 4–5 and Appendix C). My review focuses strictly on the probabilistic, variance-analytic, and asymptotic-enumerative portions of the manuscript (Sections 4–5, Appendix C, and their framing in Sections 1, 2, and 6).

On the positive side, the exact algebraic work in Sections 4.1–4.2 and Appendix C is sound. I independently verified the Möbius-inversion coefficients in Proposition 4.3, the explicit matrix trace invariants (C.1)–(C.2) in Appendix C, the closed-form rational variances and Laurent expansions in Theorem 4.4, the elementary proof of $|L_3| = 8$ in Proposition 5.1, and the numerical ratios in Section 5.1. Everything in those calculations checks out to machine precision and symbolically.

However, the probabilistic arguments and asymptotic commentary contain several substantive mathematical errors and conceptual slips that preclude acceptance in the present form. Most glaringly, the final sentence of the proof of Corollary 4.5 asserts a completely false, undefined, and self-contradictory joint limit distribution for $(N^3 \Efour(Z_\pi), N^3 \Efull(Z_\pi))$. In addition, the proof of lattice covolume $1$ in Section 5.1 is flawed (both for $n=3$ and in the claimed increment vectors for $e_3, e_4$), the statistical interpretation of the variance deficit in Remark 4.6 misattributes marginal uniform kurtosis to permutation coupling, and the local-limit conjecture in Section 6 is misstated with an arbitrary bounded factor $c_n$ instead of $c_n \to 1$ while missing the elementary fourth-cumulant Edgeworth correction $1 - \frac{3}{10n} + O(n^{-2})$ that explains the empirical $0.76$–$0.80$ ratios at $n=4,5,6$. Finally, from the standpoint of combinatorial probability, Sections 4–5 are comparatively thin relative to classical permutation-statistic theory and leave the two genuinely interesting probabilistic problems (a CLT for $\Efull$ and a rigorous local limit theorem for $|L_n|$) unproved.

---

## Major Critiques

### 1. False, Undefined, and Self-Contradictory Claim in the Proof of Corollary 4.5
**Location:** Section 4.3, Proof of Corollary 4.5 (`sections/random.tex`, line 149).

The proof of Corollary 4.5 ends with the sentence:
> *"The continuous mapping theorem similarly establishes the joint limit distribution for the scaled energies $(N^3\Efour(Z_\pi), N^3\Efull(Z_\pi))$."*

This sentence is wrong on four independent counts and must be removed:
1. **Undefined notation:** The symbol $Z_\pi$ is never defined anywhere in the manuscript (the paper uses $z$ and $S$, with $z_c = b_{\pi(c)}$).
2. **Wrong scaling (divergence to $+\infty$):** By Proposition 4.1, $\E[\Efour] \sim \frac{n^4}{72} = \frac{N^2}{72}$ and $\E[\Efull] \sim \frac{n^2}{6} = \frac{N}{6}$. Multiplying by $N^3$ gives $N^3 \Efour \asymp N^5 \to \infty$ and $N^3 \Efull \asymp N^4 \to \infty$, so $(N^3 \Efour, N^3 \Efull)$ diverges almost surely and has no finite limit distribution.
3. **Inapplicability of the continuous mapping theorem and direct self-contradiction:** $\Efull$ is a sum of $2n+2$ squared line deviations whose dimension grows with $n$; it is *not* a function of the fixed $4$-dimensional vector $(W_{n,1},\dots,W_{n,4})$, so the continuous mapping theorem on $\R^4$ cannot possibly say anything about $\Efull$. Indeed, Remark 4.6 (`sections/random.tex`, line 166) explicitly contradicts this sentence seventeen lines later: *"For $\Efull$ the number of statistics grows with $n$ and \Cref{cor:random_energy_clt} does not apply."*
4. **Mismatch with the theorem statement:** Corollary 4.5 itself makes no claim about $\Efull$ or any joint limit law.

*(For the authors' information: because $\Efull$ is a sum of $2n$ asymptotically independent $\chi^2_1$-like terms of comparable variance, its properly centred and scaled limit $(\Efull - \E[\Efull])/\sqrt{\Var(\Efull)}$ is expected to be $\mathcal{N}(0,1)$—requiring a growing-dimension quadratic-form CLT, e.g., via Stein's method / exchangeable pairs—and asymptotically independent of $\Efour/\E[\Efour] \xrightarrow{d} \mathrm{Exp}(1)$, since the 2-dimensional subspace $\mathrm{span}\{x,y\}$ carries only $O(1/n)$ of the variance of $\Efull$.)*

---

### 2. Flawed Proof of Lattice Covolume $1$ in Section 5.1
**Location:** Section 5.1, "A local-limit heuristic" (`sections/computations.tex`, line 91).

To justify that the weight-difference lattice of $(U_1, U_2, U_3, U_4)$ has covolume $1$ in $\Z^4$, the authors write:
> *"Furthermore, transpositions of consecutive values $\{v, v+1\}$ generate the full lattice $\Z^4$: choosing adjacent cells in row $i$ off both diagonals yields increment vector $(1,0,0,0)=e_1$; adjacent cells in column $j$ off both diagonals yields $e_2$; and swapping a cell on $D_{\mathrm m}$ (resp.\ $D_{\mathrm a}$) with an off-diagonal cell yields $e_3$ (resp.\ $e_4$). Thus the weight-difference lattice has covolume $1$."*

While the conclusion (covolume $1$ for all $n \ge 3$) is true—I verified via Smith normal form that the weight-difference lattice is indeed $\Z^4$ for $n = 3, 4, 5$—the *proof* as written has two distinct mathematical errors:
1. **Wrong increment vectors for $e_3$ and $e_4$:** Let $w(i,j) = (j, i, \mathbf{1}_{i=j}, \mathbf{1}_{i+j=n-1}) \in \Z^4$ be the weight vector of cell $(i,j)$. Swapping consecutive values $\{v, v+1\}$ between a cell $(i,i) \in D_{\mathrm m} \setminus D_{\mathrm a}$ and an off-diagonal cell $(i', j')$ changes $(U_1, U_2, U_3, U_4)$ by
   $$w(i,i) - w(i',j') = (i - j',\, i - i',\, 1,\, 0),$$
   which is *never* equal to $e_3 = (0,0,1,0)$ (since $i' = j' = i$ would make the two cells identical). One only recovers $e_3$ *modulo* $\Z e_1 + \Z e_2$ after subtracting $(i-j')e_1 + (i-i')e_2$. The same holds for $e_4$. (One must also specify that the chosen diagonal cell is not the centre cell when $n$ is odd, otherwise the increment has a $1$ in both the third and fourth coordinates.)
2. **Failure at $n = 3$:** For $n = 3$, there are *no* two adjacent cells in any row (or column) that are both off both diagonals! The off-diagonal cells are $(0,1), (1,0), (1,2), (2,1)$, none of which are horizontally or vertically adjacent. The argument for $e_1$ and $e_2$ therefore requires $n \ge 4$, and $n = 3$ must be handled separately (e.g., for $n=3$, the differences $w(0,1)-w(0,0) = (1,0,-1,0)$, $w(1,0)-w(0,0) = (0,1,-1,0)$, $w(0,2)-w(0,1) = (1,0,0,1)$, and $w(2,1)-w(1,0) = (1,1,0,0)$ have determinant $\pm 1$ and generate $\Z^4$).

---

### 3. Misstated Local-Limit Conjecture in Section 6 and Missing Fourth-Cumulant Edgeworth Analysis in Section 5.1
**Location:** Section 5.1 (`sections/computations.tex`, lines 92–100) and Section 6 (`sections/discussion.tex`, line 13).

In Section 6, the authors state the open problem for $|L_n|$ as follows:
> *"It remains open whether the number of arrangements with vanishing four-term energy obeys a genuine local limit theorem, scaling with the Gaussian density heuristic up to a bounded factor ($|L_n|\sim N!\,(2\pi)^{-2}\det(\Sigma_U)^{-1/2}\,c_n$ with $c_n$ bounded away from $0$ and $\infty$ for the four additive statistics of \Cref{sec:lowmode_n4}). Across the small orders examined here, the empirical ratio stays remarkably stable ($c_n=0.59$ and $0.80$ at $n=3,4$, and approximately $0.76$ and $0.78$ at $n=5,6$)."*

From the perspective of asymptotic enumeration and local limit theorems, this formulation is confused:
1. **A genuine local limit theorem requires $c_n \to 1$, not merely $c_n = \Theta(1)$.** Writing $|L_n| \sim N!(2\pi)^{-2}\det(\Sigma_U)^{-1/2} c_n$ with $c_n$ merely bounded away from $0$ and $\infty$ is just a two-sided order-of-magnitude bound $|L_n| = \Theta(N! \, n^{-13})$. Because the weight-difference lattice is $\Z^4$ (covolume $1$) and $(U_1,\dots,U_4)$ is asymptotically $\mathcal{N}(\mu_U, \Sigma_U)$ (Corollary 4.5), a *genuine* local limit theorem asserts that
   $$|L_n| = \bigl(1 + o(1)\bigr)\, N!\, (2\pi)^{-2} \det(\Sigma_U)^{-1/2}.$$
2. **Why the empirical ratios at $n = 4, 5, 6$ sit near $0.76$–$0.80$ instead of $1$:** The authors seem to have been misled by the apparent plateau $c_4 = 0.80$, $c_5 \approx 0.76$, $c_6 \approx 0.78$ into conjecturing a non-unit factor $c_n$. In fact, this depression below $1$ is completely explained by the standard **fourth-cumulant Edgeworth correction** at the mean! Using the exact Möbius-inversion moments already derived in Appendix C, one can compute the standardized fourth cumulants $\kappa_{iiii}$ and $\kappa_{iijj}$ of the whitened vector $W = \Sigma_U^{-1/2}(U - \mu_U)$ directly. Because the discrete uniform distribution is platykurtic ($\kappa_4 \to -6/5$), each of the two diagonal sums $U_3, U_4$ has standardized excess kurtosis
   $$\kappa_{3333} = \kappa_{4444} = -\frac{6}{5n} + O(n^{-2}),$$
   while $\kappa_{1111}, \kappa_{2222}$ and all cross-cumulants $\kappa_{iijj}$ ($i \ne j$) are $O(n^{-2})$. In the multivariate Edgeworth expansion at $0$, the fourth-cumulant factor is $1 + \frac{1}{8}\sum_i \kappa_{iiii} + \frac{1}{4}\sum_{i<j}\kappa_{iijj}$, which evaluates explicitly to:
   $$\frac{|L_n|}{N!\,(2\pi)^{-2}\det(\Sigma_U)^{-1/2}} \approx \begin{cases} 1 - \dfrac{3}{10n} - \dfrac{207}{50n^2} + O(n^{-3}) & (n\text{ odd}), \\[2.5mm] 1 - \dfrac{3}{10n} - \dfrac{96}{25n^2} + O(n^{-3}) & (n\text{ even}). \end{cases}$$
   Evaluating this exact fourth-cumulant correction at $n = 5$ gives $0.771$ (versus the Monte Carlo ratio $0.760 \pm 0.045$), and at $n = 6$ gives $0.841$ (versus $0.776 \pm 0.10$, well within $0.7\sigma$); by $n = 10$, the ratio climbs to $\approx 0.93$, approaching $1$ slowly at rate $O(n^{-1})$ precisely because the diagonal sums only average $n$ entries!

This is a missed opportunity that also corrects the misstatement in Section 6: the authors already have all the fourth-moment machinery in Appendix C to derive the $1 - \frac{3}{10n} + O(n^{-2})$ Edgeworth correction in half a page and state the local-limit conjecture accurately with $c_n \to 1$.

---

### 4. Statistical Misattribution of the Variance Deficit in Remark 4.6
**Location:** Section 4.3, Remark 4.6 (`sections/random.tex`, lines 162–165).

The algebra in Remark 4.6 is correct: the ratio $\Var(E) / V_{\chi^2}$ is indeed $1 - \frac{2}{n} - \frac{7}{5n^2} + O(n^{-3})$ for $\Efull$ and $1 - \frac{82}{25n^2} + O(n^{-3})$ for $\Efour$, and the individual leading contributions from the three terms of \eqref{eq:var_identity} are indeed $(-4/(5n), -6/(5n))$ for $\Efull$ and $(-4/(5n^2), -4/(5n^2), -42/(25n^2))$ for $\Efour$.

However, the **statistical interpretation** in lines 163–165 is inaccurate:
> *"while the $(\tr A)^2$ and $\sum_a A_{aa}^2$ terms are negative—reflecting the negative fourth-cumulant correlations induced by sampling the permutation entries without replacement. For $\Efull$ these two negative terms produce the leading variance deficit $-4/(5n)-6/(5n)=-2/n$; for $\Efour$ all three terms contribute only at order $n^{-2}$ ($-4/5$, $-4/5$, $-42/25$, total $-82/25$). This $O(n^{-1})$ versus $O(n^{-2})$ contrast quantifies a structural difference between the two ends of the filtration: imposing all $2n$ line-sum constraints simultaneously ($\Efull$) induces far stronger finite-$n$ negative permutation coupling than the four-dimensional $k=1$ relaxation ($\Efour$)."*

Two corrections are needed here:
1. **Over half of the variance deficit is NOT permutation coupling—it is marginal excess kurtosis.** Consider *independent* i.i.d. random variables $z_c$ drawn uniformly from $\{b_1,\dots,b_N\}$ *with* replacement (zero permutation coupling!). For any symmetric matrix $A$, the exact variance of a quadratic form in i.i.d. zero-mean variables with variance $\sigma^2$ and excess kurtosis $\kappa_4$ is
   $$\Var_{\mathrm{iid}}(z^{\mathsf T}Az) = 2\sigma^4 \tr(A^2) + \kappa_4 \sigma^4 \sum_a A_{aa}^2.$$
   For the discrete uniform distribution on $\{1,\dots,N\}$, $\kappa_4 = -\frac{6}{5}\frac{N^2+1}{N^2-1} = -\frac{6}{5} + O(N^{-2})$. Hence, *even with completely independent entries and no sampling without replacement*, the relative variance deficit relative to the Gaussian $\chi^2$-mixture is already
   $$\frac{\kappa_4}{2}\frac{\sum_a A_{aa}^2}{\tr(A^2)} \sim -\frac{3}{5}\frac{\sum_a A_{aa}^2}{\tr(A^2)} = \begin{cases} -\dfrac{6}{5n} + O(n^{-2}) & (\Efull), \\[2mm] -\dfrac{42}{25n^2} + O(n^{-2}) & (\Efour). \end{cases}$$
   Thus, **60% of the leading $-2/n$ deficit for $\Efull$** (and **51% of the $-82/(25n^2)$ deficit for $\Efour$**) has nothing to do with permutation coupling or sampling without replacement; it is simply the platykurtic marginal distribution of the uniform entries! Only the remaining $-4/(5n)$ (from the $(\tr A)^2$ term) for $\Efull$, and $-8/(5n^2)$ for $\Efour$, comes from sampling without replacement.
2. **The $O(n^{-1})$ vs. $O(n^{-2})$ scaling is purely a rank/dimension effect ($r_{\mathrm{eff}}/N$).** Dividing \eqref{eq:var_identity} by the $\chi^2$-mixture variance $V_{\chi^2} = \frac{N^2(N+1)^2}{72}\tr(A^2)$ gives
   $$\frac{\Var(z^{\mathsf T}Az)}{V_{\chi^2}} = 1 - \frac{4}{5N} - \frac{2}{5N}\,\frac{(\tr A)^2}{\tr(A^2)} - \frac{3}{5}\,\frac{\sum_a A_{aa}^2}{\tr(A^2)} + O(N^{-2}).$$
   For any near-projection matrix of effective rank $r_{\mathrm{eff}} = (\tr A)^2/\tr(A^2)$, both the $(\tr A)^2/\tr(A^2)$ term and (by Cauchy–Schwarz, $\sum_a A_{aa}^2 \ge (\tr A)^2/N$) the $\sum_a A_{aa}^2/\tr(A^2)$ term scale as $\Theta(r_{\mathrm{eff}}/N)$. Here $r_{\mathrm{eff}} \sim 2n$ for $\Efull$ and $r_{\mathrm{eff}} \sim 2$ for $\Efour$, giving $2n/n^2 = 2/n$ versus $2/n^2$. Describing this elementary $r_{\mathrm{eff}}/N$ scaling as a deep filtration-specific coupling phenomenon overstates what the formula says.

---

### 5. Modest Probabilistic Depth of Sections 4–5 Relative to Classical Literature
**Location:** Sections 4 and 5 overall.

The authors deserve credit for honestly noting at the start of Section 4 (`sections/random.tex`, lines 8–10) that *"This section specialises classical results on permutation statistics."* Nevertheless, from a top combinatorics / applied mathematics journal perspective, Sections 4–5 feel noticeably lighter than the substantial extremal-combinatorics core in Section 3:
- Proposition 4.1 (Wald–Wolfowitz), Corollary 4.2 (Loly's invariant), Proposition 4.3 (Mantel–Hubert specialized to zero row sums), and Corollary 4.5 (fixed-dimensional Hoeffding CLT + Cramér–Wold) are all direct, routine applications of classical 1944–1987 results.
- The two genuinely nontrivial probabilistic questions naturally raised by the paper are: (i) proving the asymptotic normality of the growing-dimension quadratic form $\Efull$ (which falls outside Hoeffding's fixed-dimension CLT and calls for Stein's method / exchangeable pairs as in Barbour–Chen or Bloemena-type arguments), and (ii) proving a rigorous local limit theorem for $|L_n|$ (which, for four fixed additive permutation statistics on $\Z^4$, is actually very accessible by characteristic-function / saddle-point integration in the spirit of Canfield–McKay or Kuperberg–Lovett–Peled). Both are left untouched.

While I would not require the authors to prove a full local limit theorem for $|L_n|$ in this paper if Section 3 is the main contribution, they should at minimum tighten Sections 4–5, eliminate the errors above, and calibrate their claims about the novelty and significance of the probabilistic section accordingly.

---

## Minor Comments & Technical Corrections

1. **Refinement order on $\Pi_4$ (`sections/random.tex`, lines 86–90):** In the proof of Proposition 4.3, the authors write $S^\ge(\nu') = \sum_{\nu \ge \nu'} S^=(\nu)$ and $\theta(\nu') = \sum_{\nu \le \nu'} \mu(\nu, \nu') m_\nu$. This is correct when $\Pi_4$ is ordered by refinement with the finest partition $1|2|3|4$ at the bottom and the coarsest partition $1234$ at the top (so $\nu \ge \nu'$ means $\nu$ is coarser than $\nu'$). Because some combinatorics texts use the opposite convention, please state the ordering convention explicitly in one phrase.
2. **Exact vs. asymptotic $\det(\Sigma_U)^{1/2}$ in Section 5.1 (`sections/computations.tex`, lines 93–98):** Equation \eqref{eq:det_sigma_scaling} gives the asymptotic scaling $\det(\Sigma_U)^{1/2} \sim n^{13}/1728$, and the next two sentences report heuristic values ($13.6$ at $n=3$, $1.82 \times 10^7$ at $n=4$) and ratios ($0.59, 0.80, 0.76, 0.78$). I verified that those numbers use the *exact* $\det(\Sigma_U)^{1/2}$ (which is $675$, $2.906 \times 10^4$, $5.868 \times 10^5$, $6.338 \times 10^6$ for $n=3,4,5,6$), *not* the asymptotic $n^{13}/1728$ (which would give $922.6$, $3.884 \times 10^4$, $7.064 \times 10^5$, $7.558 \times 10^6$ and ratios $0.80, 1.07, 0.91, 0.92$). Please state explicitly that the reported numerical estimates use the exact $\det(\Sigma_U)^{1/2}$ from \eqref{eq:ww_identity}.
3. **Two-condition local-limit ratios (`sections/computations.tex`, line 98):** The reported ratios ($0.59, 0.91$ for first moments; $1.10, 0.96$ for diagonals) check out numerically using the exact 2D covariance matrices. It is worth briefly noting that the 2D weight-difference lattices for $(U_1, U_2)$ and $(U_3, U_4)$ also have covolume $1$ for all $n \ge 3$ (the latter because swapping a non-centre diagonal cell with an off-diagonal cell changes $(U_3, U_4)$ by $e_1$ or $e_2$).
4. **Hypothesis $N \ge 4$ in Proposition 4.3 (`sections/random.tex`, lines 76 and 97):** Proposition 4.3 assumes $N \ge 4$ (needed for the $(N)_4$ denominator in $m_{1111}$), while Theorem 4.4 assumes $n \ge 3$. Since $N = n^2 \ge 9 \ge 4$, this is valid; a brief parenthetical "(so $N = n^2 \ge 9 \ge 4$)" in the proof of Theorem 4.4 would make the invocation completely transparent.
5. **Unused reference (`sections/background.tex`, line 131):** Bolthausen \cite{bolthausen1984} (Berry–Esseen bound for permutation statistics) is cited in Section 2.3 but never invoked later. Either note its relevance to the rate of convergence in Corollary 4.5 (and to the diagonal terms' $O(n^{-1/2})$ rate) or trim the remark.
6. **Exactness of Monte Carlo error bars (`sections/computations.tex`, line 99):** For $328$ hits out of $10^{10}$ ($n=5$) and $62$ hits out of $2 \times 10^{10}$ ($n=6$), the relative 1-$\sigma$ Poisson standard errors are $1/\sqrt{328} \approx 5.5\%$ and $1/\sqrt{62} \approx 12.7\%$, matching the reported $\pm 6\%$ and $\pm 13\%$. Please specify explicitly whether $\pm 6\%$ and $\pm 13\%$ are $1\sigma$ standard errors (rather than 95% confidence intervals).

---

## Assessment of Novelty, Rigor, Cohesion, and Journal Fit

- **Novelty:** Within Sections 4–5, the novelty is modest: the closed-form rational variances for $\Efour$ and $\Efull$ (Theorem 4.4), the elementary proof of $|L_3| = 8$ (Proposition 5.1), and the exact count $|L_4| = 14{,}639{,}440$ (Proposition 5.2) are nice concrete results, but the probabilistic methodology is entirely classical. (The main novelty of the manuscript clearly resides in Section 3, which falls outside my remit.)
- **Rigor:** Generally high in the exact algebraic calculations (all formulas in Proposition 4.1, Corollary 4.2, Proposition 4.3, Theorem 4.4, Proposition 5.1, and Appendix C were verified), but marred by the serious error at the end of Corollary 4.5's proof, the two flaws in the covolume-1 proof in Section 5.1, and the imprecise/inaccurate statistical commentary in Remark 4.6 and Section 6.
- **Cohesion:** The "two endpoints of the filtration" framing provides a serviceable narrative bridge, though mathematically Sections 4–5 are largely independent of Section 3. Tightening Sections 4–5 and adding the brief fourth-cumulant Edgeworth calculation for $|L_n|$ (which directly reuses Appendix C's Möbius-inversion moments) would noticeably improve internal cohesion.
- **Journal Fit:** Once the errors in Sections 4–6 are fixed, the manuscript as a whole is well suited to a strong combinatorics journal such as *The Electronic Journal of Combinatorics* or *European Journal of Combinatorics* (assuming Section 3 holds up under scrutiny by the other referees).

---

## Final Recommendation & Required Changes

**Recommendation: Major Revision.**

Before the probabilistic and enumerative portions of the manuscript can be accepted, the authors must:
1. **Delete** the erroneous final sentence of the proof of Corollary 4.5 (`sections/random.tex`, line 149) claiming a joint limit distribution for $(N^3 \Efour(Z_\pi), N^3 \Efull(Z_\pi))$ via the continuous mapping theorem.
2. **Repair** the proof of lattice covolume $1$ in Section 5.1 (`sections/computations.tex`, line 91) so that it handles $n = 3$ separately and correctly argues that swapping a non-centre diagonal cell with an off-diagonal cell generates $e_3$ and $e_4$ *modulo* $\Z e_1 + \Z e_2$ (rather than equalling $e_3, e_4$ directly).
3. **Correct** the local-limit conjecture in Section 6 (`sections/discussion.tex`, line 13) to state $c_n \to 1$ (a genuine local limit theorem), and ideally include the short fourth-cumulant Edgeworth correction $1 - \frac{3}{10n} + O(n^{-2})$ in Section 5.1 to explain the observed $0.76$–$0.80$ ratios at $n=4,5,6$.
4. **Revise** Remark 4.6 (`sections/random.tex`, lines 163–165) to separate the marginal uniform kurtosis contribution ($\sum_a A_{aa}^2$, present even for i.i.d. uniform entries) from the sampling-without-replacement contribution ($(\tr A)^2$), and accurately explain the $O(n^{-1})$ vs. $O(n^{-2})$ contrast as the effective-rank scaling $r_{\mathrm{eff}}/N$.
5. Address the minor clarifications listed above (ordering on $\Pi_4$, exact vs. asymptotic $\det(\Sigma_U)^{1/2}$ in Section 5.1, and $1\sigma$ definition for Monte Carlo errors).
