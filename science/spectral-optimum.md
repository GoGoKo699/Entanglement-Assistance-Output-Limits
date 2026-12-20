# The exact weak-signal gain at a fixed output spectrum

[Scientific account](README.md) · [Weak-signal geometry](joint-dimensions.md) · [BKM geometry](bkm_geometry.md)

How much can the spectrum of a constant output change the gain from entanglement assistance? At a uniform output the largest weak-signal gain is $`b^2-1`$. By separating the output eigenvalues one can increase the supremum to $`(b-1)(2b+1)`$. A construction with $`1+\binom b2`$ input dimensions already reaches the leading term and can do so with vanishing entanglement cost per use.

## The spectral formula

Fix a positive definite state $`\sigma`$ on $`b\ge2`$ output dimensions, with eigenvalues $`\lambda_1,\ldots,\lambda_b`$. Let $`L`$ be a Hermiticity-preserving linear map with traceless values whose restriction to input states is nonconstant. Write

```math
\begin{aligned}
T_t(X)&=\mathrm{Tr}(X)\sigma+tL(X),\\
G_\sigma(L)&=\lim_{t\to0}\frac{C_E(T_t)}{C(T_t)} .
\end{aligned}
```

The limit keeps the input dimension $`a`$, $`\sigma`$ and $`L`$ fixed. All information quantities use natural logarithms except for entanglement costs in ebits. For positive $`u,v`$, set

```math
\begin{aligned}
h(u,v)&=\frac{\ln u-\ln v}{u-v},\qquad h(u,u)=1/u,\\
f(u,v)&=\max_{0\le p\le1}
\frac{p(1-p)\,h(pu,(1-p)v)}{h(u,v)} .
\end{aligned}
```

The expression vanishes continuously at both endpoints since the logarithmic divergence is multiplied by a vanishing weight. It is $`1/2`$ at $`p=1/2`$. A maximum lies in the interior. Swapping $`p`$ and $`1-p`$ shows that $`f`$ is symmetric.

**Theorem.** Allowing every finite input dimension, the maximum at this spectrum is

```math
\max_{a,L}G_\sigma(L)
=b-1+4\sum_{s\lt d}f(\lambda_s,\lambda_d).
```

The diagonal directions give $`b-1`$. The two Hermitian directions joining each pair of output levels contribute jointly, and the optimizing input can realize all the pair maxima at once.

### Normalization and the joint quadratic form

Let $`c`$ and $`R>0`$ be the center and radius of the smallest enclosing ball of the state image of $`L`$ in the norm $`\sqrt{K_\sigma}`$. Define $`L_0(X)=(L(X)-\mathrm{Tr}(X)c)/R`$. For a pure input and reference state $`\psi`$, let $`\rho_A`$ and $`\rho`$ be the respective marginals. The [weak-signal formula](joint-dimensions.md#the-weak-signal-capacity-ratio) gives

```math
\begin{aligned}
G_\sigma(L)
&=\max_\psi\left[K_{\rho\otimes\sigma}(Y)
                -K_\sigma(L_0(\rho_A))\right],\\
Y&=(\mathrm{id}\otimes L_0)(\psi).
\end{aligned}
```

Indeed the ordinary capacity has leading coefficient $`R^2/2`$ by the maximum ensemble variance formula. The channels are measure-and-prepare for all sufficiently small $`|t|`$, so [Shor's additivity theorem](../references/RELATED_WORK.md#shor2002) gives $`C=\chi`$. The [assisted formula](../references/RELATED_WORK.md#bsst2002) uses the joint perturbation with its product marginal subtracted. Expanding its squared norm gives the displayed difference since $`p\,h(pu,pv)=h(u,v)`$. Subtracting the center cancels from this difference of perturbations.

All calculations use the Schmidt support. Conjugation by $`\rho^{-1/2}\otimes\sigma^{-1/2}`$ cancels the Schmidt factors and leaves a compression of the conjugated Choi matrix. This gives uniform control of the entropy expansion at fixed $`a,\sigma,L`$ even as Schmidt weights vanish. It does not require uniformity over spectra or dimensions.

### Upper bound for each pair of levels

Choose a real $`K_\sigma`$-orthonormal basis $`F_\ell`$ of traceless Hermitian matrices, split into diagonal and off-diagonal directions in a fixed eigenbasis of $`\sigma`$. In the expansion

```math
L_0(X)=\sum_\ell\mathrm{Tr}(A_\ell X)F_\ell
```

every $`A_\ell`$ is a Hermitian contraction. For any unit vector $`w`$, the vector of expectations $`(\langle w|A_\ell|w\rangle)_\ell`$ has Euclidean length at most one by normalization. Let $`p_i>0`$ be the Schmidt weights. In the following sums, every input observable denotes its compression to the Schmidt support in the input Schmidt basis. The output block of $`Y`$ at reference indices $`i,j`$ is

```math
\sqrt{p_i p_j}\sum_\ell (A_\ell)_{ji}F_\ell .
```

Discard the nonnegative subtracted term in the formula for $`G_\sigma`$. The diagonal basis stays orthogonal in each block because $`h(p_i \lambda_s,p_j \lambda_s)=h(p_i,p_j)/\lambda_s`$. Each of the $`b-1`$ diagonal directions therefore contributes at most one,

```math
\begin{aligned}
\sum_{i,j}p_i p_j h(p_i,p_j)|(A_\ell)_{ji}|^2
&\le \sum_{i,j}\frac{p_i+p_j}{2}|(A_\ell)_{ji}|^2\\
&=\mathrm{Tr}(\rho A_\ell^2)\le 1 .
\end{aligned}
```

The inequality follows by integrating the chord bound for the convex function $`1/x`$ along the segment from $`p_i`$ to $`p_j`$.

For $`s\lt d`$, put $`u=\lambda_s`$, $`v=\lambda_d`$, $`E=|s\rangle\langle d|`$. The two orthonormal directions and their respective observables $`A,B`$ give

```math
F_1=\frac{E+E^\dagger}{\sqrt{2h(u,v)}},
\qquad
F_2=\frac{\mathrm{i}(E-E^\dagger)}{\sqrt{2h(u,v)}},
\qquad D=A+\mathrm{i}B .
```

The coefficient at $`E`$ uses $`D`$ and that at $`E^\dagger`$ uses $`D^\dagger`$. Interchanging $`i,j`$ in the second contribution makes the two equal. Their sum obeys

```math
\begin{aligned}
&\sum_{i,j}\frac{p_i p_j h(p_i u,p_j v)}{h(u,v)}|D_{ji}|^2\\
&\quad\le f(u,v)\sum_{i,j}(p_i+p_j)|D_{ji}|^2\\
&\quad=f(u,v)\mathrm{Tr}\big[\rho(D^\dagger D+DD^\dagger)\big]\\
&\quad\le4f(u,v).
\end{aligned}
```

The first step uses homogeneity with $`p=p_i/(p_i+p_j)`$. The last uses $`D^\dagger D+DD^\dagger=2(A^2+B^2)\le4I`$. Summing proves the upper bound.

### Attainment at every fixed spectrum

Give each of the $`N=\binom b2`$ output pairs an input qubit in a fixed order. For pair $`j`$ choose the observables

```math
A_j=Z_1\cdots Z_{j-1}X_j,\qquad
B_j=-Z_1\cdots Z_{j-1}Y_j ,
```

where $`X,Y,Z`$ are the Pauli matrices and all unused factors carry identities. For the diagonal directions take $`Z_1\cdots Z_N\otimes H_\ell`$, with $`b-1`$ traceless anticommuting Hermitian unitaries $`H_\ell`$ on an extra register. For example, on $`\lceil(b-1)/2\rceil`$ extra qubits take the first $`b-1`$ terms in the list $`X_1,Y_1,Z_1X_2,Z_1Y_2,\ldots`$ with preceding $`Z`$ strings.

These operators satisfy the [spin-unitary relations](../references/RELATED_WORK.md#farenick2021). Every real combination with coefficient vector $`w`$ squares to $`\Vert w\Vert_2^2 I`$. It follows by Euclidean duality that the image of states has radius at most one about zero. Each generator has eigenvalues $`\pm1`$ by tracelessness, giving two opposite coordinate vectors in the image. The center is zero and the radius is exactly one.

Take a product marginal with qubit weights $`(p,1-p)`$ maximizing the corresponding $`f(u,v)`$ and with the extra register maximally mixed. Purify this marginal in the product basis. All coordinate expectations vanish. Each diagonal generator preserves the marginal eigenspaces and squares to the identity, giving equality in the diagonal bound. For each pair,

```math
D_j=2Z_1\cdots Z_{j-1}|1\rangle\langle0|_j .
```

Its nonzero matrix elements have modulus two and carry $`0`$ to $`1`$. For fixed spectator indices of probability $`w`$, the two weights are $`wp,w(1-p)`$. Homogeneity reduces this contribution to $`4w f(u,v)`$. Summing the spectator probabilities gives $`4f(u,v)`$ for each pair. This proves attainment with finite input dimension.

## Optimizing over the spectrum

At $`u=v`$ the diagonal scalar inequality gives $`f(u,u)=1/2`$. In general the [Schmidt-weight inequality](bkm_geometry.md#the-schmidt-weight-inequality) bounds the objective by $`\max(p,1-p)`$, hence $`f\le1`$. For fixed $`0\lt p\lt 1`$, put $`x=u/v`$ and $`z=p/(1-p)`$. Direct substitution gives

```math
\frac{p(1-p)h(pu,(1-p)v)}{h(u,v)}
=p\,\frac{1-x}{1-zx}
  \left(1-\frac{\ln z}{\ln(1/x)}\right).
```

The expression extends continuously at removable singularities. It tends to $`p`$ as $`x\downarrow0`$. Taking $`p`$ arbitrarily close to one proves $`f(u,v)\to1`$. A geometric spectrum with successive small-to-large ratios tending to zero separates every distinct pair. Thus

```math
\begin{aligned}
\max_{a,L}G_{I/b}(L)&=b^2-1,\\
\sup_{a,\sigma,L}G_\sigma(L)&=(b-1)(2b+1).
\end{aligned}
```

In the second line the supremum is over positive definite spectra. It is approached as the spectrum becomes singular. The weak-signal limit is taken first for each fixed spectrum. The [global bound](gain-remainder.md) puts this benchmark within an absolute constant of the unrestricted optimum. For [a qubit output](qubit-optimum.md), the unrestricted value exceeds five.

## A smaller input using a shared vector

Choose $`1\le m\le\min\{a-1,\binom b2\}`$ distinct unordered output pairs and orient them so that the row eigenvalue $`u_j=\lambda_{s_j}`$ is smaller than the column eigenvalue $`v_j=\lambda_{d_j}`$, using a strictly ordered spectrum. On input basis vectors indexed $`0,1,\ldots,m`$ set

```math
\begin{aligned}
L(|0\rangle\langle j|)
 &=\sqrt{2/h(u_j,v_j)}\,|s_j\rangle\langle d_j|,\\
L(|j\rangle\langle0|)
 &=L(|0\rangle\langle j|)^\dagger .
\end{aligned}
```

Set all other matrix units to zero, including any unused input levels. The state image is centrally symmetric by a sign flip on the common input vector $`0`$. For any unit input vector $`w`$,

```math
K_\sigma(L(|w\rangle\langle w|))
=4|w_0|^2\sum_{j=1}^m|w_j|^2\le1 .
```

Equality holds for a balanced superposition of the common vector and a leaf. Convexity extends the upper bound to mixed inputs. Varying the phase on a single leaf produces both Hermitian directions for its pair, so the affine dimension is exactly $`2m`$.

The coordinate observables in the preceding pair basis are the two Pauli matrices $`X,-Y`$ on each input pair $`0,j`$, extended by zero elsewhere. For each of the $`2m`$ observables $`A_\ell`$, measure the effects $`(I\pm A_\ell)/(4m)`$ and prepare the corresponding states $`\sigma\pm2mtF_\ell`$. The effects sum to the identity. The states have unit trace and are positive for sufficiently small $`|t|`$. Summing the prepared outputs gives exactly $`T_t`$.

Give vector $`0`$ Schmidt weight $`p=1-\delta`$ and every leaf weight $`q=\delta/m`$, with $`0\lt \delta\lt 1`$. The marginal perturbation vanishes. The joint quadratic form of this purification is

```math
\sum_{j=1}^m 4pq\frac{h(pu_j,qv_j)}{h(u_j,v_j)}
\ \longrightarrow\ 4mp
```

as the spectrum separates at fixed $`\delta`$. The identity in the previous section holds for arbitrary positive $`p,q`$ with $`z=p/q`$ replacing $`p/(1-p)`$, by homogeneity. Letting $`\delta\downarrow0`$ gives a supremum of at least $`4m`$.

### Prescribing the affine dimension

Fix $`a,b\ge2`$ and $`2\le r\le\min(a^2-1,b^2-1)`$. Choose

```math
m=\min\left\{a-1,\lfloor r/2\rfloor,\binom b2\right\}.
```

If $`2m\lt r`$, extend the two independent families of traceless input observables and traceless Hermitian output directions to $`r`$ members each. Give the new terms arbitrarily small nonzero coefficients. The map on traceless Hermitian inputs has rank $`r`$ by independence on both sides, and states span the trace-one affine space. At each fixed spectrum the enclosing radius varies continuously by uniform convergence on the compact input state set. The quadratic score of the fixed purification also varies continuously. The general [measure-and-prepare realization](joint-dimensions.md#the-weak-signal-capacity-ratio) still applies. Full output support persists for small $`|t|`$.

The supremum of $`C_E/C`$ at these exact parameters is therefore at least $`4m\ge\min(a,r)`$. Indeed $`4(a-1)\ge a`$, $`4\lfloor r/2\rfloor\ge r`$ and $`4\binom b2\ge b^2-1`$. For $`r=1`$ use one nonconstant input observable and one nonzero traceless output direction. Then $`C_E\ge C>0`$ for sufficiently small nonzero $`t`$.

### Sharp input coefficient for weak signals

For fixed $`a,b`$ and every admissible $`\sigma,L`$, one has $`G_\sigma(L)\le4(a-1)`$. To prove this, return to $`L_0`$ and set $`V_{ij}=L_0(|i\rangle\langle j|)`$. The diagonal reference blocks, including the marginal subtraction, give the variance

```math
\sum_{i\lt j}p_ip_j K_\sigma(V_{ii}-V_{jj})
\le4\sum_{i\lt j}p_ip_j .
```

Averaging the squared norm of the image of $`(|i\rangle+e^{\mathrm{i}\theta}|j\rangle)/\sqrt2`$ over the phase gives

```math
\frac14 K_\sigma(V_{ii}+V_{jj})
+\frac12 K_\sigma(V_{ij})\le1 .
```

By the Schmidt-weight inequality the two off-diagonal blocks for this pair contribute at most $`4\max(p_i,p_j)`$. Using $`p_ip_j\le\min(p_i,p_j)`$ yields an upper bound of $`4\sum_{i\lt j}(p_i+p_j)=4(k-1)`$ for Schmidt rank $`k\le a`$. The shared-vector construction gives equality in supremum over $`\sigma,L`$ whenever $`a-1\le\binom b2`$.

## Finite signals with vanishing entanglement cost

The preceding construction permits explicit nonzero signal strengths. For a shared purification with weights $`p=1-1/b`$, $`q=1/(bm)`$, the [limited-assistance coding formula](../references/RELATED_WORK.md#shor2004) applied to a singleton ensemble achieves $`I(R:B)`$ at an entanglement cost per use of

```math
E_b=h_2(1/b)+\frac{\log_2 m}{b},
```

where $`h_2`$ is binary entropy in bits. This vanishes for $`m\le\binom b2`$. The [entropy bounds at the maximally mixed baseline](finite-entanglement.md) concern a different choice of spectrum.

### Uniform error bounds for these examples

Let $`u_{\min}`$ be the smallest output eigenvalue and choose $`t\ne0`$ so that $`\alpha=2m|t|/u_{\min}\lt 1`$. Each unit output direction satisfies $`\Vert F_\ell\Vert_\infty\le\Vert F_\ell\Vert_2\le1`$ in operator and Hilbert–Schmidt norms, since $`h(\lambda_s,\lambda_d)\ge1`$. Each prepared state lies between $`(1-\alpha)\sigma`$ and $`(1+\alpha)\sigma`$ in positive order. The joint state satisfies the same comparison with $`\rho\otimes\sigma`$. Indeed conjugating its perturbation by the inverse square root of this product on its support gives

```math
t\sum_{\ell=1}^{2m}
 A_\ell^{\mathsf T}\otimes
 \sigma^{-1/2}F_\ell\sigma^{-1/2},
```

with compressed input observables. The operator norm is at most $`\alpha`$ by the triangle inequality.

Apply [entropy Hessian integration](bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) and the order comparison along these segments. The output marginal of the shared input is $`\sigma`$. Write $`W`$ for its joint quadratic form from the shared-vector calculation. Then

```math
\begin{aligned}
\frac{t^2}{2(1+\alpha)}
 &\le C(T_t)\le\frac{t^2}{2(1-\alpha)},\\
I(R:B)&\ge\frac{W t^2}{2(1+\alpha)},\\
\frac{I(R:B)}{C(T_t)}
 &\ge W\frac{1-\alpha}{1+\alpha}.
\end{aligned}
```

For the ordinary upper bound compare all outputs with $`\sigma`$ and use additivity. For the ordinary lower bound take the two opposite images of balanced superpositions with opposite relative signs. Both have unit squared radius and their mean is the baseline.

### A polynomial ordinary rate

For even $`b\ge4`$ take $`n=b/2`$ copies each of $`u\lt v`$ with $`u/v=b^{-6}`$ and $`n(u+v)=1`$. Use all $`m=n^2`$ cross pairs, $`a=m+1`$, and $`t=b^{-10}`$. Only the cross pairs enter the map, so ties within each group have no effect. With $`x=u/v`$ and $`z=p/q`$ we have $`1\lt z\le b^3`$ and $`zx\lt 1`$. Each pair contributes

```math
4pq\frac{h(pu,qv)}{h(u,v)}
=4p\,\frac{1-x}{1-zx}
 \left(1-\frac{\ln z}{\ln(1/x)}\right)
\ge2p .
```

Since $`u=2/[b(b^6+1)]\ge b^{-7}`$, we have $`\alpha\le1/(2b)`$. The ordinary rate is $`\Theta(b^{-20})`$ and the achievable gain is $`\Omega(b^2)`$ at a cost tending to zero.

At $`b=64`$ this uses $`1025`$ input dimensions and approximately $`0.272365`$ ebits per use. For an independent evaluation of the mutual information, group the affected joint entries into $`n`$ identical blocks. Each couples a central diagonal entry $`pu`$ to $`n`$ entries $`qv`$ with equal coupling $`t\sqrt{2pq/h(u,v)}`$. Only the normalized sum of those leaf vectors couples to the center. The two changed eigenvalues in each block are

```math
\lambda_\pm=\frac{pu+qv\pm
\sqrt{(pu-qv)^2+8nt^2pq/h(u,v)}}{2}.
```

Writing $`g(y)=y\ln y`$, the mutual information is $`n[g(\lambda_+)+g(\lambda_-)-g(pu)-g(qv)]`$. High precision gives about $`8.43552\times10^{-34}`$ nats per use. Dividing by the upper bound for ordinary capacity gives approximately $`2233.79`$. The ordinary rate itself is about $`3.8\times10^{-37}`$ nats per use.

### Reaching the leading coefficient two

Use all $`m=\binom b2`$ pairs and $`a=m+1`$ with a normalized geometric spectrum whose adjacent small-to-large ratio is $`\exp[-(\ln b)^2]`$. Now take $`t=u_{\min}/(2mb)`$, so $`\alpha=1/b`$. For large $`b`$ each pair satisfies $`zx\lt 1`$ and $`\ln(1/x)\ge(\ln b)^2`$, while $`\ln z\le3\ln b`$. The same estimate gives

```math
\frac{I(R:B)}{C(T_t)}
\ge 4mp\left(1-\frac{3}{\ln b}\right)
       \frac{1-1/b}{1+1/b}
=(2-o(1))b^2 .
```

Thus a sequence of finite channels reaches the leading coefficient with vanishing shared entropy per use. The smallest output eigenvalue, and hence the ordinary rate in this example, decreases faster than any inverse polynomial.

The [rate bound](quadratic-output.md#the-rate-cost-of-approaching-two) shows which part of this decay is unavoidable. Every sequence reaching the leading coefficient has $`C=o(b^{-2})`$ and $`C_E=o(1)`$. The faster decay above is a feature of this construction. With input dimension at most $`b^2g_b`$ for any $`g_b\to\infty`$, [every positive rate sequence](attainable-rates.md) satisfying $`C=o(b^{-2})`$ is attainable at leading coefficient two. Restricting to measure-and-prepare channels changes the condition to $`C=o(b^{-3})`$.
