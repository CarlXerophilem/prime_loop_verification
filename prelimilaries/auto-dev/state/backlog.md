# Backlog — Iteration 1 (ranked)

Deliverable: **Appendix C — "The Reduction Tree: every IUTT term traced to Wikipedia-basics, by depth"**
appended to `iutt-preliminaries.tex`, plus new `\bibitem`s and a "Recent developments" subsection.

## Tier A (main track — must ship this iteration)
- A1 Reduce all 9 notation clusters → per-term {plain def, reduction chain, depth, cited motivation, viz ptr}
- A2 Master depth-sorted table (term | depth | reduces-to | motivation source)
- A3 C.0 methodology + depth-ladder definition + depth-layered DAG visualization (TikZ)
- A4 "Recent developments (2021–2026)" subsection grounded in KB (Joshi I–IV, Final Report 2025, Collas 2026) + new \bibitems
- A5 Compile gate green (xelatex, 2 passes), no regression

## Tier B (next iteration)
- B1 Adversarial verify: depth topological-sort invariant + citation grounding + LaTeX/macro safety
- B2 Inline depth tags into existing Notation Dictionary tables
- B3 Additional TikZ for hardest concepts where missing; embed visualiztions/*.png
- B4 autoarxiv `expand` snowball (1 round, --ingest-top 1) within 1 GiB cap

## Depth ladder (calibration anchor — shared by all workers)
0 leaves: set,group,ring,field,prime,ℤ/ℚ/ℝ/ℂ,polynomial,topological space,GL₂,𝔽_ℓ,ℤ/nℤ
1: Ẑ, p-adic field, valuation, completion, absolute Galois group, μ, category/functor, monoid, elliptic curve, cusp, étale covering
2: cyclotome Ẑ(1), local field MLF/CAF, π₁ étale, decomposition/inertia, Kummer theory, H¹ Galois cohomology, q-parameter/Tate curve, once-punctured ell. curve / hyperbolic orbicurve
3: tempered π₁, (mono-)anabelian reconstruction, cyclotomic rigidity, étale theta function, Frobenioid, poly-morphism/capsule, field of moduli/K-core, V^bad/V^good
4: prime-strips D/D⋇/F/F⋇, Frobenius-like vs étale-like, mono-analytic vs holomorphic, Hodge–Arakelov evaluation, j²-Gaussian, conjugate synchronization, ℓ-torsion labels, 𝔽_ℓ^⋇/𝔽_ℓ^†
5: Hodge theaters, Θ-pilot/q-pilot, log-shell, log-link
6: Θ-link, Frobenius/étale pictures, mono-analytic core
7: log-theta-lattice, multiradial representation, Ind1/2/3, inequality ⇒ abc
