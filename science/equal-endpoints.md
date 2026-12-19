# Equal endpoint capacities and different entanglement costs

[Scientific account](README.md) · [One-letter analysis](finite-entanglement.md) · [Regularized assistance](regularized-assistance.md)

Two measure-and-prepare channels can have the same output image, the same ordinary classical capacity and the same unlimited entanglement-assisted capacity, yet require very different amounts of entanglement to reach a fixed fraction of their limiting gain. The separation holds even when signal states can be entangled across arbitrarily many uses.

For each sufficiently large output dimension $`b`$, put $`r=b^2-1`$ and $`d=2^{\lfloor r/2\rfloor}`$. Both channels have input dimension $`d+r`$. Their output images and both endpoint capacities agree **at every sufficiently small nonzero signal** $`t`$ for that $`b`$.

Use the [regularized coding model](regularized-assistance.md#channel-and-coding-model) with at most $`E`$ preshared ebits per use on average. For each family define

```math
\begin{aligned}
G(E)&=\lim_{t\to0}
\frac{C_{\mathrm{lim}}(T_t,E)}{C(T_t)},\\
E_\star&=\inf\{E\ge0\,\mid\,G(E)\ge r/1000\}.
\end{aligned}
```

The following costs are in ebits per use. Take the signal limit first and then let $`b`$ grow. Both absolute rates vanish quadratically in $`t`$.

| Input sectors | $`G(\infty)`$ | $`E_\star`$ | Minimum cost of $`G(E)=r`$ |
|---|---|---|---|
| I. Clifford and inactive | $`r`$ | $`\Theta(b^2)`$ | $`\lfloor r/2\rfloor`$ |
| II. Clifford and Gaussian | $`r`$ | $`\Theta(\log b)`$ | $`\lfloor r/2\rfloor`$ |

The common Clifford sector gives the full gain. The Gaussian sector offers a cheaper way to obtain a fixed fraction of it while leaving both capacities at the endpoints unchanged.

## The common Clifford sector

Choose a basis of traceless Hermitian output matrices with $`b\,\mathrm{Tr}(F_jF_k)=\delta_{jk}`$. Set $`u=I_b/b`$ and use the same channel formula for both families,

```math
T_t(X)=\mathrm{Tr}(X)u
+t\sum_{j=1}^r\mathrm{Tr}(A_jX)F_j .
```

Let $`\ell=\lfloor r/2\rfloor`$. Use the [Clifford generators](sharp_examples.md#a-channel-whose-output-fills-a-euclidean-ball) on $`\ell`$ qubits, with $`X,Y,Z`$ now denoting the Pauli matrices. For $`1\le k\le\ell`$ put

```math
\begin{aligned}
\Gamma_{2k-1}
&=Z^{\otimes(k-1)}\otimes X\otimes I^{\otimes(\ell-k)},\\
\Gamma_{2k}
&=Z^{\otimes(k-1)}\otimes Y\otimes I^{\otimes(\ell-k)} .
\end{aligned}
```

For odd $`r`$ append $`\Gamma_r=Z^{\otimes\ell}`$. These are traceless, Hermitian, pairwise anticommuting unitaries. For real $`v`$ the square of $`\sum_j v_j\Gamma_j`$ is $`\lVert v\rVert_2^2 I_d`$. The expectation vectors therefore lie in the unit ball, and every $`v`$ in that ball is realized by the state

```math
\rho_v=\frac{I_d+\sum_j v_j\Gamma_j}{d}.
```

Indeed $`\mathrm{Tr}(\Gamma_j\Gamma_k)=d\delta_{jk}`$. In particular the maximally mixed marginal on this sector has zero mean and $`\mathcal B_1=r`$ in the [regularized gain formula](regularized-assistance.md#theorem-1-the-regularized-weak-signal-limit). Its purification costs $`\ell`$ ebits. By [the exact saturation bound](regularized-assistance.md#theorem-2-the-cost-of-exact-saturation), this is the minimum budget for $`G(E)=r`$ in either family.

## A Gaussian sector with a spectral estimate

The two sets of observables are

```math
\begin{aligned}
A_j^{\mathrm I}&=\Gamma_j\oplus 0_r,\\
A_j^{\mathrm{II}}&=\Gamma_j\oplus(G_j/12).
\end{aligned}
```

We need the [Gaussian construction](joint-dimensions.md#order-optimal-examples-with-smaller-inputs) with an additional spectral estimate. Choose traceless Hermitian $`r\times r`$ matrices $`G_j`$ with

```math
\begin{aligned}
\sup_{z\in\mathbb R^r,\,\lVert z\rVert_2=1}
\Bigl\lVert\sum_j z_jG_j\Bigr\rVert_\infty
&\le12,\\
\max_j\lVert G_j\rVert_\infty&\le6 .
\end{aligned}
```

Write $`\Phi_r`$ for the projector onto $`r^{-1/2}\sum_{k=1}^r|kk\rangle`$. The extra condition is

```math
\begin{aligned}
M_r&=\frac1r\sum_j G_j\otimes G_j^{\mathsf T},\\
\lVert M_r-\Phi_r\rVert_\infty
&\le\epsilon_r,\qquad \epsilon_r=o(1).
\end{aligned}
```

### Existence

For each $`j`$ independently, take independent real $`N(0,1/r)`$ coefficients in a Hilbert–Schmidt orthonormal basis of the traceless Hermitian matrices. For fixed real unit $`z`$ and complex unit $`v`$, the scalar $`v^*(\sum_j z_jG_j)v`$ is centered Gaussian of variance at most $`1/r`$, by orthogonal projection of $`vv^*`$ onto the traceless subspace.

By the volume bound, quarter-nets for the two unit spheres have sizes at most $`9^r`$ and $`9^{2r}`$. Extending the quadratic form from the $`v`$-net costs a factor $`(1-2/4)^{-1}=2`$. Extending the linear combination from the $`z`$-net costs a further factor $`(1-1/4)^{-1}=4/3`$. Thus the net threshold $`4.5`$ suffices for the first norm bound. For the individual matrices use only the $`v`$-net, with threshold $`3`$, and take a union over $`j`$. The respective failure probabilities are bounded by

```math
\begin{aligned}
&2\exp\bigl[(3\ln 9-4.5^2/2)r\bigr],\\
&2r\exp\bigl[(2\ln 9-9/2)r\bigr].
\end{aligned}
```

Both bounds tend to zero.

Basis completeness yields $`\mathbb E(G_j\otimes G_j^{\mathsf T})=\Phi_r-I/r^2`$. The identity correction removes the normalized identity matrix from the full Hermitian basis. Let $`Y_j`$ be the tensor product minus its expectation. The same net bound with variable threshold gives

```math
\Pr(\lVert G_j\rVert_\infty\gt x)
\le 2\exp\bigl[(2\ln9-x^2/8)r\bigr].
```

Integrating the tail above a fixed large constant bounds $`\mathbb E\lVert G_j\rVert_\infty^{12}`$ uniformly, hence also $`\mathbb E\lVert Y_j\rVert_\infty^6`$.

Put $`W=r^{-1}\sum_jY_j`$. In the expansion of $`\mathbb E\,\mathrm{Tr}(W^6)`$, any word containing an index only once has zero expectation by independence and centering. Each remaining word uses at most three indices, so there are $`O(r^3)`$ such words. Before normalization each has expected absolute trace at most $`O(r^2)`$ by the matrix dimension, submultiplicativity and Hölder's inequality. Consequently

```math
\mathbb E\lVert W\rVert_\infty^6
\le\mathbb E\,\mathrm{Tr}(W^6)=O(1/r).
```

Markov's inequality bounds the probability of $`\lVert W\rVert_\infty\gt r^{-1/12}`$ by $`O(r^{-1/2})`$. All three conditions thus hold simultaneously with probability tending to one for $`\epsilon_r=r^{-1/12}+r^{-2}`$.

The maximally mixed marginal on the Gaussian sector has zero mean by tracelessness. Its canonical purification is the maximally entangled state with projector $`\Phi_r`$. For that marginal,

```math
\frac{\mathcal B_1}{r}
=\frac{\mathrm{Tr}(\Phi_rM_r)}{144}
\ge\frac{1-\epsilon_r}{144}.
```

This exceeds $`1/1000`$ for all sufficiently large $`r`$, at a cost of $`\log_2 r`$ ebits.

## Equal endpoint capacities

The norm bounds put the expectation vectors from either second sector inside the unit ball. The common Clifford sector fills that ball, and a general input gives a convex combination of sector outputs. The two images are therefore identical. Both channels admit the same form of [measure-and-prepare realization](regularized-assistance.md#channel-and-coding-model) for small enough $`|t|`$. Their Holevo quantities coincide because these depend only on the image. [Shor's additivity theorem](../references/RELATED_WORK.md#shor2002) gives equality of their ordinary capacities.

For unlimited assistance, fix a small nonzero $`t`$. Let $`C_*`$ be the assisted capacity of the Clifford restriction and $`\sigma_*`$ the output of a maximizing input in the [Bennett–Shor–Smolin–Thapliyal formula](../references/RELATED_WORK.md#bsst2002). For any Clifford letter with joint state $`\omega`$ we claim

```math
D(\omega\Vert\omega_R\otimes\sigma_*)\le C_* .
```

Mix this letter into the maximizer with probability $`h`$ and keep its classical flag on the reference. The mixed output is $`\sigma_h=(1-h)\sigma_*+h\omega_B`$. Purification and data processing bound the mutual information between the flagged reference and the output by $`C_*`$. Expanding this mutual information gives

```math
\begin{aligned}
I(\mathrm{flag}\,R;B)
&=(1-h)C_*\\
&\quad+hD(\omega\Vert\omega_R\otimes\sigma_*)\\
&\quad-D(\sigma_h\Vert\sigma_*).
\end{aligned}
```

All the outputs are full rank for small enough $`|t|`$. Thus the last divergence is $`O(h^2)`$ as $`h\downarrow0`$ at fixed $`t`$. Subtract $`C_*`$, divide by $`h`$ and take the limit to prove the claim.

Write $`\sigma_*=u+t\sum_j y_jF_j`$ with $`\lVert y\rVert_2\le1`$. For a purified Gaussian or inactive letter with input marginal $`\rho`$, use the [single-site expansion](regularized-assistance.md#a-uniform-expansion-at-one-site) with the baseline shifted by $`t\sum_j y_j F_j`$. The orthonormal directions give

```math
\begin{aligned}
&\frac{2}{t^2}D(\omega\Vert\omega_R\otimes\sigma_*)\\
&\quad=\mathcal B_1(\rho)-2y\cdot v(\rho)
+\lVert y\rVert_2^2+O(|t|)\\
&\quad\le r/4+3+O(|t|).
\end{aligned}
```

Here $`\lVert G_j/12\rVert_\infty\le1/2`$ gives $`\mathcal B_1\le r/4`$. The error is uniform over letters and all $`y`$ in the unit ball, even if the maximizing output varies with $`t`$. Since $`2C_*/t^2\to r`$ by the Clifford score, the upper bound is strictly smaller than $`2C_*/t^2`$ for large fixed $`r`$ and sufficiently small $`|t|`$.

For a general letter, [refine by sector](regularized-assistance.md#refinement-by-input-sectors) and use joint convexity with the common output reference $`\sigma_*`$. The original divergence is at most the average of the refined divergences, hence at most $`C_*`$. Since

```math
D(\omega\Vert\omega_R\otimes\sigma_*)
=I(R;B)_\omega+D(\omega_B\Vert\sigma_*),
```

every full-channel mutual information is at most $`C_*`$. The Clifford restriction attains it in both families. This proves equality at the unlimited endpoint for the actual nonzero signals under consideration.

## Entropy cost on the Clifford sites

We now bound the budget for a fixed fraction of the gain, allowing arbitrary block lengths. Refine each letter by its input sectors. For a resulting block marginal $`\rho`$, take its canonical purification $`|\sqrt\rho\rangle`$ on two copies of the input. Angle brackets denote expectation in that purification. Vectorization gives, for Hermitian $`M`$,

```math
\langle M\otimes M^{\mathsf T}\rangle
=\mathrm{Tr}(\sqrt\rho M\sqrt\rho M).
```

At a Clifford site $`i`$, suppress identity operators on other sites and put $`C_j=\Gamma_j\otimes\Gamma_j^{\mathsf T}`$. These are commuting involutions. The [weight inequality](regularized-assistance.md#theorem-1-the-regularized-weak-signal-limit) $`w(p,q)\le\sqrt{pq}`$ implies

```math
c_i=\frac1r\sum_j\langle C_j\rangle
\ge \frac{\mathcal B_i(\rho)}{r}.
```

### A test using disjoint pairs

On each Clifford site independently, take a uniform random permutation of its $`r`$ indices and use the first $`2m`$ indices as successive disjoint pairs, where $`m=\lfloor r/4\rfloor`$. For pair $`(j,k)`$, measure $`H_{jk}=\mathrm i\Gamma_j\Gamma_k`$ on the first copy and $`H_{jk}^{\mathsf T}`$ on the second. These measurements are only used to bound entropy.

Their product observable is $`C_jC_k`$. Measurements for disjoint pairs commute, so earlier measurements can be ignored when averaging over their outcomes. Averaging also over the permutation, the mean product of the two signs at each step on site $`i`$ is

```math
\frac{\langle(\sum_j C_j)^2\rangle-r}{r(r-1)}
\ge\frac{r c_i^2-1}{r-1}.
```

The inequality follows from nonnegative variance. To bound the product of the individual biases, condition on earlier settings and both earlier outcome strings. After $`h\lt m`$ pairs on this site, choose the next pair uniformly from the unused indices. For fixed unused $`j`$, the possible $`H_{jk}`$ anticommute as $`k`$ varies. Their squared expectations sum to at most one in any conditional state, by squaring a real linear combination of these involutions. The same holds for the transposes. For each party the mean squared conditional bias, averaged over the next pair, is at most

```math
\frac{1}{r-2h-1}\le\frac2r .
```

Cauchy–Schwarz bounds the averaged product of the biases by $`2/r`$.

### From sign correlations to entropy

Fix the settings and order all the steps across sites. Write $`U,V`$ for the complete outcome strings. The first party's measurement prepares an ensemble on the second copy whose average has entropy $`S(\rho)`$. The Holevo bound gives $`I(U;V)\le S(\rho)`$. By the entropy chain rule and conditioning,

```math
I(U;V)\ge\sum_h
I(U_h;V_h\mid U_{\lt h},V_{\lt h}).
```

Indeed, in the two marginal entropy expansions one can only decrease each term by conditioning on both past strings. The joint entropy expansion already conditions on both.

For any fixed past and settings, write $`P`$ for the conditional distribution of the next signs and $`Q`$ for the product of its marginals. The absolute covariance is at most $`\lVert P-Q\rVert_1`$ because the product of the signs has absolute value one. Pinsker's inequality gives $`D(P\Vert Q)\ge\lVert P-Q\rVert_1^2/2`$ in nats. Thus the conditional information controls half the mean squared conditional covariance.

Future settings do not affect the conditional outcome distributions. Average over the settings and past outcomes, and apply Jensen's inequality using the lower bound on the average covariance. With $`[x]_+=\max(x,0)`$, put

```math
\begin{aligned}
F_r(x)&=\left[\frac{r x^2-1}{r-1}-\frac2r\right]_+^2,\\
S(\rho)&\ge\frac m2\sum_{i\ \mathrm{Clifford}} F_r(c_i).
\end{aligned}
```

For a refined ensemble let $`\mathcal C_x`$ denote the Clifford sites of letter $`x`$. Count all other sites as zero and normalize by the full length,

```math
g_C=\frac1n\sum_x q_x\sum_{i\in\mathcal C_x}
\frac{\mathcal B_i(\rho_x)}r .
```

The function $`F_r`$ is increasing and convex on $`[0,1]`$, with $`F_r(0)=0`$. The budget and another application of Jensen give

```math
E\ln2\ge\frac m2 F_r(g_C).
```

For any fixed positive lower bound on $`g_C`$, the right-hand side grows at least linearly in $`r`$.

## Entropy cost on the Gaussian sites

At each Gaussian site let $`f_i=\langle\Phi_r^{(i)}\rangle`$ in the same canonical purification. The weight inequality and the spectral estimate give

```math
\frac{\mathcal B_i(\rho)}r
\le\frac{\langle M_r^{(i)}\rangle}{144}
\le\frac{f_i+\epsilon_r}{144}.
```

Dephase the canonical purification in its Schmidt basis. For $`\rho=\sum_k p_k|k\rangle\langle k|`$ this gives the separable state

```math
\tau=\sum_k p_k |k\bar k\rangle\langle k\bar k|.
```

The relative entropy from the pure state $`\Psi=|\sqrt\rho\rangle\langle\sqrt\rho|`$ to $`\tau`$ is $`S(\rho)`$.

Measure the commuting projectors $`\Phi_r^{(i)}`$ on the $`n_G`$ Gaussian sites and let $`N`$ count successes. Under $`\tau`$, any $`k`$ specified sites succeed together with probability at most $`r^{-k}`$. Their joint projector is maximally entangled in dimension $`r^k`$ and the reduced state of $`\tau`$ is separable across the two copies. Its overlap is bounded by $`1/r^k`$ by Cauchy–Schwarz on pure products and convexity. This permits arbitrary correlations within each copy.

For $`s\ge0`$, expand the product of the generating factors $`I+(e^s-1)\Phi_r^{(i)}`$. The simultaneous success bounds imply

```math
\mathbb E_\tau e^{sN}
\le\bigl(1+(e^s-1)/r\bigr)^{n_G}.
```

Data processing followed by the classical variational bound for relative entropy yields

```math
\begin{aligned}
S(\rho)&\ge s\,\mathbb E_\Psi N-\ln\mathbb E_\tau e^{sN}\\
&\ge(\ln r)\sum_{i\ \mathrm{Gaussian}} f_i-n_G\ln 2
\end{aligned}
```

on taking $`s=\ln r`$. Define $`g_G`$ as for $`g_C`$, summing over Gaussian sites. Average the bound over the ensemble and use $`n_G\le n`$ to obtain

```math
E\ln 2\ge(144g_G-\epsilon_r)\ln r-\ln2 .
```

A fixed positive lower bound on $`g_G`$ thus requires at least logarithmically many ebits per use.

## The cost of a fixed fraction of the gain

Suppose $`G(E)\ge r/1000`$. The [regularized limit theorem](regularized-assistance.md#theorem-1-the-regularized-weak-signal-limit) supplies a finite block ensemble at that budget with score at least $`r/1100`$, even if the supremum is unattained. Refine by sectors. The score can only increase, and the squared mean subtracted in it is nonnegative. Consequently $`g_C+g_G\ge1/1100`$.

In channel I only the Clifford sites contribute. Their entropy bound forces $`E=\Omega(r)`$, and the maximally entangled Clifford input suffices at $`\lfloor r/2\rfloor`$ ebits.

In channel II at least one of $`g_C,g_G`$ is at least $`1/2200`$. The corresponding bound gives $`E=\Omega(\log r)`$ in either case. The maximally entangled Gaussian input suffices at $`\log_2 r`$ ebits. Substituting $`r=b^2-1`$ gives the two orders in the table. $`\square`$

The [finite block checks](../verification/check_blocks.py) test the Clifford correlation and bias bounds and the maximally entangled projection estimate on small examples. The optimal finite-budget curve for general channel directions remains open.
