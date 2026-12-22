# Referee Report (Simulated Peer Review)

- **Simulated Referee Persona:** Research tradition of Tamás Erdélyi (polynomials with restricted and integer coefficients, Littlewood-type problems, Coppersmith–Rivlin inequalities, and vanishing of polynomials at $t=1$)
- **Domain Focus:** Polynomial-vanishing upper and lower bounds (Section 3.3–3.4), explicit combinatorial constructions (Appendix B), exact threshold determinations (Section 3.5), and overall mathematical cohesion
- **Manuscript Title:** *Polynomial Moments of Magic Squares and the Permutation Threshold*
- **Overall Recommendation:** **Major Revision**

---

## Executive Summary

This manuscript introduces the *permutation threshold* $k^*(n)$ of magic squares—the least degree $k$ such that vanishing of the first $k$ axial moments forces a permutation arrangement of $\{1,\dots,n^2\}$ to be semi-magic—and links it cleanly to the classical problem of bounding the multiplicity of a zero at $t=1$ of an integer polynomial with bounded coefficients (equivalently, the Prouhet–Tarry–Escott problem). The central mathematical achievement of the paper is Theorem 3.8(b) (`thm:perm_threshold`), which establishes the universal lower bound $\liminf_{n\to\infty} k^*(n)/\sqrt{n} \ge \sqrt{12}$ across all residue classes of $n$. This is a genuinely impressive result: because $\sqrt{12}$ is already the unconditional Dirichlet box-principle constant for arbitrary integer vectors in the vanishing lattice $\Lambda_{n,k}$ obeying the column-feasibility bounds, the author's interleaved-dipole construction proves that permutation realisability with balanced rows costs nothing at the $\sqrt{n}$ scale. I have checked every inequality in Section 3.4 and every modular-arithmetic case, interval bound, and sign choice in Appendix B ($n \equiv 2 \pmod 4$ and odd $n \ge 35$), and the core construction and asymptotic proof are mathematically sound, with only one small logical gap in Appendix B (line 95) that is easily repaired.

Despite the strength of the main theorem, I cannot recommend acceptance in the present form and advise a **Major Revision** for three substantive reasons. First, the engagement with the polynomial-vanishing literature in Section 3.3 is uneven and leaves an unresolved contradiction regarding Amoroso (1995): the main text repeatedly cites "Amoroso's theorem as stated" to quote the benchmark constant $\sqrt{24}$, while Footnote 1 asserts that Amoroso's auxiliary construction fails at the critical scaling $K \asymp \sqrt{D}$; simultaneously, the paper under-represents the role of Coppersmith–Rivlin / $\ell^p$-norm upper bounds (Borwein–Erdélyi–Kós 1999; Erdélyi 2016) and never examines whether $\ell^2$ or $\ell^\infty$ norms from Lemma 3.9 (`lem:col_feasible`) can sharpen the upper-bound constant $2\sqrt{2}$. Second, the paper's overarching framing around the "axial moment filtration" $\mathcal{Z}_1(n) \supseteq \dots \supseteq \mathcal{Z}_{n-1}(n)$ does not genuinely unify the polynomial-vanishing half (Section 3, Appendix B) with the random-energy / quadratic-assignment half (Sections 4–5, Appendix C), which immediately departs from the filtration by injecting the two main diagonals and comparing against *magic* rather than *semi-magic* squares. Third, Conjecture 3.16 (`conj:lattice`, $k^*(n) = U(n)$) is stated without any theoretical analysis of realisability obstructions when the column-feasibility inequalities have small slack.

---

## Major Critiques

### 1. Unresolved Contradiction on Amoroso (1995) and Incomplete Treatment of the Polynomial-Vanishing Literature (Section 3.3, lines 150–175)

1. **The Footnote 1 discrepancy on Amoroso (1995):** In Section 3.3 (`theory.tex`, line 169), the manuscript states Amoroso's Theorem 2 \cite[Thm.~2]{amoroso1995} as holding "as $D,K\to\infty$ with $K/D\to0$ and $K\sqrt{\log D/D}\to\infty$". At the critical scaling $K \asymp \sqrt{D}$, the condition $K\sqrt{\log D/D} \asymp \sqrt{\log D} \to \infty$ *is* satisfied. Yet Footnote 1 (`theory.tex`, line 169) immediately asserts: *"However, the auxiliary construction in his proof operates in the asymptotic regime $\sqrt{D\log D}/K\to0$, which does not hold at the critical scaling $K\asymp\sqrt D$ where $\sqrt{D\log D}/K\asymp\sqrt{\log D}\to\infty$."* Thereafter, the manuscript repeatedly cites $\sqrt{24}$ under "Amoroso's theorem as stated" (`introduction.tex` line 39; `theory.tex` lines 170, 172, 173, 400; `discussion.tex` line 7).
   - This is not acceptable in a published research article. If the author believes there is a gap between the stated hypothesis of \cite[Thm.~2]{amoroso1995} ($K\sqrt{\log D/D}\to\infty$) and the hypothesis actually required by Amoroso's proof ($K/\sqrt{D\log D}\to\infty$), this must be stated transparently in the main text (explicitly distinguishing Amoroso's stated hypothesis from the proof's regime) rather than hiding an implicit erratum in a footnote while continuing to lean on $\sqrt{24}$ as a benchmark.
   - Conversely, the author should also clarify the exact role of Bombieri–Vaaler \cite{bombieri1987low}: applying the Bombieri–Vaaler form of Siegel's lemma directly to the $K \times D$ binomial-moment matrix $A = (\binom{j}{s})$ still yields the exponent $(\frac12 + o(1))\frac{K^2}{D}\log\frac{D}{K}$ (hence the same constant $\sqrt{12}$ as Dirichlet's box principle, since $\det(AA^{\mathsf T})^{1/2}$ has the same leading $\frac{K^2}{2}\log\frac{D}{K}$ asymptotics as the product of row norms). The factor-of-$2$ improvement from $\frac12$ to $\frac14$ (i.e., from $\sqrt{12}$ to $\sqrt{24}$) in Amoroso (1995) comes genuinely from cyclotomic vanishing, not from Siegel's lemma alone. Clarifying this distinction will make Section 3.3 far more informative and accurate.

2. **Imprecise and incomplete representation of `BEK1999` and `erdelyi2016`:**
   - In `theory.tex` line 174, \cite[Thms.~2.1 and 2.2]{erdelyi2016} is cited solely as a follow-up to \cite[Thm.~2.3]{BEK1999} for "explicit constants in the $\ell^p$ normalisations" of real-polynomial lower bounds. This mischaracterises `erdelyi2016`, whose main contribution is establishing sharp Coppersmith–Rivlin type **upper bounds** on the order of vanishing at $1$ for polynomials with bounded $\ell^p$ coefficient norms (alongside matching real-polynomial constructions showing sharpness up to constants).
   - In `theory.tex` line 158, Mignotte's bound $h \ge K^2/(4D) - \log D$ is noted to yield $K \le (4+o(1))\sqrt{n\log n}$, weaker than Lemma 3.10 (`lem:schur`, $2\sqrt{2}\sqrt{n\log n}$). The manuscript should briefly explain *why*—namely that Mignotte applies Schur's bound directly to $Q(t)$ rather than to the symmetrised polynomial $Q(t^2)$, losing a factor of $2$ in $K^2$, and bounds $\|Q\|_1 \le D e^h$.
   - In Lemma 3.9 (`lem:col_feasible`), the author proves sharp bounds on all three norms: $\|\gamma\|_\infty \le n^2(n-1)/2 \sim \frac12 n^3$, $\|\gamma\|_2 \le \sqrt{n^5(n^2-1)/12} \sim \frac{1}{\sqrt{12}} n^{7/2}$, and $\|\gamma\|_1 \le n^4/4$. Yet Theorem 3.8(a) only feeds $\|\gamma\|_1$ into Schur's theorem, paying $4\log n$ rather than $3\log n$ (from $\|\gamma\|_\infty$) or $\frac72\log n$ (from $\|\gamma\|_2$). While Schur's $\ell^1$ bound is admirably elementary, the author should briefly discuss whether $\ell^2$ or $\ell^\infty$ upper bounds of the Borwein–Erdélyi–Kós / Coppersmith–Rivlin / Erdélyi (2016) type (or Mahler-measure bounds via $\|Q\|_2$) can improve the leading constant $2\sqrt{2} \approx 2.83$ in Theorem 3.8(a), even though they cannot break the $\sqrt{n\log n}$ barrier.

---

### 2. Structural Cohesion: The "Axial Moment Filtration" Does Not Genuinely Unify the Two Halves of the Paper (Abstract, Sections 1, 3, and 6)

The manuscript is framed around the nested filtration
$$S_{n^2} \supseteq \mathcal{Z}_1(n) \supseteq \mathcal{Z}_2(n) \supseteq \cdots \supseteq \mathcal{Z}_{k^*(n)}(n) = \{\text{semi-magic squares of order } n\},$$
claiming to study "both endpoints of this filtration" (`abstract.tex` line 2; `introduction.tex` lines 17–21; `discussion.tex` line 4). In reality, the two halves of the paper do not even share the same mathematical object or terminal set:
- **Section 3 (and Appendices B, D)** studies the *axial* filtration $\mathcal{Z}_k(n)$ terminating at **semi-magic squares**, using integer polynomials, divisibility by $(t-1)^{k+1}$, Dirichlet's box principle, explicit complementary-row constructions, and exact lattice enumeration.
- **Sections 4–5 (and Appendix C)** does *not* study $\mathcal{Z}_1(n)$ or compare $\mathcal{Z}_k(n)$ across $k$; instead, it immediately adjoins the two main diagonals $D_{\mathrm m}, D_{\mathrm a}$ to form the four-term energy $\Efour$ (zero set $L_n = \mathcal{Z}_1(n) \cap \{\delta_{\mathrm m} = \delta_{\mathrm a} = 0\}$) and contrasts it with $\Efull$, whose zero set is the **magic squares** (not $\mathcal{Z}_{n-1}(n)$), using quadratic-assignment variance identities, Möbius inversion on $\Pi_4$, Hoeffding's CLT, and meet-in-the-middle enumeration.

From the perspective of a combinatorics and polynomial-theory journal, the polynomial-vanishing half (Section 3 + Appendices B and D) is a self-contained, deeply original paper that stands much stronger on its own. Including the random-energy half under the somewhat forced umbrella of "both endpoints of the filtration" dilutes the focus of the manuscript and splits its natural readership. I strongly encourage the author either to **split the manuscript**—publishing the permutation threshold and interleaved-dipole construction as a focused paper in a combinatorics or number-theory venue—or, if the two halves are retained together, to rewrite the Introduction and Discussion to acknowledge candidly that the $k=1$ study departs from the axial filtration by incorporating diagonal constraints, and to articulate a genuine technical bridge (if one exists) between the two halves.

---

### 3. Logical Gap in Appendix B (Odd-$n$ Construction, line 95)

In the proof of Proposition 3.15 (`prop:chain`) for odd $n \ge 35$ (`appendix.tex`, lines 94–95), the author writes:
> *"Hence $(W_1+W_2)-|\mu_1+\mu_2-sn^2|\ge2+\frac{3b^2-48b-47}4>2$ for $b\ge17$, and $2W_1,2W_2>200>2$. Therefore the interval $[\max(\mu_1-W_1,\,sn^2-\mu_2-W_2),\,\min(\mu_1+W_1,\,sn^2-\mu_2+W_2)]$ has length at least $2$ and contains an integer $t_1\equiv k_1a_1\pmod3$..."*

As stated, this implication is **false**: a closed real interval $[A,B]$ of length $B - A \ge 2$ (or even $2.8$, e.g., $[0.1, 2.9]$) need not contain an integer in a prescribed residue class modulo $3$.

The conclusion *is* true here, however, because all four endpoints $\mu_1 \pm W_1$ and $sn^2 - \mu_2 \pm W_2$ are **integers**—in fact, they are all congruent to $k_1 a_1 \pmod 3$:
$$\mu_1 - W_1 = k_1 a_1 + 3\binom{k_1}{2} \equiv k_1 a_1 \pmod 3, \qquad \mu_1 + W_1 = \mu_1 - W_1 + 3k_1(b+1-k_1) \equiv k_1 a_1 \pmod 3,$$
and similarly $sn^2 - (\mu_2 \pm W_2) \equiv sn^2 - k_2 a_2 \equiv k_1 a_1 \pmod 3$. Thus any non-empty intersection of the two intervals already has endpoints $\equiv k_1 a_1 \pmod 3$ (so length $\ge 0$ would in fact suffice, and length $\ge 2$ with integer endpoints trivially contains at least $3$ consecutive integers). The author must state explicitly that the endpoints are integers (and/or congruent to $k_1 a_1 \pmod 3$) to close this gap.

---

### 4. Conjecture 3.16 ($k^*(n) = U(n)$) Needs Realisability Analysis Beyond Small-Order Experiments (Section 3.5, lines 387–400; Section 6)

Conjecture 3.16 (`conj:lattice`) asserts that $k^*(n) = U(n)$ for all $n \ge 3$, i.e., whenever $\Lambda_{n,k}$ contains a nonzero vector $\gamma$ satisfying the column-feasibility majorisation inequalities \eqref{eq:col_feasible}, at least one such vector is realisable as the column-deviation vector of a permutation arrangement with all row sums equal to $M(n)$.

This is an intriguing conjecture, but the manuscript provides no theoretical discussion of potential realisability obstructions:
- Condition \eqref{eq:col_feasible} is a necessary condition for column sums *without* the row-sum constraint $\rho = 0$. When $\Lambda_{n, U(n)-1}$ contains only a single feasible vector up to sign and that vector has very small slack in \eqref{eq:col_feasible}—as the manuscript itself observes at $n=42$, where there is a unique vector up to sign with slack $7$ at $p=3$ (`theory.tex`, line 397)—the entries in those $p$ columns are nearly forced to be the $pn$ largest values of $\{1,\dots,n^2\}$, leaving little combinatorial freedom to balance all $n$ row sums simultaneously.
- Meanwhile, the author's constructive realisability proof (Theorem 3.8(b)) only realises vectors up to $(\sqrt{12}-o(1))\sqrt{n}$, whereas $U(n)/\sqrt{n}$ already reaches $4.5$ at $n=100$ (well above $\sqrt{12} \approx 3.46$), and the finite-$n$ lower bounds from \eqref{eq:box2} converge slowly ($10$ vs. $26$ at $n=40$; $19$ vs. $45$ at $n=100$).

The paper would be strengthened by a brief, candid discussion in Section 3.5 or Section 6 of (i) what is known or expected about realisability of near-extremal vectors $\gamma$ satisfying \eqref{eq:col_feasible} with $\rho = 0$, and (ii) why the empirical evidence up to $n=46$ (where the lattice is still relatively low-dimensional) should or should not be taken as strong evidence that tight-slack obstructions never occur at larger $n$.

---

## Minor Comments & Technical Corrections

1. **Wrong cross-reference in Introduction (`introduction.tex`, line 31):** The displayed double inequality $(\sqrt{12}-o(1))\sqrt{n} \le k^*(n) \le \sqrt{2(n-1)\log(n^4/4)} \le 2\sqrt{2}\sqrt{n\log n}$ is attributed to `(\Cref{prop:chain})`. It should cite `\Cref{thm:perm_threshold}(a),(b)` (Proposition `prop:chain` is only the construction for $n \ge 8$ with $4\mid n$, $n \ge 18$ with $n \equiv 2\pmod 4$, or $n \ge 35$ odd).

2. **Positivity of $\alpha$ in Proof of Theorem 3.8(b) (`theory.tex`, line 291):** Write "Fix $\alpha \in (0, \sqrt{12})$" rather than "Fix $\alpha < \sqrt{12}$", so that $k = \lfloor \alpha\sqrt{n} \rfloor \ge 1$ and $K = k+1 \ge 2$ for sufficiently large $n$, matching the hypothesis $K \ge 2$ of Lemma 3.13 (`lem:box2`).

3. **Integral bound for $\sum_{t=1}^k t\log t$ (`theory.tex`, line 307):** The manuscript writes $\sum_{t=1}^k t\log t \ge \int_0^k x\log x\,dx = \frac{k^2}{2}\log k - \frac{k^2}{4}$. Because $x\log x$ is *not* monotone on $[0,1]$ (it decreases on $(0,1/e)$ and is negative on $(0,1)$), this inequality looks dubious at first glance even though it is true. Please write the one-line justification explicitly: since $x\log x$ is increasing on $[1,\infty)$ and $1\log 1 = 0 > -\frac14 = \int_0^1 x\log x\,dx$, we have $\sum_{t=1}^k t\log t \ge \int_1^k x\log x\,dx > \int_0^k x\log x\,dx = \frac{k^2}{2}\log k - \frac{k^2}{4}$.

4. **Real polynomial hypothesis in Lemma 3.10 (`theory.tex`, line 150):** When quoting Schur's theorem \cite{schur1933} via \cite[(1.4)]{erdosturan1950}, specify "a real polynomial $f = \sum_{j=0}^m a_j t^j$" (or clarify that Erdős–Turán's bound holds for complex polynomials as well) to avoid any ambiguity for the reader.

5. **Consistency of $p=0$ remark in Appendix B (`appendix.tex`, line 118):** In the $n \equiv 2 \pmod 4$ proof (`appendix.tex`, line 60), the author helpfully notes "(for $p=0$, $|R_j| = m+1$ and we use the first $m$ rows)". The odd-$n$ proof (`appendix.tex`, line 118) has the exact same situation ($H = 2m+1$, so $|R_j| = m+1$ for even $j$), and should include the same parenthetical remark (while noting that the formula holds for all $r \in R_j$, ensuring constant sign on all $m+1$ rows as required by Proposition 3.15(ii)).

6. **Verification of Appendix B and Section 3.4 details (for the editor's record):** I independently verified:
   - Lemma 3.10 (`lem:schur`) and the floor step in the proof of Theorem 3.8(a) (confirming no off-by-one error: $k = \lfloor X \rfloor \implies k+1 > X$);
   - Lemma 3.13 (`lem:box2`), including cell disjointness across dipoles and the case $K=2$;
   - Every inequality in Lemma 3.14 (`lem:ap_sums`), including the boundary case $m=2$;
   - The $4 \mid n$ construction in Section 3.4, the $n \equiv 2 \pmod 4$ ($n \ge 18$) construction in Appendix B, the four mod-$8$ cases of the odd-$n$ ($n \ge 35$) construction in Appendix B (including the $3 \times n$ rectangle, swapped $\mathcal{S}_1, \mathcal{S}_3$, gap/tail lengths, and $\sigma - \delta$ parities), and Lemma `lem:twin_squares`;
   - The hand proofs of Theorem 3.8(c) for $n \ge 14$ and $n \ge 18$ (including the Catalan-number Parseval identity and growth-factor comparisons).
   All of these calculations are correct.

---

## Assessment of Novelty, Rigor, Cohesion, and Journal Fit

- **Novelty:** **High.** The permutation threshold $k^*(n)$ is a natural, clean combinatorial invariant bridging magic squares and restricted-coefficient polynomials, and the interleaved-dipole lower bound matching the unrestricted Dirichlet box-principle constant $\sqrt{12}$ across all residue classes is genuinely clever and non-trivial.
- **Rigor:** **High (after fixing the Appendix B line 95 gap and clarifying Footnote 1).** The proofs in Sections 3.3–3.5 and Appendix B are remarkably careful and explicit, and the exact arithmetic certificates for $n \le 40$ (including the Gram-determinant index-$1$ basis check in Appendix A) meet high standards for computer-assisted proofs.
- **Cohesion:** **Weak to Moderate.** As detailed in Major Critique 2, the paper currently stitches together two distinct investigations (polynomial vanishing for semi-magic squares vs. random-arrangement quadratic assignment energies with diagonals) under a filtration narrative that does not quite fit.
- **Journal Fit:** **Strong** for a top combinatorics or applied-mathematics journal (e.g., *Electronic Journal of Combinatorics*, *European Journal of Combinatorics*, *Advances in Applied Mathematics*)—especially if the polynomial-vanishing half is either given its own standalone treatment or integrated much more honestly with the probabilistic half.

---

## Final Recommendation & Required Changes

**Recommendation: Major Revision.**

To be suitable for publication, the revised manuscript should address the following required changes:
1. **Resolve the Amoroso (1995) discrepancy** in Section 3.3 and Footnote 1: state clearly whether \cite[Thm.~2]{amoroso1995} applies at $K \asymp \sqrt{D}$ or has a proof-regime limitation, avoid repeatedly leaning on "as stated" without resolution, and clarify the distinct roles of Bombieri–Vaaler (1987), Mignotte (1982), Borwein–Erdélyi–Kós (1999), and Erdélyi (2016) (including whether $\ell^2$/$\ell^\infty$ norms can sharpen the constant in Theorem 3.8(a)).
2. **Address the structural cohesion** between the polynomial-threshold half and the random-energy half—either by splitting the manuscript so that the permutation-threshold contribution stands on its own, or by substantially revising the framing to account for the semi-magic vs. magic/diagonal mismatch.
3. **Repair the logical gap in Appendix B (line 95)** by explicitly noting that the interval endpoints $\mu_1 \pm W_1$ and $sn^2 - \mu_2 \pm W_2$ are integers (congruent to $k_1 a_1 \pmod 3$).
4. **Deepen the discussion of Conjecture 3.16 (`conj:lattice`)** with regard to realisability obstructions when the majorisation inequalities \eqref{eq:col_feasible} have small slack.
5. **Incorporate all minor technical corrections** (Items 1–5 above).
