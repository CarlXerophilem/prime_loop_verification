# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Purpose

This is a research/documentation project on Inter-universal Teichmüller Theory (IUTT) — Mochizuki's proof framework for the abc conjecture. It also includes computational verification code by Zhou. The directory is **not a git repository**.

## Main Deliverable

**`iutt-preliminaries.tex`** — A single compilable LaTeX document (48 pages, 291KB xelatex / 816KB pdflatex PDF) that makes the IUTT preliminaries accessible to graduate students. Contains:
- **Part 0.5**: Arithmetic Geometry Prerequisites (cyclotome, local fields, Galois cohomology, Kummer theory, étale fundamental groups, field extensions, Hoshi's "49 and 7" and "ℂ≅ℝ²" analogies)
- **Part 1**: Motivation (abc conjecture, ring dimensions, Teichmüller analogy, proof overview)
- **Part 2**: Complete notation dictionary (8 subsections)
- **Part 3**: Foundational concepts (poly-morphisms, capsules, Frobenius-like/étale-like, mono-analytic/holomorphic)
- **Part 4**: Initial Θ-Data — Definition 3.1 in full detail (all conditions (a)-(f), V_bad/V_good, field extension chain ℚ⊂F_mod⊂F⊂K, q-parameters, theta function, Tate curves, cusp ε)
- Parts 5-12: Prime-strips, Frobenioids, Θ-link, Hodge theaters, Pictures, Log-theta-lattice, Anabelian background, Key theorems
- Part 13: Critical analysis of the Scholze-Stix dispute with both sides' arguments
- ~13 TikZ diagrams + 3 detailed tables

### Compilation
```powershell
xelatex -interaction=nonstopmode iutt-preliminaries.tex
# XeLaTeX recommended: pdflatex stalls on MiKTeX font embedding
# Run 2-3 passes to resolve all cross-references
```

The PDF requires a LaTeX distribution with: `amsmath`, `amssymb`, `amsthm`, `mathtools`, `tikz`, `tikz-cd`, `hyperref`, `cleveref`, `xcolor`, `caption`, `mdframed`, `longtable`, `booktabs`, `fancyhdr`, `geometry`, `enumitem`.

### Notation Conventions (LaTeX Macros)

The preamble defines ~80 custom macros that match Mochizuki's notation exactly. All macros use semantic names (e.g., `\Fmod` for F_mod, `\Flhat` for F̅_ℓ, `\Vbad` for V_bad). When editing, use existing macros rather than raw LaTeX to maintain consistency. The `○` (holomorphic, `\hol`) and `●` (mono-analytic, `\monoan`) symbols are distinct macros, not just Unicode.

**Critical gotcha 1 (double superscripts)**: Some macros expand to contain superscripts internally (e.g., `\Fstarstrip` → `\mathbf{F}^{\divideontimes}`). Using `\Fstarstrip^{\times}` creates a double superscript error. Use the variant macros instead: `\Fstriptimes`, `\Fstriprhd`, `\Fstripvectimes`, `\Fstripvec`, `\Fstripdiv`.

**Critical gotcha 2 (recursive macros)**: When doing `replace_all` to convert raw LaTeX (e.g., `V_{\mathrm{mod}}` → `\Vmod`), the macro's own `\newcommand` line will also be matched, creating `\newcommand{\Vmod}{\Vmod}` — an infinite loop. After any `replace_all` affecting these macros, manually verify `\Fmod`, `\Vmod`, `\Fbar`, `\Fstarstrip`, `\FLstar`, `\FLdag` definitions are non-circular.

## Source PDFs

Root-level PDFs are the primary mathematical sources:

| File | Content |
|------|---------|
| `Inter-universal Teichmuller Theory I.pdf` | Mochizuki's main paper (Construction of Hodge Theaters) |
| `Inter-universal Teichmuller Theory II-IV.pdf` | Subsequent IUTT papers |
| `IUT-report-2025-10.pdf` | Mochizuki's 2025 summary report |
| `contraIUT.pdf` | Scholze-Stix critique ("Why abc is still a conjecture") |
| `Rpt2018.pdf` | Mochizuki's 2018 response to Scholze-Stix |
| `星裕一郎.pdf` | Hoshi Yuichiro's RIMS survey (Japanese + English) |
| `An Introduction to p-adic Teichmuller Theory.pdf` | Background on p-adic Teichmüller |
| `The Geometry of Frobenioids I-II.pdf` | Mochizuki's Frobenioid foundations |
| `Foundations (comments).pdf` | Comments on foundational aspects |
| `A PROOF OF THE ABC CONJECTURE.pdf` | Early abc proof announcement |
| `introLanglands.pdf` | Langlands program introduction |

The `(1) Mochizuki\` subdirectory contains additional papers: Alien Copies, Essential Logical Structure, Classical Roots, IUT as an Anabelian Gateway, and supplementary materials (animations, slides).

## Computational Verification — Zhou's Code

Two codebases under `(13) Zhou\`:
- **IUT-Q-I-code**: Earlier code (structure TBD)
- **IUT-Q-II-code**: Searches for solutions to generalized Fermat equations

### IUT-Q-II-code Structure

```
├── python_utils/
│   ├── __init__.py
│   ├── basic.py           # Core number-theoretic utilities
│   └── log_volumes.py     # Log-volume computations from IUTT
├── signatures_r_s_t/
│   └── search.cpp         # C++ search over signature triples (r,s,t)
├── notebooks/             # Jupyter notebooks per paper section
│   ├── S2_Proposition_2.4.ipynb
│   ├── S2_Section_2.2.ipynb
│   ├── S3_Lemma_3.1.ipynb
│   ├── S3_Lemma_3.7.ipynb
│   ├── S4_Section_4.ipynb
│   └── S5_Corollary_5.2.ipynb
├── cpp_libraries/         # Pre-built GMP (GNU Multiple Precision) for Windows
│   ├── bin/               # DLLs: libgmp-10.dll, libgmpxx-4.dll
│   ├── include/           # Headers: gmp.h, gmpxx.h
│   └── lib/               # Static libs + import libs
├── .gitattributes, .gitignore
├── LICENSE
└── README.md
```

The C++ code uses GMP for arbitrary-precision arithmetic. Jupyter notebooks reference specific theorems/lemmas from the IUTT papers and implement computational checks. Python utilities provide supporting number-theoretic functions.

## Plan File

The implementation plan for the LaTeX document lives at:
`C:\Users\Administrator\.claude\plans\typed-toasting-ocean.md`

It describes the full 13-part document structure, 20 planned TikZ diagrams, and the pedagogical approach. The document is functionally complete (all 13 parts written, compiled, 34 pages) but the plan called for ~60-80 pages — there's room for expansion with additional diagrams and content.

## Conversation Exports

Text files like `2026-06-05-*-local-command-caveat*.txt` are conversation exports from the `/export` command. They are artifacts, not source material.

## Settings

`.claude\settings.local.json` restricts allowed Bash commands. When adding new tool patterns, update the `allow` array there.
