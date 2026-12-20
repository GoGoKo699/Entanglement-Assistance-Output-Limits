# Related work and source attribution

For a finite-dimensional memoryless quantum channel, write $`C`$ for the ordinary classical capacity, $`\chi`$ for its single-use Holevo quantity and $`C_E`$ for the classical capacity with unlimited preshared entanglement. No additional communication is available. The input dimension is $`a`$, the effective output dimension is $`b=\mathrm{rank}\,T(I)`$ and the real affine dimension of the output image is $`r`$. The receiver's share of the preshared state lies outside the output space counted by $`b`$.

[references.bib](references.bib) contains a record for each source. The comparison below identifies the results used in the proofs. It makes no claim of priority.

## Position of the result

[Wolff et al.](#wolff2025) ask whether the gain admits a bound linear in the input dimension and whether a bound depending only on the output dimension exists. The [dimension laws](../science/dimension-laws.md) and the [output estimate](../science/quadratic-output.md) give

```math
C_E(T)\le\min\left\{
12a-11,\ \left(\frac{1}{2\ln 2-1}+\frac45\right)r,\ 2(b^2-1)
\right\}\chi(T).
```

The coding theorems give $`\chi(T)\le C(T)`$.

| Result | Upper bound on $`C_E/\chi`$ | Scope |
|---|---|---|
| [Belzig (2023), Theorem 4.4.2](#belzig2023) | $`4\ln(2)b^5/\lambda_{\min}(\sigma_*)`$ | Near the associated replacer. The smallest eigenvalue of the divergence center enters the estimate. |
| [Wolff et al. (2025)](#wolff2025) | Asymptotic to $`8a^2/\ln a`$ | Uniform in the output dimension and spectrum. |
| [Input and affine bounds](../science/dimension-laws.md) | $`O(\min\{a,r\})`$ | Matching order at all admissible dimensions with $`r\ge1`$. |
| [Quadratic output bound](../science/quadratic-output.md) | $`2(b^2-1)`$ | Follows from a logarithmic rate comparison valid at every signal strength. |
| [Sharper output bound](../science/gain-remainder.md) | $`W_b+\min\{9(b-1)/16,K_0\}`$ | $`W_b=2b^2-b-1`$, with $`K_0`$ an absolute constant. |
| [Qubit optimum](../science/qubit-optimum.md) | $`5.0797593302\ldots`$ | Exact for $`b=2`$. The converse includes [interval certificates](../science/qubit-certificates.md). |

For $`a,b\ge2`$, the supremum of $`C_E/C`$ at fixed dimensions, allowing all output images, has order $`\min\{a,b^2-1\}`$ at every aspect ratio. With unrestricted finite input dimension and effective output dimension at most $`b`$, the [spectral examples](../science/spectral-optimum.md) give the lower bound $`G_b\ge2b^2-b-1`$ on the supremum. The right side is the exact supremum in the weak-signal problem over full-rank baselines. The global upper estimate fixes the linear term in $`G_b=2b^2-b+O(1)`$. The exact value remains open for each $`b\ge3`$. Ratios exclude replacers, for which all three information quantities vanish.

The [logarithmic bound](../science/quadratic-output.md#the-rate-cost-of-approaching-two) gives $`C_E\le2\ln(1+(b^2-1)\chi)`$ in nats per use. It forces $`b^2C\to0`$ and $`C_E\to0`$ whenever $`C_E/(b^2C)\to2`$. The [rate thresholds](../science/attainable-rates.md) prove sufficiency even for PPT channels and give the stricter condition $`b^3C\to0`$ for measure-and-prepare channels. The latter converse uses [Choi separability](#hsr2003) on a subset of output levels. All three classes can reach the leading gain at every allowed rate with at most $`b^2g_b`$ input dimensions for any $`g_b\to\infty`$.

The [additive loss theorem](../science/rate-loss.md) counts pairs of output levels at all logarithmic separations. It includes the [fixed window](../science/rate-loss.md#a-fixed-additive-window) at gain at least $`W_b-D`$ for fixed $`D\gt0`$. Among channels of positive capacity and output support dimension at most $`b`$ meeting that target, the supremum of each rate is $`\exp[-\Theta_D(b^2(\ln b)^2)]`$. Measure-and-prepare channels suffice for the lower estimate.

Section 4.5 of [Belzig's thesis](#belzig2023), printed page 132, discusses a proposed upper bound $`2(b+1)`$ in terms of the output dimension. With unrestricted sender dimension this cannot hold for $`b\ge3`$, since $`2b^2-b-1>2(b+1)`$. The construction uses a larger sender, so this observation makes no claim for square channels.

[Chitambar et al.](#chitambar2023) study a one-use guessing score called communication value. The capacity ratios here concern reliable transmission over arbitrarily many independent uses.

## Inherited tools and the uniform step

The [Bennett–Shor–Smolin–Thapliyal theorem](#bsst2002) expresses $`C_E`$ through reference–output mutual information. The coding theorems of [Schumacher–Westmoreland](#schumacher1997) and [Holevo](#holevo1998) imply $`\chi\le C`$. [Shor's additivity theorem](#shor2002) gives equality for measure-and-prepare channels. The [prescribed-rate construction](../science/attainable-rates.md) uses $`C(T)=\sup_{n\ge1}\chi(T^{\otimes n})/n`$. Applying the coding theorem to blocks gives achievability, and the Holevo bound with Fano’s inequality gives the converse.

**Entropy comparison.** [Gao–Rouzé](#gaorouze2022) compare relative entropy with the Bogoliubov–Kubo–Mori (BKM) quadratic form. [Frenkel](#frenkel2023), [Hirche–Tomamichel](#hirche2024) and [Beigi–Hirche–Tomamichel](#beigi2025) give integral representations and related bounds. [Flammia–O'Donnell](#flammia2024) describe the measured chi-squared divergence, whose weights are those of the symmetric logarithmic derivative (SLD). The [comparison proved here](../science/entropy-comparison.md) bounds the trace-corrected relative entropy by the arithmetic mean of the BKM and SLD forms at a common reference.

**Dimension estimates.** The [input argument](../science/dimension-laws.md) combines the phase-superposition estimates of [Wolff et al.](#wolff2025) with the [two-block coherence bound](#nasreddine2026). The normalized Schmidt pairs have total weight $`k-1`$ at Schmidt rank $`k`$. For the affine bound a semidefinite optimization controls the trace added to the [Holevo center](../science/output_bound.md) in terms of $`r`$. The [quadratic bound](../science/quadratic-output.md) estimates diagonal and off-diagonal coordinates separately at a common shifted center. The [linear term](../science/gain-remainder.md) follows by retaining a positive matrix in the spectral integral and grouping levels of comparable size.

**Examples.** The [spectral optimization](../science/spectral-optimum.md) treats each pair of output eigenvalues and realizes the pairwise maxima simultaneously using [spin unitaries](#farenick2021). The [Gaussian construction](../science/joint-dimensions.md) uses concentration and finite nets. [Aubrun–Szarek–Werner](#aubrun2011) develop related random-subspace geometry for minimum-output-entropy additivity.

## Limited entanglement

[Shor](#shor2004) gives the achievable rate for a single ensemble. [Devetak–Harrow–Winter](#dhw2008) establish the capacity region after regularization. [Zhu, Zhuang and Shor](#zhu2017) show that limited-assistance rates can be superadditive even when the ordinary capacity is additive. The [one-letter analysis](../science/finite-entanglement.md) and the [regularized analysis](../science/regularized-assistance.md) therefore address distinct optimizations. The latter controls the weak-signal limit uniformly in block length. It uses [Winter's continuity bound](#winter2016) to prove the entropy cost of exact saturation.

The [equal-endpoint construction](../science/equal-endpoints.md) uses two ideas with precedents in the literature. [Fukuda, Nechita and Wolf](#fukuda2015) place a second sector's output image inside a first one. [Zhu et al.](#zhu2019) study channels with a switch selecting among input sectors. Here two measure-and-prepare channels have identical output images and identical ordinary and unlimited assisted capacities for each sufficiently small nonzero signal. At $`r=b^2-1`$ the budgets for a limiting gain of at least $`r/1000`$ scale as $`\Theta(b^2)`$ and $`\Theta(\log b)`$ ebits per use. The signal tends to zero at fixed dimensions before $`b`$ grows.

## Established benchmark channels

[Holevo](#holevo2002) and [King](#king2003) give the depolarizing capacity formulas. At fixed dimension, the gain tends to $`b+1`$ as the signal vanishes. At the negative complete-positivity boundary, the gain grows as $`2b(1+o(1))`$. For $`b=2`$ the negative boundary attains the [qubit optimum](../science/qubit-optimum.md). Proving optimality over all qubit-output channels also requires bounding the loss under output dephasing. The proof applies the [Araki–Lieb–Thirring inequality](#araki1990) to a unitary dilation and then uses two constraints on the same coherence entries.

The worked trine example uses [Shor's additivity theorem](#shor2002) and [Holevo's measurement-channel formula](#holevo2012). A rank-one trine measurement has $`C_E=1`$ and $`C=\log_2 3-1`$.

## Primary sources

<a id="wolff2025"></a>

### Wolff et al. — Input-dimension bound

Lasse H. Wolff, Paula Belzig, Matthias Christandl, Bergfinnur Durhuus, and Marco Tomamichel, “Fundamental Limit on the Power of Entanglement Assistance in Quantum Communication,” *Physical Review Letters* **134**, 020802 (2025). [DOI: 10.1103/PhysRevLett.134.020802](https://doi.org/10.1103/PhysRevLett.134.020802). [arXiv:2408.17290](https://arxiv.org/abs/2408.17290).

In [version 3](https://arxiv.org/html/2408.17290v3), Section II states the bound, and Section III.2 and Appendix equations (21)–(22) give the inherited BKM estimates. Section III.3, equations (13)–(18), supplies the phase-superposition estimate and explains how the ratio bound also holds with $`\chi`$ in the denominator. Section IV poses both dimension questions.

<a id="belzig2023"></a>

### Belzig — Output dimension with a conditioning factor

Paula Belzig, *Quantum communication and fault-tolerance*, PhD thesis, University of Copenhagen (2023). [University manuscript](https://noter.math.ku.dk/phd23pb.pdf). [arXiv:2412.20736](https://arxiv.org/abs/2412.20736), posted in 2024.

Theorem 4.4.2 in Chapter 4, printed pages 129–130, assumes $`\Vert T-R_{\sigma_*}\Vert_{1\to1}\le1/(2d_B)`$ and retains $`\lambda_{\min}(\sigma_*)^{-1}`$. Section 4.5 discusses the remaining spectral dependence.

<a id="gaorouze2022"></a>

### Gao–Rouzé — BKM and relative-entropy comparisons

Li Gao and Cambyse Rouzé, “Complete Entropic Inequalities for Quantum Markov Chains,” *Archive for Rational Mechanics and Analysis* **245**, 183–238 (2022). [DOI: 10.1007/s00205-022-01785-1](https://doi.org/10.1007/s00205-022-01785-1).

Lemma 2.1 compares weighted quadratic forms under operator order. Lemma 2.2, equation (24), compares relative entropy with the BKM quadratic form on both sides by integrating the Hessian. Wolff et al. explicitly credit these estimates.

<a id="frenkel2023"></a>

### Frenkel — Relative entropy for positive matrices

Péter E. Frenkel, “Integral formula for quantum relative entropy implies data processing inequality,” *Quantum* **7**, 1102 (2023). [DOI](https://doi.org/10.22331/q-2023-09-07-1102). [arXiv:2208.12194](https://arxiv.org/abs/2208.12194).

Theorem 6 applies to positive semidefinite matrices of arbitrary trace. Subtracting $`\mathrm{Tr}(P-Q)`$ from the ordinary logarithmic expression gives the trace-corrected divergence used here. Theorem 7 gives integral formulas for entropy derivatives.

<a id="hirche2024"></a>

### Hirche–Tomamichel — Hockey-stick integrals and the BKM form

Christoph Hirche and Marco Tomamichel, “Quantum Rényi and $`f`$-Divergences from Integral Representations,” *Communications in Mathematical Physics* **405**, 208 (2024). [DOI](https://doi.org/10.1007/s00220-024-05087-3). [arXiv:2306.12343](https://arxiv.org/abs/2306.12343).

In [version 3](https://arxiv.org/pdf/2306.12343v3), Corollary 2.3, equation (2.22), expresses relative entropy through the two orientations of the hockey-stick divergence. Theorem 2.8 and equations (2.61)–(2.63) identify the order-two Hellinger divergence in this framework with the BKM quadratic form.

<a id="beigi2025"></a>

### Beigi–Hirche–Tomamichel — Comparisons between divergences

Salman Beigi, Christoph Hirche, and Marco Tomamichel, “Some properties and applications of the new quantum $`f`$-divergences” (2025). [arXiv:2501.03799](https://arxiv.org/abs/2501.03799).

Corollary 4.3, equation (4.33), gives the BKM upper bound. Monotonicity in Theorem 4.6 gives $`D(\rho\Vert\sigma)\le\ln(1+\chi^2_{\mathrm{BKM}}(\rho\Vert\sigma))`$ for states. The two terms in equation (1.17) reverse the arguments of the same divergence. The arithmetic mean used here combines two different quadratic forms with the same arguments.

<a id="flammia2024"></a>

### Flammia–O'Donnell — Measured chi-squared divergence

Steven T. Flammia and Ryan O'Donnell, “Quantum chi-squared tomography and mutual information testing,” *Quantum* **8**, 1381 (2024). [DOI](https://doi.org/10.22331/q-2024-06-20-1381). [arXiv:2305.18519](https://arxiv.org/abs/2305.18519).

Definition 2.26, equation (33), gives the Bures or measured chi-squared divergence with weights $`2/(q_i+q_j)`$ in the reference eigenbasis. This fixes the normalization of the SLD term. Page 3 discusses why this term alone cannot give a universal constant upper bound on Umegaki relative entropy.

<a id="araki1990"></a>

### Araki — Trace comparison for products of positive matrices

Huzihiro Araki, “On an inequality of Lieb and Thirring,” *Letters in Mathematical Physics* **19**(2), 167–170 (1990). [DOI](https://doi.org/10.1007/BF01045887).

The [qubit proof](../science/qubit-optimum.md) uses the case of positive matrices $`U,V`$ and integer powers $`n\ge1`$. The inequality $`\mathrm{Tr}[(U^{1/2}VU^{1/2})^n]\le\mathrm{Tr}(U^nV^n)`$ allows each term in the logarithm series to be bounded using the two individual spectra.

<a id="nasreddine2026"></a>

### Nasreddine — Two-block coherence

Hassan Nasreddine, “Midpoint BKM Estimates and Boundary Coherence” (2026). [arXiv:2605.11024v1](https://arxiv.org/abs/2605.11024v1). The [revised version](https://arxiv.org/abs/2605.11024v3) is titled “Sharp Entropy Cost of Coherent Leakage Across a Block Decomposition.”

For a two-block pinching $`\Delta`$ of a state $`\Omega`$ with positive definite diagonal blocks, [version 1, Theorem 3.5, equation (8)](https://arxiv.org/pdf/2605.11024v1#page=6) gives exactly $`D(\Omega\Vert\Delta)\ge K_\Delta(\Omega-\Delta)/2`$. The factor of two counts both off-diagonal blocks in the full quadratic form. Remark 3.3 leaves the singular limit open. Here positivity forces the off-diagonal terms to vanish on the kernels of the diagonal blocks, so we can restrict to the two supports before applying the estimate.

<a id="bsst2002"></a>

### Bennett–Shor–Smolin–Thapliyal — Entanglement-assisted capacity

Charles H. Bennett, Peter W. Shor, John A. Smolin, and Ashish V. Thapliyal, “Entanglement-assisted capacity of a quantum channel and the reverse Shannon theorem,” *IEEE Transactions on Information Theory* **48**(10), 2637–2655 (2002). [DOI: 10.1109/TIT.2002.802612](https://doi.org/10.1109/TIT.2002.802612). [arXiv:quant-ph/0106052](https://arxiv.org/abs/quant-ph/0106052).

Theorem 1, equation (7), in Section II of [version 2](https://arxiv.org/html/quant-ph/0106052v2) gives the general entanglement-assisted capacity formula.

<a id="holevo1998"></a>

### Holevo — Classical coding with general signal states

Alexander S. Holevo, “The capacity of the quantum channel with general signal states,” *IEEE Transactions on Information Theory* **44**(1), 269–273 (1998). [DOI: 10.1109/18.651037](https://doi.org/10.1109/18.651037). [arXiv:quant-ph/9611023](https://arxiv.org/abs/quant-ph/9611023).

The coding theorem for classical–quantum channels with possibly mixed signal states supplies the achievability used in $`\chi(T)\le C(T)`$.

<a id="schumacher1997"></a>

### Schumacher–Westmoreland — Classical coding through noisy quantum channels

Benjamin Schumacher and Michael D. Westmoreland, “Sending classical information via noisy quantum channels,” *Physical Review A* **56**, 131–138 (1997). [DOI: 10.1103/PhysRevA.56.131](https://doi.org/10.1103/PhysRevA.56.131).

Together with Holevo's independent theorem, this is the primary coding reference for the ordinary-capacity lower bound.

<a id="king2003"></a>

### King — Depolarizing-channel classical capacity

Christopher King, “The Capacity of the Quantum Depolarizing Channel,” *IEEE Transactions on Information Theory* **49**(1), 221–229 (2003). [DOI: 10.1109/TIT.2002.806153](https://doi.org/10.1109/TIT.2002.806153). [arXiv:quant-ph/0204172](https://arxiv.org/abs/quant-ph/0204172).

Equation (2) gives the full complete-positivity range. Equations (9)–(11) give the output entropy and Holevo formula. Theorems 1–2 establish additivity and equality with the regularized classical capacity.

<a id="holevo2002"></a>

### Holevo — Depolarizing-channel entanglement assistance

Alexander S. Holevo, “On Entanglement-Assisted Classical Capacity,” *Journal of Mathematical Physics* **43**(9), 4326–4333 (2002). [DOI: 10.1063/1.1495877](https://doi.org/10.1063/1.1495877). [arXiv:quant-ph/0106075](https://arxiv.org/abs/quant-ph/0106075).

Equations (23)–(26) and the subsequent discussion cover the two depolarizing limits. The exact endpoint formulas yield the more precise expansion $`2b+4/3-4/(9b)+O(b^{-2})`$. The paper's $`2(b+1)`$ describes the leading multiplicative growth.

<a id="hsr2003"></a>

### Horodecki, Shor and Ruskai — Entanglement-breaking channels

Michał Horodecki, Peter W. Shor and Mary Beth Ruskai, “Entanglement Breaking Channels,” *Reviews in Mathematical Physics* **15**, 629–641 (2003). [DOI: 10.1142/S0129055X03001709](https://doi.org/10.1142/S0129055X03001709). [arXiv:quant-ph/0302031](https://arxiv.org/abs/quant-ph/0302031).

Theorem 4 gives the equivalence with a separable Choi state and with a measure-and-prepare representation. For unequal dimensions, write the unnormalized Choi matrix in output-first order as $`\sum_i\sigma_i\otimes F_i^{\mathsf T}`$, normalizing the output factors to states. Trace preservation gives $`\sum_iF_i=I`$, so the positive $`F_i`$ are measurement effects and the $`\sigma_i`$ are the preparations. Conversely such a measurement gives this separable decomposition.

<a id="shor2002"></a>

### Shor — Entanglement-breaking channel additivity

Peter W. Shor, “Additivity of the Classical Capacity of Entanglement-Breaking Quantum Channels,” *Journal of Mathematical Physics* **43**(9), 4334–4340 (2002). [DOI: 10.1063/1.1498000](https://doi.org/10.1063/1.1498000). [arXiv:quant-ph/0201149](https://arxiv.org/abs/quant-ph/0201149).

This supplies $`C=\chi`$ for the trine measurement and the Clifford and Gaussian measure-and-prepare examples.

<a id="shor2004"></a>

### Shor — Classical communication with a limited entanglement budget

Peter W. Shor, “The Classical Capacity Achievable by a Quantum Channel Assisted by Limited Entanglement,” *Quantum Information and Computation* **4**(6–7), 537–545 (2004). [arXiv:quant-ph/0402129](https://arxiv.org/abs/quant-ph/0402129).

Theorem 1, equation (6), gives an achievable rate for an ensemble of shared purifications with average marginal entropy as the cost. Applying it to a block channel gives the corresponding achievable rate per block. Sections 4–5 discuss the converse under a restriction on inputs and the role of regularization.

<a id="dhw2008"></a>

### Devetak–Harrow–Winter — Regularized coding region

Igor Devetak, Aram W. Harrow, and Andreas Winter, “A Resource Framework for Quantum Shannon Theory,” *IEEE Transactions on Information Theory* **54**(10), 4587–4618 (2008). [DOI](https://doi.org/10.1109/TIT.2008.928980). [arXiv:quant-ph/0512015](https://arxiv.org/abs/quant-ph/0512015).

[Theorem 7.8, equations (96)–(98)](https://arxiv.org/pdf/quant-ph/0512015#page=55), gives the regularized entanglement-assisted classical communication region, including the converse. In block notation the total rate is bounded by $`I(XR;B^n)`$ at cost $`S(R\mid X)`$, where $`X`$ labels the ensemble and $`R`$ purifies each input.

<a id="winter2016"></a>

### Winter — Conditional entropy continuity

Andreas Winter, “Tight Uniform Continuity Bounds for Quantum Entropies: Conditional Entropy, Relative Entropy Distance and Energy Constraints,” *Communications in Mathematical Physics* **347**(1), 291–313 (2016). [DOI](https://doi.org/10.1007/s00220-016-2609-8). [arXiv:1507.07775](https://arxiv.org/abs/1507.07775).

Lemma 2 controls the change in $`S(A\mid B)`$ using the trace distance and the dimension of $`A`$. In the limited-budget argument $`A`$ is a single input sector.

<a id="zhu2017"></a>

### Zhu, Zhuang and Shor — Superadditivity with limited assistance

Elton Yechao Zhu, Quntao Zhuang, and Peter W. Shor, “Superadditivity of the Classical Capacity with Limited Entanglement Assistance,” *Physical Review Letters* **119**, 040503 (2017). [DOI](https://doi.org/10.1103/PhysRevLett.119.040503). [arXiv:1704.06955](https://arxiv.org/abs/1704.06955).

Page 2 states the regularization of the ensemble formula. Theorem 1 and the switch construction exhibit a channel with additive ordinary capacity and a superadditive limited-assistance rate.

<a id="zhu2019"></a>

### Zhu et al. — Switch channels

Elton Yechao Zhu, Quntao Zhuang, Min-Hsiu Hsieh, and Peter W. Shor, “Superadditivity in Trade-Off Capacities of Quantum Channels,” *IEEE Transactions on Information Theory* **65**(6), 3973–3989 (2019). [DOI](https://doi.org/10.1109/TIT.2018.2889082). [arXiv:1708.04314](https://arxiv.org/abs/1708.04314).

Section IV, Definition 7, gives the switch construction. Lemma 8 concerns a particular class of extended channels. The [equal-endpoint proof](../science/equal-endpoints.md) derives the sector refinement and both capacity equalities directly for its own channels.

<a id="fukuda2015"></a>

### Fukuda–Nechita–Wolf — Channels with nested output images

Motohisa Fukuda, Ion Nechita, and Michael M. Wolf, “Quantum Channels with Polytopic Images and Image Additivity,” *IEEE Transactions on Information Theory* **61**(4), 1851–1859 (2015). [DOI](https://doi.org/10.1109/TIT.2015.2401397). [arXiv:1408.2340](https://arxiv.org/abs/1408.2340).

Theorem 3.5 describes the block structure of channels with polytopic images. The proof of Theorem 4.1 adds a sector whose outputs lie in the original image to study minimum-output-entropy additivity. In the example here the common image is a ball, and a separate argument controls the unlimited assisted capacity.

<a id="holevo2012"></a>

### Holevo — Measurement-channel information capacity

Alexander S. Holevo, “Information Capacity of a Quantum Observable,” *Problems of Information Transmission* **48**(1), 1–10 (2012). [DOI: 10.1134/S0032946012010012](https://doi.org/10.1134/S0032946012010012). [arXiv:1103.2615](https://arxiv.org/abs/1103.2615).

Section 2 treats measurement-channel capacities. Section 3, equation (9), gives the entanglement-assisted capacity of rank-one measurements.

<a id="chitambar2023"></a>

### Chitambar et al. — Communication value

Eric Chitambar, Ian George, Brian Doolittle, and Marius Junge, “The Communication Value of a Quantum Channel,” *IEEE Transactions on Information Theory* **69**, 1660–1679 (2023). Section VI studies assistance for the one-use guessing score. [arXiv:2109.11144](https://arxiv.org/abs/2109.11144).

<a id="farenick2021"></a>

### Farenick et al. — Spin unitaries

Douglas Farenick, Farrah Huntinghawk, Adili Masanika, and Sarah Plosker, “Complete Order Equivalence of Spin Unitaries,” *Linear Algebra and its Applications* **610**, 1–28 (2021). The spin-unitary relations are background for the Clifford geometry. [arXiv:2006.06810](https://arxiv.org/abs/2006.06810).

<a id="aubrun2011"></a>

### Aubrun–Szarek–Werner — Random matrix subspaces

Guillaume Aubrun, Stanisław Szarek, and Elisabeth Werner, “Hastings's Additivity Counterexample via Dvoretzky's Theorem,” *Communications in Mathematical Physics* **305**, 85–97 (2011). [DOI: 10.1007/s00220-010-1172-y](https://doi.org/10.1007/s00220-010-1172-y). [arXiv:1003.4925](https://arxiv.org/abs/1003.4925).
