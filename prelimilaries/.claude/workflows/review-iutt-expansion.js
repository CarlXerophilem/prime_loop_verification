export const meta = {
  name: 'review-iutt-expansion',
  description: 'Review new Part 0.5 and Part 4 for mathematical accuracy, pedagogical clarity, and consistency with existing document',
  phases: [
    { title: 'Math Review', detail: 'Check mathematical correctness of definitions, conditions, and formulas' },
    { title: 'Pedagogical Review', detail: 'Check pedagogical structure and accessibility' },
    { title: 'Consistency Review', detail: 'Check consistency with existing document macros/notations' },
  ]
}

phase('Math Review')

const reviews = await parallel([
  () => agent(
    `You are reviewing the newly added sections of a LaTeX document on IUTT preliminaries.

Read the file D:\MATHs\IUTT\iutt-preliminaries.tex focusing on TWO new sections:
- "Arithmetic Geometry Prerequisites" (starts at the section labeled sec:prereqs)
- "Initial Θ-Data" (starts at the section labeled sec:initial-theta)

For BOTH sections, check for mathematical ERRORS:

1. Definition 3.1 (initial Θ-data): Are the conditions (a)-(f) correctly stated? Compare with IUTT I. Look for:
   - Correct statement of SL₂(F_ℓ) condition
   - Correct definition of ℓ* = (ℓ-1)/2 and ℓ† = (ℓ+1)/2
   - Correct logical structure: F_mod ⊂ F ⊂ K
   - Correct bijection condition V ≅ V_mod
   - Correct pullback of V_bad from V_mod

2. Kummer theory: Is the Kummer sequence and isomorphism correctly stated?
   - Are the cohomology groups correct (H¹, not H⁰)?
   - Is the n-th power map direction correct?

3. Cyclotome: Are the three realizations correctly described?

4. Tate curves: Is the uniformization E(K_v) ≅ K̄_v^× / q_v^ℤ correct?

5. Any MISSING conditions from the original Definition 3.1 in IUTT I?

Return a structured list of: (a) CONFIRMED CORRECT items, (b) ERRORS found with corrections, (c) MISSING/OMITTED conditions.`,
    { label: 'math-review', schema: {
      type: 'object',
      properties: {
        confirmed: { type: 'array', items: { type: 'string' } },
        errors: { type: 'array', items: { type: 'object', properties: {
          location: { type: 'string' },
          issue: { type: 'string' },
          correction: { type: 'string' }
        }, required: ['location', 'issue', 'correction'] } },
        missing: { type: 'array', items: { type: 'string' } }
      },
      required: ['confirmed', 'errors', 'missing']
    }}
  ),
  () => agent(
    `You are reviewing the newly added "Arithmetic Geometry Prerequisites" section (Part 0.5) and "Initial Θ-Data" section (Part 4) in D:\MATHs\IUTT\iutt-preliminaries.tex for PEDAGOGICAL QUALITY.

Evaluate:
1. Does each concept have a clear "WHY" before "WHAT"?
2. Are Hoshi's analogies (cyclotome, 49-and-7, ℂ≅ℝ²) explained clearly enough for a graduate student?
3. Does the transition from undergraduate number theory to IUTT language feel smooth or abrupt?
4. Are there any concepts introduced without sufficient motivation?
5. Is the "keyidea" environment used effectively?
6. Are there places where an additional example or diagram would significantly improve understanding?

Return specific recommendations for improvement.`,
    { label: 'pedagogical-review', schema: {
      type: 'object',
      properties: {
        strengths: { type: 'array', items: { type: 'string' } },
        weaknesses: { type: 'array', items: { type: 'object', properties: {
          location: { type: 'string' },
          issue: { type: 'string' },
          suggestion: { type: 'string' }
        }, required: ['location', 'issue', 'suggestion'] } },
        recommendations: { type: 'array', items: { type: 'string' } }
      },
      required: ['strengths', 'weaknesses', 'recommendations']
    }}
  ),
  () => agent(
    `You are reviewing the newly added content in D:\MATHs\IUTT\iutt-preliminaries.tex for CONSISTENCY with the existing document.

Check:
1. Do the new sections use the EXISTING macros? For instance:
   - \Fbar (not \overline{F}) for algebraic closure
   - \Vbad, \Vgood (not V^{bad}, V^{good})
   - \Fl, \FLstar, \FLdag for finite field notation
   - \lstar, \ldag for ℓ*, ℓ†
   - \GF for absolute Galois group
   - \cO for calligraphic O
   - \Gv for G_v
   - \hol / \monoan for ○/● symbols

2. Are there duplicate definitions that conflict with existing ones?
   - e.g., the new "cyclotome" definition vs. the existing one in sec:cyclotome
   - The new "field of moduli" definition vs. any existing one

3. Do the cross-references point to existing labels?

4. Is the \cite command using existing bibitem keys?

5. Are there any double-superscript risks with macros like \Fstarstrip?

Return specific issues found.`,
    { label: 'consistency-review', schema: {
      type: 'object',
      properties: {
        issues: { type: 'array', items: { type: 'object', properties: {
          location: { type: 'string' },
          issue: { type: 'string' },
          fix: { type: 'string' }
        }, required: ['location', 'issue', 'fix'] } }
      },
      required: ['issues']
    }}
  )
])

log(`Reviews complete: ${reviews.filter(Boolean).length}/3 agents returned`)
return { math: reviews[0], pedagogical: reviews[1], consistency: reviews[2] }