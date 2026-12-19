# Exact gain for a qubit output

[Model](model.md) · [Depolarizing examples](examples.md#the-negative-complete-positivity-boundary-as-dimension-grows) · [Certificate proof](qubit-certificates.md)

**Theorem.** For every channel with finite input dimension and output support of dimension at most two, the assisted capacity satisfies

```math
C_E\le g_*\chi\le g_* C,\qquad
g_*=\frac{\ln(4/3)}{(5/3)\ln2-\ln3}=5.079759330211\ldots .
```

Equality is attained by a measure-and-prepare channel. Hence the [supremum](model.md) over channels with $`C\gt 0`$ is $`G_2=g_*`$, strictly above the [weak-signal supremum](spectral-optimum.md#optimizing-over-the-spectrum) of five. The latter takes the weak-signal limit separately at each fixed full-rank spectrum before optimizing over spectra.

## The channel attaining the bound

Choose a uniformly random Pauli axis, measure the input qubit along it and prepare the eigenstate opposite to the result. The Bloch vector changes from $`v`$ to $`-v/3`$. Define

```math
T(X)=\frac{2\mathrm{Tr}(X)I-X}{3},\qquad
f(r)=\frac{(1+r)\ln(1+r)+(1-r)\ln(1-r)}2.
```

Every pure input has output Bloch length $`1/3`$. Two equiprobable antipodal inputs maximize the Holevo information because their outputs have minimum entropy and their average is maximally mixed. [Additivity for measure-and-prepare channels](../references/RELATED_WORK.md#shor2002) gives $`C=\chi=f(1/3)`$ in nats per use. A maximally entangled input yields three equal nonzero joint eigenvalues and two maximally mixed marginals. Its mutual information is $`\ln(4/3)`$. This attains the asserted bound.

## Proof strategy

Write $`\eta=\chi(T)`$ in nats. A constant channel has both capacities zero. Otherwise its [Holevo center](output_bound.md#the-regularized-holevo-center) $`\sigma`$ is faithful and every output $`x`$ satisfies $`D(x\Vert\sigma)\le\eta`$. The [assisted capacity formula](model.md) reduces the converse to bounding $`I(R:B)`$ for every input purification.

A uniform center admits a short analytic proof. To handle every center we bound how much information dephasing removes. Two inequalities on the same off-diagonal block give a bound independent of reference dimension. The remaining task involves just the smaller eigenvalue of $`\sigma`$ and the radius $`\eta`$. The [interval certificates](qubit-certificates.md) are part of the proof of the global upper bound.

## A uniform center

Suppose $`\sigma=I/2`$. Let $`r\gt 0`$ be the largest output Bloch length. The center assumption gives $`\eta=f(r)`$. For the joint reference–output state $`P`$ of an input purification with reference marginal $`\rho`$, restrict to the reference support and write $`Q=\rho\otimes I/2`$ and

```math
P=\sqrt Q(I+H)\sqrt Q,\qquad H=\sum_{j=1}^3 A_j\otimes\sigma_j ,
```

where $`\sigma_j`$ are the Pauli matrices and the compressed Bloch observables satisfy $`\|A_j\|\le r`$ by conditioning on rank-one reference tests. Since $`\mathrm{Tr} QH=0`$ and $`\mathrm{Tr} QH^2=\sum_j\mathrm{Tr}\rho A_j^2\le3r^2`$, the spectral distribution $`X`$ of $`H`$ in $`Q`$ has mean zero and second moment at most $`3r^2`$. Its support lies in $`[\max(-1,-3r),3r]`$.

### A classical moment bound

Put $`h_0(x)=(1+x)\ln(1+x)`$, including $`h_0(-1)=0`$. Then

```math
I(R:B)\le D(P\|Q)\le\mathbb E h_0(X).
```

Indeed, for each spectral projection $`\Pi_j`$ of $`H`$ with eigenvalue $`x_j`$, prepare $`\sqrt Q\Pi_j\sqrt Q/\mathrm{Tr}(Q\Pi_j)`$. The probabilities $`\mathrm{Tr}(Q\Pi_j)`$ give $`Q`$, and multiplying these probabilities by $`1+x_j`$ gives $`P`$. Apply data processing to the two classical laws.

For $`0\lt r\lt 1/3`$, interpolate $`h_0`$ by the quadratic taking its value at $`-3r`$ and its value and slope at $`r`$. This majorizes $`h_0`$ by the Hermite remainder, since $`h_0'''\lt 0`$ and $`(x+3r)(x-r)^2\ge0`$. Its quadratic coefficient is positive by convexity. The two-point distribution on $`-3r,r`$ with probabilities $`1/4,3/4`$ attains the moment bound. At $`r=1/3`$ take the coefficientwise limit of the interpolants, using continuity at $`-1`$. Thus the numerator is at most $`[h_0(-3r)+3h_0(r)]/4`$.

The ratio of this bound to $`f(r)`$ increases up to $`1/3`$. In the series for $`h_0(x)`$ the coefficient at degree $`m\ge2`$ is $`(-1)^m/[m(m-1)]`$. Group powers $`2j`$ and $`2j+1`$ in the numerator. Dividing by the corresponding term of $`f(r)`$ gives

```math
(3^{2j}+3)/4+r(3^{2j+1}-3)(2j-1)/[4(2j+1)] .
```

These increase in both $`j`$ and $`r`$, and the averaging weights proportional to $`r^{2j}/[2j(2j-1)]`$ shift to larger $`j`$ as $`r`$ increases.

For $`r\ge1/3`$, Jensen under the law weighted by $`1+X`$ gives $`\mathbb E h_0(X)\le\ln(1+3r^2)`$. Its ratio to $`f(r)`$ decreases because $`\ln(1+3r^2)/r^2`$ decreases and $`f(r)/r^2`$ increases. Both numerator estimates at $`r=1/3`$ give $`\ln(4/3)`$, proving the claim in this case.

## Every center

Diagonalize the center as $`\sigma=\mathrm{diag}(u,1-u)`$ with $`0\lt u\le1/2`$. Put $`h(a,b)=(\ln a-\ln b)/(a-b)`$ with the continuous convention, and $`h_u=h(u,1-u)`$. All output populations $`r_{\mathrm{pop}}=x_{11}`$ satisfy $`D_{\mathrm{Ber}}(r_{\mathrm{pop}}\Vert u)\le\eta`$, and all coherences satisfy $`|x_{12}|^2\le\eta/h_u`$. The population bound follows by dephasing. For a Hermitian test $`L`$ the nonnegativity of relative entropy to the state proportional to $`\exp(\ln\sigma+L)`$ gives

```math
\eta\ge D(x\Vert\sigma)\ge\mathrm{Tr}(xL)-\ln\mathrm{Tr}\exp(\ln\sigma+L).
```

For a phase-aligned off-diagonal test with entries of modulus $`\lambda`$ the log partition increment equals

```math
\ln\cosh\sqrt{w^2+\lambda^2}-\ln\cosh w\le\lambda^2/h_u,
\qquad w=\tfrac12\ln((1-u)/u).
```

This follows because $`\tanh r/r`$ decreases and $`\tanh w/(2w)=1/h_u`$. Here $`\mathrm{Tr}(xL)=2\lambda|x_{12}|`$. Optimizing $`2\lambda|x_{12}|-\lambda^2/h_u`$ proves the coherence bound.

### Entropy increase under dephasing

For an arbitrary input purification, express the reference–output state in the output eigenbasis of the center. The blocks act on the reference, whose marginal is $`\rho`$.

```math
\omega=\begin{pmatrix}A&X\\X^*&B\end{pmatrix},\qquad
\Delta\omega=\begin{pmatrix}A&0\\0&B\end{pmatrix},\qquad \rho=A+B.
```

Write $`a_i,b_j`$ for the positive eigenvalues of $`A,B`$. Set $`Y=\mathrm{Tr}(XB^+X^*)`$ and $`Z=\mathrm{Tr}(X^*A^+X)`$, with inverses on supports. Define $`H(a,b)=(a+b)\ln(a+b)-a\ln a-b\ln b`$. The entropy increase under output dephasing obeys

```math
D(\omega\Vert\Delta\omega)\le\sum_{ij}|K_{ij}|^2 H(a_i,b_j)\le H(Y,Z),
```

where $`K=A^{-1/2}XB^{-1/2}`$ is written in the two eigenbases.

Positivity of $`\omega`$ makes $`K`$ a contraction on the respective supports. Zero blocks are trivial. The integral of $`\ln\det(\Delta\omega+sI)-\ln\det(\omega+sI)`$ over $`s\gt 0`$ equals the pinching entropy increase, by integrating each eigenvalue and cancelling the common trace and dimension. Set $`U=A/(A+sI)`$ and $`V=B/(B+sI)`$. Schur complementation and the logarithm series give the following integrand and bound

```math
\sum_{n\ge1}\frac1n\mathrm{Tr}\big[(U^{1/2}K V K^* U^{1/2})^n\big]
\le\sum_{n\ge1}\frac1n\mathrm{Tr}(U^n K V^n K^*).
```

The inequality follows by embedding the rectangular contraction $`K`$ as the corresponding corner of a unitary, padding $`U,V`$ by zeros and applying the [Araki–Lieb–Thirring inequality](../references/RELATED_WORK.md#araki1990) in the enlarged space. In the two local eigenbases the last expression equals $`\sum_{ij}|K_{ij}|^2[-\ln(1-a_i b_j/((a_i+s)(b_j+s)))]`$. All summands are nonnegative. Their scalar integral, excluding the multiplier, is $`H(a_i,b_j)`$ by the determinant identity for a rank-one two-by-two block with diagonal $`(a_i,b_j)`$. Concavity and homogeneity of $`H`$ give

```math
\sum_{ij}|K_{ij}|^2 H(a_i,b_j)
\le H\left(\sum_{ij}|K_{ij}|^2 a_i,\sum_{ij}|K_{ij}|^2 b_j\right)
=H(Y,Z).
```

The Schur complements also give $`Y\le\mathrm{Tr} A`$ and $`Z\le\mathrm{Tr} B`$.

**Why the trace inequality holds.** The trace inequality used above also follows from the three-lines theorem. For positive invertible $`U,V`$ on the dilated space apply it to $`U^{nz/2}V^{nz/2}`$ at $`z=1/n`$ to bound $`\|U^{1/2}V^{1/2}\|^n`$ by $`\|U^{n/2}V^{n/2}\|`$. Apply the same argument to all exterior powers. Taking logarithms gives majorization of $`n`$ times the log singular values of the first product by the log singular values of the second, with the total sums equal by determinants. Apply the convex function $`x\mapsto e^{2x}`$ and take limits for singular matrices. Here $`V`$ includes the unitary conjugation used in the dilation.

### Two bounds on the same weights

Let $`0\le p\le r_{\mathrm{pop}}\le q\le1`$ and $`|x_{12}|^2\le W`$ hold for every output. We may always take $`W=\eta/h_u`$. The argument also works with any smaller proved bound. After restricting to the support of $`\rho`$, conditioning on rank-one reference tests gives

```math
A\ge p\rho,\quad B\ge(1-q)\rho,\quad
M=\rho^{-1/2}X\rho^{-1/2},\quad
|v^* Mv|\le\sqrt W\|v\|^2.
```

In particular both Hermitian parts of $`M`$ have norm at most $`\sqrt W`$, so $`MM^*+M^*M\le4WI`$. Inverse order gives $`(1-q)Y\le\mathrm{Tr}(\rho MM^*)`$ and $`pZ\le\mathrm{Tr}(\rho M^*M)`$, omitting a term when its coefficient vanishes. Hence

```math
\begin{aligned}
\sum_{ij}|K_{ij}|^2\big((1-q)a_i+p b_j\big)
&=(1-q)Y+pZ\le4W,\\
\sum_{ij}|K_{ij}|^2\sqrt{a_i b_j}
&=\mathrm{Tr}(K^*X)\le\|X\|_1\le\sqrt W.
\end{aligned}
```

For the second line, use contractivity of $`K`$ and diagonalize a unitary attaining the trace norm. Each diagonal entry of $`X`$ in this basis satisfies $`|v^*Xv|\le\sqrt W\,v^*\rho v`$.

After dephasing, mutual information is at most $`\eta`$. Indeed, the measured channel has two commuting effects. In their common eigenbasis the channel reads a basis index and then applies a binary stochastic map. The reference is prepared conditionally on this index, so data processing bounds the mutual information by the Holevo information of that basis ensemble through the measured channel, at most $`\chi(T)`$. The information lost under dephasing equals the joint entropy increase minus the nonnegative output entropy increase. We conclude

```math
I(R:B)_\omega\le\eta+\sum_{ij}|K_{ij}|^2 H(a_i,b_j)
\le\eta+H(Y,Z).
```

## Scalar tests for an upper bound

The following tests each suffice to prove $`I(R:B)\le g\eta`$ for a proposed $`g\gt 1`$. The [certificate proof](qubit-certificates.md) also gives a shifted pinching test for small $`u`$.

### Coherence test

Take $`z\gt 0`$ with $`4Wz\le(g-1)\eta`$. It suffices that

```math
e^{-p z}+e^{-(1-q)z}\le1.
```

Indeed, applying the classical Gibbs inequality to the normalized pair $`(Y,Z)`$ gives $`H(Y,Z)\le z[(1-q)Y+pZ]`$. For $`W=\eta/h_u`$, take $`z=(g-1)h_u/4`$.

### Product metric test

Use the [logarithmic metric bound](entropy-comparison.md#normalized-states-and-the-logarithmic-bound) $`I\le\ln(1+J)`$ with product reference $`\rho\otimes\mathrm{diag}(t,1-t)`$, where $`t=(p+q)/2\in(0,1)`$. The diagonal contribution is bounded by $`(q-p)^2/[4t(1-t)]`$ by the Schmidt-weight inequality, which also works if $`q\gt 1`$ provided $`t\lt 1`$. Put

```math
\begin{aligned}
\Phi(t)&=\max_{0\le v\le1} 2v(1-v)j(vt,(1-v)(1-t)),\\
j(a,b)&=h(a,b)/2+1/(a+b).
\end{aligned}
```

At the two endpoints use the continuous value zero. The coherence contribution is at most $`4\eta\Phi(t)/h_u`$. Indeed, reference eigenvalues $`r_i,r_j`$ give the pair weight $`2r_ir_j j(r_i t,r_j(1-t))\le(r_i+r_j)\Phi(t)`$ in front of $`|M_{ij}|^2`$. Sum using the bound on $`MM^*+M^*M`$. The [Schmidt-weight inequality](entropy-comparison.md#schmidt-weights) gives $`\Phi(t)\le h_t`$. We can therefore also certify the desired bound by

```math
1+\frac{(q-p)^2}{4t(1-t)}+\frac{4\eta\Phi(t)}{h_u}\le e^{g\eta}.
```

### Trace test

Take bounds $`B_0\le 1-q`$, $`p_0\le p`$ with $`B_0\ge p_0\ge0`$. Set

```math
r(x)=H(e^x,e^{-x}),\qquad d(x)=B_0 e^x+p_0 e^{-x}.
```

If $`r\le\alpha d+\beta`$ on the real line with $`\alpha,\beta\ge0`$, apply this majorant at $`x=(\ln a_i-\ln b_j)/2`$ and multiply by $`|K_{ij}|^2\sqrt{a_i b_j}`$. The two bounds on the same weights give $`I(R:B)\le\eta+4\alpha W+\beta\sqrt{W}`$.

For the tangent construction assume $`B_0\gt p_0`$ and choose $`x_0\le 0`$ with $`d'(x_0)\gt 0`$, $`\alpha=r'(x_0)/d'(x_0)\ge0`$, and $`\beta=r(x_0)-\alpha d(x_0)\ge0`$. On $`x\lt 0`$ write $`t=e^x`$, $`U=\ln(1+t^{-2})`$, $`V=\ln(1+t^2)`$. Then $`r=tU+V/t`$, $`r'=tU-V/t\gt 0`$ and $`r''=r-4/(t+1/t)`$. The sign of $`r'`$ follows because $`y\ln(1+1/y)-\ln(1+y)`$ is strictly concave on $`(0,1)`$, vanishes at both endpoints by continuity and $`y=t^2`$. For $`F=r-\alpha d`$, every stationary point in $`x\lt 0`$ has $`d'\gt 0`$ and satisfies $`\alpha d\ge\alpha d'=r'`$, giving

```math
F\le r-r'=2V/t\lt 4/(t+1/t).
```

The last inequality uses $`\ln(1+y)\lt 2y/(1+y)`$ for $`0\lt y\le1`$. Thus $`F''=F-4/(t+1/t)\lt 0`$ at every stationary point. Each stationary point is a strict maximum, so there is at most one, and our chosen point is a global maximum on the negative half-line. For $`x_0=0`$, $`\alpha=0`$ and $`r`$ itself has maximum at zero. Positive arguments are covered by evenness of $`r`$ and $`d(x)\ge d(-x)`$ for $`x\ge0`$. This proves the majorant.

## Completing the proof

Let $`z`$ now denote the largest coherence modulus. Measurement along the transverse Bloch component gives $`f(2z)\le\eta`$, since the center is diagonal and the resulting center distribution is uniform. The trace test with $`\alpha=0`$, $`\beta=2\ln2`$ follows from the maximum of $`r`$ at zero and needs no population constraint.

When $`\eta\ge f(1/3)`$, write $`s=f^{-1}(\eta)`$ on $`[0,1]`$, using $`\eta\le\ln2`$. Then $`2z\le s`$ and $`s\ge1/3`$. Convexity makes $`f(s)/s`$ increasing, so

```math
\frac{I(R:B)}{\eta}\le1+\frac{s\ln2}{f(s)}
\le1+\frac{\ln2}{3f(1/3)}=g_*.
```

For smaller $`\eta`$ the [certificate proof](qubit-certificates.md) covers every remaining point. Its decimal endpoints represent exact rational numbers.

- For $`0\lt u\le0.01`$, analytic tails and 3,227 rectangles give $`g=5.07975`$.
- For $`0.01\le u\le0.49`$ through $`\eta=0.056634`$, and $`0.49\le u\le0.5`$ through $`\eta=0.0565`$, 2,500 rectangles give $`g=5.0797593302`$.
- A local argument using 130 rational intervals gives $`g=g_*`$ for $`0.49\le u\le0.5`$ and $`0.0565\le\eta\le f(1/3)`$.

The [verification programs](../verification/README.md) certify $`0.0565\lt f(1/3)\lt 0.056634`$ and $`5.0797593302\lt g_*`$. Thus the ranges overlap and $`C_E\le g_*\chi`$ in every case. The [attaining channel](#the-channel-attaining-the-bound) proves equality for the supremum. $`\square`$
