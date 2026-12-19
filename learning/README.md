# Learning the input and output dimension bounds

How much faster can Alice send classical messages through a noisy channel if she and Bob share entanglement? Start with a [noisy qubit](WILDE_BRIDGE.md#ordinary-communication). A Bell pair and a joint measurement give a rate multiplier of about 2.39 when the channel keeps its input half the time. The multiplier approaches three as the channel becomes noisier, even as both rates vanish.

Write $`C`$ for ordinary capacity and $`C_E`$ for capacity with unlimited preshared entanglement. Three dimensions enter the [general answer](../science/dimension-laws.md). The sender controls an input of dimension $`a`$, each use delivers a system of effective dimension $`b`$, and the possible output states vary in $`r`$ independent real directions. For every feasible triple with $`r\ge1`$, the supremum of the gain $`C_E/C`$ has order $`\min\{a,r\}`$. If only $`b`$ is restricted, the supremum lies between $`2b^2-b-1`$ and $`2b^2-2`$ for $`b\ge2`$.

**Must a large multiplier come with a small rate?** The [rate bound](../science/quadratic-output.md#the-rate-cost-of-approaching-two) gives $`C_E\le2\ln(1+(b^2-1)C)`$ in nats per use. Along any sequence with $`C\gt0`$ and $`C_E/(b^2 C)\to2`$, both $`b^2 C`$ and $`C_E`$ must tend to zero. The [qubit calculation](WILDE_BRIDGE.md#6-what-the-multiplier-costs-in-rate) shows how to use the bound in bits.

## Find a proof

| Goal | Start here |
|---|---|
| Check which dimensions and resources count | [Communication model](../science/model.md#communication-task) and [output support](../science/model.md#effective-output-dimension) |
| Compare an ordinary ensemble with an entangled input | [Holevo center](../science/output_bound.md#the-regularized-holevo-center), [BKM geometry](../science/bkm_geometry.md) and [Gram proof](../science/entropy-comparison.md#short-proof-by-a-gram-representation) |
| Derive the uniform bounds | [Input and affine dimensions](../science/dimension-laws.md) and [the output coefficient two](../science/quadratic-output.md) |
| Find channels with large gains | [Weak signals](../science/joint-dimensions.md#the-weak-signal-capacity-ratio), [Clifford examples](../science/sharp_examples.md) and [the exact effect of the output spectrum](../science/spectral-optimum.md) |
| Price the shared entanglement | [One use](../science/finite-entanglement.md), [arbitrary block lengths](../science/regularized-assistance.md), and [two channels with equal endpoint capacities](../science/equal-endpoints.md) |
| Trace the imported results | [Related work and primary sources](../references/RELATED_WORK.md) |

## Two ways to study

**With the textbook**, follow [From Wilde to the project](WILDE_BRIDGE.md). The guide maps the relevant sections of Mark M. Wilde’s [*Quantum Information Theory*, second edition (2017)](https://doi.org/10.1017/9781316809976) to the qubit example and translates notation and units.

**For independent study**, follow [the 30 milestones](MILESTONES.md). [M01–M14](MILESTONES.md#background-preliminaries) build the communication model and matrix geometry. [M15–M23](MILESTONES.md#m15) explain how an ordinary information budget constrains correlations with a reference. [M24–M30](MILESTONES.md#m24) test the bounds on channels, optimize the spectrum and ask how much entanglement the examples actually consume. The [scientific account](../science/README.md) gives the precise statements and proofs.
