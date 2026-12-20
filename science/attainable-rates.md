# Which ordinary rates allow a gain near twice the squared output dimension?

[Scientific account](README.md) · [Model](model.md) · [Loss at a prescribed rate](rate-loss.md)

The same leading gain is possible for general channels and for channels that destroy entanglement. The difference appears when we also prescribe how much classical information must get through without assistance.

**Rate thresholds.** Fix positive rates $`r_b`$ in nats per use. We seek finite-dimensional memoryless channels of effective output dimension exactly $`b`$ for all sufficiently large $`b`$, satisfying

```math
 C(T_b)=r_b,\qquad \frac{C_E(T_b)}{b^2r_b}\longrightarrow2.
```

| Channel class | Necessary and sufficient condition |
|---|---|
| All channels | $`b^2r_b\to0`$ |
| Channels with positive partial transpose (PPT) | $`b^2r_b\to0`$ |
| Measure-and-prepare channels | $`b^3r_b\to0`$ |

A PPT channel stays completely positive when followed by output transposition. Equivalently its Choi matrix has positive partial transpose. A [measure-and-prepare channel](../references/RELATED_WORK.md#hsr2003) has a separable Choi state and is also called entanglement breaking. Both restrictions apply to the channel. The assisted code may use unlimited preshared entanglement.

The converses allow arbitrary finite inputs. In each row, for **any** prescribed $`g_b\to\infty`$, input dimension $`a_b\le b^2g_b`$ suffices eventually. The [input bound](dimension-laws.md) forces $`a_b\ge(1/6-o(1))b^2`$. The polynomial exponent is therefore optimal.

For example, prescribe $`r_b=1/(b^2\ln b)`$. PPT channels can have $`C_E\sim 2/\ln b`$. Every measure-and-prepare channel at that rate has gain at most $`b\sqrt{2(b-1)\ln b}=o(b^2)`$ by the next bound. Thus the PPT examples have entangled Choi states for all sufficiently large $`b`$.

## A finite bound from separability

Write $`\eta=\chi(T)`$, the one-use Holevo quantity. For any measure-and-prepare channel and $`b\ge2`$,

```math
\begin{aligned}
 D_{\mathrm{Ber}}(e^{C_E}/b\Vert 1/b)&\le\eta,\\
 C_E&\le\sqrt{2(b-1)\eta}.
\end{aligned}
```

Here $`D_{\mathrm{Ber}}`$ is binary relative entropy. We use the [BKM form](bkm_geometry.md#the-quadratic-form) with weight $`h(u,v)=(\ln u-\ln v)/(u-v)`$ and $`h(u,u)=1/u`$. For $`P\ge0`$, $`Q\gt0`$, the [entropy Hessian](bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) and $`h(u,v)\le1/\sqrt{uv}`$ give

```math
\begin{aligned}
 D_{\mathrm{ext}}(P\Vert Q)&\le K_Q(P-Q)\\
 &\le\mathrm{Tr}(P Q^{-1/2}P Q^{-1/2})
       -2\mathrm{Tr}P+\mathrm{Tr}Q .
\end{aligned}\qquad (1)
```

### A test on product vectors

Let $`\omega`$ be the joint output on a purified input, with the output first and reference marginal $`\rho`$ restricted to its support. Suppose every output $`x`$ satisfies $`x\le\Delta`$ for some common $`\Delta\gt0`$. Set $`Q=\Delta\otimes\rho`$. The expectation of $`Q^{-1/2}\omega Q^{-1/2}`$ on every unit product vector is at most one. Indeed, compressing

```math
 (I\otimes\rho^{-1/2})\omega(I\otimes\rho^{-1/2})
```

by a unit reference vector gives the channel output on its conjugate in the Schmidt basis. Conjugation by $`\Delta^{-1/2}`$ bounds this output by identity.

A separable $`\omega`$ is a mixture of product states. Hence the first trace on the right of (1), with $`P=\omega`$, is at most one. The same conclusion holds after compressing both operators to any output subspace commuting with $`\Delta`$, with one replaced by the trace of the compressed state. The compression preserves separability and uses the original $`\rho`$.

### Optimizing a binary test

Let $`\sigma`$ be the [Holevo center](output_bound.md#the-regularized-holevo-center). For any output $`x`$ and unit vector $`v`$, write $`s=v^\dagger xv`$, $`u=v^\dagger\sigma v`$. Data processing and the binary variational formula give, for $`y\gt0`$ and $`a=e^y-1`$,

```math
 ys\le\eta+\ln(1+au).
```

The tangent at $`u=1/b`$ yields $`x\le\Delta`$, where

```math
\begin{aligned}
 y\Delta&=(\eta+\ln(1+a/b))I
       +\frac{a}{1+a/b}(\sigma-I/b),\\
 k&=\mathrm{Tr}\Delta=b(\eta+\ln(1+a/b))/y .
\end{aligned}
```

This operator is positive definite since $`\ln(1+z)\gt z/(1+z)`$ for $`z\gt0`$. Expand the divergence and discard $`D(\omega_B\Vert\Delta/k)`$, where $`\omega_B`$ is the output marginal. The product test gives

```math
 I(R:B)_\omega-\ln k-1+k
 \le D_{\mathrm{ext}}(\omega\Vert Q)\le k-1.
```

Maximizing over purifications gives $`C_E\le\ln k`$. As $`y\to\infty`$, $`k\to b`$. Thus $`e^{C_E}/b\in[1/b,1]`$. Taking the supremum over $`y\gt0`$ of $`y e^{C_E}/b-\ln(1+(e^y-1)/b)`$ gives the claimed binary bound, including endpoints by limits. For $`p=e^z/b`$, the second derivative of $`D_{\mathrm{Ber}}(p\Vert1/b)`$ in $`z`$ is

```math
 p\ln\frac{(b-1)p}{1-p}+\frac{p}{1-p}\ge\frac1{b-1}
 \qquad(0\le z\lt\ln b).
```

The function and first derivative vanish at zero. Integrating twice proves the square-root estimate.

**Equality in the binary bound.** Take $`T(X)=(\mathrm{Tr}(X)I+X^{\mathsf T})/(b+1)`$. Its normalized Choi state is uniform on the symmetric subspace, the Haar average of $`(|\psi\rangle\langle\psi|)^{\otimes2}`$ by unitary invariance. Thus it is separable. A maximally entangled input gives mutual information $`\ln(2b/(b+1))`$. Pure inputs give output spectrum $`(2,1,\ldots,1)/(b+1)`$, so they minimize output entropy. A uniform basis ensemble has maximally mixed average output. Hence $`\eta=D_{\mathrm{Ber}}(2/(b+1)\Vert1/b)`$, forcing equality in the first bound.

## Why the cubic threshold is strict

Suppose $`C_E/(b^2 C)\to2`$. The [general rate converse](quadratic-output.md#the-rate-cost-of-approaching-two) gives $`b^2 C\to0`$ and $`\eta\sim C`$. For measure-and-prepare channels the square-root bound already gives $`C=O(b^{-3})`$. We show why the constant must vanish.

Let $`\lambda_i`$ be the eigenvalues of the Holevo center and set $`\tau=(1-2\eta/3)\sigma+(\eta/3)I`$. The [comparable-level lemma](gain-remainder.md#many-comparable-levels-cannot-saturate) and the coordinate bounds outside a bin of size $`n\ge n_0`$ give $`C_E/\eta\le2b^2-\gamma n^2`$ for an absolute $`\gamma\gt0`$. Thus the largest population of a dyadic bin of $`\tau`$ is $`o(b)`$. The hypothesis $`0\lt\eta\lt1/(b+1)`$ holds eventually.

For fixed $`H\gt1`$, call a level heavy if $`\lambda_i\ge1/(Hb)`$. Their number $`k`$ is $`o(b)`$. For any fixed $`A\gt1`$, shifting the interval $`[1/(Hb),A/b]`$ to the $`\tau`$ scale gives a bounded number of bins. At most $`b/A`$ levels exceed $`A/b`$. Let $`A`$ grow after taking the limit in $`b`$.

### A bound for any split of the levels

Write $`U`$ for the light subspace, $`m_0=\mathrm{Tr}\sigma_U`$, $`p_0=\mathrm{Tr}\omega_{UU}`$ for a maximizing purification. For any $`0\lt y\le1`$ put

```math
 \Delta=\frac{(e^y-1)\sigma+\eta I}{y},\qquad
 Q=(\tau_{U^\perp}\oplus\Delta_U)\otimes\rho .
```

The binary test with $`\ln(1+z)\le z`$ gives $`x\le\Delta`$ for all outputs and $`\Delta\ge\tau`$. By the [product-reference identity](output_bound.md#from-the-quadratic-bound-to-capacities), $`C_E\le D_{\mathrm{ext}}(\omega\Vert Q)\le K_Q(\omega-Q)`$.

At the original comparison $`\tau\otimes\rho`$ the [coordinate bounds](gain-remainder.md#an-explicit-bound-in-every-dimension) cost at most $`2\eta`$ per diagonal and $`8\eta`$ per unordered pair in $`K`$ since $`K\le2J`$ and the diagonal bound holds for $`K`$ directly. Terms touching a heavy level still obey these bounds. Only light diagonal displacements changed and the weights $`h`$ decrease in each argument. Apply (1) and the compressed product test on the light block. As $`e^y\le1+y+y^2`$,

```math
\begin{aligned}
 C_E&\le 8bk\eta+\mathrm{Tr}\Delta_U-p_0\\
 &\le 8bk\eta+y m_0+b\eta/y+m_0-p_0 .
\end{aligned}\qquad (2)
```

For the cutoff above, $`m_0\le1/H`$. Take $`y=\sqrt{Hb\eta}`$ and use $`m_0-p_0\le\sqrt{\eta/2}`$ by binary Pinsker. Moving the heavy cost to the left gives

```math
 (2-o(1))b^2\eta\le(2+o(1))\sqrt{b\eta/H}.
```

Thus $`\limsup b^3\eta\le1/H`$ for every fixed $`H`$, proving $`b^3 C\to0`$.

## A nearly quadratic sender

The construction uses one rectangular input matrix per unordered output pair. We need two properties. Real combinations of the resulting observables must be contractions for unit coefficient vectors. The Choi perturbation must also stay small in both orientations of the output indices.

### One choice of matrices for both orientations

Let $`m=\binom b2`$, $`d=m`$, $`D=\lceil fm\rceil`$, where $`f\to\infty`$. Index $`j=(s,u)`$ by $`s\lt u`$ and fix weights $`|w_{su}|\le1`$. For all large $`b`$ there exist complex $`D\times d`$ matrices $`V_j`$ such that for all complex unit vectors $`z\in\mathbb C^m`$, $`x\in\mathbb C^d`$,

```math
 \kappa\le\left\|\sum_j z_j V_jx\right\|\le1,
 \qquad\kappa=1-O(f^{-1/4}).\qquad (3)
```

With output matrix units $`E_{su}`$ we can simultaneously require

```math
\begin{aligned}
 B_1&=\sum_{s\lt u}w_{su} E_{us}\otimes V_{su},\\
 B_2&=\sum_{s\lt u}w_{su} E_{su}\otimes V_{su},\\
 \max\{\|B_1\|,\|B_2\|\}&\le8\sqrt b .
\end{aligned}\qquad (4)
```

Use independent centered circular complex Gaussian entries of second moment $`1/D`$ in matrices $`G_j`$. For fixed unit $`z,x`$, $`\|\sum z_jG_jx\|^2`$ is the mean of $`D`$ independent unit-mean exponentials. The exponential moment $`(1-t)^{-1}`$ gives failure probability at most $`2e^{-D\epsilon^2/4}`$ for deviation beyond $`\epsilon=f^{-1/4}\lt1/2`$.

A maximal $`\epsilon`$-separated subset of the complex unit sphere in dimension $`n`$ is an $`\epsilon`$-net of size at most $`(1+2/\epsilon)^{2n}`$ by volume comparison. The two nets together have failure probability at most

```math
 2(1+2/\epsilon)^{2(m+d)} e^{-D\epsilon^2/4}=o(1).
```

Replacing the two arguments successively costs at most $`2\epsilon`$ times the supremum. Thus the supremum is at most $`U=\sqrt{1+\epsilon}/(1-2\epsilon)`$ and the infimum is at least $`\sqrt{1-\epsilon}-2\epsilon U`$.

For $`B_1`$ formed with $`G_j`$, a matrix element between fixed unit vectors with blocks $`x_s,y_u`$ is Gaussian with second moment at most $`D^{-1}\sum_{s\lt u}\|x_s\|^2\|y_u\|^2\le D^{-1}`$. Swapping the indices gives the same bound for $`B_2`$. On two $`1/4`$-nets the probability that either orientation exceeds $`4\sqrt b`$ is at most

```math
 2\cdot9^{2b(d+D)}e^{-16bD}=o(1).
```

Passing to the spheres doubles this threshold. The union bound now supplies one choice meeting all estimates. Set $`V_j=G_j/U`$. The matrices are fixed once when defining the channel.

### The channel and its partial transpose

Choose a state $`\sigma=\mathrm{diag}(\lambda_1,\ldots,\lambda_b)`$ with strictly increasing positive eigenvalues. Here $`\sigma`$ denotes the construction's baseline. Set $`\mu=\lambda_1`$, $`R=\lambda_b/\mu`$ and

```math
 h_j=h(\lambda_s,\lambda_u),\quad
 v_j=\lambda_s\lambda_u h_j,\quad
 w_{su}=\sqrt{\mu/v_j}\le1 .
```

Indeed $`h_j\ge1/\lambda_u`$. On $`\mathbb C^d\oplus\mathbb C^D`$ define $`L_j(x\oplus y)=0\oplus V_jx`$. Use the two input observables and output directions

```math
\begin{aligned}
 A_{j1}&=L_j+L_j^\dagger,&
 F_{j1}&=\frac{E_{su}+E_{us}}{\sqrt{2h_j}},\\
 A_{j2}&=-i(L_j-L_j^\dagger),&
 F_{j2}&=\frac{i(E_{su}-E_{us})}{\sqrt{2h_j}}.
\end{aligned}
```

Combine the indices into $`i=1,\ldots,M`$, where $`M=2m`$. Define

```math
\begin{aligned}
 \mathcal R_\sigma(X)&=\mathrm{Tr}(X)\sigma,\\
 T_t(X)&=\mathcal R_\sigma(X)+t\sum_i\mathrm{Tr}(A_i X)F_i .
\end{aligned}\qquad (5)
```

The $`F_i`$ are traceless and $`K_\sigma(\sum c_i F_i)=\sum|c_i|^2`$ for complex coefficients. For real $`a`$ the lower block of $`\sum a_i A_i`$ is $`\sum_j(a_{j1}-i a_{j2})V_j`$. Hence (3) and duality give

```math
 \left\|\sum_i a_i A_i\right\|\le\|a\|_2,
 \qquad \sum_i(\mathrm{Tr}A_i\xi)^2\le1\qquad (6)
```

for every state $`\xi`$. In particular the $`A_i`$ are Hermitian contractions. For any unit $`x`$ and fixed $`j`$, the two inputs

```math
 \frac1{\sqrt2}\left(x\oplus\left(\pm\frac{V_j x}{\|V_j x\|}\right)\right)
```

have opposite expectation vectors of norm at least $`\kappa`$ by the $`A_{j1}`$ coordinate.

Conjugate the output-first Choi matrix by $`\sigma^{-1/2}\otimes I`$. The result is identity plus $`t`$ times a Hermitian matrix with zero diagonal blocks in the input splitting. Since $`A_{j1}+iA_{j2}=2L_j`$, its upper off-diagonal coefficient is $`\sqrt{2/\mu}\,B_1^{\mathsf T}`$. Output transposition exchanges $`E_{su}`$ and $`E_{us}`$, producing $`\sqrt{2/\mu}\,B_2^{\mathsf T}`$. The final full matrix transpose preserves norm. By (4), for $`S=T_t`$ and also for $`S(X)=T_t(X)^{\mathsf T}`$,

```math
\begin{aligned}
 (1-\alpha)\mathcal R_\sigma&\le_{\mathrm{CP}} S
 \le_{\mathrm{CP}}(1+\alpha)\mathcal R_\sigma,\\
 \alpha&=8|t|\sqrt{2b/\mu}.
\end{aligned}\qquad (7)
```

The differences in this order are completely positive. For $`\alpha\lt1`$ we have a trace-preserving PPT channel with full output support.

## Capacity estimates for contractions

The following argument applies to any family (5) with $`M`$ traceless Hermitian BKM-orthonormal output directions, Hermitian observables satisfying (6), a pair of opposite expectation vectors of norm at least $`\kappa`$ and the comparison (7) for $`T_t`$. We allow a different comparison constant $`\alpha`$ in other realizations. When $`\alpha\lt1`$ and $`2Mt^2R\le1-\alpha`$ we claim

```math
 \frac{\kappa^2t^2}{2(1+\alpha)}\le\chi(T_t)
 \le C(T_t)\le\frac{t^2}{2(1-\alpha)} .\qquad (8)
```

The two opposite signals with equal probabilities have mean output $`\sigma`$. The [entropy Hessian bounds](bkm_geometry.md#monotonicity-in-the-reference-operator) along the segment from $`\sigma`$ to each output give the lower estimate. We prove the upper estimate uniformly over inputs entangled across uses.

### Conditional quadratic estimates for every block length

Consider an arbitrary state on one untouched input $`A`$ and $`n`$ further input registers. Send the latter through $`T_t^{\otimes n}`$ and call their outputs $`B`$. For the resulting state $`\omega_{AB}`$ put

```math
W=\omega_B,\qquad Y_i=\mathrm{Tr}_A[(A_i\otimes I)\omega_{AB}].
```

For any Hermitian matrix $`G\ge0`$ of size $`M`$ with entrywise real part $`I`$, set

```math
\mathcal F_G(Y,W)=\sum_{ik}G_{ik}\mathrm{Tr}(Y_i W^{-1}Y_k^\dagger).
```

All inverses act on supports. For example, if $`G=\sum_\ell g_\ell g_\ell^\dagger`$, this is the sum over $`\ell`$ of the squared Hilbert–Schmidt norms of $`(\sum_i g_{\ell i}Y_i)W^{-1/2}`$. This also defines the expression for non-Hermitian families. The bound to prove by induction on $`n`$ is

```math
\mathcal F_G(Y,W)\le1.
```

For $`n=0`$, $`Y_i`$ are the real expectations, whose Euclidean norm is at most one by (6). Thus the claim follows from $`\mathrm{Re}\,G=I`$.

For the induction step, consider an additional untouched input $`C`$ alongside $`A`$ and the $`n`$ outputs $`B`$. Write $`Z_j`$ and $`Y_{ij}`$ for the partial traces over $`A,C`$ weighted by $`A_j^C`$ and $`A_i^AA_j^C`$, respectively. Use $`Y_i,W`$ for the previous quantities after discarding $`C`$, and define

```math
H_{ij}=Y_{ij}-Y_iW^{-1}Z_j.
```

**A square completion for extensions.**

If $`W'\ge0`$ and $`Y'_i`$ are extensions on $`B\otimes B'`$ with partial traces $`W,Y_i`$, and $`Y'_i=Y'_i P'`$ with $`P'`$ the support projection of $`W'`$, then with $`U_i=Y'_i-(Y_iW^{-1}\otimes I)W'`$,

```math
\mathcal F_G(Y',W')-\mathcal F_G(Y,W)=\mathcal F_G(U,W').
```

The residuals obey $`U_iP'=U_i`$ and $`\mathrm{Tr}_{B'}U_i=0`$, so the cross terms vanish. The remaining square reduces to the old score by partial trace. Every physical extension here obeys the support condition since $`-W'\le Y'_i\le W'`$.

**Measuring one observable.**

For fixed $`j`$, measure the binary effects $`(I\pm A_j^C)/2`$ on the extra input and retain the sign. The flag blocks are $`W_\pm=(W\pm Z_j)/2`$, $`Y_{i,\pm}=(Y_i\pm Y_{ij})/2`$. The flag extension has score at most one by the induction hypothesis applied to each normalized conditional input before the $`n`$ uses, then weighted by its flag probability. The residual blocks in the square completion are $`\pm H_{ij}/2`$. Since $`W_\pm\le W`$, each contributes at least $`\mathcal F_G(H_{\bullet j},W)/4`$ to the score increment by inverse comparison. Here $`H_{\bullet j}`$ is the family with $`j`$ fixed. Summing the two contributions gives

```math
\mathcal F_G(H_{\bullet j},W)\le2(1-\mathcal F_G(Y,W)).
```

For a singular block use $`(W_\pm+\epsilon I)^{-1}\ge (W+\epsilon I)^{-1}`$ and take $`\epsilon\downarrow0`$. Each residual has right support in the associated block. Zero-probability flags cause no term.

**Transmitting the extra input.**

Sending $`C`$ through $`T_t`$ gives

```math
\begin{aligned}
W'&=W\otimes\sigma+t\sum_j Z_j\otimes F_j,\\
Y'_i&=Y_i\otimes\sigma+t\sum_j Y_{ij}\otimes F_j.
\end{aligned}
```

The residuals become $`U_i=t\sum_j H_{ij}\otimes F_j`$. The completely positive comparison gives $`W'\ge(1-\alpha)W\otimes\sigma`$. For any complex coefficients $`a_j`$ and $`D=\sum_j a_j F_j`$,

```math
\mathrm{Tr}(D\sigma^{-1}D^\dagger)
\le \mu^{-1}\lVert D\rVert_2^2\le R K_\sigma(D)
=R\sum_j |a_j|^2.
```

Indeed $`h(u,v)\ge1/\lambda_{\max}`$ on this spectrum. Apply this Gram bound after factoring $`G`$, entry by entry on $`B`$ to the matrices $`\sum_i g_{\ell i}H_{ij}W^{-1/2}`$. The square completion and the bound from measuring one observable now yield

```math
\begin{aligned}
&\mathcal F_G(Y',W')-\mathcal F_G(Y,W)\\
&\quad\le\frac{t^2R}{1-\alpha}\sum_j\mathcal F_G(H_{\bullet j},W)\\
&\quad\le\frac{2Mt^2R}{1-\alpha}(1-\mathcal F_G(Y,W)).
\end{aligned}
```

The condition $`2Mt^2R\le1-\alpha`$ bounds the last expression by $`1-\mathcal F_G(Y,W)`$, closing the induction.

### From the conditional estimate to ordinary capacity

For positive $`u,v`$, define

```math
a(u,v)=\int_0^1\frac{(1-s)u}{((1-s)u+sv)^2}\,ds .
```

Thus $`a(u,v)+a(v,u)=h(u,v)`$. Convexity of the reciprocal with weights proportional to $`(1-s)u,sv`$ gives

```math
h(pu,qv)\le\frac{a(u,v)}p+\frac{a(v,u)}q .
```

Take the matrix

```math
G_{ik}=2\sum_{s,t}a(\lambda_t,\lambda_s)(F_i)_{st}(F_k)_{ts}.
```

Hermiticity makes the last factor the complex conjugate of $`(F_k)_{st}`$, so $`G`$ is positive semidefinite. BKM orthonormality gives $`\mathrm{Re}\,G=I`$ by swapping $`s,t`$. In a $`W`$ eigenbasis with positive eigenvalues $`p_k`$, apply the displayed scalar inequality to the entries of the Hermitian matrix $`V=\sum_iY_i\otimes F_i`$. Swapping both pairs of indices identifies the two terms. The result is

```math
\begin{aligned}
K_{W\otimes\sigma}(V)
&\le 2\sum_{k,l,s,t}\frac{a(\lambda_t,\lambda_s)}{p_l}|V_{ks,lt}|^2\\
&=\mathcal F_G(Y,W)\le1.
\end{aligned}
```

Sending the remaining input $`A`$ produces $`W\otimes\sigma+tV`$, lying between $`1\pm\alpha`$ times the baseline by the completely positive comparison. The [integrated entropy Hessian](bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) and its [order comparison](bkm_geometry.md#monotonicity-in-the-reference-operator) give

```math
D(W\otimes\sigma+tV\Vert W\otimes\sigma)\le\frac{t^2}{2(1-\alpha)}.
```

For any $`N`$-use input let $`\omega_k`$ be the state of the first $`k`$ outputs, with $`\omega_0=1`$. Expand the logarithms to obtain

```math
\begin{aligned}
&D(\omega_k\Vert\sigma^{\otimes k})
-D(\omega_{k-1}\Vert\sigma^{\otimes(k-1)})\\
&\qquad=D(\omega_k\Vert\omega_{k-1}\otimes\sigma).
\end{aligned}
```

The preceding bound on the increment applies with $`B`$ the first $`k-1`$ outputs, since trace preservation lets us discard future inputs. Summing gives $`D(\omega_N\Vert\sigma^{\otimes N})\le Nt^2/[2(1-\alpha)]`$. Averaging over an ensemble gives its Holevo information plus the nonnegative divergence of the average output from the same product state. Hence the total bound also applies to the Holevo information.

Taking the [regularized supremum](model.md#two-standard-capacity-facts) over block lengths proves the upper estimate in (8).

### Matching the ordinary rate exactly

For $`0\lt s\le t`$, obtain $`T_s`$ from $`T_t`$ by replacing the output by $`\sigma`$ with probability $`e=1-s/t`$. For an arbitrary block ensemble keep the independent replacement flags. Conditioned on them, each discarded output costs at most $`2\ln b`$ in label mutual information by the conditional entropy bounds. Forgetting all flags costs at most their entropy $`N h_2(e)`$ since the flags are classical. Here $`h_2`$ uses nats. After division by $`N`$ and optimization,

```math
 0\le C(T_t)-C(T_s)\le2e\ln b+h_2(e).
```

This proves continuity for positive signal, and (8) supplies continuity at zero. In particular if (8) holds throughout $`[0,2\sqrt{2r_b}]`$, with $`\kappa\to1`$ and $`\alpha=o(1)`$ uniformly, then the upper endpoint gives $`C\ge 4\kappa^2r_b/(1+\alpha)\gt r_b`$ eventually. The intermediate value theorem gives $`C=r_b`$ exactly.

## Assisted signal and choice of scales

For the two input subspaces in (5), purify a diagonal input with weight $`p=(1-\delta)/d`$ per coordinate of the first and $`l=\delta/D`$ per coordinate of the second. The marginal output is $`\sigma`$ because all $`A_i`$ are off diagonal. With reference marginal $`\rho`$ the joint output is $`\sigma\otimes\rho+tX`$, where

```math
 X=\sum_i F_i\otimes\sqrt{\rho}\,A_i^{\mathsf T}\sqrt{\rho}.
```

Its perturbation block $`X_{su}=\sqrt{2pl/h_j}\,L_j^{\mathsf T}`$ pairs the larger input weight with the smaller output eigenvalue when $`p\ge l`$. Write $`x=\lambda_s/\lambda_u`$ and $`z=p/l`$. In $`K_{\sigma\otimes\rho}(X)`$ both orientations together contribute

```math
\begin{aligned}
 S_j&=4pl\|V_j\|_{\mathrm{HS}}^2
      \frac{h(p\lambda_s,l\lambda_u)}{h_j}\\
 &=4p\|V_j\|_{\mathrm{HS}}^2
 \frac{1-x}{1-zx}\left(1-\frac{\ln z}{\ln(1/x)}\right).
\end{aligned}\qquad (9)
```

At $`zx=1`$ the product of the last two factors is $`(1-x)/\ln(1/x)`$ by continuity. The [assisted capacity formula](model.md#two-standard-capacity-facts), (7) and the lower Hessian bound give $`C_E\ge t^2\sum_j S_j/[2(1+\alpha)]`$. Dividing by (8) gives

```math
 \frac{C_E}{C}\ge\frac{1-\alpha}{1+\alpha}\sum_j S_j
 \qquad(t\gt0).\qquad (10)
```

### Choosing the spectral range

Use $`q=2`$ for all or PPT channels, $`q=3`$ for measure-and-prepare channels. Suppose $`b^q r_b\to0`$. Choose

```math
\begin{aligned}
 R&=\min\{b,(b^q r_b)^{-1/2}\},&
 \lambda_s&\propto R^{(s-1)/(b-1)},\\
 f&=\min\{g_b,\ln R\},&
 \delta&=1/\ln R .
\end{aligned}
```

Then $`R,f\to\infty`$, $`\mu\ge1/(bR)`$ and $`a_b=d+D\le b^2 g_b`$ eventually. Uniformly for $`0\le t\le2\sqrt{2r_b}`$,

```math
 \alpha^2\le1024 b^2r_b R,\qquad
 2Mt^2 R\le16 b^2r_b R .
```

Both vanish since $`b^q r_b R\le\sqrt{b^q r_b}`$. Thus (8) permits exact tuning. By (3), $`(1-\delta)\kappa^2\le p\|V_j\|_{\mathrm{HS}}^2\le1-\delta`$. Also $`1\le z=O(\ln^2 R)`$ eventually. All but $`o(b^2)`$ pairs have $`\ln(1/x)\ge\sqrt{\ln R}`$, since at most $`1+(b-1)/\sqrt{\ln R}`$ offsets fail. On those separated pairs (9) tends uniformly to four. The remaining terms are nonnegative. Equation (10) and the [output upper bound](quadratic-output.md) give $`C_E/(b^2C)\to2`$.

The witness input has entropy $`\ln m+h_2(\delta)+\delta\ln(D/m)=\ln m+o(1)`$ since $`D/m\le1+\ln R`$. The one-state case of [Shor's coding theorem](../references/RELATED_WORK.md#shor2004) therefore achieves the leading assisted rate with $`\log_2 m+o(1)`$ ebits per use. For each dimension choose rate slack $`o(b^2r_b)`$ and entanglement slack $`o(1)`$.

### A finite measurement and preparation

For $`q=3`$ the same channel has a measure-and-prepare realization. Choose independent uniform fourth roots of unity $`u_s`$. Put $`|\psi\rangle=\sum_s\sqrt{\lambda_s}u_s|s\rangle`$ and for $`j=(s,k)`$ use real coefficients

```math
 (y_{j1},y_{j2})=\sqrt{2v_j}
 \big(\mathrm{Re}(u_s\bar u_k),\mathrm{Im}(u_s\bar u_k)\big).
```

Then $`|\psi\rangle\langle\psi|=\sigma+\sum_i y_iF_i`$. The $`y_i`$ have zero means and diagonal covariance with variance $`v_j`$ on both coordinates of pair $`j`$. An unmatched phase kills a cross term between different pairs, and the second moment of each complex phase is zero. Denote these coordinate variances by $`\nu_i`$. For outcome $`u=(u_1,\ldots,u_b)`$ use the effect

```math
 4^{-b}\left(I+t\sum_i(y_i/\nu_i)A_i\right)
```

and prepare $`|\psi\rangle\langle\psi|`$. The effects sum to identity and are positive by (6) since

```math
 t^2\sum_i(y_i/\nu_i)^2
 =2t^2\sum_j 1/v_j\le t^2b^3R=o(1).
```

The moments give (5) exactly. By Carathéodory's theorem the first and symmetric second moments can be preserved with at most $`1+M+M(M+1)/2`$ outcomes. Replace the uniform prefactors by the resulting probabilities. This completes the threshold theorem.

## Can a constant times the square of the output dimension suffice?

There is a limitation specific to (3). Put $`S=\sum_j\|V_j\|_{\mathrm{HS}}^2`$. For any unit $`x`$ let $`W_x`$ have columns $`V_jx`$. The upper half of (3) makes $`W_x`$ a contraction. Averaging $`|x^\dagger V_i^\dagger V_j x|^2`$ by the Haar second moment gives

```math
\begin{aligned}
 S/d&\ge\mathbb E\,\mathrm{Tr}[(W_x^\dagger W_x)^2]\\
 &=\frac{\mathrm{Tr}[(\sum_j V_jV_j^\dagger)^2]
       +\sum_{i,j}|\mathrm{Tr}(V_i^\dagger V_j)|^2}{d(d+1)}\\
 &\ge\frac{S^2(1/D+1/m)}{d(d+1)} .
\end{aligned}
```

The last step uses the traces of two positive matrices of sizes $`D`$ and $`m`$. Hence $`S/(md)\le(1+1/d)/(1+m/D)`$. For $`d\to\infty`$, reaching $`S/(md)\to1`$ requires $`D/m\to\infty`$ in this design. Whether $`O(b^2)`$ inputs suffice for every allowed sequence remains open. The [shared-vector example](spectral-optimum.md#reaching-the-leading-coefficient-two) has $`d=1`$ and achieves the leading gain at a particular sequence of very small rates.

[Finite checks](../verification/check_attainable.py) · [How much gain does a prescribed rate cost?](rate-loss.md)
