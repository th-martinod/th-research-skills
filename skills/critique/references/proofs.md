# Checking a proof or derivation line by line

Use this in addition to the main checklist when the text is a proof, a
derivation or a mathematical argument.

## Before reading the proof

1. Write the statement in full: hypotheses, quantifiers, conclusion.
2. Ask what the statement would mean in a simple special case. If it is false
   there, stop: the statement is wrong or a hypothesis is missing.
3. Identify which hypotheses should be needed. If the proof never uses one of
   them, either the hypothesis is superfluous or the proof has a gap.

## For every step

- **Justification.** What justifies this step: a definition, a previous
  result, a cited theorem, algebra? A step with no justification is a finding
  unless it is genuinely routine.
- **Hypotheses of cited results.** When a theorem is invoked (dominated
  convergence, Fubini, implicit function theorem, a maximum principle), check
  that its hypotheses hold here.
- **Quantifiers.** "For all" vs "there exists", uniformity in parameters, order
  of quantifiers (∀ε ∃δ vs ∃δ ∀ε).
- **Limits and sums.** Interchanges of limit and sum, derivative and integral,
  reordering of series. Absolute vs conditional convergence.
- **Division and domains.** Division by something that can vanish, logarithms
  and square roots of things that can be negative, functions evaluated at a
  singularity (a Green's function at its own source point).
- **Equality vs approximation.** A "≃" that becomes "=" later, or an
  approximation used outside its regime.
- **Index and sign bookkeeping.** Relabelling of indices in a sum, sign changes
  under reflection or rotation, orientation of frames.
- **Circularity.** The conclusion, or something equivalent to it, used as a step.
- **Edge cases.** Boundary of the parameter domain, degenerate configurations,
  points fixed by a symmetry.

## After the proof

- Does the proof show exactly the statement, or something weaker or different?
- Is every hypothesis used? Is any hypothesis stronger than needed?
- Is there a numerical or symbolic check that would catch an error cheaply?
  If yes and it is not reported, recommend it, and run it if tools allow.
- Separate clearly in the report: steps that are wrong, steps that are
  unjustified but probably right, and steps that are right.
