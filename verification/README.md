# Verification

[Scientific account](../science/README.md) · [Output bound](../science/quadratic-output.md) · [Joint dimension law](../science/dimension-laws.md) · [Worked examples](../science/examples.md)

## Run the finite checks

The checked environment uses Python 3.12 with NumPy 2.3.5 and mpmath 1.3.0. Run these commands from the repository root.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

Run with assertions enabled. The runner stops on the first failure. It runs 15 numerical checks followed by the [qubit proof certificates](#qubit-proof-certificates). The first two programs compare regenerated values with [expected/](expected/).

| Check | Purpose | Scope |
|---|---|---|
| [Amplification audit](audit_amplification.py) | Reconstruct the BKM quadratic form and its successive coefficient, Hermitian-moment and image-coordinate bounds | 120 deterministic random finite maps, plus an exact support-compression regression |
| [Depolarizing limits](check_depolarizing_limits.py) | Verify capacity formulas against spectra, zero/identity endpoints, and two distinct limiting regimes | 100 decimal digits; 12 weak-signal rows, 6 negative-boundary rows and 3 endpoint dimensions |
| [Weak-signal output examples](check_sharp_output.py) | Check the Clifford relations, measure-and-prepare realization, spectral capacity bounds, and limiting coefficients | Full qubit and qutrit outputs and commuting qutrit outputs |
| [Joint dimension laws](check_joint_dimensions.py) | Check the input-sensitive BKM estimate, exact weak-signal coefficients, and dimension of the Clifford witnesses | Two uniform-output sizes, one seeded Gaussian qutrit-output example, and Clifford families with two through seven directions |
| [Finite entanglement budget](check_finite_entanglement.py) | Check the entropy estimate, exact-equality structure, finite-signal rank-two comparison, and fixed-block diagnostic | Uneven Schmidt spectra, a 15-direction Clifford channel, a Gaussian qutrit-output witness, and two- and three-use repeated flags |
| [Averaged metric](check_sharp_metric.py) | Test the entropy inequality, optimal mixing weight, Schmidt weights and support compression | 361 scalar comparisons, 180 matrix comparisons, 64 joint forms, integral and orientation tests |
| [Schmidt pairs](check_pairs.py) | Compare dephasing with the weighted pair sum and explicit binary ensembles | 33 channel and input cases, 135 normalized pairs |
| [Affine dimension](check_affine.py) | Check the measurement inequality and both metric corrections | 40 measurement examples and 50 noncommuting corrections |
| [Output constant](check_output_constant.py) | Check the Gram bound, Gibbs test, shifted coordinates and geometric spectra | 312 states, 12,792 two-level tests and six spectrum sizes |
| [Rate bound](check_rate.py) | Check the normalization, product-reference identity, large-signal bound and gain deficit | 36 noncommuting cases, 12 depolarizing optima, one rank-one replacer and 48 scalar tests at 120 digits |
| [Spectral optimum](check_spectra.py) | Reconstruct joint curvatures and evaluate a finite-rate example at high precision | Four Clifford examples and five shared-vector examples |
| [Arbitrary blocks](check_blocks.py) | Enumerate the random measurement records and check entropy estimates | 12 conditioning tests on two or three uses, plus 18 Clifford tests |
| [Positive entropy test](check_entropy_test.py) | Test the integral, directional derivative and block commutator | 54 noncommuting instances and 12 block identities |
| [Gain and fixed loss](check_gain.py) | Test separated pairs, pinching, rescaled divergence and the fixed-window loss | 143 derivative tests, 200 binary examples and six output dimensions |
| [Attainable rates](check_attainable.py) | Check binary equality, both Choi orientations, measurement effects, assisted scores and conditional bounds | Output dimensions 2 through 4, four channels and 24 three-use tests |

## Qubit proof certificates

The [qubit upper bound](../science/qubit-optimum.md) depends on the [interval argument](../science/qubit-certificates.md). Each rational inequality applies to a continuum of parameters. To verify this part alone, use Python 3.11 or newer with the standard library.

```bash
python3 -B -OO verification/qubit/replay.py
python3 -B -OO verification/qubit/local_log.py
python3 -B -OO verification/qubit/local/local_certificate.py
```

| Domain | Check | Expected result |
|---|---|---|
| Small centers | [Rectangle replay](qubit/replay.py) in the smaller center eigenvalue and scaled Holevo radius | 3,227 rectangles |
| Middle region | Same verifier in the smaller eigenvalue and unscaled radius | 2,500 rectangles |
| Neighborhood of equality | [Logarithmic bounds](qubit/local_log.py) and [rational series](qubit/local/local_certificate.py) | 130 intervals, each coefficient above $`1/2000`$ |

The [compressed JSON table](qubit/witness.json.gz) supplies rational proposals. Each row records the region, test, two bounds on each coordinate, the two population ratios and any trial parameters. The verifier recomputes all inequalities using fractions and directed integer bounds. Signed corner sums certify the tiling. Tests also reject a missing row, a duplicated row and a zero tangent parameter. The local checks agree on the smallest lower bound to nine decimals, $`0.000544157`$ on $`[0.330,0.331]`$.

### Rebuilding the witnesses

The [small-center](qubit/tiny/certify.py) and [middle](qubit/middle/check.py) routines use floating point only to propose parameters. They test the proposals with [outward decimal bounds](qubit/primitives.py). The [integer recheck](qubit/integer_recheck.py) repeats the searches with different transcendental enclosures. The [exporter](qubit/extract.py) also checks the resulting rows using the standalone verifier and compares them to the published table.

```bash
python3 -B -OO verification/qubit/extract.py
python3 -B -OO verification/qubit/integer_recheck.py
```

The trial parameters can vary with the platform. To inspect a different verified candidate, run the exporter with `--output candidate.json.gz`. It requires a new path and leaves the published file in place.

## Sharp dimension bounds

The [averaged metric](../science/entropy-comparison.md) tests include singular matrices, unequal traces and a directed qubit transition for which the Schmidt transpose changes the answer. The [dimension proofs](../science/dimension-laws.md) are checked against explicit binary ensembles and feasible measurements. Testing the latter checks the dual inequality without optimizing a semidefinite program.

For the [output bound](../science/quadratic-output.md), the code takes the radius equal to the relative entropy of each sampled state against a fixed reference. It then mixes the state with the reference and uses convexity to certify a small radius, testing the two-outcome diagonal estimate and the shifted logarithmic mean. The geometric examples group the level pairs by their distance and evaluate log ratios directly, so even the smallest levels need no floating-point representation as probabilities.

The [rate checks](check_rate.py) use a four-phase measurement channel with analytically known Holevo radius. The two opposite balanced input states achieve that radius. The code computes the joint state independently by summing the prepared states and by applying the channel to a matrix entry. It checks that unused reference and output dimensions drop out before the shift. Depolarizing channels test both branches of the theorem. The high-precision scalar inputs check the threshold and the consequences of a small deficit without assuming the corresponding ratios can all be realized.

The [spectral checks](../science/spectral-optimum.md) use direct joint matrices in small dimensions. For the larger shared-vector examples they diagonalize a representative block at 75-digit precision and use its multiplicity. At output dimension 64 the calculated mutual information divided by the ordinary capacity upper bound is about 2233.79. This is a lower bound on the gain of that channel.

## Prescribed rates

The [threshold checks](../science/attainable-rates.md) recover equality in the binary bound for the transpose-depolarizing channel. For complex rectangular matrices they reconstruct the Choi matrix from all fourth-root phase outcomes and check the upper off-diagonal block before and after transposing the output. The qutrit example includes a pair with equal joint eigenvalues. The [signed Clifford construction](../science/rate-loss.md) adds one unit of curvature per diagonal direction. Both constructions are tested on opposite signals and a nonuniform purified input. For each Choi orientation the checks bound both extreme eigenvalues relative to the replacer.

The [loss checks](check_gain.py) compare the pair formula with the unexpanded entropy curvature for a geometric spectrum. They include the diagonal terms and the relative error at the end of the tuning interval. At six dimensions the resulting lower estimate on gain exceeds $`W_b-1`$. The converse tests check the entropy cost of pinching and the divergence bound after rescaling the light block.

For each channel, six seeded entangled inputs test the flag and transmission residuals, complex Gram bound and final conditional divergence. A singular example verifies the square completion with right support. A second example violates the support condition and gives a score change of −1 and a residual score of 1.

## Block coding

For the [regularized formula](../science/regularized-assistance.md), the script enumerates every subset and every revealed outcome in a qubit example, checks the divergence chain rule, and accounts for the conditional entropy budget and the score of each padded block. The [cost comparison](../science/equal-endpoints.md) tests include canonical-purification correlations, pair biases and a maximally entangled projection. The uniform limit for unbounded block lengths requires the analytic argument.

## Complete-amplification audit

The seed is 20261106. The sampled input/output dimension pairs are (2,2), (8,2), (32,2), (3,3), (16,3), and (8,4), with 20 cases each. Positive reference and output spectra are sampled between exp(-25) and 1 before normalization, with a maximally mixed case in each dimension pair. The real image dimension varies.

The map is constructed from a BKM-orthonormal traceless Hermitian output basis and arbitrary Hermitian input coefficient operators. It is Hermiticity preserving and trace annihilating; complete positivity is not imposed. The amplification lemma applies to this larger class, while the communication theorem separately uses positivity, trace preservation and the geometry of a channel's state image.

For each case the script evaluates the joint quadratic form directly and checks the chain through the separated Schmidt weights, the Hermitian second moments, and the operator-norm bound. A finite set of coefficient-operator eigenvectors supplies a radius certificate: its value is no larger than the full pure-state supremum, and no smaller than the largest individual squared coefficient-operator norm.

The committed run passes all 120 cases. Its largest ratio of the direct joint form to the final finite radius certificate is approximately 0.256259308. This number is a property of the sampled cases, not an estimated sharp universal constant.

A separate two-dimensional regression uses a rank-one Schmidt support and a Pauli X coefficient operator. Twice the compressed second moment is zero while twice the full second moment is two. It checks the distinction required in the [support-compression step](../science/entropy-comparison.md#output-coordinates): equality with the uncompressed operator would be incorrect.

The inequality checks use a relative tolerance of 1e-7 and an absolute tolerance of 1e-8. Comparisons with the committed floating-point report use relative tolerance 1e-6 and absolute tolerance 1e-8. Dimension labels, seed, booleans and dependency version must agree exactly.

## Depolarizing endpoint and limit checks

The capacities are evaluated from the formulas derived in [Worked channel comparisons](../science/examples.md), then checked against their output and normalized Choi spectra. The script separates:

- fixed output dimension with the depolarizing parameter approaching zero;
- increasing output dimension at the negative complete-positivity boundary;
- the exact replacement and identity endpoints.

The negative-boundary ordinary capacity involves cancellation between logarithms. High precision keeps that cancellation under control and resolves the constant term in the capacity-ratio expansion. The reported calculations do not optimize either capacity numerically; the exact capacity identifications use the cited coding and additivity theorems.

## Weak-signal output examples

The script constructs the Clifford observables and the output bases in [the sharpness proof](../science/sharp_examples.md). It checks the measure-and-prepare Choi matrix and the entropy bounds at nonzero signal strength. It also checks the joint quadratic form for nonuniform and rank-deficient Schmidt distributions. The displayed coefficients converge to the values in the proof. The proof identifies the capacity ratio by optimizing over all inputs.

## Joint dimension laws

For a uniform replacer the script reconstructs the BKM form in both joint matrix and input-coordinate form. It tests rank-deficient and uneven Schmidt distributions and obtains the exact limiting ratios 3 for input/output dimensions 2 and 2, and 4 for dimensions 3 and 4.

For a nonuniform qutrit replacer and nine-dimensional input, a seeded Gaussian example checks both amplification bounds in a shared BKM metric. The largest eigenvalue on the symmetric tensor square upper-bounds the pure-state output radius squared. This gives a finite upper bound on the ordinary capacity using the explicit measure-and-prepare realization. The mutual information from a maximally entangled input then gives a lower bound on the capacity ratio exceeding 1 at the chosen nonzero signal strength. A separate uneven rank-three input checks the two-sided comparison between mutual information and the local quadratic form.

The Clifford check implements the even and odd minimal-size constructions, including the last generator for odd counts. It verifies the anticommutation identities and that each simultaneous sign sector of the commuting involutions is one-dimensional in these witnesses.

## Finite entanglement checks

The script tests the [entropy-budget bound](../science/finite-entanglement.md) on random compressions of explicit Clifford generators and spectra ranging from flat to highly skewed. A direct sum of two minimal Clifford blocks tests equality with different eigenvalues on different blocks. Placing different weights within a block loses equality. The Gaussian qutrit-output example checks the pure-state radius certificate and a time-share at a mean budget of 0.25 ebits per use.

On the 15-direction Clifford channel, direct diagonalization of the reference–output state checks the rank-two curvature and its error bounds at finite signal. The resulting lower bound 1.176233 exceeds the conservative endpoint interpolation upper bound 1.170916. Repeating a classical flag on two or three inputs gives coefficient one per use for each tested Schmidt spectrum, even though each site retains the same classical label.

## Regenerate a report deliberately

```bash
python3 verification/audit_amplification.py \
  --output verification/expected/amplification_audit_results.json
python3 verification/check_depolarizing_limits.py \
  --output verification/expected/depolarizing_limit_checks.json
```

Regeneration is appropriate after a reviewed change to the calculation, not a substitute for resolving a failed comparison.

## Analytical scope

The [dimension proofs](../science/dimension-laws.md), [output estimate](../science/quadratic-output.md) and [capacity theorems](../references/RELATED_WORK.md) establish the bounds for every channel in the model. The finite calculations test algebraic contractions, numerical conventions and representative limiting formulas. The [qubit proof certificates](#qubit-proof-certificates) verify inequalities on entire parameter intervals. The general dimension and rate theorems use analytic arguments.
