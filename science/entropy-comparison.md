# A quadratic comparison for relative entropy

[BKM geometry](bkm_geometry.md) · [Output-dimension bound](output_bound.md)

Averaging the Bogoliubov–Kubo–Mori (BKM) and symmetric logarithmic derivative (SLD) metrics gives an upper bound on relative entropy. This average changes how the Schmidt coefficients enter the channel estimate. For a squared output radius $`M`$ in the BKM metric and $`r`$ independent Hermitian output directions, the resulting joint quadratic bound is $`rM`$. The [BKM-only calculation](output_bound.md#complete-amplification-through-output-coordinates) gives $`2rM`$.

All spaces are finite dimensional and logarithms are natural. We use the [BKM Hessian formula](bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) as in [Gao–Rouzé](../references/RELATED_WORK.md#gaorouze2022) and [Wolff et al.](../references/RELATED_WORK.md#wolff2025). We prove the comparison and the corresponding Schmidt-weight inequality below.

## The two metrics

For $`\tau>0`$ with eigenvalues $`\mu_s`$, define the following weights for $`u,v>0`$.

```math
\begin{aligned}
h(u,v)&=\int_0^1\frac{dt}{(1-t)u+tv},\\
j(u,v)&=\frac12\left(h(u,v)+\frac{2}{u+v}\right).
\end{aligned}
```

Here $`h(u,v)=(\ln u-\ln v)/(u-v)`$ for distinct arguments and $`h(u,u)=1/u`$. For any complex matrix $`X`$ in this eigenbasis, write

```math
\begin{aligned}
K_\tau(X)&=\sum_{s,t}h(\mu_s,\mu_t)|X_{st}|^2,\\
S_\tau(X)&=\sum_{s,t}\frac{2|X_{st}|^2}{\mu_s+\mu_t},\\
J_\tau(X)&=\frac{K_\tau(X)+S_\tau(X)}{2}\\
&=\sum_{s,t}j(\mu_s,\mu_t)|X_{st}|^2.
\end{aligned}
```

The subscripts distinguish the SLD form $`S_\tau`$ and the average $`J_\tau`$ from entropy and binary Holevo information. For a difference of states, the SLD weights also appear in the measured chi-squared divergence of [Flammia–O'Donnell](../references/RELATED_WORK.md#flammia2024). Convexity of the reciprocal in the integral for $`h`$ gives $`S_\tau\le J_\tau\le K_\tau`$.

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

## Relative entropy comparison

**Theorem 1.** Let $`P,\tau\ge0`$ satisfy $`\mathrm{supp}(P)\subseteq\mathrm{supp}(\tau)`$. Restrict all operators to the support of $`\tau`$ and put $`X=P-\tau`$. Neither operator needs to have unit trace. Then

```math
\begin{aligned}
D_{\mathrm{ext}}(P\Vert\tau)
&=\mathrm{Tr}\bigl[P(\ln P-\ln\tau)-P+\tau\bigr]\\
&\le J_\tau(X).
\end{aligned}
```

We use $`0\ln0=0`$. The bound is exact at $`P=0`$. We give two proofs. The first uses only the scalar kernel. The second controls the excess over $`K_\tau(X)/2`$ using the variational formula for $`S_\tau(X)/2`$.

### Short proof by a Gram representation

The kernel $`j(u,v)`$ is the inner product of the real vectors

```math
 v_u(s)=\left(\frac{1}{\sqrt2(u+s)},e^{-su}\right)
```

in the direct sum of two copies of $`L^2(0,\infty)`$. This follows from the [resolvent formula](bkm_geometry.md#the-quadratic-form). In the eigenbasis of $`\tau`$, entrywise multiplication by $`[j(\mu_i,\mu_j)]`$ therefore preserves positivity by the Schur product theorem. Consequently cross terms in $`J_\tau(P)`$ between positive summands of $`P`$ are nonnegative.

Take one positive eigenvalue $`\lambda`$ of $`P`$ with unit eigenvector $`w`$. Let $`U`$ take values $`\mu_i/\lambda`$ with probabilities $`|\langle i|w\rangle|^2`$ and let $`U'`$ be an independent copy. By homogeneity and the nonnegative squared distance between $`\mathbb E v_U`$ and $`v_1`$,

```math
\begin{aligned}
 J_\tau(\lambda|w\rangle\langle w|)
 &=\lambda\,\mathbb E j(U,U')\\
 &\ge\lambda\bigl(2\mathbb E j(U,1)-1\bigr)\\
 &\ge\lambda(1-\mathbb E\ln U).
\end{aligned}
```

The scalar step holds for every $`u>0`$, since

```math
2j(u,1)-2+\ln u
 =u\left(h(u,1)-\frac{2}{u+1}\right)\ge0 .
```

Summing over positive eigenvalues gives $`J_\tau(P)\ge\mathrm{Tr}[P(I+\ln P-\ln\tau)]`$. In the quadratic expansion of $`J_\tau(P-\tau)`$, the cross term equals $`-2\mathrm{Tr}\,P`$ and $`J_\tau(\tau)=\mathrm{Tr}\,\tau`$. This proves Theorem 1, including singular $`P`$. $`\square`$

### Second proof by integrating spectral projections

#### A scalar remainder inside a trace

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

#### Integrating the negative eigenvalues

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

#### A single test matrix for the integral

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

### Normalized states and the logarithmic bound

For density matrices $`\rho,\sigma`$ with $`\mathrm{supp}(\rho)\subseteq\mathrm{supp}(\sigma)`$, set $`d=J_\sigma(\rho-\sigma)`$. Theorem 1 implies

```math
D(\rho\Vert\sigma)\le\ln(1+d).
```

Indeed, take $`P=s\rho`$ and $`\tau=\sigma`$ for $`s>0`$. Since $`j(u,u)=1/u`$, the inner product associated to $`J_\sigma`$ pairs $`\sigma`$ with a Hermitian matrix by taking its trace. Thus $`\rho-\sigma`$ is orthogonal to $`\sigma`$, whose squared norm is one. Theorem 1 becomes

```math
\begin{aligned}
sD(\rho\Vert\sigma)+s\ln s-s+1
&\le s^2d+(s-1)^2,\\
D(\rho\Vert\sigma)&\le s(1+d)-1-\ln s .
\end{aligned}
```

Choosing $`s=1/(1+d)`$ gives the logarithmic bound.

### Optimal weight in the average

Suppose a convex combination $`\alpha K_\sigma+(1-\alpha)S_\sigma`$ upper bounds relative entropy on all pairs of density matrices, evaluated at their difference. Then $`\alpha\ge1/2`$. To see this, let

```math
\sigma=\begin{pmatrix}q&0\\0&1-q\end{pmatrix},
\quad
X=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\quad 0\lt q\lt 1/2 .
```

For $`|\epsilon|\lt \sqrt{q(1-q)}`$ the matrix $`\rho=\sigma+\epsilon X`$ is a state. At fixed $`q`$, the Hessian formula gives $`D(\rho\Vert\sigma)/\epsilon^2\to K_\sigma(X)/2`$ as $`\epsilon\to0`$. Hence

```math
\frac12\le\alpha+(1-\alpha)\frac{S_\sigma(X)}{K_\sigma(X)}
=\alpha+(1-\alpha)\frac{2}{h(q,1-q)} .
```

Now send $`q\downarrow0`$. The last fraction tends to zero. The necessity also holds for the logarithmic version because $`\ln(1+d)\le d`$.

## Schmidt weights

**Lemma 2.** For $`p,q,u,v>0`$,

```math
pq\,j(pu,qv)\le\frac{p+q}{2}\,h(u,v).
```

**Proof.** Homogeneity reduces the claim to $`p+q=1`$. Write $`x=pu`$, $`y=qv`$, $`z=(x-y)/(x+y)`$ and $`w=p-q`$. Exchanging the two pairs if necessary gives $`z\ge0`$. Put $`f(s)=\operatorname{arctanh}(s)`$ and $`a(s)=f(s)/s`$ with $`a(0)=1`$. Direct substitution yields

```math
\begin{aligned}
h(x,y)&=\frac{2a(z)}{x+y},\\
\frac{h(u,v)}{pq}
&=\frac{4}{x+y}\frac{f(z)-f(w)}{z-w}.
\end{aligned}
```

Use the derivative when $`z=w`$. It suffices to show that the divided difference is at least $`(1+a(z))/2`$.

The derivative $`f'(s)=1/(1-s^2)`$ is increasing on $`[0,1)`$. Hence $`a(s)`$, its average from zero to $`s`$, is increasing there and is at least one. For $`w\ge0`$, convexity gives a divided difference at least $`a(z)`$. For $`w=-t\lt 0`$, oddness gives

```math
\frac{f(z)-f(w)}{z-w}
=\frac{za(z)+ta(t)}{z+t}.
```

When $`t\ge z`$ this average is at least $`a(z)`$. When $`t\lt z`$, the weight on $`a(z)`$ exceeds one half and $`a(t)\ge1`$. This proves the claim in all cases. $`\square`$

## Output coordinates

**Corollary 3.** Let $`\tau>0`$ and let $`\Delta`$ be a Hermiticity-preserving complex linear map with an expansion

```math
\Delta(X)=\sum_{j=1}^n\mathrm{Tr}(H_jX)F_j ,
```

where $`H_j`$ are Hermitian and $`F_j`$ are Hermitian and orthonormal for $`K_\tau`$. For a pure reference–input state $`\psi`$ with marginals $`\rho_R,\rho_A`$ define $`Y=(\mathrm{id}_R\otimes\Delta)(\psi)`$. Then

```math
\begin{aligned}
J_{\rho_R\otimes\tau}(Y)
&\le\sum_{j=1}^n\mathrm{Tr}(\rho_A H_j^2)\\
&\le\sum_{j=1}^n\Vert H_j\Vert_\infty^2\\
&\le n\sup_{\alpha\in\mathcal S(A)}K_\tau(\Delta(\alpha)).
\end{aligned}
```

The first two estimates allow a different bound on each coordinate.

**Proof.** Restrict to the Schmidt support and write $`|\psi\rangle=\sum_k\sqrt{p_k}|k\rangle_R|k\rangle_A`$, with all $`p_k>0`$ and $`\sum_k p_k=1`$. Put $`Z_{kl}=\Delta(|k\rangle\langle l|)`$. In the product eigenbasis of $`\rho_R\otimes\tau`$, Lemma 2 gives

```math
\begin{aligned}
J_{\rho_R\otimes\tau}(Y)
&=\sum_{k,l,s,t}p_kp_l\,j(p_k\mu_s,p_l\mu_t)
  |(Z_{kl})_{st}|^2\\
&\le\sum_{k,l}\frac{p_k+p_l}{2}K_\tau(Z_{kl})\\
&=\sum_{j,k,l}\frac{p_k+p_l}{2}|(H_j)_{lk}|^2.
\end{aligned}
```

The last identity is Parseval's formula. The sesquilinear BKM inner product is real on Hermitian pairs, so the real orthonormal basis is complex orthonormal on its complex span. For the input Schmidt projection $`P_A`$, Hermiticity of $`H_j`$ gives

```math
\begin{aligned}
\sum_{k,l}\frac{p_k+p_l}{2}|(H_j)_{lk}|^2
&=\mathrm{Tr}\bigl[\rho_A(P_AH_jP_A)^2\bigr]\\
&\le\mathrm{Tr}(\rho_AH_j^2).
\end{aligned}
```

The difference is the expectation of $`P_AH_j(I-P_A)H_jP_A\ge0`$. Finally, testing Parseval's formula on an eigenstate for an eigenvalue of largest modulus of $`H_j`$ bounds its squared norm by the stated supremum. $`\square`$

For a channel $`T`$, write $`R_Z(X)=\mathrm{Tr}(X)Z`$. Each real coordinate functional of $`T-R_Z`$ on Hermitian inputs has a unique Hermitian representative $`H_j`$ under the trace pairing, for any Hermitian $`Z`$. Extending by complex linearity gives the required expansion, as in the [output-coordinate construction](output_bound.md#complete-amplification-through-output-coordinates). Two choices will be useful.

- If $`Z=\sigma`$ belongs to the output image, take a real $`K_\tau`$-orthonormal basis of the span of the translated image. Then $`n=r`$ is the real affine dimension of that image, and the last bound is $`rM`$ with $`M=\sup_{\alpha\in\mathcal S(A)}K_\tau(T(\alpha)-\sigma)`$.
- If $`Z=\tau`$, the operator $`\tau`$ can be unnormalized and outside the image. Any $`K_\tau`$-orthonormal Hermitian basis of the full output space works, with $`n=b^2`$ for output dimension $`b`$. In this case $`Y=\omega-\rho_R\otimes\tau`$ for $`\omega=(\mathrm{id}_R\otimes T)(\psi)`$. The [product-reference identity](output_bound.md#from-the-quadratic-bound-to-capacities), Theorem 1 and Corollary 3 give

```math
\begin{aligned}
I(R:B)_\omega
&\le D_{\mathrm{ext}}(\omega\Vert\rho_R\otimes\tau)\\
&\le J_{\rho_R\otimes\tau}(Y)\\
&\le\sum_{j=1}^{b^2}\mathrm{Tr}(\rho_A H_j^2).
\end{aligned}
```

## Shifting the reference

The map associated to $`J_\tau`$ is

```math
\begin{aligned}
\mathcal J_\tau&=\tfrac12(D\log_\tau+\Phi_\tau^{-1}),\\
\Phi_\tau^{-1}(F)&=2\int_0^\infty e^{-s\tau}F e^{-s\tau}\,ds .
\end{aligned}
```

The second formula follows in an eigenbasis. Both summands preserve positive semidefinite matrices, are self-adjoint for the Hilbert–Schmidt inner product and send $`\tau`$ to $`I`$.

For the same $`\omega`$, now put $`Y=\omega-\rho_R\otimes\sigma`$ and $`\tau=\sigma+F>0`$ with $`F\ge0`$. On the Schmidt support, homogeneity of $`j`$ gives

```math
\mathcal J_{\rho_R\otimes\tau}(\rho_R\otimes F)
=I_R\otimes\mathcal J_\tau(F).
```

Consequently, writing $`Q=\rho_R\otimes\tau`$, the product-reference identity and Theorem 1 imply

```math
\begin{aligned}
I(R:B)_\omega
&\le D_{\mathrm{ext}}(\omega\Vert Q)
 \le J_Q(\omega-Q)\\
&=J_Q(Y)+J_\tau(F)\\
&\quad+2\mathrm{Tr}\bigl[(\sigma-\omega_B)\mathcal J_\tau(F)\bigr]\\
&\le J_Q(Y)+2\mathrm{Tr}F-J_\tau(F).
\end{aligned}
```

For the last step, substitute $`\sigma=\tau-F`$ and use $`\mathrm{Tr}[\omega_B\mathcal J_\tau(F)]\ge0`$. This estimate allows $`F`$ and $`\sigma`$ to have different eigenbases.
