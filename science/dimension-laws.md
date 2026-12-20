# Sharp dimension bounds on the power of entanglement assistance

[Model](model.md) · [Entropy comparison](entropy-comparison.md) · [Output constant](quadratic-output.md) · [Matching channels](spectral-optimum.md)

Three counts limit the gain in classical capacity from preshared entanglement. The sender has $`a`$ input dimensions. The channel outputs have a common support of dimension $`b`$ and span a real affine space of dimension $`r`$. The receiver's share of the entanglement is unrestricted.

## Main theorem

Write $`\chi`$ for the one-use Holevo quantity, $`C`$ for the ordinary classical capacity and $`C_E`$ for the entanglement-assisted classical capacity. For every finite-dimensional memoryless channel,

```math
\begin{aligned}
 C_E&\le B\chi\le BC,\\
 B&=\min\{12a-11,\ \kappa r,\ 2(b^2-1)\},\\
 \kappa&=\frac{1}{2\ln2-1}+\frac45\lt3.39 .
\end{aligned}
```

A constant channel has $`r=0`$ and all three rates vanish. For prescribed $`a,b\ge2`$ and $`1\le r\le\min(a^2-1,b^2-1)`$ denote the supremum of the ratio at those exact dimensions by $`G_{a,b,r}`$. Then

```math
\min\{a,r\}\le G_{a,b,r}\le 12\min\{a,r\}.
```

Optimizing over $`r`$ gives order $`\min\{a,b^2-1\}`$ at every aspect ratio. For $`b\ge2`$, let $`G_b`$ be the supremum over unrestricted finite sender dimension, effective output dimension at most $`b`$ and $`C>0`$. Then

```math
\begin{aligned}
 W_b&=2b^2-b-1,\\
 W_b&\le G_b\le W_b+\min\{9(b-1)/16,K_0\}.
\end{aligned}
```

The [positive entropy test](gain-remainder.md) gives this upper bound for an absolute constant $`K_0`$. Its coefficient can also replace $`2(b^2-1)`$ in $`B`$ above, since the proof bounds $`C_E/\chi`$. The [fixed-spectrum construction](spectral-optimum.md#optimizing-over-the-spectrum) and [extension to prescribed affine dimension](spectral-optimum.md#prescribing-the-affine-dimension) give the lower bounds at exact output dimension. Thus $`G_b=2b^2-b+O(1)`$ even within the entanglement-breaking class. The weak-signal optimum is $`W_b`$. The [qubit value](qubit-optimum.md) strictly exceeds $`W_2=5`$. The exact value for each $`b\ge3`$ remains open.

The [rate bound](quadratic-output.md#the-rate-cost-of-approaching-two) also gives a necessary condition for approaching the leading coefficient. For any sequence with $`C>0`$,

```math
\frac{C_E}{b^2C}\to 2
\quad\Longrightarrow\quad
b^2 C\to0,\quad C_E\to0,\quad \chi/C\to1 .
```

This holds even when the sender dimension and the output spectrum vary with $`b`$. Conversely, [every prescribed positive sequence](attainable-rates.md) $`r_b=o(b^{-2})`$ is attainable as $`C=r_b`$ eventually, even with positive partial transpose and input dimension at most $`b^2g_b`$ for any $`g_b\to\infty`$. For measure-and-prepare channels the exact condition tightens to $`r_b=o(b^{-3})`$.

## A linear bound from Schmidt pairs

We use the [entropy comparison](entropy-comparison.md) with $`J`$ the average of the BKM form $`K`$ and the symmetric logarithmic derivative form $`S`$. Use nats and restrict every metric to its reference support.

### The midpoint estimate

For equiprobable states $`M\pm Z`$, the Holevo information is at least $`K_M(Z)/2`$. Indeed, the second derivative of $`\mathrm{Tr}[(M+tZ)\ln(M+tZ)]`$ is $`K_{M+tZ}(Z)`$. Its resolvent integrand is $`\sum_\ell w_\ell^2/(1+tw_\ell)^2`$, with $`w_\ell`$ the eigenvalues of $`(M+sI)^{-1/2}Z(M+sI)^{-1/2}`$ at $`s>0`$. This is convex in $`t`$. Average at $`\pm t`$ and integrate with weight $`1-t`$ on $`[0,1]`$. Continuity handles singular endpoints. The two-block application below is [Nasreddine’s Theorem 3.5, version 1](../references/RELATED_WORK.md#nasreddine2026).

### Dephase once

For a purification with positive Schmidt weights $`p_i`$, $`1\le i\le k`$, set $`T_{ij}=T(|i\rangle\langle j|)`$ and $`\omega_{ij}=\sqrt{p_ip_j}\,T_{ij}`$, the blocks of the reference–output state $`\omega`$. Write $`\delta=\bigoplus_i p_iT_{ii}`$. Positivity makes $`\omega`$ vanish on $`\ker\delta`$. The entropy difference under dephasing gives

```math
 \begin{aligned}I(R:B)_\omega&=\chi(\{p_i,T_{ii}\})+D(\omega\Vert \delta)
 \\ &\le\chi(T)+K_\delta(\omega-\delta).\end{aligned}
```

For $`i\lt j`$, let $`\Omega^{ij},\Delta^{ij}`$ be the corresponding principal compressions of $`\omega,\delta`$ divided by $`s_{ij}=p_i+p_j`$. The eigenbasis of $`\delta`$ can be chosen block by block. Each off-diagonal entry occurs in precisely one pair, and $`K_{sM}(sX)=sK_M(X)`$. Thus

```math
 K_\delta(\omega-\delta)=\sum_{i\lt j}s_{ij}K_{\Delta^{ij}}(\Omega^{ij}-\Delta^{ij}).
```

For example, when $`k=3`$ the three normalized pairs have weights $`p_1+p_2`$, $`p_1+p_3`$, $`p_2+p_3`$. Their sum is two. The use of the quadratic form here is essential. The decomposition has not assumed pairwise additivity of relative entropy.

### Bound one pair

Suppress $`ij`$, put $`q=p_i/s_{ij}`$, $`P=\mathrm{diag}(q,1-q)`$, $`m=(T_{ii}+T_{jj})/2`$, $`z=(T_{ii}-T_{jj})/2`$ and $`X=T_{ij}`$. The two basis inputs and the real and imaginary balanced superpositions give three binary ensembles with displacements $`z,\mathrm{Re}\,X,\mathrm{Im}\,X`$ about $`m`$, using Hermitian parts. The BKM inner product of two Hermitian matrices is real, so the squared norms of these two parts add to the squared norm of $`X`$. The midpoint estimate gives $`K_m(z)\le2\chi`$ and $`K_m(X)\le4\chi`$.

Positivity of the two-by-two block matrix forces the off-diagonal blocks to vanish outside the support of $`m`$. The product-reference identity and the entropy comparison on this support give

```math
\begin{aligned}
 I(R:B)_\Omega
 &\le D(\Omega\Vert P\otimes m)\\
 &\le J_{P\otimes m}(\Omega-P\otimes m)\\
 &\le K_m(z)+K_m(X)\le6\chi .
\end{aligned}
```

For the last step the diagonal blocks contribute $`J_m(z)\le K_m(z)`$. In an eigenbasis of $`m`$, an entry of $`X`$ between eigenvalues $`u,v`$ appears with its adjoint in the two off-diagonal blocks. Its combined weight is at most $`h(u,v)`$ by the [Schmidt-weight inequality for the averaged metric](entropy-comparison.md#schmidt-weights) at $`q,1-q`$.

Flipping the second reference sign takes $`\Omega`$ to $`2\Delta-\Omega`$. These have the same entropy and their binary Holevo information is $`D(\Omega\Vert\Delta)`$. By the dephasing identity this is at most $`I(R:B)_\Omega`$. The midpoint inequality now gives $`K_\Delta(\Omega-\Delta)\le12\chi`$. Every probability occurs in exactly $`k-1`$ pairs, so $`\sum_{i\lt j}s_{ij}=k-1`$. Summing and maximizing by [BSST](../references/RELATED_WORK.md#bsst2002) proves

```math
 I(R:B)_\omega\le[1+12(k-1)]\chi,\qquad
 C_E\le(12a-11)\chi .
```

## The affine bound by an optimized correction

Let $`S`$ be the compact set of outputs and $`\eta=\chi(T)>0`$. By the [Holevo center identity](output_bound.md#the-regularized-holevo-center) take $`\sigma\in S`$ such that $`D(x\Vert \sigma)\le\eta`$ for every $`x\in S`$. This center has full rank on the effective output support. We first prove that some positive semidefinite $`H`$ satisfies

```math
 H\ge x-2\sigma\quad(x\in S),\qquad \mathrm{Tr}\,H\le \tfrac45 r\eta .
```

The factor $`r`$ counts the dimension of $`S-\sigma`$ after taking its real linear span.

### Turn the optimization into a measurement

For finitely many constraints $`x_j`$, minimize $`\mathrm{Tr}\,H`$ over $`H\ge0`$, $`H\ge x_j-2\sigma`$. A large multiple of the identity is strictly feasible. The semidefinite dual therefore has the same value and reads

```math
 \max_{E_j\ge0,\ \sum_j E_j\le I}
       \sum_j\mathrm{Tr}\,E_j(x_j-2\sigma).
```

Complete any such family to a measurement by appending the residual effect. Write

```math
 p_j(x)=\mathrm{Tr}\,E_j x,\qquad q_j=\mathrm{Tr}\,E_j\sigma,\qquad
 m_j=\max_{x\in S}p_j(x)\ge q_j .
```

Discard zero effects, so $`q_j>0`$. Define $`d(u,q)=u\ln(u/q)-u+q`$ with $`0\ln0=0`$. For $`0\le u\le m`$ and $`m\ge q>0`$, Taylor integration gives

```math
 \frac{d(u,q)}{(u-q)^2}
 =\int_0^1\frac{1-s}{q+s(u-q)}\,ds
 \ \ge\ \frac{d(m,q)}{(m-q)^2},
```

with continuous values at equality. Set $`w_j^2=d(m_j,q_j)/(m_j-q_j)^2`$, taking the value $`1/(2q_j)`$ if needed.

### Sum the coordinate bounds only once

The vectors $`v(x)=(w_j(p_j(x)-q_j))_j`$ lie in a real subspace of dimension at most $`r`$, with orthogonal projector $`\Pi`$. Data processing gives

```math
 \Vert v(x)\Vert ^2\le\sum_j d(p_j(x),q_j)\le\eta.
```

For each $`j`$ use an output attaining $`m_j`$. Cauchy–Schwarz applied to $`\Pi e_j`$ gives $`d(m_j,q_j)\le\eta\Vert \Pi e_j\Vert ^2`$. Summing yields $`\sum_jd(m_j,q_j)\le r\eta`$ even though the maximizing output can differ for every coordinate.

For the dual objective, each original summand is at most $`m_j-2q_j`$. Even if some of these numbers are negative we can first bound the sum by $`\sum_j(m_j-2q_j)_+`$, now including the extra outcome.

The scalar variational inequality $`d(m,q)\ge t m-(e^t-1)q`$ at $`t=5/4`$ gives $`d(m,q)\ge(5/4)(m-2q)_+`$ by nonnegativity and $`e^{5/4}\lt 7/2`$. This bounds the dual objective by $`4r\eta/5`$, including when the residual outcome is dropped. The compact set $`\{H\ge0:\mathrm{Tr}\,H\le4r\eta/5\}`$ thus meets every finite collection of the closed constraints. The finite intersection property gives one $`H`$ for all of $`S`$.

### Apply the averaged metric

Put $`F=H/2`$, $`\tau=\sigma+F`$. Then $`x\le2\tau`$. For $`Z=x-\sigma`$, the segment $`\sigma+sZ`$ is at most $`(1+s)\tau`$. [Hessian integration and BKM order comparison](bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) give

```math
\begin{aligned}
 \eta&\ge D(x\Vert\sigma)\\
 &\ge K_\tau(Z)\int_0^1\frac{1-s}{1+s}\,ds\\
 &=(2\ln2-1)K_\tau(Z).
\end{aligned}
```

Use a $`K_\tau`$-orthonormal Hermitian basis of the $`r`$ output directions in the image translated by $`\sigma`$. Every coordinate observable has squared norm at most $`\eta/(2\ln2-1)`$ by testing pure states. With $`\rho=\omega_R`$, [amplification and the reference shift](entropy-comparison.md#output-coordinates) give

```math
\begin{aligned}
 I(R:B)_\omega
 &\le J_{\rho\otimes\tau}(\omega-\rho\otimes\tau)\\
 &\le J_{\rho\otimes\tau}(\omega-\rho\otimes\sigma)
       +2\mathrm{Tr}\,F\\
 &\le \left(\frac{1}{2\ln2-1}+\frac45\right)r\eta .
\end{aligned}
```

Maximizing proves the affine bound. The operational comparison with ordinary capacity uses only $`\chi\le C`$. For commuting outputs, the [event-by-event proof](sharp_examples.md#commuting-outputs-give-a-linear-law) also gives $`C_E\le b\chi`$.

Return to the [output constant](quadratic-output.md) or the [two tracks of the scientific account](README.md).
