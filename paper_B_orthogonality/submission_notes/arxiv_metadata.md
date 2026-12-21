# arXiv metadata, Paper B

**Title:** Moments of Magic Squares: Line-Sum Conditions, a Permutation Threshold, and Random Energies

(Title chosen by the author: broad to specific, from moments of magic squares to the line-sum conditions, the permutation threshold and the random energies.)

**Author:** Kyle Elliott Mathewson (Faculty of Science, University of Alberta)

**Primary category:** math.CO (Combinatorics)  **Cross-lists:** math.PR (Probability), math.NT (Number Theory)

**MSC 2020:** 05B20 (primary); 05A05, 11C08, 60C05, 60F05

**Comments:** 32 pages, 3 figures, 4 tables. Ancillary files (verification scripts, lattice enumeration, witness arrangements, symbolic variance derivation, figure scripts, C enumerator, independent recounts, a certificate for the lattice computations, witnesses beyond n = 40, data) in `anc/`. Companion paper: "Magic Gems: Convex Hulls of Lifted Magic Squares" (arXiv:2512.09170). Prepared with extensive use of AI tools (Anthropic's Claude and Google's Gemini); see the statement at the end of the paper. Computer-assisted bounds come with a certificate checkable by a short script in anc/.

**Abstract (plain text / TeX):**

Every semi-magic square of order $n$ automatically satisfies a full hierarchy of axial moment identities equating its power-weighted row and column sums to those of a balanced grid ($\sum_{i,j}s_{ij}j^m=\sum_{i,j}s_{ij}i^m=M(n)\sum_jj^m$ for all $m\ge1$, where $M(n)=n(n^2+1)/2$). For real matrices, forcing equal row and column sums requires all identities up to degree $n-1$, whereas for permutation arrangements of $\{1,\dots,n^2\}$ fewer moments suffice once $n\ge14$. We define the permutation threshold $k^*(n)$ as the least degree such that every arrangement satisfying these identities through that degree is semi-magic. In terms of the column-sum deviations, passing the degree-$k$ conditions means that the associated generating polynomial is divisible by $(t-1)^{k+1}$ ($\sum_j\gamma_jt^j$), linking the threshold to the Prouhet--Tarry--Escott problem. While Schur's bound on real zeros yields an upper bound of order $\sqrt{n\log n}$ ($k^*(n)\le\sqrt{2(n-1)\log(n^4/4)}$), we prove a universal lower bound of order $\sqrt n$ ($k^*(n)\ge(\sqrt{12}-o(1))\sqrt n$ for all $n$) by perturbing semi-magic squares with complementary row pairs via interleaved horizontal swaps and applying a pigeonhole argument to the resulting binomial moments. Because $\sqrt{12}$ is already the limit of the pigeonhole principle for unrestricted integer vectors, requiring the deviations to be realised by an arrangement costs nothing at this order. We also determine the exact threshold by hand for all small orders through $n=17$ ($k^*(n)=n-1$ for $3\le n\le13$, $k^*(n)=n-2$ for $14\le n\le17$, and $k^*(n)\le n-3$ for $n\ge18$), and with computer assistance for every order $18\le n\le40$. Finally, at the first-moment level of the hierarchy, we adapt the Mantel--Hubert variance formula for quadratic assignments to derive exact means, variances, and limit laws under a uniform random arrangement for the total line-sum energy, for a four-term relaxation combining the first moments with the two main diagonals, and for Loly's moment of inertia ($E_{\mathrm{full}}$, $E_4$, and $I$), and show by exact enumeration that more than fourteen million arrangements of order $4$ achieve zero four-term energy ($|L_4|=14{,}639{,}440$).

**Keywords:** magic squares, Prouhet--Tarry--Escott problem, polynomials with integer coefficients, permutation statistics, combinatorial central limit theorem, moment of inertia

**License suggestion:** CC BY 4.0 (author's choice).

**Package:** `paperB_arxiv.tar.gz` (flat TeX bundle: `main.tex`, `main.bbl`, `references.bib`, `sections/`, `figures/`, `anc/`). Builds with `pdflatex main; bibtex main; pdflatex main; pdflatex main` (basic TeX Live, no extra packages).

**Before upload (author):** check the date line (`\today`).

