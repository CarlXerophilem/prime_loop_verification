export const meta = {
  name: 'iutt-introduction-expansion',
  description: 'Expand IUTT preliminaries with Arithmetic Geometry Prereqs (Part 0.5) and Initial Theta-Data (Part 4) sections',
  phases: [
    { title: 'Read Sources', detail: 'Extract content from Hoshi surveys and IUTT I for the new sections' },
    { title: 'Write Part 0.5', detail: 'Write Arithmetic Geometry Prerequisites section' },
    { title: 'Write Part 4', detail: 'Write Initial Theta-Data section with Definition 3.1' },
    { title: 'Insert & Compile', detail: 'Insert both sections into document and verify compilation' },
    { title: 'Review', detail: 'Adversarial review of mathematical accuracy and pedagogical clarity' },
  ]
}

// Phase 1: Read Sources in parallel
phase('Read Sources')

const sources = await parallel([
  () => agent(
    `Read C:\\Users\\Administrator\\.claude\\jobs\\2eb0545d\\tmp\\hoshi1.txt and extract in detail:
1. Section 1 (cyclotome Ẑ(1)) — the three realizations, cyclotomic rigidity isomorphism, the analogy with field extensions
2. Section 2 (local fields) — Ok, Ok×, Gk, the Frobenioid picture, Kummer theory connection
3. Section 3 (Galois cohomology) — H¹, Kummer isomorphism, the Frobenius/Kummer pairing
4. Section 4 (Diophantine setup) — the initial data, q-parameters, deg L, the "49 and 7" analogy
5. Section 5 (coric/rational functions) — the S and S′ distinction
6. Section 6 (poly-morphisms) — Gv, the Galois category, local data

For each section, extract: (a) the key definitions with precise notation, (b) the pedagogical motivation/WHY, (c) the concrete examples and analogies used. Return structured content suitable for adapting into LaTeX.`,
    { label: 'read-hoshi1', schema: {
      type: 'object',
      properties: {
        sections: { type: 'array', items: { type: 'object', properties: {
          section: { type: 'string' },
          definitions: { type: 'string' },
          motivation: { type: 'string' },
          examples: { type: 'string' }
        }, required: ['section', 'definitions', 'motivation', 'examples'] } }
      },
      required: ['sections']
    }}
  ),
  () => agent(
    `Read C:\\Users\\Administrator\\.claude\\jobs\\2eb0545d\\tmp\\hoshi2.txt and extract in detail:
1. Section 1 (initial Θ-data and Hodge theaters) — the full tuple (F̅/F, X_F, l, C̅_K̂, V̅, V̅_mod^bad, ε), each component explained, V_bad vs V_good, the coverings X̅_v and ⁻X_v, Gv, field extensions
2. Section 2 (Frobenius/Kummer correspondence) — the Frobenius picture, the Kummer picture, how they interact
3. Any additional pedagogical content about the Hodge theater construction

Return structured content suitable for adapting into LaTeX. Focus on extracting the MATHEMATICAL DETAILS that are currently missing from the existing document.`,
    { label: 'read-hoshi2', schema: {
      type: 'object',
      properties: {
        sections: { type: 'array', items: { type: 'object', properties: {
          section: { type: 'string' },
          content: { type: 'string' }
        }, required: ['section', 'content'] } }
      },
      required: ['sections']
    }}
  ),
  () => agent(
    `Read "D:\\MATHs\\IUTT\\Inter-universal Teichmuller Theory I.pdf" (use pdftotext if needed, output to C:\\Users\\Administrator\\.claude\\jobs\\2eb0545d\\tmp\\iutt1_section3.txt), focusing on:
1. Section 3 (Definition 3.1: Initial Θ-data) — extract the COMPLETE definition with ALL conditions (a)-(f), every detail about valuations, field extensions, bad/good reduction, SL₂(F_ℓ), ℓ-torsion, etc.
2. Any surrounding explanatory text about WHY these conditions are imposed

This definition is the dangling reference in the current document. We need it IN FULL with all its mathematical precision.`,
    { label: 'read-iutt1-def3.1', schema: {
      type: 'object',
      properties: {
        definition: { type: 'string' },
        conditions: { type: 'array', items: { type: 'object', properties: {
          label: { type: 'string' },
          statement: { type: 'string' },
          explanation: { type: 'string' }
        }, required: ['label', 'statement', 'explanation'] } },
        surrounding_context: { type: 'string' }
      },
      required: ['definition', 'conditions', 'surrounding_context']
    }}
  )
])

log(`Sources extracted: ${sources.filter(Boolean).length}/3 agents returned data`)
return { hoshi1: sources[0], hoshi2: sources[1], iutt1_def31: sources[2] }