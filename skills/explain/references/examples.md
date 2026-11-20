# A bad and a good explanation of the same result

Result to explain: *small particles scatter light with an intensity
proportional to $\lambda^{-4}$ (Rayleigh scattering), which is why the sky is blue.*

## Bad (what the rules forbid)

A summary of an explanation that is correct and useless:

> **Section 1. Setting.** Let $\mathcal{E}=\{\mathbf E\in C^2(\mathbb R^3)\}$ and
> define the dyadic Green's function $\overline{\overline{G}}(\mathbf r,\mathbf r')$...
> **Lemma 1.1** (multipole expansion). For $kR\ll1$ ... *Proof.* We expand in
> vector spherical harmonics $\mathbf M_{lm},\mathbf N_{lm}$ ...
> **Proposition 1.2.** The $l=1$ term dominates. **Corollary 1.3.** ...
> **Table 1.** Exact vs approximate results. **Section 4. The same proof with
> the optical theorem.** ...

Why it fails:

- The central idea (an induced dipole radiates like $\omega^4$) appears, if at
  all, on page three.
- It introduces a notation system the reader must learn before learning anything.
- Theorem scaffolding makes it look like a paper and read like one.
- It gives two proofs and a table instead of one explanation.
- Nothing concrete: no number, no picture, no limiting case.

## Good, level 1

```latex
Una partícula mucho más pequeña que la longitud de onda ve un campo eléctrico
casi uniforme que oscila, así que se comporta como un pequeño dipolo que oscila
con la misma frecuencia $\omega$. Un dipolo que oscila irradia como una carga
acelerada, y la aceleración crece como $\omega^2$. La potencia va como el
cuadrado del campo irradiado, es decir como $\omega^4\propto\lambda^{-4}$.
Por eso el azul ($450$~nm) se dispersa unas $(700/450)^4\approx 6$ veces más
que el rojo ($700$~nm), y el cielo, que nos llega dispersado, se ve azul.
```

## Good, level 2

```latex
\paragraph{La idea.} Una partícula pequeña frente a la longitud de onda se
convierte en un dipolo que oscila, y un dipolo que oscila irradia una potencia
proporcional a $\omega^4$. Todo lo demás es ver por qué cada factor está ahí.

\paragraph{1. La partícula ve un campo uniforme.} Si el radio $a$ cumple
$a\ll\lambda$, el campo $E_0\cos\omega t$ casi no cambia a lo ancho de la
partícula. Entonces sus cargas se desplazan todas juntas y la partícula
adquiere un momento dipolar
\[
p(t)=\alpha E_0\cos\omega t ,
\]
donde la polarizabilidad $\alpha$ depende del material y del tamaño
($\alpha\propto a^3$), pero no de $\omega$ mientras estemos lejos de una
resonancia de absorción. Esta es la hipótesis clave.

\paragraph{2. Lo que irradia es la aceleración.} Una carga solo irradia si
acelera, y el campo irradiado es proporcional a esa aceleración. Para el dipolo,
la aceleración es $\ddot p=-\omega^2 p$. Doblar la frecuencia multiplica por
cuatro la amplitud del campo irradiado.

\paragraph{3. La potencia es el cuadrado del campo.} La fórmula de Larmor da,
en promedio,
\[
P=\frac{\mu_0\,\alpha^2E_0^2\,\omega^4}{12\pi c}\propto\frac{1}{\lambda^4}.
\]
El $\omega^4$ es el cuadrado del $\omega^2$ del paso anterior.

\paragraph{Un ejemplo.} Entre el azul ($450$~nm) y el rojo ($700$~nm) la
razón es $(700/450)^4\approx 5.9$. La luz del Sol que no viene en línea recta
hacia nosotros llega dispersada, y en ella domina el azul.

\paragraph{Dónde deja de valer.} Si la partícula no es pequeña (gotas de agua
en una nube, $a\gtrsim\lambda$), distintas partes oscilan con fases distintas y
la dependencia con $\lambda$ casi desaparece: las nubes se ven blancas. Cerca
de una resonancia del material, $\alpha$ depende de $\omega$ y el
$\lambda^{-4}$ se rompe.
```

What makes it good:

- The idea is in the first sentence.
- Only the symbols any physicist already uses ($\omega$, $\lambda$, $p$, $\alpha$, $E_0$).
- Each step says why.
- One number makes it tangible. The scope is a short paragraph with two concrete failures.
