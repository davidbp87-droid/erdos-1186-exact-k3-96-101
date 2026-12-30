# Novelty check (2026-12-30, refreshed before publication)

Claim: exact values A(n;3) for n = 96..101 (see README), extending the
public exact table which ended at n = 95. A negative search does not
prove priority; gaps are declared below.

Checked 2026-12-30:
- OEIS A121385 main page (crawled 2026-12-30 06:42 UTC): displayed terms
  end at a(65)=194 in the fetched text; comments cite upper bounds
  a(46)..a(50). The LINKS section content was not visible in the fetched
  text (gap), but see b-file.
- OEIS b-file https://oeis.org/A121385/b121385.txt (crawled 2026-12-30):
  a(1)..a(95) exactly, a(95)=435; header: a(46)..a(95) from certificates.
  No a(96) or beyond.
- Carlos Toledo's page/report (carlostoledo.co): exact a(46)..a(95)
  incorporated into OEIS b-file after editors' review 2026-11-25;
  certificates ~3,000 subcubes, ~20 min/term near n=95; a conjectured
  formula for all n, proved (per that page) only for n<=95 and
  n>=15756. No exact values 96..101 found there.
- GitHub code search "A121385" (2026-12-30): only Toledo's cert-machine
  (a(46)..a(95) pack, b-file to 95) and Mandrilsquad1441/erdos-resultados
  (k=4 table to n=64; states A121385 k=3 up to n=95), plus unrelated
  hits. GitHub repo search "erdos-1186": asymptotic delta_k bounds
  (k>=4, large k), no exact A(n;3) beyond 95 found.
- EPAD (erdosproblemaday.com/problem/1186, crawled 2026-12-30): open,
  prize none; December 2026 submissions are asymptotic (large k,
  delta_5 > 1/9900, packing bounds, k=4/k=5 bounds). No exact finite
  A(n;3) extension beyond 95 found.
- Zenodo search (2026-12-30): #1186 deposits are asymptotic
  (run budget 2026-12-01; delta_4 certificates Nov 2026; Toledo delta_3
  certificates Oct/Nov 2026). No exact A(n;3), n>=96, found.
- DataCite: web search only, no full API audit (gap). No A121385 record
  found.
- teorth/erdosproblems database copy: #1186 open, no prize, OEIS
  A121385 listed; last update 2026-04-04 in the local copy. The live
  erdosproblems.com page and its forum were not inspected (site excludes
  AI agents; gap).

Conclusion: no prior exact values for A(n;3), 96<=n<=101, were found in
the sources above. This is not a proof of priority.
