# Critique checklist

Run every pass. For each item, the question is not "is this perfect" but "would
a competent referee or reader object, and would they be right".

Many items below come from real referee reports on papers in fluid mechanics,
rheology and mathematical physics. They are the things referees actually write.

## A. Claims vs evidence

- List the claims in the abstract and conclusions. For each one, find the place
  in the body that establishes it. A claim with no such place is a finding.
- Words that need evidence: "good agreement", "excellent agreement", "fast",
  "efficient", "general", "robust", "first", "novel", "universal", "always",
  "only". If agreement is qualitative, or only in one regime (say, monolayers but
  not 3D, low concentration only), the abstract must say so.
- "Fast" or "efficient" needs a comparison (timing, scaling, or at least an
  argument). "Coarse-grained" is not the same as "fast".
- A comparison with another work that uses different physics (inertia vs Stokes,
  2D vs 3D, finite vs infinite system) supports only what both models share.
- Does the text explain *why* a result happens, or only *that* it happens? A
  result with no mechanism is a common major objection ("physical insight is limited").
- Are numbers in the text the same as in figures and tables?

## B. Hypotheses and scope

- For every equation that is used and not derived: what does it assume (regime,
  linearity, small parameter, symmetry, boundary conditions, dimension)?
- For every model ingredient that is a choice (number of point forces, closure,
  free-energy form, mobility, boundary condition): is the choice justified, and
  is the most natural alternative mentioned? Is it said in which limit the choice
  is equivalent to the more detailed description (for example, far field)?
- Is the domain of validity stated: parameter ranges, geometry, dimensionless
  groups, time scales, "large systems only", "homogeneous state only"?
- Are deterministic results extended to situations with noise, inertia,
  finite size or polydispersity without saying so?
- Does a stability statement say stable against which perturbations, in which
  sense (linear, neutral, asymptotic), and what happens with fluctuations?
- Special parameter values used throughout (for example a radius equal to half
  the separation) can create symmetries that do not hold in general. Are the
  conclusions stated for that value only?

## C. Mathematics

- Re-derive the key equations, especially the ones the conclusions depend on.
  Use a CAS when available.
- Dimensions of every displayed equation. Prefactors (factors of 2, π, 4π, 8π).
- Signs and orientation conventions: right-handed frames, clockwise vs
  counterclockwise, which object is labelled 1 and 2, sign of a projection.
  Check that the text describing a convention matches the equation that
  implements it.
- Quantities that should be invariant (a fixed length, a conserved norm) must
  not be described as changing.
- Interchanges of sums, limits, integrals and derivatives. Reordering a
  conditionally convergent lattice sum changes its value. Ewald or other
  regularizations need their parameters stated.
- Equation references: does "obtained from eqs. (13)" really use (13)?
- Approximations: is the neglected term actually small in the parameter range
  used in the figures?

## D. Physical sense

- Limits: zero and infinite concentration, coupling, size, time. Does the result
  reduce to the known case?
- Symmetry: if the system has a rotation or reflection symmetry, does the result
  respect it? A result that breaks a symmetry of the setup needs an explanation.
- Magnitudes: is the effect of a plausible size? Compare with machine precision.
  A map or curve that oscillates in sign with tiny amplitude may be round-off
  around an exact zero, not "instability". Ask for the magnitude, not just the sign.
- Monotonic trends: does the quantity increase where intuition says it should?
  If not, is the counterintuitive result explained?
- Conservation and the second law: are energy, momentum, mass and entropy
  production consistent?
- Units of fitted parameters: are fitted values physically reasonable (for
  example a fitted solvent viscosity close to the real one)?

## E. Novelty and positioning

- Which are the two or three closest prior works? Does the text say exactly what
  it adds relative to each one (method, regime, dimension, result)?
- Is it said why this particular object, system or configuration is studied? If
  it comes from an observation in prior work, that work must be cited for it.
- Are prior results that agree or disagree with the new ones discussed?

## F. Definitions and notation

- Every symbol defined at first use, in the main text and again in the
  supplement if the supplement is meant to be read alone.
- A quantity defined only in a figure caption, or only implicitly through an
  equation, is a finding.
- The same symbol used for two things (an angle and a cutoff parameter), or two
  symbols for the same thing.
- A central quantity given as a formula must also be explained: what it
  measures and how it relates to the physical question (for example, how a
  velocity difference relates to a rotation and hence to stability).

## G. Citations

- Standard equations (governing equations, Green's functions, Fourier
  representations, summation methods, closures, classical theorems) need a
  source where they are introduced, even if they are textbook material.
- Methods, algorithms, solvers, software and their parameters need a source.
- Data and parameter values need the source where they were measured.
- Statements of the form "it has been shown that X" must cite a work that shows X.
- If the reference-audit skill is available, recommend running it for a full check.

## H. Figures and tables

- Every arrow, symbol, line style and color is labelled or explained in the caption.
- Labels readable at print size. Panels labelled.
- The caption convention (for example "blue = stable") matches what the text says
  about the figure.
- Axes have quantities and units. Normalizations are stated.
- A schematic of the model is often requested by referees when the model is
  geometric. Is there one, and does it show the conventions (angles, signs, frames)?

## I. Internal consistency

- Abstract vs conclusions vs body: same claims, same strength.
- Main text vs supplement: same notation, same equation, same parameter values.
- Text vs figure: the trend described is the one shown.

## J. Language

- Technical terms used in their technical meaning (for example "swarm" implies
  self-assembled, mobile agents, "crystal" implies a fixed lattice,
  "stable" has a precise meaning).
- Typos, especially in the title, abstract, captions and recurring technical words.
- Wrong or missing cross-references.
