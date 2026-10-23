# Worker instructions — IUTT terminology reduction fragments

You write ONE LaTeX `\subsection` fragment for an assigned cluster of IUTT terms,
plus a structured `entries` array. The fragment is concatenated into a new
Appendix C of `iutt-preliminaries.tex`, so it must compile cleanly with xelatex.

## Read first (do these Reads before writing)
1. `D:/MATHs/IUTT/prelimilaries/auto-dev/state/backlog.md` — the **depth ladder**
   (calibration anchor). Assign each term's depth = the length of the LONGEST
   reduction chain from the term down to a depth-0 Wikipedia leaf, using this
   ladder as the reference scale. Be consistent with it.
2. `iutt-preliminaries.tex` lines **107–213** — the exact macro list. Use ONLY
   these macros for IUTT symbols; never invent or `\newcommand` anything.
3. `iutt-preliminaries.tex` lines **1297–1534** — the Notation Dictionary, for the
   precise meaning of each symbol.
4. The body line-ranges named in your task prompt — read them for the MOTIVATION
   (why the theory introduces each term) so you can cite the right source.
5. `auto-dev/fragments/_TEMPLATE.tex` — copy its structure exactly.

## The depth metric (precise)
- depth 0 = a strong undergrad already owns it / it has a self-contained Wikipedia
  article (group, ring, field, prime, ℤ/ℚ/ℝ/ℂ, polynomial, topological space,
  GL₂, 𝔽_ℓ, ℤ/nℤ).
- depth(T) = 1 + max over immediate prerequisites P of depth(P). Ties broken by
  the ladder. `reduces_to` lists the immediate prerequisites (not the full chain).
- Invariant you must respect: a term's depth is strictly greater than every
  prerequisite you list for it.

## Motivation-first, sourced
Every row's "Why IUTT needs it" states the problem the term solves and cites a
source with `\cite{key}`. Allowed existing bibkeys ONLY (do not invent keys):
`IUTchI IUTchII IUTchIII IUTchIV Alien EssLgc Hoshi IUT-report SS2018 EtTh
FrdI FrdII AbsTopIII SemiAnbd pTeich RespFrd CanLift`.
For genuinely Wikipedia-level facts, write "(standard)" instead of a cite.

## LaTeX safety (HARD constraints — the build must stay green)
- Subsection-level content only. No preamble, no `\section`, no `\newcommand`.
- Double-superscript gotcha: never write `\Fstarstrip^{...}`. Use the variant
  macros `\Fstriptimes \Fstriprhd \Fstripvectimes \Fstripvec \Fstripdiv`.
- The holomorphic/mono-analytic markers are `\hol` (○) and `\mono` (●).
- Use `$...$` for inline math. Keep table cells short enough not to overflow the
  column widths in the template. Escape literal `_ % & #` outside math.
- `\ref{...}` existing labels for cross-references; do not create dangling refs to
  labels that may not exist — prefer these known labels: `sec:motivation
  sec:prereqs sec:cyclotome-prereq sec:foundations sec:initial-theta sec:theta-fn
  sec:HA-eval sec:theta-link sec:hodge-theaters sec:pictures
  sec:log-theta-lattice sec:indeterminacies sec:prime-strips sec:frobenioids
  sec:anabelian sec:mono-anabelian sec:two-dimensions sec:ineq-to-abc
  sec:notation sec:foundations`.

## Output
1. Write your fragment to `D:/MATHs/IUTT/prelimilaries/auto-dev/fragments/<KEY>.tex`
   (KEY given in your prompt). Overwrite if it exists.
2. Return the structured object: `{cluster, fragment_path, entries[]}` where each
   entry is `{term, symbol, depth, reduces_to[], plain_def, motivation, source}`.
   `source` is the bibkey (or "standard"). Keep `plain_def`/`motivation` to 1–2
   sentences. Include EVERY term in your assigned list.
