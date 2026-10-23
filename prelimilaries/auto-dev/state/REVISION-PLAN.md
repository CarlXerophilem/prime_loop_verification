# Synthesized revision plan (from 3 refined agent plans)

Three-part split. Spine relative order unchanged. Each move compile+ref-gated;
revert anchor = `state/iutt-preliminaries.PRE-RESTRUCTURE.tex`.

## Ref-safety verdict (agent B)
Relocation is ref-safe: labels travel with content, ZERO duplicate labels, all
internal refs symbolic `\S\ref{...}`, no hard-coded internal "§N". Watch items:
- Range/adjacency: keep §14 Background + §15 Key Theorems contiguous (a fig caption
  references the sec:anabelian–sec:key-theorems span).
- Critique cut must stop BEFORE the Acknowledgments + `\newpage` (~line 4286).
- Inbound refs: sec:notation←(372,686,704,5384); sec:anabelian←(331,979,4750,4900,
  5262); sec:scholze-stix & 8 siblings←(332,370,773,2430,3067,3718,3978). All symbolic.

## Moves (one at a time, gate after each)
- **MOVE 1** (low): insert `\part{The Theory}` before §1 (L268); `\part{The
  Controversy}` before §17 critique (L4005). No content moves → rec #3 done.
- **MOVE 2** (med): cut §4 Notation Dictionary (1301–1542) → back matter before
  Appendix A, preceded by `\part{Reference Material}`. rec #2 (biggest interruption).
- **MOVE 3** (med): cut §14+§15 contiguous block (3733–3887) → Reference part,
  after the Notation Dictionary. rec #2 complete.
- **MOVE 4** (low): front-matter text — abstract, How-to-Read, reading-paths table,
  dependency-map caption — describe the 3-part split. No labels touched.

## Part III order: Notation Dictionary → Background → Key Theorems → App A/B/C.
## Gate after each move: xelatex ×2, 0 undefined/multiply-defined refs, page count ≥ ~109.
## Deferred (open Qs, low-impact): bibliography placement under the new parts; whether
## §1 floats above all parts; \part visual styling. Defaults chosen; revisit if asked.
