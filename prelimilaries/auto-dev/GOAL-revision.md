# GOAL (revision phase) — Restructure for tutorial/reference/controversy separation

## Source
A document review of `iutt-preliminaries.tex` (109 pp). Its three load-bearing
recommendations (the only parts of the review that reached us intact):
1. **Keep the mathematical substance** — no content deletion, no dumbing-down.
2. **Split tutorial flow from reference density** — the narrative spine should read
   as a tutorial; the dense reference material should live in clearly-marked back
   matter, not interrupt the buildup.
3. **Move the Scholze–Stix critique out of the main narrative spine** — it should
   be a separate, clearly-demarcated part, not the climax after the abc payoff.

## Method (operator instruction — binding)
Work **separately and intuitively, incrementally**, to avoid "overdosing"
(over-editing) and inconsistency. Agents **submit refined, smaller plans** that
build understanding of the **concept-chain** before any restructuring. Re-derive
the structure independently (the review body was truncated in transit); align to
the three recommendations above, not to a remembered plan.

## Concept-chain (current spine, by section)
Tutorial spine: §1 How to Read → §2 Motivation → §3 Prerequisites → §5 Foundations
→ §6 Initial Θ-Data → §7 Theta/Hodge–Arakelov → §8 Prime-Strips → §9 Frobenioids
→ §10 Θ-Link → §11 Hodge Theaters → §12 Pictures → §13 Log-Theta-Lattice →
§16 From Inequality to abc.
Reference density interrupting / trailing the spine:
- **§4 Notation Dictionary** (1301–1542) — 9 table-subsections, wedged between
  Prerequisites and Foundations. The biggest interruption.
- **§14 Background: Anabelian** (3733–3818) — explicitly black-boxable background.
- **§15 Key Theorems** (3819–3887) — a reference summary.
Critique in the spine:
- **§17 Scholze–Stix Critique** (4005–4286) — after the §16 abc payoff.
Back matter (already reference): Appendix A (4412), B (4709), C (4913).

## Target shape (re-derive / confirm via agents)
A three-part split via `\part{}` (article class supports it):
- **Part I — The Theory** (tutorial spine, §1–13 + §16 payoff).
- **Part II — The Controversy** (the Scholze–Stix critique, lifted out of the spine).
- **Part III — Reference** (Notation Dictionary + Background + Key Theorems moved
  here, then Appendices A/B/C).
Front matter (abstract, How-to-Read, reading paths) updated to reflect the split.

## Acceptance / guardrails (a move ships only if all hold)
- xelatex stays green every move; **all `\ref`/`\cite` still resolve** (0 undefined).
- **No content lost** — page count not materially decreased; moves are cut-paste,
  labels travel with their content.
- The §1–§16 spine no longer contains the critique or the Notation Dictionary.
- ONE structural move at a time, each followed by a compile + ref-resolution gate;
  revert the move (snapshot at `state/iutt-preliminaries.PRE-RESTRUCTURE.tex`) if it
  breaks refs or the build and can't be fixed quickly.
- Math substance, macros, and Appendix C left intact.
