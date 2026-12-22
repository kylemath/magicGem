#!/bin/bash
# Reproduces every certificate, exact verification, and figure of the paper (~1.5 minutes).
set -e
cd "$(dirname "$0")"
python3 kstar_check_certificates.py                  # exact upper-bound certificates (14 <= n <= 40) & witnesses (5 <= n <= 40) (<1 s)
python3 kstar_chain.py > kstar_chain.log             # Proposition 3.10 (interleaved dipoles, all n): exact checks and lower bounds (~8 s)
python3 kstar_beyond40.py > kstar_beyond40.log       # check archived witnesses for 41 <= n <= 46 (Conjecture 3.11; <1 s)
python3 n3_lowmode_proof.py > n3_lowmode_proof.log   # Proposition 3.12 (n=3: M_1(3) = magic squares, against all 9! arrangements)
python3 twin_squares.py                              # independent check of Lemma B.1 complementary-row squares
python3 kstar_subset_sums.py > kstar_subset_sums.log # supplementary non-overlapping dipole precursor checks (~10 s)
python3 kstar_enum_independent.py --certificate > kstar_enum_independent.log   # independent LLL + Fincke-Pohst certificate rebuild (~1 min)
python3 make_figures.py                              # regenerates ../figures/fig_kstar.pdf
# Optional long runs (archived outputs are provided):
#   python3 kstar_verify.py 100 > kstar_verify.log   # full lattice enumeration up to n = 100 (a few hours)
#   cc -O3 -o anneal2 anneal2.c -lm; python3 kstar_beyond40.py search 41 42 43 44 45 46   # witness search beyond n = 40
