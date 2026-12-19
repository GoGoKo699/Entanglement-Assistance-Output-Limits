# From Wilde to the input and output dimension laws

[Learning route](README.md) · [30-milestone map](MILESTONES.md) · [Dimension laws](../science/dimension-laws.md) · [Output coefficient](../science/quadratic-output.md)

Alice sends classical messages through a noisy quantum channel. Bob tries to recover them from the received systems. Sharing entanglement before transmission changes the correlations available to the encoder and decoder, and can increase the reliable rate even when the transmitted system is a single qubit.

This project determines how the largest multiplicative gain depends on the dimensions of the input and the system delivered per channel use. It compares the ordinary classical capacity $`C(T)`$ and entanglement-assisted capacity $`C_E(T)`$ of the same channel. Their ratio can remain large even as both rates approach zero.

## The selected source

The educational anchor is **Mark M. Wilde, *Quantum Information Theory*, second edition, Cambridge University Press (2017)**. [Publisher and DOI 10.1017/9781316809976](https://doi.org/10.1017/9781316809976). The print ISBN is 9781107176164.

Section and page references below refer to this printed edition, as listed in its [publisher contents](https://assets.cambridge.org/97811071/76164/toc/9781107176164_toc.pdf). The [author-hosted notes](https://www.markwilde.com/qit-notes.pdf) and [arXiv manuscript](https://arxiv.org/abs/1106.1445) are accessible versions of the same educational work, with separate updates and page numbering.

Wilde supplies the operational language and standard capacity theorems. The [primary research references](../references/RELATED_WORK.md) retain their roles in attribution and in the additional BKM and channel-image arguments.

## A route through the relevant sections

Use these sections for the specific connections below. The [milestone map](MILESTONES.md) organizes the project around its scientific argument.

| Connection to understand | Wilde, 2nd ed. | Use in this project |
|---|---|---|
| Correlation between a reference and an output | §11.6, p. 315 | [Mutual information in the communication model](../science/model.md#communication-task) |
| Relative entropy as distinguishability from a reference state | §11.8, p. 321 | [The quadratic relative-entropy estimate](../science/bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) |
| Information in a prepared ensemble | §13.3, p. 383 | [The Holevo information radius controls output deviations](../science/output_bound.md) |
| Optimized reference–output correlation | §13.4, p. 389 | [The assisted-capacity formula](../science/model.md#two-standard-capacity-facts) |
| Reliable ordinary communication | §20.3, p. 548 | The inequality $`\chi(T)\le C(T)`$ |
| Reliable communication with preshared entanglement | §21.3, p. 577 | [The final passage from a state inequality to assisted capacity](../science/output_bound.md#from-the-quadratic-bound-to-capacities) |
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

The worked example below uses bits, as in the textbook. The analytical proof uses natural logarithms and nats. Divide every entropy and capacity in that proof by $`\ln2`$ to obtain bits. The multiplier is unchanged.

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

The Bell measurement returns the intended label with probability $`p_{\rm hit}=(1+3q)/4`$ and each of the three other labels with probability $`u=(1-q)/4`$. With a uniform four-label alphabet, the output entropy is two bits and the conditional entropy is $`H_2(p_{\rm hit},u,u,u)`$. Coding across many uses attains

```math
C_E(D_{2,q})=2-H_2(p_{\rm hit},u,u,u).
```

The general assisted-capacity formula, together with the symmetry of this channel, establishes optimality. The [depolarizing comparison](../science/examples.md#3-depolarizing-channels-two-distinct-limits) supplies the argument and its primary sources. The received channel system is still one qubit, so $`b=2`$ in both schemes. Bob's additional qubit was supplied by the preshared resource.

At $`q=1/2`$, the ordinary scheme has error probability $`1/4`$. The assisted scheme has output probabilities $`(5/8,1/8,1/8,1/8)`$ relative to the intended label. Thus, in bits per channel use,

| Quantity | Value at $`q=1/2`$ |
|---|---:|
| $`C=\chi`$ | $`0.1887218755\ldots`$ |
| $`C_E`$ | $`0.4512050593\ldots`$ |
| $`C_E/C`$ | $`2.3908466256\ldots`$ |

The gain already exceeds the noiseless factor of two. Both rates describe asymptotically reliable communication. Each single use still carries a positive error probability.

### Why this leads to a ratio problem

For small positive $`q`$, the exact formulas give

```math
C(D_{2,q})=\frac{q^2}{2\ln2}+O(q^4),
\qquad
C_E(D_{2,q})=\frac{3q^2}{2\ln2}+O(q^3).
```

Their ratio tends to three while both capacities vanish. At $`q=0`$ itself, both capacities are zero and the ratio is undefined. The [limiting calculation](../science/examples.md#fixed-output-dimension-and-vanishing-capacity) keeps these statements separate.

An absolute bound such as $`C_E\le2`$ loses control of the multiplier as $`C`$ vanishes. This qubit example has three independent output directions for $`q>0`$. The general theorem counts those directions to bound the gain uniformly, including channels with arbitrarily large finite input registers.

## What must be added to the textbook foundations

The capacity formulas reduce the problem to comparing correlations created by entangled inputs with information carried by ordinary ensembles. Steps 1–5 derive a first uniform bound. Steps 6–7 sharpen its constants and dimension dependence. Steps 8–9 test what the bound allows and how much entanglement the examples cost.

### 1. Resolve relative entropy into a quadratic form

The matrix logarithm has a derivative that defines the Bogoliubov–Kubo–Mori, or BKM, form. For a positive definite operator $`\tau`$ and any matrix $`Z`$,

```math
K_\tau(Z)=\int_0^\infty
\mathrm{Tr}\!\left[
Z^\dagger(\tau+sI)^{-1}Z(\tau+sI)^{-1}
\right]ds.
```

For Hermitian $`Z`$, this measures the curvature of $`\mathrm{Tr}(\tau\ln\tau)`$ in direction $`Z`$. In a commuting diagonal case it becomes the familiar weighted expression $`\sum_i |Z_{ii}|^2/\tau_i`$. Small reference probabilities therefore receive greater weight.

For density matrices $`\rho,\tau`$ with $`\mathrm{supp}\rho\subseteq\mathrm{supp}\tau`$, restrict to $`\mathrm{supp}\tau`$, where $`\tau>0`$. The inherited [BKM identities](../science/bkm_geometry.md#the-quadratic-form) and [relative-entropy bound](../science/bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) then give

```math
D(\rho\Vert\tau)\le K_\tau(\rho-\tau).
```

The same estimate applies to a positive operator of arbitrary trace if the divergence includes the trace correction $`\mathrm{Tr}(\tau-\rho)`$. It accounts for the identity term in the derivative of $`\mathrm{Tr}(\rho\ln\rho)`$. The proof keeps the spectrum-dependent metric throughout. Replacing every spectral weight by an inverse-smallest-eigenvalue estimate would lose the required uniformity. The relevant research ingredients are credited to [Gao–Rouzé](../references/RELATED_WORK.md#gaorouze2022) and [Wolff et al.](../references/RELATED_WORK.md#wolff2025).

### 2. Regularize an achievable Holevo-radius center

Set $`\eta=\chi(T)`$ in nats. The Holevo information radius gives a state $`\sigma`$ inside the channel’s output image such that every output $`x`$ satisfies $`D(x\Vert\sigma)\le\eta`$. A projective test onto any unit vector gives probabilities $`p`$ from $`x`$ and $`q_0`$ from $`\sigma`$. Data processing and the classical relative-entropy variational bound give

```math
p-\ln(1+(e-1)q_0)
\le D_{\rm Bern}(p\Vert q_0)
\le \eta.
```

Using $`\ln(1+(e-1)q_0)\le(e-1)q_0`$ simultaneously for all these tests proves $`x\le(e-1)\tau`$, where $`\tau=\sigma+\eta I_B`$. The [proof](../science/output_bound.md) separates the achievable center $`\sigma`$ from the regularized operator $`\tau`$, whose trace is $`1+b\eta`$.

For the noisy-qubit example, symmetry gives $`\sigma=I_2/2`$, with $`K_\tau(Z)=(1/2+\eta)^{-1}\mathrm{Tr}(Z^\dagger Z)`$. A pure input gives $`x-\sigma=q(\rho-I_2/2)`$, with squared BKM norm $`q^2/(1+2\eta)`$. The ordinary and assisted capacities both have the same quadratic scale at small depolarizing parameter.

### 3. Use the entropy radius to bound output deviations

The integral formula for $`D(x\Vert\sigma)`$ measures the BKM curvature in direction $`x-\sigma`$ along the segment from $`\sigma`$ to $`x`$. Every point on that segment lies below $`(e-1)\tau`$. By [BKM order and scaling](../science/bkm_geometry.md#monotonicity-in-the-reference-operator), each curvature value is at least $`K_\tau(x-\sigma)/(e-1)`$. The integral of the weight $`1-s`$ is one half, so

```math
\frac{K_\tau(x-\sigma)}{2(e-1)}\le D(x\Vert\sigma)\le\chi(T).
```

Taking the supremum over the outputs gives

```math
M:=\sup_{x\in S}K_\tau(x-\sigma)\le 2(e-1)\chi(T).
```

The center determines the displacement $`x-\sigma`$. The floor controls the curvature that measures it.

### 4. Control entangled inputs using output directions

Define the replacer $`R_\sigma(X)=\mathrm{Tr}(X)\sigma`$ and the difference $`\Delta=T-R_\sigma`$. The translated image spans an $`r`$-dimensional real space of Hermitian matrices. Choose a Hermitian basis $`F_1,\ldots,F_r`$ orthonormal in the BKM form at $`\tau`$. The corresponding input observables are

```math
H_j=\Delta^*\!\left(D\log_\tau(F_j)\right).
```

Here $`\Delta^*`$ is the Hilbert–Schmidt adjoint. Each $`H_j`$ is Hermitian, and its squared expectation on any pure input is at most $`M`$. Its extremal eigenvector therefore gives $`\Vert H_j\Vert_\infty^2\le M`$.

For a pure input/reference state $`\psi_{RA}`$, the [complete amplification estimate](../science/output_bound.md#complete-amplification-through-output-coordinates) now gives

```math
K_{\rho_R\otimes\tau}
\bigl((\mathrm{id}_R\otimes\Delta)(\psi_{RA})\bigr)
\le2\sum_{j=1}^r\Vert H_j\Vert_\infty^2
\le2rM.
```

This step requires more than the ordinary state-radius bound. The proof expands the joint state in Schmidt coordinates, applies the [Schmidt-weight inequality](../science/bkm_geometry.md#the-schmidt-weight-inequality), and sums the result through the Hermitian output coordinates. Its compressed-operator identity treats a non-full-rank input marginal correctly. Zero Schmidt coefficients are removed by restricting to their support. The remaining coefficients can be arbitrarily small. These are the steps that remove dependence on input and reference dimension.

### 5. Account for the floor and return to communication rates

Write $`\omega_{RB}=(\mathrm{id}_R\otimes T)(\psi_{RA})`$. Comparing it with $`A=\rho_R\otimes\tau`$ requires the corrected relative entropy $`\mathrm{Tr}[\omega(\ln\omega-\ln A)]+\mathrm{Tr}(A-\omega)`$. This is mutual information plus a nonnegative marginal comparison with $`\tau`$.

The difference $`\omega_{RB}-A`$ is the centered joint deviation from step 4 minus $`\eta\rho_R\otimes I_B`$. The shift has squared BKM norm $`\eta^2\mathrm{Tr}\,\tau^{-1}\le b\eta`$, so the BKM norm triangle inequality gives

```math
I(R:B)_\omega
\le \left(\sqrt{2rM}+\sqrt{b\eta}\right)^2
\le \left(2\sqrt{(e-1)r}+\sqrt b\right)^2\chi(T).
```

Wilde’s assisted-capacity theorem identifies the maximum on the left with $`C_E(T)`$. The ordinary-capacity theorem gives $`\chi(T)\le C(T)`$. Since $`r\le b^2-1`$, the multiplier grows at most quadratically in $`b`$. The [final comparison](../science/output_bound.md#from-the-quadratic-bound-to-capacities) includes the support and zero-capacity cases.

### 6. Pay once for each output coordinate

The first proof produces two copies of a second moment when bounding $`\max(p,q)`$ by $`p+q`$ for two Schmidt weights. A [stronger entropy inequality](../science/entropy-comparison.md) removes this loss. Let $`S_\tau`$ denote the symmetric logarithmic derivative quadratic form, whose weight at eigenvalues $`u,v`$ is $`2/(u+v)`$. The entropy still has the notation $`S(\rho)`$. For distinct positive eigenvalues the BKM weight is $`h(u,v)=(\ln u-\ln v)/(u-v)`$, with $`h(u,u)=1/u`$ by continuity. Set

```math
\begin{aligned}
J_\tau&=(K_\tau+S_\tau)/2,\\
j(u,v)&=\tfrac12\left(h(u,v)+\frac{2}{u+v}\right).
\end{aligned}
```

Two inequalities work together. The first bounds the corrected divergence by $`J`$. The second transfers a joint weight to an ordinary output weight,

```math
\begin{aligned}
D_{\rm ext}(P\Vert Q)&\le J_Q(P-Q),\\
pq\,j(pu,qv)&\le \frac{p+q}{2}h(u,v).
\end{aligned}
```

The factor $`1/2`$ in the second line survives summation. For each Hermitian input observable in step 4, the summed weight $`(p_i+p_j)/2`$ gives one second moment of the observable compressed to the Schmidt support. Thus the centered joint $`J`$ form is at most $`rM`$.

For a bound involving only $`b`$, choose $`\tau=\sigma+\eta I/3`$. Here the coordinates represent $`x-\tau`$ directly, and the shift is already included in the displacement. In the eigenbasis of $`\sigma`$, a scalar divergence estimate controls diagonal entries. Off the diagonal, test the divergence against a Gibbs state proportional to $`\exp(\ln\sigma+H)`$ with $`H`$ supported on just one pair of indices. Both estimates bound the square of each real, BKM-normalized coordinate by $`2\eta`$.

There are $`b`$ diagonal coordinates and $`2\binom b2`$ off-diagonal ones. Their sum is $`b^2`$. Counting one second moment per coordinate now gives [the output bound](../science/quadratic-output.md)

```math
C_E(T)\le 2b^2\chi(T)\le 2b^2 C(T).
```

### 7. Count only the directions or input vectors that matter

The [joint calculation](../science/joint-dimensions.md) gives a useful first comparison. In the metric of steps 2–5, summing over output directions costs $`2rM`$, while summing over the diagonal and off-diagonal input blocks costs $`(4k-3)M`$ for Schmidt rank $`k`$. Both estimates still pay for adding the floor on all $`b`$ output levels. Two [dimension bounds](../science/dimension-laws.md) remove this cost.

**Few output directions.** Replace the uniform floor by a matrix $`H/2`$, with $`H\ge0`$ and $`H\ge x-2\sigma`$ for every output. Minimizing $`\mathrm{Tr}\,H`$ turns into a measurement problem by semidefinite duality. The measured variation vectors lie in a space of dimension at most $`r`$. The squared projections of the coordinate axes onto this space sum to at most $`r`$. This controls the trace by $`4r\eta/5`$, irrespective of the number of measured outcomes. Applying step 6 at $`\tau=\sigma+H/2`$ and accounting for the added trace gives

```math
C_E(T)\le
\left(\frac{1}{2\ln 2-1}+\frac45\right)r\chi(T).
```

**Few occupied inputs.** Dephase the reference in its Schmidt basis. The information left after dephasing is an ordinary ensemble quantity, at most $`\chi(T)`$. To estimate the lost coherence, group the off-diagonal terms of the BKM form into pairs. For a normalized pair, test the two basis states and their balanced superpositions with real and imaginary relative phases. This bounds the pair’s mutual information by $`6\chi(T)`$. Comparing the pair with its reference sign flip then bounds its BKM cost by $`12\chi(T)`$. The weight of pair $`i,j`$ is $`p_i+p_j`$, where $`p_i`$ denotes a Schmidt probability. For three vectors the sum is two, since each probability occurs twice. In general the sum is $`k-1`$, giving

```math
C_E(T)\le[1+12(a-1)]\chi(T).
```

For every feasible $`a,b,r`$ with $`r\ge1`$, the [matching construction](../science/spectral-optimum.md#prescribing-the-affine-dimension) gives a supremum at least $`\min\{a,r\}`$. The two estimates above give an upper bound of $`12\min\{a,r\}`$ on the gain. No comparison between $`a`$ and $`b`$ is needed.

### 8. Compare weak-signal gain with exact saturation

Perturb a full-rank constant output $`\sigma`$ by a small signal $`tL`$. Keep the dimensions, spectrum and perturbation fixed while $`t\to0`$. The ordinary leading coefficient is half the largest ensemble variance in the output BKM metric. The assisted coefficient measures reference correlations after the output marginal is subtracted. [Shor’s additivity theorem](../references/RELATED_WORK.md#shor2002) gives $`C=\chi`$ for these channels because sufficiently small perturbations admit a measurement and preparation realization.

At $`\sigma=I/b`$ the [local bound](../science/joint-dimensions.md) is $`\min\{r,k+1\}`$ for a rank-$`k`$ witness. The noisy qubit has $`r=3`$ and $`k=2`$, so its limiting ratio of three reaches both terms. For $`r\ge2`$ equality at $`r`$ forces anticommuting observables on the occupied input space and $`k\ge 2^{\lfloor r/2\rfloor}`$. The [Clifford family](../science/sharp_examples.md) realizes this equality. If all outputs commute, their common diagonal basis leaves at most $`b-1`$ directions and a direct argument gives $`C_E\le bC`$.

For general $`\sigma`$ with positive eigenvalues $`u_1,\ldots,u_b`$, the [spectral formula](../science/spectral-optimum.md#the-spectral-formula) optimizes over all finite input dimensions and nonconstant directions. The maximum limiting gain is

```math
\begin{aligned}
G_{\max}(\sigma)&=b-1+4\sum_{s\lt d} f(u_s,u_d),\\
f(u,v)&=\max_{0\lt p\lt1}
\frac{p(1-p)h(pu,(1-p)v)}{h(u,v)}.
\end{aligned}
```

Each pair gets a qubit with its own optimizing Schmidt probability. At equal eigenvalues $`f=1/2`$. When the smaller eigenvalue divided by the larger tends to zero, $`f\to1`$. For a qubit output this changes the weak-signal supremum from three at the uniform spectrum to five over all spectra. No fixed positive spectrum attains five.

For general $`b\ge2`$, let $`G_b`$ denote the supremum over all signal strengths, finite input sizes and effective output dimensions at most $`b`$, excluding zero ordinary capacity. Separating the eigenvalues gives the lower bound and step 6 gives the upper bound,

```math
2b^2-b-1\le G_b\le2b^2 .
```

Thus $`G_b/b^2\to2`$. The exact value at fixed $`b`$ remains open. The [shared-vector construction](../science/spectral-optimum.md#a-smaller-input-using-a-shared-vector) needs only $`1+\binom b2`$ input dimensions to reach the leading coefficient.

### 9. Charge the shared Schmidt entropy

Wilde’s entanglement manipulation theorem gives the asymptotic conversion rate of pure shared states into Bell pairs. Use the marginal entropy in bits as a cost in [Shor’s coding formula](../references/RELATED_WORK.md#shor2004). For example, a pair with weights 0.01 and 0.99 costs about 0.081 ebits per use. In the [rank-two example](../science/finite-entanglement.md#a-rank-two-clifford-benchmark), this partially entangled pair already beats time-sharing between the endpoints.

For a fixed perturbation around $`I/b`$, the [arbitrary-block proof](../science/regularized-assistance.md) allows correlated inputs across any number of channel uses. The cost of an ensemble of blocks is the average entropy of the entire input block divided by its length, in bits. Expanding one fixed block would leave open the possibility that the best block length grows as the signal weakens. Conditioning on measurements at a sparse random subset of sites controls the expansion error uniformly in block length. The limiting gain is then a supremum of quadratic expressions over all finite blocks.

Achieving the full limiting gain $`r\ge2`$ costs at least $`\lfloor r/2\rfloor`$ ebits per use, with equality for a minimal Clifford sector. For a smaller target, ask whether knowing both capacities fixes the cost. The following [pair of channels](../science/equal-endpoints.md) has identical output images and capacities at both endpoints for every sufficiently small nonzero signal. Set $`r=b^2-1`$, take the signal limit first, then increase $`b`$.

| Input sectors | Cost of limiting gain at least $`r/1000`$ | Cost of full gain $`r`$ |
|---|---|---|
| Clifford and inactive | $`\Theta(b^2)`$ | $`\lfloor r/2\rfloor`$ |
| Clifford and Gaussian | $`\Theta(\log b)`$ | $`\lfloor r/2\rfloor`$ |

The baseline matters. With a changing, strongly nonuniform spectrum, [finite signals](../science/spectral-optimum.md#finite-signals-with-vanishing-entanglement-cost) can reach the leading coefficient two while the shared entropy per use tends to zero. The absolute rates of these examples also tend to zero.

## Connect this bridge to the project map

[Milestones M01–M14](MILESTONES.md#background-preliminaries) cover the underlying textbook concepts and the BKM comparison. [M15–M23](MILESTONES.md#m15) follow the channel geometry to the three upper estimates. [M24–M30](MILESTONES.md#m24) compare channel examples, spectra and resource budgets. For the full proofs, use the [scientific account](../science/README.md) and [primary references](../references/RELATED_WORK.md).
