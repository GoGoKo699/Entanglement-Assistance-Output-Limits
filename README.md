# Sharp Dimension Bounds on the Power of Entanglement Assistance

**Shared entanglement can multiply a channel’s classical capacity by nearly $`2b^2`$ when the output has dimension $`b`$. Approaching this limit forces both the assisted and ordinary rates to vanish.**

## How large can the gain be?

Write $`C_E`$ and $`C`$ for the classical capacities of the same [memoryless quantum channel](science/model.md) with and without preshared entanglement. Let $`G_b`$ be the supremum of $`C_E/C`$ over channels with $`C>0`$, effective output dimension at most $`b`$ and arbitrary finite input dimension. For every $`b\ge2`$,

```math
2b^2-b-1\le G_b\le 2b^2-2 .
```

The [upper bound](science/quadratic-output.md) holds at every signal strength. The [joint dimension laws](science/dimension-laws.md) also give the sharp order $`\min\{a,b^2-1\}`$ at any input dimension $`a\ge2`$. If the output image has prescribed real affine dimension $`r\ge1`$, the order is $`\min\{a,r\}`$ at every feasible triple.

[Wolff et al., Physical Review Letters (2025)](https://arxiv.org/html/2408.17290v3#S4) asked whether a bound linear in input dimension is possible and whether an output-only bound exists. The [source comparison](references/RELATED_WORK.md) explains how the two answers here build on earlier work.

## Which channels approach the limit?

Even channels that measure their input and prepare a fresh output suffice. [Optimizing the spectrum](science/spectral-optimum.md#optimizing-over-the-spectrum) of a nearly constant output gives the displayed lower bound. A [second construction](science/spectral-optimum.md#reaching-the-leading-coefficient-two) reaches the leading coefficient two with just $`1+\binom b2`$ input dimensions and a shared entanglement cost tending to zero per use.

## What happens to the communication rate?

The [rate theorem](science/quadratic-output.md#the-rate-cost-of-approaching-two) bounds the assisted capacity in nats per use by

```math
C_E\le 2\ln\!\left(1+(b^2-1)C\right).
```

Consequently **every** sequence with $`C_E/(b^2 C)\to2`$ satisfies $`b^2 C\to0`$ and $`C_E\to0`$. A very large ratio can occur even when very little information gets through. The [interpretation](science/interpretation.md) gives a numerical example and explains what remains open at fixed $`b`$.

[Read the main paper](science/README.md) · [Proof tools](science/entropy-comparison.md) · [Worked examples](science/examples.md)

## Companion study on entanglement costs

Two channels can have the same output-state image, the same ordinary capacity and the same unlimited assisted capacity, yet require different amounts of shared entanglement to reach a common target. Near a maximally mixed constant output, take the target to be one thousandth of the limiting gain $`b^2-1`$. In the [two families](science/equal-endpoints.md) the required budgets scale as $`\Theta(\log b)`$ and $`\Theta(b^2)`$ ebits per use, even with arbitrary block lengths.

The [one-letter analysis](science/finite-entanglement.md) introduces the budget. The [regularized analysis](science/regularized-assistance.md) proves a weak-signal formula uniform in block length and the entropy cost of exact saturation. The [interpretation](science/interpretation.md) distinguishes the results for fixed and varying output spectra and lists the open questions.

## Read and reproduce

The [scientific account](science/README.md) gives the full reading order. The [learning guide](learning/README.md) connects Mark M. Wilde's *Quantum Information Theory*, second edition (2017), to the [30 milestones](learning/MILESTONES.md). See also the [bibliography](references/references.bib) and [LLM reading guide](llms.txt).

Run the [finite scientific checks](verification/README.md) from the repository root.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
