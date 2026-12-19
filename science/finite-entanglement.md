# Classical communication with a finite entanglement budget

[Scientific account](README.md) · [Weak-signal geometry](joint-dimensions.md#the-weak-signal-capacity-ratio) · [Finite checks](../verification/README.md#finite-entanglement-checks)

Near a maximally mixed replacer with $`r\ge2`$ active output directions, a one-letter gain of order $`r`$ requires at least order $`\log_2(r+1)`$ ebits per use. With $`a\ge r`$ input dimensions some channel directions achieve that order at this budget. Other directions can cost more. Exact limiting gain $`r`$ requires at least $`\lfloor r/2\rfloor`$ ebits per use.

For the companion results, the [regularized proof](regularized-assistance.md) extends the exact threshold to arbitrary blocks. The [equal-endpoint construction](equal-endpoints.md) compares two budgets for a smaller common target.

## Coding model and the curvature formula

Consider $`T_t(X)=\mathrm{Tr}(X)u+tL(X)`$ with $`u=I_b/b`$ and a fixed Hermiticity-preserving, trace-annihilating $`L`$. The affine dimension of $`L(\rho)`$ over input states is $`r\ge2`$. Take $`t\to0`$ at fixed input dimension, output dimension, perturbation, and budget. The [measure-and-prepare realization](joint-dimensions.md#the-weak-signal-capacity-ratio) is physical and entanglement breaking for sufficiently small $`|t|`$. The ordinary capacity $`C(T_t)`$ thus equals its Holevo capacity.

Let $`C^{(1)}_E(T_t)`$ denote [Shor's one-letter rate](../references/RELATED_WORK.md#shor2004) with mean consumption at most $`E`$ ebits per use. Each letter has input marginal $`\rho_x`$, probability $`q_x`$, and shared pure state $`\psi_x`$ purifying $`\rho_x`$. The decoder may measure collectively. The rate and budget are

```math
\begin{aligned}
C^{(1)}_E(T_t)&=\sup_{\{q_x,\rho_x\}}
\left[S(\overline\omega_B)-\sum_x q_x\bigl(S(\omega^x_{RB})-S(\rho_x)\bigr)\right],\\
\omega^x_{RB}&=(\mathrm{id}\otimes T_t)(\psi_x),\qquad
\overline\omega_B=\sum_x q_x\omega_B^x,\qquad
\sum_x q_x S(\rho_x)\le E\ln 2 .
\end{aligned}
```

Here $`S`$ and the rate use natural logarithms. The budget in ebits charges the entropy of each supplied purification, including the consumption on rarely drawn letters. Schmidt rank is a separate quantity. General block encoding with the same average budget uses the regularized version of this formula. The prior pages' $`C_E(T)`$ with no superscript denotes the unlimited entanglement-assisted capacity.

Let $`c`$ and $`R>0`$ be the center and radius of the minimum ball enclosing $`L(\rho)`$ in the BKM metric at $`u`$. For orthonormal BKM directions $`F_j`$, use observables $`A_j`$ normalized by $`R`$:

```math
L(X)-\mathrm{Tr}(X)c=R\sum_{j=1}^r\mathrm{Tr}(A_jX)F_j,\qquad
\Bigl\lVert\sum_j z_j A_j\Bigr\rVert_\infty\le\lVert z\rVert_2
\quad(z\in\mathbb R^r).
```

Write $`v(\rho)_j=\mathrm{Tr}(A_j\rho)`$. For positive Schmidt weights $`p_i`$ of $`\rho`$ and the corresponding input basis, put

```math
\begin{aligned}
B_{ij}&=\sum_{\ell=1}^r |\langle i|A_\ell|j\rangle|^2,\\
w(p,q)&=pq\frac{\ln p-\ln q}{p-q},\qquad w(p,p)=p,\\
\mathcal B(\rho)&=\sum_{i,j} w(p_i,p_j)B_{ij}.
\end{aligned}
```

Set $`s_t=u+tc`$. Expanding the logarithms shows that the objective is the average of $`D(\omega^x_{RB}\Vert\rho^x_R\otimes s_t)`$ minus $`D(\overline\omega_B\Vert s_t)`$. In each joint term, conjugating its perturbation by $`(\rho_R^x)^{-1/2}\otimes u^{-1/2}`$ on the support gives a compression of the fixed normalized Choi matrix of $`L`$. Together with the analogous bound on the reference, this sandwiches the integration segment between scalar multiples $`1\pm O(|t|)`$ of $`\rho^x_R\otimes u`$. The entropy integral therefore gives a Taylor error uniform in the ensemble, including Schmidt weights tending to zero. The joint BKM weight is $`w`$. The output-mean BKM norm squared is $`R^2\lVert\sum_x q_x v(\rho_x)\rVert_2^2`$. The ordinary rate has coefficient $`R^2/2`$ by the [minimum-ball variance identity](joint-dimensions.md#the-weak-signal-capacity-ratio). Hence

```math
\lim_{t\to0}\frac{C^{(1)}_E(T_t)}{C(T_t)}
=\sup_{\{q_x,\rho_x\}:\,\sum_x q_x S(\rho_x)\le E\ln 2}
\left[\sum_x q_x\mathcal B(\rho_x)-\Bigl\lVert\sum_x q_xv(\rho_x)\Bigr\rVert_2^2\right].
```

## A matching entropy-budget order

The radius bound gives $`B_{ii}\le1`$ and $`B_{ij}\le2`$ for $`i\ne j`$. For the latter, separately pair the real and imaginary parts of the vector of matrix elements with real unit vectors $`z`$. Each pairing has absolute value at most $`\lVert\sum_\ell z_\ell A_\ell\rVert_\infty`$. Each row sum is at most $`r`$, because

```math
\sum_jB_{ij}\le\sum_{\ell=1}^r \langle i|A_\ell^2|i\rangle\le r.
```

Order the positive weights $`p_1\ge p_2\ge\cdots`$ and set $`K=\lfloor\sqrt r\rfloor`$. For $`p\ge q>0`$,

```math
w(p,q)\le q\bigl(1+\ln(p/q)\bigr),\qquad
w(p,q)\le (p+q)/2.
```

The first bound follows from $`\ln x\le x-1`$ with $`x=p/q`$. The second integrates the weighted harmonic–arithmetic mean inequality. The diagonal sum is at most one. In the off-diagonal sum with $`i\lt j`$ and $`i\le K`$, each $`p_j\le1/2`$ is counted at most $`K`$ times. Including the transpose entries bounds this contribution by $`4K(1+1/\ln2)S(\rho)`$. Terms with both indices above $`K`$ contribute at most $`r\sum_{j>K}p_j\le r S(\rho)/\ln(K+1)`$, using $`p_j\le1/(K+1)`$. Combining these estimates with the whole-form row-sum bound gives

```math
\mathcal B(\rho)\le
\min\left\{r,\ 1+\left[4K(1+1/\ln 2)+\frac{r}{\ln(K+1)}\right]S(\rho)\right\}.
```

The same bound applies after averaging, with $`S(\rho)`$ replaced by $`E\ln 2`$ and the nonnegative output-mean term dropped. In particular, the coefficient is at most $`\min\{r,1+O(rE/\log_2(r+1))\}`$.

For $`a\ge r`$ and $`r\le b^2-1`$, use the [Gaussian witness](joint-dimensions.md#order-optimal-examples-with-smaller-inputs) on an $`r`$-dimensional input subspace. Zero extension of its traceless observables leaves the convex image and radius unchanged. A maximally entangled state on the subspace charges $`\log_2 r`$ ebits and attains a coefficient of at least $`r/384`$. Schedule this code for a known fraction $`\min\{1,E/\log_2 r\}`$ of uses and use an optimal unassisted code for the rest. The better of this schedule and the unassisted code proves that the supremum over such channels has order

```math
\Theta\!\left(1+r\min\left\{1,\frac{E}{\log_2(r+1)}\right\}\right).
```

The order constants are independent of $`r,a,b,E`$. For $`r=b^2-1`$ this yields the $`\Theta(\log b)`$ budget threshold for order-$`b^2`$ gain. The ordinary and assisted rates in the ratio both vanish quadratically in the signal.

## Exact saturation costs linearly many ebits

An ensemble reaches coefficient $`r`$ only if every positive-probability letter has $`\mathcal B(\rho)=r`$ and the ensemble's mean output is centered. Let $`P`$ be the Schmidt support of a letter. Equality in $`\mathcal B(\rho)\le\sum_j\mathrm{Tr}[\rho(PA_jP)^2]\le r`$ makes every $`PA_jP`$ a Hermitian unitary on the support. Equality in the harmonic–arithmetic bound forces the compressed generators to preserve every eigenspace of $`\rho`$. Distinct positive eigenvalues give a strict inequality if a matrix element connects them.

The radius bound also gives $`\Vert PA_iP\pm PA_jP\Vert_\infty\le\sqrt 2`$ for $`i\ne j`$. Squaring both signs proves anticommutation. The [Clifford dimension argument](joint-dimensions.md#exact-saturation-of-the-output-rank-coefficient) applies on every positive eigenspace of $`\rho`$. Each has dimension at least $`2^{\lfloor r/2\rfloor}`$, so no eigenvalue exceeds $`2^{-\lfloor r/2\rfloor}`$. The entropy is therefore at least $`\lfloor r/2\rfloor`$ ebits. The finite-ensemble optimization has a maximizer at fixed dimensions. Its functions of input states are continuous even at rank loss by the uniform Taylor estimate and the continuous choice of a canonical purification. The convex hull of their moments is compact and every moment vector has a finite ensemble representative.

A minimal Clifford representation and a maximally entangled state on it attain coefficient $`r`$ at exactly this entropy when the input has dimension at least $`2^{\lfloor r/2\rfloor}`$. The traceless Clifford directions can be extended by zero on any unused input dimensions. The affine dimension stays $`r`$ and the output marginal of the chosen state is centered. The order-$`r`$ Gaussian construction needs input dimension only $`r`$.

## A rank-two Clifford benchmark

For $`r\ge3`$ use the ordered tensor-Pauli generators in the [Clifford construction](sharp_examples.md#a-channel-whose-output-fills-a-euclidean-ball). Vary the first input qubit and fix the second physical qubit in the $`+1`$ eigenstate of Pauli $`X`$. The first three generators compress to Pauli $`X,Y,Z`$. Every other generator compresses to zero. For Schmidt weights $`p,1-p`$, the diagonal contribution is one and the two off-diagonal entries give $`4w(p,1-p)`$. The Pauli orbit of the input marginal has centered mean and retains the Schmidt entropy and coefficient. For this fixed spectrum the coefficient

```math
G_2(p)=1+4p(1-p)\frac{\ln((1-p)/p)}{1-2p}
```

is optimal over rank-two ensembles with that spectrum by the diagonal and off-diagonal bounds. Its continuous value at $`p=1/2`$ is three. Allowing different rank-two spectra gives the upper concave envelope as a function of binary entropy. As $`p\downarrow0`$, the slope $`(G_2(p)-1)/h_2(p)`$ tends to $`4\ln 2`$. This exceeds the slope $`(r-1)/\lfloor r/2\rfloor\le2`$ of time-sharing between the unassisted and full-coefficient endpoints.

For $`b=4`$, $`r=15`$, and $`p=0.01`$, the budget is approximately $`0.080793`$ ebits per use and the rank-two coefficient is $`1.185680`$. Endpoint time-sharing gives at most $`1.161587`$. At the nonzero signal with $`\alpha=br|t|=0.004`$ in the [Clifford comparison](sharp_examples.md#the-two-capacities-in-the-weak-signal-limit), the conservative rate-ratio lower bound for the rank-two ensemble exceeds $`1.1762`$. The endpoint interpolation upper bound is below $`1.171`$.

## Fixed-block calculation and the coding boundary

At fixed block length $`n`$, the first derivative of $`T_t^{\otimes n}`$ contains a perturbation on one output at a time. Subtract the derivative of $`s_t^{\otimes n}`$. Distinct sites are orthogonal in the BKM metric at the maximally mixed block output because each perturbation is traceless on its own site. The formula for the gain coefficient therefore sums forms $`\mathcal B_i`$ with the local observables $`A_j`$ acting on input site $`i`$ and subtracts the squared output mean on each site. Every form uses the Schmidt basis and spectrum of the **whole block**. Divide by $`n`$ and charge the average entropy of that whole block, at most $`nE\ln 2`$.

A repeated classical flag illustrates why the shared entropy cannot simply be counted at each site. In the rank-two code spanned by $`|0\rangle^{\otimes n}`$ and $`|1\rangle^{\otimes n}`$ for $`n\ge2`$, a single-site Pauli $`Z`$ compresses to logical $`Z`$, while single-site $`X,Y`$ compress to zero. The balanced ensemble that swaps the two Schmidt weights has coefficient one per use at every shared entropy. Replicating the label supplies no increase above the ordinary coefficient.

The block calculation first fixes $`n`$ and then takes $`t\to0`$. [Limited-assistance superadditivity](../references/RELATED_WORK.md#zhu2017) prevents inferring uniformity from ordinary additivity alone. The [regularized proof](regularized-assistance.md) obtains an upper bound uniform in block length by revealing the measurement records of a random subset of the inputs. The one-letter budget order above concerns product signals. Exact saturation has the same threshold even with arbitrary blocks.
