# What the dimension scaling means

[Model](model.md) · [Sharp bounds](dimension-laws.md) · [Matching channels](spectral-optimum.md)

## Quantum and commuting outputs

A receiver with a $`b`$-dimensional output can observe changes in level populations and in coherences between levels. Each unordered pair of levels has two real coherence coordinates. If all outputs commute, one common basis diagonalizes every output, leaving only the $`b-1`$ independent population coordinates.

For unrestricted finite input dimension, write $`G_b`$ for the largest ratio in supremum at effective output dimension at most $`b`$, excluding constant channels. The [universal bound](quadratic-output.md) and the [spectral construction](spectral-optimum.md#optimizing-over-the-spectrum) give

```math
 2b^2-b-1\le G_b\le 2b^2 .
```

The same two bounds hold for the supremum restricted to measure-and-prepare channels. These channels destroy entanglement between the transmitted system and any reference. Their prepared states can still be noncommuting. The receiver can decode correlations between those states and the retained share of a preshared state.

For [commuting outputs](sharp_examples.md#commuting-outputs-give-a-linear-law) the corresponding supremum is between $`b-1`$ and $`b`$. Even a measurement channel can have a gain, as the [trine measurement](examples.md) illustrates.

## How large must the sender be?

At prescribed dimensions $`a,b\ge2`$ the largest gain has order $`\min\{a,b^2-1\}`$. An input dimension of order $`b^2`$ is necessary for quadratic gain. For the full leading coefficient, [one input vector shared across all pairs](spectral-optimum.md#reaching-the-leading-coefficient-two) suffices with $`1+\binom b2`$ input dimensions.

When the image varies along only $`r`$ independent real directions the sharp order becomes $`\min\{a,r\}`$. For example, at fixed $`r`$ one can enlarge the output support indefinitely without making the ratio unbounded. The [affine bound](dimension-laws.md#the-affine-bound-by-an-optimized-correction) controls all signal strengths.

## Why the spectrum and the budget matter

The largest ratio near the maximally mixed replacer is $`b^2-1`$ for unrestricted sender dimension. A [different spectrum](spectral-optimum.md#the-spectral-formula) changes the contribution of each pair of levels. Separating all eigenvalues lets the supremum approach $`2b^2-b-1`$. The limit in signal strength precedes the optimization over spectra. Neither limit replaces the global upper bound.

The [finite-signal examples](spectral-optimum.md#finite-signals-with-vanishing-entanglement-cost) attain quadratic gain with vanishing entanglement cost per use by varying the baseline. Both absolute rates are small. At the exact replacer both vanish, and their ratio is undefined.

At a maximally mixed baseline, [product signals](finite-entanglement.md) require a logarithmic budget for order-optimal gain over the channel families studied there. For arbitrary block lengths [exact saturation](regularized-assistance.md) at $`r\ge2`$ costs at least $`\lfloor r/2\rfloor`$ ebits per use. Even if the two endpoint capacities and the output image agree, [two channels](equal-endpoints.md) can require logarithmic and quadratic budgets in $`b`$ to reach the same fraction of the limiting gain.

## Relation to earlier bounds

[Wolff et al.](../references/RELATED_WORK.md#wolff2025) posed the linear input and output-only questions. The [entropy comparison](entropy-comparison.md) enables both a sum over Schmidt pairs and a sum over output coordinates. The former has total pair weight $`k-1`$ at Schmidt rank $`k`$. The latter controls each coordinate with a shifted Holevo center.

## Open questions

- What is the exact global $`G_b`$ at fixed $`b`$? The difference between the bounds is $`b+1`$. The [negative-boundary depolarizing example](examples.md#the-negative-complete-positivity-boundary-as-dimension-grows) at $`b=2`$ already gives about $`5.07976`$, exceeding the optimized weak-signal value $`5`$.
- What are the best global numerical coefficients for the input dimension and affine dimension?
- Which channel directions admit a one-letter formula for the entire regularized finite-budget curve? The uniform weak-signal calculation still contains a supremum over block lengths.
