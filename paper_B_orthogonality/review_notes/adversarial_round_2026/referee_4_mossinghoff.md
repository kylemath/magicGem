# Simulated Adversarial Peer Review Report

- **Simulated Referee Persona:** Research tradition of **Michael J. Mossinghoff** *(simulated peer review in this scholar's methodology, domain priorities, and experimental-mathematics standards; not a real letter from the living scholar)*
- **Domain Focus:** Computational number theory, experimental mathematics, integer polynomials with restricted coefficients vanishing at $t=1$, and computer-assisted proofs / exact arithmetic certificates
- **Manuscript Title:** *Polynomial Moments of Magic Squares and the Permutation Threshold*
- **Overall Recommendation:** **Minor Revision**

---

## Executive Summary

This manuscript investigates the nested filtration $S_{n^2} \supseteq \mathcal{Z}_1(n) \supseteq \cdots \supseteq \mathcal{Z}_{n-1}(n)$ defined by imposing vanishing axial polynomial moments on permutation arrangements of $\{1,\dots,n^2\}$, focusing in Section 3 on the *permutation threshold* $k^*(n)$—the least degree at which the filtration collapses to the semi-magic squares. From the perspective of computational number theory and polynomials with restricted coefficients vanishing at $t=1$, the paper makes a genuinely attractive contribution. Connecting the column-deviation generating polynomial $P_\gamma(t) = \sum_{j=0}^{n-1} \gamma_j t^j$ to the lattice $\Lambda_{n,k} = (t-1)^{k+1}\mathbb{Z}[t]_{<n-k-1}$ places the problem squarely in the classical Prouhet--Tarry--Escott / Mignotte--Amoroso--Borwein--Erdélyi--Kós framework, where a notorious $\sqrt{\log n}$ gap separates known lower and upper bounds. The manuscript's central theoretical achievement—proving $k^*(n) \ge (\sqrt{12}-o(1))\sqrt{n}$ for *every* $n$ via interleaved horizontal dipole swaps on complementary-row semi-magic squares (Theorem 3.8(b), Proposition 3.15)—is clean, clever, and shows that permutation realisability costs nothing at the Dirichlet box-principle order.

I also commend the author for taking computer-assisted proof hygiene seriously. Unlike many experimental papers that rely on unverified floating-point heuristics, the upper bounds for $14 \le n \le 40$ (Theorem 3.8(d)) are backed by a JSON certificate (`anc/kstar_certificates.json`) and a concise, 52-line standard-library Python verifier (`anc/kstar_check_certificates.py`) that operates in exact rational arithmetic (`fractions.Fraction`) with no square roots. I executed `kstar_check_certificates.py`, `kstar_chain.py`, and `kstar_beyond40.py` directly: all three run cleanly and pass every assertion, reproducing the exact counts and bounds reported in Table 2, Section 3.4, and Section 3.5.

That said, an adversarial audit of the verification scripts, the uncertified range $41 \le n \le 100$, and the ancillary documentation reveals several concrete vulnerabilities and inconsistencies that must be addressed before publication. Specifically: (1) the certificate verifier `anc/kstar_check_certificates.py` has defensive-assertion loopholes that would accept malformed or duplicate-index certificates if fed untrusted input, and it verifies only the upper bounds of Theorem 3.8(d) rather than the full theorem; (2) the claim of "two independent implementations" for the uncertified range $41 \le n \le 100$ is weakened because `anc/kstar_upper_second/lattice.py` shares SymPy's `DomainMatrix.lll()` with `kstar_verify.py` without verifying unimodularity of the reduced basis, and the text occasionally states uncertified $U(n)$ values as if they were proved bounds on $k^*(n)$; (3) there is a recurring threshold discrepancy between Proposition 3.15 (proved for odd $n \ge 35$ with $D = H-3$) and `anc/kstar_chain.py` / Figure 2 / `anc/README.md` (which extend down to odd $n \ge 25$ using $D = H-5$ for $25 \le n \le 31$); and (4) `anc/README.md` contains a stale manuscript title and a broken Markdown table, while Conjecture 3.16 warrants a more critical discussion given the razor-thin slack at $n=42$.

---

## Major Critiques

### 1. Defensive-assertion gaps and incomplete coverage in `anc/kstar_check_certificates.py` (Theorem 3.8(d), Appendix A)

The core mathematical design of `anc/kstar_check_certificates.py` is sound: `gso(B)` computes exact Gram--Schmidt orthogonalisations in `fractions.Fraction`, and `ball(B, R2)` (lines 18–29) performs an exact Fincke--Pohst enumeration by walking outward from $\lfloor c_i \rfloor$ and $\lfloor c_i \rfloor + 1$ using `c.numerator // c.denominator` with exact squared-norm comparisons `(t - c) ** 2 * nrm[i] <= rem` and zero floating-point operations. (Even at the top recursion level `i = d - 1` where `c` is integer `0`, Python's `int.numerator` and `int.denominator` behave identically to `Fraction(0)`.) I independently verified that the archived `kstar_certificates.json` contains clean integer entries of length $n$ and valid distinct indices in $\{0,\dots,n-1\}$.

However, a standalone proof-checking script for a computer-assisted theorem must be airtight against *any* untrusted certificate file, not merely the currently archived one. Three specific loopholes exist in `anc/kstar_check_certificates.py`:

1. **Duplicate-index and negative-index loophole in testing (10) (lines 46–49):**
   ```python
   g, p, J = v['gamma'], v['p'], v['J']
   s = sum(g[j] for j in J) * (1 if v['sign'] == '+' else -1)
   assert in_lattice(g, k) and any(g) and sum(x * x for x in g) <= R2 and len(set(J)) == p
   assert 2 * s > p * n * (N - p * n), 'listed vector satisfies (10)'
   ```
   Checking only `len(set(J)) == p` fails to reject duplicate entries in `J` (e.g., `J = [0, 0, 1]` with `p = 2` satisfies `len(set(J)) == 2`, yet `sum(g[j] for j in J)` double-counts `g[0]`). Likewise, Python allows negative list indices (`J = [0, -n]`), which would treat the same column as two distinct elements of `set(J)`. The verifier must assert `isinstance(p, int) and 1 <= p < n`, `len(J) == len(set(J)) == p`, and `all(type(j) is int and 0 <= j < n for j in J)`.
2. **Missing integrality and dimension checks on `B` and `g` (lines 12, 34, 39, 48):**
   Neither `in_lattice(g, k)` (line 34) nor line 39 checks that the entries of `B` or `g` are Python `int`s (and not `float`s or `bool`s) or that every row of `B` has length exactly `n`. If a JSON entry were a float (e.g., `0.5`), `F(x)` in `gso(B)` would silently convert it to `Fraction(1, 2)` and `in_lattice` would evaluate the moment check in floating-point arithmetic; if a basis vector had length `< n`, `zip(b, u)` in `gso(B)` would silently truncate it. The verifier must assert `all(len(b) == n and all(type(x) is int for x in b) for b in B)` and similarly for every `g`.
3. **Scope of the certificate check (Theorem 3.8(d) requires both upper and lower bounds):**
   Appendix A (lines 8–22) explains that `kstar_check_certificates.py` checks the upper bounds for $14 \le n \le 40$, while `kstar_verify.py` checks the lower-bound witnesses. Yet `kstar_verify.py` is a multi-hour script mixing witness verification with full lattice enumeration up to $n=100$ (`anc/README.md`, line 9). For a self-contained computer-assisted proof of Theorem 3.8(d), either `kstar_check_certificates.py` should also verify the archived witnesses in `kstar_witnesses.json` (and `data_witnesses_variances.json`), or Appendix A should point to a dedicated, sub-second, standard-library witness checker (such as `kstar_crosscheck/wit.py`, if it meets that standard) and verify explicitly that the set of keys covers every $n \in \{14,\dots,40\}$ with matching $k^*(n)$ values.

### 2. Independence, unimodularity, and epistemic hedging for $41 \le n \le 100$ (Section 3.2, Section 3.5, `kstar_beyond40.py`)

For $41 \le n \le 100$, the paper states that $U(n)$ was computed by "two independent implementations" (`kstar_verify.py` and `kstar_upper_second/`) that agree for every $n \le 100$, and labels them "not certified" because the Fincke--Pohst search tree visits up to millions of nodes (Section 3.5, line 398; Figure 2 caption, line 378). Two concerns arise here:

1. **Shared LLL engine without a unimodularity check:**
   Inspecting `anc/kstar_upper_second/lattice.py` (imported by `anc/kstar_beyond40.py`), `enumerate_short` (lines 52–104) is indeed exact: it uses `Fraction` for Gram--Schmidt, exact `floor`/`ceil` on `Fraction`s with a conservative `isqrt(int(rad2) + 1) + 1` margin, and exact filtering `d * d * nn[i] <= rem`. However, `lll(B)` (lines 27–32) calls SymPy's `DomainMatrix.lll()`—the *same* LLL routine used by `kstar_verify.py` (`anc/README.md`, line 9)—and never asserts that the returned basis `B` lies in $\Lambda_{n,k}$ and has the same Gram determinant as the standard basis. (By contrast, `kstar_enum_independent.py` implements its own LLL, but only runs through $n=40$.) If SymPy's `DomainMatrix.lll()` ever returned a sublattice of index $> 1$ on a large input, both implementations could miss short vectors in lockstep. Adding an exact Gram-determinant check (`prod(nn) == prod(gso(std)[1])`) inside `kstar_upper_second/lattice.py` is trivial and would immediately close this gap.
2. **Inconsistent hedging of uncertified bounds in the prose:**
   While Figure 2's caption (line 378) and the Introduction (line 43) are admirably transparent about the uncertified status of $U(n)$ for $n > 40$, two places in Section 3 slip into presenting uncertified values as unconditional bounds on $k^*(n)$:
   - Section 3.2, line 121: *"at $n=40$ and $n=100$ it gives $32$ and $58$, against the exact value $26$ and the computed upper bound $45$"* (should say *"uncertified computed upper bound $U(100)=45$"*).
   - Section 3.5, line 398: *"for instance $k^*(50)\le 30$, $k^*(80)\le 39$ and $k^*(100)\le 45$."* Writing $k^*(50)\le 30$ in the same notation as proved theorems blurs the line between Theorem 3.8(d) and uncertified computation; write *"giving uncertified bounds $U(50)=30$, $U(80)=39$, and $U(100)=45$"*.
   - Conversely, for $41 \le n \le 46$, the *lower bounds* $k^*(n) \ge 26,27,27,27,28,28$ verified by `anc/kstar_beyond40.py` ARE unconditionally proved in exact arithmetic (as Section 3.5, line 396 rightly states). That sharp asymmetry—proved lower bounds vs. uncertified upper bounds for $41 \le n \le 46$—is handled well in line 396 and should be mirrored consistently throughout.

### 3. Threshold misalignment between Proposition 3.15 ($n \ge 35$ odd) and `anc/kstar_chain.py` / Figure 2 / `anc/README.md` ($n \ge 25$ odd)

Proposition 3.15 (Section 3.4, lines 251–267) is stated and proved (Appendix B, lines 68–123) for odd $n \ge 35$ with $D = H - 3$, where $n \ge 35$ ($b \ge 17$) is genuinely needed in Step 1 (Appendix B, line 94: $3b^2 - 48b - 47 > 0$ fails at $b = 16$, i.e. $n = 33$), and $t \ge 4$ is needed in Step 2 (line 109: $14t - 44 \ge 12$ fails at $t = 3$, i.e. $n = 31$).

In `anc/kstar_chain.py`, however, the odd construction is extended down to $n = 25$ by switching to $D = H - 5$ for $n \in \{25, 27, 29, 31\}$ (line 176) and relying on exact per-$n$ verification for $n = 33$ (with $D = H - 3$). While Section 3.4 (line 317) accurately explains this in a parenthetical note, three other places misstate the scope of Proposition 3.15:

1. **`anc/README.md` (line 15):** Explicitly states *"Proposition 3.15 (interleaved dipoles across all residue classes: 4 | n for n >= 8, n = 2 (mod 4) for n >= 18, odd n >= 25...)"*. This directly contradicts the statement of Proposition 3.15 (`odd n >= 35`).
2. **Figure 2 caption (Section 3.5, line 378):** Describes the crosses as *"the lower bounds given by (11) for the interleaved-dipole squares of Proposition 3.15 across all residue classes with exact $|F_j|$ (crosses; shown for $n\in\{8,12,16,18,20,22,24\}$ and every $n\ge 25$)"* without noting that the odd values $25 \le n \le 33$ use the computationally verified extension ($D = H-5$ for $25 \le n \le 31$) rather than Proposition 3.15 as stated.
3. **Appendix A (line 25):** Similarly states that `anc/kstar_chain.py` *"constructs the interleaved-dipole squares of Proposition 3.15 across all residue classes (... every $25 \le n \le 102$...)"* without noting the $D = H - 5$ modification for $25 \le n \le 31$.

This is easy to fix cleanly: either note the $25 \le n \le 33$ computational extension consistently in the Figure 2 caption, Appendix A, and `anc/README.md`, or include a one-sentence remark in Proposition 3.15/Appendix B documenting the verified $D = H - 5$ adjustment for $n \in \{25, 27, 29, 31\}$ and $D = H - 3$ for $n = 33$.

### 4. Critical assessment of Conjecture 3.16 ($k^*(n) = U(n)$)

Conjecture 3.16 (Section 3.5, lines 389–392) asserts that $k^*(n) = U(n)$ for every $n \ge 3$, i.e., whenever $\Lambda_{n,k}$ contains *any* nonzero vector satisfying the column-majorisation inequalities (10), at least one such vector is realisable by a permutation of $\{1,\dots,n^2\}$ with vanishing row deviations (or row deviations in $\Lambda_{n,k}$).

In experimental mathematics, a conjecture backed by $3 \le n \le 40$ (and conditional evidence for $41 \le n \le 46$) is certainly worth stating, *provided* the authors candidly discuss potential failure modes. Here, the author's own data at $n = 42$ (Section 3.5, line 397; verified by `kstar_beyond40.py`) provide a striking warning sign: in $\Lambda_{42, 26}$, the Euclidean ball contains **only one** feasible vector up to sign, and its minimum slack in (10) is merely **7** (at $p = 3$), requiring a heavy two-stage simulated annealing (`3e9` steps plus 8 restarts) to realise.

The manuscript does not discuss:
- Whether every individual vector satisfying (10) is expected to be realisable with $\rho = 0$, or only that *at least one* vector in $\Lambda_{n, U(n)-1}$ is realisable. (When only one vector exists and its slack approaches $0$, a subtle parity or Gale--Ryser-type simultaneous row/column obstruction could easily block realisability with $\rho = 0$.)
- Whether allowing $\rho \ne 0$ in $\Lambda_{n, U(n)-1}$ (as permitted by Definition 3.6 and used at $n = 3$, but not in the searches for $4 \le n \le 46$) could rescue realisability if $\rho = 0$ ever fails.

Adding a short paragraph after Conjecture 3.16 discussing these structural questions—and explicitly framing Conjecture 3.16 as an open test of whether column-majorisation alone captures the permutation threshold—would elevate the scholarly depth of Section 3.5.

---

## Minor Comments & Technical Corrections

1. **Stale manuscript title in `anc/README.md` (line 1):** The header reads `# Ancillary files for "Moments of Magic Squares: Line-Sum Conditions, a Permutation Threshold, and Random Energies"`, whereas `main.tex` (line 127) titles the paper *Polynomial Moments of Magic Squares and the Permutation Threshold*. Update the README title to match.
2. **Broken Markdown table in `anc/README.md` (line 42):** Line 42 (`| kstar_upper_second/ | ... |`) is separated from the main file table (which ends at line 34) by three prose paragraphs (lines 36–40), so it will not render as a table row. Move line 42 into the table right after `kstar_enum_independent.py` or `kstar_crosscheck/`.
3. **Symbol collision for $K$ in Proposition 3.15 (Section 3.4, line 259):** Throughout Section 3, $K$ denotes the order of vanishing at $t=1$ (Definition 3.6, Lemma 3.10, Lemma 3.13, and the proof of Theorem 3.8(b) on line 291). Using $K \in \{7,5,3,9\}$ for the bottom-block height in Proposition 3.15 (line 259) and Appendix B (line 70) creates an avoidable clash right before $K = k+1$ on line 291. Rename the bottom-block height (e.g., $K_0$ or $r_0$, matching `K_bot` in `anc/kstar_chain.py` line 331).
4. **Minor discrepancy between proof of Theorem 3.8(b) and `anc/kstar_chain.py` on $j = 2D-2$:** In the proof of Theorem 3.8(b) (Section 3.4, line 298), the bound $|F_j| > qm^2/96$ is applied only for $1 \le q \le D-2$ and $|F_{2D-2}| \ge 1$ is used for $j = 2D-2$, whereas `anc/kstar_chain.py` (lines 338, 355) applies $qm^2/96$ to $j = 2D-2$ ($q = D-1$) as well. Because $D - 1 < 2m$ in all three cases of Proposition 3.15, the script's inclusion of $j = 2D-2$ is mathematically valid by Lemma 3.14; mentioning this minor point in Appendix A or `kstar_chain.py` will prevent confusion for readers comparing the proof and the code.
5. **Minor code hygiene in `anc/kstar_chain.py` and `anc/kstar_beyond40.py`:**
   - In `anc/kstar_chain.py`, `subset_sum_counts` (line 254) uses `abs(S[r][j+1] - S[r][j])`, which computes the true subset-sum cardinality only because the differences have constant sign; `lower_bound_chain(n)` (lines 308–320) calls `subset_sum_counts` without asserting constant sign (unlike `__main__`, which calls `check_counting`). Adding a one-line constant-sign assertion inside `subset_sum_counts` makes the function self-guarding.
   - In `anc/kstar_beyond40.py` (lines 28, 78), `R2 = -(-n ** 5 * (n * n - 1) // 12)` computes a ceiling even though $12 \mid n^5(n^2-1)$ for all integers $n$; writing `n ** 5 * (n * n - 1) // 12` (with an exact divisibility check or `assert`) is clearer.
   - In `anc/kstar_check_certificates.py` (line 50), the status message prints `, each violates (10)` even when `0 vectors in the ball` are found; minor cosmetic polish would make the log cleaner.
6. **Redundant majorisation proof in Theorem 3.8(d) (Section 3.5, line 349):** The three sentences showing that $\gamma$ is majorised by $v$ and hence $\|\gamma\|_2^2 \le n^5(n^2-1)/12$ repeat the proof of Lemma 3.9 (line 141) almost verbatim. Cite Lemma 3.9 directly to tighten the exposition.
7. **Hardcoded equation numbers in `anc/README.md` and `anc/kstar_check_certificates.py`:** References such as `(10)` and `(11)` are fragile under manuscript revision. Consider referencing them by descriptive name (e.g., `majorisation bound of Lemma 3.9` / `eq:col_feasible`) alongside the current equation number.
8. **Hardware provenance note in Appendix A (line 25):** Appendix A begins with *"All computations were run on an Apple M4 Max under macOS"* (line 4), then notes on line 25 that the $41 \le n \le 46$ tests *"were run under Linux."* Clarify briefly that the long simulated-annealing searches for $41 \le n \le 46$ were run on a Linux machine while all exact verifications run in seconds on macOS (or any standard Python environment).
9. **AI-usage disclosure and independent-implementation standards (`sections/ai_statement.tex`):** The disclosure in `sections/ai_statement.tex` is clear, candid, and appropriate. In an experimental-combinatorics journal, when LLMs assist with software implementation, independent verification via a tiny, human-auditable, standard-library certificate checker is the gold standard. Hardening `anc/kstar_check_certificates.py` (Major Critique 1) and adding the Gram-determinant check to `anc/kstar_upper_second/lattice.py` (Major Critique 2) will make the paper's verification pipeline exemplary under these standards.
10. **Commendation on Amoroso (1995) footnote (Section 3.3, line 169):** The footnote carefully noting that Amoroso's Theorem 2 operates in the regime $\sqrt{D\log D}/K \to 0$ rather than $K \asymp \sqrt{D}$—and therefore relying on the unconditional Dirichlet box-principle constant $\sqrt{12}$ instead—reflects admirable scholarly care.

---

## Assessment of Novelty, Rigor, Cohesion, and Journal Fit

- **Novelty:** High. The permutation threshold $k^*(n)$ is a natural, previously unstudied invariant linking magic-square combinatorics to the Prouhet--Tarry--Escott problem and height bounds for integer polynomials vanishing at $t=1$. Achieving the unrestricted box-principle constant $\sqrt{12}$ for *all* $n$ via interleaved-dipole semi-magic squares is a genuinely original and nontrivial construction.
- **Rigor:** Very strong overall. The analytical proofs in Sections 3.3–3.4 and Appendix B are completely rigorous and cleanly verified. The exact rational certificate for Theorem 3.8(d) is well conceived and reproduces all claimed values upon direct execution; the gaps identified above are defensive-verification and presentation issues rather than mathematical errors.
- **Cohesion:** Good. Within Section 3 and Appendix A–B, the interplay between analytical bounds, exact certificates ($n \le 40$), and experimental probes ($41 \le n \le 100$) is well structured and clearly motivated. Tightening the hedging of $U(n)$ for $n > 40$ and harmonising the $n \ge 35$ vs. $n \ge 25$ wording will make the presentation completely seamless.
- **Journal Fit:** Excellent fit for a top combinatorics or experimental-mathematics journal (such as *Electronic Journal of Combinatorics*, *European Journal of Combinatorics*, *Advances in Applied Mathematics*, or *Experimental Mathematics*), given the combination of exact structural theorems, constructive combinatorics, and verifiable computer-assisted certificates.

---

## Final Recommendation & Required Changes

**Recommendation: Minor Revision.**

Before acceptance, the author should implement the following targeted revisions:

1. **Harden `anc/kstar_check_certificates.py`:** Add explicit `int`-type and length-$n$ assertions on all basis vectors and candidate vectors, and enforce `len(J) == len(set(J)) == p` with `0 <= j < n` and `type(j) is int` for every index in `J`. Ensure that the lower-bound witnesses for Theorem 3.8(d) ($14 \le n \le 40$) are also verified by a fast, standalone, standard-library check documented in Appendix A.
2. **Strengthen and hedge the $41 \le n \le 100$ computation:** Add an exact Gram-determinant (unimodularity) check to `anc/kstar_upper_second/lattice.py` after `DomainMatrix.lll()`, and uniformly qualify $U(n)$ for $n > 40$ as uncertified computed upper bounds in Section 3.2 (line 121) and Section 3.5 (line 398).
3. **Reconcile the odd-$n$ threshold of Proposition 3.15:** Align `anc/README.md` (line 15), the Figure 2 caption (line 378), and Appendix A (line 25) with Proposition 3.15's $n \ge 35$ ($D = H-3$) statement, explicitly noting the computationally verified extension to $25 \le n \le 33$ ($D = H-5$ for $25 \le n \le 31$).
4. **Expand the discussion of Conjecture 3.16 and polish documentation:** Add a brief critical discussion of potential obstructions to Conjecture 3.16 (e.g., the slack-7 unique vector at $n=42$ and the role of $\rho = 0$ vs. $\rho \ne 0$), fix the stale title and broken Markdown table in `anc/README.md`, and resolve the minor symbol clash for $K$ in Proposition 3.15.
