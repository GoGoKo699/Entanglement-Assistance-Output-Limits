# Sharp Dimension Bounds on the Power of Entanglement Assistance

How much faster can two parties send classical messages through the same noisy quantum channel if they share entanglement in advance?

**For a channel delivering a system of dimension $`b`$, the largest possible gain is asymptotic to $`2b^2`$.** The sender can be arbitrarily large. Even a channel that measures its input and prepares a fresh output can approach this limit.

Let $`C_E`$ and $`C`$ be the assisted and ordinary classical capacities. Let $`G_b`$ be the supremum of $`C_E/C`$ over finite-dimensional memoryless channels with $`C>0`$ and effective output dimension at most $`b`$. For every $`b\ge2`$,

```math
\boxed{2b^2-b-1\le G_b\le2b^2.}
```

The [upper bound](science/quadratic-output.md) holds at every signal strength, even with very small output eigenvalues. [Optimizing the spectrum](science/spectral-optimum.md#optimizing-over-the-spectrum) gives the displayed lower bound. A [second construction](science/spectral-optimum.md#reaching-the-leading-coefficient-two) reaches the leading coefficient two using $`1+\binom b2`$ input dimensions and a shared entanglement cost tending to zero per use. Its absolute communication rates also tend to zero.

## What limits the gain?

Write $`a`$ for input dimension and $`r`$ for the real affine dimension of the set of possible output states. The [main theorem](science/dimension-laws.md) bounds the assisted capacity by the single-use Holevo quantity $`\chi`$ times the smallest of three factors.

```math
\begin{aligned}
 C_E &\le \min\{12a-11,\ \kappa r,\ 2b^2\}\,\chi,\\
 \kappa &= (2\ln2-1)^{-1}+4/5\lt3.39,\qquad \chi\le C .
\end{aligned}
```

At fixed $`a,b\ge2`$, the largest gain has order $`\min\{a,b^2-1\}`$ for **every** input-to-output dimension ratio. At fixed feasible $`r\ge1`$ it has order $`\min\{a,r\}`$. Commuting outputs have at most $`b-1`$ independent directions, and their worst-case gain for unrestricted input lies between $`b-1`$ and $`b`$.

[Wolff et al., Physical Review Letters (2025)](https://arxiv.org/html/2408.17290v3#S4) asked whether a bound linear in input dimension is possible and whether an output-only bound exists. The [source comparison](references/RELATED_WORK.md) explains how the two answers here build on earlier work.

## Main paper

| Question | Proof |
|---|---|
| What do the capacities measure? | [Communication model and exact statements](science/model.md) |
| Why does the input bound grow only linearly? | [Pairing the Schmidt vectors](science/dimension-laws.md#a-linear-bound-from-schmidt-pairs) |
| How can the bound depend only on the active directions? | [Optimizing a correction to the Holevo center](science/dimension-laws.md#the-affine-bound-by-an-optimized-correction) |
| Where does the leading constant two come from? | [Entropy comparison](science/entropy-comparison.md) and [two-level output estimates](science/quadratic-output.md) |
| Which channels approach it? | [Exact weak-signal optimization by spectrum](science/spectral-optimum.md) |
| How do classical outputs and familiar channels compare? | [Commuting outputs](science/sharp_examples.md#commuting-outputs-give-a-linear-law) and [worked examples](science/examples.md) |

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
