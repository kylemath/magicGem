# Round 2 Referee Report (Simulated Adversarial Re-Review)

- **Simulated Referee Persona:** Research tradition of **Tamás Erdélyi** *(polynomials with restricted and integer coefficients, Littlewood-type problems, Coppersmith–Rivlin inequalities, vanishing at $t=1$, and Prouhet–Tarry–Escott bounds; simulated Round 2 peer review in this scholar's research tradition, not an actual letter from the living individual)*
- **Domain Focus:** Polynomial-vanishing upper and lower bounds (Section 3.3–3.4), explicit combinatorial constructions (Appendix B), exact threshold determinations (Section 3.5), overall mathematical cohesion, and cross-cutting verification of newly revised formulas and proofs
- **Manuscript Title:** *Polynomial Moments of Magic Squares and the Permutation Threshold*
- **Round 1 Recommendation $\to$ Round 2 Recommendation:** **Major Revision $\to$ Minor Revision**

---

## Executive Summary

The author has carried out a thorough, responsive, and mathematically substantive revision that resolves the major structural and conceptual weaknesses of the Round 1 submission. In particular:
1. The core mathematical engine—Theorem 3.8(a)–(d), Proposition 3.15, and the completely rewritten Appendix B (now featuring the clean parity obstruction $K_0 \equiv -n \pmod 8$, the integer-endpoint mod-$3$ closure on lines 97–98, and zero symbol collisions)—is fully verified and mathematically sound.
2. Adopting Path A via the parallel diagonal-sliced filtration $\mathcal{M}_k(n) = \mathcal{Z}_k(n) \cap \{\delta_{\mathrm m} = \delta_{\mathrm a} = 0\}$ and its magic permutation threshold $k_{\mathrm{mag}}^*(n) \le k^*(n)$—backed by the explicit diagonal-balanced $4\times 4$ witness proving $k_{\mathrm{mag}}^*(4) = 3 = k^*(4)$ (`theory.tex`, lines 327–329), the intermediate $k=2$ counts $|\mathcal{Z}_2(4)| = 11{,}088{,}656$ and $|\mathcal{M}_2(4)| = 92{,}832$, the folding of the tangential single-swap subsection into Section 2.2, and the fourth-cumulant Edgeworth analysis—genuinely resolves the Round 1 structural split.
3. The Amoroso (1995) Footnote 1 contradiction has been transparently integrated into the main text of Section 3.3, the column-feasibility region is cleanly recognised as the permutohedron $\Pi(v)$, Conjecture 3.16 now has a candid tight-slack realisability discussion, and the standalone exact certificate checker (`anc/kstar_check_certificates.py`) executes cleanly in under one second and certifies both directions of Theorem 3.8(c),(d) for $5 \le n \le 40$.

However, an adversarial line-by-line and symbolic audit of the revised `.tex` files uncovered **six concrete errors introduced during the revision** (alongside several small leftover inconsistencies). Two of these sit directly in my primary domain of polynomial-vanishing citations and asymptotics: (i) `sections/theory.tex` line 160 uses a broken multi-key citation bracket `\cite[Thms.~2.1 and 2.8]{BEK1999,erdelyi2016}` that attributes a nonexistent "Theorem 2.8" to `erdelyi2016` while conflating $\ell^\infty$ and $\ell^p$ results; and (ii) `sections/introduction.tex` line 40 and `sections/discussion.tex` line 7 invert the direction of Amoroso's proof regime (writing *"above"* instead of *"below"* or *"outside"*), contradicting `sections/theory.tex` line 171. In addition, cross-checking newly edited lines elsewhere caught **two genuine mathematical errors**: (iii) a factor-of-$2$ algebraic mistake in the displayed variance-ratio formula of Remark 4.6 (`sections/random.tex`, line 165), and (iv) an explicit $4\times 4$ matrix in the repaired $n=3$ covolume-$1$ proof (`sections/computations.tex`, line 93) whose determinant is **$-2$ rather than $\pm 1$**. Finally, (v) a quantifier slip was introduced in `sections/theory.tex` line 291, and (vi) the set-inclusion symbol `\supset` is misused between integer cardinalities in `sections/introduction.tex` line 53 and `sections/computations.tex` line 47.

Because every one of these defects is localized and straightforward to fix without new theorems or computations, I upgrade my recommendation from **Major Revision** to **Minor Revision**, contingent on verifying each correction below.

---

## Audit of Round 1 Issues

### A. Referee 1 (Erdélyi Tradition) Round 1 Items

| Round 1 Item | Status | Verification Evidence & Remaining Gaps |
| :--- | :--- | :--- |
| **Major 1(a):** Amoroso (1995) Footnote 1 contradiction & Bombieri–Vaaler (1987) distinction (`theory.tex` §3.3, `introduction.tex`, `discussion.tex`) | **Partially Resolved** | Footnote 1 is removed and cleanly integrated into `sections/theory.tex` line 171; all unhedged `"as stated"` invocations are gone. Bombieri–Vaaler's $(\frac12+o(1))\frac{k^2}{n}\log\frac{n}{k}$ exponent ($\sqrt{12}$) is cleanly separated from Amoroso's cyclotomic $\frac14$ exponent ($\sqrt{24}$) and its auxiliary proof regime $\sqrt{D\log D}/K \to 0$ strictly *above* $K \asymp \sqrt{D}$ (and I verified that the zero-sum cube $\|\gamma\|_\infty \le n^3/4$ indeed lies inside $\Pi(v)$ for all $n$). **However**, `sections/introduction.tex` line 40 and `sections/discussion.tex` line 7 newly write *"above its / Amoroso's auxiliary proof regime"*, inverting the inequality and contradicting `theory.tex` line 171 (see New Issue 2 below). |
| **Major 1(b):** `BEK1999`, `erdelyi2016`, Mignotte (1982), and $\ell^2$/$\ell^\infty$ upper-bound discussion (`theory.tex` lines 158–174) | **Partially Resolved** | Mignotte's symmetrisation loss ($Q(t)$ vs. $Q(t^2)$) is accurately explained (`theory.tex`, line 159), and `erdelyi2016` (Thms. 2.1–2.2) is accurately described on line 174. **However**, line 160 introduces `\cite[Thms.~2.1 and 2.8]{BEK1999,erdelyi2016}`, which is both a LaTeX combined-bracket error and factually wrong (`erdelyi2016` has no Theorem 2.8; see New Issue 1 below), and line 174 slightly misattributes $\ell^p$ upper bounds to `\cite[Thm.~2.3]{BEK1999}` (which is only the $\ell^\infty$ real-polynomial lower-bound construction; the matching $\ell^\infty$ upper bound in `BEK1999` is Thm. 2.1). |
| **Major 2:** Structural cohesion & filtration framing (`abstract.tex`, `introduction.tex`, `background.tex`, `theory.tex`, `computations.tex`, `discussion.tex`) | **Resolved (with minor text holdovers)** | Path A is executed convincingly: the two parallel filtrations $\mathcal{Z}_k(n)$ and $\mathcal{M}_k(n) = \mathcal{Z}_k(n)\cap\{\delta_{\mathrm m}=\delta_{\mathrm a}=0\}$, the threshold $k_{\mathrm{mag}}^*(n) \le k^*(n)$, the diagonal-balanced $n=4$ witness proving $k_{\mathrm{mag}}^*(4)=3$, the exact $k=2$ counts at $n=4$, the removal of tangential §5.2, and the Edgeworth analysis form a cohesive manuscript. Minor holdovers remain in `background.tex` line 72 (still says *"axial moment filtration"* for $\Efour, \Efull$), `theory.tex` line 86 (singular *"the filtration"*), and `abstract.tex` line 2 (see Polish Items below). |
| **Major 3:** Appendix B line 95 interval-endpoint gap (`appendix.tex`, lines 97–98) | **Resolved** | `sections/appendix.tex` lines 97–98 now prove explicitly that all four endpoints $\mu_1 \pm W_1$ and $sn^2 - (\mu_2 \pm W_2)$ are integers congruent to $k_1 a_1 \pmod 3$ (via $\mu_1 - W_1 = k_1 a_1 + 3\binom{k_1}{2}$, $2W_1 \in 3\Z$, and $sn^2 - (\mu_2 \mp W_2) \equiv sn^2 - k_2 a_2 \equiv k_1 a_1 \pmod 3$). Independently verified in Python for $17 \le b \le 29$, $s \in \{1,2\}$. |
| **Major 4:** Conjecture 3.16 ($k^*(n) = U(n)$) tight-slack realisability analysis (`theory.tex`, lines 387–401) | **Resolved** | Cleanly formulated via $\Lambda_{n,k} \cap \Pi(v)$. Line 398 candidly analyses the $n=42$ slack-$7$ obstruction, explains why $\Pi(v)$ does not enforce $\rho=0$, distinguishes *at least one* vs. *every* vector, and notes the role of nonzero $\rho \in \Lambda_{n,U(n)-1} \cap \Pi(v)$. |
| **Minor 1:** Wrong `\Cref{prop:chain}` in Introduction (`introduction.tex`, line 31) | **Resolved** | Fixed to `\Cref{thm:perm_threshold}(a),(b)` (`introduction.tex`, lines 30–34). |
| **Minor 2:** Positivity of $\alpha$ in Proof of Theorem 3.8(b) (`theory.tex`, line 291) | **Partially Resolved** | Changed to $\alpha \in (0, \sqrt{12})$, **but** writing *"set $k=\lfloor\alpha\sqrt n\rfloor\ge1$ and $K=k+1\ge2$, and let $n\ge35$"* fails when $\alpha < 1/\sqrt{35}$ (see New Issue 5 below). |
| **Minor 3:** Integral bound for $\sum_{t=1}^k t\log t$ (`theory.tex`, line 307) | **Resolved** | Explicit monotonicity + $\int_0^1 x\log x\,dx = -\frac14 < 0$ justification added on line 307. |
| **Minor 4:** Real/complex polynomial hypothesis in Lemma 3.10 (`theory.tex`, line 151) | **Resolved** | Specifies *"a real or complex polynomial $f = \sum_{j=0}^m a_j t^j$"*. |
| **Minor 5:** Consistency of $p=0$ remark in odd-$n$ Appendix B (`appendix.tex`, line 121) | **Resolved** | Added explicitly on line 121, including the constant-sign verification on all $m+1$ rows. |

### B. Cross-Referee Round 1 Items Audited

- **Parity obstruction $K_0 \equiv -n \pmod 8$ and symbol cleanup in Appendix B** *(Refs. 2, 4)*: **Resolved.** Verified completely (see next section).
- **Permutohedron $\Pi(v)$ and inside-out polytope positioning** *(Editor, Ref. 2)*: **Resolved.** Accurately distinguished in `introduction.tex` line 5, `background.tex` line 137, and `theory.tex` lines 142, 348, 387.
- **Unhedged $U(n)$ values for $n > 40$ & odd-$n$ threshold ($n\ge 35$ vs. $n\ge 25$)** *(Ref. 4)*: **Resolved.** Uniformly hedged in `theory.tex` lines 122, 399; odd-$n$ threshold consistently reconciled across Proposition 3.15, `theory.tex` line 317, Figure 2 caption (line 378), Appendix A (line 25), and Appendix B (line 126). Direct execution of `anc/kstar_check_certificates.py` and `anc/kstar_chain.py` passed all checks cleanly.
- **Erroneous sentence at end of Corollary 4.5 (`random.tex`, line 149) & genuine LLT conjecture (`discussion.tex`, line 13)** *(Ref. 3)*: **Resolved.** Stray sentence deleted; Section 6 states $|L_n| = (1+o(1))\, N!\,(2\pi)^{-2}\det(\Sigma_U)^{-1/2}$.
- **Remark 4.6 variance-deficit decomposition (`random.tex`, lines 162–167)** *(Ref. 3)*: **Partially Resolved — NEW ALGEBRAIC ERROR introduced on line 165** (see New Issue 3 below).
- **Covolume-$1$ lattice proof (`computations.tex`, line 93)** *(Refs. 2, 3)*: **Partially Resolved — NEW MATHEMATICAL ERROR introduced in the $n=3$ case** (see New Issue 4 below).

---

## Audit of Newly Added Material & Newly Introduced Issues

### Verification of Sound Newly Added Material

1. **Rewritten Appendix B (`sections/appendix.tex`, lines 68–127):** I audited every renamed symbol ($K_0, z, s_0, q_0, r_0, d_{\mathrm{rem}}$) and verified all algebraic identities symbolically across all four residue classes $r_0 \in \{1, 3, 5, 7\} \pmod 8$ and $q_0 \ge 4$:
   - The parity obstruction derivation on lines 70–71 ($\sum_{w=1}^{(N-1)/2} w = (n^4-1)/8$ even, bottom-weight sum $(K_0^2 n^2 - 1)/8$ even $\implies K_0 n \equiv \pm 1 \pmod 8$, combined with odd $H \implies K_0 n \equiv -1 \pmod 4$, uniquely forcing $K_0 n \equiv -1 \pmod 8 \iff K_0 \equiv -n \pmod 8$ and hence $K_0 \in \{7,5,3,9\}$ for $K_0 \ge 3$) is completely rigorous and dramatically clarifies the mod-$8$ split.
   - Every formula for $H$, $w_0$, $\delta$, $C_{\min}$, $C_{\max}$, gap length, $L_{\mathrm{tail}}$, $L_{\mathrm{tail}} - 2DH$, $d_{\mathrm{rem}}$, and $d_{\mathrm{rem}} - \delta$ matches exact symbolic evaluation with zero typos.
   - Zero leftover instances of the old colliding symbols ($K$, $\sigma$, $8t+r$, $x=s-c$, $S=sn-b$) remain anywhere in lines 68–127. *(Trivial remark: on line 73, $H \ge 13, m \ge 6$ is strictly true for $q_0 \ge 4$—attained at $n=33$—and therefore true, albeit slightly loose, for $n \ge 35$, where $H \ge 15, m \ge 7$.)*
2. **Diagonal-balanced $n=4$ witness (`sections/theory.tex`, lines 327–329):** Verified directly in Python: the printed $4 \times 4$ matrix is a permutation of $\{1,\dots,16\}$ with $\rho = 0$, $\gamma = (1,-3,3,-1)$, $P_\gamma(t) = -(t-1)^3$, and $\delta_{\mathrm m} = \delta_{\mathrm a} = 0$, proving $k_{\mathrm{mag}}^*(4) = 3 = k^*(4)$ cleanly by hand.
3. **Fourth-cumulant Edgeworth expansion (`sections/computations.tex`, lines 104–115):** Verified the rational expressions for $c_n^{\mathrm{Edg}}$ (odd and even $n$), their asymptotic series $1 - \frac{3}{10n} - \frac{207}{50n^2} + O(n^{-3})$ and $1 - \frac{3}{10n} - \frac{96}{25n^2} + O(n^{-3})$, and the numerical evaluations $0.771$ ($n=5$), $0.841$ ($n=6$), and $0.931$ ($n=10$).
4. **Evaluation of the $\mathcal{M}_k(n) / k_{\mathrm{mag}}^*(n)$ bridge from a polynomial-theory standpoint:** The parallel filtration genuinely fixes the conceptual mismatch between Section 3 and Sections 4–5, and the $k=2$ counts at $n=4$ (together with the $\Lambda_{4,2} = \Z(1,-3,3,-1)$ explanation for why every member has $0$ or $4$ balanced rows, $8{,}650{,}208 + 2{,}438{,}448 = 11{,}088{,}656$ and $65{,}768 + 27{,}064 = 92{,}832$) give concrete algebraic content to the intermediate filtration levels. As a non-blocking mathematical observation for Section 6, the manuscript currently proves no lower bound on $k_{\mathrm{mag}}^*(n)$ beyond $n=4$ (not even $k_{\mathrm{mag}}^*(n) \to \infty$); it may be worth noting in one sentence in Section 6 that if one upgrades the base semi-magic square of Proposition 3.15 to a complementary-row *magic* square, either excluding the $\le 2$ row pairs per dipole meeting $D_{\mathrm m} \cup D_{\mathrm a}$ or adjoining $(\Delta_{\mathrm m}, \Delta_{\mathrm a})$ to the pigeonhole collision of Lemma 3.13 (at logarithmic cost $O(\log n) = o(n\log n)$) would transfer the $(\sqrt{12}-o(1))\sqrt{n}$ lower bound directly to $k_{\mathrm{mag}}^*(n)$.

---

### Newly Introduced Errors That Must Be Fixed

#### 1. Broken Combined Citation Bracket and Nonexistent Theorem Number (`sections/theory.tex`, lines 160 and 174)
On line 160, the revised text reads:
> *"Feeding the sharper $\ell^\infty$ or $\ell^2$ bounds of \Cref{lem:col_feasible} ($\log\|\gamma\|_\infty\sim 3\log n$ and $\log\|\gamma\|_2\sim\frac72\log n$, versus $\log\|\gamma\|_1\sim 4\log n$) into Coppersmith--Rivlin-type $\ell^p$ upper bounds `\cite[Thms.~2.1 and 2.8]{BEK1999,erdelyi2016}` leaves the asymptotic order $\sqrt{n\log n}$ unchanged (modifying at most the constant factor, where the elementary symmetrisation in \Cref{lem:schur} already achieves $2\sqrt2\approx2.83$)."*

There are three intertwined errors here:
- **LaTeX bracket bug:** Under `\bibliographystyle{plain}`, a multi-key `\cite[Thms.~2.1 and 2.8]{BEK1999,erdelyi2016}` renders as `[..., ..., Thms. 2.1 and 2.8]`, attaching `Thms. 2.1 and 2.8` to both entries (and visually to the second paper `erdelyi2016`).
- **Nonexistent theorem number in `erdelyi2016`:** Section 2 of Erdélyi (2016) (*Acta Arith.* 172 (2016), 271–284) contains **Theorems 2.1 and 2.2** ($p \in (1,\infty]$ and $p=1$); there is **no Theorem 2.8** in `erdelyi2016`.
- **Norm conflation and constant comparison:** `BEK1999` Theorems 2.1 and 2.8 are $\ell^\infty$-coefficient upper bounds (not general $\ell^p$), whereas `erdelyi2016` Theorems 2.1 and 2.2 give the $\ell^p$ Coppersmith–Rivlin bounds. Moreover, the published explicit constants in `BEK1999` Thm. 2.8 ($44.7$) and `erdelyi2016` Thms. 2.1–2.2 ($c_4 = 13$) are *strictly larger* than $2\sqrt{2} \approx 2.83$ even after replacing $4\log n$ by $3\log n$ or $\frac72\log n$.

*Fix:* Split the citation cleanly into `\cite[Thms.~2.1 and 2.8]{BEK1999}` (for $\ell^\infty$) and `\cite[Thms.~2.1 and 2.2]{erdelyi2016}` (for $\ell^p$), and state clearly that their published explicit constants exceed $2\sqrt{2}$. Similarly, on **line 174**, change `\cite[Thm.~2.3]{BEK1999}` to `\cite[Thms.~2.1 and 2.3]{BEK1999}` (and *"the sharp $\ell^\infty$ and $\ell^p$ Coppersmith--Rivlin upper bounds and matching real-polynomial constructions..."*), since `BEK1999` Theorem 2.3 is only the $\ell^\infty$ real-polynomial lower-bound construction while Theorem 2.1 is the matching $\ell^\infty$ upper bound.

#### 2. Inverted Direction of Amoroso's Proof Regime (`sections/introduction.tex`, line 40; `sections/discussion.tex`, line 7)
In `sections/theory.tex` line 171, the author accurately explains that Amoroso's auxiliary proof operates in the regime $\sqrt{D\log D}/K \to 0$ (i.e., $K \gg \sqrt{D\log D}$), *"strictly above the critical scaling $K \asymp \sqrt{D}$."* Consequently, the critical scaling $K \asymp \sqrt{n}$ lies **below** (or *outside*) Amoroso's proof regime. Yet both `sections/introduction.tex` line 40 and `sections/discussion.tex` line 7 invert the direction:
- `introduction.tex`, line 40: *"motivates the larger constant $\sqrt{24}$ **above** its auxiliary proof regime (\Cref{sec:kstar_upper})."*
- `discussion.tex`, line 7: *"(with cyclotomic constructions suggesting constants up to $\sqrt{24}$ **above** Amoroso's auxiliary proof regime; \Cref{sec:kstar_upper})"*

*Fix:* Replace `"above"` with `"below"` or `"outside"` (e.g., *"extrapolated below Amoroso's auxiliary proof regime"* or *"whose auxiliary proof operates strictly above the $\sqrt{n}$ scale"*), matching `theory.tex` line 171.

#### 3. Factor-of-$2$ Algebraic Error in Remark 4.6 (`sections/random.tex`, line 165)
Dividing Proposition 4.3 (`eq:var_identity`, `random.tex` line 78) by $V_{\chi^2} = \frac{N^2(N+1)^2}{72}\tr(A^2)$ (`random.tex` line 162) yields:
- from the $\tr(A^2)$ term: $\frac{(N-1)(5N+6)}{5N(N+1)} = 1 - \frac{4N+6}{5N(N+1)}$;
- from the $(\tr A)^2$ term: $-\frac{N(N+1)(2N+3)/360}{N^2(N+1)^2/72}\frac{(\tr A)^2}{\tr(A^2)} = -\frac{2N+3}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)}$;
- from the $\sum_a A_{aa}^2$ term: $-\frac{3}{5}\frac{\sum_a A_{aa}^2}{\tr(A^2)}$.

However, `sections/random.tex` line 165 prints an **erroneous extra factor of $2$** in the third term:
```latex
\frac{\Var(z^{\mathsf T}Az)}{V_{\chi^2}}=1-\frac{4N+6}{5N(N+1)}-\frac{2(2N+3)}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)}-\frac35\,\frac{\sum_aA_{aa}^2}{\tr(A^2)}.
```
That erroneous factor of $2$ would double the $(\tr A)^2$ deficit for $\Efull$ from $-\frac{4}{5n}$ to $-\frac{8}{5n}$, contradicting both \eqref{eq:var_identity} and line 167 directly below it.

*Fix:* Remove the spurious `2` so the third term reads `-\frac{2N+3}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)}`.

#### 4. Determinant-$-2$ Matrix in the Repaired $n=3$ Covolume-$1$ Proof (`sections/computations.tex`, line 93)
In the repaired covolume-$1$ argument (`sections/computations.tex`, line 93), the $n \ge 4$ case is now completely valid, **but** the newly inserted $n = 3$ case claims:
> *"for $n=3$ (where no two off-diagonal cells are adjacent), the four differences $w(0,1)-w(0,0)=(1,0,-1,0)$, $w(1,0)-w(0,0)=(0,1,-1,0)$, $w(0,2)-w(0,1)=(1,0,0,1)$, and $w(2,1)-w(1,0)=(1,1,0,0)$ have determinant $\pm1$ and likewise span $\Z^4$"*

Direct computation shows that the determinant of these four vectors is **$-2$, not $\pm 1$**:
\[
\det\begin{pmatrix}
1 & 0 & -1 & 0\\
0 & 1 & -1 & 0\\
1 & 0 & 0 & 1\\
1 & 1 & 0 & 0
\end{pmatrix}
= \det\begin{pmatrix}
1 & 0 & -1 & 0\\
0 & 1 & -1 & 0\\
0 & 0 & 1 & 1\\
0 & 0 & 2 & 0
\end{pmatrix} = -2.
\]
Hence these four differences generate only an index-$2$ sublattice of $\Z^4$!

*Fix:* Replace the fourth vector $w(2,1)-w(1,0)=(1,1,0,0)$ by $w(1,1)-w(0,0)=(1,1,0,1)$ (which gives determinant $-1$, verified symbolically, and genuinely spans $\Z^4$).

#### 5. Quantifier Slip in Proof of Theorem 3.8(b) (`sections/theory.tex`, line 291)
Line 291 reads:
> *"Fix $\alpha\in(0,\sqrt{12})$, set $k=\lfloor\alpha\sqrt n\rfloor\ge1$ and $K=k+1\ge2$, and let $n\ge35$."*

If $\alpha \in (0, 1/\sqrt{35})$, then at $n = 35$ one has $k = \lfloor\alpha\sqrt{n}\rfloor = 0 < 1$ and $K = 1 < 2$, violating the hypothesis $K \ge 2$ of Lemma 3.13 (`lem:box2`).

*Fix:* Write *"Fix $\alpha\in(0,\sqrt{12})$, let $n\ge\max(35,\lceil\alpha^{-2}\rceil)$, and set $k=\lfloor\alpha\sqrt n\rfloor\ge1$ and $K=k+1\ge2$."*

#### 6. Misuse of Set-Inclusion `\supset` Between Integer Cardinalities (`sections/introduction.tex`, line 53; `sections/computations.tex`, line 47)
Both `sections/introduction.tex` line 53 and `sections/computations.tex` line 47 place the set-containment symbol `\supset` between integers:
- `computations.tex`, line 47: `$|\mathcal{Z}_1(3)|=760\supset|\mathcal{Z}_2(3)|=72$`
- `introduction.tex`, line 53: `$|\mathcal{Z}_1(4)|=6{,}697{,}177{,}424\supset|\mathcal{Z}_2(4)|=11{,}088{,}656\supset|\mathcal{Z}_3(4)|=549{,}504$` (and identically for $|\mathcal{M}_k(4)|$).

*Fix:* Replace `\supset` with `>` (or separate the set inclusions $\mathcal{Z}_1(4) \supset \mathcal{Z}_2(4) \supset \mathcal{Z}_3(4)$ from their cardinalities).

---

### Minor Lingering Consistency & Polish Items

1. **Stale Round 1 phrasing in `sections/background.tex`, line 72:** Still reads *"The two energies sit at opposite ends of the axial moment filtration"* even though both $\Efour$ and $\Efull$ include the two main diagonals and sit at opposite ends of the **diagonal-sliced filtration** $\mathcal{M}_k(n)$. Update to match the two-filtration framing of the revised manuscript.
2. **Singular/plural filtration phrasing in `sections/theory.tex`, line 86 and `sections/abstract.tex`, line 2:**
   - `theory.tex` line 86 says *"the filtration collapses strictly before $n-1$ once $n$ is large enough"* directly after introducing *"two parallel nested filtrations"* on lines 81–85; change to *"both filtrations collapse strictly before $n-1$ once $n$ is large enough (since $k_{\mathrm{mag}}^*(n)\le k^*(n)$)."*
   - `abstract.tex` line 2 says *"Whereas real matrices require all $n-1$ moments, permutation arrangements of $\{1,\dots,n^2\}$ collapse strictly earlier once $n\ge14$"*—clarify *"the axial filtration $\mathcal{Z}_k(n)$ collapses strictly earlier once $n\ge14$"* (since $\mathcal{M}_k(n)$ already collapses early at $n=3$, as stated at the end of the abstract).
3. **"Limit laws" (plural) in `sections/abstract.tex` (line 2) and `sections/discussion.tex` (line 4):** Both refer to *"limit laws"* alongside $\Efour$, $\Efull$, and $I$, whereas Corollary 4.5 establishes a limit law only for $\Efour$ (and the four statistics $(T_1/\tau_1,\dots,T_4/\tau_4)$), while asymptotic normality of $\Efull$ is explicitly posed as an open question in Section 6. Writing *"a limit law for $\Efour$"* in the abstract (matching `introduction.tex` line 58) prevents any unintended overclaim.

---

## Final Round 2 Recommendation & Remaining Conditions

**Recommendation: Minor Revision.**

The core mathematics of this manuscript—above all the permutation threshold $k^*(n)$, the universal $(\sqrt{12}-o(1))\sqrt{n}$ interleaved-dipole realisability bound across all residue classes, the exact hand and certified lattice determinations through $n=40$, and the now-coherent two-track filtration and Edgeworth analysis—is strong, original, and ready for publication in a top combinatorics or applied-mathematics journal once the six localized defects caught in this re-review are repaired:

1. Split `\cite[Thms.~2.1 and 2.8]{BEK1999,erdelyi2016}` on `sections/theory.tex` line 160 into `\cite[Thms.~2.1 and 2.8]{BEK1999}` and `\cite[Thms.~2.1 and 2.2]{erdelyi2016}` (and update line 174 to `\cite[Thms.~2.1 and 2.3]{BEK1999}`), noting that their published constants exceed $2\sqrt{2}$.
2. Correct `"above"` $\to$ `"below"` (or `"outside"`) for Amoroso's auxiliary proof regime in `sections/introduction.tex` line 40 and `sections/discussion.tex` line 7.
3. Remove the erroneous factor of `2` in the third term of the displayed variance-ratio identity in `sections/random.tex` line 165.
4. Replace the determinant-$-2$ fourth vector $w(2,1)-w(1,0)$ in the $n=3$ covolume-$1$ proof (`sections/computations.tex`, line 93) with a genuinely unimodular choice such as $w(1,1)-w(0,0)=(1,1,0,1)$ (determinant $-1$).
5. Fix the quantifier threshold in the proof of Theorem 3.8(b) (`sections/theory.tex`, line 291) to $n \ge \max(35, \lceil\alpha^{-2}\rceil)$.
6. Replace `\supset` with `>` between cardinalities in `sections/introduction.tex` line 53 and `sections/computations.tex` line 47, and address the three minor consistency items in `background.tex` line 72, `theory.tex` line 86, and `abstract.tex` line 2.
