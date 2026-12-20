# From Wilde to the input and output dimension laws

[Learning route](README.md) · [34-milestone map](MILESTONES.md) · [Dimension laws](../science/dimension-laws.md) · [Output coefficient](../science/quadratic-output.md)

Alice sends classical messages through a noisy quantum channel. Bob tries to recover them from the received systems. Sharing entanglement before transmission changes the correlations available to the encoder and decoder, and can increase the reliable rate even when the transmitted system is a single qubit.

This project determines how the largest multiplicative gain depends on the dimensions of the input and the system delivered per channel use. It compares the ordinary classical capacity $`C(T)`$ and entanglement-assisted capacity $`C_E(T)`$ of the same channel. Their ratio can remain large even as both rates approach zero.

## The selected source

The educational anchor is **Mark M. Wilde, *Quantum Information Theory*, second edition, Cambridge University Press (2017)**. [Publisher and DOI 10.1017/9781316809976](https://doi.org/10.1017/9781316809976). The print ISBN is 9781107176164.

Section and page references below refer to this printed edition, as listed in its [publisher contents](https://assets.cambridge.org/97811071/76164/toc/9781107176164_toc.pdf). The [author-hosted notes](https://www.markwilde.com/qit-notes.pdf) and [arXiv manuscript](https://arxiv.org/abs/1106.1445) are accessible versions of the same educational work, with separate updates and page numbering.

Wilde supplies the operational language and standard capacity theorems. The [primary references](../references/RELATED_WORK.md) document the additional matrix and channel geometry used below.

## A route through the relevant sections

Use these sections for the specific connections below. The [milestone map](MILESTONES.md) organizes the project around its scientific argument.

| Connection to understand | Wilde, 2nd ed. | Use in this project |
|---|---|---|
| Correlation between a reference and an output | §11.6, p. 315 | [Mutual information in the communication model](../science/model.md#communication-task) |
| Relative entropy as distinguishability from a reference state | §11.8, p. 321 | [The quadratic relative-entropy estimate](../science/bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) |
| Information in a prepared ensemble | §13.3, p. 383 | [The Holevo center](../science/output_bound.md#the-regularized-holevo-center) |
| Optimized reference–output correlation | §13.4, p. 389 | [The assisted-capacity formula](../science/model.md#two-standard-capacity-facts) |
| Reliable ordinary communication | §20.3, p. 548 | The inequality $`\chi(T)\le C(T)`$ |
| Reliable communication with preshared entanglement | §21.3, p. 577 | [From mutual information to a rate bound](#6-what-the-multiplier-costs-in-rate) |
| Rate of pure-state entanglement manipulation | §19.4, p. 525 | [Shared Schmidt entropy charged in ebits](../science/finite-entanglement.md#coding-model-and-the-curvature-formula) |

## Translating notation and assumptions

A quantum state $`\rho`$ is a positive matrix with trace one. Its eigenvalues are probability weights. Its support is the span of eigenvectors with nonzero eigenvalues. A pure state has the form $`|v\rangle\langle v|`$ for a unit vector $`v`$. A pure joint state $`\psi_{RA}`$ can have a mixed input marginal $`\rho_A=\mathrm{Tr}_R\psi_{RA}`$, obtained by discarding the reference.

Register labels identify roles. In Wilde's channel-mutual-information notation, the channel input is often $`A'`$ and its purifying reference is $`A`$. Here the input is $`A`$ and the reference is $`R`$.

| Wilde's notation | Notation here | Meaning |
|---|---|---|
| $`\mathcal N_{A'\to B}`$ | $`T_{A\to B}`$ | The channel used to send a system |
| $`\phi_{AA'}`$ | $`\psi_{RA}`$ | A pure state whose input marginal can be mixed |
| $`H(A)`$ | $`S(\rho_A)`$ | The entropy of a quantum state |
| $`I(\mathcal N)`$ | $`C_E(T)`$ after the capacity theorem | Maximized reference–output mutual information |
| $`\chi(\mathcal N)`$ and regularized Holevo information | $`\chi(T)`$ and $`C(T)`$ | The single-use quantity and its regularization |

The [model](../science/model.md#communication-task) uses independent repeated applications $`T^{\otimes n}`$, finite input and output spaces, arbitrary block encoders and decoders, and no extra communication channel. Ordinary coding already allows entangled signal states across different channel uses. Entanglement assistance adds a shared resource between Alice and Bob before communication. The unlimited model leaves its preparation cost uncharged. Step 9 imposes a budget.

The worked example below uses bits, as in the textbook. The analytical proof uses natural logarithms and nats. Divide rates in nats by $`\ln2`$ to obtain bits. Ratios are unchanged. [Step 6](#6-what-the-multiplier-costs-in-rate) shows how to convert a rate inside a logarithm.

The proof uses the input dimension $`a=\dim A`$, the common output support dimension $`b=\mathrm{rank}T(I_A)`$, and the real affine dimension $`r\le b^2-1`$ of the output-state image. For a pure joint input, its Schmidt rank $`k\le a`$ counts the occupied input directions. Bob may use an unrestricted preshared entanglement register in the coding problem. The dimension $`b`$ counts only the system delivered by the channel. See [effective output dimension](../science/model.md#effective-output-dimension).

## A noisy qubit with two communication schemes

Consider the qubit depolarizing channel

```math
D_{2,q}(\rho)=q\rho+(1-q)\frac{I_2}{2},
\qquad 0\le q\le1.
```

With probability $`q`$ it preserves the input. Otherwise it replaces it by a completely mixed qubit. This example uses the probabilistic-mixture part of the full depolarizing parameter range. Define the entropy of a probability vector and the binary entropy by

```math
H_2(p)=-\sum_jp_j\log_2p_j,
\qquad h_2(t)=H_2(t,1-t),
```

with $`0\log_2 0=0`$.

### Ordinary communication

Alice uses the two inputs $`|0\rangle`$ and $`|1\rangle`$ with equal probabilities. Bob measures the received qubit in that basis. For either transmitted bit $`x`$,

```math
\Pr(\widehat x=x)=\frac{1+q}{2},
\qquad
\Pr(\widehat x\ne x)=\frac{1-q}{2}.
```

The output labels are uniformly distributed, so their entropy is one bit. The conditional uncertainty is $`h_2((1-q)/2)`$. Classical coding over repeated uses of this induced binary channel therefore attains

```math
C(D_{2,q})=\chi(D_{2,q})
=1-h_2\!\left(\frac{1-q}{2}\right).
```

The equality with the full quantum channel's ordinary capacity uses [King's depolarizing-channel result](../references/RELATED_WORK.md#king2003). For a general quantum channel, calculating the rate of one encoding and measurement only supplies an achievable rate.

### Communication with a shared Bell pair

Before each use, Alice and Bob share

```math
|\Phi^+\rangle_{RA}
=\frac{|00\rangle+|11\rangle}{\sqrt2}.
```

Bob holds $`R`$ and Alice holds $`A`$. Alice applies one of the four Pauli operations $`I,X,Z,XZ`$ to her qubit, producing four orthogonal Bell states $`|\Phi_U\rangle`$. She sends that qubit through $`D_{2,q}`$. Bob measures his retained qubit and the received qubit jointly in the Bell basis.

Conditioned on Alice's label $`U`$, the joint output is

```math
\omega_U
=q|\Phi_U\rangle\langle\Phi_U|
 +(1-q)\frac{I_4}{4}.
```

The Bell measurement returns the intended label with probability $`p_{\mathrm{hit}}=(1+3q)/4`$ and each of the three other labels with probability $`u=(1-q)/4`$. With a uniform four-label alphabet, the output entropy is two bits and the conditional entropy is $`H_2(p_{\mathrm{hit}},u,u,u)`$. Coding across many uses attains

```math
C_E(D_{2,q})=2-H_2(p_{\mathrm{hit}},u,u,u).
```

The general assisted-capacity formula, together with the symmetry of this channel, establishes optimality. The [depolarizing comparison](../science/examples.md#3-depolarizing-channels-two-distinct-limits) supplies the argument and its primary sources. The received channel system is still one qubit, so $`b=2`$ in both schemes. Bob's additional qubit was supplied by the preshared resource.

At $`q=1/2`$, the ordinary scheme has error probability $`1/4`$. The assisted scheme has output probabilities $`(5/8,1/8,1/8,1/8)`$ relative to the intended label. Thus, in bits per channel use,

| Quantity | Value at $`q=1/2`$ |
|---|---:|
| $`C=\chi`$ | $`0.1887218755\ldots`$ |
| $`C_E`$ | $`0.4512050593\ldots`$ |
| $`C_E/C`$ | $`2.3908466255\ldots`$ |

The gain already exceeds the noiseless factor of two. Both rates describe asymptotically reliable communication. Each single use still carries a positive error probability.

### Why this leads to a ratio problem

For small positive $`q`$, the exact formulas give

```math
C(D_{2,q})=\frac{q^2}{2\ln2}+O(q^4),
\qquad
C_E(D_{2,q})=\frac{3q^2}{2\ln2}+O(q^3).
```

Their ratio tends to three while both capacities vanish. At $`q=0`$ itself, both capacities are zero and the ratio is undefined. The [limiting calculation](../science/examples.md#fixed-output-dimension-and-vanishing-capacity) keeps these statements separate.

An absolute bound such as $`C_E\le2`$ loses control of the multiplier as $`C`$ vanishes. This qubit example has three independent output directions for $`q\gt0`$. The general theorem counts those directions to bound the gain uniformly, including channels with arbitrarily large finite input registers.

## What must be added to the textbook foundations

The capacity formulas reduce the problem to comparing correlations created by entangled inputs with information carried by ordinary ensembles. Steps 1–6 derive the output bound and its consequences for absolute rates. Step 7 counts input and image dimensions. Steps 8–9 test the bounds and ask how much entanglement the examples cost. Step 10 returns to the qubit and compares two ways of approaching the optimum.

### 1. Resolve relative entropy into a quadratic form

The matrix logarithm has a derivative that defines the Bogoliubov–Kubo–Mori, or BKM, form. For a positive definite operator $`\tau`$ and any matrix $`Z`$,

```math
K_\tau(Z)=\int_0^\infty
\mathrm{Tr}\!\left[
Z^\dagger(\tau+sI)^{-1}Z(\tau+sI)^{-1}
\right]ds.
```

For Hermitian $`Z`$, this measures the curvature of $`\mathrm{Tr}(\tau\ln\tau)`$ in direction $`Z`$. In a commuting diagonal case it becomes the familiar weighted expression $`\sum_i |Z_{ii}|^2/\tau_i`$. Small reference probabilities therefore receive greater weight.

For density matrices $`\rho,\tau`$ with $`\mathrm{supp}\rho\subseteq\mathrm{supp}\tau`$, restrict to $`\mathrm{supp}\tau`$, where $`\tau\gt0`$. The inherited [BKM identities](../science/bkm_geometry.md#the-quadratic-form) and [relative-entropy bound](../science/bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) then give

```math
D(\rho\Vert\tau)\le K_\tau(\rho-\tau).
```

For positive operators of arbitrary trace, add $`\mathrm{Tr}(\tau-\rho)`$ to the divergence. The resulting extended relative entropy $`D_{\mathrm{ext}}`$ satisfies the same bound. Keeping the individual spectral weights avoids a bound that diverges as the smallest eigenvalue approaches zero. See [Gao–Rouzé](../references/RELATED_WORK.md#gaorouze2022) and [Wolff et al.](../references/RELATED_WORK.md#wolff2025).

### 2. Measure one output level and its complement

The goal in [the output proof](../science/quadratic-output.md) is $`C_E\le2\ln(1+N\eta)`$, where $`N=b^2-1`$ and $`\eta=\chi(T)`$ in nats. A constant channel has zero rates. For $`b\ge2`$ and $`\eta\ge1/(b+1)`$, the entropy bound $`I(R:B)\le2S(B)\le2\ln b`$ suffices because $`1+N\eta\ge b`$. Consider the remaining case $`0\lt\eta\lt1/(b+1)`$.

The [Holevo information radius](../science/output_bound.md#the-regularized-holevo-center) supplies an achievable state $`\sigma`$ with $`D(x\Vert\sigma)\le\eta`$ for every output $`x`$. It is positive on the common output support. In its eigenbasis, measure whether the output is in level $`s`$. Write $`u=\sigma_{ss}`$, $`p=x_{ss}`$ and $`z=p-u`$. Data processing bounds the binary divergence by $`\eta`$. Applying Jensen’s inequality to both outcomes with probability density $`2(1-t)`$ of mean $`1/3`$ gives

```math
\eta\ge D_{\mathrm{Ber}}(p\Vert u)
\ge\frac{z^2}{2(u+z/3)(1-u-z/3)}.
```

Complete the square to find the reference. In steps 2–6, $`k`$ denotes the size of the shift.

```math
\begin{aligned}
k&=\eta/3,\qquad c=1-2k,\\
\tau&=c\sigma+kI,\qquad d=(b-2)k,\\
\mathrm{Tr}\,\tau&=1+d .
\end{aligned}
```

Indeed $`\tau_s=u+k(1-2u)`$ and

```math
\begin{aligned}
(p-\tau_s)^2
&\le 2\eta u(1-u)+k^2(1-2u)^2\\
&\le 2\eta\tau_s(1-\tau_s).
\end{aligned}
```

The last line uses $`\tau_s(1-\tau_s)=u(1-u)+k(1-k)(1-2u)^2`$. The squared diagonal coordinate in the BKM metric is at most $`2\eta(1-\tau_s)`$. The sum of these individual bounds is $`2\eta(b-1-d)\le2\eta(b-1)`$. Keeping the complementary outcome saves one diagonal coordinate. For the noisy qubit, $`\sigma=I_2/2`$ and $`\tau=\sigma`$.

### 3. Test a coherence between two levels

For positive eigenvalues $`u,v`$, the BKM weight is $`h(u,v)=(\ln u-\ln v)/(u-v)`$ with $`h(u,u)=1/u`$. Its reciprocal $`L=1/h`$ is the logarithmic mean. For levels $`s\lt t`$ of $`\sigma`$ with eigenvalues $`u,v`$, the [two-level test](../science/quadratic-output.md#a-two-dimensional-test) compares $`x`$ with a state proportional to $`\exp(\ln\sigma+H)`$. Choose $`H`$ Hermitian, supported on the two off-diagonal entries and aligned with the phase of $`x_{st}`$. Optimizing the test gives the first inequality below. Concavity and homogeneity of $`L`$ give the second.

```math
\begin{aligned}
|x_{st}|^2 &\le \eta\bigl(L(u,v)+\eta/4\bigr),\\
L(\tau_s,\tau_t)&\ge cL(u,v)+k
                     \ge c\bigl(L(u,v)+\eta/4\bigr).
\end{aligned}
```

Each real or imaginary coordinate is the corresponding part of $`x_{st}`$ multiplied by $`\sqrt{2h(\tau_s,\tau_t)}`$. Its square is at most $`2\eta/c`$. There are $`b(b-1)`$ such coordinates. Adding the diagonal bounds gives at most $`2N\eta/c`$ for the sum of the individual bounds. The inputs maximizing different coordinates can differ.

### 4. Use a Gram representation to bound relative entropy

Average the BKM form $`K`$ with the symmetric logarithmic derivative form $`S`$. The new quadratic form $`J=(K+S)/2`$ has weight

```math
\begin{aligned}
j(u,v)&=\tfrac12\left(h(u,v)+\frac{2}{u+v}\right)
=\langle v_u,v_v\rangle,\\
v_u(s)&=\left(\frac{1}{\sqrt2(u+s)},e^{-su}\right).
\end{aligned}
```

Integrating the two products over $`s\gt0`$ verifies the identity. Why is a Gram matrix useful here? Entrywise multiplication by this matrix preserves positivity. Thus in the spectral decomposition of $`P\ge0`$, cross terms between positive summands in $`J_Q(P)`$ are nonnegative. For each rank-one summand, the [Gram proof](../science/entropy-comparison.md#short-proof-by-a-gram-representation) uses a squared distance to $`v_1`$ and $`2j(u,1)\ge2-\ln u`$. Summing yields

```math
D_{\mathrm{ext}}(P\Vert Q)\le J_Q(P-Q).
```

Here $`Q`$ is positive on the support under consideration. For states, applying the same inequality to $`sP`$ and minimizing over $`s\gt0`$ gives the [logarithmic version](../science/entropy-comparison.md#normalized-states-and-the-logarithmic-bound), $`D(P\Vert Q)\le\ln(1+J_Q(P-Q))`$.

### 5. Sum one second moment per coordinate

Expand the difference from the reference using a full Hermitian basis $`F_j`$ orthonormal for $`K_\tau`$,

```math
\Delta(X)=T(X)-\mathrm{Tr}(X)\tau
=\sum_j\mathrm{Tr}(H_jX)F_j.
```

The [coefficient operators](../science/output_bound.md#complete-amplification-through-output-coordinates) $`H_j`$ are Hermitian. On a pure input the coordinate is an expectation of $`H_j`$. Testing an eigenvector of largest absolute eigenvalue shows that steps 2–3 bound $`\Vert H_j\Vert_\infty^2`$ for each $`j`$.

For a pure joint input $`\psi_{RA}`$, set $`\omega=(\mathrm{id}_R\otimes T)(\psi)`$ and $`Q=\rho_R\otimes\tau`$. Restrict $`R`$ to the support of $`\rho_R`$. In the Schmidt basis of $`\psi`$, the [weight inequality](../science/entropy-comparison.md#schmidt-weights) for positive Schmidt probabilities $`p,q`$ and output eigenvalues $`u,v`$ reads

```math
pq\,j(pu,qv)\le\frac{p+q}{2}h(u,v).
```

The average $`(p+q)/2`$ makes the sum over Schmidt indices equal to one second moment per observable. With $`P_A`$ the input Schmidt support projection, [summing the coordinates](../science/entropy-comparison.md#output-coordinates) gives

```math
\begin{aligned}
J_Q(\omega-Q)
&\le\sum_j\mathrm{Tr}\bigl[\rho_A(P_AH_jP_A)^2\bigr]\\
&\le\sum_j\Vert H_j\Vert_\infty^2\le 2N\eta/c .
\end{aligned}
```

To see why the compression matters, let $`P_A=|0\rangle\langle0|`$ and let $`H_j=X`$ flip the two basis states. Its compression is zero even though $`X^2=I`$.

### 6. What the multiplier costs in rate

Normalize the product reference to $`\widehat Q=Q/(1+d)`$. The [chain rule](../science/output_bound.md#from-the-quadratic-bound-to-capacities) gives $`I(R:B)_\omega\le D(\omega\Vert\widehat Q)`$. Since $`j(u,u)=1/u`$, expanding the quadratic form against its own reference takes a trace in the cross term. Step 4 and homogeneity give

```math
\begin{aligned}
\exp I(R:B)_\omega
 &\le 1+J_{\widehat Q}(\omega-\widehat Q)\\
 &=(1+d)\bigl(1-d+J_Q(\omega-Q)\bigr)\\
 &\le 1+2N\eta(1+d)/c-d^2\\
 &\le (1+N\eta)^2 .
\end{aligned}
```

For the last inequality use $`(1+d)/c=1+b\eta/(3c)\le1+N\eta/2`$, since $`b\le N`$ and $`c\ge7/9`$. The [capacity theorems](../science/model.md#two-standard-capacity-facts) identify the maximum mutual information with $`C_E`$ and give $`\chi\le C`$. Thus in nats per channel use,

```math
C_E\le2\ln(1+N\chi)\le2\ln(1+NC)\le2NC .
```

**Check the units with the noisy qubit.** The bound in bits is $`C_{E,\mathrm{bits}}\le2\log_2(1+N(\ln2)C_{\mathrm{bits}})`$. For $`q=1/2`$, put $`N=3`$ and $`C_{\mathrm{bits}}=0.1887218755\ldots`$. The upper bound is about 0.9552 bits per use. The exact assisted rate is about 0.4512 bits per use.

**Why must both rates vanish near the leading coefficient?** For $`y=b^2 C\gt0`$ in nats, $`C_E/y\le2\ln(1+y)/y`$. The right side decreases strictly from two. Thus $`C_E/(b^2 C)\to2`$ forces $`b^2 C\to0`$ and hence $`C_E\to0`$. This [necessary condition](../science/quadratic-output.md#the-rate-cost-of-approaching-two) applies to every channel sequence approaching that coefficient.

### 7. Count only the directions or input vectors that matter

The [dimension laws](../science/dimension-laws.md) give two other ways to bound the gain. The first uses the affine span of the image. The second depends only on how many input directions a purification occupies.

**Few output directions.** Add to the Holevo center a matrix $`H/2`$, with $`H\ge0`$ and $`H\ge x-2\sigma`$ for every output. Minimizing $`\mathrm{Tr}\,H`$ turns into a measurement problem by semidefinite duality. The measured variation vectors lie in a space of dimension at most $`r`$. The squared projections of the coordinate axes onto this space sum to at most $`r`$. This controls the trace by $`4r\eta/5`$, irrespective of the number of measured outcomes. Measure the $`r`$ directions of the image translated by $`\sigma`$ at $`\tau=\sigma+H/2`$. Steps 4–5 and the [reference correction](../science/entropy-comparison.md#shifting-the-reference) then give

```math
C_E(T)\le
\left(\frac{1}{2\ln 2-1}+\frac45\right)r\chi(T).
```

**Few occupied inputs.** Dephase the reference in its Schmidt basis. The information left after dephasing is an ordinary ensemble quantity, at most $`\chi(T)`$. To estimate the lost coherence, group the off-diagonal terms of the BKM form into pairs. For a normalized pair, test the two basis states and their balanced superpositions with real and imaginary relative phases. This bounds the pair’s mutual information by $`6\chi(T)`$. Comparing the pair with its reference sign flip then bounds its BKM cost by $`12\chi(T)`$. The weight of pair $`i,j`$ is $`p_i+p_j`$, where $`p_i`$ denotes a Schmidt probability. For three vectors the sum is two, since each probability occurs twice. For Schmidt rank $`k`$ the sum is $`k-1`$. Since $`k\le a`$, we get

```math
C_E(T)\le[1+12(a-1)]\chi(T).
```

For every feasible $`a,b,r`$ with $`r\ge1`$, the [matching construction](../science/spectral-optimum.md#prescribing-the-affine-dimension) gives a supremum at least $`\min\{a,r\}`$. The two estimates above give an upper bound of $`12\min\{a,r\}`$ on the gain. No comparison between $`a`$ and $`b`$ is needed.

### 8. Compare weak-signal gain with exact saturation

Perturb a full-rank constant output $`\sigma`$ by a small signal $`tL`$. Keep the dimensions, spectrum and perturbation fixed while $`t\to0`$. The ordinary leading coefficient is half the largest ensemble variance in the output BKM metric. The assisted coefficient measures reference correlations after the output marginal is subtracted. [Shor’s additivity theorem](../references/RELATED_WORK.md#shor2002) gives $`C=\chi`$ for these channels because sufficiently small perturbations admit a measurement and preparation realization.

At $`\sigma=I/b`$ the [local bound](../science/joint-dimensions.md#exact-coefficients-at-the-maximally-mixed-baseline) is $`\min\{r,k+1\}`$ for a rank-$`k`$ witness. The noisy qubit has $`r=3`$ and $`k=2`$, so its limiting ratio of three reaches both terms. For $`r\ge2`$ equality at $`r`$ forces anticommuting observables on the occupied input space and $`k\ge 2^{\lfloor r/2\rfloor}`$. The [Clifford family](../science/sharp_examples.md) realizes this equality. If all outputs commute, their common diagonal basis leaves at most $`b-1`$ directions and a direct argument gives $`C_E\le bC`$.

For general $`\sigma`$ with positive eigenvalues $`u_1,\ldots,u_b`$, the [spectral formula](../science/spectral-optimum.md#the-spectral-formula) optimizes over all finite input dimensions and nonconstant directions. The maximum limiting gain is

```math
\begin{aligned}
G_{\max}(\sigma)&=b-1+4\sum_{s\lt d} f(u_s,u_d),\\
f(u,v)&=\max_{0\lt p\lt1}
\frac{p(1-p)h(pu,(1-p)v)}{h(u,v)}.
\end{aligned}
```

Each pair gets a qubit with its own optimizing Schmidt probability. At equal eigenvalues $`f=1/2`$. When the smaller eigenvalue divided by the larger tends to zero, $`f\to1`$. For a qubit output this changes the weak-signal supremum from three at the uniform spectrum to five over all spectra. No fixed positive spectrum attains five. For comparison, at the [negative depolarizing boundary](../science/examples.md#the-negative-complete-positivity-boundary-as-dimension-grows), a qubit channel has a gain of about 5.08. The weak-signal optimum can therefore fall below the gain at a finite signal.

For general $`b\ge2`$, let $`G_b`$ denote the supremum over all signal strengths, finite input sizes and effective output dimensions at most $`b`$, excluding zero ordinary capacity. Separating the eigenvalues gives the lower bound and step 6 gives the upper bound,

```math
2b^2-b-1\le G_b\le2b^2-2 .
```

Thus $`G_b/b^2\to2`$. Step 10 sharpens the upper estimate. The [shared-vector construction](../science/spectral-optimum.md#reaching-the-leading-coefficient-two) needs only $`1+\binom b2`$ input dimensions to reach the leading coefficient when we can choose the rate.

### 9. Charge the shared Schmidt entropy

Wilde’s entanglement manipulation theorem gives the asymptotic conversion rate of pure shared states into Bell pairs. Use the marginal entropy in bits as a cost in [Shor’s coding formula](../references/RELATED_WORK.md#shor2004). For example, a pair with weights 0.01 and 0.99 costs about 0.081 ebits per use. In the [rank-two example](../science/finite-entanglement.md#a-rank-two-clifford-benchmark), this partially entangled pair already beats time-sharing between the endpoints.

For a fixed perturbation around $`I/b`$, the [arbitrary-block proof](../science/regularized-assistance.md) allows correlated inputs across any number of channel uses. The cost of an ensemble of blocks is the average entropy of the entire input block divided by its length, in bits. Expanding one fixed block would leave open the possibility that the best block length grows as the signal weakens. Conditioning on measurements at a sparse random subset of sites controls the expansion error uniformly in block length. The limiting gain is then a supremum of quadratic expressions over all finite blocks.

Achieving the full limiting gain $`r\ge2`$ costs at least $`\lfloor r/2\rfloor`$ ebits per use, with equality for a minimal Clifford sector. For a smaller target, ask whether knowing both capacities fixes the cost. The following [pair of channels](../science/equal-endpoints.md) has identical output images and capacities at both endpoints for every sufficiently small nonzero signal. Set $`r=b^2-1`$, take the signal limit first, then increase $`b`$.

| Input sectors | Cost of limiting gain at least $`r/1000`$ | Cost of full gain $`r`$ |
|---|---|---|
| Clifford and inactive | $`\Theta(b^2)`$ | $`\lfloor r/2\rfloor`$ |
| Clifford and Gaussian | $`\Theta(\log b)`$ | $`\lfloor r/2\rfloor`$ |

The baseline matters. With a changing, strongly nonuniform spectrum, [finite signals](../science/spectral-optimum.md#finite-signals-with-vanishing-entanglement-cost) can reach the leading coefficient two while the shared entropy per use tends to zero. Step 6 shows why any channel sequence approaching that coefficient must have vanishing absolute rates.

### 10. Return to the qubit and compare rate targets

**Try the other endpoint.** The full physical range of the qubit depolarizing parameter extends down to $`q=-1/3`$. To realize this endpoint, choose a Pauli axis uniformly, measure it and prepare the opposite eigenstate. In the ordinary scheme the bit flips with probability $`2/3`$. In the Bell scheme the intended label never occurs and the other three are equally likely. Using the same capacity formulas as before, in bits per use,

```math
C=1-h_2(1/3),\qquad C_E=2-\log_2 3 .
```

The ratio is $`5.079759\ldots`$. The [qubit proof](../science/qubit-optimum.md) shows that even an arbitrarily large finite sender cannot improve it. A key step is to measure the output in the Holevo center’s eigenbasis. The classical information left is at most $`\chi`$. Bounding the loss from discarding the off-diagonal block gives the converse, with [certified intervals](../science/qubit-certificates.md) for biased centers.

**How close to optimal?** For larger outputs set $`W_b=2b^2-b-1`$. The [sharper proof](../science/gain-remainder.md) keeps the positive matrix in a spectral integral for the entropy comparison of step 4. It shows that $`G_b-W_b`$ stays bounded by an absolute constant. The exact values remain open for $`b\ge3`$.

**Prescribe the ordinary rate.** Fix effective output dimension $`b`$ and ask for $`C=r_b\gt0`$ nats per use exactly for all sufficiently large $`b`$, with $`C_E/(b^2 C)\to2`$. A channel has positive partial transpose (PPT) if transposing its output still gives a completely positive map. A measure-and-prepare channel breaks entanglement with every reference. Both restrictions apply to the channel. Alice and Bob may still share arbitrary entanglement.

| Channel class | [Necessary and sufficient condition](../science/attainable-rates.md) | Threshold exponent $`q`$ |
|---|---|---|
| All channels or PPT channels | $`b^2r_b\to0`$ | 2 |
| Measure-and-prepare channels | $`b^3r_b\to0`$ | 3 |

In each class Alice can use $`a\le b^2g_b`$ for any prescribed $`g_b\to\infty`$. Step 7 forces $`a\ge(1/6-o(1))b^2`$. Whether $`O(b^2)`$ suffices for every allowed sequence remains open. To tune $`C`$ exactly, the proof bounds the Holevo information per use for every block length and varies the signal continuously. The chosen purification costs $`\log_2\binom b2+o(1)`$ ebits per use to achieve the leading assisted rate by step 9.

**Try $`r_b=1/(b^2\ln b)`$.** Take $`g_b=\ln\ln b`$. A PPT channel can give $`C_E\sim2/\ln b`$ with $`a\le b^2\ln\ln b`$. For measure-and-prepare channels a [test on product vectors](../science/attainable-rates.md#a-finite-bound-from-separability) gives two bounds using the binary divergence from step 2,

```math
D_{\mathrm{Ber}}(e^{C_E}/b\Vert 1/b)\le\chi,
\qquad C_E\le\sqrt{2(b-1)\chi}.
```

Substitute $`\chi\le r_b`$ to obtain $`C_E/C\le b\sqrt{2(b-1)\ln b}=o(b^2)`$. The PPT examples must therefore have entangled Choi states for all large $`b`$, since a separable Choi state would give a measure-and-prepare channel. More generally the square-root bound alone gives $`C=O(b^{-3})`$ for measure-and-prepare channels at leading coefficient two. The [strict limit](../science/attainable-rates.md#why-the-cubic-threshold-is-strict) $`b^3C\to0`$ uses the spectral estimate of [M31](MILESTONES.md#m31) and separability on the output levels of small weight.

**How much gain does a prescribed rate cost?** Let $`J_{b,\mathcal A}(r_b)`$ be the supremum of the gain in the chosen class $`\mathcal A`$ at effective dimension exactly $`b`$ and $`C=r_b`$, allowing any finite sender. Keep the unrestricted benchmark $`G_b`$ from step 8. For $`L=\ln(1/(b^q r_b))\to\infty`$, the [loss law](../science/rate-loss.md) gives

```math
1+G_b-J_{b,\mathcal A}(r_b)=\Theta\!\left(1+\frac{b^2(\ln L)^2}{L}\right).
```

The added one leaves losses below unit scale unresolved. For $`r_b=b^{-q-1}`$, substitute $`L=\ln b`$ to see a loss of order $`b^2(\ln\ln b)^2/\ln b`$. It grows even as the gain divided by $`b^2`$ tends to two. Requiring gain at least $`W_b-1`$ forces $`\ln(1/C)=\Omega(b^2(\ln b)^2)`$. A [measure-and-prepare construction](../science/gain-remainder.md#rates-within-a-fixed-additive-window) matches that order.

## Connect this bridge to the project map

[Milestones M01–M14](MILESTONES.md#background-preliminaries) cover the underlying textbook concepts and the BKM comparison. [M15–M23](MILESTONES.md#m15) follow the channel geometry to the three upper estimates. [M24–M30](MILESTONES.md#m24) compare channel examples, spectra and resource budgets. [M31–M34](MILESTONES.md#m31) develop the sharper bounds and rate targets of step 10. For the full proofs, use the [scientific account](../science/README.md) and [primary references](../references/RELATED_WORK.md).
