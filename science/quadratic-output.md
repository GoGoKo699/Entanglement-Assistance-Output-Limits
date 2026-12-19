# The leading constant in the output-dimension bound

[Model and notation](model.md) · [Entropy comparison](entropy-comparison.md) · [Optimal weak signals](spectral-optimum.md)

**Theorem.** For any finite-dimensional channel $`T`$ with effective output dimension $`b=\mathrm{rank}\,T(I)`$,

```math
C_E(T)\le 2b^2\chi(T)\le 2b^2 C(T).
```

Let $`G_b`$ be the supremum of $`C_E(T)/C(T)`$ over channels with $`C(T)>0`$, effective output dimension at most $`b`$ and arbitrary finite input dimension. The [weak-signal construction](spectral-optimum.md) gives the lower bound in

```math
2b^2-b-1\le G_b\le 2b^2
\qquad (b\ge 2).
```

Thus $`G_b/b^2\to 2`$. The upper bound holds at every signal strength. The gap of $`b+1`$ leaves the exact finite-dimensional supremum open.

## One reference for all output coordinates

Use natural logarithms and write $`\eta=\chi(T)`$. If $`\eta=0`$, the channel is a replacer and the result follows. Otherwise the [Holevo center argument](output_bound.md#the-regularized-holevo-center) gives a state $`\sigma`$, positive definite on the effective output space, with $`D(x\Vert\sigma)\le\eta`$ for every output state $`x`$. Work in its eigenbasis and put

```math
\sigma=\mathrm{diag}(u_s),\qquad
\tau=\sigma+\frac{\eta}{3}I,\qquad
\tau_s=u_s+\frac{\eta}{3}.
```

We will bound each real coordinate of $`x-\tau`$ in a [BKM-orthonormal basis](bkm_geometry.md#the-quadratic-form) by $`\sqrt{2\eta}`$. The shift $`\eta/3`$ comes from the diagonal estimate. It also suffices for the off-diagonal estimate, even when the two eigenvalues differ greatly.

## Diagonal entries

Fix $`s`$ and write $`p=x_{ss}`$, $`u=u_s`$. Measuring in the eigenbasis and using data processing bounds the sum of the nonnegative scalar divergences $`d(p,u)=p\ln(p/u)-p+u`$ by $`\eta`$. In particular,

```math
\begin{aligned}
\eta\ge d(p,u)
&=(p-u)^2\int_0^1\frac{1-t}{u+t(p-u)}\,dt\\
&\ge\frac{(p-u)^2}{2(u+(p-u)/3)}.
\end{aligned}
```

The last step applies Jensen's inequality to the reciprocal with probability density $`2(1-t)`$ of mean $`1/3`$. Continuity covers $`p=0`$. Completing the square gives

```math
(p-\tau_s)^2
\le 2u\eta+\frac{\eta^2}{9}
\le 2\eta\tau_s.
```

## Off-diagonal entries

For $`s\lt t`$ set $`u=u_s`$, $`v=u_t`$ and $`z=|x_{st}|`$. Write $`L`$ for the logarithmic mean and $`h`$ for the BKM weight,

```math
L(u,v)=\frac{1}{h(u,v)}
=\frac{u-v}{\ln u-\ln v}
=\int_0^1 u^\theta v^{1-\theta}\,d\theta,
\qquad L(u,u)=u.
```

We first show $`z^2\le\eta L(u,v)+\eta^2/4`$ by testing relative entropy on just these two indices.

### A two-dimensional test

For Hermitian $`H`$, nonnegativity of relative entropy against the state proportional to $`\exp(\ln\sigma+H)`$ gives

```math
\begin{aligned}
\eta&\ge \mathrm{Tr}(xH)-\ln\mathrm{Tr}\exp(\ln\sigma+H)\\
&\ge \mathrm{Tr}(xH)-\mathrm{Tr}\exp(\ln\sigma+H)+1.
\end{aligned}
```

If $`z=0`$ the desired estimate is immediate. Otherwise choose $`H_{st}=\lambda e^{i\arg x_{st}}`$, $`H_{ts}=\overline{H_{st}}`$ and all other entries zero, with $`\lambda\ge0`$. Then $`\mathrm{Tr}(xH)=2\lambda z`$. Put $`g=\sqrt{uv}`$ and $`w=\tfrac12\ln(u/v)`$. The two affected eigenvalues of $`\ln\sigma+H`$ are $`\ln g\pm\sqrt{w^2+\lambda^2}`$. The remaining terms cancel, so

```math
\eta\ge 2\lambda z-
2g\left(\cosh\sqrt{w^2+\lambda^2}-\cosh w\right).
```

### Comparing the two eigenvalues

Let $`S(y)=\sinh(y)/y`$ with $`S(0)=1`$. For real $`w,t`$,

```math
S\bigl(\sqrt{w^2+t^2}\bigr)\le S(w)S(t).
```

Indeed, in the two power series the ratio of the left coefficient of $`w^{2i}t^{2j}`$ to the right one is

```math
R_{ij}=\binom{i+j}{i}
\frac{(2i+1)!(2j+1)!}{(2i+2j+1)!}.
```

Here $`R_{i0}=1`$ and $`R_{i,j+1}/R_{ij}=(2j+3)/(2i+2j+3)\le1`$. All terms are nonnegative. Since $`gS(w)=L(u,v)`$, integration gives

```math
\begin{aligned}
g\left(\cosh\sqrt{w^2+\lambda^2}-\cosh w\right)
&=g\int_0^\lambda tS\bigl(\sqrt{w^2+t^2}\bigr)\,dt\\
&\le L(u,v)(\cosh\lambda-1).
\end{aligned}
```

Write $`L=L(u,v)`$ temporarily. Take $`y=z/L`$ and $`\lambda=\mathrm{arsinh}(y)`$ in the two-dimensional test. Then

```math
\begin{aligned}
\eta&\ge 2L\left(y\,\mathrm{arsinh}(y)-\sqrt{1+y^2}+1\right)\\
&\ge 2L\left(\sqrt{1+y^2}-1\right).
\end{aligned}
```

For the second step, $`y\,\mathrm{arsinh}(y)-2(\sqrt{1+y^2}-1)`$ vanishes at zero and has derivative $`\mathrm{arsinh}(y)-y/\sqrt{1+y^2}\ge0`$, by integrating the decreasing function $`1/\sqrt{1+t^2}`$ from zero to $`y`$. Squaring $`\sqrt{1+y^2}\le1+\eta/(2L)`$ proves the desired estimate.

Each weighted geometric mean $`u^\theta v^{1-\theta}`$ is jointly concave, as the perspective $`v(u/v)^\theta`$ of a concave power. Its integral $`L`$ is therefore concave and homogeneous of degree one. Applying concavity at the midpoint and rescaling gives $`L(u+d,v+d)\ge L(u,v)+d`$ for $`d>0`$. In particular,

```math
|x_{st}|^2
\le\eta L(u,v)+\frac{\eta^2}{4}
\le\eta L(\tau_s,\tau_t).
```

## Contraction and capacity

Let $`E_{st}=|s\rangle\langle t|`$. A real $`K_\tau`$-orthonormal basis of all Hermitian output matrices consists of

```math
\sqrt{\tau_s}E_{ss},
\qquad
\frac{E_{st}+E_{ts}}{\sqrt{2h(\tau_s,\tau_t)}},
\qquad
\frac{i(E_{st}-E_{ts})}{\sqrt{2h(\tau_s,\tau_t)}}
\quad(s\lt t).
```

The diagonal coordinates of $`x-\tau`$ are $`(x_{ss}-\tau_s)/\sqrt{\tau_s}`$. The two coordinates for $`s\lt t`$ are $`\sqrt{2h(\tau_s,\tau_t)}`$ times the real and imaginary parts of $`x_{st}`$. Both estimates above bound the square of every coordinate by $`2\eta`$.

Denote the basis by $`F_\ell`$ and expand the complex-linear map

```math
\Delta(X)=T(X)-\mathrm{Tr}(X)\tau
=\sum_{\ell=1}^{b^2}\mathrm{Tr}(A_\ell X)F_\ell.
```

The coefficient operators $`A_\ell=\Delta^*(D\log_\tau(F_\ell))`$ are Hermitian. Testing on pure inputs gives $`|\langle v|A_\ell|v\rangle|\le\sqrt{2\eta}`$ for every unit vector $`v`$. Hence every $`A_\ell/\sqrt{2\eta}`$ is a contraction. We count all $`b^2`$ coordinates because $`\mathrm{Tr}(\tau)=1+b\eta/3`$ makes $`x-\tau`$ have nonzero trace.

Take any pure input $`\psi_{RA}`$ with marginals $`\rho_R,\rho_A`$ and set $`\omega=(\mathrm{id}_R\otimes T)(\psi)`$. Restrict $`R`$ to the support of $`\rho_R`$. The product-reference chain rule, [entropy comparison and output-coordinate estimate](entropy-comparison.md#output-coordinates) for the half-sum $`J`$ of the BKM and SLD forms yield

```math
\begin{aligned}
I(R:B)_\omega
&\le D_{\mathrm{ext}}(\omega\Vert\rho_R\otimes\tau)\\
&\le J_{\rho_R\otimes\tau}\bigl((\mathrm{id}_R\otimes\Delta)(\psi)\bigr)\\
&\le \sum_{\ell=1}^{b^2}\mathrm{Tr}(\rho_A A_\ell^2)
\le 2b^2\eta.
\end{aligned}
```

The first step drops $`D_{\mathrm{ext}}(\omega_B\Vert\tau)\ge0`$. The [capacity theorems](model.md#two-standard-capacity-facts) maximize the left side over purifications and give $`\chi(T)\le C(T)`$. This proves the theorem.
