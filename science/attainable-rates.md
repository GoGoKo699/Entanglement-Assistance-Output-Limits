# Which rates can approach the leading coefficient two?

[Scientific account](README.md) · [Capacity model](model.md) · [Rate converse](quadratic-output.md#the-rate-cost-of-approaching-two) · [Fixed additive window](gain-remainder.md#rates-within-a-fixed-additive-window)

Suppose $`C_E/(b^2 C)\to2`$ as the output dimension $`b`$ grows. The [rate converse](quadratic-output.md#the-rate-cost-of-approaching-two) forces $`b^2 C\to0`$. Every positive ordinary rate sequence obeying this condition is attainable when the sender dimension may grow without restriction.

**Theorem.** For every positive sequence $`r_b=o(b^{-2})`$, there are channels $`T_b`$ with finite input dimension and effective output dimension $`b`$ for all sufficiently large $`b`$ such that

```math
C(T_b)=r_b,\qquad C_E(T_b)=(2+o(1))b^2r_b.
```

For example, $`r_b=1/(b^2\ln b)`$ gives $`C_E\sim2/\ln b`$ nats per use. Requiring gain at least $`2b^2-b-2`$ would impose the much smaller rate scale in the [fixed additive window theorem](gain-remainder.md#rates-within-a-fixed-additive-window).

This construction uses $`2^{b^2-1}`$ input dimensions and unlimited preshared entanglement for the assisted code. The proof makes no claim about the entanglement-breaking subclass.

The proof needs control of the ordinary capacity even for signal states entangled across uses. We show that a remaining input of a partially transmitted block satisfies a quadratic bound independent of the number of outputs already received. This bounds the extra information in each successive output.

## Channel and two estimates

Let $`\sigma=\operatorname{diag}(\lambda_1,\dots,\lambda_b)\gt 0`$ be a state, $`\mu=\lambda_{\min}`$, $`R=\lambda_{\max}/\mu`$, $`m=b^2-1`$. Write $`E_{st}`$ for the output matrix units. Let $`F_1,\ldots,F_m`$ be a real orthonormal basis for the traceless Hermitian matrices in the [BKM metric](bkm_geometry.md#the-quadratic-form) $`K_\sigma`$. Use diagonal directions and the pair

```math
F_{st,1}=\frac{E_{st}+E_{ts}}{\sqrt{2h(\lambda_s,\lambda_t)}},
\qquad
F_{st,2}=\frac{i(E_{st}-E_{ts})}{\sqrt{2h(\lambda_s,\lambda_t)}}
\quad(s\lt t),
```

where $`h(u,v)=(\ln u-\ln v)/(u-v)`$ with the continuous value $`h(u,u)=1/u`$. On an $`m`$-mode fermionic Fock space of dimension $`2^m`$, let $`c_i`$ be the annihilation operators and $`\Gamma_i=c_i+c_i^\dagger`$. The $`\Gamma_i`$ are Hermitian anticommuting unitaries and are real symmetric in the occupation basis. Take

```math
\begin{aligned}
T_t(X)&=\operatorname{Tr}(X)\sigma+t\sum_{i=1}^m \operatorname{Tr}(\Gamma_i X)F_i,\\
\alpha&=(2\sqrt{2b-1}+1)|t|/\sqrt{\mu}.
\end{aligned}
```

Write $`\mathcal R_\sigma(X)=\operatorname{Tr}(X)\sigma`$. We first compare the channel with this replacer. The order means that the difference is completely positive.

```math
(1-\alpha)\mathcal R_\sigma\le_{\mathrm{CP}} T_t\le_{\mathrm{CP}}(1+\alpha)\mathcal R_\sigma.
```

Since $`T_t`$ preserves trace, it is a channel with full output support whenever $`\alpha\lt 1`$. Under the two conditions $`\alpha\lt 1`$ and $`2mt^2R\le 1-\alpha`$ we then prove the capacity bounds

```math
\frac{t^2}{2(1+\alpha)}\le \chi(T_t)\le C(T_t)\le \frac{t^2}{2(1-\alpha)}.
```

The upper bound is uniform in block length and in the entanglement across input registers.

## A matrix of annihilation operators

First let $`a_{st}`$ be independent canonical annihilation modes indexed by all $`b^2`$ ordered pairs, with anticommutators $`\{a_{st},a_{rq}^\dagger\}=\delta_{sr}\delta_{tq}I`$, $`\{a_{st},a_{rq}\}=0`$. Define

```math
A=\sum_{s,t} E_{st}\otimes a_{st},\quad
L_{ij}=\sum_t a_{it}^\dagger a_{jt},\quad
B=\sum_{s,r} E_{sr}\otimes L_{rs}.
```

The anticommutation relations give $`AA^\dagger=bI-B`$ and $`[L_{ij},L_{kl}]=\delta_{jk}L_{il}-\delta_{il}L_{kj}`$. Thus $`B`$ commutes with $`J_{ij}=E_{ij}\otimes I+I\otimes L_{ij}`$. We claim $`B\ge (1-b)I`$.

For any eigenvalue $`\beta`$ of $`B`$, take a vector $`v=\sum_s |s\rangle v_s`$ in its eigenspace maximizing the eigenvalue of $`H=\sum_j (b-j)J_{jj}`$. This is possible since the space is finite dimensional and $`[H,B]=0`$. For $`i\lt j`$, $`[H,J_{ij}]=(j-i)J_{ij}`$, so $`J_{ij}v=0`$. Hence $`L_{ij}v_i=-v_j`$ for $`i\lt j`$. Take the largest $`k`$ with $`v_k\ne0`$. The $`k`$-component of $`Bv=\beta v`$ reads

```math
\beta v_k=\sum_j L_{jk}v_j=(L_{kk}-(k-1)I)v_k.
```

Since $`L_{kk}\ge0`$, $`\beta\ge 1-b`$. Therefore $`\lVert A\rVert\le\sqrt{2b-1}`$.

The same norm bound holds for $`\sum E_{st}\otimes d_{st}a_{st}`$ with arbitrary real $`0\le d_{st}\le1`$. Indeed, take the convex average of independent sign changes $`a_{st}\mapsto\pm a_{st}`$ with means $`d_{st}`$. Each sign change preserves the anticommutation relations, so the preceding proof gives the same norm. Missing modes with zero weight can be adjoined by enlarging the Fock space and placing the extra modes last in the occupation ordering. This leaves every old mode tensored with identity.

Set $`D_i=\sigma^{-1/2} F_i\sigma^{-1/2}`$. For the off-diagonal directions, unitary rotation of the two annihilators for each unordered pair gives independent annihilators $`a_{st}=(c_{st,1}+i c_{st,2})/\sqrt2`$ and $`a_{ts}=(c_{st,1}-i c_{st,2})/\sqrt2`$. Then

```math
\sum_{i\in\mathrm{off}}D_i\otimes c_i
=\sum_{s\ne t}\frac{E_{st}\otimes a_{st}}{\sqrt{\lambda_s\lambda_t h(\lambda_s,\lambda_t)}}.
```

All weights are at most $`\mu^{-1/2}`$, since $`h(u,v)\ge 1/\max(u,v)`$. Using the norm estimate and adding the adjoint gives norm at most $`2\sqrt{2b-1}/\sqrt\mu`$ for the off-diagonal contribution to $`\sum_i D_i\otimes\Gamma_i`$. For each diagonal entry $`s`$, Bessel's inequality on the diagonal subspace gives $`\sum_{i\in\mathrm{diag}} (F_i)_{ss}^2\le\lambda_s`$. The Clifford identity $`\lVert \sum_i y_i\Gamma_i\rVert=\lVert y\rVert_2`$ for real $`y`$ bounds the whole diagonal contribution by $`\mu^{-1/2}`$.

Conjugating the Choi matrix by the inverse square root of the replacer Choi matrix gives, after swapping factors, $`I+t\sum_i D_i\otimes\Gamma_i^{\mathsf T}`$. Since the generators are real symmetric in this basis, the two norm bounds give the [comparison in completely positive order](#channel-and-two-estimates).

## Conditional quadratic estimates for every block length

Consider an arbitrary state on one untouched input $`A`$ and $`n`$ further input registers. Send the latter through $`T_t^{\otimes n}`$ and call their outputs $`B`$. For the resulting state $`\omega_{AB}`$ put

```math
W=\omega_B,\qquad Y_i=\operatorname{Tr}_A[(\Gamma_i\otimes I)\omega_{AB}].
```

For any Hermitian matrix $`G\ge0`$ of size $`m`$ with entrywise real part $`I`$, set

```math
\mathcal F_G(Y,W)=\sum_{ik}G_{ik}\operatorname{Tr}(Y_i W^{-1}Y_k^\dagger).
```

All inverses act on supports. For example, if $`G=\sum_\ell g_\ell g_\ell^\dagger`$, this is the sum over $`\ell`$ of the squared Hilbert–Schmidt norms of $`(\sum_i g_{\ell i}Y_i)W^{-1/2}`$. This also defines the expression for non-Hermitian families. The bound to prove by induction on $`n`$ is

```math
\mathcal F_G(Y,W)\le1.
```

For $`n=0`$, $`Y_i`$ are the real spin expectations, whose Euclidean norm is at most one by the Clifford identity. Thus the claim follows from $`\operatorname{Re}G=I`$.

For the induction step, consider an additional untouched input $`C`$ alongside $`A`$ and the $`n`$ outputs $`B`$. Write $`Z_j`$ and $`Y_{ij}`$ for the partial traces over $`A,C`$ weighted by $`\Gamma_j^C`$ and $`\Gamma_i^A\Gamma_j^C`$, respectively. Use $`Y_i,W`$ for the previous quantities after discarding $`C`$, and define

```math
H_{ij}=Y_{ij}-Y_iW^{-1}Z_j.
```

### A square completion for extensions

If $`W',Y'_i`$ are extensions on $`B\otimes B'`$ with partial traces $`W,Y_i`$, and $`Y'_i`$ supported on $`\operatorname{supp} W'`$, then with $`U_i=Y'_i-(Y_iW^{-1}\otimes I)W'`$,

```math
\mathcal F_G(Y',W')-\mathcal F_G(Y,W)=\mathcal F_G(U,W').
```

The cross terms vanish since $`\operatorname{Tr}_{B'}U_i=0`$. The stated support condition holds for every physical extension here, by positivity of the underlying states. In particular a null vector of a marginal is annihilated by every matrix obtained by weighting the traced-out subsystem.

### Measuring one generator

For fixed $`j`$, measure $`\Gamma_j^C`$ projectively and retain the sign. The flag blocks are $`W_\pm=(W\pm Z_j)/2`$, $`Y_{i,\pm}=(Y_i\pm Y_{ij})/2`$. The flag extension has score at most one by the induction hypothesis applied to each normalized conditional input before the $`n`$ uses, then weighted by its flag probability. The residual blocks in the square completion are $`\pm H_{ij}/2`$. Since $`W_\pm\le W`$, each contributes at least $`\mathcal F_G(H_{\bullet j},W)/4`$ to the score increment by inverse comparison. Here $`H_{\bullet j}`$ is the family with $`j`$ fixed. Summing the two contributions gives

```math
\mathcal F_G(H_{\bullet j},W)\le2(1-\mathcal F_G(Y,W)).
```

For a singular block use $`(W_\pm+\epsilon I)^{-1}\ge (W+\epsilon I)^{-1}`$ and take $`\epsilon\downarrow0`$. Each residual has right support in the associated block. Zero-probability flags cause no term.

### Transmitting the extra input

Sending $`C`$ through $`T_t`$ gives

```math
\begin{aligned}
W'&=W\otimes\sigma+t\sum_j Z_j\otimes F_j,\\
Y'_i&=Y_i\otimes\sigma+t\sum_j Y_{ij}\otimes F_j.
\end{aligned}
```

The residuals become $`U_i=t\sum_j H_{ij}\otimes F_j`$. The completely positive comparison gives $`W'\ge(1-\alpha)W\otimes\sigma`$. For any complex coefficients $`a_j`$ and $`D=\sum_j a_j F_j`$,

```math
\operatorname{Tr}(D\sigma^{-1}D^\dagger)
\le \mu^{-1}\lVert D\rVert_2^2\le R K_\sigma(D)
=R\sum_j |a_j|^2.
```

Indeed $`h(u,v)\ge1/\lambda_{\max}`$ on this spectrum. Apply this Gram bound after factoring $`G`$, entry by entry on $`B`$ to the matrices $`\sum_i g_{\ell i}H_{ij}W^{-1/2}`$. The square completion and the bound from measuring one generator now yield

```math
\begin{aligned}
&\mathcal F_G(Y',W')-\mathcal F_G(Y,W)\\
&\quad\le\frac{t^2R}{1-\alpha}\sum_j\mathcal F_G(H_{\bullet j},W)\\
&\quad\le\frac{2mt^2R}{1-\alpha}(1-\mathcal F_G(Y,W)).
\end{aligned}
```

The condition $`2mt^2R\le1-\alpha`$ bounds the last expression by $`1-\mathcal F_G(Y,W)`$, closing the induction.

## From the conditional estimate to ordinary capacity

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
G_{ik}=2\sum_{s,t}a(\lambda_t,\lambda_s)(F_i)_{st}\overline{(F_k)_{st}}.
```

It is positive semidefinite. Hermiticity and BKM orthonormality give $`\operatorname{Re}G=I`$ by swapping $`s,t`$. In a $`W`$ eigenbasis with positive eigenvalues $`p_k`$, apply the displayed scalar inequality to the entries of the Hermitian matrix $`V=\sum_iY_i\otimes F_i`$. Swapping both pairs of indices identifies the two terms. The result is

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

The ordinary capacity is

```math
C(T)=\sup_{N\ge1}\frac{\chi(T^{\otimes N})}{N}.
```

The coding theorem of [Holevo](../references/RELATED_WORK.md#holevo1998) and [Schumacher and Westmoreland](../references/RELATED_WORK.md#schumacher1997) applied to blocks gives achievability. The Holevo bound and Fano's inequality give the converse. Our bound for every $`N`$ therefore proves $`C(T_t)\le t^2/[2(1-\alpha)]`$.

For the lower bound, take normalized eigenprojectors of $`\Gamma_1`$ as two equiprobable inputs with outputs $`\sigma\pm t F_1`$. Their average is $`\sigma`$. The completely positive comparison and the reverse integrated Hessian bound give the claimed lower estimate since $`K_\sigma(F_1)=1`$.

## Assisted signal and choice of scales

Choose $`\lambda_s`$ proportional to $`R^{(s-1)/(b-1)}`$ for $`s=1,\ldots,b`$. For each pair $`s\lt q`$, let $`\Gamma_a,\Gamma_c`$ be its two coordinates in the order fixed above. The commuting involutions $`H_{sq}=i\Gamma_a\Gamma_c`$ have eigenvalues $`\pm1`$, and $`D_{sq}=\Gamma_a+i\Gamma_c`$ satisfies $`D_{sq}^\dagger D_{sq}=2(I+H_{sq})`$. Thus $`D_{sq}`$ maps the $`+1`$ space to the $`-1`$ space with singular value two, kills the $`-1`$ space, and preserves every other pair label. The joint label spaces have equal dimensions since $`\Gamma_a`$ flips just its own label.

Put weight $`p`$ on $`+1`$ and $`1-p`$ on $`-1`$ independently for each pair and choose the maximally mixed state inside each joint space. This defines an input state $`\rho`$ with every generator expectation zero. The off-diagonal generators change labels, and the diagonal generators are traceless within each label space by conjugation with fermion parity, which preserves all label spaces and negates each generator.

Purify in a joint eigenbasis and use the [assisted capacity formula](model.md#two-standard-capacity-facts). The reference-output marginal product is $`\rho_R\otimes\sigma`$, and the joint state differs from this by $`tV_\psi`$, where $`V_\psi=\sum_i\sqrt{\rho_R}\Gamma_i^{\mathsf T}\sqrt{\rho_R}\otimes F_i`$ with transposes taken in this eigenbasis. Each pair contributes

```math
4p(1-p)\frac{h(p\lambda_s,(1-p)\lambda_q)}{h(\lambda_s,\lambda_q)}
```

to $`K_{\rho_R\otimes\sigma}(V_\psi)`$. The coefficient of $`E_{sq}`$ contains $`D_{sq}^{\mathsf T}`$. Its reference row has label $`+1`$ and its column has label $`-1`$, giving the displayed order of the two arguments of $`h`$. Fixing all other pair labels gives a sector of probability $`w`$ and multiplicity $`d`$ for each sign. The two Schmidt weights are $`wp/d,w(1-p)/d`$ and the sum of squared moduli of the entries of $`D_{sq}^{\mathsf T}`$ in this sector is $`4d`$. Homogeneity of $`h`$ and the identical conjugate contribution give the formula after summing $`w`$. Different pairs are orthogonal and all diagonal terms are nonnegative.

The integrated lower bound and the completely positive comparison give

```math
C_E(T_t)\ge \frac{t^2}{2(1+\alpha)}
\sum_{s\lt q}4p(1-p)\frac{h(p\lambda_s,(1-p)\lambda_q)}{h(\lambda_s,\lambda_q)}.
```

### Choosing the spectral range

Now let $`r_b\gt 0`$ with $`b^2 r_b\to0`$. Take $`R=\min\{b,(b^2r_b)^{-1/2}\}`$, $`p=1-1/\ln R`$ for large enough $`b`$, and initially $`t_0=\sqrt{2r_b}`$. Then $`R\to\infty`$, $`b^2r_bR\to0`$ and $`\mu\ge1/(bR)`$. Uniformly for $`0\le t\le2t_0`$, $`\alpha=o(1)`$ and $`2mt^2R=o(1)`$. Indeed, $`\alpha=O(b\sqrt{r_bR})`$ throughout this interval.

For a pair $`s\lt q`$, the log spacing is $`(q-s)\ln R/(b-1)`$. At most $`b(b-1)/\sqrt{\ln R}=o(b^2)`$ pairs have $`\ln(\lambda_q/\lambda_s)\lt \sqrt{\ln R}`$. For the other pairs, put $`x=\lambda_s/\lambda_q`$, $`z=p/(1-p)`$. Their scalar factor without the initial four is

```math
p\frac{1-x}{1-zx}\left(1-\frac{\ln z}{\ln(1/x)}\right)=1-o(1)
```

uniformly, as $`zx\to0`$ and $`\ln z=O(\ln\ln R)`$. Consequently $`C_E(T_t)/C(T_t)\ge(2-o(1))b^2`$ uniformly on $`0\lt t\le2t_0`$. The [output upper bound](quadratic-output.md) supplies the reverse asymptotic estimate. The [capacity bounds](#channel-and-two-estimates) give $`C(T_{t_0})\sim r_b`$.

## Matching the ordinary rate exactly

At fixed $`b`$ the regularized capacity is continuous in $`t`$ on this interval. We give a direct argument using [Winter's conditional entropy bound](../references/RELATED_WORK.md#winter2016). For any two channels on these dimensions at half diamond distance $`\delta`$, replace one channel use at a time in an $`N`$-use output ensemble. In each replacement the receiver's other registers have identical marginal, and the half trace distance of the states is at most $`\delta`$. Thus the change in total entropy equals a change in conditional entropy of the replaced $`b`$-level output given the other outputs. For two states with half trace distance $`d`$, this change is at most

```math
2d\ln b+(1+d)h_2\!\left(\frac{d}{1+d}\right),
```

where $`h_2`$ is binary entropy in nats. For states $`\rho,\tau`$ at distance $`d\gt0`$, write $`\rho-\tau=d(\gamma_+-\gamma_-)`$ with $`\gamma_\pm`$ the normalized positive and negative parts. Then $`(\rho+d\gamma_-)/(1+d)=(\tau+d\gamma_+)/(1+d)`$. These two mixtures have weights $`1/(1+d)`$ and $`d/(1+d)`$. Conditional entropy of each mixture exceeds the weighted average by between zero and the binary entropy of its flag, by strong subadditivity and the classical flag bound. The conditional entropies themselves lie in $`[-\ln b,\ln b]`$.

The displayed modulus is increasing in $`d`$, so after telescoping it bounds the change per use in entropy at $`d=\delta`$. Apply it both to the average output and to each ensemble member. Twice the modulus then controls every per-use Holevo information and hence its regularized supremum. Diamond distance tends to zero for this affine finite-dimensional channel path.

Finally $`C(T_0)=0`$ while $`C(T_{2t_0})\gt r_b`$ by the lower capacity bound for large $`b`$. Continuity gives a parameter with $`C(T_t)=r_b`$. The assisted estimate holds throughout the positive interval.

## Finite checks

The [construction checks](../verification/check_attainable.py) test the annihilation-operator norm bound for $`b=2,3`$, four assisted scores and 24 three-use cases. The three-use cases exercise the conditional induction and the complex Gram bound. The [induction above](#conditional-quadratic-estimates-for-every-block-length) supplies the conclusion for arbitrary block lengths.
