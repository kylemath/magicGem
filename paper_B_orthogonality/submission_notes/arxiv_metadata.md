# arXiv metadata, Paper B

**Title:** Polynomial Moments of Magic Squares and the Permutation Threshold

(Title chosen by the author: concise, unified focus on polynomial moments of magic squares and the permutation threshold.)

**Author:** Kyle Elliott Mathewson (Faculty of Science, University of Alberta)

**Primary category:** math.CO (Combinatorics)  **Cross-lists:** math.PR (Probability), math.NT (Number Theory)

**MSC 2020:** 05B20 (primary); 05A05, 11C08, 60C05, 60F05

**Comments:** 34 pages, 3 figures, 4 tables. Ancillary files (verification scripts, lattice enumeration, witness arrangements, symbolic variance derivation, figure scripts, C enumerator, independent recounts, a certificate for the lattice computations, witnesses beyond n = 40, data) in `anc/`. Companion paper: "Magic Gems: Convex Hulls of Lifted Magic Squares" (arXiv:2512.09170). Prepared with extensive use of AI tools (Anthropic's Claude and Google's Gemini); see the statement at the end of the paper. Computer-assisted bounds come with a certificate checkable by a short script in anc/.

**Abstract (plain text / TeX):**

Every semi-magic square of order $n$ automatically satisfies a full hierarchy of axial moment identities equating its power-weighted row and column sums to those of a balanced grid ($\sum_{i,j}s_{ij}j^m=\sum_{i,j}s_{ij}i^m=M(n)\sum_jj^m$ for all $m\ge1$, where $M(n)=n(n^2+1)/2$). Imposing these identities through degree $k$ defines two parallel nested filtrations on the permutation group $S_{n^2}$: the axial filtration $\mathcal{Z}_1(n)\supseteq\dots\supseteq\mathcal{Z}_{n-1}(n)$ collapsing to the semi-magic squares at the permutation threshold $k^*(n)$, and its diagonal slice $\mathcal{M}_k(n)=\mathcal{Z}_k(n)\cap\{\delta_{\mathrm m}=\delta_{\mathrm a}=0\}$ collapsing to the magic squares at $k_{\mathrm{mag}}^*(n)\le k^*(n)$. Whereas real matrices require all $n-1$ moments, the axial filtration $\mathcal{Z}_k(n)$ on permutation arrangements of $\{1,\dots,n^2\}$ collapses strictly earlier once $n\ge14$. In terms of column-sum deviations, the degree-$k$ conditions state that $\sum_j\gamma_jt^j$ is divisible by $(t-1)^{k+1}$, linking $k^*(n)$ to the Prouhet--Tarry--Escott problem. While Schur's bound on real zeros yields $k^*(n)\le\sqrt{2(n-1)\log(n^4/4)}$, we prove a universal realisability lower bound $k^*(n)\ge(\sqrt{12}-o(1))\sqrt n$ for all $n$ via interleaved horizontal swaps on complementary-row semi-magic squares and a pigeonhole argument on binomial moments, matching the unrestricted pigeonhole constant on the vanishing lattice. We also determine $k^*(n)$ by hand through $n=17$ ($n-1$ for $3\le n\le13$, $n-2$ for $14\le n\le17$, and $\le n-3$ for $n\ge18$) and via certified lattice enumeration in the column-feasibility permutohedron through $n=40$. At the base of the filtrations, we adapt the Mantel--Hubert variance formula to derive exact means, variances, and finite-$n$ kurtosis and sampling-without-replacement deficits for the first-moment-plus-diagonal energy, the full line-sum energy, and Loly's moment of inertia ($E_4$, $E_{\mathrm{full}}$, and $I$), establish an exponential limit law for $E_4$, obtain a fourth-cumulant Edgeworth correction $1-\frac{3}{10n}+O(n^{-2})$ for $|\mathcal{M}_1(n)|$, and compute the complete filtration ladders through $n=4$ ($k_{\mathrm{mag}}^*(3)=1<2=k^*(3)$, whereas $k_{\mathrm{mag}}^*(4)=3=k^*(4)$ with $|\mathcal{M}_1(4)|=14{,}639{,}440$ and $|\mathcal{M}_2(4)|=92{,}832$).

**Keywords:** magic squares, Prouhet--Tarry--Escott problem, polynomials with integer coefficients, permutation statistics, combinatorial central limit theorem, moment of inertia

**License suggestion:** CC BY 4.0 (author's choice).

**Package:** `paperB_arxiv.tar.gz` (flat TeX bundle: `main.tex`, `main.bbl`, `references.bib`, `sections/`, `figures/`, `anc/`). Builds with `pdflatex main; bibtex main; pdflatex main; pdflatex main` (basic TeX Live, no extra packages).

**Before upload (author):** check the date line (`\today`).

