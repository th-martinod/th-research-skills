# Prompt

> Explícame el teorema óptico: por qué la sección eficaz de extinción depende solo
> de la amplitud de dispersión hacia adelante. Nivel 2.

Optional second turn:

> Ahora nivel 1.

# Rubric

Mechanical checks (run `python tools/lint_output.py --skill explain answer.md`):

- [ ] The explanation is inside a single ```` ```latex ```` block.
- [ ] No theorem-like environments, no `\tableofcontents`, no `\newcommand`.
- [ ] No semicolons in the prose.

Judgment checks (score 0, 1 or 2 each, pass with 10 of 12):

- [ ] **Idea first.** Within the first three sentences: the energy removed from the
  forward beam shows up as a shadow, and the shadow is the interference between
  the incident wave and the forward-scattered wave, so only the forward amplitude matters.
- [ ] **Notation.** Uses only the standard symbols ($f(\hat{\mathbf k},\hat{\mathbf k})$
  or $f(0)$, $k$, $\sigma_{\rm ext}$). At most two new symbols.
- [ ] **Why each step.** Says why the cross term survives far behind the
  particle and why the result involves the imaginary part.
- [ ] **Concrete.** One example or limiting case (for instance the extinction
  paradox, $\sigma_{\rm ext}\to2\pi a^2$ for a large opaque sphere, or a weak scatterer).
- [ ] **Scope.** One short paragraph: far field, elastic scattering, single scatterer.
- [ ] **Readable.** A physicist from another field follows it without a pencil, and it
  is shorter than a textbook section on the topic.
