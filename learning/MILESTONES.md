# Thirty milestones for the input and output dimension laws

[Learning route](README.md) · [Wilde bridge](WILDE_BRIDGE.md) · [Scientific account](../science/README.md) · [Output bound](../science/model.md#uniform-output-bound) · [Dimension laws](../science/dimension-laws.md)

How much can preshared entanglement improve the rate of classical communication? The input dimension $`a`$ and the real affine dimension $`r`$ of the output image control the worst gain jointly. The effective output dimension $`b`$ alone gives a sharp leading coefficient. A separate question asks how many ebits per use a chosen fraction of the gain requires.

The map has **14 background/preliminaries milestones, M01–M14, and 16 narrative/innovation milestones, M15–M30**. The first phase connects channel coding to matrix geometry. The second builds a uniform capacity comparison, tests the dimension dependence with examples and prices the shared resource.

The single educational anchor is **Wilde2017**, Mark M. Wilde, *Quantum Information Theory*, second edition (2017). The [source bridge](WILDE_BRIDGE.md) gives access links, notation and the route through §§11.6, 11.8, 13.3–13.4, 19.4, 20.3 and 21.3. The book supplies the information-theoretic foundations. The linked scientific pages give the additional arguments and cite the original research.

Each milestone records an understanding target, its dependencies and its place in the proof. To start from the main question, read [M14](#m14), then follow the estimates to [M23](#m23) and the examples to [M30](#m30).

<a id="background-preliminaries"></a>

## Phase 1 — Background/preliminaries

The route moves from a single transmitted state to joint systems, information measures and asymptotic communication. It then assembles the dimensions and matrix geometry needed to state a uniform capacity comparison.

<a id="m01"></a>

### M01 — A classical message carried by a quantum system

**ID and phase** · M01 · background/preliminaries.

**Central question** · What is being transmitted, and which physical system carries it?

**Understanding target** · Distinguish a classical message, the quantum state used to encode it, the channel output and the receiver's measurement outcome. Explain why a classical communication task can still involve noncommuting quantum signals and collective decoding.

**Dependencies and story role** · None. This fixes the operational setting before introducing its mathematical representation.

**Conceptual connection** · A capacity concerns reliable message transmission through a physical channel. One measurement alone can leave messages uncertain.

**Source pointers** · [Communication task](../science/model.md#communication-task), [Wilde bridge](WILDE_BRIDGE.md), for the route from physical systems to the capacity notation.

<a id="m02"></a>

### M02 — States, mixtures and occupied support

**ID and phase** · M02 · background/preliminaries.

**Central question** · What information does a density matrix contain about a signal's possible states?

**Understanding target** · Recognize a density matrix as a positive operator of trace one. Distinguish pure states, statistical mixtures and the support spanned by eigenvectors with nonzero eigenvalues. Explain why mixing preparations gives a convex set of states and why a zero eigenvalue identifies an unoccupied direction.

**Dependencies and story role** · M01. This supplies the local state geometry used when the channel's output image is constructed.

**Conceptual connection** · Support controls which output dimensions matter, while convexity later permits both binary signal ensembles and a center chosen inside the image.

**Source pointers** · [Effective output dimension](../science/model.md#effective-output-dimension), [Wilde bridge](WILDE_BRIDGE.md), for state and support conventions used in the project.

<a id="m03"></a>

### M03 — A channel and its entire output image

**ID and phase** · M03 · background/preliminaries.

**Central question** · Which properties make a linear map a physical quantum channel?

**Understanding target** · Explain the roles of complete positivity and trace preservation, including compatibility with an untouched reference system. Recognize that a finite-dimensional channel sends the compact convex input state space to a compact convex output image, and that a replacer produces the same output for every input.

**Dependencies and story role** · M01, M02. The focus expands from an individual signal to all signals available through one device.

**Conceptual connection** · The proof will use the full set of achievable outputs, including the outputs of mixed inputs.

**Source pointers** · [Communication model](../science/model.md#communication-task), [Output image and support](../science/model.md#effective-output-dimension).

<a id="m04"></a>

### M04 — Reference systems and purified inputs

**ID and phase** · M04 · background/preliminaries.

**Central question** · How can a pure joint state represent a mixed channel input?

**Understanding target** · Relate a bipartite state to its reduced states through partial trace. Explain purification and the Schmidt decomposition, including the correspondence between positive Schmidt coefficients and the support of each marginal. Distinguish the input sent through the channel from a reference retained outside it.

**Dependencies and story role** · M02, M03. Joint systems make the entanglement-assisted problem visible and prepare its later matrix expansion.

**Conceptual connection** · Bounding every purified input covers every mixed channel input in the entanglement-assisted capacity formula.

**Source pointers** · Wilde2017 §13.4 for the purified-input role in channel mutual information, [Two standard capacity facts](../science/model.md#two-standard-capacity-facts), [Schmidt expansion in the proof](../science/output_bound.md#complete-amplification-through-output-coordinates).

<a id="m05"></a>

### M05 — Entropy, relative entropy and units

**ID and phase** · M05 · background/preliminaries.

**Central question** · How do entropy and relative entropy measure different aspects of a quantum state?

**Understanding target** · Interpret entropy through a state's spectrum and relative entropy as an ordered comparison between two states. Keep the support condition for finite relative entropy explicit. Explain the convention for zero eigenvalues and why changing from natural logarithms to base two rescales all information quantities equally.

**Dependencies and story role** · M02. This introduces the state functionals from which the communication quantities and the geometric comparison are built.

**Conceptual connection** · The proof uses natural logarithms and the qubit example uses bits. A common rescaling preserves every capacity ratio and multiplicative constant.

**Source pointers** · Wilde2017 §11.8, [Entropy and divergence conventions](../science/model.md#communication-task), [Relative entropy in the geometry page](../science/bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound).

<a id="m06"></a>

### M06 — Correlation as relative entropy

**ID and phase** · M06 · background/preliminaries.

**Central question** · What does mutual information compare in a reference–output state?

**Understanding target** · Explain quantum mutual information both as an entropy combination and as relative entropy from the product of the marginals. Distinguish correlations in the joint state from entropy in either subsystem alone, and understand why local processing cannot increase mutual information.

**Dependencies and story role** · M04, M05. State comparisons now become a measure of correlations that a channel preserves with a reference.

**Conceptual connection** · Entanglement assistance is expressed through reference–output mutual information, which can be bounded using the same relative-entropy geometry as ordinary output states.

**Source pointers** · Wilde2017 §§11.6 and 11.8, [Mutual information convention](../science/model.md#communication-task), [Classical-channel comparison](../science/examples.md#2-a-classical-channel-no-entanglement-assisted-gain).

<a id="m07"></a>

### M07 — Ensembles and Holevo information

**ID and phase** · M07 · background/preliminaries.

**Central question** · How does a collection of possible output states carry information about a classical label?

**Understanding target** · Distinguish an ensemble's Holevo information from the channel quantity $`\chi(T)`$, which optimizes over input ensembles. Explain the difference between the entropy of an average output and the average output entropy. Recognize an equiprobable binary ensemble as a valid candidate in this optimization.

**Dependencies and story role** · M03, M05, M06. The discussion connects individual states to information encoded in a set of signals.

**Conceptual connection** · The optimized ensemble quantity also has a radius formulation. It bounds the relative entropy from each achievable output to a common achievable center.

**Source pointers** · Wilde2017 §13.3, [Definition of the Holevo quantity](../science/model.md#two-standard-capacity-facts), [Binary Holevo information](../science/bkm_geometry.md#a-segment-bound-for-binary-holevo-information).

<a id="m08"></a>

### M08 — Ordinary capacity and the coding theorem

**ID and phase** · M08 · background/preliminaries.

**Central question** · How does single-use Holevo information enter an asymptotic communication rate?

**Understanding target** · Explain memoryless repeated uses, block encoding and collective decoding. Distinguish the general ordinary capacity $`C(T)`$ from the single-use quantity $`\chi(T)`$. Identify HSW achievability as the reason $`\chi(T)\le C(T)`$. The accessible-information Holevo bound alone does not give that direction.

**Dependencies and story role** · M01, M07. This connects the local ensemble quantity to the global operational task.

**Conceptual connection** · The main argument only needs the achievable lower bound on ordinary capacity, so it does not require Holevo additivity for a general channel.

**Source pointers** · Wilde2017 §20.3, [Capacity facts](../science/model.md#two-standard-capacity-facts), primary coding theorems of [Holevo](../references/RELATED_WORK.md#holevo1998) and [Schumacher–Westmoreland](../references/RELATED_WORK.md#schumacher1997).

<a id="m09"></a>

### M09 — What entanglement assistance changes

**ID and phase** · M09 · background/preliminaries.

**Central question** · Which additional resource defines $`C_E(T)`$, and why does mutual information give its capacity?

**Understanding target** · Describe unlimited preshared entanglement without an extra communication channel. Explain the maximization over purified inputs in the entanglement-assisted capacity formula. Recover the factor of two for an identity channel while distinguishing that example from a claim about every noisy channel.

**Dependencies and story role** · M04, M06, M08. The two capacities can now be compared under their exact resource assumptions.

**Conceptual connection** · The proof must relate optimized reference–output correlations to information achievable without preshared entanglement through the same channel.

**Source pointers** · Wilde2017 §§13.4 and 21.3, [BSST theorem](../references/RELATED_WORK.md#bsst2002), [Identity example](../science/examples.md#1-identity-the-familiar-factor-of-two).

<a id="m10"></a>

### M10 — Input size, output support and affine image

**ID and phase** · M10 · background/preliminaries.

**Central question** · What do the input dimension $`a`$, effective output dimension $`b`$, and affine image dimension $`r`$ each count?

**Understanding target** · Explain why all outputs lie on $`\mathrm{supp}T(I_A)`$ and why the image contains a state positive on that support. Distinguish the support dimension from the number of independent real output variations, with $`r\le b^2-1`$. Relate the input dimension to the Schmidt rank of a pure reference–input state.

**Dependencies and story role** · M02, M03, M04. The operational setting is connected to the dimensions appearing in the theorems.

**Conceptual connection** · The output count can remain small even when the occupied input and reference spaces are large.

**Source pointers** · [Effective output dimension and affine span](../science/model.md#effective-output-dimension), [joint dimension laws](../science/joint-dimensions.md).

<a id="m11"></a>

### M11 — Expectations and matrix inequalities

**ID and phase** · M11 · background/preliminaries.

**Central question** · How can scalar expectation values control an operator statement?

**Understanding target** · Interpret $`X\le Y`$ as positivity of $`Y-X`$. Test this condition on a matrix with nonzero off-diagonal entries. Relate a Hermitian operator's spectral norm to its largest absolute expectation over unit vectors. Distinguish control over all unit vectors from bounds on a few entries in one chosen basis.

**Dependencies and story role** · M02, M10. This supplies the matrix reasoning used for both the dominating center and the Hermitian coefficient operators.

**Conceptual connection** · Operator domination controls all output directions, while Hermiticity later turns pure-input expectation bounds into norm bounds independent of input dimension.

**Source pointers** · [Domination proof](../science/output_bound.md), [Hermitian coefficient bounds](../science/output_bound.md#complete-amplification-through-output-coordinates).

<a id="m12"></a>

### M12 — The spectrum-dependent BKM quadratic form

**ID and phase** · M12 · background/preliminaries.

**Central question** · Which local geometry is naturally associated with quantum relative entropy?

**Understanding target** · Explain the BKM form $`K_\sigma`$ as the Hessian of negative von Neumann entropy at a positive reference state and as a weighted squared size of matrix displacements. Recognize its positive spectral weights, its definition on complex matrices and its dependence on the entire reference spectrum.

**Dependencies and story role** · M05, M11. The proof's geometric tool is introduced without replacing the reference state by a smallest-eigenvalue estimate.

**Conceptual connection** · The same quadratic form can describe ordinary output variations and joint reference–output variations, allowing a direct comparison between them.

**Source pointers** · [The BKM quadratic form](../science/bkm_geometry.md#the-quadratic-form), primary presentations in [Gao–Rouzé](../references/RELATED_WORK.md#gaorouze2022) and [Wolff et al.](../references/RELATED_WORK.md#wolff2025). Wilde2017 §11.8 supplies the relative-entropy foundation.

<a id="m13"></a>

### M13 — From local curvature to a global divergence bound

**ID and phase** · M13 · background/preliminaries.

**Central question** · Why can a quadratic form bound relative entropy beyond an infinitesimal approximation?

**Understanding target** · Explain BKM order monotonicity and scaling, then connect them to the exact entropy integral along a state segment. Understand that $`D(\rho\Vert\sigma)\le K_\sigma(\rho-\sigma)`$ is a global inequality for density matrices $`\rho,\sigma`$ with a positive definite reference state $`\sigma`$, even for singular $`\rho`$.

**Dependencies and story role** · M12. The local metric becomes a usable tool for bounding full information quantities.

**Conceptual connection** · This inherited comparison is what permits a bound on the complete quadratic form to control entanglement-assisted communication.

**Source pointers** · [BKM order](../science/bkm_geometry.md#monotonicity-in-the-reference-operator), [Relative-entropy upper bound](../science/bkm_geometry.md#relative-entropy-and-its-quadratic-upper-bound), [Gao–Rouzé](../references/RELATED_WORK.md#gaorouze2022), Lemmas 2.1–2.2.

<a id="m14"></a>

### M14 — The uniform comparison that remains to be proved

**ID and phase** · M14 · background/preliminaries.

**Central question** · Why do separate capacity bounds leave the dimension dependence of their ratio open?

**Understanding target** · Use the two capacity formulas and output geometry to formulate a comparison $`C_E(T)\le f(a,b,r)\chi(T)`$. Explain why the multiplier must stay controlled when the ordinary capacity and the nonzero eigenvalues in the output spectrum become small. Identify the output-only estimate as one requirement and the simultaneous input and output constraint as another.

**Dependencies and story role** · M07, M08, M09, M10, M13. This synthesizes the background into the comparison addressed by the uniform proof.

**Conceptual connection** · A small capacity can be divided out only after bounding the assisted capacity proportionally to it.

**Source pointers** · [Why the spectrum and the budget matter](../science/interpretation.md#why-the-spectrum-and-the-budget-matter), [prior bounds](../references/RELATED_WORK.md#position-of-the-result), [joint dimension laws](../science/joint-dimensions.md).

<a id="narrative-innovation"></a>

## Phase 2 — Narrative/innovation

Begin with a center of the output image. Use two quadratic forms to count correlations with the reference. Then compare three ways to bound the gain and test them with weak signals at different spectra. Finally, charge for the shared entropy even when inputs can be correlated across arbitrarily many uses.

<a id="m15"></a>

### M15 — A Holevo-radius center with a spectral floor

**ID and phase** · M15 · narrative/innovation.

**Central question** · How can a single reference operator control every achievable output at small ordinary capacity?

**Understanding target** · Set $`\eta=\chi(T)`$ in nats and explain why the Holevo information radius supplies an achievable center $`\sigma`$ with $`D(x\Vert\sigma)\le\eta`$ for every output $`x`$. Apply the binary measurement of a unit-vector projector, then apply the classical variational inequality to get $`p\le(e-1)q+\eta`$, where $`p,q`$ are the measured probabilities for $`x,\sigma`$. Convert the bound over all unit vectors to $`x\le(e-1)\tau`$ for $`\tau=\sigma+\eta I_B`$.

**Dependencies and story role** · M05, M07, M10, M11, M14. This turns attainable communication information into a matrix-order estimate.

**Conceptual connection** · The floor depends on the channel’s own Holevo quantity. The domination constant is independent of output dimension and of the smallest output eigenvalue.

**Source pointers** · [Holevo-radius center and domination](../science/output_bound.md), [Entropy units](WILDE_BRIDGE.md#translating-notation-and-assumptions).

<a id="m16"></a>

### M16 — Relative entropy bounds the regularized radius

**ID and phase** · M16 · narrative/innovation.

**Central question** · How does the entropy radius around $`\sigma`$ control output deviations in the geometry defined by $`\tau`$?

**Understanding target** · Apply the relative-entropy Taylor integral along the segment from $`\sigma`$ to $`x`$. The whole segment lies below $`(e-1)\tau`$, so its BKM curvature is at least $`K_\tau(x-\sigma)/(e-1)`$. Integrate with weight $`1-s`$ and use $`D(x\Vert\sigma)\le\chi(T)`$ to obtain

```math
M:=\sup_{x\in\mathcal S_T}K_\tau(x-\sigma)
\le 2(e-1)\chi(T).
```

**Dependencies and story role** · M07, M12, M13, M15. This gives a bound on all achievable output deviations.

**Conceptual connection** · The reference state $`\sigma`$ determines the displacement and the achievable entropy radius. The larger positive operator $`\tau`$ sets the curvature used to measure that displacement.

**Source pointers** · [BKM order](../science/bkm_geometry.md#monotonicity-in-the-reference-operator), [Bound on the regularized output radius](../science/output_bound.md).

<a id="m17"></a>

### M17 — Remove the replacer and keep the output directions

**ID and phase** · M17 · narrative/innovation.

**Central question** · Which part of the channel carries variations away from the chosen center?

**Understanding target** · Define the replacement map $`R_\sigma(X)=\mathrm{Tr}(X)\sigma`$ and the difference $`\Delta=T-R_\sigma`$. Explain why Hermitian inputs map into the real translated image span $`V`$, while arbitrary complex inputs map into $`V+iV`$, whose Hermitian basis has $`r`$ elements.

**Dependencies and story role** · M03, M10, M15. The output geometry is rewritten as a linear map suited to tensoring with a reference.

**Conceptual connection** · The channel may have many input coordinates, but every output variation is expressible through the same finite collection of Hermitian output directions.

**Source pointers** · [Affine image dimension](../science/model.md#effective-output-dimension), [Replacement map and image span](../science/output_bound.md#complete-amplification-through-output-coordinates).

<a id="m18"></a>

### M18 — Hermitian coordinates transfer the radius to the input

**ID and phase** · M18 · narrative/innovation.

**Central question** · Why can each output coordinate be controlled without counting input basis states?

**Understanding target** · Explain how a Hermitian output basis orthonormal in the BKM form at $`\tau`$ defines the dual Hermitian input operators $`H_j`$. Relate Parseval's identity to the sum of squared coefficient expectations. Use the full set of pure input states and Hermiticity to obtain $`\Vert H_j\Vert_\infty^2\le M`$.

**Dependencies and story role** · M11, M12, M16, M17. The ordinary-output radius becomes a dimension-independent norm certificate for each coordinate.

**Conceptual connection** · The Hilbert–Schmidt adjoint transfers a metric coefficient to an input observable. A Hermitian spectral bound then replaces entry-by-entry input counting.

**Source pointers** · [Output basis, adjoint and coefficient operators](../science/output_bound.md#complete-amplification-through-output-coordinates), [Complex BKM inner product](../science/bkm_geometry.md#the-quadratic-form).

<a id="m19"></a>

### M19 — Two quadratic forms for one relative entropy

**ID and phase** · M19 · narrative/innovation.

**Central question** · How do the Schmidt weights change when the joint estimate uses a second metric?

**Understanding target** · In a reference eigenbasis, compare the BKM weight $`h(u,v)`$ with the symmetric logarithmic derivative weight $`2/(u+v)`$. Their average $`j`$ defines $`J=(K+S)/2`$. Explain the two steps

```math
\begin{aligned}
D_{\rm ext}(P\Vert Q)&\le J_Q(P-Q),\\
pq\,j(pu,qv)&\le\frac{p+q}{2}h(u,v).
\end{aligned}
```

Here $`p,q`$ are positive Schmidt probabilities and $`u,v`$ are output eigenvalues. Work on the support of the reference. Contrast this with the inherited factor $`\max(p,q)`$ for BKM alone.

**Dependencies and story role** · M04, M12, M13, M18. This brings the estimate for ordinary outputs into the calculation with a quantum reference.

**Conceptual connection** · The averaged metric still bounds full relative entropy. Its scalar inequality gives precisely the weight of one Hermitian second moment.

**Source pointers** · [Metric comparison and Schmidt weights](../science/entropy-comparison.md), [BKM weight alone](../science/bkm_geometry.md#the-schmidt-weight-inequality), [Wolff et al.](../references/RELATED_WORK.md#wolff2025), equation (13).

<a id="m20"></a>

### M20 — Compress to the occupied Schmidt subspace

**ID and phase** · M20 · narrative/innovation.

**Central question** · Why must the sum over Schmidt indices use the compressed coefficient operator?

**Understanding target** · Let $`P`$ project onto the input Schmidt support and let $`H_j`$ represent one output coordinate as in M18. Derive

```math
\begin{aligned}
\sum_{k,l}\frac{p_k+p_l}{2}|(H_j)_{lk}|^2
&=\mathrm{Tr}[\rho_A(PH_jP)^2]\\
&\le\mathrm{Tr}(\rho_A H_j^2).
\end{aligned}
```

Show that the difference comes from the positive operator $`PH_j(I-P)H_jP`$.

**Dependencies and story role** · M11, M18, M19. This handles rank-deficient marginals without a lower bound on the positive Schmidt weights.

**Conceptual connection** · If each squared observable norm is at most $`M`$, summing over $`r`$ directions costs at most $`rM`$ for $`J`$. The BKM-only argument gives $`2rM`$.

**Source pointers** · [Output coordinates](../science/entropy-comparison.md#output-coordinates), [BKM-only calculation](../science/output_bound.md#complete-amplification-through-output-coordinates), [compression regression](../verification/README.md#complete-amplification-audit).

<a id="m21"></a>

### M21 — Bound the gain using the output support alone

**ID and phase** · M21 · narrative/innovation.

**Central question** · Can each real matrix coordinate receive the same information budget?

**Understanding target** · First use the uniform shift of M15 and the BKM triangle inequality to recover the [initial bound](../science/output_bound.md#from-the-quadratic-bound-to-capacities). Then take $`\tau=\sigma+\eta I/3`$ and expand $`x-\tau`$ directly in a full Hermitian basis orthonormal for $`K_\tau`$. A scalar divergence controls one diagonal entry. A Gibbs test supported on two levels controls the real and imaginary parts of an off-diagonal entry. Show that each squared coordinate is at most $`2\eta`$.

**Dependencies and story role** · M06, M08, M09, M15, M16, M20. This returns to communication rates through the product-reference comparison, BSST and HSW.

**Conceptual connection** · There are $`b`$ diagonal directions and $`2\binom b2`$ off-diagonal directions. One moment per direction gives $`C_E\le2b^2\chi\le2b^2C`$.

**Source pointers** · [The output coefficient](../science/quadratic-output.md), [shifted reference](../science/entropy-comparison.md#shifting-the-reference), Wilde2017 §§20.3 and 21.3.

<a id="m22"></a>

### M22 — A correction that counts active output directions

**ID and phase** · M22 · narrative/innovation.

**Central question** · How can the bound adapt when the output support is large but only a few directions vary?

**Understanding target** · Minimize the trace of $`H\ge0`$ subject to $`H\ge x-2\sigma`$ for all outputs. Interpret the dual of each finite problem as a measurement. Its weighted outcome variations span at most $`r`$ real dimensions. The squared lengths of the projected coordinate axes sum to at most $`r`$. Follow how this gives $`\mathrm{Tr}\,H\le4r\eta/5`$. At $`\tau=\sigma+H/2`$ the integrated curvature factor is $`2\ln2-1`$.

**Dependencies and story role** · M07, M10, M15, M16, M17, M20, M21. The correction is adapted to the output image.

**Conceptual connection** · After bounding the mixed term in the shifted quadratic form, the added cost is at most $`\mathrm{Tr}\,H`$. The result is $`C_E\le(1/(2\ln2-1)+4/5)r\chi`$, valid even when $`r`$ stays fixed and $`b`$ grows.

**Source pointers** · [Affine dimension proof](../science/dimension-laws.md), [shifting the reference](../science/entropy-comparison.md#shifting-the-reference).

<a id="m23"></a>

### M23 — A linear input bound from Schmidt pairs

**ID and phase** · M23 · narrative/innovation.

**Central question** · How can we remove the output dimension altogether?

**Understanding target** · Dephase the reference in the Schmidt basis. Its remaining mutual information is at most $`\chi`$. Express the BKM upper bound on lost coherence as a sum over pairs. For each normalized pair, use the two basis states, their real and imaginary balanced superpositions, and a sign flip on the reference to obtain the bound $`12\chi`$. Verify $`\sum_{i\lt j}(p_i+p_j)=k-1`$ for Schmidt rank $`k`$.

**Dependencies and story role** · M04, M07, M09, M13, M19, M20. This completes a bound independent of the output size and complements M21–M22.

**Conceptual connection** · The result is $`C_E\le(12a-11)\chi`$. For a replacer all rates vanish and the inequalities hold directly. For nonconstant channels the ratio is bounded even as capacities or positive output eigenvalues approach zero.

**Source pointers** · [Schmidt pairs](../science/dimension-laws.md), [earlier calculation using a common floor](../science/joint-dimensions.md), [communication model](../science/model.md).

<a id="m24"></a>

### M24 — Image dimension does not determine the gain

**ID and phase** · M24 · narrative/innovation.

**Central question** · What can identity, classical and measurement channels teach about the bound's meaning?

**Understanding target** · Contrast the identity channel's factor of two with the absence of an assisted gain for a fixed-basis classical stochastic channel. Explain why a noncommuting trine measurement can benefit despite a classical output and entanglement-breaking dynamics. Relate commuting output images to $`r\le b-1`$ without inferring equality of capacities.

**Dependencies and story role** · M06, M09, M10, M21, M22. Established examples separate a uniform geometric bound from an exact characterization of enhancement.

**Conceptual connection** · Output dimension and affine dimension constrain a universal upper estimate. The encoding and measurement structure still determine the actual capacity ratio.

**Source pointers** · [Identity and classical examples](../science/examples.md), [Classical output and the trine measurement](../science/examples.md#classical-output-alone-does-not-imply-this-equality), [Shor](../references/RELATED_WORK.md#shor2002) and [Holevo](../references/RELATED_WORK.md#holevo2012).

<a id="m25"></a>

### M25 — Enlarging an irrelevant input register

**ID and phase** · M25 · narrative/innovation.

**Central question** · Why do separate input and output counts describe different channel restrictions?

**Understanding target** · Explain how appending an input register that the channel discards enlarges $`a`$ while preserving the state image and both capacities. Use local preprocessing in both directions to justify the equality for arbitrary block codes, including entanglement-assisted codes.

**Dependencies and story role** · M03, M08, M09, M22, M23. A concrete invariance connects the uniform theorem to the communication task.

**Conceptual connection** · The output-image estimate survives input padding. With actual input dimension constrained, the Schmidt-block estimate can supply a smaller upper bound.

**Source pointers** · [Input-padding construction](../science/examples.md#4-input-padding-leaves-the-communication-problem-unchanged), [joint dimension laws](../science/joint-dimensions.md).

<a id="m26"></a>

### M26 — Weak depolarizing signals at fixed dimension

**ID and phase** · M26 · narrative/innovation.

**Central question** · What happens to enhancement when a fixed-dimensional channel approaches a replacer?

**Understanding target** · Interpret the depolarizing parameter and the exact ordinary and assisted capacity formulas. At fixed $`b`$, explain why both capacities vanish quadratically as the parameter tends to zero while their ratio approaches $`b+1`$. Keep this limit distinct from the undefined ratio at the exact replacer.

**Dependencies and story role** · M05, M07, M09, M23. A solvable family shows why comparing small capacities is physically informative.

**Conceptual connection** · An enhancement greater than two is compatible with both rates being small and with a finite uniform bound at fixed output dimension.

**Source pointers** · [Depolarizing model and capacities](../science/examples.md#3-depolarizing-channels-two-distinct-limits), [Fixed-dimension weak-signal limit](../science/examples.md#fixed-output-dimension-and-vanishing-capacity), [Holevo](../references/RELATED_WORK.md#holevo2002) and [King](../references/RELATED_WORK.md#king2003).

<a id="m27"></a>

### M27 — Optimize the output spectrum one pair at a time

**ID and phase** · M27 · narrative/innovation.

**Central question** · Which part of the weak-signal gain changes when the baseline spectrum becomes uneven?

**Understanding target** · Keep the dimensions, perturbation and positive baseline fixed as the signal vanishes. Normalize by the ordinary enclosing radius. With unrestricted finite input dimension, derive the maximum $`b-1+4\sum_{s\lt d}f(u_s,u_d)`$. Give each pair its own qubit with the optimizing Schmidt weights. Explain why $`f(u,u)=1/2`$ and why $`f(u,v)\to1`$ as $`u/v\to0`$.

**Dependencies and story role** · M07, M09, M12, M20, M24, M26. This identifies the exact weak-signal optimum and supplies a lower bound for arbitrary channels.

**Conceptual connection** · A uniform baseline gives $`b^2-1`$. Separating the levels gives the supremum $`2b^2-b-1`$. The upper bound from M21 shows that the unrestricted gain $`G_b`$ at output dimension at most $`b`$ satisfies $`G_b/b^2\to2`$. The finite-dimensional gap is at most $`b+1`$.

**Source pointers** · [Spectral formula](../science/spectral-optimum.md#the-spectral-formula), [Clifford construction](../science/sharp_examples.md), [Shor’s additivity theorem](../references/RELATED_WORK.md#shor2002).

<a id="m28"></a>

### M28 — Match the order for every feasible input and image dimension

**ID and phase** · M28 · narrative/innovation.

**Central question** · Can a small input create many independent reference correlations?

**Understanding target** · Connect one common input vector to $`m`$ others and assign each connection a distinct pair of output levels. Balanced superpositions bound the ordinary radius. Unequal Schmidt weights give a joint score approaching $`4m`$ as the spectrum separates. For $`r\ge2`$ use

```math
m=\min\{a-1,\lfloor r/2\rfloor,\tbinom b2\}.
```

If $`2m\lt r`$, add independent perturbations of arbitrarily small nonzero size. For $`r=1`$ use a single nonconstant direction.

**Dependencies and story role** · M10, M14, M22, M23, M25, M27. This matches the universal upper bounds and identifies the role of the input size.

**Conceptual connection** · For every $`a,b\ge2`$ and $`1\le r\le\min(a^2-1,b^2-1)`$, the supremum at those exact dimensions is $`\Theta(\min\{a,r\})`$. Optimizing over $`r`$ gives $`\Theta(\min\{a,b^2-1\})`$ for every aspect ratio. At the uniform baseline, exact local gain $`r\ge2`$ forces Schmidt rank at least $`2^{\lfloor r/2\rfloor}`$.

**Source pointers** · [Shared input vector](../science/spectral-optimum.md#a-smaller-input-using-a-shared-vector), [exact saturation](../science/joint-dimensions.md#exact-saturation-of-the-output-rank-coefficient), [related work](../references/RELATED_WORK.md#position-of-the-result).

<a id="m29"></a>

### M29 — Check a finite signal and its entanglement cost

**ID and phase** · M29 · narrative/innovation.

**Central question** · What absolute rates and resources underlie a large capacity ratio?

**Understanding target** · In the two-level-group example at $`b=64`$, compute the entropy of the Schmidt weights and the two changed eigenvalues in each affected block. Confirm a cost near 0.2724 ebits per use and a witness rate about 2233.79 times the upper bound on ordinary capacity. The latter capacity is only about $`3.8\times10^{-37}`$ nats per use. Explain why high precision is needed. Compare this concrete calculation with the compression regression and the depolarizing benchmark.

**Dependencies and story role** · M05, M20, M26, M27, M28. This connects exact inequalities with reproducible finite calculations.

**Conceptual connection** · The small rate matters for interpretation. Finite computations can expose a normalization or support error. The proofs establish the asymptotic statements, including the example with vanishing entanglement cost at a changing baseline.

**Source pointers** · [Finite signals](../science/spectral-optimum.md#finite-signals-with-vanishing-entanglement-cost), [verification route](../verification/README.md), [depolarizing benchmarks](../science/examples.md).

<a id="m30"></a>

### M30 — Charge for entanglement across arbitrary blocks

**ID and phase** · M30 · narrative/innovation.

**Central question** · Do ordinary and unlimited capacities determine the entanglement cost of an intermediate rate?

**Understanding target** · At a fixed perturbation around $`I/b`$, charge the average entropy of an entire input block in bits divided by its length. Explain why a Taylor expansion at fixed block length alone cannot justify exchanging the signal limit with the supremum over lengths. Condition on rank-one measurement outcomes at a sparse random subset of sites and pad the measured sites with zero-cost letters. Trace how this bounds the error uniformly. Explain why near equality at almost all sites forces the entropy cost of a Clifford sector.

**Dependencies and story role** · M04, M05, M09, M20, M27, M28, M29. This connects the one-use analysis with the regularized capacity and separates exact saturation from reaching a fraction of it.

**Conceptual connection** · Full limiting gain $`r\ge2`$ requires at least $`\lfloor r/2\rfloor`$ ebits per use and a minimal Clifford sector attains this cost. Two channel families with $`r=b^2-1`$ have identical output images and endpoint capacities for sufficiently small nonzero signal. Achieving limiting gain $`r/1000`$ costs $`\Theta(b^2)`$ ebits per use in one family and $`\Theta(\log b)`$ in the other. Take the signal limit before increasing $`b`$.

**Source pointers** · [One-use analysis](../science/finite-entanglement.md), [arbitrary blocks](../science/regularized-assistance.md), [equal endpoint capacities](../science/equal-endpoints.md), [Wilde §19.4 bridge](WILDE_BRIDGE.md#9-charge-the-shared-schmidt-entropy).
