# Thirty-four milestones for the input and output dimension laws

[Learning route](README.md) · [Wilde bridge](WILDE_BRIDGE.md) · [Scientific account](../science/README.md) · [Output bound](../science/quadratic-output.md) · [Dimension laws](../science/dimension-laws.md)

How much can preshared entanglement improve the rate of classical communication? The input dimension $`a`$ and the real affine dimension $`r`$ of the output image control the worst gain jointly. The effective output dimension $`b`$ alone fixes the quadratic and linear terms of the largest gain. A separate question asks how many ebits per use a chosen fraction of the gain requires.

The map has **14 background/preliminaries milestones, M01–M14, and 20 narrative/innovation milestones, M15–M34**. The first phase connects channel coding to matrix geometry. The second builds a uniform capacity comparison, tests the dimension dependence with examples and tracks the costs in entanglement and communication rate.

The single educational anchor is **Wilde2017**, Mark M. Wilde, *Quantum Information Theory*, second edition (2017). The [source bridge](WILDE_BRIDGE.md) gives access links, notation and the route through §§11.6, 11.8, 13.3–13.4, 19.4, 20.3 and 21.3. The book supplies the information-theoretic foundations. The linked scientific pages give the additional arguments and cite the original research.

Each milestone records an understanding target, its dependencies and its place in the proof. To start from the main question, read [M14](#m14), then follow the estimates to [M23](#m23), the examples to [M30](#m30) and the sharper bounds to [M34](#m34).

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

**Source pointers** · Wilde2017 §13.4 for the purified-input role in channel mutual information, [Two standard capacity facts](../science/model.md#two-standard-capacity-facts), [Schmidt expansion in the proof](../science/entropy-comparison.md#output-coordinates).

<a id="m05"></a>

### M05 — Entropy, relative entropy and units

**ID and phase** · M05 · background/preliminaries.

**Central question** · How do entropy and relative entropy measure different aspects of a quantum state?

**Understanding target** · Interpret entropy through a state's spectrum and relative entropy as an ordered comparison between two states. Keep the support condition for finite relative entropy explicit. Explain the convention for zero eigenvalues and why changing from natural logarithms to base two rescales all information quantities equally.

**Dependencies and story role** · M02. This introduces the state functionals from which the communication quantities and the geometric comparison are built.

**Conceptual connection** · The proof uses natural logarithms and the qubit example uses bits. Rescaling both rates preserves the ratio. In the nonlinear bound, a rate in bits must first be multiplied by $`\ln2`$ inside the logarithm.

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

**Source pointers** · Wilde2017 §13.3, [Definition of the Holevo quantity](../science/model.md#two-standard-capacity-facts), [Binary ensembles in the proof](../science/dimension-laws.md#the-midpoint-estimate).

<a id="m08"></a>

### M08 — Ordinary capacity and the coding theorem

**ID and phase** · M08 · background/preliminaries.

**Central question** · How does single-use Holevo information enter an asymptotic communication rate?

**Understanding target** · Explain memoryless repeated uses, block encoding and collective decoding. Distinguish the general ordinary capacity $`C(T)`$ from the single-use quantity $`\chi(T)`$. Identify HSW achievability as the reason $`\chi(T)\le C(T)`$. The accessible-information Holevo bound alone does not give that direction.

**Dependencies and story role** · M01, M07. This connects the local ensemble quantity to the global operational task.

**Conceptual connection** · The dimension upper bounds use the achievable lower bound on ordinary capacity. To prescribe the ordinary rate in [M34](#m34), one must also bound $`\chi(T^{\otimes n})/n`$ for every block length $`n`$.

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

**Source pointers** · [Effective output dimension and affine span](../science/model.md#effective-output-dimension), [joint dimension laws](../science/dimension-laws.md).

<a id="m11"></a>

### M11 — Expectations and matrix inequalities

**ID and phase** · M11 · background/preliminaries.

**Central question** · How can scalar expectation values control an operator statement?

**Understanding target** · Interpret $`X\le Y`$ as positivity of $`Y-X`$. Test this condition on a matrix with nonzero off-diagonal entries. Relate a Hermitian operator's spectral norm to its largest absolute expectation over unit vectors. Distinguish control over all unit vectors from bounds on a few entries in one chosen basis.

**Dependencies and story role** · M02, M10. This supplies the matrix reasoning used for the affine correction and the Hermitian coefficient operators.

**Conceptual connection** · Operator domination controls all output directions, while Hermiticity later turns pure-input expectation bounds into norm bounds independent of input dimension.

**Source pointers** · [Affine correction](../science/dimension-laws.md#the-affine-bound-by-an-optimized-correction), [Hermitian coefficient bounds](../science/output_bound.md#complete-amplification-through-output-coordinates).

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

**Source pointers** · [Why the spectrum and the budget matter](../science/interpretation.md#why-the-spectrum-and-the-budget-matter), [prior bounds](../references/RELATED_WORK.md#position-of-the-result), [joint dimension laws](../science/dimension-laws.md).

<a id="narrative-innovation"></a>

## Phase 2 — Narrative/innovation

Begin with a center of the output image. Use two quadratic forms to count correlations with the reference. Then compare three ways to bound the gain and test them with weak signals at different spectra. Charge for the shared entropy even when inputs can be correlated across arbitrarily many uses. Then sharpen the dimension estimate and compare the absolute rates allowed by different gain targets.

<a id="m15"></a>

### M15 — Find a common center and split the signal range

**ID and phase** · M15 · narrative/innovation.

**Central question** · When does the dimension of the delivered system already control the rate?

**Understanding target** · Set $`N=b^2-1`$ and $`\eta=\chi(T)`$ in nats. Handle a replacer separately. For $`b\ge2`$ and $`\eta\ge1/(b+1)`$, use $`I(R:B)\le2S(B)\le2\ln b`$ and $`1+N\eta\ge b`$ to prove $`C_E\le2\ln(1+N\eta)`$. For $`0\lt\eta\lt1/(b+1)`$, find an achievable Holevo center $`\sigma`$ with $`D(x\Vert\sigma)\le\eta`$ for every output $`x`$.

**Dependencies and story role** · M05, M06, M07, M09, M10, M14. The remaining proof uses the ordinary information budget of the channel.

**Conceptual connection** · One output is positive on the effective output support. Its finite divergence from the center forces $`\sigma`$ to be positive there too.

**Source pointers** · [Holevo center](../science/output_bound.md#the-regularized-holevo-center), [signal range](../science/quadratic-output.md#one-reference-for-all-output-coordinates).

<a id="m16"></a>

### M16 — Keep both outcomes of a population measurement

**ID and phase** · M16 · narrative/innovation.

**Central question** · Why do the diagonal coordinates together cost at most $`2\eta(b-1)`$?

**Understanding target** · Measure one eigenvector of $`\sigma`$ and its complement. With $`u=\sigma_{ss}`$ and $`p=x_{ss}`$, apply Jensen’s inequality to both terms of the binary divergence integral. Explain the mean $`1/3`$ of the density $`2(1-t)`$. Complete the square with $`k=\eta/3`$, $`c=1-2k`$ and $`\tau=c\sigma+k I`$ to obtain

```math
\frac{(p-\tau_s)^2}{\tau_s}\le 2\eta(1-\tau_s),
\qquad \mathrm{Tr}\,\tau=1+d,\quad d=(b-2)k.
```

**Dependencies and story role** · M05, M12, M13, M15. This identifies the reference for all coordinates. Here $`k`$ denotes the shift. In M23 and later it denotes Schmidt rank.

**Conceptual connection** · The right sides sum to $`2\eta(b-1-d)`$ even if a different input maximizes each population deviation.

**Source pointers** · [Diagonal entries](../science/quadratic-output.md#diagonal-entries), [qubit check](WILDE_BRIDGE.md#2-measure-one-output-level-and-its-complement).

<a id="m17"></a>

### M17 — Bound a coherence with a two-level test

**ID and phase** · M17 · narrative/innovation.

**Central question** · How does a small entropy radius constrain a complex off-diagonal entry?

**Understanding target** · For $`s\lt t`$, choose a Hermitian test supported on the two off-diagonal entries and match the phase of $`x_{st}`$. Compare $`x`$ to the Gibbs state proportional to $`\exp(\ln\sigma+H)`$. With $`L=1/h`$ the logarithmic mean and $`u,v`$ the corresponding eigenvalues of $`\sigma`$, derive

```math
|x_{st}|^2\le\eta\bigl(L(u,v)+\eta/4\bigr)
\le\frac{\eta}{c}L(\tau_s,\tau_t).
```

**Dependencies and story role** · M05, M12, M15, M16. The same reference controls both populations and coherences.

**Conceptual connection** · Each real and imaginary part is multiplied by $`\sqrt{2h(\tau_s,\tau_t)}`$ in BKM coordinates. Each squared coordinate costs at most $`2\eta/c`$, even when $`u/v`$ is tiny.

**Source pointers** · [Off-diagonal entries](../science/quadratic-output.md#off-diagonal-entries), [BKM weights](../science/bkm_geometry.md#the-quadratic-form).

<a id="m18"></a>

### M18 — Transfer coordinate bounds to input observables

**ID and phase** · M18 · narrative/innovation.

**Central question** · Why can we bound the response of an observable without counting input basis states?

**Understanding target** · In a Hermitian basis $`F_j`$ orthonormal for $`K_\tau`$, expand $`T(X)-\mathrm{Tr}(X)\tau=\sum_j\mathrm{Tr}(H_jX)F_j`$. Show that each $`H_j`$ is Hermitian and test an eigenvector of largest absolute eigenvalue. Sum the bounds from M16 and M17 to get

```math
\sum_j\Vert H_j\Vert_\infty^2
\le2\eta(b-1)+2\eta b(b-1)/c\le 2N\eta/c .
```

**Dependencies and story role** · M03, M10, M11, M12, M16, M17. Pure-input tests now give norm bounds for the observables.

**Conceptual connection** · Use all $`b^2`$ basis elements since $`x-\tau`$ can have nonzero trace. The improved diagonal estimate gives the factor $`N=b^2-1`$. Translating by an achievable center instead allows a basis of the $`r`$ image directions in M22.

**Source pointers** · [Coefficient expansion](../science/output_bound.md#complete-amplification-through-output-coordinates), [output proof](../science/quadratic-output.md).

<a id="m19"></a>

### M19 — Prove the entropy comparison using a Gram matrix

**ID and phase** · M19 · narrative/innovation.

**Central question** · Why does averaging two quadratic forms still give an upper bound on relative entropy?

**Understanding target** · Average the BKM and symmetric logarithmic derivative forms to get $`J=(K+S)/2`$ with weight $`j(u,v)=(h(u,v)+2/(u+v))/2`$. Verify its Gram representation. Use positivity of the cross terms between positive summands, then the rank-one estimate, to obtain $`D_{\mathrm{ext}}(P\Vert Q)\le J_Q(P-Q)`$ on the support of $`Q`$.

**Dependencies and story role** · M02, M05, M12, M13. The comparison applies to singular inputs and references of arbitrary positive trace.

**Conceptual connection** · For density matrices $`P,Q`$ with $`\mathrm{supp}(P)\subseteq\mathrm{supp}(Q)`$, apply the comparison to $`sP,Q`$ and optimize over $`s\gt0`$. Recover $`D(P\Vert Q)\le\ln(1+J_Q(P-Q))`$.

**Source pointers** · [Gram proof](../science/entropy-comparison.md#short-proof-by-a-gram-representation), [normalization](../science/entropy-comparison.md#normalized-states-and-the-logarithmic-bound).

<a id="m20"></a>

### M20 — Compress to the occupied Schmidt subspace

**ID and phase** · M20 · narrative/innovation.

**Central question** · How does a joint quantity reduce to one second moment per observable?

**Understanding target** · For positive Schmidt probabilities $`p,q`$ and output eigenvalues $`u,v`$, prove $`pq\,j(pu,qv)\le(p+q)h(u,v)/2`$. Apply Parseval’s identity in the output basis. With $`P`$ the input Schmidt support projection, show that

```math
\begin{aligned}
\sum_{i,l}\frac{p_i+p_l}{2}|(H_j)_{li}|^2
&=\mathrm{Tr}[\rho_A(PH_jP)^2]\\
&\le\mathrm{Tr}(\rho_A H_j^2).
\end{aligned}
```

**Dependencies and story role** · M04, M11, M18, M19. The sum includes only occupied Schmidt indices. The difference in the last line comes from $`PH_j(I-P)H_jP\ge0`$.

**Conceptual connection** · For the joint output $`\omega`$ from a pure input and $`Q=\rho_R\otimes\tau`$, summing gives $`J_Q(\omega-Q)\le 2N\eta/c`$. No positive lower bound on the occupied Schmidt weights is required.

**Source pointers** · [Schmidt weights](../science/entropy-comparison.md#schmidt-weights), [output coordinates](../science/entropy-comparison.md#output-coordinates), [compression example](WILDE_BRIDGE.md#5-sum-one-second-moment-per-coordinate).

<a id="m21"></a>

### M21 — Normalize the reference and infer the rate cost

**ID and phase** · M21 · narrative/innovation.

**Central question** · Can a channel sequence reach the leading coefficient two while keeping a positive assisted rate bounded away from zero?

**Understanding target** · Set $`\widehat Q=Q/(1+d)`$. Use homogeneity of $`j`$ and $`j(u,u)=1/u`$ to verify $`J_{\widehat Q}(\omega-\widehat Q)=(1+d)J_Q(\omega-Q)-d^2`$. Apply the product-reference chain rule and M19. Check $`(1+d)/c=1+b\eta/(3c)\le1+N\eta/2`$, then combine both cases of M15 with the capacity theorems to get

```math
C_E\le2\ln(1+N\chi)\le2\ln(1+NC)
\qquad\text{in nats per use}.
```

**Dependencies and story role** · M05, M06, M08, M09, M15, M16, M19, M20. Normalization turns the joint estimate into a nonlinear bound on capacity.

**Conceptual connection** · Set $`y=b^2 C\gt0`$ and $`\delta=2-C_E/y`$. Use $`2\ln(1+y)/y\le 2-y/(1+y)`$ to show $`y\le\delta/(1-\delta)`$ when $`\delta\lt1`$. Conclude that $`\delta\to0`$ forces $`b^2 C\to0`$ and $`C_E\to0`$. Explain why $`C_E\le2N\chi`$ also forces $`b\to\infty`$ and $`\chi/C\to1`$ in this limit.

**Source pointers** · [Product reference](../science/output_bound.md#from-the-quadratic-bound-to-capacities), [rate cost](../science/quadratic-output.md#the-rate-cost-of-approaching-two), [conversion to bits](WILDE_BRIDGE.md#6-what-the-multiplier-costs-in-rate).

<a id="m22"></a>

### M22 — A correction that counts active output directions

**ID and phase** · M22 · narrative/innovation.

**Central question** · How can the bound adapt when the output support is large but only a few directions vary?

**Understanding target** · Minimize the trace of $`H\ge0`$ subject to $`H\ge x-2\sigma`$ for all outputs. Interpret the dual of each finite problem as a measurement. Its weighted outcome variations span at most $`r`$ real dimensions. The squared lengths of the projected coordinate axes sum to at most $`r`$. Follow how this gives $`\mathrm{Tr}\,H\le4r\eta/5`$. At $`\tau=\sigma+H/2`$ the integrated curvature factor is $`2\ln2-1`$.

**Dependencies and story role** · M07, M10, M11, M13, M15, M18, M20. The correction is adapted to the output image.

**Conceptual connection** · After bounding the mixed term in the shifted quadratic form, the added cost is at most $`\mathrm{Tr}\,H`$. The result is $`C_E\le(1/(2\ln2-1)+4/5)r\chi`$, valid even when $`r`$ stays fixed and $`b`$ grows.

**Source pointers** · [Affine dimension proof](../science/dimension-laws.md#the-affine-bound-by-an-optimized-correction), [shifting the reference](../science/entropy-comparison.md#shifting-the-reference).

<a id="m23"></a>

### M23 — A linear input bound from Schmidt pairs

**ID and phase** · M23 · narrative/innovation.

**Central question** · How can we remove the output dimension altogether?

**Understanding target** · Dephase the reference in the Schmidt basis. Its remaining mutual information is at most $`\chi`$. Express the BKM upper bound on lost coherence as a sum over pairs. For each normalized pair, use the two basis states, their real and imaginary balanced superpositions, and a sign flip on the reference to obtain the bound $`12\chi`$. Verify $`\sum_{i\lt j}(p_i+p_j)=k-1`$ for Schmidt rank $`k`$.

**Dependencies and story role** · M04, M07, M09, M13, M19, M20. This completes a bound independent of the output size and complements M21–M22.

**Conceptual connection** · Combine $`C_E\le(12a-11)\chi`$ with M21 and M22. The smallest of $`12a-11`$, $`(1/(2\ln2-1)+4/5)r`$ and $`2(b^2-1)`$ bounds the gain for every nonconstant channel. A replacer has zero rates.

**Source pointers** · [Schmidt pairs](../science/dimension-laws.md#a-linear-bound-from-schmidt-pairs), [midpoint estimate](../science/dimension-laws.md#the-midpoint-estimate), [communication model](../science/model.md).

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

**Conceptual connection** · The output-image estimate survives input padding. With actual input dimension constrained, the Schmidt-pair estimate can supply a smaller upper bound.

**Source pointers** · [Input-padding construction](../science/examples.md#4-input-padding-leaves-the-communication-problem-unchanged), [joint dimension laws](../science/dimension-laws.md).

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

**Dependencies and story role** · M07, M09, M12, M20, M21, M24, M26. This identifies the exact weak-signal optimum and supplies a lower bound for arbitrary channels.

**Conceptual connection** · A uniform baseline gives $`b^2-1`$. Separating the levels gives the weak-signal supremum. Together with M21 this yields $`2b^2-b-1\le G_b\le2b^2-2`$ at output dimension at most $`b`$. These estimates fix the leading coefficient $`G_b/b^2\to2`$. [M31](#m31) determines the linear term.

**Source pointers** · [Weak-signal limit](../science/joint-dimensions.md#the-weak-signal-capacity-ratio), [spectral formula](../science/spectral-optimum.md#the-spectral-formula), [Clifford construction](../science/sharp_examples.md), [Shor’s additivity theorem](../references/RELATED_WORK.md#shor2002).

<a id="m28"></a>

### M28 — Match the order for every feasible input and image dimension

**ID and phase** · M28 · narrative/innovation.

**Central question** · Can a small input create many independent reference correlations?

**Understanding target** · Connect one common input vector to $`m`$ others and assign each connection a distinct pair of output levels. Balanced superpositions bound the ordinary radius. Give the common vector Schmidt probability $`p`$ and split the rest equally. First separate the spectrum to get a joint score approaching $`4mp`$, then let $`p\uparrow1`$. For $`r\ge2`$ use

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

**Understanding target** · In the example with two groups of output levels at $`b=64`$, compute the entropy of the Schmidt weights and the two changed eigenvalues in each affected block. Confirm a cost near 0.2724 ebits per use and a witness rate about 2233.79 times the upper bound on ordinary capacity. The ordinary rate is about $`3.8\times10^{-37}`$ nats per use. Explain why the calculation needs high precision and why it gives a lower bound on the gain.

**Dependencies and story role** · M05, M20, M21, M26, M27, M28. This connects exact inequalities with reproducible finite calculations.

**Conceptual connection** · The separate construction using all pairs and a geometric spectrum approaches coefficient two with vanishing shared entropy. M21 forces the absolute rates to vanish for every sequence approaching two. The entanglement cost depends on the construction.

**Source pointers** · [Two groups of levels](../science/spectral-optimum.md#a-polynomial-ordinary-rate), [geometric spectrum](../science/spectral-optimum.md#reaching-the-leading-coefficient-two), [rate necessity](../science/quadratic-output.md#the-rate-cost-of-approaching-two), [verification route](../verification/README.md).

<a id="m30"></a>

### M30 — Charge for entanglement across arbitrary blocks

**ID and phase** · M30 · narrative/innovation.

**Central question** · Do ordinary and unlimited capacities determine the entanglement cost of an intermediate rate?

**Understanding target** · At a fixed perturbation around $`I/b`$, charge the average entropy of an entire input block in bits divided by its length. Explain why a Taylor expansion at fixed block length alone cannot justify exchanging the signal limit with the supremum over lengths. Condition on rank-one measurement outcomes at a sparse random subset of sites and pad the measured sites with zero-cost letters. Trace how this bounds the error uniformly. Explain why near equality at almost all sites forces the entropy cost of a Clifford sector.

**Dependencies and story role** · M04, M05, M09, M20, M27, M28, M29. This connects the one-use analysis with the regularized capacity and separates exact saturation from reaching a fraction of it.

**Conceptual connection** · Full limiting gain $`r\ge2`$ requires at least $`\lfloor r/2\rfloor`$ ebits per use and a minimal Clifford sector attains this cost. Two channel families with $`r=b^2-1`$ have identical output images and endpoint capacities for sufficiently small nonzero signal. Achieving limiting gain $`r/1000`$ costs $`\Theta(b^2)`$ ebits per use in one family and $`\Theta(\log b)`$ in the other. Take the signal limit before increasing $`b`$.

**Source pointers** · [One-use analysis](../science/finite-entanglement.md), [arbitrary blocks](../science/regularized-assistance.md), [equal endpoint capacities](../science/equal-endpoints.md), [Wilde §19.4 bridge](WILDE_BRIDGE.md#9-charge-the-shared-schmidt-entropy).

<a id="m31"></a>

### M31 — Determine the linear term in the output bound

**ID and phase** · M31 · narrative/innovation.

**Central question** · How far above the weak-signal benchmark can a channel of arbitrary signal strength go?

**Understanding target** · Set $`W_b=2b^2-b-1`$. Keep the positive test matrix in the entropy remainder and derive $`G_b-W_b\le9(b-1)/16`$ by bounding the diagonal terms. Group the shifted eigenvalues into intervals $`[u,2u)`$. Explain why near equality on a large group would force an approximate sign reversal that contradicts positivity. For isolated levels, identify the savings on widely separated pairs that cover the derivative terms.

**Dependencies and story role** · M13, M16–M21, M27. Here the constraints on several coordinates at once improve the estimate obtained by counting each separately.

**Conceptual connection** · The combined estimate gives $`0\le G_b-W_b\le K_0`$ for an absolute constant. The proof determines the coefficient of $`b`$ without a useful numerical estimate for $`K_0`$.

**Source pointers** · [Positive entropy test and dimension bound](../science/gain-remainder.md), [spectral integral](../science/appendix-entropy.md).

<a id="m32"></a>

### M32 — From a prescribed rate to a fixed additive window

**ID and phase** · M32 · narrative/innovation.

**Central question** · How much gain does a prescribed rate cost, and when can the loss stay bounded?

**Understanding target** · Let $`J_{b,\mathcal A}(r_b)`$ be the supremum of the gain at effective dimension exactly $`b`$ and $`C=r_b\gt0`$ in the chosen class $`\mathcal A`$, allowing any finite sender. Take $`q=2`$ for all channels or those with positive partial transpose (PPT), and $`q=3`$ for measure-and-prepare channels. With $`L=\ln(1/(b^q r_b))\to\infty`$, count pairs of shifted log eigenvalues at each distance scale. Explain how integrating the savings in M31 gives the lower bound in

```math
1+G_b-J_{b,\mathcal A}(r_b)=\Theta\!\left(1+\frac{b^2(\ln L)^2}{L}\right).
```

**Dependencies and story role** · M21, M27, M29, M31. The benchmark $`G_b`$ is unrestricted in every class. The added one leaves losses below unit scale unresolved.

**Conceptual connection** · Substitute $`L=A b^2(\ln b)^2`$ for fixed $`A\gt0`$ to see why bounded loss is possible. For any fixed $`D\gt0`$, impose $`C_E/C\ge W_b-D`$ with $`C\gt0`$ and effective output dimension at most $`b`$. The supremum of each rate is $`\exp[-\Theta_D(b^2(\ln b)^2)]`$. Check how recovering the $`b-1`$ diagonal directions lets a measure-and-prepare construction meet this specific window around $`W_b`$.

**Source pointers** · [Gain loss at a prescribed rate](../science/rate-loss.md), [fixed additive window](../science/gain-remainder.md#rates-within-a-fixed-additive-window).

<a id="m33"></a>

### M33 — Find the exact gain for a qubit output

**ID and phase** · M33 · narrative/innovation.

**Central question** · Can a biased qubit output or a larger input improve on the negative depolarizing boundary?

**Understanding target** · Evaluate both capacities at depolarizing parameter $`-1/3`$. For the converse, dephase the output in the Holevo center’s eigenbasis. Explain why this leaves at most $`\chi`$ mutual information. Follow the bounds on the lost coherence and verify how the analytic tails, rational rectangles and neighborhood of equality cover all centers and radii.

**Dependencies and story role** · M07, M09, M19–M21, M26, M27. A solvable example becomes a global optimum through a separate upper bound.

**Conceptual connection** · The weak-signal supremum is five. At finite strength $`G_2=\ln(4/3)/[(5/3)\ln2-\ln3]=5.079759\ldots`$. Distinguish the interval inequalities needed in the proof from tests on individual sample channels.

**Source pointers** · [Exact qubit optimum](../science/qubit-optimum.md), [interval certificates](../science/qubit-certificates.md), [verification](../verification/README.md).

<a id="m34"></a>

### M34 — Prescribe the ordinary rate at leading coefficient two

**ID and phase** · M34 · narrative/innovation.

**Central question** · Which channels allow $`C=1/(b^2\ln b)`$ nats per use and $`C_E/(b^2 C)\to2`$?

**Understanding target** · Use the classes and exponents of M32. Show why $`b^q r_b\to0`$ is necessary and sufficient at positive rates. Check both orientations of the rectangular matrix sum to prove complete positivity before and after transposing the output. In the [induction over block length](../science/attainable-rates.md#conditional-quadratic-estimates-for-every-block-length), explain why $`-W'\le Y'_i\le W'`$ gives $`Y'_iP'=Y'_i`$ for the support projection $`P'`$ of $`W'`$. Trace how conditioning on two measurement outcomes bounds the ordinary rate for entangled block inputs. Use continuity to tune $`C=r_b`$ exactly for all sufficiently large $`b`$.

**Dependencies and story role** · M08, M09, M12, M21, M23, M27, M30–M32. Apply M23 to obtain $`a\ge(1/6-o(1))b^2`$. For the leading coefficient, $`a\le b^2g_b`$ suffices for any $`g_b\to\infty`$. The quantitative optimum in M32 allows any finite sender.

**Conceptual connection** · For the proposed example a PPT channel gives $`C_E\sim2/\ln b`$. Derive $`C_E/C\le b\sqrt{2(b-1)\ln b}=o(b^2)`$ for measure-and-prepare channels from $`C_E\le\sqrt{2(b-1)\chi}`$. To sharpen $`C=O(b^{-3})`$ to $`C=o(b^{-3})`$ at leading coefficient two, use M31 to show that only $`o(b)`$ eigenvalues of the Holevo center reach $`1/(Hb)`$ for fixed $`H\gt1`$. Apply separability on the remaining levels before letting $`H\to\infty`$.

**Source pointers** · [Rate thresholds and construction](../science/attainable-rates.md), [necessary decay](../science/quadratic-output.md#the-rate-cost-of-approaching-two), [worked comparison](WILDE_BRIDGE.md#10-return-to-the-qubit-and-compare-rate-targets).
