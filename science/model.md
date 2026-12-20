# Model and exact claims

[Repository overview](../README.md) · [Main theorem](dimension-laws.md) · [Output bound](quadratic-output.md) · [Examples](examples.md)

## Communication task

A channel $`T:\mathcal L(A)\to\mathcal L(B)`$ is a completely positive trace-preserving linear map between finite-dimensional matrix algebras. Repeated uses are independent, described by $`T^{\otimes n}`$. The task is reliable transmission of classical messages at an asymptotic rate per channel use.

The ordinary classical capacity $`C(T)`$ permits arbitrary block encodings, including entangled signal states across channel uses, and collective decoding. It supplies no prior shared entanglement and no additional communication channel.

The entanglement-assisted classical capacity $`C_E(T)`$ additionally permits unlimited entanglement shared before transmission. Its preparation cost is not charged in this standard capacity model. Local operations are unrestricted; no extra classical or quantum side channel is supplied during communication.

We use natural logarithms and rates in nats in the proofs. Dividing every information quantity by $`\ln2`$ gives rates in bits and leaves all multiplicative factors unchanged. The worked examples use bits explicitly.

For states, write

```math
S(\rho)=-\mathrm{Tr}\rho\ln\rho,
\qquad
D(\rho\Vert\sigma)=
\mathrm{Tr}\rho(\ln\rho-\ln\sigma),
```

with $`D=+\infty`$ when the support of $`\rho`$ is not contained in that of $`\sigma`$. Quantum mutual information is

```math
I(R:B)_\omega
=S(\omega_R)+S(\omega_B)-S(\omega_{RB})
=D(\omega_{RB}\Vert\omega_R\otimes\omega_B).
```

## Two standard capacity facts

The single-use Holevo quantity is

```math
\chi(T)=
\sup_{\{p_x,\rho_x\}}
\left[
S\!\left(\sum_xp_xT(\rho_x)\right)
-\sum_xp_xS(T(\rho_x))
\right],
```

where the supremum is over finite ensembles of input states. The [Holevo–Schumacher–Westmoreland coding theorem](../references/RELATED_WORK.md#holevo1998) applied to blocks makes each block ensemble rate achievable. The Holevo bound and Fano’s inequality give the converse. Thus

```math
\chi(T)\le C(T)=\sup_{n\ge1}\frac{\chi(T^{\otimes n})}{n}.
```

The upper bounds on the gain use $`\chi(T)\le C(T)`$. The [construction for prescribed rates](attainable-rates.md) controls the full supremum.

The [Bennett–Shor–Smolin–Thapliyal theorem](../references/RELATED_WORK.md#bsst2002) gives

```math
C_E(T)=
\max_{\rho_A}
I(R:B)_{(\mathrm{id}_R\otimes T)(\psi_{RA})},
```

where $`\psi_{RA}`$ is any purification of $`\rho_A`$. Thus a bound valid for every pure joint input already covers arbitrary mixed channel inputs and the operational entanglement-assisted capacity. A reference of dimension $`\dim A`$ suffices in this formula.

## Effective output dimension

Write $`a=\dim A`$ for the channel input dimension. Let $`\mathcal S(A)`$ denote the input state space, and define

```math
\mathcal S_T=T(\mathcal S(A)),
\qquad
Q=\mathrm{supp}T(I_A),
\qquad
b=\mathrm{rank}T(I_A).
```

For every state $`\rho`$, positivity and $`\rho\le I_A`$ give $`T(\rho)\le T(I_A)`$. Every output therefore lies on $`Q`$. Conversely, $`T(I_A/\dim A)`$ is positive definite on $`Q`$. We restrict $`B`$ to this common support from now on.

The number $`b`$ counts the system delivered by one channel use. It does not count the receiver's local entanglement register, which remains unrestricted. Inactive output dimensions can be removed; retaining them only weakens the bound.

For any fixed $`\sigma\in\mathcal S_T`$, let

```math
V=\mathrm{span}_{\mathbb R}
\{x-\sigma:x\in\mathcal S_T\},
\qquad
r=\dim_{\mathbb R}V.
```

This is the affine dimension of the output image and is independent of the choice of $`\sigma`$. The elements of $`V`$ are traceless Hermitian operators, so $`r\le b^2-1`$. A channel with $`r=0`$ is a replacer: it outputs one fixed state for every input.

## Uniform output bound

Let $`N=b^2-1`$. For every channel the [output theorem](quadratic-output.md) gives, in nats per use,

```math
C_E\le2\ln(1+N\chi)\le2\ln(1+NC).
```

If rates are in bits, the first inequality reads $`C_E\le2\log_2(1+N\chi\ln 2)`$. In either unit $`C_E\le 2N\chi\le 2NC`$. For $`C=0`$ all three rates vanish.

For $`b\ge2`$, define $`G_b`$ as the supremum of $`C_E/C`$ over $`C\gt0`$, arbitrary finite sender dimension and effective output support dimension at most $`b`$. Put $`W_b=2b^2-b-1`$. The [spectral construction](spectral-optimum.md) and [positive entropy test](gain-remainder.md) give, for an absolute constant $`K_0`$,

```math
 W_b\le G_b\le W_b+\min\{9(b-1)/16,K_0\}.
```

The [exact qubit optimum](qubit-optimum.md) is $`G_2=\ln(4/3)/[(5/3)\ln2-\ln3]`$. For [commuting outputs](sharp_examples.md#commuting-outputs-give-a-linear-law) the supremum is between $`b-1`$ and $`b`$.

For effective dimension exactly $`b`$, prescribe the positive ordinary capacity $`C=r_b`$ for all sufficiently large $`b`$. The [rate thresholds](attainable-rates.md) characterize when $`C_E/(b^2 C)\to2`$. General channels and channels with positive partial transpose require and attain $`r_b=o(b^{-2})`$. Measure-and-prepare channels require and attain $`r_b=o(b^{-3})`$. In each case $`C_E=o(1)`$ and $`b^2g_b`$ input dimensions suffice for any $`g_b\to\infty`$. The [additive loss theorem](rate-loss.md) allows arbitrary finite senders. Within the class defining $`G_b`$, imposing $`C_E/C\ge W_b-D`$ for fixed $`D\gt0`$ gives the [rate scale](rate-loss.md#a-fixed-additive-window) $`\exp[-\Theta_D(b^2\ln^2 b)]`$ for the supremum of each rate.

## Joint-dimension and weak-signal results

The [input and affine bounds](dimension-laws.md) give

```math
\begin{aligned}
 C_E &\le (12a-11)\chi,\\
 C_E &\le \left(\frac1{2\ln2-1}+\frac45\right)r\chi.
\end{aligned}
```

The worst gain for $`a,b\ge2`$ has order $`\min\{a,b^2-1\}`$, uniformly in their ratio. At each feasible prescribed $`r\ge1`$ the order is $`\min\{a,r\}`$. [Measure-and-prepare examples](spectral-optimum.md#prescribing-the-affine-dimension) establish the lower bounds.

For a positive definite output state $`\sigma`$, define the replacer $`R_\sigma(X)=\mathrm{Tr}(X)\sigma`$. A weak signal has the form $`T_t=R_\sigma+tL`$, with a fixed nonconstant affine output perturbation on states. The local ratio first takes $`t\to0`$ at fixed $`a,b,\sigma,L`$. Optimizing that limit over perturbations gives $`\Theta(\min\{a,b^2-1\})`$ for every $`a,b\ge2`$ and each fixed full-rank $`\sigma`$. The required signal size can depend on the dimensions, the spectrum of $`\sigma`$, and the perturbation.

For the maximally mixed replacer, a BSST witness of Schmidt rank $`k`$ has a limiting contribution to the ratio bounded by $`\min\{r,k+1\}`$. The optimized local ratio is exactly $`a+1`$ when $`b\ge a\ge 2`$. When $`r\ge2`$, attaining the exact affine-dimension value $`r`$ requires Schmidt rank at least $`2^{\lfloor r/2\rfloor}`$. This rank is a property of the mutual-information witness in the unlimited-assistance model.

## Finite entanglement assistance near a replacer

In the [finite-budget coding model](finite-entanglement.md#coding-model-and-the-curvature-formula), the shared resources for separate signal letters are pure states with average entanglement entropy at most $`E`$ ebits per use. The decoder can act collectively. For a fixed maximally mixed replacer, the weak-signal gain has a sharp budget order over channels with $`r`$ active output directions and input dimension at least $`r`$. The [entropy-cost theorem](finite-entanglement.md#a-matching-entropy-budget-order) and [exact-equality cost](finite-entanglement.md#exact-saturation-costs-linearly-many-ebits) concern the one-letter rate. General block coding under the same budget has a separate regularized objective.

The [regularized theorem](regularized-assistance.md) allows arbitrary block lengths in the same entropy model. It exchanges the signal limit and the supremum over block lengths and proves the lower bound of $`\lfloor r/2\rfloor`$ ebits per use for exact limiting gain $`r\ge2`$. The [two-sector examples](equal-endpoints.md) have different costs for the same smaller target even though their ordinary and unlimited assisted capacities agree.

## Proof route and interpretation

The [entropy comparison](entropy-comparison.md) upper bounds relative entropy by the average of two quadratic forms. [Estimating the output coordinates](quadratic-output.md) gives the leading constant two. [Pairing reference indices and optimizing the trace correction](dimension-laws.md) gives the two linear bounds. See the [scientific account](README.md) for the reading order and [interpretation](interpretation.md) for open problems.
