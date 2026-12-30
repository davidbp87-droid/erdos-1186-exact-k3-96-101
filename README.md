# Erdős #1186, case k=3: exact A(n;3) for n = 96..101

**Author:** David Balsa <davidbp87@gmail.com> (consent: yes).
**Disclosure:** produced with Muse (Meta) Spark 1.3. David Balsa
authorised this work but did not personally check it. No peer review.

## Problem

Erdős problem #1186 asks for bounds, or an asymptotic formula, for
δ_k = liminf A(n;k)/n², where A(n;k) is the least number of monochromatic
k-term arithmetic progressions (positive difference, each counted once)
in a two-colouring of {1,…,n}. This package is only about the finite
case k=3, writing V(n) = A(n;3). It does not determine δ_3 or δ_k and
claims no prize eligibility (the problem lists no prize).

## Result

Exact values extending the public table (OEIS A121385 b-file, exact to
n=95 with a(95)=435, values a(46)..a(95) from Carlos Toledo's
certificates, incorporated 2026-11-25):

| n | 96 | 97 | 98 | 99 | 100 | 101 |
|---|----|----|----|----|-----|-----|
| V(n) | 445 | 455 | 464 | 475 | 485 | 495 |
| exact certified lower bound | 444.385604 | 454.248404 | 463.214913 | 474.292943 | 484.257787 | 494.430431 |

Each lower bound is > V(n)−1, and `witnesses.txt` gives a colouring
attaining V(n), so the values are exact. Novelty search and its gaps:
see `NOVELTY.md` (a negative search does not prove priority).

## Method

Upper bounds: simulated annealing from the rounded twelve-block
colouring (`anneal.c`, deterministic seeds), recounted literally from
the definition (`verify_witnesses.py`).

Lower bounds: SDP relaxation with triangle (cut) inequalities.
For x ∈ {±1}^n, X = xxᵀ, M = number of monochromatic 3-APs satisfies
M = (T + ⟨W,X⟩)/4, where T is the number of 3-APs in {1,…,n} and
W_ij = (number of 3-APs containing both i and j)/2 (i≠j), W_ii = 0.
We minimise (T+⟨W,X⟩)/4 over X ⪰ 0, diag(X)=1, plus triangle
inequalities X_ab+X_ac+X_bc ≥ −1 for every 3-AP {a,b,c} and further
violated triangle inequalities −X_ab−X_ac+X_bc ≥ −1 (and permutations)
added by cutting planes (`solve_n.py`, CVXPY/Clarabel; only needed to
regenerate certificates, not to check them).

The floating-point dual solution is rounded to rationals with
denominator Q=10^7 (`make_cert.py`, with a 3·10^-4 diagonal shift).
`check_cert.py` (Python standard library only) verifies each
certificate in exact rational arithmetic: it checks the claimed PSD
matrix by exact rational LDLᵀ, checks all triangle multipliers are
nonnegative, and recomputes the lower bound including an exact
penalty Σ|E_ij| for the rounding residual E. The identity it uses is
documented at the top of `check_cert.py`.

## Verify

```
./run_tests.sh
```

This recounts the witnesses, checks all six certificates exactly,
and runs controls (`tests.py`): the quadratic identity on random
colourings, brute-force V(n) for n=9..22 against OEIS A121385, and
tamper controls (negative multiplier and non-PSD matrix rejected;
the n=96 bound certifies >444 and not >445).

## Scope and caveats

Finite partial result only: six exact values. It says nothing about
δ_3, δ_k for k≥4, or the order of δ_k. The asymptotic k=3 constant
has separate claims in the literature (see NOVELTY.md); this package
neither uses nor checks them. Certificate generation used floating
point SDP, but every claimed bound is re-verified exactly from the
rational certificates in `certs/`.
