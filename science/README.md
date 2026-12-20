# Scientific account

## Main paper — Sharp Dimension Bounds on the Power of Entanglement Assistance

The [model](model.md) defines ordinary capacity $`C`$, assisted capacity $`C_E`$, the single-use Holevo quantity $`\chi`$ and the three dimensions. The main results have three entry points.

1. **A qubit output.** The [exact qubit theorem](qubit-optimum.md) gives the optimal channel and the analytic reduction to two parameters. The [certificate proof](qubit-certificates.md) handles biased centers. Its [executable checks](../verification/README.md#qubit-proof-certificates) cover the full remaining domain.
2. **Any output dimension.** The [joint dimension law](dimension-laws.md) counts sender dimensions and output directions. The [logarithmic bound](quadratic-output.md) controls the rate at every signal strength. A [positive entropy test](gain-remainder.md) determines the linear term in $`G_b=2b^2-b+O(1)`$. The [weak-signal formula](joint-dimensions.md) and [spectral optimization](spectral-optimum.md) give the lower bound and a smaller sender that suffices for the leading coefficient.
3. **Prescribing the ordinary rate.** The [rate thresholds](attainable-rates.md) separate PPT from measure-and-prepare channels and show how to reach the leading gain with a nearly quadratic sender. The [additive loss](rate-loss.md) quantifies the trade-off across the allowed rates and recovers the [fixed-window theorem](gain-remainder.md#rates-within-a-fixed-additive-window). The [interpretation](interpretation.md#two-kinds-of-near-optimal-gain) compares the targets.

### Proof tools and comparisons

- [BKM geometry](bkm_geometry.md) gives the entropy Hessian. The [Holevo center](output_bound.md) and [averaged metric](entropy-comparison.md) convert control over ordinary outputs into a bound on reference correlations.
- [Clifford channels and commuting outputs](sharp_examples.md) explain the role of coherence. [Worked comparisons](examples.md) cover identity, classical, trine and depolarizing channels.
- The [appendix](appendix-entropy.md) gives an independent integral proof of the entropy comparison.

## Companion study — Entanglement costs near a maximally mixed replacer

1. [One-letter coding](finite-entanglement.md) gives the entropy-budget order for product signals and a rank-two benchmark.
2. [Arbitrary block lengths](regularized-assistance.md) gives the regularized weak-signal formula and the exact cost of saturation.
3. [Equal endpoints](equal-endpoints.md) constructs channels with equal output images and endpoint capacities but different costs for a fixed fraction of the limiting gain.

[Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md) · [Learning guide](../learning/README.md)
