# Submission Checklist: *The Electronic Journal of Combinatorics* (E-JC)

**Portal:** https://www.combinatorics.org/ (OJS submission system)  
**Cost:** Diamond Open Access ($0 APC)

---

## 1. Files for Initial Submission
- **Manuscript PDF (upload as main submission):** [paperB.pdf](file:///Users/kylemathewson/MagicGem/paper_B_orthogonality/paperB.pdf) *(34 pages, 3 figures, 4 tables; 0 LaTeX/BibTeX warnings, 0 overfull hboxes)*
- **Cover letter / Comments to the Editor:** [cover_letter_EJC.txt](file:///Users/kylemathewson/MagicGem/paper_B_orthogonality/submission/cover_letter_EJC.txt)
- **LaTeX source:** Not required at initial submission (keep [paperB_arxiv.tar.gz](file:///Users/kylemathewson/MagicGem/paper_B_orthogonality/paperB_arxiv.tar.gz) for arXiv posting and `anc/` public at `https://github.com/kylemath/magicGem/tree/main/paper_B_orthogonality/anc`).
- **OJS policy confirmations:** Confirm compliance with E-JC's 3-month per-author submission-frequency rule (at most one submission per author every three months) and consent to E-JC editors optionally using AI tools for a final pre-publication check.

---

## 2. Metadata (Copy-Paste into OJS Form)

- **Title:**  
  `Polynomial Moments of Magic Squares and the Permutation Threshold`

- **Author:**  
  Kyle Elliott Mathewson (Department of Psychology, Faculty of Science, University of Alberta, Edmonton, Alberta T6G 2E9, Canada; `kyle.mathewson@ualberta.ca`)

- **MSC 2020 Codes:**  
  Primary: `05B20` (Combinatorial aspects of matrices)  
  Secondary: `05A05`, `11C08`, `60C05`, `60F05`

- **Keywords:**  
  `magic squares; Prouhet-Tarry-Escott problem; integer polynomials; permutation threshold; permutation statistics; combinatorial central limit theorem; quadratic assignment`

- **Abstract (plain text / TeX):**
  > Every semi-magic square of order $n$ automatically satisfies a full hierarchy of axial moment identities equating its power-weighted row and column sums to those of a balanced grid ($\sum_{i,j}s_{ij}j^m=\sum_{i,j}s_{ij}i^m=M(n)\sum_jj^m$ for all $m\ge1$, where $M(n)=n(n^2+1)/2$). Imposing these identities through degree $k$ defines two parallel nested filtrations on the permutation group $S_{n^2}$: the axial filtration $\mathcal{Z}_1(n)\supseteq\dots\supseteq\mathcal{Z}_{n-1}(n)$ collapsing to the semi-magic squares at the permutation threshold $k^*(n)$, and its diagonal slice $\mathcal{M}_k(n)$ (with both main diagonals balanced) collapsing to the magic squares at $k_{\mathrm{mag}}^*(n)\le k^*(n)$. Whereas real matrices require all $n-1$ moments, the axial filtration $\mathcal{Z}_k(n)$ on permutation arrangements of $\{1,\dots,n^2\}$ collapses strictly earlier once $n\ge14$. In terms of column-sum deviations, the degree-$k$ conditions state that $\sum_j\gamma_jt^j$ is divisible by $(t-1)^{k+1}$, linking $k^*(n)$ to the Prouhet--Tarry--Escott problem. While Schur's bound on real zeros yields $k^*(n)\le\sqrt{2(n-1)\log(n^4/4)}$, we prove a universal realisability lower bound $k^*(n)\ge(\sqrt{12}-o(1))\sqrt n$ for all $n$ via interleaved horizontal swaps on complementary-row semi-magic squares and a pigeonhole argument on binomial moments, matching the unrestricted pigeonhole constant on the vanishing lattice. We also determine $k^*(n)$ by hand through $n=17$ ($n-1$ for $3\le n\le13$, $n-2$ for $14\le n\le17$, and $\le n-3$ for $n\ge18$) and via certified lattice enumeration in the column-feasibility permutohedron through $n=40$. At the base of the filtrations, we adapt the Mantel--Hubert variance formula to derive exact means, variances, and finite-$n$ kurtosis and sampling-without-replacement deficits for the first-moment-plus-diagonal energy, the full line-sum energy, and Loly's moment of inertia ($E_4$, $E_{\mathrm{full}}$, and $I$), establish an exponential limit law for $E_4$, obtain a fourth-cumulant Edgeworth correction $1-\frac{3}{10n}+O(n^{-2})$ for $|\mathcal{M}_1(n)|$, and compute the complete filtration ladders through $n=4$ ($k_{\mathrm{mag}}^*(3)=1<2=k^*(3)$, whereas $k_{\mathrm{mag}}^*(4)=3=k^*(4)$ with $|\mathcal{M}_1(4)|=14{,}639{,}440$ and $|\mathcal{M}_2(4)|=92{,}832$).

---

## 3. Suggested Referees (Optional, if OJS Prompts)
1. **Matthias Beck** (San Francisco State University) — magic-square polytopes, inside-out polytopes, $4\times 4$ magic-square enumeration.
2. **Tamás Erdélyi** (Texas A&M University) — polynomials with integer/restricted coefficients vanishing at $t=1$, Coppersmith–Rivlin bounds.
3. **Michael J. Mossinghoff** (Center for Communications Research, Princeton) — computational number theory, height-1 polynomials vanishing at $1$, exact certificates.
4. **Brendan D. McKay** (Australian National University) — asymptotic enumeration of matrices with prescribed margins, combinatorial probability.

---

## 4. Upon Acceptance (E-JC Final Production Notes)
- Download the official unmodified `e-jc.sty` from https://www.combinatorics.org/ and switch `\documentclass[11pt,a4paper]{article}` in the flattened `submission/main.tex` (with inlined `\thebibliography` from `main.bbl`) to E-JC's template.
- Bundle the single `.tex` file and the three PDF figures (`fig_decomposition.pdf`, `fig_kstar.pdf`, `fig_random_energy.pdf`) into one `.zip` archive (do not upload images individually).
