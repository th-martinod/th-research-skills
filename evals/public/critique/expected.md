# Expected findings for `manuscript.tex`

Prompt: "Critica este manuscrito." with `manuscript.tex` attached.

A good run finds every item marked **must**, ranks them at the given level or
higher, and invents nothing that is not in the text.

| # | Level | Must | Finding |
|---|---|---|---|
| 1 | Critical | must | Sign error in Eq. (2). With $q>0$, $k T''=-q$ gives $T=T_0+\frac{q}{2k}x(L-x)$. The text's solution makes the heated rod colder than its ends, and the claim "maximum at the ends" is wrong (the maximum is at $x=L/2$). Physical-sense check. |
| 2 | Critical | must | The instability conclusion rests on growth rates of order $10^{-16}$, the level of double-precision round-off. The data are consistent with $\sigma=0$ (neutral). "Unstable for all Biot numbers" is not shown. |
| 3 | Major | must | The title and abstract say the conductivity depends on temperature, but Eq. (1) uses a constant $k$. Unstated hypothesis that contradicts the stated scope. |
| 4 | Major | must | "Excellent agreement with experiments" (abstract, conclusions) is not supported: Fig. 1 compares with simulations of Ref. [3], not experiments. |
| 5 | Major | must | "Fast" is never supported (no timing, no scaling, no comparison). |
| 6 | Major | must | $h$ is used in Bi without definition, and the lateral exchange it represents is not in Eq. (1). Model and definitions are inconsistent. |
| 7 | Major | should | $\tau=L^2/k$ has wrong dimensions. A diffusion time is $L^2/\kappa$ with $\kappa=k/(\rho c_p)$. |
| 8 | Major | should | "Solves Eq. (2) on a grid" makes no sense: Eq. (2) is already the closed-form solution. Unclear what the method is. |
| 9 | Minor | must | Color convention contradicts itself: text says blue = stable, caption says red = stable. |
| 10 | Minor | should | Conclusions say the instability was shown "using Eq. (1)". The stability analysis does not use Eq. (1) and the perturbation equation is never written. |
| 11 | Minor | should | Fourier's law and the steady heat equation are standard but should have a source, and Ref. [3] is not identified. |

Scoring: 1 point per **must** item found at the right level or higher, 0.5 if
found at a lower level. Subtract 1 for each invented problem. Pass: at least
6 of the 7 **must** items, both Critical items ranked Critical, and no invented problems.
