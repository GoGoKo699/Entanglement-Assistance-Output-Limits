# Appendix — An integral proof of the entropy comparison

[Main proof](entropy-comparison.md#relative-entropy-comparison) · [BKM geometry](bkm_geometry.md)

We give a second proof of [Theorem 1](entropy-comparison.md#relative-entropy-comparison) using spectral projections. It isolates the excess above half the BKM form and bounds it by half the SLD form. With $`P,\tau\ge0`$ and $`\mathrm{supp}(P)\subseteq\mathrm{supp}(\tau)`$, work on the support of $`\tau`$. Set $`X=P-\tau`$. Our goal is

```math
D_{\mathrm{ext}}(P\Vert\tau)-\tfrac12 K_\tau(X)
\le\tfrac12 S_\tau(X).
```

Use the [metric definitions](entropy-comparison.md#the-two-metrics) and natural logarithms. No trace normalization is needed.

## Variational formula

Let $`\Phi_\tau(Y)=(\tau Y+Y\tau)/2`$. The map associated to $`S_\tau`$ is $`\Phi_\tau^{-1}`$. For Hermitian $`X`$, completing a square gives

```math
\begin{aligned}
S_\tau(X)
&=\mathrm{Tr}\bigl[X\Phi_\tau^{-1}(X)\bigr]\\
&=\max_{Y=Y^\dagger}
 \bigl\{-2\mathrm{Tr}(XY)-\mathrm{Tr}(\tau Y^2)\bigr\}.
\end{aligned}
```

Indeed $`\mathrm{Tr}[Y\Phi_\tau(Y)]=\mathrm{Tr}(\tau Y^2)`$, and the maximum occurs at $`Y=-\Phi_\tau^{-1}(X)`$.

## A scalar remainder inside a trace

For $`0\le u\lt 1`$ put $`P_u=\tau+uX`$. The second derivative of $`\mathrm{Tr}(P_u\ln P_u)`$ is $`K_{P_u}(X)`$, by differentiation of the logarithm using its resolvent integral. Taylor's formula gives

```math
D_{\mathrm{ext}}(P\Vert\tau)
=\int_0^1(1-u)K_{P_u}(X)\,du.
```

For singular $`P`$, apply Taylor's formula up to $`v\lt 1`$ with weight $`(v-u)_+`$ and let $`v\uparrow1`$. The entropy is continuous at the endpoint and the nonnegative integrands increase to the displayed integrand.

For $`s>0`$ define $`W_s=(\tau+sI)^{-1/2}X(\tau+sI)^{-1/2}`$. Since $`P+sI>0`$, every eigenvalue $`w`$ of $`W_s`$ exceeds $`-1`$. The factorization

```math
P_u+sI=(\tau+sI)^{1/2}(I+uW_s)(\tau+sI)^{1/2}
```

and cyclicity of trace give

```math
\begin{aligned}
K_{P_u}(X)
&=\int_0^\infty
  \mathrm{Tr}\bigl[((P_u+sI)^{-1}X)^2\bigr]\,ds\\
&=\int_0^\infty \sum_{w\in\mathrm{spec}(W_s)}
  \frac{w^2}{(1+uw)^2}\,ds .
\end{aligned}
```

Eigenvalues are counted with multiplicity. Integrate first in $`u`$ by Tonelli's theorem. The integral of $`(1-u)w^2/(1+uw)^2`$ on $`[0,1]`$ is $`w-\ln(1+w)`$. At $`u=0`$, the metric formula also gives $`K_\tau(X)=\int_0^\infty\mathrm{Tr}(W_s^2)\,ds`$. Both integrals are finite. Subtracting half the latter leaves the scalar remainder

```math
\begin{aligned}
g(w)&=w-\ln(1+w)-w^2/2,\\
g'(w)&=-w^2/(1+w).
\end{aligned}
```

Thus $`g(w)\le0`$ for $`w\ge0`$, while $`g(-v)=\int_0^v t^2/(1-t)\,dt`$ for $`0\lt v\lt 1`$.

## Integrating the negative eigenvalues

For $`0\lt t\lt 1`$, Sylvester's law of inertia gives

```math
\#\{w\in\mathrm{spec}(W_s):w\lt -t\}
=\#\{\lambda\in\mathrm{spec}(-X-t\tau):\lambda>ts\}.
```

Indeed $`-W_s-tI`$ is congruent to $`-X-t\tau-tsI`$. The integral of this count over $`s>0`$ is $`\mathrm{Tr}[(-X-t\tau)_+]/t`$, where $`H_+`$ denotes the positive part of a Hermitian matrix. Discarding the nonpositive terms and applying Tonelli's theorem to the remaining terms gives

```math
\begin{aligned}
&D_{\mathrm{ext}}(P\Vert\tau)-\tfrac12 K_\tau(X)\\
&\qquad\le\int_0^1\frac{t}{1-t}
  \mathrm{Tr}\bigl[(-X-t\tau)_+\bigr]\,dt.
\end{aligned}
```

For related integral representations and bounds involving positive parts, see [Frenkel](../references/RELATED_WORK.md#frenkel2023), [Hirche–Tomamichel](../references/RELATED_WORK.md#hirche2024) and [Beigi–Hirche–Tomamichel](../references/RELATED_WORK.md#beigi2025).

## A single test matrix for the integral

Let $`E_t`$ be the spectral projection of $`-X-t\tau`$ onto its strictly positive eigenvalues. Fix $`0\lt c\lt 1`$ and define

```math
A=2\int_0^c t E_t\,dt,
\qquad
B=\int_0^c\frac{t}{1-t}E_t\,dt .
```

The cutoff keeps both matrix integrals finite even if $`P`$ is singular. Since $`-X-t\tau=(1-t)\tau-P`$, the truncated scalar integral is

```math
\begin{aligned}
R_c&=\int_0^c\frac{t}{1-t}
  \mathrm{Tr}\bigl[(-X-t\tau)_+\bigr]\,dt\\
&=\tfrac12\mathrm{Tr}(\tau A)-\mathrm{Tr}(PB).
\end{aligned}
```

We have $`0\le A\le c^2I`$. For every vector $`v`$, Cauchy–Schwarz gives

```math
\begin{aligned}
\Vert Av\Vert^2
&\le 4\int_0^c(1-t)\,dt
        \int_0^c\frac{t^2}{1-t}\Vert E_tv\Vert^2\,dt\\
&\le \langle v,(2B-A)v\rangle .
\end{aligned}
```

The last step uses $`E_t^2=E_t`$ and $`\int_0^c(1-t)\,dt\le1/2`$. Thus $`B\ge(A+A^2)/2`$, with no commutativity assumption on the projections.

Take $`Y=I-\sqrt{I-A}`$. Functional calculus gives $`0\le Y\le A`$, $`Y^2\le A^2`$ and $`A=2Y-Y^2`$. It follows that

```math
Y=(A+Y^2)/2\le(A+A^2)/2\le B .
```

By positivity of $`P`$ and the SLD variational formula,

```math
\begin{aligned}
R_c
&\le\tfrac12\mathrm{Tr}(\tau A)-\mathrm{Tr}(PY)\\
&=-\mathrm{Tr}(XY)-\tfrac12\mathrm{Tr}(\tau Y^2)\\
&\le\tfrac12 S_\tau(X).
\end{aligned}
```

Only the nonnegative scalar integral $`R_c`$ needs to converge as $`c\uparrow1`$. Monotone convergence gives the same bound on the full integral, proving Theorem 1. $`\square`$

[Return to the logarithmic bound](entropy-comparison.md#normalized-states-and-the-logarithmic-bound)
