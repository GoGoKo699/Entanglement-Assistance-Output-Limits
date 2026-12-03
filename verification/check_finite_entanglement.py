"""Check the finite-budget BKM terms and representative coding examples."""

from itertools import product

import numpy as np

from check_joint_dimensions import bkm_weights, perturbations, symmetric_square_radius_upper
from check_sharp_output import clifford_generators, entropy, tensor_product, traceless_basis


def bkm_coefficient(weights, observables):
    matrix_elements = np.sum(np.abs(observables)**2, axis=0)
    return np.sum(np.outer(weights, weights) * bkm_weights(weights) * matrix_elements)


def check_entropy_bound_and_exact_cost():
    rng = np.random.default_rng(20261203)
    for count in (2, 3, 5, 8):
        generators = np.asarray(clifford_generators(count))
        cutoff = int(np.sqrt(count))
        entropy_factor = 4 * cutoff * (1 + 1 / np.log(2)) + count / np.log(cutoff + 1)
        for rank in (1, 2, 4, generators.shape[1]):
            if rank > generators.shape[1]:
                continue
            matrix = rng.normal(size=(generators.shape[1], rank)) + 1j * rng.normal(
                size=(generators.shape[1], rank)
            )
            basis, _ = np.linalg.qr(matrix)
            compressed = basis.conj().T @ generators @ basis
            for width in (0, 12, 28):
                weights = np.exp(-np.linspace(0, width, rank))
                weights /= weights.sum()
                coefficient = bkm_coefficient(weights, compressed)
                budget_nats = entropy(np.diag(weights))
                assert coefficient <= min(count, 1 + entropy_factor * budget_nats) + 1e-12

    # Preserving Schmidt eigenspaces allows a nonuniform mixture of full Clifford
    # blocks. Unequal weights coupled by a generator lose the full coefficient.
    paulis = np.asarray(clifford_generators(2) + [np.diag([1, -1])])
    doubled = np.array([np.kron(np.eye(2), observable) for observable in paulis])
    preserved = np.array([0.4, 0.4, 0.1, 0.1])
    coupled = np.array([0.45, 0.35, 0.15, 0.05])
    np.testing.assert_allclose(bkm_coefficient(preserved, doubled), 3, atol=1e-12)
    assert entropy(np.diag(preserved)) > np.log(2)
    assert bkm_coefficient(coupled, doubled) < 3
    np.testing.assert_allclose(bkm_coefficient(np.full(2, 0.5), paulis), 3, atol=1e-12)
    print("PASS: entropy-budget bounds and exact Clifford saturation with unequal block weights")


def check_rank_two_rate():
    dimension, count = 4, 15
    generators = np.asarray(clifford_generators(count))
    plus = np.array([1, 1]) / np.sqrt(2)
    zero = np.array([1, 0])
    embedding = np.array([
        tensor_product([input_state, plus] + [zero] * 6).ravel()
        for input_state in (zero, zero[::-1])
    ]).T
    compressed = embedding.T @ generators @ embedding
    np.testing.assert_allclose(compressed[:3], clifford_generators(2) + [np.diag([1, -1])])
    np.testing.assert_allclose(compressed[3:], 0, atol=1e-12)

    p = 0.01
    weights = np.array([p, 1 - p])
    budget = entropy(np.diag(weights)) / np.log(2)
    coefficient = 1 + 4 * p * (1 - p) * np.log((1 - p) / p) / (1 - 2 * p)
    np.testing.assert_allclose(bkm_coefficient(weights, compressed), coefficient, atol=1e-12)

    alpha = 0.004
    signal = alpha / (dimension * count)
    directions = traceless_basis(dimension, commuting=False)
    perturbation, _ = perturbations(weights, compressed, directions)
    baseline = np.repeat(weights / dimension, dimension)
    joint_state = np.diag(baseline) + signal * perturbation
    exact_rate = entropy(np.diag(baseline)) - entropy(joint_state)
    normalized_rate = exact_rate / (dimension * signal**2 / 2)
    assert coefficient / (1 + alpha) <= normalized_rate <= coefficient / (1 - alpha)
    rank_two_lower = coefficient * (1 - alpha) / (1 + alpha)
    time_sharing_upper = (1 + 2 * budget) * (1 + alpha) / (1 - alpha)
    assert rank_two_lower > time_sharing_upper
    print(
        f"PASS: rank-two coefficient {coefficient:.6f} at {budget:.6f} ebits; "
        f"finite lower {rank_two_lower:.6f} > endpoint interpolation upper {time_sharing_upper:.6f}"
    )


def check_gaussian_schedule():
    count = 8
    rng = np.random.default_rng(20261125)
    coordinates = rng.normal(size=(count, count**2 - 1)) / np.sqrt(count)
    observables = np.einsum("ij,jkl->ikl", coordinates, traceless_basis(count, False))
    radius_upper = symmetric_square_radius_upper(observables)
    coefficient = bkm_coefficient(np.full(count, 1 / count), observables)
    assert coefficient >= 3 * count / 8
    assert radius_upper < 12**2
    gain_lower = coefficient / radius_upper
    assert gain_lower > 1
    budget = 0.25
    scheduled_fraction = budget / np.log2(count)
    scheduled_gain = 1 + scheduled_fraction * (gain_lower - 1)
    assert scheduled_gain > 1
    print(f"PASS: Gaussian time-share lower certificate {scheduled_gain:.6f} at {budget} ebits")


def check_repeated_flag():
    paulis = clifford_generators(2) + [np.diag([1, -1])]
    basis = np.eye(2)
    for count, p in product((2, 3), (0.01, 0.2, 0.5)):
        code = np.array([tensor_product([ket] * count).ravel() for ket in basis]).T
        weights = np.array([p, 1 - p])
        for site in range(count):
            local = np.array([
                code.T @ tensor_product([np.eye(2)] * site + [operator] +
                                        [np.eye(2)] * (count - site - 1)) @ code
                for operator in paulis
            ])
            np.testing.assert_allclose(local[:2], 0, atol=1e-12)
            np.testing.assert_allclose(local[2], paulis[2], atol=1e-12)
            np.testing.assert_allclose(bkm_coefficient(weights, local), 1, atol=1e-12)

        # Exact finite-signal entropy of the two-letter ensemble. Its mean
        # singles vanish but higher-order correlations enter at nonzero signal.
        signal = 0.001
        channel = np.empty((2, 2, 2, 2), dtype=complex)
        for row, col in product(range(2), repeat=2):
            matrix = np.outer(basis[row], basis[col])
            channel[row, col] = np.trace(matrix) * np.eye(2) / 2 + signal * sum(
                np.trace(operator @ matrix) * operator / np.sqrt(2) for operator in paulis
            )
        joint = np.block([
            [np.sqrt(weights[row] * weights[col]) * tensor_product([channel[row, col]] * count)
             for col in range(2)]
            for row in range(2)
        ])
        mean_output = (tensor_product([channel[0, 0]] * count) +
                       tensor_product([channel[1, 1]] * count)) / 2
        rate = entropy(mean_output) + entropy(np.diag(weights)) - entropy(joint)
        np.testing.assert_allclose(rate / (count * signal**2), 1, rtol=1e-5)
    print("PASS: repeated classical flags have coefficient one per use in two- and three-use blocks")


if __name__ == "__main__":
    check_entropy_bound_and_exact_cost()
    check_rank_two_rate()
    check_gaussian_schedule()
    check_repeated_flag()
