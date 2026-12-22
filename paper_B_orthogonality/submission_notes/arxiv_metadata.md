# arXiv metadata, Paper B

**Title:** Polynomial Moments of Magic Squares and the Permutation Threshold

**Author:** Kyle Elliott Mathewson (Faculty of Science, University of Alberta)

**Primary category:** math.CO (Combinatorics)  **Cross-lists:** math.NT (Number Theory)

**MSC 2020:** 05B20 (primary); 05A05, 11C08

**Comments:** 20 pages, 1 figure, 1 table. Ancillary files (exact rational lattice certificates, standalone verification script `kstar_check_certificates.py`, interleaved-dipole verifier `kstar_chain.py`, witness arrangements, lattice enumerators, and figure script) in `anc/`. Companion paper: "Magic Gems: Convex Hulls of Lifted Magic Squares" (arXiv:2512.09170). Prepared with AI tools (Anthropic's Claude and Google's Gemini); see the statement at the end of the paper. Computer-assisted bounds come with a certificate checkable in under one second by a standalone standard-library script in `anc/`.

**Abstract (plain text / TeX):**

Every semi-magic square of order $n$ automatically satisfies a hierarchy of axial polynomial moment identities equating its power-weighted row and column sums to those of a balanced grid ($\sum_{i,j}s_{ij}j^m=\sum_{i,j}s_{ij}i^m=M(n)\sum_j j^m$ for all $m\ge1$, where $M(n)=n(n^2+1)/2$). Imposing these identities through degree $k$ defines two parallel nested filtrations on the symmetric group $S_{n^2}$: the axial filtration $\mathcal{Z}_1(n)\supseteq\dots\supseteq\mathcal{Z}_{n-1}(n)$ collapsing to the semi-magic squares at the permutation threshold $k^*(n)$, and its diagonal-balanced slice $\mathcal{M}_k(n)$ collapsing to the magic squares at the magic permutation threshold $k_{\mathrm{mag}}^*(n)\le k^*(n)$. Whereas real arrays require all $n-1$ moments by Vandermonde invertibility, the bounded distinct-entry permutation constraint forces the axial filtration to collapse strictly earlier once $n\ge14$.

In terms of the column-sum deviations $\gamma_j$, the degree-$k$ conditions state that $\sum_j\gamma_jt^j$ is divisible by $(t-1)^{k+1}$, linking $k^*(n)$ to integer polynomials with a high-order zero at $1$ and the Prouhet--Tarry--Escott problem. While Schur's bound on real zeros yields $k^*(n)\le\lfloor\sqrt{2(n-1)\log(n^4/4)}\rfloor$, we prove a universal realisability lower bound $k^*(n)\ge(\sqrt{12}-o(1))\sqrt n$ for every order $n$ by constructing interleaved-dipole semi-magic squares with complementary row pairs across all residue classes and applying a pigeonhole argument to binomial moments, matching the unrestricted Dirichlet box-principle constant on the vanishing lattice. We also determine $k^*(n)$ by hand through $n=17$ ($n-1$ for $3\le n\le13$, $n-2$ for $14\le n\le17$, and $\le n-3$ for all $n\ge18$), certify exact values through $n=40$ via exact lattice enumeration in the column-feasibility permutohedron, and show that diagonal balance drops the threshold at order $3$ ($k_{\mathrm{mag}}^*(3)=1<2=k^*(3)$) but not at order $4$ ($k_{\mathrm{mag}}^*(4)=3=k^*(4)$).

**Keywords:** magic squares, Prouhet--Tarry--Escott problem, integer polynomials, permutation threshold, permutohedron

**License suggestion:** CC BY 4.0 (author's choice).

**Package:** `paperB_arxiv.tar.gz` (flat TeX bundle: `main.tex`, `main.bbl`, `references.bib`, `sections/`, `figures/`, `anc/`). Builds with `pdflatex main; bibtex main; pdflatex main; pdflatex main` (basic TeX Live, no extra packages).

**Before upload (author):** check the date line (`\today`).
