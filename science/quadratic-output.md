# How the output dimension limits both gain and rate

[Model and notation](model.md) · [Entropy comparison](entropy-comparison.md) · [Matching channels](spectral-optimum.md)

**Theorem.** For a finite-dimensional memoryless channel $`T`$, write $`b=\mathrm{rank}\,T(I)`$ and $`N=b^2-1`$. In **nats per use**,

```math
\begin{aligned}
C_E(T)&\le 2\ln(1+N\chi(T))\\
      &\le 2\ln(1+N C(T))\le 2N C(T).
\end{aligned}
```

In particular $`C_E\le 2N\chi`$. This estimate controls both the gain and the absolute rates. It already recovers the leading coefficient two with the [spectral construction](spectral-optimum.md#optimizing-over-the-spectrum). Keeping an additional positivity constraint [sharpens the gain bound](gain-remainder.md) to $`2b^2-b+O(1)`$. The logarithm here gives the [necessary rate condition](#the-rate-cost-of-approaching-two) for reaching the leading coefficient.

## One reference for all output coordinates

Set $`\eta=\chi(T)`$. At $`\eta=0`$ the channel is a replacer, which includes $`b=1`$. Otherwise $`b\ge2`$. Purify a reference–output state $`\omega_{RB}`$ by $`E`$. Subadditivity gives $`S(R)=S(BE)\le S(B)+S(E)`$ and $`S(E)=S(RB)`$. Hence $`I(R:B)\le2S(B)\le2\ln b`$. If $`\eta\ge1/(b+1)`$, then $`1+N\eta\ge b`$, proving the theorem by the [assisted capacity formula](model.md#two-standard-capacity-facts).

Assume henceforth $`0\lt\eta\lt1/(b+1)`$. The [Holevo center](output_bound.md#the-regularized-holevo-center) is a state $`\sigma`$, faithful on the effective output space, with $`D(x\Vert\sigma)\le\eta`$ for every output $`x`$. In its eigenbasis put

```math
\begin{aligned}
\sigma&=\mathrm{diag}(u_s), & k&=\eta/3,\qquad c=1-2k,\\
\tau&=c\sigma+kI, & \tau_s&=u_s+k(1-2u_s),\\
\mathrm{Tr}\,\tau&=1+d, & d&=(b-2)k.
\end{aligned}
```

The diagonal estimate below explains this shift. Each $`u_s`$ lies in $`(0,1)`$, and $`0\lt k\lt1/9`$. We keep $`\tau`$ unnormalized until we have bounded the joint quadratic form.

## Diagonal entries

Fix $`s`$ and write $`p=x_{ss}`$, $`u=u_s`$ and $`\Delta=p-u`$. Measure the projector onto level $`s`$ and its complement. By data processing and Taylor integration for both outcomes,

```math
\begin{aligned}
\eta&\ge D_{\mathrm{Ber}}(p\Vert u)\\
&=\Delta^2\int_0^1(1-t)
 \left(\frac{1}{u+t\Delta}+\frac{1}{1-u-t\Delta}\right)dt\\
&\ge\frac{\Delta^2}{2(u+\Delta/3)(1-u-\Delta/3)} .
\end{aligned}
```

For the last step apply Jensen's inequality to each reciprocal with density $`2(1-t)`$, whose mean is $`1/3`$. Continuity covers $`p=0,1`$. Multiply through and complete the square about $`\tau_s`$.

```math
\begin{aligned}
(p-\tau_s)^2
&\le 2\eta u(1-u)+k^2(1-2u)^2-\tfrac{2\eta}{9}\Delta^2\\
&\le 2\eta\tau_s(1-\tau_s).
\end{aligned}
```

Indeed, $`\tau_s(1-\tau_s)=u(1-u)+k(1-k)(1-2u)^2`$ and $`k^2\le2\eta k(1-k)`$. Keeping the complementary outcome produces the factor $`1-\tau_s`$. After summation it saves one diagonal direction.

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

The weighted geometric mean $`u^\theta v^{1-\theta}`$ is jointly concave for $`0\le\theta\le1`$, as the perspective $`v(u/v)^\theta`$ of a concave power. Its integral $`L`$ is concave and homogeneous of degree one, hence superadditive by applying concavity at the midpoint. Since $`k=\eta/3\ge c\eta/4`$,

```math
\begin{aligned}
L(\tau_s,\tau_t)&\ge cL(u,v)+k\ge c(L(u,v)+\eta/4),\\
|x_{st}|^2&\le(\eta/c)L(\tau_s,\tau_t).
\end{aligned}
```

## Sum the coordinate bounds

Let $`E_{st}=|s\rangle\langle t|`$. A real $`K_\tau`$-orthonormal basis of all Hermitian output matrices consists of

```math
\sqrt{\tau_s}E_{ss},
\qquad
\frac{E_{st}+E_{ts}}{\sqrt{2h(\tau_s,\tau_t)}},
\qquad
\frac{i(E_{st}-E_{ts})}{\sqrt{2h(\tau_s,\tau_t)}}
\quad(s\lt t).
```

The diagonal coordinates of $`x-\tau`$ are $`(x_{ss}-\tau_s)/\sqrt{\tau_s}`$. The two coordinates for $`s\lt t`$ are $`\sqrt{2h(\tau_s,\tau_t)}`$ times the real and imaginary parts of $`x_{st}`$. Thus the squared bounds are $`2\eta(1-\tau_s)`$ for each diagonal coordinate and $`2\eta/c`$ for each off-diagonal coordinate.

Denote the basis by $`F_\ell`$ and write the [coordinate expansion](output_bound.md#complete-amplification-through-output-coordinates)

```math
T(X)-\mathrm{Tr}(X)\tau
=\sum_{\ell=1}^{b^2}\mathrm{Tr}(A_\ell X)F_\ell .
```

Each $`A_\ell`$ is Hermitian. Testing the corresponding coordinate on pure inputs bounds $`\Vert A_\ell\Vert_\infty^2`$ by its squared bound above. There are $`b`$ diagonal coordinates and $`b(b-1)`$ off-diagonal coordinates, so

```math
\begin{aligned}
\sum_\ell\Vert A_\ell\Vert_\infty^2
&\le 2\eta(b-1-d)+\frac{2\eta}{c}b(b-1)\\
&\le \frac{2N\eta}{c}.
\end{aligned}
```

Here $`\sum_s(1-\tau_s)=b-1-d`$ and $`0\lt c\le1`$. For any input purification $`\psi_{RA}`$, set $`\omega=(\mathrm{id}_R\otimes T)(\psi)`$ and $`Q=\rho_R\otimes\tau`$ on the reference Schmidt support. The [averaged metric estimate](entropy-comparison.md#output-coordinates) now gives

```math
J_Q(\omega-Q)\le\sum_\ell\Vert A_\ell\Vert_\infty^2
\le 2N\eta/c .
```

## Normalize before taking the logarithm

Write $`\widehat Q=Q/(1+d)`$. The inner product for $`J_Q`$ pairs $`Q`$ with a Hermitian matrix by taking its trace. Thus $`J_Q(Q)=1+d`$ and the pairing with $`\omega`$ is one. By inverse scaling of the metric,

```math
\begin{aligned}
J_{\widehat Q}(\omega-\widehat Q)
&=(1+d)J_Q(\omega)-1\\
&=(1+d)J_Q(\omega-Q)-d^2 .
\end{aligned}
```

The [product-reference identity](output_bound.md#from-the-quadratic-bound-to-capacities) and the [logarithmic entropy bound](entropy-comparison.md#normalized-states-and-the-logarithmic-bound) give

```math
\begin{aligned}
I(R:B)_\omega
&\le D(\omega\Vert\widehat Q)\\
&\le\ln\!\left(1+J_{\widehat Q}(\omega-\widehat Q)\right)\\
&\le\ln\!\left(1+2N\eta\frac{1+d}{c}-d^2\right)\\
&\le 2\ln(1+N\eta).
\end{aligned}
```

For the last inequality, $`(1+d)/c=1+b\eta/(3-2\eta)\le1+N\eta/2`$ since $`\eta\lt1/(b+1)`$ and $`b\le N`$. Maximizing over purifications gives the claim. The passage to ordinary capacity uses only $`\chi\le C`$. $`\square`$

## The rate cost of approaching two

Consider any sequence of channels with $`C>0`$, and write $`b`$ for the output support dimension at each step. Define

```math
y=b^2 C,\qquad \delta=2-\frac{C_E}{b^2 C}.
```

The theorem gives $`\delta\ge2/b^2`$. It also implies

```math
\frac{C_E}{b^2C}\le\frac{2\ln(1+y)}{y}
\le 2-\frac{y}{1+y},
```

because $`y-\ln(1+y)=\int_0^y t/(1+t)\,dt\ge y^2/[2(1+y)]`$. Thus whenever $`\delta\lt1`$,

```math
b^2 C\le\frac{\delta}{1-\delta},
\qquad
C_E\le\frac{(2-\delta)\delta}{1-\delta}.
```

**Corollary.** If $`C_E/(b^2 C)\to2`$, then $`b\to\infty`$, $`C=o(b^{-2})`$ and $`C_E\to0`$. Also $`\chi/C\to1`$ since $`1-\delta/2\le\chi/C\le1`$. This applies regardless of how the channels are constructed.

The [geometric spectra](spectral-optimum.md#reaching-the-leading-coefficient-two) realize the limiting coefficient with even smaller rates. The [prescribed-rate construction](attainable-rates.md) attains every positive sequence $`C=o(b^{-2})`$ even for channels with positive partial transpose and input dimension at most $`b^2g_b`$ for any $`g_b\to\infty`$. The [finite checks](../verification/check_rate.py) test normalization, the signal regimes and the deficit estimate.
