# Scientific account

## Main paper — Sharp Dimension Bounds on the Power of Entanglement Assistance

The [model](model.md) defines ordinary capacity $`C`$, assisted capacity $`C_E`$, the single-use Holevo quantity $`\chi`$ and the three dimensions. The argument answers three questions.

1. **How large can the gain be?** The [main theorem](dimension-laws.md) counts input dimensions and independent output directions. The [output theorem](quadratic-output.md) bounds the gain by $`2(b^2-1)`$ for any sender and any output spectrum.
2. **Which channels approach it?** The [weak-signal formula](joint-dimensions.md) reduces the ratio to two quadratic optimizations. [Optimizing by spectrum](spectral-optimum.md) gives the lower bound $`2b^2-b-1`$. A [smaller sender](spectral-optimum.md#a-smaller-input-using-a-shared-vector) already suffices for the leading coefficient.
3. **What rate is possible near the limit?** [Normalizing the joint reference](quadratic-output.md#normalize-before-taking-the-logarithm) gives a logarithmic bound. The [rate consequence](quadratic-output.md#the-rate-cost-of-approaching-two) applies even to channels far outside the examples. The [interpretation](interpretation.md) separates necessary rate decay from the faster decay of the construction.

### Proof tools and comparisons

- [BKM geometry](bkm_geometry.md) gives the entropy Hessian. The [Holevo center](output_bound.md) and [averaged metric](entropy-comparison.md) convert control over ordinary outputs into a bound on reference correlations.
- [Clifford channels and commuting outputs](sharp_examples.md) explain the role of coherence. [Worked comparisons](examples.md) cover identity, classical, trine and depolarizing channels.
- The [appendix](appendix-entropy.md) gives an independent integral proof of the entropy comparison.

## Companion study — Entanglement costs near a maximally mixed replacer

1. [One-letter coding](finite-entanglement.md) gives the entropy-budget order for product signals and a rank-two benchmark.
2. [Arbitrary block lengths](regularized-assistance.md) gives the regularized weak-signal formula and the exact cost of saturation.
3. [Equal endpoints](equal-endpoints.md) constructs channels with equal output images and endpoint capacities but different costs for a fixed fraction of the limiting gain.

[Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md) · [Learning guide](../learning/README.md)
