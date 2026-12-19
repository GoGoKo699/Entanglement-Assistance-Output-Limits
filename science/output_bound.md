# The Holevo center and output coordinates

[Model](model.md) · [Entropy comparison](entropy-comparison.md) · [Output and rate theorem](quadratic-output.md)

The proofs use three facts about the output image. A single state controls all output divergences. Each real coordinate of the image can be tested by an input observable. A product reference turns a joint divergence estimate into a mutual information estimate.

## The regularized Holevo center

Write

```math
S=T(\mathcal S(A)),
\qquad
Q=\mathrm{supp}T(I_A).
```

Every output is supported on $`Q`$ because positivity gives $`T(\rho)\le T(I_A)`$ for every input density matrix $`\rho`$. We restrict the receiving space to $`Q`$, whose dimension is $`b`$. The state $`T(I_A/\dim A)`$ is positive definite there.

Write $`\eta=\chi(T)`$ in nats. If $`\eta=0`$, every pair of output states has zero equal-weight Holevo information. Strict concavity of entropy implies that the two states coincide. Hence $`T`$ is a replacer, and we assume $`\eta>0`$ for the rest of the proof.

**Lemma 1.** There is a state $`\sigma\in S`$ with $`D(x\Vert\sigma)\le\eta`$ for all $`x\in S`$. This state is faithful on $`Q`$.

**Proof.** The set of pairs $`(x,H(x))`$, with $`H(x)=-\mathrm{Tr}(x\ln x)`$, is compact. Its convex hull is compact by Carathéodory's theorem and contains all pairs of ensemble means and average entropies. Maximizing the continuous difference between mean-state entropy and average entropy in this convex hull gives a finite optimal Holevo ensemble $`(p_j,x_j)_j`$. Let $`\sigma=\sum_j p_jx_j`$ be its mean. Include any $`x\in S`$ with weight $`u\in(0,1)`$ and scale the old weights by $`1-u`$. The new mean is $`\sigma_u=(1-u)\sigma+ux`$. Expanding the new ensemble's Holevo information gives

```math
(1-u)\eta+(1-u)D(\sigma\Vert\sigma_u)+uD(x\Vert\sigma_u)\le\eta.
```

Nonnegativity of relative entropy gives $`D(x\Vert\sigma_u)\le\eta`$. Lower semicontinuity as $`u\downarrow0`$ then yields $`D(x\Vert\sigma)\le\eta`$. All outputs are supported on $`\sigma`$, which is therefore positive definite on $`Q`$. $`\square`$

The radius is optimal. Averaging $`D(x_j\Vert z)`$ over the optimal ensemble gives $`\eta+D(\sigma\Vert z)\ge\eta`$ for any candidate state $`z`$ on $`Q`$. The [output estimate](quadratic-output.md#one-reference-for-all-output-coordinates) and [affine estimate](dimension-laws.md#the-affine-bound-by-an-optimized-correction) start from the same $`\sigma`$ and then choose different positive metric references.

## Complete amplification through output coordinates

Let $`Z`$ be Hermitian, $`\tau>0`$ a metric reference on $`Q`$ and $`\Delta(X)=T(X)-\mathrm{Tr}(X)Z`$. Choose a real $`K_\tau`$-orthonormal basis $`(F_j)_{j=1}^n`$ of a Hermitian space containing $`S-Z`$. For $`Z=\sigma`$ choose the span of $`S-\sigma`$, with $`n=r`$. For $`Z=\tau`$ one may use the full space with $`n=b^2`$.

Density matrices span the Hermitian input matrices. By complex linearity, the complex span of the basis contains every $`\Delta(X)`$. Since the BKM inner product is real on Hermitian pairs, the basis stays orthonormal there. With the Hilbert–Schmidt adjoint and [BKM derivative](bkm_geometry.md#the-quadratic-form), put

```math
H_j=\Delta^*(D\log_\tau(F_j)).
```

These operators are Hermitian. Self-adjointness of $`D\log_\tau`$ gives $`\langle F_j,\Delta(X)\rangle_\tau=\mathrm{Tr}(H_jX)`$, hence

```math
\begin{aligned}
\Delta(X)&=\sum_j\mathrm{Tr}(H_j X)F_j,\\
K_\tau(\Delta(X))&=\sum_j|\mathrm{Tr}(H_j X)|^2.
\end{aligned}
```

A bound on the absolute value of coordinate $`j`$ for pure inputs bounds $`\Vert H_j\Vert_\infty`$ by testing an extremal eigenvector. For a pure reference–input state $`\psi`$ with reference marginal $`\rho_R`$, the [averaged metric estimate](entropy-comparison.md#output-coordinates) then gives

```math
\begin{aligned}
Y&=(\mathrm{id}_R\otimes\Delta)(\psi),\\
J_{\rho_R\otimes\tau}(Y)&\le\sum_j\Vert H_j\Vert_\infty^2 .
\end{aligned}
```

This also recovers the BKM estimate used for [weak signals](joint-dimensions.md#bound-at-a-full-rank-baseline). If the squared radius $`\sup_{x\in S}K_\tau(x-Z)`$ is $`M`$, each squared coordinate is at most $`M`$. Since $`K\le2J`$, the joint BKM form is at most $`2nM`$. The argument applies to arbitrary Hermiticity-preserving linear maps with such a coordinate expansion.

## From the quadratic bound to capacities

For a pure reference/input state $`\psi`$, set $`\omega=(\mathrm{id}_R\otimes T)(\psi)`$. Its reference marginal is $`\rho_R`$. Restricting to the reference Schmidt support and the common output support makes $`\rho_R\otimes\tau`$ positive definite. The joint state has no blocks outside these supports by positivity and its marginals.

The [extended relative entropy](bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound) permits the generally unnormalized reference operator $`\tau`$. Its chain rule follows by expanding the tensor-product logarithm and the trace correction.

```math
D_{\mathrm{ext}}(\omega\Vert\rho_R\otimes\tau)
=I(R:B)_\omega+D_{\mathrm{ext}}(\omega_B\Vert\tau)
\ge I(R:B)_\omega.
```

For normalized $`\tau`$ the trace corrections vanish and both divergences are ordinary relative entropies. This is the form used in the [logarithmic rate bound](quadratic-output.md#normalize-before-taking-the-logarithm).
