# Simulated Adversarial Peer Review Report — Round 2 Re-Review

- **Simulated Referee Persona:** Research tradition of **Michael J. Mossinghoff** *(simulated Round 2 peer review in this scholar's methodology, computational-number-theory standards, and computer-assisted proof verification priorities; not an actual letter from the living scholar)*
- **Review Stage:** Round 2 Re-Review
- **Domain Focus:** Computational number theory, experimental mathematics, integer polynomials with restricted coefficients vanishing at $t=1$, exact arithmetic certificates, and ancillary code verification
- **Manuscript Title:** *Polynomial Moments of Magic Squares and the Permutation Threshold*
- **Recommendation:** **Minor Revision (Round 1) $\longrightarrow$ Accept with Minor Corrections (Round 2)**

---

## Executive Summary

The author has executed a substantial, careful, and technically ambitious revision that addresses the vast majority of Round 1 concerns across all four reports. From the standpoint of computational number theory and computer-assisted proof verification, the flagship certificate pipeline is now markedly stronger: `anc/kstar_check_certificates.py` closes every mathematical soundness loophole raised in Round 1 and now performs a sub-second, standalone, standard-library exact verification of **both** directions of Theorem 3.8(c),(d) (upper-bound lattice certificates for $14 \le n \le 40$ and lower-bound witnesses for $5 \le n \le 40$). All Round 1 epistemic hedging issues ($U(n)$ for $n > 40$), odd-$n$ threshold inconsistencies ($n \ge 35$ vs. $25 \le n \le 33$), Conjecture 3.16 realisability analysis, symbol collisions ($K \to K_0$), and `anc/README.md` documentation errors have been cleanly resolved. Moreover, I independently executed and verified all newly added computational components—including the new $4 \times 4$ diagonal-balanced witness for $k_{\mathrm{mag}}^*(4) = 3$, both the C (`anc/lowmode_enum.c`) and independent NumPy (`anc/lowmode_recount.py`) meet-in-the-middle enumerators in modes `Z2` and `M2` (reproducing $|\mathcal{Z}_2(4)| = 11{,}088{,}656$ and $|\mathcal{M}_2(4)| = 92{,}832$ and their row-balance decompositions to the last digit), and the symbolic fourth-cumulant Edgeworth rational formulas (`anc/gaussian_estimate.py`).

However, an adversarial line-by-line audit of the revised code and newly inserted formulas uncovered **three concrete, verifiable bugs** that preclude unconditional acceptance without one final surgical correction pass:

1. **Incomplete unimodularity check in `anc/kstar_upper_second/lattice.py` (lines 41–42) and inaccurate prose claim in `sections/theory.tex` (line 399) / `sections/appendix.tex` (line 25):** Checking only `_prod_frac(gso(out)[1]) == _prod_frac(gso(B)[1])` does **not** certify unimodularity or lattice preservation ($\operatorname{span}_{\mathbb{Z}}(\mathrm{out}) = \operatorname{span}_{\mathbb{Z}}(B)$), because equal Gram determinants without verifying containment $\mathrm{out} \subseteq \operatorname{span}_{\mathbb{Z}}(B)$ (and $\det > 0$) are satisfied by arbitrary coordinate permutations or orthogonal transformations leaving $\Lambda_{n,k}$ altogether. Furthermore, `sections/theory.tex` (line 399) claims that *"two enumeration pipelines with exact Gram-determinant checks agree for every $n \le 100$"*, whereas `anc/kstar_verify.py` has no such check at all and `upper_bounds_14_100.json` predates the edit. (I independently verified via SymPy's `DomainMatrix.lll_transform()` that SymPy's LLL *is* unimodular at $k = U(n)$ for every $14 \le n \le 100$ in 23 seconds, so the archived $U(n)$ values are sound, but the code check and prose must be corrected.)
2. **Newly introduced mathematical error in the $n=3$ covolume-$1$ proof (`sections/computations.tex`, line 93):** The four explicit weight differences listed for $n=3$—$(1,0,-1,0)$, $(0,1,-1,0)$, $(1,0,0,1)$, and $(1,1,0,0)$—have determinant **$-2$**, not $\pm 1$, and therefore span only an index-$2$ sublattice of $\mathbb{Z}^4$. Replacing the fourth vector by $w(1,1) - w(0,0) = (1,1,0,1)$ fixes the determinant to $-1$.
3. **Newly introduced algebraic typo in Remark 4.6 (`sections/random.tex`, line 165):** Dividing \eqref{eq:var_identity} by $V_{\chi^2} = N^2(N+1)^2\operatorname{tr}(A^2)/72$ yields $-\frac{2N+3}{5N(N+1)}\frac{(\operatorname{tr} A)^2}{\operatorname{tr}(A^2)}$, **not** $-\frac{2(2N+3)}{5N(N+1)}\frac{(\operatorname{tr} A)^2}{\operatorname{tr}(A^2)}$; the spurious factor of $2$ also contradicts the asymptotic breakdown given two lines later.

In addition, I note a handful of quick defensive-hygiene polish items (minor schema strictness in `kstar_check_certificates.py`, splitting a multi-key citation on `sections/theory.tex` line 160, and updating `anc/enum_n3.jsonl`, `anc/enum_n4.jsonl`, `anc/run_all.sh`, and `submission/` after fixing the bugs). Because every single remaining item is completely localized and unambiguous, I recommend **Accept with Minor Corrections**, conditional on editorial verification of the three mandatory fixes above.

---

## Audit of Round 1 Issues

### A. Referee 4 (Mossinghoff Tradition) Round 1 Items

| Round 1 Item | Status | Verification Evidence from Revised Files & Direct Execution |
| :--- | :--- | :--- |
| **Major 1.1:** Duplicate-index and negative-index loophole in `anc/kstar_check_certificates.py` | **Resolved** | Lines 104–105 now enforce `type(p) is int and 1 <= p < n and sgn in ('+', '-')` and `isinstance(J, list) and len(J) == p and len(set(J)) == p and all(type(j) is int and 0 <= j < n for j in J)`. Adversarial tamper tests with duplicate indices `J = [j, j]` (`p=2`), negative indices `[j - n]`, `bool` in `J` or `p`, and invalid `sign` strings are all cleanly rejected with `AssertionError`. |
| **Major 1.2:** Missing `int`-type and length-$n$ checks on `B` and `g` in `anc/kstar_check_certificates.py` | **Resolved** *(minor schema nits remain; see Section 3)* | `is_int_vec(v, n)` (lines 24–25) enforces `isinstance(v, list) and len(v) == n and all(type(x) is int for x in v)` (rejecting `bool` and `float`), applied to every row of `B` (via `in_lattice`, line 88), every `g` (line 103), and every witness row (line 71). Line 86 rejects `bool`/`float` in `k` and `R2`. Tamper tests confirm rejection of `bool`/`float` in `B`, `k`, `R2`, `square`, wrong-length basis vectors, malformed `R2 = "1000/0"`, index-2 sublattice bases, and missing keys. *(Four non-soundness schema laxities remain in lines 83, 100, 123, 125; detailed below.)* |
| **Major 1.3:** End-to-end standalone witness + upper-bound verification of Theorem 3.8(d) | **Resolved** | `anc/kstar_check_certificates.py` (lines 70–79, 114–128) now verifies all upper-bound certificates ($14 \le n \le 40$) AND all lower-bound witnesses in `data_witnesses_variances.json` ($5 \le n \le 13$) and `kstar_witnesses.json` ($14 \le n \le 40$), matching `certified_k[n]` for every $14 \le n \le 40$, using only the Python standard library in $< 1\text{ s}$. Executed directly: passes completely and matches every entry of Table 2 (`sections/theory.tex`, lines 361–370) and Appendix D (`sections/appendix.tex`, lines 213–225). Documented accurately in `sections/theory.tex` (line 355), `sections/appendix.tex` (line 13), and `anc/README.md` (line 12). |
| **Major 2.1:** Unimodularity / lattice-preservation check in `anc/kstar_upper_second/lattice.py` | **Partially Resolved (Buggy)** | Line 42 added `assert _prod_frac(gso(out)[1]) == _prod_frac(gso(B)[1])`, which checks **only** Gram-determinant equality and omits both containment $\mathrm{out} \subseteq \operatorname{span}_{\mathbb{Z}}(B)$ (or $\Lambda_{n,k}$ membership) and positivity ($\det > 0$). Moreover, `anc/kstar_verify.py` (lines 68–73) has no check at all despite `sections/theory.tex` (line 399) claiming *"two enumeration pipelines with exact Gram-determinant checks"*, and `upper_bounds_14_100.json` was not re-run. **Must fix** (see Section 3, Issue 1). |
| **Major 2.2:** Uniform epistemic hedging of uncertified $U(n)$ for $n > 40$ | **Resolved** | `sections/theory.tex` line 122 now reads *"the uncertified computed upper bound $U(100)=45$"*; line 399 reads *"remain uncertified upper-bound candidates ... for instance $U(50)=30$, $U(80)=39$, and $U(100)=45$"*. Also consistent in `sections/introduction.tex` (lines 43–44), `sections/theory.tex` (lines 378, 394–396), and `sections/discussion.tex` (line 10). |
| **Major 3:** Odd-$n$ threshold alignment ($n \ge 35$ with $D=H-3$ vs. verified $25 \le n \le 33$) | **Resolved** | Consistently reconciled across Proposition 3.15 (`theory.tex`, line 253 & 259), Figure 2 caption (`theory.tex`, line 378), Appendix A (`appendix.tex`, line 25), Appendix B (`appendix.tex`, line 126), `anc/kstar_chain.py` (lines 7, 326–327), and `anc/README.md` (line 16). *(One tiny phrasing polish on `theory.tex` line 317: write "$25 \le n \le 31$ with $D=H-5$" instead of "down to $n=25$ with $D=H-5$".)* |
| **Major 4:** Critical realisability discussion of Conjecture 3.16 ($k^*(n) = U(n)$) | **Resolved** | `sections/theory.tex` (line 398) adds a candid, well-calibrated analysis of near-extremal tight-slack obstructions (using the unique slack-$7$ vector at $n=42$, $p=3$), distinguishing realisability of *at least one* vs. *every* vector in $(\Lambda_{n,U(n)-1} \cap \Pi(v)) \setminus \{0\}$ and noting the role of nonzero $\rho \in \Lambda_{n,U(n)-1} \cap \Pi(v)$. |
| **Minor 1–2:** Stale title & broken Markdown table in `anc/README.md` | **Resolved** | Line 1 now matches the manuscript title exactly; `kstar_upper_second/` is properly integrated into the Markdown table at line 13. |
| **Minor 3:** Symbol clash for $K$ in Proposition 3.15 & Appendix B | **Resolved** | Renamed to $K_0 \in \{7,5,3,9\}$ in `theory.tex` (lines 259, 262) and `appendix.tex` (lines 70–75, 100–106, 119), cleanly separated from vanishing order $K = k+1$. |
| **Minor 4:** Discrepancy on $j = 2D-2$ between Theorem 3.8(b) proof and `anc/kstar_chain.py` | **Resolved** | Explicitly explained in `theory.tex` (line 298), `appendix.tex` (line 25), and `anc/kstar_chain.py` (line 326). |
| **Minor 5:** Code hygiene (`kstar_chain.py`, `kstar_beyond40.py`, `kstar_check_certificates.py`) | **Resolved** | `subset_sum_counts` now asserts constant sign (`kstar_chain.py`, line 253); `kstar_beyond40.py` uses exact `// 12` with `assert (n**5*(n*n-1)) % 12 == 0` (lines 28–29, 79–80); `kstar_check_certificates.py` omits `, each violates (10)` when `c['vectors']` is empty (line 109). |
| **Minor 6:** Redundant majorisation proof in Theorem 3.8(d) | **Resolved** | `sections/theory.tex` (line 349) now cites Lemma 3.9 directly. |
| **Minor 7:** Hardcoded equation numbers in `anc/` | **Resolved** | `anc/README.md` (lines 10, 12, 16) pairs `(10)` and `(11)` with descriptive names (`Lemma 3.9`, `Lemma 3.13`); all equation/theorem numbers verified intact across the revised `.tex` files *(stale `Theorem 3.7(a)`/`Lemma 3.9` remains in `anc/kstar_verify.py` lines 19 & 162)*. |
| **Minor 8:** macOS vs. Linux hardware provenance in Appendix A | **Resolved** | `sections/appendix.tex` (line 4) clearly separates the Linux two-stage annealing searches for $41 \le n \le 46$ from the macOS/standard-Python exact verifications. |

### B. Relevant Cross-Referee Round 1 Items Audited

| Cross-Referee Item | Status | Verification Evidence |
| :--- | :--- | :--- |
| **Amoroso (1995) Footnote 1 tension & `erdelyi2016` citation** *(Ref. 1)* | **Resolved** *(minor citation formatting glitch)* | Footnote 1 removed; proof-regime caveat transparently integrated into `sections/theory.tex` (line 171); zero occurrences of `"as stated"` remain in `sections/`. Bombieri–Vaaler vs. cyclotomic vanishing and Mignotte's symmetrisation loss are clearly explained (lines 159, 171), and `erdelyi2016` is accurately described on line 174. *(Minor glitch: line 160 has `\cite[Thms.~2.1 and 2.8]{BEK1999,erdelyi2016}` on a multi-key citation; see Section 3.)* |
| **Appendix B line 95 integer-endpoint gap & $K_0 \equiv -n \pmod 8$ parity invariant** *(Refs. 1, 2)* | **Resolved** | `sections/appendix.tex` (lines 70–71) cleanly derives $K_0 n \equiv -1 \pmod 8 \iff K_0 \equiv -n \pmod 8$. Line 97 explicitly proves all four endpoints are integers congruent to $k_1 a_1 \pmod 3$; verified symbolically in Python for all odd $35 \le n < 200$ and $s \in \{1,2\}$. All Appendix B symbol collisions ($x, S, r, t, \sigma$) cleaned up; $p=0$ remark added on line 121. |
| **Permutohedron $\Pi(v)$ & inside-out polytope positioning** *(Ref. 2)* | **Resolved** | Rado's theorem and $\Pi(v)$ cleanly incorporated (`theory.tex`, lines 142, 348, 387, 398); non-negative Ehrhart vs. inside-out polytopes properly separated (`introduction.tex` line 5, `background.tex` line 137). |
| **Corollary 4.5 erroneous final sentence** *(Ref. 3)* | **Resolved** | Deleted from `sections/random.tex` (line 149); `bolthausen1984` now used meaningfully (`background.tex` line 132, `random.tex` line 152). |
| **Covolume-$1$ proof for $(U_1,\dots,U_4)$** *(Refs. 2, 3)* | **Unresolved / New Bug** | The $n \ge 4$ modulo-$\mathbb{Z}e_1$ argument in `sections/computations.tex` (line 93) is now valid (verified for $4 \le n \le 9$), **but** the newly added $n=3$ difference matrix has determinant **$-2$**, not $\pm 1$ (see Section 3, Issue 2). |
| **Remark 4.6 kurtosis vs. without-replacement attribution** *(Ref. 3)* | **Partially Resolved (New Typo)** | The statistical explanation in `sections/random.tex` (line 167) is now accurate, **but** the newly inserted displayed equation on line 165 has a factor-of-$2$ algebraic error (see Section 3, Issue 3). |
| **Local-limit conjecture $c_n \to 1$ & Edgeworth correction** *(Ref. 3)* | **Resolved** | `sections/discussion.tex` (line 13) now states $|L_n| = (1+o(1)) N!(2\pi)^{-2}\det(\Sigma_U)^{-1/2}$. The symbolic fourth-cumulant Edgeworth formulas in `sections/computations.tex` (lines 109–114) and `anc/gaussian_estimate.py` were independently verified in SymPy and match to exact rational equality. |
| **Unified two-track filtration $\mathcal{Z}_k(n), \mathcal{M}_k(n)$ & $n=4$ counts** *(Editor, Ref. 2)* | **Resolved** | Both tracks cleanly integrated across Sections 1–6; the $4 \times 4$ witness (`theory.tex`, line 327) and the `Z2`/`M2` counts (`computations.tex`, lines 49–50, 86) are independently verified (see Section 3). |

---

## Audit of Newly Added Material & Newly Introduced Issues

### A. Mandatory Fixes (Must Correct Before Publication)

#### 1. Flawed Unimodularity Check in `anc/kstar_upper_second/lattice.py` and Inaccurate Claim in `sections/theory.tex` (line 399) / `sections/appendix.tex` (line 25)
In `anc/kstar_upper_second/lattice.py` (lines 34–43), the revised `lll(B)` function reads:
```python
    R = M.lll()
    out = [[int(x) for x in row] for row in R.to_Matrix().tolist()]
    assert len(out) == len(B) and all(len(row) == len(B[0]) for row in out)
    # Exact Gram-determinant check: certifies unimodularity (index-1 lattice preservation)
    assert _prod_frac(gso(out)[1]) == _prod_frac(gso(B)[1]), "LLL failed unimodularity check"
    return out
```
Mathematically, equality of Gram determinants $\det(\mathrm{out}\cdot\mathrm{out}^{\mathsf T}) = \det(B B^{\mathsf T})$ does **not** certify unimodularity ($\mathrm{out} = T B$ with $T \in \mathrm{GL}_r(\mathbb{Z})$) or lattice preservation ($\operatorname{span}_{\mathbb{Z}}(\mathrm{out}) = \operatorname{span}_{\mathbb{Z}}(B)$):
- Without verifying containment $\mathrm{out} \subseteq \operatorname{span}_{\mathbb{Z}}(B)$ (and $\det(B B^{\mathsf T}) > 0$), *any* orthogonal transformation of $\mathbb{R}^n$—for instance, swapping columns $0$ and $1$ or cyclically shifting the coordinates of `basis(14, 11)`—preserves the Gram matrix and Gram determinant identically (`1081724803600`) while destroying $(t-1)^{12}$-divisibility (yielding nonzero first moments `[13, -1]` and `[14, 0]`) and exiting $\Lambda_{14,11}$ completely! (Contrast `anc/kstar_check_certificates.py`, which *properly* checks `all(in_lattice(b, k, n) for b in B)` **before** comparing Gram determinants.)
- **Clean, zero-trust fix:** SymPy's `DomainMatrix` provides `R, T = M.lll_transform()`. Extracting both `out` and the $r \times r$ integer matrix `T` into Python `int`s and verifying in pure Python exact arithmetic that:
  1. `T @ B == out` (certifying $\mathrm{out} \subseteq \operatorname{span}_{\mathbb{Z}}(B)$ with zero trust in SymPy), and
  2. `det_out = _prod_frac(gso(out)[1]); assert det_out > 0 and det_out == _prod_frac(gso(B)[1])` (since $\det(\mathrm{out}\cdot\mathrm{out}^{\mathsf T}) = (\det T)^2 \det(B B^{\mathsf T}) > 0 \implies \det T = \pm 1$),
  genuinely certifies $T \in \mathrm{GL}_r(\mathbb{Z})$ and $\operatorname{span}_{\mathbb{Z}}(\mathrm{out}) = \operatorname{span}_{\mathbb{Z}}(B)$ for any full-rank basis $B$.
- **Prose inaccuracy:** `sections/theory.tex` (line 399) asserts *"(two enumeration pipelines with exact Gram-determinant checks agree for every $n \le 100$)"*. This is inaccurate in two respects: (i) the first pipeline, `anc/kstar_verify.py` (lines 68–73), contains **no** unimodularity or Gram-determinant check at all; and (ii) `anc/kstar_upper_second/upper_bounds_14_100.json` is dated prior to the `lattice.py` revision and was not re-run. For completeness, I independently ran `DomainMatrix.lll_transform()` on `basis(n, U(n))` for all $14 \le n \le 100$ and verified exact `T * M == R` and $|\det(T)| = 1$ across the entire range in 22.8 seconds—confirming that SymPy's LLL did not misbehave on any $n \le 100$. The author should apply the airtight `lll_transform` + pure-Python `T @ B == out` + positive Gram-determinant check to **both** `anc/kstar_upper_second/lattice.py` and `anc/kstar_verify.py` (and re-verify the basis reductions for $14 \le n \le 100$, or else phrase `theory.tex` line 399 and `appendix.tex` line 25 accurately).

#### 2. Determinant $-2$ Error in the $n=3$ Covolume-$1$ Proof (`sections/computations.tex`, line 93)
In repairing the Round 1 covolume-$1$ gap, `sections/computations.tex` (line 93) states:
> *"for $n=3$ (where no two off-diagonal cells are adjacent), the four differences $w(0,1)-w(0,0)=(1,0,-1,0)$, $w(1,0)-w(0,0)=(0,1,-1,0)$, $w(0,2)-w(0,1)=(1,0,0,1)$, and $w(2,1)-w(1,0)=(1,1,0,0)$ have determinant $\pm 1$ and likewise span $\mathbb{Z}^4$."*

Direct calculation shows this $4 \times 4$ matrix has determinant **$-2$**, not $\pm 1$:
$$\det \begin{pmatrix} 1 & 0 & -1 & 0 \\ 0 & 1 & -1 & 0 \\ 1 & 0 & 0 & 1 \\ 1 & 1 & 0 & 0 \end{pmatrix} = -\det\begin{pmatrix} 1 & 0 & -1 \\ 0 & 1 & -1 \\ 1 & 1 & 0 \end{pmatrix} = -(1 + 1) = -2.$$
Thus these four differences generate only an index-$2$ sublattice of $\mathbb{Z}^4$. (The $n \ge 4$ differences in the same sentence—$w(0,2)-w(0,1)=e_1$, $w(2,0)-w(1,0)=e_2$, $w(0,0)-w(0,1)=(-1,0,1,0)$, $w(0,n-1)-w(0,n-2)=(1,0,0,1)$—were verified to have determinant $\pm 1$ for all $n \ge 4$.)
- **Fix:** Replace the fourth vector $w(2,1)-w(1,0)=(1,1,0,0)$ with $w(1,1)-w(0,0)=(1,1,0,1)$ (which gives determinant $-1$ and genuinely spans $\mathbb{Z}^4$).

#### 3. Factor-of-$2$ Algebraic Error in Remark 4.6 (`sections/random.tex`, line 165)
In `sections/random.tex` (line 165), the newly added displayed equation reads:
$$\frac{\operatorname{Var}(z^{\mathsf T}Az)}{V_{\chi^2}}=1-\frac{4N+6}{5N(N+1)}-\frac{2(2N+3)}{5N(N+1)}\,\frac{(\operatorname{tr} A)^2}{\operatorname{tr}(A^2)}-\frac35\,\frac{\sum_aA_{aa}^2}{\operatorname{tr}(A^2)}.$$
Dividing \eqref{eq:var_identity} by $V_{\chi^2} = \frac{N^2(N+1)^2}{72}\operatorname{tr}(A^2)$ gives, for the $(\operatorname{tr} A)^2$ term,
$$-\frac{N(N+1)(2N+3)/360}{N^2(N+1)^2/72}\,\frac{(\operatorname{tr} A)^2}{\operatorname{tr}(A^2)} = -\frac{2N+3}{5N(N+1)}\,\frac{(\operatorname{tr} A)^2}{\operatorname{tr}(A^2)},$$
because $72/360 = 1/5$ (and $2N+3 \sim 2N$ already supplies the leading factor of $2$ in $-2/(5N)$). The extra factor of $2$ in the numerator is spurious and contradicts the asymptotic values quoted two lines below on line 167 ($-\frac{4}{5n}$ for $\Efull$ where $(\operatorname{tr} A)^2/\operatorname{tr}(A^2) \sim 2n$, and $-\frac{4}{5n^2}$ for $\Efour$ where $(\operatorname{tr} A)^2/\operatorname{tr}(A^2) \sim 2$).
- **Fix:** Remove the spurious leading `2` in the numerator of the third term on line 165 so it reads `-\frac{2N+3}{5N(N+1)}`.

---

### B. Verified Newly Added Material (Confirmed Accurate)

1. **`anc/lowmode_enum.c` and `anc/lowmode_recount.py` (`Z2` and `M2` modes):**
   - **Algebraic targets & bit-width / overflow audit:** In `lowmode_enum.c`, $T_{2\mathrm{sq}} = M(n) \sum_{j=0}^{n-1} j^2 = M(n) \frac{(n-1)n(2n-1)}{6}$ has exact integer division ($6 \mid (n-1)n(2n-1)$) and equals $476$ at $n=4$ ($75$ at $n=3$). Together with $T_1 = T_2 = 204$ ($45$ at $n=3$) and constant sum $\sum \gamma_j = \sum \rho_i = 0$, this is exactly equivalent to degree-$2$ axial moment vanishing. Bit widths at $n=4$ are `31` bits (`Z2`) and `43` bits (`M2`), well within `uint64_t` (`<= 64`); side-B filtering `need < 0 || need > maxA_[m]` is exact because all weights and entries are non-negative. In `lowmode_recount.py`, every top-half statistic column lies in $[0, 410] \subset [0, 999]$ (with `j*j` max $9(16+15)+4(14+13)+1(12+11) = 410$), so `ok = ((diff >= 0) & (diff < 1000)).all(axis=1)` never drops valid matches, base-$1000$ packing is injective, and the maximum packed key for `M2` is $\le 3.2 \times 10^{16} \ll 2^{63} - 1$ (no `int64` overflow).
   - **Direct independent execution and cross-verification:** Compiling `anc/lowmode_enum.c` (`cc -O3 -Wall -Wextra`) and executing both programs directly yields:
     - $n=3$: `lowmode_enum` gives `Z2 = 72` (semi-magic) and `M2 = 8` (magic).
     - $n=4$: `lowmode_enum` gives `Z2 = 11,088,656` (2.98 s) and `M2 = 92,832` (3.53 s).
     - $n=4$: `lowmode_recount.py` independently gives `Z2 = [8650208, 0, 0, 0, 2438448]` (total `11,088,656`, 77 s) and `M2 = [65768, 0, 0, 0, 27064]` (total `92,832`, 90 s).
     Every number matches Proposition 5.3 and `sections/computations.tex` (lines 49–50, 86) exactly.
2. **New $4 \times 4$ magic-threshold witness (`sections/theory.tex`, line 327):** Verified directly in Python: permutation of $\{1,\dots,16\}$, $\rho = (0,0,0,0)$, $\gamma = (1,-3,3,-1)$, $\delta_{\mathrm m} = \delta_{\mathrm a} = 0$, proving $k_{\mathrm{mag}}^*(4) = 3 = k^*(4)$ by hand.
3. **Symbolic Edgeworth formulas (`sections/computations.tex`, lines 109–114; `anc/gaussian_estimate.py`):** Verified in SymPy that both closed-form rational expressions for $c_n^{\mathrm{Edg}}$ match `symbolic_edgeworth_L()` identically, evaluate to $0.7708$ ($n=5$), $0.8409$ ($n=6$), and $0.9312$ ($n=10$), and agree with `anc/gaussian_estimates.json`.
4. **Execution of `anc/kstar_check_certificates.py`, `anc/kstar_beyond40.py`, and `anc/kstar_chain.py`:** All three pass cleanly in exact arithmetic and reproduce Table 2, the $41 \le n \le 46$ witnesses and candidate counts (`45, 1, 18, 191, 4, 50`, slack $7$ at $p=3$ for $n=42$), and all reported interleaved-dipole lower bounds through $n = 400$.
5. **`submission/anc/` synchronization:** `diff -rq anc/ submission/anc/` confirms that all updated scripts, JSON files, and `README.md` are byte-for-byte identical between `anc/` and `submission/anc/` (differing only in the omitted `kstar_verify.log`). Remember to re-sync `submission/main.tex`, `submission/anc/`, and the `.zip`/`.tar.gz` bundles after applying the fixes above!

---

### C. Minor Polish & Code-Hygiene Suggestions (Non-Blocking)

1. **Tighten remaining schema assertions in `anc/kstar_check_certificates.py`:** None of the following allow a false mathematical theorem to pass (since the mathematical invariants are still checked on the integer vectors/squares), but closing them makes the verifier completely airtight under arbitrary malformed JSON:
   - Lines 83, 115, 120: replace `set(map(int, d.keys())) == set(range(...))` with `set(d.keys()) == {str(n) for n in range(...)}` so duplicate string-alias keys such as `"014"` alongside `"14"` (or `"05"` alongside `"5"`) are rejected.
   - Line 86: add `1 <= c['k'] <= n - 2` (currently `k = n - 1` crashes with `ValueError` in `min([])` rather than failing a clean assertion).
   - Line 100: add `len(c['vectors']) == len(found)` so duplicate entries in `c['vectors']` are rejected.
   - Lines 123–126: replace `int(rec['n']) == n and int(rec['kstar']) == certified_k[n]` with `type(rec['n']) is int and rec['n'] == n and type(rec['kstar']) is int and rec['kstar'] == certified_k[n]`, and assert `is_int_vec(expected_g, n)` so floats like `12.9` or `[1.0, ...]` are rejected.
2. **Multi-key citation glitch (`sections/theory.tex`, line 160):** `\cite[Thms.~2.1 and 2.8]{BEK1999,erdelyi2016}` attaches `[Thms. 2.1 and 2.8]` to both keys simultaneously (misattributing Theorem 2.8 to `erdelyi2016`, whereas line 174 cites `\cite[Thms.~2.1 and 2.2]{erdelyi2016}`). Split into separate `\cite[...]{BEK1999}` and `\cite[...]{erdelyi2016}` citations.
3. **Reproducibility archive completeness (`anc/`):**
   - Append the new `Z2` and `M2` runs to `anc/enum_n3.jsonl` and `anc/enum_n4.jsonl` (which still hold only the pre-revision modes from Dec 21) and add `./lowmode_enum 4 Z2 - 16 ; ./lowmode_enum 4 M2 - 16` (and the `Z2`/`M2` optional recount commands) to `anc/run_all.sh`.
   - Fix minor stale docstrings/warnings: `Theorem 3.7(a)` / `Lemma 3.9` $\to$ `Theorem 3.8(a)` / `Lemma 3.10` in `anc/kstar_verify.py` (lines 19, 162); `"Modes L and XY:"` $\to$ `"Modes L, XY, Z2, and M2:"` in `anc/lowmode_recount.py` (line 11); remove unused `cmp_u64` in `anc/lowmode_enum.c` (lines 89–92) to compile cleanly with `-Wall -Wextra`.
4. **Tiny wording alignment (`sections/theory.tex`, line 317):** Change `"down to $n=25$ with $D=H-5$ and $n=33$ with $D=H-3$"` to `"for $25\le n\le31$ with $D=H-5$ and $n=33$ with $D=H-3$"` to match Figure 2, Appendix A, Appendix B, and `anc/README.md`.

---

## Final Round 2 Recommendation & Remaining Conditions

**Recommendation: Accept with Minor Corrections.**

This is now a polished, deeply original, and computationally rigorous paper that will make a strong contribution to the literature on magic squares, Prouhet–Tarry–Escott systems, and restricted-coefficient polynomials vanishing at $t=1$. Acceptance should be granted immediately once the author applies and the Handling Editor confirms the following three mandatory fixes (and re-syncs `submission/`):

1. **Harden LLL unimodularity certification and align text (`anc/kstar_upper_second/lattice.py`, `anc/kstar_verify.py`, `sections/theory.tex` line 399, `sections/appendix.tex` line 25):** Use `M.lll_transform()` and verify in pure Python exact arithmetic that `T` is integer, `T @ B == out`, and `det_out == det_B > 0` in both pipelines (or accurately limit the prose claim in `theory.tex` line 399 to what was actually executed).
2. **Fix the $n=3$ covolume-$1$ basis (`sections/computations.tex`, line 93):** Replace $w(2,1)-w(1,0)=(1,1,0,0)$ (which gives determinant $-2$) with $w(1,1)-w(0,0)=(1,1,0,1)$ (determinant $-1$).
3. **Fix the Remark 4.6 displayed equation (`sections/random.tex`, line 165):** Correct `-\frac{2(2N+3)}{5N(N+1)}` to `-\frac{2N+3}{5N(N+1)}`.

*(Optional but encouraged in the same pass: apply the minor schema assertions in `anc/kstar_check_certificates.py`, split the citation on `sections/theory.tex` line 160, and update `anc/enum_n3.jsonl`, `anc/enum_n4.jsonl`, and `anc/run_all.sh` with the new `Z2`/`M2` runs.)*
