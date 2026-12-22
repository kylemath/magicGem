# Simulated Adversarial Referee Report — Round 2 Re-Review

- **Simulated Referee Persona:** Research tradition of **Matthias Beck** *(enumerative combinatorics, magic squares, Ehrhart theory, inside-out polytopes, and exact enumeration of $4\times 4$ magic squares; simulated Round 2 peer review in this scholarly tradition, not an actual letter from the living individual)*
- **Review Stage:** **Round 2 Adversarial Re-Review**
- **Domain Focus:** Combinatorial originality and structural unity, small-order exact proofs and enumerations, explicit semi-magic constructions (Appendix B), polyhedral and Ehrhart-theoretic positioning, and independent computational verification of newly added combinatorial claims
- **Manuscript Title:** *Polynomial Moments of Magic Squares and the Permutation Threshold*
- **Round 1 Recommendation $\to$ Round 2 Recommendation:** **Major Revision $\to$ Minor Revision**

---

## 1. Executive Summary

The author has carried out an ambitious, substantive, and largely very successful revision that genuinely transforms the manuscript. Rather than making cosmetic edits, the revision adopts the Handling Editor's **Path A** with real mathematical substance: introducing the parallel diagonal-sliced filtration $\mathcal{M}_k(n) = \mathcal{Z}_k(n)\cap\{\delta_{\mathrm m}=\delta_{\mathrm a}=0\}$ and its *magic permutation threshold* $k_{\mathrm{mag}}^*(n) \le k^*(n)$, proving $k_{\mathrm{mag}}^*(4) = 3 = k^*(4)$ by hand via a clean new $4\times 4$ diagonal-balanced witness matrix, computing the complete $n=3$ and $n=4$ filtration ladders through $k=2$ (`|Z_2(4)| = 11,088,656` and `|M_2(4)| = 92,832`), removing the tangential standalone Section 5.2 while folding the single-transposition identity cleanly into Section 2.2, articulating the polyhedral distinction between non-negative magic-square cones and distinct-entry inside-out polytopes alongside the permutohedron $\Pi(v)$, cleaning up every single symbol collision in Appendix B while explaining the $K_0 \equiv -n \pmod 8$ parity obstruction up front, and adding the elegant fourth-cumulant Edgeworth expansion in Section 5.1.

I independently audited every revised file and computationally verified every newly introduced combinatorial claim—including writing an independent C enumerator based directly on the lattice equations of $\Lambda_{4,2} = \Z(1,-3,3,-1)$ to cross-check the new $n=4$ filtration counts and row-balance splits. Every newly added combinatorial result (the $4\times 4$ witness, the exact $k=2$ counts and splits, the folded transposition identity, the Appendix B parity and endpoint proofs, and the Edgeworth closed forms) is **100% verified**.

Nevertheless, my adversarial audit uncovered **three concrete mathematical errors newly introduced during the revision**—one of which leaves my Round 1 Major Critique 2 (the $n=3$ covolume-$1$ proof) still broken—plus one subtle group-action overstatement in Section 5.1 and a handful of notation/editorial slips:
1. **Broken $n=3$ covolume-$1$ determinant (`sections/computations.tex`, line 93):** The four weight-difference vectors exhibited for $n=3$ have **determinant $-2$**, not $\pm 1$; every one of them has even coordinate sum, so they span only an index-$2$ sublattice of $\Z^4$.
2. **Factor-of-$2$ algebraic error in the new displayed variance-ratio formula (`sections/random.tex`, line 165):** Dividing \eqref{eq:var_identity} by $V_{\chi^2}$ gives $-\frac{2N+3}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)}$, *not* $-\frac{2(2N+3)}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)}$.
3. **Spurious $N^{-1/2}$ factor in Bolthausen's Berry–Esseen bound (`sections/background.tex`, line 132):** With the Euclidean norm $\|a-\bar a\|_2$, the rate is $O(\max|a_i-\bar a|/\|a-\bar a\|_2)$ (no $N^{-1/2}$ factor); the displayed $O(N^{-1/2}\max|a_i-\bar a|/\|a-\bar a\|_2)$ contradicts the immediately following parenthetical rates $O(n^{-1/2})$ and $O(n^{-1})$.
4. **Overstated free-action explanation for Table 4 divisibility by $8$ (`sections/computations.tex`, line 63):** Entry complementation $\iota: S\mapsto 17-S$ together with the row/column-preserving subgroup $H \subset D_4$ acts freely on $(0,1),(1,0),(1,4),(4,1)$, but does **not** act freely on $(4,0)$ and $(0,4)$, where $s_h\iota$ fixes $6{,}544$ arrangements and $r_2\iota$ fixes $496$ arrangements (giving size-$4$ orbits).

All of these are surgical, one-line to one-sentence repairs requiring no structural rework or new computation. I therefore upgrade my recommendation from **Major Revision** to **Minor Revision**, contingent on correcting these specific items cleanly before final acceptance.

---

## 2. Audit of Round 1 Issues

### A. Referee 2 (Beck Tradition) Round 1 Major Critiques

| Round 1 Item | Status | Verification & Exact Revised Evidence |
| :--- | :--- | :--- |
| **Major Critique 1:** Conceptual unity — bridge the semi-magic filtration $\mathcal{Z}_k(n)$ with the diagonal-augmented objects of Sections 4–5 via $\mathcal{M}_k(n)$ and $k_{\mathrm{mag}}^*(n)$, add quantitative $k=2$ content at $n=4$, and remove/absorb tangential Section 5.2. | **Resolved** *(with two minor residual polish items)* | Excellently executed across the entire manuscript: `abstract.tex` (line 2), `introduction.tex` (lines 17–22, 53), `background.tex` (Table 1, lines 163–165), `theory.tex` (lines 81–92, 327–329), `random.tex` (lines 4–6), `computations.tex` (lines 9, 15, 45–61, 86–88), and `discussion.tex` (lines 4, 15–16). Standalone Section 5.2 is removed and the single-swap identity is cleanly absorbed into `background.tex` line 83. *(Two small residual polish items noted in Section 3 below: `background.tex` line 72 still writes "axial moment filtration" instead of "diagonal-sliced filtration $\mathcal{M}_k(n)$", and Section 5 now has a lone Subsection 5.1 with no Subsection 5.2.)* |
| **Major Critique 2:** Technical error in the covolume-$1$ argument (`computations.tex`, old line 91): (a) modulo-$\Z e_1 + \Z e_2$ reduction for $e_3, e_4$ at $n \ge 4$, and (b) separate unimodular proof at $n = 3$. | **Partially Resolved** *(Mandatory fix remaining at $n=3$)* | **Part (a) ($n \ge 4$) is Resolved and Verified:** `computations.tex` line 93 gives $w(0,2)-w(0,1)=e_1$, $w(2,0)-w(1,0)=e_2$, $w(0,0)-w(0,1)=(-1,0,1,0)\equiv e_3\pmod{\Z e_1}$, and $w(0,n-1)-w(0,n-2)=(1,0,0,1)\equiv e_4\pmod{\Z e_1}$. I verified explicitly that for all $n \ge 4$, $(0,1),(0,2),(1,0),(2,0),(0,n-2)$ are off both diagonals, $(0,0)\in D_{\mathrm m}\setminus D_{\mathrm a}$, $(0,n-1)\in D_{\mathrm a}\setminus D_{\mathrm m}$, and the $4\times 4$ matrix has $\det = 1$.<br>**Part (b) ($n = 3$) is STILL BROKEN:** The four differences displayed on `computations.tex` line 93 have **determinant $-2$**, not $\pm 1$! (Detailed in Section 3, Issue 1 below.) |
| **Major Critique 3:** Appendix B (odd $n \ge 35$): derive the $K_0 \equiv -n \pmod 8$ parity obstruction up front and eliminate symbol collisions ($K, x, S, r, t, \sigma$). | **Resolved** | Thoroughly and cleanly executed in `appendix.tex` lines 69–126. Lines 70–71 derive $\sum_{w=1}^{(N-1)/2}w = (n^4-1)/8 \equiv 0 \pmod 2 \implies (K_0^2n^2-1)/8 \equiv 0 \pmod 2 \implies K_0 n \equiv \pm 1 \pmod 8$, which combined with odd $H \implies K_0 n \equiv -1 \pmod 4$ uniquely forces $K_0 n \equiv -1 \pmod 8 \iff K_0 \equiv -n \pmod 8$, yielding the least odd solutions $K_0 \ge 3$ as $\{7,5,3,9\}$. An automated regex audit of lines 68–127 confirms **zero** leftover occurrences of bare $K$, $x$, $S$, or $\sigma$; all local variables were cleanly renamed ($K \to K_0$, $x \to z$, $S \to s_0$, $n = 8q_0 + r_0$, $\sigma \to d_{\mathrm{rem}}$) with no new collisions. *(One ultra-minor note: explaining in a parenthetical why $K_0 \ge 3$ is required—namely that a $1\times n$ rectangle cannot have zero column sums with distinct entries—would make line 71 even more self-contained, though it is clear from context.)* |
| **Major Critique 4:** Polyhedral literature positioning (non-negative Ehrhart cones vs. distinct-entry inside-out polytopes; accurate credit to Beck–van Herick 2011) and identifying \eqref{eq:col_feasible} as the permutohedron $\Pi(v)$. | **Resolved** | Cleanly resolved across `introduction.tex` (lines 5, 26–27, 44), `background.tex` (line 137; Table 1 lines 164, 166), `theory.tex` (lines 142, 169–172, 348–349, 387, 395–398), and `discussion.tex` (lines 7–10). Line 5 of `introduction.tex` cleanly separates non-negative Ehrhart theory (`stanley1973magic,ehrhart1973magic,ahmed2003polyhedral`) from inside-out polytopes enforcing distinctness (`beck2006insideout,beck2010enumeration`); `background.tex` line 137 accurately credits Beck–van Herick for computing the full inside-out Ehrhart quasipolynomial; and `theory.tex` line 142 invokes Rado's theorem to identify \eqref{eq:col_feasible} with $\Pi(v) = \operatorname{conv}\{\pi(v):\pi\in S_n\}$, unifying the lattice formulation of $U(n)$ and Conjecture 3.16 via $\Lambda_{n,k}\cap\Pi(v)$. |

### B. Referee 2 Round 1 Minor Comments

| Round 1 Minor Item | Status | Verification & Exact Revised Evidence |
| :--- | :--- | :--- |
| **Minor 1:** Explicit identification of $n\times n$ grid with $S_{n^2}$. | **Resolved** | `background.tex` line 7: *"ordering the grid row-major ($c \leftrightarrow ni+j+1$) identifies the set of all arrangements of order $n$ with the symmetric group $S_{n^2}$."* |
| **Minor 2:** Tuple definition of $(H,D)$ and domain of $R_j$ in Proposition 3.15. | **Resolved** | `theory.tex` line 259 writes $\bigl((n-K_0)/2,\,(n-K_0)/2-3\bigr)$ and line 265 writes $R_j = \{0 \le r < H : r \equiv j \pmod 2\}$. |
| **Minor 3:** Explain $j = 2D-2$ placement in Theorem 3.8(b) vs. `anc/kstar_chain.py`. | **Resolved** | `theory.tex` line 298 and `appendix.tex` line 25 explicitly note that $j = 2D-2$ satisfies Lemma 3.14 ($q = D-1 < 2m$) and is retained in `anc/kstar_chain.py`, while the proof uses $|F_{2D-2}| \ge 1$ for clean pairing. |
| **Minor 4:** Sharp $n=17$ Parseval threshold note in Theorem 3.8(c). | **Resolved** | `theory.tex` line 342 explicitly observes $\max_j|\gamma_j| = \binom{15}{6} - \binom{15}{5} = 2002 \le 2312$ at $n=17$ (matching Table 2), showing sharpness of the $n=18$ Parseval cutoff. |
| **Minor 5:** Integer-endpoint gap in Appendix B (old line 95). | **Resolved** | `appendix.tex` lines 97–98 explicitly prove that all four endpoints $\mu_1 \pm W_1$ and $sn^2 - (\mu_2 \pm W_2)$ are integers congruent to $k_1 a_1 \pmod 3$. I checked every algebraic identity and tested all $17 \le b \le 29$, $s \in \{1,2\}$ in Python: 100% verified. |
| **Minor 6:** Table 4 entry-complementation symmetry remark. | **Partially Resolved** *(Overstated — see Section 3, Issue 4)* | Added at `computations.tex` line 63, but closer Round 2 analysis reveals a genuine subtlety (missed in my own Round 1 note!): $H\times\langle\iota\rangle$ acts freely on $(0,1),(1,0),(1,4),(4,1)$, but **not** on $(4,0)$ and $(0,4)$. Detailed in Section 3, Issue 4. |
| **Minor 7:** Printed witnesses in Appendix D. | **Verified (Unchanged)** | Unchanged and remain valid. |
| **Minor 8:** BibTeX key `beck2010enumeration` (year 2011). | **Acknowledged** | Year renders correctly as 2011; no issue. |

### C. Cross-Cutting Tier 1 & Tier 2 Audit (Items Raised by Referees 1, 3, 4 & Editor)

- **Corollary 4.5 stray sentence (`random.tex`, line 149):** **Resolved.** Deleted cleanly; Bolthausen's rate is now noted on line 152 (though the rate formula in `background.tex` line 132 introduced a scaling error—see Issue 3 below).
- **Remark 4.6 kurtosis vs. without-replacement attribution (`random.tex`, lines 162–168):** **Partially Resolved.** The statistical attribution and effective-rank explanation are now conceptually right, *but* the newly displayed exact ratio formula on line 165 has a factor-of-$2$ algebraic error in the $(\tr A)^2/\tr(A^2)$ term (see Issue 2 below).
- **Local-limit conjecture (`discussion.tex`, line 13) & Edgeworth expansion (`computations.tex`, lines 102–116):** **Resolved and Verified.** Both the conjecture ($|L_n|/G_n \to 1$) and the exact rational Edgeworth formulas via $c_n^{\mathrm{Edg}} = 1 + (\Var(Q) - 8)/8$ were independently derived and verified symbolically and numerically against explicit matrices for $3 \le n \le 8$.
- **Amoroso (1995) & `erdelyi2016` (`theory.tex`, lines 159–174):** **Resolved** *(with one minor citation-formatting glitch on line 160: `\cite[Thms.~2.1 and 2.8]{BEK1999,erdelyi2016}` combines two separate papers under one theorem list; see Polish Item 10 below).*
- **Computer-assisted proof hardening (`anc/kstar_check_certificates.py`, `anc/kstar_beyond40.py`, `anc/kstar_upper_second/lattice.py`, `theory.tex` lines 122, 398–399, `anc/README.md`):** **Resolved** *(with two minor notes).* I executed `anc/kstar_check_certificates.py` and `anc/kstar_beyond40.py` directly: both pass cleanly in seconds, verifying all upper-bound certificates ($14\le n\le 40$) and all lower-bound witnesses ($5\le n\le 40$ and $41\le n\le 46$). Uncertified $U(n)$ values for $n>40$ are consistently hedged, the odd-$n$ threshold ($n\ge 35$ vs. $25\le n\le 33$) is reconciled everywhere, and `anc/README.md`'s title and table are repaired. *(Minor note: in `anc/kstar_upper_second/lattice.py` line 42, checking Gram-determinant equality alone certifies unimodularity only once membership of `out` in $\mathrm{span}_\Z(B) = \Lambda_{n,k}$ is also asserted; and `anc/enum_n4.jsonl` / `anc/enum_n3.jsonl` were not updated with `Z2`/`M2` rows.)*

---

## 3. Audit of Newly Added Material & Newly Introduced Issues

### A. Newly Added Combinatorial & Analytical Results Independently Verified as Accurate

1. **New $4\times 4$ diagonal-balanced witness (`sections/theory.tex`, lines 327–329):**
   \[
   S = \begin{pmatrix} 12 & 3 & 9 & 10 \\ 14 & 2 & 5 & 13 \\ 1 & 11 & 16 & 6 \\ 8 & 15 & 7 & 4 \end{pmatrix}.
   \]
   Verified directly in Python/SymPy: bijection onto $\{1,\dots,16\}$; all four row sums equal $M(4) = 34$ ($\rho = 0$); column sums $(35, 31, 37, 31)$, giving $\gamma = (1,-3,3,-1)$ and $P_\gamma(t) = (1-t)^3 \in \Lambda_{4,2}\setminus\{0\}$; main diagonal $12+2+16+4=34$ and anti-diagonal $10+5+11+8=34$ ($\delta_{\mathrm m}=\delta_{\mathrm a}=0$). Thus $S \in \mathcal{M}_2(4)\setminus\mathcal{M}_3(4)$, giving a clean, self-contained hand proof that $k_{\mathrm{mag}}^*(4) \ge 3$ and hence $k_{\mathrm{mag}}^*(4) = 3 = k^*(4)$.

2. **New $n=4$ filtration ladder and row-balance splits (`sections/computations.tex`, Proposition 5.3 & line 86):**
   To audit these counts without relying on the author's code, I compiled and ran `anc/lowmode_enum.c` (`n=3,4`, modes `Z2, M2`) **and** wrote a completely independent C meet-in-the-middle enumerator formulated directly from the rank-$1$ lattice equations $\rho, \gamma \in \Lambda_{4,2} = \Z(1,-3,3,-1)$ (i.e., $R_0+R_3 = R_1+R_2 = 68$, $3R_0+R_1 = 136$, and likewise for columns) rather than power-sum moments $\sum j s_{ij}, \sum j^2 s_{ij}$. Both programs agree to the last digit with Proposition 5.3 and line 86, and yield the full $(r_{\mathrm{bal}}, c_{\mathrm{bal}}) \in \{0,4\}^2$ matrices:
   - $|\mathcal{Z}_2(4)| = 11{,}088{,}656 = 8{,}650{,}208 + 2{,}438{,}448$, with $(0,0) = 6{,}761{,}264$, $(0,4) = (4,0) = 1{,}888{,}944$, and $(4,4) = 549{,}504$ (all divisible by $8$; exact transpose symmetry; exact semi-magic count at $(4,4)$).
   - $|\mathcal{M}_2(4)| = 92{,}832 = 65{,}768 + 27{,}064$, with $(0,0) = 45{,}744$, $(0,4) = (4,0) = 20{,}024$, and $(4,4) = 7{,}040$ (all divisible by $8$; exact transpose symmetry; exact magic-square count at $(4,4)$).
   - I also audited `anc/lowmode_recount.py` for mode `M2` (6 statistics packed in base $1000$): the maximum half-grid statistic is $410 < 1000$ and the maximum packed key is $\le 3.1\times 10^{16} < 2^{63}-1$, so no overflow or base collision occurs.
   - All ratios and percentages on lines 87–88 ($7{,}040/14{,}639{,}440 \approx 0.0481\%$, $7{,}040/92{,}832 \approx 7.5836\%$, $9{,}637{,}312/14{,}639{,}440 \approx 65.83\%$) and the diagonal-only count $2150\cdot(4!)^2\cdot 8! = 49{,}932{,}288{,}000$ on line 60 are verified exact.

3. **Folded single-transposition increment (`sections/background.tex`, line 83):**
   Verified algebraically: swapping $a \ne b$ with $d = s_b - s_a$ increases $\delta_L$ by $+d$ on lines containing $a$ alone and by $-d$ on lines containing $b$ alone, leaving lines containing both or neither unchanged. Summing $\delta_L(S^{ab})^2 - \delta_L(S)^2$ gives $d^2\lambda(a,b) + 2d(u_S(a) - u_S(b))$ exactly, since lines containing both $a$ and $b$ cancel in $u_S(a) - u_S(b)$. Because every cell lies in $2$, $3$, or (at the odd-$n$ centre) $4$ lines, any two distinct cells share at most $1$ line, and the odd-$n$ centre shares a diagonal with every other diagonal cell, one indeed has $\lambda(a,b) \in \{2,\dots,6\}$ for all $n \ge 3$ (specifically $\{3,4,5\}$ at $n=3$ and $\{2,\dots,6\}$ for $n \ge 4$), so $N^2\Efull(S^{ab}) = d^2\lambda(a,b) \ge 2$ for every magic square. The folded remark fits naturally and cleanly in Section 2.2.

4. **Fourth-cumulant Edgeworth expansion (`sections/computations.tex`, lines 102–115):**
   Verified by hand that for a zero-mean, identity-covariance, third-cumulant-free $4$-vector $W$, $H_4(0) = 3$, $H_2(0)^2 = 1$, and $\frac{1}{8}\sum_i \kappa_{iiii} + \frac{1}{4}\sum_{i<j}\kappa_{iijj} = \frac{1}{8}(\E[\|W\|_2^4] - 24) = \frac{1}{8}(\Var(Q) - 8)$. Both rational closed forms in lines 109–112, their Laurent expansions $1 - \frac{3}{10n} - \frac{c_2}{n^2} + O(n^{-3})$ ($c_2 = \frac{207}{50}$ odd, $\frac{96}{25}$ even), and their numerical evaluations at $n=5, 6, 10$ ($0.7708$, $0.8409$, $0.9312$) match exact symbolic calculations in SymPy against explicit Mahalanobis matrices for $3 \le n \le 8$.

---

### B. Newly Introduced Mathematical Errors & Subtle Gaps (Must Fix)

#### Issue 1 (Mandatory Mathematical Error): Determinant $-2$ in the $n=3$ covolume-$1$ proof (`sections/computations.tex`, line 93)

On line 93 of `sections/computations.tex`, the revised proof for $n=3$ reads:
> *"for $n=3$ (where no two off-diagonal cells are adjacent), the four differences $w(0,1)-w(0,0)=(1,0,-1,0)$, $w(1,0)-w(0,0)=(0,1,-1,0)$, $w(0,2)-w(0,1)=(1,0,0,1)$, and $w(2,1)-w(1,0)=(1,1,0,0)$ have determinant $\pm 1$ and likewise span $\Z^4$."*

**This is false.** The determinant of the matrix formed by these four vectors is **$-2$**, not $\pm 1$:
\[
\det\begin{pmatrix}
1 & 0 & 1 & 1 \\
0 & 1 & 0 & 1 \\
-1 & -1 & 0 & 0 \\
0 & 0 & 1 & 0
\end{pmatrix}
= -\det\begin{pmatrix}
1 & 0 & 1 \\
0 & 1 & 1 \\
-1 & -1 & 0
\end{pmatrix}
= -(1 + 1) = -2.
\]
Indeed, all four vectors have *even* coordinate sum ($0, 0, 2, 2$), so they span only an index-$2$ sublattice of $\Z^4$ (for instance, $v_4 - v_1 - v_2 = (0,0,2,0) = 2e_3$). (It appears the author copied the four vectors from Referee 3's Round 1 report without evaluating their determinant.)

**Fix:** Replace the fourth vector $w(2,1)-w(1,0)=(1,1,0,0)$ by $w(1,1)-w(0,0)=(1,1,0,1)$ (which has odd coordinate sum $3$ and yields determinant $-1$ together with the first three), or use all four differences relative to $(0,0)$:
\[
w(0,1)-w(0,0)=(1,0,-1,0),\quad w(1,0)-w(0,0)=(0,1,-1,0),\quad w(0,2)-w(0,0)=(2,0,-1,1),\quad w(1,1)-w(0,0)=(1,1,0,1),
\]
whose $4\times 4$ determinant is $-1$.

#### Issue 2 (Mandatory Algebraic Error): Spurious factor of $2$ in Remark 4.6 (`sections/random.tex`, line 165)

On line 165 of `sections/random.tex`, the newly added displayed identity reads:
\[
\frac{\Var(z^{\mathsf T}Az)}{V_{\chi^2}} = 1 - \frac{4N+6}{5N(N+1)} - \frac{2(2N+3)}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)} - \frac{3}{5}\,\frac{\sum_a A_{aa}^2}{\tr(A^2)}.
\]
Dividing the $(\tr A)^2$ term of \eqref{eq:var_identity} (`random.tex`, line 78), namely $-\frac{N(N+1)(2N+3)}{360}(\tr A)^2$, by $V_{\chi^2} = \frac{N^2(N+1)^2}{72}\tr(A^2)$ actually gives
\[
-\frac{72}{360}\cdot\frac{2N+3}{N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)} = -\frac{2N+3}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)} \sim -\frac{2}{5N}\,\frac{(\tr A)^2}{\tr(A^2)},
\]
**not** $-\frac{2(2N+3)}{5N(N+1)}\,\frac{(\tr A)^2}{\tr(A^2)}$! As printed, the coefficient is too large by a factor of $2$ (which would give $-\frac{8}{5n}$ for $\Efull$ and $-\frac{8}{5n^2}$ for $\Efour$, directly contradicting the correct values $-\frac{4}{5n}$ and $-\frac{4}{5n^2}$ stated two lines later on line 167). (Note: the other two coefficients, $1 - \frac{4N+6}{5N(N+1)}$ and $-\frac{3}{5}$, are exact.)

**Fix:** Delete the spurious factor `2` in the numerator of the $(\tr A)^2/\tr(A^2)$ term on `random.tex` line 165.

#### Issue 3 (Mandatory Scaling Error): Spurious $N^{-1/2}$ factor in Bolthausen's Berry–Esseen bound (`sections/background.tex`, line 132)

On line 132 of `sections/background.tex`, the revised sentence reads:
> *"Bolthausen \cite{bolthausen1984} an $O(N^{-1/2}\max|a_i-\bar a|/\|a-\bar a\|_2)$ Berry--Esseen bound (yielding an $O(n^{-1/2})$ normal-approximation rate for a single line or diagonal sum and $O(n^{-1})$ for $\langle x,z\rangle$)."*

Under the paper's notation (`background.tex`, lines 27–28; `random.tex`, line 145), $\|a-\bar a\|_2 = \bigl(\sum_i (a_i-\bar a)^2\bigr)^{1/2}$ is the Euclidean norm (not the RMS norm $\|a-\bar a\| = N^{-1/2}\|a-\bar a\|_2$). For a line indicator, $\max_i|a_i-\bar a| / \|a-\bar a\|_2 = (1-1/n)/\sqrt{n-1} = \Theta(n^{-1/2})$; for $x$, $\max_c|x_c|/\|x\|_2 = \Theta(n^{-1})$. Multiplying by an extra $N^{-1/2} = n^{-1}$ produces $O(n^{-3/2})$ and $O(n^{-2})$, which is false and directly contradicts the parenthetical rates $O(n^{-1/2})$ and $O(n^{-1})$ immediately following it! (For uniform $b$, $\frac{1}{N}\sum_j |b_j-\bar b|^3 / (\frac{1}{N}\sum_j (b_j-\bar b)^2)^{3/2} = \Theta(1)$, so Bolthausen's bound is $O(\max_i|a_i-\bar a|/\|a-\bar a\|_2) = O(N^{-1/2}\max_i|a_i-\bar a|/\|a-\bar a\|)$.)

**Fix:** Remove the spurious $N^{-1/2}$ (or replace $\|a-\bar a\|_2$ by the RMS norm $\|a-\bar a\|$), and note that this holds for $b$ of bounded third-moment ratio (such as the uniform entries $1,\dots,N$).

#### Issue 4 (Subtle Mathematical Inaccuracy): Non-free action of $H \times \langle\iota\rangle$ on cells $(4,0)$ and $(0,4)$ of Table 4 (`sections/computations.tex`, line 63)

On line 63 of `sections/computations.tex`, the manuscript states:
> *"(and entry complementation $S\mapsto 17-S$ commutes with $D_4$ while preserving balanced row and column counts, which explains why every individual cell of \Cref{tab:L4}—including off-diagonal cells fixed by only a $4$-element subgroup of $D_4$—is divisible by $8$)."*

*(In full candor, I suggested this remark in Round 1 Minor Comment 6—and on closer Round 2 inspection, it contains a genuine subtlety that must be corrected!)* Let $H = \{1, s_h, s_v, r_2\} \subset D_4$ be the $4$-element subgroup preserving rows vs. columns, and let $\iota(S) = 17 - S$. The $8$-element group $H \times \langle\iota\rangle$ **does** act freely on the four cells $(0,1)$, $(1,0)$, $(1,4)$, and $(4,1)$: any fixed point of $g\iota$ ($g\in H$) has opposite rows/columns paired with negated deviations (or zero deviations), forcing an *even* number of balanced rows and an *even* number of balanced columns, which cannot occur when either count equals $1$.

**However, $H \times \langle\iota\rangle$ does NOT act freely on $(4,0)$ or $(0,4)$!** By exact enumeration of fixed points in cell $(4,0)$:
- horizontal reflection plus complementation ($s_h\iota$, i.e., $s_{i,j} + s_{i,3-j} = 17$) fixes **$6{,}544$** arrangements in cell $(4,0)$ (all lying in $\mathcal{M}_2(4)$ as well, since $\gamma = (g_0,-3g_0,3g_0,-g_0)$);
- central rotation plus complementation ($r_2\iota$, i.e., $s_{i,j} + s_{3-i,3-j} = 17$) fixes **$496$** arrangements in cell $(4,0)$ (disjoint from $\operatorname{Fix}(s_h\iota)$ since $D_4$ acts freely).

Every such fixed point has stabilizer of order $2$ in $H \times \langle\iota\rangle$ and therefore an orbit of size **$4$**, not $8$, so the action of $H \times \langle\iota\rangle$ alone only explains divisibility of cell $(4,0)$ by $4$, not by $8$! (The reason $6{,}544 = 16 \times 409$ and $496 = 16 \times 31$—and hence cell $(4,0) = 100{,}728$—are still divisible by $8$ is that both fixed-point loci admit additional fixed-point-free involutions commuting with $H$: swapping the outer complementary pairs of rows $1$ and $2$ preserves $\operatorname{Fix}(s_h\iota)\cap(4,0)$, and simultaneously swapping rows $0\leftrightarrow 1$ and $2\leftrightarrow 3$ preserves $\operatorname{Fix}(r_2\iota)\cap(4,0)$.)

**Fix:** State this accurately: $H\times\langle\iota\rangle$ acts freely on the off-diagonal cells $(0,1),(1,0),(1,4),(4,1)$ (explaining their divisibility by $8$), whereas on $(4,0)$ and $(0,4)$ the fixed-point loci of $s_h\iota$ and $r_2\iota$ (sizes $6{,}544$ and $496$) have size-$4$ orbits under $H\times\langle\iota\rangle$ and are themselves multiples of $8$ via the fixed-point-free row-pair involutions preserving them.

---

### C. Newly Introduced Notation, Exposition & Documentation Polish Items

5. **Type error (`\supset` between cardinalities):**
   - `sections/introduction.tex`, line 53: `$|\mathcal{Z}_1(4)|=6{,}697{,}177{,}424\supset|\mathcal{Z}_2(4)|=11{,}088{,}656\supset|\mathcal{Z}_3(4)|=549{,}504$` and `$|\mathcal{M}_1(4)|=|L_4|=14{,}639{,}440\supset|\mathcal{M}_2(4)|=92{,}832\supset|\mathcal{M}_3(4)|=7{,}040$`.
   - `sections/computations.tex`, line 47 (Proposition 5.3): `$|\mathcal{Z}_1(3)|=760\supset|\mathcal{Z}_2(3)|=72$`.
   - Replace `\supset` between integers by `>` (or separate the set inclusions $\mathcal{Z}_1(4) \supset \mathcal{Z}_2(4) \supset \mathcal{Z}_3(4)$ from their sizes).

6. **Imprecise wording on $\Lambda_{4,2}$ (`sections/computations.tex`, line 86):**
   - *"$\Lambda_{4,2}=\Z(1,-3,3,-1)$ has no zero coordinate at all"* — the lattice $\Lambda_{4,2}$ contains $0=(0,0,0,0)$. Change to *"every nonzero vector of $\Lambda_{4,2}=\Z(1,-3,3,-1)$ has all four coordinates nonzero"*.

7. **Awkward phrasing "collapse strictly at degree $3$" (`sections/computations.tex`, line 47):**
   - Since `theory.tex` line 86 uses *"collapse strictly before $n-1$"*, writing *"both filtrations collapse strictly at degree $k_{\mathrm{mag}}^*(4)=k^*(4)=3$"* (where $3 = n-1$) invites misreading. Write *"both filtrations do not collapse until degree $k_{\mathrm{mag}}^*(4)=k^*(4)=3$ (with strict inclusions at $k=1,2$)"*.

8. **Leftover Round 1 phrasing and lone Subsection 5.1:**
   - `sections/background.tex`, line 72 still says *"sit at opposite ends of the axial moment filtration"* instead of *"sit at opposite ends of the diagonal-sliced filtration $\mathcal{M}_k(n)$"* (and note that $\Efull$ is equivalent to, rather than literally equal to, $\|P_W z\|^2$, as shown in Remark 2.6).
   - `sections/computations.tex`, line 6 now has a lone Subsection 5.1 with no Subsection 5.2 (following the removal of old Section 5.2). Either remove the `\subsection` heading (promoting `\label{sec:lowmode_n4}` to Section 5) or promote the local-limit / Edgeworth analysis starting at line 90 to Subsection 5.2.
   - `sections/appendix.tex`, line 38 still mentions *"and local-minimum statistics"* from the removed Section 5.2; trim or label as supplementary (matching `anc/README.md` line 39).

9. **Ambiguous combined citation (`sections/theory.tex`, line 160):**
   - `\cite[Thms.~2.1 and 2.8]{BEK1999,erdelyi2016}` attaches a single theorem list to two papers (whereas line 174 cites `erdelyi2016` for Thms. 2.1 and 2.2). Split into separate `\cite[...]{BEK1999}` and `\cite[...]{erdelyi2016}` with the exact theorem numbers for each paper.

10. **Minor ancillary archive sync (`anc/enum_n4.jsonl`, `anc/enum_n3.jsonl`, `anc/README.md`, `anc/kstar_upper_second/lattice.py`):**
    - Append the new `Z2` and `M2` run records to `anc/enum_n3.jsonl` and `anc/enum_n4.jsonl` so the archived JSONL files match the updated `lowmode_enum.c` and Proposition 5.3, and either archive `lowmode_recount.log` or remove its mention from column 3 of `anc/README.md` line 28.
    - In `anc/kstar_upper_second/lattice.py` line 42, checking Gram-determinant equality alone certifies unimodularity only together with checking that each row of `out` lies in $\mathrm{span}_\Z(B)$ (e.g., checking membership in $\Lambda_{n,k}$ or using `M.lll_transform()` and verifying integer unimodularity).

---

## 4. Final Round 2 Recommendation & Remaining Conditions

**Recommendation: Minor Revision.**

This is now a cohesive, original, and mathematically impressive paper that will make a strong contribution to a top combinatorics journal (*Electronic Journal of Combinatorics*, *European Journal of Combinatorics*, or *Advances in Applied Mathematics*). The major structural and conceptual concerns of Round 1 have been resolved admirably, and all newly introduced combinatorial theorems, witnesses, filtration counts, parity arguments, and Edgeworth formulas have been independently verified.

Acceptance requires only a quick final revision addressing the four specific mathematical items (Issues 1–4) and the brief notational/editorial cleanups (Items 5–10) above:
1. **Fix the $n=3$ unimodular quadruple** in `sections/computations.tex` line 93 (replacing the $\det = -2$ quadruple with a genuine $\det = \pm 1$ quadruple such as replacing $w(2,1)-w(1,0)$ by $w(1,1)-w(0,0) = (1,1,0,1)$).
2. **Remove the spurious factor of $2$** in the $(\tr A)^2/\tr(A^2)$ term of Remark 4.6 (`sections/random.tex`, line 165).
3. **Remove the spurious $N^{-1/2}$ factor** (or switch to the RMS norm) in Bolthausen's Berry–Esseen bound (`sections/background.tex`, line 132).
4. **Correct the Table 4 free-action remark** (`sections/computations.tex`, line 63) so it does not claim $H\times\langle\iota\rangle$ acts freely on $(4,0)$ and $(0,4)$.
5. **Apply the brief notation/polish fixes** (Items 5–10: `\supset` $\to$ `>` on cardinalities, "every nonzero vector of $\Lambda_{4,2}$", lone Subsection 5.1, `background.tex` line 72, split `\cite` on `theory.tex` line 160, and sync `anc/enum_n4.jsonl`).

Once these surgical corrections are made and checked by the editor, I will gladly support **Accept**.
