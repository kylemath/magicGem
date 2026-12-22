# Ancillary files for *Polynomial Moments of Magic Squares and the Permutation Threshold*

All verification scripts, exact rational lattice certificates, witness arrangements, interleaved-dipole constructions, and figure generation code for the manuscript.

## Quick Verification (< 10 seconds)

```bash
# Verify all upper-bound certificates (14 <= n <= 40) and lower-bound witnesses (5 <= n <= 40) in exact arithmetic (< 1 s, Python stdlib only)
python3 kstar_check_certificates.py

# Verify Proposition 3.10 (interleaved-dipole semi-magic squares across all residue classes) and evaluate eq. (5) (~8 s)
python3 kstar_chain.py

# Verify archived witnesses for 41 <= n <= 46 (Conjecture 3.11; < 1 s)
python3 kstar_beyond40.py

# Verify Proposition 3.12 (n = 3: M_1(3) consists solely of the 8 magic squares) against all 9! arrangements
python3 n3_lowmode_proof.py

# Regenerate Figure 1 (../figures/fig_kstar.pdf)
python3 make_figures.py
```

Run `bash run_all.sh` to execute the full fast verification suite (including rebuilding `kstar_certificates.json` from scratch via the independent exact-arithmetic enumerator `kstar_enum_independent.py`).

## File Manifest

- **Certificates & witness archives:**
  - `kstar_check_certificates.py` — Standalone standard-library checker verifying Theorem 3.3(c),(d) end-to-end in exact integer/rational arithmetic (`< 1 s`).
  - `kstar_certificates.json` — Reduced bases of $\Lambda_{n,k^*(n)}$, exact squared Gram--Schmidt norms, and violated majorisation instances $(p,J)$ for $14 \le n \le 40$.
  - `data_witnesses_variances.json` — Archived witness arrangements proving $k^*(n) = n-1$ for $5 \le n \le 13$.
  - `kstar_witnesses.json` — Archived witness arrangements proving the lower bounds of Table 1 for $14 \le n \le 40$.
  - `kstar_beyond40.json` — Archived witness arrangements proving $k^*(n) \ge U(n)$ for $41 \le n \le 46$.
- **Interleaved-dipole & complementary-row constructions:**
  - `kstar_chain.py` / `kstar_chain.log` — Exact verification of Proposition 3.10 across all residue classes ($n \equiv 0, 2 \pmod 4$ and odd $n$), Lemma 3.9, and eq. (5).
  - `kstar_subset_sums.py` / `kstar_subset_sums.json` — Verification of the non-overlapping dipole precursor.
  - `constructions.py`, `twin_squares.py` — Two independent implementations of Lemma B.1 complementary-row semi-magic squares.
- **Independent lattice enumerators & search tools:**
  - `kstar_verify.py` / `kstar_verify.json` / `kstar_verify.log` — Primary exact LLL (`DomainMatrix.lll_transform()`) + Fincke--Pohst lattice enumerator through $n = 100$.
  - `kstar_enum_independent.py` — Independent exact-arithmetic LLL + Fincke--Pohst enumerator and certificate writer ($14 \le n \le 40$).
  - `kstar_upper_second/` — Second independent enumeration pipeline (`lattice.py` with exact `DomainMatrix.lll_transform()` unimodularity verification through $n = 100$).
  - `kstar_crosscheck/` — Independent floating-point integer programming crosscheck ($n \le 33$).
  - `kstar_beyond40.py`, `realise.py`, `anneal2.c` — Witness verification and simulated-annealing / steepest-descent search tools.
- **Small orders & figure generation:**
  - `n3_lowmode_proof.py` / `n3_lowmode_proof.log` — Exhaustive check of every step of Proposition 3.12 against all $9!$ arrangements of order $3$.
  - `make_figures.py`, `figstyle.py` — Regenerates `../figures/fig_kstar.pdf` (Figure 1).
