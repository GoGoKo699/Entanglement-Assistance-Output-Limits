# Sharp Dimension Bounds on the Power of Entanglement Assistance

How much more classical information can a noisy channel carry when sender and receiver share entanglement? **For a qubit output the exact factor is $`5.079759330211\ldots`$.** For a $`b`$-dimensional output the largest factor grows as $`2b^2-b+O(1)`$, even with an arbitrarily large finite sender.

## The gain at fixed output dimension

Write $`C_E`$ and $`C`$ for the assisted and ordinary classical capacities of the same [memoryless channel](science/model.md). Let $`G_b`$ be the supremum of $`C_E/C`$ over channels with $`C\gt0`$, effective output dimension at most $`b`$ and arbitrary finite input dimension. For every $`b\ge2`$,

```math
\begin{aligned}
W_b&=2b^2-b-1,\\
W_b&\le G_b\le W_b+\min\{9(b-1)/16,K_0\}.
\end{aligned}
```

The [dimension proof](science/gain-remainder.md) gives an absolute constant $`K_0`$ and an explicit bound for small dimensions. The [weak-signal optimum](science/spectral-optimum.md#optimizing-over-the-spectrum) is exactly $`W_b`$. Measure-and-prepare channels already reach this supremum in the limit.

For $`b=2`$, a finite signal beats the weak-signal value of five. Measure the input qubit along a uniformly random Pauli axis and prepare the opposite eigenstate. The [qubit theorem](science/qubit-optimum.md) and its [interval certificates](science/qubit-certificates.md) show that no channel with a qubit output can do better.

```math
G_2=\frac{\ln(4/3)}{(5/3)\ln 2-\ln 3}.
```

For $`b=3`$ the bounds give $`14\le G_3\le15.125`$. The [exact optimum remains open](science/interpretation.md#open-questions) for every $`b\ge3`$.

## How much information gets through?

Prescribe the ordinary capacity $`C=r_b\gt0`$ in nats per use. At effective output dimension exactly $`b`$, when can the gain still satisfy $`C_E/(b^2 C)\to2`$? The [rate thresholds](science/attainable-rates.md) give an exact answer.

| Channel class | Necessary and sufficient condition | Exponent $`q`$ |
|---|---|---|
| All channels | $`b^2r_b\to0`$ | 2 |
| Channels whose Choi matrix has positive partial transpose (PPT) | $`b^2r_b\to0`$ | 2 |
| Measure-and-prepare channels (entanglement breaking) | $`b^3r_b\to0`$ | 3 |

For example, at $`C=1/(b^2\ln b)`$ a PPT channel can deliver $`C_E\sim2/\ln b`$. At that same ordinary rate every measure-and-prepare channel has gain $`o(b^2)`$. Both classes allow unlimited preshared entanglement.

**How close to the optimum?** Let $`J_{b,\mathcal A}(r_b)`$ be the supremum of the gain in the chosen class $`\mathcal A`$ at exactly $`b`$ and $`r_b`$, allowing any finite sender. For $`L=\ln(1/(b^q r_b))\to\infty`$, the [additive loss](science/rate-loss.md) satisfies

```math
 1+G_b-J_{b,\mathcal A}(r_b)=\Theta\!\left(1+\frac{b^2(\ln L)^2}{L}\right).
```

The added one leaves losses below unit scale unresolved. For fixed $`D\gt0`$, requiring gain at least $`W_b-D`$ among channels defining $`G_b`$ puts the [supremum of each rate](science/rate-loss.md#a-fixed-additive-window) at $`\exp[-\Theta_D(b^2\ln^2 b)]`$.

## What if the sender is small?

At input dimension $`a\ge2`$ and output dimension $`b\ge2`$, the [sharp order](science/dimension-laws.md) is $`\min\{a,b^2-1\}`$. Prescribing a feasible real affine image dimension $`r\ge1`$ gives order $`\min\{a,r\}`$.

For every allowed rate sequence in the table, input dimension $`a\le b^2g_b`$ suffices to reach the leading coefficient for any $`g_b\to\infty`$, however slowly. Whether a constant factor suffices [remains open](science/interpretation.md#open-questions). For particular very small rates, a [shared-vector construction](science/spectral-optimum.md#reaching-the-leading-coefficient-two) reaches the leading coefficient with $`1+\binom b2`$ input dimensions and vanishing entanglement cost per use.

[Wolff et al., Physical Review Letters (2025)](https://arxiv.org/html/2408.17290v3#S4) asked whether a bound linear in input dimension is possible and whether an output-only bound exists. The [source comparison](references/RELATED_WORK.md) explains how both answers build on earlier work.

## Companion study on entanglement costs

Two channels can have the same output-state image, the same ordinary capacity and the same unlimited assisted capacity, yet require different amounts of shared entanglement to reach a common target. Near a maximally mixed constant output, take the target to be one thousandth of the limiting gain $`b^2-1`$. In the [two families](science/equal-endpoints.md) the required budgets scale as $`\Theta(\log b)`$ and $`\Theta(b^2)`$ ebits per use, even with arbitrary block lengths.

The [one-letter analysis](science/finite-entanglement.md) introduces the budget. The [regularized analysis](science/regularized-assistance.md) proves a weak-signal formula uniform in block length and the entropy cost of exact saturation. The [interpretation](science/interpretation.md) distinguishes the results for fixed and varying output spectra and lists the open questions.

## Read and reproduce

The [scientific account](science/README.md) gives the full reading order. The [learning guide](learning/README.md) connects Mark M. Wilde's *Quantum Information Theory*, second edition (2017), to the [34 milestones](learning/MILESTONES.md). See also the [bibliography](references/references.bib) and [LLM reading guide](llms.txt).

Run the [scientific checks](verification/README.md) from the repository root. The suite includes the rational verification required by the computer-assisted qubit proof.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
