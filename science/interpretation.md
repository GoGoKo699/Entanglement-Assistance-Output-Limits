# What the dimension scaling means

[Model](model.md) · [Sharp bounds](dimension-laws.md) · [Matching channels](spectral-optimum.md)

## Quantum and commuting outputs

A receiver with a $`b`$-dimensional output can observe changes in level populations and in coherences between levels. Each unordered pair of levels has two real coherence coordinates. If all outputs commute, one common basis diagonalizes every output, leaving only the $`b-1`$ independent population coordinates.

For unrestricted finite input dimension, write $`G_b`$ for the supremum of the ratio at effective output dimension at most $`b`$, excluding constant channels. Let $`W_b=2b^2-b-1`$. The [positive entropy test](gain-remainder.md) and the [spectral construction](spectral-optimum.md#optimizing-over-the-spectrum) give an absolute constant $`K_0`$ such that

```math
 W_b\le G_b\le W_b+\min\{9(b-1)/16,K_0\}.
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

## The price in absolute rate

Take a channel whose gain is at least $`1.99b^2`$. Its deficit from the leading coefficient satisfies $`\delta=2-C_E/(b^2 C)\le0.01`$. The [rate theorem](quadratic-output.md#the-rate-cost-of-approaching-two) then forces

```math
C\le\frac{1}{99b^2},
\qquad C_E\le\frac{1.99}{99}\lt0.02011
```

in nats per use. These estimates use only the gain and the dimension. As the deficit tends to zero, even the assisted rate tends to zero.

The [finite example at dimension 64](spectral-optimum.md#a-polynomial-ordinary-rate) illustrates a different point. Its certified gain exceeds 2233 while its ordinary rate is about $`3.8\times10^{-37}`$ nats per use. A large factor alone gives no lower bound on the number of bits delivered per use.

### Two kinds of near-optimal gain

If the target is $`C_E/(b^2 C)\to2`$, the only restriction on the positive ordinary rate sequence is $`C=o(b^{-2})`$. For example, choose $`C=1/(b^2\ln b)`$. The [prescribed-rate construction](attainable-rates.md) gives $`C_E\sim 2/\ln b`$ using $`2^{b^2-1}`$ input dimensions. Its proof allows arbitrary input entanglement across uses.

If instead the gain must reach $`W_b-D`$ for fixed $`D\gt0`$ and effective output dimension at most $`b`$, the [largest rates](gain-remainder.md#rates-within-a-fixed-additive-window) have scale $`\exp[-\Theta_D(b^2\ln^2 b)]`$. Nearly every coherence pair must contribute close to its upper bound. This forces the output spectrum to span many scales and the signal to be extremely small. The result concerns the explicit benchmark $`W_b`$. Its difference from the true optimum is only known to be bounded as $`b`$ grows.

## Open questions

- What is $`G_b`$ for each fixed $`b\ge3`$? The first interval is $`14\le G_3\le15.125`$. The [qubit optimum](qubit-optimum.md) shows that a finite signal can beat the weak-signal benchmark. Does it do so for a qutrit?
- Can every positive ordinary rate sequence $`o(b^{-2})`$ at leading coefficient two be achieved with polynomial input dimension or with measure-and-prepare channels?
- What are the best global numerical coefficients for the input dimension and affine dimension?
- Which channel directions admit a one-letter formula for the entire regularized finite-budget curve? The uniform weak-signal calculation still contains a supremum over block lengths.
