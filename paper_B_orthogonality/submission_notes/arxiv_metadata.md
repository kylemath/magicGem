# arXiv metadata, Paper B

**Title:** Polynomial Moments of Magic Squares and the Permutation Threshold

**Author:** Kyle Elliott Mathewson (Faculty of Science, University of Alberta)

**Primary category:** math.CO (Combinatorics)  **Cross-lists:** math.NT (Number Theory)

**MSC 2020:** 05B20 (primary); 05A05, 11C08

**Comments:** 18 pages, 1 figure, 1 table. Ancillary files (exact rational lattice certificates, standalone verification script `kstar_check_certificates.py`, interleaved-dipole verifier `kstar_chain.py`, witness arrangements, lattice enumerators, and figure script) in `anc/`. Companion paper: "Magic Gems: Convex Hulls of Lifted Magic Squares" (arXiv:2512.09170). Prepared with AI tools (Anthropic's Claude and Google's Gemini); see the statement at the end of the paper. Computer-assisted bounds come with a certificate checkable in under one second by a standalone standard-library script in `anc/`.

**Abstract (plain text / TeX):**

Every semi-magic square of order $n$ automatically satisfies a hierarchy of axial polynomial moment identities equating its power-weighted row and column sums to those of a balanced grid ($\sum_{i,j}s_{ij}j^m=\sum_{i,j}s_{ij}i^m=M(n)\sum_j j^m$ for all $m\ge1$, where $M(n)=n(n^2+1)/2$). Imposing these identities through degree $k$ on permutations of $\{1,\dots,n^2\}$ defines an axial filtration $\mathcal{Z}_1(n)\supseteq\dots\supseteq\mathcal{Z}_{n-1}(n)$ collapsing to the semi-magic squares at the permutation threshold $k^*(n)$, while intersecting with balanced main diagonals defines $\mathcal{M}_k(n)$ collapsing to the magic squares at $k_{\mathrm{mag}}^*(n)$. In terms of column-sum deviations $\gamma_j$, the degree-$k$ conditions place $\gamma$ in the vanishing lattice $\Lambda_{n,k}$ of integer polynomials $\sum_j\gamma_j t^j$ divisible by $(t-1)^{k+1}$ (a Prouhet--Tarry--Escott system) inside the column-feasibility permutohedron $\Pi(v)$, yielding a four-level relaxation chain $n-1 \ge U(n) \ge k^*(n) \ge k_{\mathrm{mag}}^*(n)$, where $n-1$ is the Vandermonde threshold on $\mathbb{R}^{n\times n}$ and $U(n)$ is the collapse degree of $\Lambda_{n,k}\cap\Pi(v)$.

While Schur's bound on real zeros gives $U(n)\le\lfloor\sqrt{2(n-1)\log(n^4/4)}\rfloor$, we prove a universal realisability lower bound $k^*(n)\ge(\sqrt{12}-o(1))\sqrt n$ for every order $n$ by constructing interleaved-dipole semi-magic squares with complementary row pairs across all residue classes and applying a pigeonhole collision to binomial moments, matching the unrestricted Dirichlet box-principle constant on $\Lambda_{n,k}\cap\Pi(v)$. We also prove by hand that $k^*(n)=U(n)=n-1$ for $3\le n\le13$, $k^*(n)=U(n)=n-2$ for $14\le n\le17$, and $U(n)\le n-3$ for all $n\ge18$, certify $k^*(n)=U(n)$ through $n=40$ via exact rational lattice enumeration (conjecturing equality for all $n$), and show that $k_{\mathrm{mag}}^*(3)=1<2=k^*(3)$ whereas $k_{\mathrm{mag}}^*(4)=3=k^*(4)$.

**Keywords:** magic squares, Prouhet--Tarry--Escott problem, integer polynomials, permutation threshold, permutohedron

**License suggestion:** CC BY 4.0 (author's choice).

**Package:** `paperB_arxiv.tar.gz` (flat TeX bundle: `main.tex`, `main.bbl`, `references.bib`, `sections/`, `figures/`, `anc/`). Builds with `pdflatex main; bibtex main; pdflatex main; pdflatex main` (basic TeX Live, no extra packages).

**Before upload (author):** check the date line (`\today`).
