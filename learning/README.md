# Learning the input and output dimension bounds

How much faster can Alice send classical messages through a noisy channel if she and Bob share entanglement? Start with a [noisy qubit](WILDE_BRIDGE.md#ordinary-communication). A Bell pair and a joint measurement give a rate multiplier of about 2.39 when the channel keeps its input half the time. The multiplier approaches three as the channel becomes noisier, even as both rates vanish.

Write $`C`$ for ordinary capacity and $`C_E`$ for capacity with unlimited preshared entanglement. Three dimensions enter the [general answer](../science/dimension-laws.md). The sender controls an input of dimension $`a`$, each use delivers a system of effective dimension $`b`$, and the possible output states vary in $`r`$ independent real directions. For every feasible triple with $`r\ge1`$, the supremum of the gain $`C_E/C`$ has order $`\min\{a,r\}`$. With only the output dimension capped at $`b`$, the [supremum](../science/gain-remainder.md) is $`2b^2-b+O(1)`$.

**Can a qubit do better than three?** Yes. Measuring along a uniformly random Pauli axis and preparing the opposite eigenstate gives a gain of about 5.08. The [qubit theorem](../science/qubit-optimum.md) proves this is optimal over all finite input dimensions. Its upper bound includes a [computer-assisted proof](../science/qubit-certificates.md) for channels with a biased Holevo center.

**Must a large multiplier come with a small rate?** The [rate bound](../science/quadratic-output.md#the-rate-cost-of-approaching-two) gives $`C_E\le2\ln(1+(b^2-1)C)`$ in nats per use. Along any sequence with $`C\gt0`$ and $`C_E/(b^2 C)\to2`$, both $`b^2 C`$ and $`C_E`$ must tend to zero. The [qubit calculation](WILDE_BRIDGE.md#6-what-the-multiplier-costs-in-rate) shows how to use the bound in bits.

**Which ordinary rates can Alice choose?** For that leading coefficient, [every positive sequence](../science/attainable-rates.md) $`C=r_b=o(b^{-2})`$ works, even for channels whose Choi matrix has positive partial transpose (PPT). Measure-and-prepare channels can achieve the same coefficient exactly when $`r_b=o(b^{-3})`$. In each case $`b^2g_b`$ input dimensions suffice for any $`g_b\to\infty`$. The [loss in gain at a prescribed rate](../science/rate-loss.md) explains why staying [within a fixed additive window](../science/gain-remainder.md#rates-within-a-fixed-additive-window) of $`2b^2-b-1`$ forces much faster decay.

## Find a proof

| Goal | Start here |
|---|---|
| Check which dimensions and resources count | [Communication model](../science/model.md#communication-task) and [output support](../science/model.md#effective-output-dimension) |
| Compare an ordinary ensemble with an entangled input | [Holevo center](../science/output_bound.md#the-regularized-holevo-center), [BKM geometry](../science/bkm_geometry.md) and [Gram proof](../science/entropy-comparison.md#short-proof-by-a-gram-representation) |
| Derive the uniform bounds | [Input and affine dimensions](../science/dimension-laws.md) and [the output coefficient two](../science/quadratic-output.md) |
| Find channels with large gains | [Weak signals](../science/joint-dimensions.md#the-weak-signal-capacity-ratio), [Clifford examples](../science/sharp_examples.md) and [the exact effect of the output spectrum](../science/spectral-optimum.md) |
| Prescribe the ordinary capacity | [Worked comparison](WILDE_BRIDGE.md#10-return-to-the-qubit-and-compare-rate-targets), [rate thresholds](../science/attainable-rates.md) and [additive loss](../science/rate-loss.md) |
| Price the shared entanglement | [One use](../science/finite-entanglement.md), [arbitrary block lengths](../science/regularized-assistance.md), and [two channels with equal endpoint capacities](../science/equal-endpoints.md) |
| Trace the imported results | [Related work and primary sources](../references/RELATED_WORK.md) |

## Two ways to study

**With the textbook**, follow [From Wilde to the project](WILDE_BRIDGE.md). The guide maps the relevant sections of Mark M. Wilde’s [*Quantum Information Theory*, second edition (2017)](https://doi.org/10.1017/9781316809976) to the qubit example and translates notation and units.

**For independent study**, follow [the 34 milestones](MILESTONES.md). [M01–M14](MILESTONES.md#background-preliminaries) build the communication model and matrix geometry. [M15–M23](MILESTONES.md#m15) explain how an ordinary information budget constrains correlations with a reference. [M24–M30](MILESTONES.md#m24) test the bounds on channels, optimize the spectrum and ask how much entanglement the examples actually consume. [M31–M34](MILESTONES.md#m31) sharpen the dimension bound, find the qubit optimum and compare rate thresholds and losses. The [scientific account](../science/README.md) gives the precise statements and proofs.
