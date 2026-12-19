# Entanglement budgets with arbitrary block lengths

[Scientific account](README.md) · [One-letter analysis](finite-entanglement.md) · [Equal endpoints and different costs](equal-endpoints.md)

How much entanglement does the sender need when encoding across arbitrarily many uses? Near a maximally mixed replacer, the gain has an exact variational formula over finite blocks. The formula remains valid when the best block length grows as the signal weakens. With $`r`$ active output directions, achieving the full gain $`r`$ still costs at least $`\lfloor r/2\rfloor`$ ebits per use.

The key to the limit is to reveal the outcomes of measurements on a small random subset of inputs. This bounds the information carried by each output while preserving the entropy budget of the whole block.

## Channel and coding model

Let $`u=I_b/b`$ on the output. Use the [minimum enclosing ball normalization](finite-entanglement.md#coding-model-and-the-curvature-formula) and absorb its radius into the signal parameter $`t`$. Write

```math
\begin{aligned}
s_t&=u+tc,\\
T_t(X)&=\mathrm{Tr}(X)s_t
+t\sum_{j=1}^r\mathrm{Tr}(A_jX)F_j .
\end{aligned}
```

Here $`c`$ and the $`F_j`$ are traceless Hermitian matrices with $`b\,\mathrm{Tr}(F_jF_k)=\delta_{jk}`$. The $`A_j`$ are Hermitian on the $`a`$-dimensional input. The vectors $`v(\rho)_j=\mathrm{Tr}(A_j\rho)`$ have affine dimension $`r\ge2`$ and smallest enclosing ball of radius one centered at zero. Maximizing over input states gives

```math
\Bigl\lVert\sum_j z_j A_j\Bigr\rVert_\infty
\le\lVert z\rVert_2
\qquad(z\in\mathbb R^r).
```

Measure the effects $`(I\pm A_j)/(2r)`$ and prepare $`s_t\pm rtF_j`$ for the corresponding outcomes. This realizes $`T_t`$ for all sufficiently small $`|t|`$. Keep the dimensions, observables and output directions fixed as $`t\to0`$.

Let $`C_{\mathrm{lim}}(T_t,E)`$ denote the classical capacity with at most $`E`$ preshared ebits per use on average. There is no other communication channel. Rates and entropies use nats. At block length $`n`$, a finite ensemble $`\mathcal E=\{q_x,\rho_x\}`$ on the $`n`$ inputs obeys

```math
\sum_x q_x S(\rho_x)\le nE\ln 2.
```

For a purification $`\psi_x`$ of each letter, set $`\omega^x_{RB^n}=(\mathrm{id}_R\otimes T_t^{\otimes n})(\psi_x)`$. A bar denotes an ensemble average. The block total and the capacity are

```math
\begin{aligned}
J_t(\mathcal E)
&=S(\bar\omega_{B^n})
-\sum_x q_x S(B^n\mid R)_{\omega^x},\\
C_{\mathrm{lim}}(T_t,E)
&=\sup_{n,\mathcal E}\frac{J_t(\mathcal E)}n .
\end{aligned}
```

[Shor's coding theorem](../references/RELATED_WORK.md#shor2004) gives achievability on each block. [Theorem 7.8 of Devetak, Harrow and Winter](../references/RELATED_WORK.md#dhw2008) gives the regularized capacity region including the converse. Their information quantity $`I(XR;B^n)`$ is $`J_t`$ and the resource cost is $`S(R\mid X)`$, with $`X`$ the classical letter label. [Zhu, Zhuang and Shor](../references/RELATED_WORK.md#zhu2017) show why ordinary capacity additivity alone cannot remove this regularization.

Products of ensembles make the optimal block totals superadditive at fixed $`E`$. The normalized optima therefore converge to their supremum. Mixing ensembles gives concavity in $`E`$ at each length, so the limit is concave and continuous for $`E\gt0`$. To check continuity at zero, observe that the difference between $`J_t`$ and the ordinary Holevo information of the output ensemble is

```math
\sum_x q_x I(R;B^n)_{\omega^x}
\le 2\sum_x q_x S(\rho_x)
\le 2nE\ln 2 .
```

Thus taking the closure of the rate region leaves the stated supremum unchanged even at zero. The endpoints are the ordinary capacity $`C(T_t)`$ at $`E=0`$ and the [unlimited assisted capacity](../references/RELATED_WORK.md#bsst2002) $`C_E(T_t)`$ at $`E=\infty`$.

## Theorem 1. The regularized weak-signal limit

Take a spectral decomposition $`\rho=\sum_k p_k|k\rangle\langle k|`$ on the **whole block**. Write $`A_j^{(i)}`$ for the observable acting on input site $`i`$. Define

```math
\begin{aligned}
w(p,q)&=pq\,\frac{\ln p-\ln q}{p-q},\\
\mathcal B_i(\rho)
&=\sum_{j,k,l}w(p_k,p_l)
|\langle k|A_j^{(i)}|l\rangle|^2 .
\end{aligned}
```

Use $`w(p,p)=p`$ and $`w(p,0)=w(0,p)=0`$. For positive weights, $`|x|\le|\sinh x|`$ at $`x=\tfrac12\ln(p/q)`$ gives $`w(p,q)\le\sqrt{pq}\le(p+q)/2`$. In particular,

```math
\mathcal B_i(\rho)
\le\sum_j\mathrm{Tr}\bigl[\rho(A_j^{(i)})^2\bigr]
\le r .
```

Let $`\bar\rho_i`$ be the marginal of the mean input on site $`i`$. For each ensemble define its score per use and the optimal score by

```math
\begin{aligned}
L_i(\mathcal E)
&=\sum_x q_x\mathcal B_i(\rho_x)
-\lVert v(\bar\rho_i)\rVert_2^2,\\
L(\mathcal E)&=\frac1n\sum_{i=1}^n L_i(\mathcal E),\\
G_*(E)&=\sup_{n,\mathcal E}L(\mathcal E).
\end{aligned}
```

**Theorem 1.** Under the same block entropy budget, for every fixed $`E`$ including unlimited assistance,

```math
G(E)=\lim_{t\to0}
\frac{C_{\mathrm{lim}}(T_t,E)}{C(T_t)}
=G_*(E).
```

This exchanges the weak-signal limit and the supremum over block lengths. Whether a single use always suffices for this supremum is a separate question.

### A uniform expansion at one site

Apply the channel to site $`i`$ of a purification of $`\rho`$ and trace out the other inputs. We will show that

```math
D(\omega_{RB_i}\Vert\omega_R\otimes s_t)
=\tfrac12 t^2\mathcal B_i(\rho)+O(|t|^3)
```

uniformly in the block length and the state. In the Schmidt basis, restrict the reference to the support of $`\omega_R`$. On this support the displacement is

```math
\begin{aligned}
\omega_{RB_i}-\omega_R\otimes s_t&=tY_i,\\
Y_i&=\sum_j\sqrt{\omega_R}
(A_j^{(i)})^{\mathsf T}\sqrt{\omega_R}\otimes F_j ,
\end{aligned}
```

where the transposed observables are compressed to the Schmidt support. For $`\tau=\omega_R\otimes u`$, the bound

```math
\lVert\tau^{-1/2}Y_i\tau^{-1/2}\rVert_\infty
\le b\sum_j\lVert F_j\rVert_\infty
```

is independent of the other sites and of every positive Schmidt weight. The shift $`\omega_R\otimes c`$ has the analogous bound $`b\lVert c\rVert_\infty`$. Both endpoints of the displacement, and hence the full segment, lie between $`(1\pm O(|t|))\tau`$ in positive matrix order.

The [BKM integral formula](bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) reads

```math
D(\sigma+Y\Vert\sigma)
=\int_0^1(1-s)K_{\sigma+sY}(Y)\,ds .
```

In an eigenbasis of the baseline with eigenvalues $`\lambda_k`$, the Hessian sums $`|Y_{kl}|^2`$ with weights $`(\ln\lambda_k-\ln\lambda_l)/(\lambda_k-\lambda_l)`$, continued by $`1/\lambda_k`$ at equal eigenvalues. It decreases in the baseline by [resolvent and tensor-product order](bkm_geometry.md#monotonicity-in-the-reference-operator) and scales inversely with it. Thus we may evaluate the Hessian at $`\tau`$ with relative error $`O(|t|)`$.

At $`\tau`$ the eigenvalues are $`p_k/b`$. The square roots in $`Y_i`$ supply the factors $`p_kp_l`$, and $`b\,\mathrm{Tr}(F_jF_h)=\delta_{jh}`$ eliminates cross terms. This gives $`K_\tau(Y_i)=\mathcal B_i(\rho)\le r`$ and proves the uniform expansion. Without a reference, the coefficient of $`t^2/2`$ is $`\lVert v(\rho_i)\rVert_2^2`$.

### Fixed blocks and the lower bound

Expanding the relative entropies cancels their common output reference terms, giving the identity

```math
\begin{aligned}
J_t(\mathcal E)
&=\sum_x q_x
 D(\omega^x_{RB^n}\Vert\omega_R^x\otimes s_t^{\otimes n})\\
&\quad-D(\bar\omega_{B^n}\Vert s_t^{\otimes n}) .
\end{aligned}
```

At fixed $`n`$, the derivative of each displacement is the sum of its single-site derivatives tensored with $`u`$ elsewhere. Distinct sites are orthogonal in the Hessian because every $`F_j`$ is traceless. Therefore $`2J_t(\mathcal E)/(nt^2)\to L(\mathcal E)`$ for every fixed finite ensemble.

By [Shor's additivity theorem](../references/RELATED_WORK.md#shor2002), our measure-and-prepare channel has ordinary capacity equal to its single-use Holevo quantity. The uniform expansion without a reference gives the variance of the expectation vectors as its leading coefficient. The maximum variance is one by the [enclosing ball identity](joint-dimensions.md#the-weak-signal-capacity-ratio). Indeed, the contact points admit a centered mixture, since otherwise a separating hyperplane gives a direction to move the center and decrease the radius. They have pure input representatives because a convex combination on the unit sphere can only use the same point of the ball.

Consequently $`C(T_t)=t^2/2+O(|t|^3)`$. The lower limit of the ratio is at least the score of every fixed ensemble. Taking the supremum gives

```math
\liminf_{t\to0}\frac{C_{\mathrm{lim}}(T_t,E)}{C(T_t)}
\ge G_*(E).
```

### An upper bound uniform in block length

Choose $`t_0\gt0`$ so both $`T_{\pm t_0}`$ have the measurement realization above. Refine their effects to rank one, keeping the original preparations. For $`0\lt |t|\lt t_0`$ let $`p=|t|/t_0`$. The channel $`T_t`$ is a mixture of the replacer at $`u`$ with probability $`1-p`$ and $`T_{\pm t_0}`$ with probability $`p`$, choosing the sign of $`t`$.

Fix a letter and suppress its label. Write $`B_{\lt i}`$ for the outputs preceding site $`i`$. The relative entropy chain rule decomposes the joint divergence into a sum over $`i`$ of

```math
D(\omega_{RB_{\lt i}B_i}
 \Vert\omega_{RB_{\lt i}}\otimes s_t).
```

For this term, reveal a random subset $`S`$ of sites other than $`i`$, including each independently with probability $`p`$. Measure these sites with the refined measurement and record the outcomes $`z`$. Keep $`R`$ and send site $`i`$ through $`T_t`$.

From $`R,S,z`$ one can simulate $`R,B_{\lt i}`$. Prepare the prescribed states on revealed earlier sites and $`u`$ on all other earlier sites. Discarding records from later sites leaves the correct marginal even for correlated inputs. The same map sends the product of the enlarged reference marginal and $`s_t`$ to the product reference in the chain term. By data processing, the chain term is at most the average of the conditional single-site divergences given $`S,z`$.

For fixed $`S`$ the state on the reference and all unmeasured inputs is pure conditional on $`x,z`$, by the rank-one refinement. Let $`\rho_{x,S,z}`$ be its input marginal. For each $`x`$ the reference state is unchanged on average. Entropy concavity gives

```math
\begin{aligned}
\mathbb E_{x,z\mid S}S(\rho_{x,S,z})
&\le\sum_x q_x S(\rho_x)\\
&\le nE\ln 2 .
\end{aligned}
```

Averaging also preserves $`\bar\rho_i`$ on every unmeasured site. Use the uniform expansion there. For the subtracted divergence, subadditivity gives

```math
D(\bar\omega_{B^n}\Vert s_t^{\otimes n})
\ge\sum_i D(\bar\omega_{B_i}\Vert s_t).
```

Now draw a **single** Bernoulli subset $`S`$ of all $`n`$ sites with parameter $`p`$. The law used for term $`i`$ is exactly its conditional law given $`i\notin S`$. Define

```math
\begin{aligned}
h_i(S)
&=\mathbb E_{x,z\mid S}\mathcal B_i(\rho_{x,S,z})
-\lVert v(\bar\rho_i)\rVert_2^2,\\
H(S)&=\sum_{i\notin S}h_i(S).
\end{aligned}
```

Since $`\Pr(i\notin S)=1-p`$, the previous bounds give

```math
\frac{2J_t(\mathcal E)}{nt^2}
\le\frac{\mathbb E_S H(S)}{n(1-p)}+O(|t|).
```

Only single-site expansions enter this upper bound, so the error is uniform in $`n`$.

For each fixed $`S`$, pad the measured positions with independent pure letters drawn from the centered contact ensemble. Each such position contributes one to the score and costs zero entropy. Tensoring a pure letter onto the remaining state preserves its positive eigenvalues and the matrix elements of the other sites' observables on the support. The remaining scores therefore stay unchanged. This is an admissible full-length ensemble, so

```math
H(S)+|S|\le nG_*(E).
```

Using $`\mathbb E|S|=np`$ gives

```math
\frac{2J_t(\mathcal E)}{nt^2}
\le \frac{G_*(E)-p}{1-p}+O(|t|).
```

Take the supremum over blocks and then let $`t\to0`$. Since $`p\to0`$ and $`2C(T_t)/t^2\to1`$, the upper bound matches the lower bound. This proves Theorem 1. $`\square`$

The [finite block checks](../verification/check_blocks.py) test the conditioning argument on two and three uses of a qubit depolarizing channel.

## Refinement by input sectors

Suppose the $`A_j`$ are block diagonal in a common decomposition. Project each input site onto its sectors and split each letter by the outcomes. The average entropy cost decreases or stays constant by concavity on the reference.

For each original letter, the channel kills off-diagonal sector blocks. Thus its joint output and its product reference in the divergence identity are the corresponding averages of the refined states. Joint convexity of relative entropy implies that refinement can only increase the averaged joint divergence. The mean output stays fixed. Taking the limit at fixed block length proves the same comparison for $`L(\mathcal E)`$.

## Theorem 2. The cost of exact saturation

**Theorem 2.** For any fixed channel direction above, $`G(E)=r`$ implies $`E\ge\lfloor r/2\rfloor`$. A minimal Clifford sector attains equality.

**Proof.** Decompose the input into orthogonal minimal common invariant subspaces of the Hermitian $`A_j`$. On each sector their unital complex algebra is the full matrix algebra by Burnside's irreducibility theorem. Refine the letters as above. Each letter now has a fixed sector at every site, and the compressed observables retain the Euclidean norm bound.

For one site put $`\delta=r-\mathcal B_i(\rho)`$ and let $`A`$ denote any generator acting there. Matrix norms with subscripts one and two are Schatten norms. The weight inequality yields

```math
\begin{aligned}
\mathrm{Tr}\,\rho(I-A^2)&\le\delta,\\
\lVert[\sqrt\rho,A]\rVert_2^2
&=2\mathrm{Tr}(\rho A^2)
-2\mathrm{Tr}(\sqrt\rho A\sqrt\rho A)\\
&\le2\delta .
\end{aligned}
```

Indeed each generator's contribution to $`\mathcal B_i`$ is at most $`\mathrm{Tr}(\sqrt\rho A\sqrt\rho A)\le\mathrm{Tr}(\rho A^2)\le1`$. Expanding $`[\rho,A]`$ and using Schatten Cauchy–Schwarz gives $`\lVert[\rho,A]\rVert_1\le2\sqrt{2\delta}`$.

On a sector of dimension $`s`$, each of the $`s^2`$ Weyl unitaries is a fixed linear combination of words in the generators. Commuting $`\rho`$ through each word costs at most its length times the preceding bound, since the generators are contractions. The Weyl unitaries are products of powers of the cyclic shift and diagonal phase. Averaging conjugations first removes off-diagonal blocks and then averages the diagonal blocks. It follows that

```math
\lVert\rho-(I_s/s)\otimes\rho_{\ne i}\rVert_1
\le K\sqrt{\delta}.
```

The constant depends only on the finitely many local sectors and is independent of the block length. In particular, for every local generator,

```math
\frac1s\mathrm{Tr}(I_s-A^2)
\le\delta+K\sqrt\delta .
```

These left-hand sides form a fixed finite set of nonnegative numbers. For sufficiently small deficit all those on the chosen sector must vanish. The generators on it are then involutions. Squaring both bounds $`\lVert A_j\pm A_k\rVert_\infty\le\sqrt2`$ in operator order forces anticommutation for $`j\ne k`$.

The $`\lfloor r/2\rfloor`$ commuting involutions $`\mathrm i A_{2j-1}A_{2j}`$ have equal multiplicities for all joint sign patterns. Conjugating by $`A_{2j-1}`$ flips just the corresponding sign. Thus $`s\ge2^{\lfloor r/2\rfloor}`$.

Write $`Q_i`$ for the input register at site $`i`$. The conditional entropy of the product state in the trace distance bound is $`\ln s`$. [Winter's continuity bound for conditional entropy](../references/RELATED_WORK.md#winter2016) (Lemma 2) therefore gives

```math
S(Q_i\mid Q_{\ne i})_\rho
\ge\lfloor r/2\rfloor\ln 2-o_{\delta\to0}(1)
```

uniformly over the dimension of the other registers. Every site also satisfies $`S(Q_i\mid Q_{\ne i})_\rho\ge-\ln a`$. The entropy chain rule and strong subadditivity give

```math
S(\rho)\ge\sum_i S(Q_i\mid Q_{\ne i})_\rho .
```

If $`G(E)=r`$, Theorem 1 supplies a sequence of finite ensembles with scores tending to $`r`$. Refinement preserves this convergence. The nonnegative mean penalty implies that the average deficit over sites and letters tends to zero. For any fixed positive cutoff the fraction of sites and letters above it therefore vanishes. Use the lower bound $`-\ln a`$ on that fraction and the continuity bound on the rest. Taking the cutoff to zero proves $`E\ln2\ge\lfloor r/2\rfloor\ln2`$.

For attainability, take $`r`$ pairwise anticommuting traceless Hermitian unitaries in dimension $`d=2^{\lfloor r/2\rfloor}`$, as in the [Clifford construction](equal-endpoints.md#the-common-clifford-sector). The maximally mixed marginal on this sector has zero mean and $`\mathcal B_1=r`$. Its purification costs exactly $`\log_2 d`$ ebits. $`\square`$

The [two-channel comparison](equal-endpoints.md) shows that channels with identical endpoint capacities can require very different budgets for a fixed fraction of this gain.
