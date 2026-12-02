"""Check the qutrit paired exchanges and the bounded-span tree recurrence."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import exp, isclose, sqrt


def add(left, right):
    return tuple(x + y for x, y in zip(left, right))


def subtract(left, right):
    return tuple(x - y for x, y in zip(left, right))


def close(actual, expected):
    assert isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12), (actual, expected)


def channel(bath, a, b, pairs, beta, energy):
    """Build the joint unitary as a column map, then trace out the Gibbs bath."""
    system_energies = ((0, 0), a, add(a, b))
    basis = list(product(range(3), range(len(bath))))
    columns = {state: {state: 1.0} for state in basis}
    used = set()
    for endpoint, source, partner, loss in pairs:
        one = (endpoint, source)
        two = (1, partner)
        assert one not in used and two not in used
        used.update((one, two))
        assert add(system_energies[endpoint], bath[source]) == add(a, bath[partner])
        stay, transfer = sqrt(1 - loss), sqrt(loss)
        columns[one] = {one: stay, two: transfer}
        columns[two] = {one: -transfer, two: stay}

    low = min(map(energy, bath))
    weights = [exp(-beta * (energy(level) - low)) for level in bath]
    weights = [weight / sum(weights) for weight in weights]
    populations = [[0.0] * 3 for _ in range(3)]
    for (initial, slot), outputs in columns.items():
        for (final, _), amplitude in outputs.items():
            populations[final][initial] += weights[slot] * amplitude**2
    coherence = 0.0
    for slot, weight in enumerate(weights):
        stays = [{j: v for (label, j), v in columns[(i, slot)].items() if label == i}
                 for i in (0, 2)]
        coherence += weight * sum(v * stays[1].get(j, 0.0) for j, v in stays[0].items())
    assert populations[0][2] == populations[2][0] == 0
    for initial in range(3):
        close(sum(row[initial] for row in populations), 1.0)
    return weights, populations, coherence


def paired_bath(centers, a, b, loss=1.0):
    first = [subtract(center, a) for center in centers]
    second = [add(center, b) for center in centers]
    assert set(first).isdisjoint(second)
    bath = sorted(set(centers + first + second))
    indices = {level: i for i, level in enumerate(bath)}
    pairs = [(label, indices[center], indices[partner], loss)
             for center, lower, upper in zip(centers, first, second)
             for label, partner in ((0, lower), (2, upper))]
    return bath, pairs, set(first + second)


def check_populations(populations, coherence, p, beta, a, b):
    close(populations[1][0], p)
    close(populations[1][2], p)
    close(populations[0][1], exp(beta * a) * p)
    close(populations[2][1], exp(-beta * b) * p)
    close(coherence, 1 - p)


def rational_cycles():
    for a, b in ((1, 2), (2, 1), (2, 3), (3, 2), (2, 5), (5, 2)):
        energy = lambda level: level[0]
        period = a + b
        centers = [(k, 0) for k in range(period)]
        for loss, beta in product((0.3, 1.0), (0.0, 0.2, 0.8)):
            bath, pairs, partners = paired_bath(centers, (a, 0), (b, 0), loss)
            assert len(bath) == len(partners) == 2 * period
            assert energy(bath[-1]) - energy(bath[0]) == 2 * period - 1
            _, populations, coherence = channel(bath, (a, 0), (b, 0), pairs, beta, energy)
            p = loss / (exp(beta * a) + exp(-beta * b))
            check_populations(populations, coherence, p, beta, a, b)

        lowest = min(0, b - a)
        bath = [(j, 0) for j in range(lowest, lowest + 2 * max(a, b))]
        indices = {level: i for i, level in enumerate(bath)}
        pairs = []
        for j, _ in bath:
            center, label = (j + a, 0) if j < b else (j - b, 2)
            pairs.append((label, indices[(center, 0)], indices[(j, 0)], 1.0))
        _, populations, coherence = channel(bath, (a, 0), (b, 0), pairs, 0.0, energy)
        close(populations[1][0], 0.5)
        close(populations[1][2], 0.5)
        close(populations[1][1], 0.0)
        assert coherence < 0.5
    print('Rational ratios: six exact coherence cap examples and six smaller population-only baths.')


def irrational_orbits():
    a, b = (1, 0), (0, 1)
    root_two = sqrt(2)
    period = 1 + root_two
    energy = lambda level: level[0] + level[1] * root_two
    centers = []
    for k in range(16):
        wraps = int(k / period)
        centers.append((k - wraps, -wraps))
        bath, pairs, partners = paired_bath(centers, a, b)
        assert len(bath) == 2 * (k + 1) + 1
        assert set(bath) - partners == {centers[-1]}
        assert max(map(energy, bath)) - min(map(energy, bath)) < 2 * period
        for beta in (0.0, 0.2, 0.8):
            weights, populations, coherence = channel(bath, a, b, pairs, beta, energy)
            unmatched = weights[bath.index(centers[-1])]
            p = (1 - unmatched) / (exp(beta) + exp(-beta * root_two))
            check_populations(populations, coherence, p, beta, 1, root_two)
            if beta == 0.0:
                close(p, (k + 1) / (2 * k + 3))
    print('Irrational ratio: one unmatched mode at 16 sizes and three temperatures.')


@lru_cache(None)
def trees(n):
    """Enumerate ordered binary tree shapes as an independent small-size oracle."""
    if n == 0:
        return (None,)
    return tuple((left, right) for k in range(n)
                 for left in trees(k) for right in trees(n - 1 - k))


def tree_levels(tree, root, a, b):
    if tree is None:
        return [root]
    return ([root] + tree_levels(tree[0], root - a, a, b)
            + tree_levels(tree[1], root + b, a, b))


def best_tree(cap, span, beta, a, b):
    """Compute the recurrence for exact integer gap and span inputs."""
    energies = {-i * a + j * b for i in range(cap + 1) for j in range(cap + 1 - i)}
    best = 1.0
    for low in sorted(e for e in energies if -span <= e <= 0):
        high = low + span

        @lru_cache(None)
        def weight(n, root):
            if root < low or root > high:
                return -float('inf')
            local = exp(-beta * root)
            if n == 0:
                return local
            return local + max(weight(k, root - a) + weight(n - 1 - k, root + b)
                               for k in range(n))

        best = max(best, *(weight(n, 0) for n in range(cap + 1)))
    return best


def check_tree_recurrence():
    for a, b in ((1, 2), (2, 3), (3, 2)):
        for n, span, beta in product(range(5), range(2 * (a + b) + 1), (0.0, 0.3)):
            expected = 1.0
            for k in range(n + 1):
                for tree in trees(k):
                    levels = tree_levels(tree, 0, a, b)
                    if max(levels) - min(levels) <= span:
                        expected = max(expected, sum(exp(-beta * level) for level in levels))
            close(best_tree(n, span, beta, a, b), expected)

    # One tree with duplicated bath energy at different
    # vertices checks that counting the spectrum as a set would be incorrect.
    def append_tree(tree, level, bath, pairs):
        index = len(bath)
        bath.append((level, 0))
        if tree is not None:
            left = append_tree(tree[0], level - 1, bath, pairs)
            right = append_tree(tree[1], level + 2, bath, pairs)
            pairs.extend(((0, index, left, 1.0), (2, index, right, 1.0)))
        return index

    bath, pairs = [], []
    append_tree(((None, (None, None)), (None, None)), 0, bath, pairs)
    multiplicities = defaultdict(int)
    for level in bath:
        multiplicities[level] += 1
    assert max(multiplicities.values()) == 2
    weights, populations, coherence = channel(bath, (1, 0), (2, 0), pairs, 0.2,
                                              lambda level: level[0])
    p = (1 - weights[0]) / (exp(0.2) + exp(-0.4))
    check_populations(populations, coherence, p, 0.2, 1, 2)
    print('Span-constrained tree recurrence agrees with exhaustive small trees, including a degenerate bath.')


if __name__ == '__main__':
    rational_cycles()
    irrational_orbits()
    check_tree_recurrence()
    print('All two-gap checks passed.')
