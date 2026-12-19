# Learning the input and output dimension bounds

How much faster can Alice send classical messages through a noisy channel if she and Bob share entanglement? Start with a [noisy qubit](WILDE_BRIDGE.md#ordinary-communication). A Bell pair and a joint measurement give a rate multiplier of about 2.39 when the channel keeps its input half the time. The multiplier approaches three as the channel becomes noisier, even as both rates vanish.

Three dimensions enter the general answer. The sender controls an input of dimension $`a`$, each use delivers a system of effective dimension $`b`$, and the possible output states vary in $`r`$ independent real directions. For every feasible triple with $`r\ge1`$, the supremum of the gain has order $`\min\{a,r\}`$. If only $`b`$ is restricted, the supremum lies between $`2b^2-b-1`$ and $`2b^2`$ for $`b\ge2`$. The upper bounds apply at every signal strength. The matching examples can have tiny absolute rates.

## Reading routes

| Goal | Start here |
|---|---|
| Work through an encoding and decoding example | [From Wilde to the project](WILDE_BRIDGE.md) |
| Follow the dependencies from states to channel capacities | [The 30 milestones](MILESTONES.md) |
| Check which dimensions and resources count | [Communication model](../science/model.md#communication-task) and [output support](../science/model.md#effective-output-dimension) |
| Learn how the comparison works | [BKM geometry](../science/bkm_geometry.md), [the first output bound](../science/output_bound.md), and [joint estimates](../science/joint-dimensions.md) |
| Derive the strongest uniform bounds | [Entropy comparison](../science/entropy-comparison.md), [input and affine dimension](../science/dimension-laws.md), and [the output coefficient two](../science/quadratic-output.md) |
| Find channels with large gains | [Clifford examples](../science/sharp_examples.md) and [the exact effect of the output spectrum](../science/spectral-optimum.md) |
| Price the shared entanglement | [One use](../science/finite-entanglement.md), [arbitrary block lengths](../science/regularized-assistance.md), and [two channels with equal endpoint capacities](../science/equal-endpoints.md) |
| Trace the imported results | [Related work and primary sources](../references/RELATED_WORK.md) |

## How the map fits the science

The educational anchor is **Mark M. Wilde, *Quantum Information Theory*, second edition (2017)** ([Cambridge University Press](https://doi.org/10.1017/9781316809976)). The [bridge](WILDE_BRIDGE.md#the-selected-source) gives the relevant sections in the printed edition and translates notation and units.

[Milestones M01–M14](MILESTONES.md#background-preliminaries) build the communication model and the matrix geometry. [M15–M23](MILESTONES.md#m15) explain how an ordinary information budget constrains correlations with a reference. [M24–M30](MILESTONES.md#m24) test the bounds on channels, optimize the spectrum and ask how much entanglement the examples actually consume. The [scientific account](../science/README.md) gives the precise statements and proofs.
