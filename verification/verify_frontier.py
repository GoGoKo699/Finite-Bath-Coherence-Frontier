"""Reproduce finite-resource and asymptotic checks with the Python standard library."""

import cmath
import math
import random


def partition(q, levels):
    return math.fsum(q**n for n in range(levels))


def maximum_relaxation(q, levels):
    return partition(q, levels - 1) / partition(q, levels)


def decreasing_root(function, target, lower):
    upper = max(1.0, 2 * lower)
    while function(upper) > target:
        upper *= 2
    for _ in range(65):
        middle = (lower + upper) / 2
        if function(middle) > target:
            lower = middle
        else:
            upper = middle
    return (lower + upper) / 2


def hyperbolic_profile(rate, levels, endpoint):
    if rate == 0:
        return [1 + (endpoint - 1) * n / levels for n in range(levels + 1)]

    denominator = -math.expm1(-2 * rate * levels)

    def sinh_ratio(n):
        return math.exp(-rate * (levels - n)) * -math.expm1(-2 * rate * n) / denominator

    return [
        sinh_ratio(levels - n) + endpoint * sinh_ratio(n)
        for n in range(levels + 1)
    ]


def profile_for_mass(q, levels, mass):
    endpoint = q ** (levels / 2)
    if mass <= 0:
        return [1.0] + [0.0] * (levels - 1) + [endpoint]

    def interior_mass(rate):
        return math.fsum(
            x * x for x in hyperbolic_profile(rate, levels, endpoint)[1:-1]
        )

    rate = decreasing_root(interior_mass, mass, -math.log(q) / 2)
    return hyperbolic_profile(rate, levels, endpoint)


def ladder_profile(q, levels, p):
    p_max = maximum_relaxation(q, levels)
    if p <= 1e-14:
        assert p >= -1e-14
        return [q ** (n / 2) for n in range(levels + 1)]
    assert p <= p_max + 1e-14
    mass = q * partition(q, levels) * (p_max - p)
    return profile_for_mass(q, levels, mass)


def path_objective(profile):
    return math.fsum(a * b for a, b in zip(profile, profile[1:]))


def retained_coherence(q, levels, profile):
    return path_objective(profile) / (math.sqrt(q) * partition(q, levels))


def unconstrained_coherence(q, p):
    return math.sqrt((1 - p) * (1 - q * p))


def coordinate_optimum(q, levels, p):
    """Search a box-constrained sphere by exactly optimizing each coordinate pair."""
    caps = [q ** (n / 2) for n in range(levels + 1)]
    scale = math.sqrt(1 - p / maximum_relaxation(q, levels))
    profile = [1.0] + [x * scale for x in caps[1:-1]] + [caps[-1]]

    for _ in range(260):
        before = path_objective(profile)
        for i in range(1, levels):
            for j in range(i + 1, levels):
                adjacent = j == i + 1
                radius = math.hypot(profile[i], profile[j])
                if radius == 0:
                    continue
                left_weight = profile[i - 1] + (0 if adjacent else profile[i + 1])
                right_weight = profile[j + 1] + (0 if adjacent else profile[j - 1])
                lower = math.acos(min(1.0, caps[i] / radius))
                upper = math.asin(min(1.0, caps[j] / radius))
                for _ in range(42):
                    angle = (lower + upper) / 2
                    derivative = (
                        -left_weight * math.sin(angle)
                        + right_weight * math.cos(angle)
                        + adjacent * radius * math.cos(2 * angle)
                    )
                    if derivative > 0:
                        lower = angle
                    else:
                        upper = angle
                angle = (lower + upper) / 2
                profile[i] = radius * math.cos(angle)
                profile[j] = radius * math.sin(angle)
        if abs(path_objective(profile) - before) < 1e-14:
            break
    return retained_coherence(q, levels, profile)


def orthonormal_columns(rng, size):
    columns = []
    for _ in range(size):
        vector = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(size)]
        for column in columns:
            overlap = sum(x.conjugate() * y for x, y in zip(column, vector))
            vector = [y - overlap * x for x, y in zip(column, vector)]
        norm = math.sqrt(math.fsum(abs(z) ** 2 for z in vector))
        columns.append([element / norm for element in vector])
    for i, column in enumerate(columns):
        for j in range(i + 1):
            overlap = sum(x.conjugate() * y for x, y in zip(column, columns[j]))
            assert abs(overlap - (i == j)) < 1e-12
    return columns


def bath_channel(q, energies, gap, unitary):
    size = len(energies)
    weights = [q ** (energy / gap) for energy in energies]
    normalizer = math.fsum(weights)
    weights = [weight / normalizer for weight in weights]
    down = math.fsum(
        weights[col] * abs(unitary[row][col + size]) ** 2
        for col in range(size)
        for row in range(size)
    )
    up = math.fsum(
        weights[col] * abs(unitary[row + size][col]) ** 2
        for col in range(size)
        for row in range(size)
    )
    coherence = sum(
        weights[col] * unitary[row][col] * unitary[row + size][col + size].conjugate()
        for col in range(size)
        for row in range(size)
    )
    return down, up, coherence


def ladder_unitary(q, levels, profile, phase=0):
    size = 2 * levels
    unitary = [[0j] * size for _ in range(size)]
    unitary[0][0] = 1
    unitary[-1][-1] = 1
    for n in range(1, levels):
        left, right = n, levels + n - 1
        cosine = min(1.0, profile[n] / q ** (n / 2))
        sine = math.sqrt(max(0.0, 1 - cosine * cosine))
        unitary[left][left] = cosine
        unitary[right][right] = cosine
        unitary[left][right] = -sine
        unitary[right][left] = sine
    for row in unitary[:levels]:
        for col, element in enumerate(row):
            row[col] = element * cmath.exp(1j * phase)
    return unitary


def check_ladders():
    largest_optimizer_error = 0.0
    profiles_checked = 0
    for q in (0.1, 0.3, 0.65, 0.95, 1.0):
        assert ladder_profile(q, 1, 0) == [1.0, math.sqrt(q)]
        for levels in range(2, 11):
            p_max = maximum_relaxation(q, levels)
            for fraction in (0.0, 0.1, 0.4, 0.8, 0.99, 1.0):
                p = fraction * p_max
                profile = ladder_profile(q, levels, p)
                coherence = retained_coherence(q, levels, profile)
                assert all(
                    0 <= value <= q ** (n / 2) + 1e-12
                    for n, value in enumerate(profile)
                )
                assert math.isclose(profile[0], 1.0)
                assert math.isclose(profile[-1], q ** (levels / 2))
                assert math.isclose(
                    math.fsum(value * value for value in profile[1:-1]),
                    q * partition(q, levels) * (p_max - p),
                    abs_tol=1e-12,
                )
                assert coherence <= unconstrained_coherence(q, p) + 1e-12
                if p <= maximum_relaxation(q, levels - 1):
                    shorter_profile = ladder_profile(q, levels - 1, p)
                    shorter_coherence = retained_coherence(q, levels - 1, shorter_profile)
                    if p > 0:
                        assert coherence > shorter_coherence

                phase = 0.31
                unitary = ladder_unitary(q, levels, profile, phase)
                down, up, observed = bath_channel(q, list(range(levels)), 1, unitary)
                assert abs(down - p) < 1e-12
                assert abs(up - q * p) < 1e-12
                assert abs(observed - coherence * cmath.exp(1j * phase)) < 1e-12
                if fraction == 0:
                    assert abs(coherence - 1.0) < 1e-12
                elif fraction == 1:
                    assert coherence == 0
                else:
                    error = abs(coherence - coordinate_optimum(q, levels, p))
                    largest_optimizer_error = max(error, largest_optimizer_error)
                if levels == 2:
                    elementary = math.sqrt(max(0.0, 1 - (1 + q) * p))
                    assert abs(coherence - elementary) < 2e-8
                profiles_checked += 1

    assert largest_optimizer_error < 1e-8
    print(f"Ladder profiles and implementing channels: {profiles_checked}")
    print(
        "Largest discrepancy from independent coordinate optimization: "
        f"{largest_optimizer_error:.3g}"
    )


def check_caps():
    gap = 4
    cases = (
        (1, 40, 1),
        (8, 0, 1),
        (8, 3, 1),
        (8, 4, 2),
        (11, 11, 3),
        (11, 12, 4),
        (3, 12, 3),
    )
    for dimension, bandwidth, expected in cases:
        levels = min(dimension, 1 + bandwidth // gap)
        assert levels == expected
        energies = list(range(0, levels * gap, gap))
        assert len(energies) <= dimension
        assert energies[-1] - energies[0] <= bandwidth
        q = 0.73
        p = 0.64 * maximum_relaxation(q, levels)
        profile = ladder_profile(q, levels, p)
        down, up, coherence = bath_channel(q, energies, gap, ladder_unitary(q, levels, profile))
        assert abs(down - p) < 1e-12
        assert abs(up - q * p) < 1e-12
        assert abs(coherence - retained_coherence(q, levels, profile)) < 1e-12
    print(f"Dimension and bandwidth cap cases: {len(cases)}")


def check_baths():
    gap = 4
    rng = random.Random(20261202)
    bandwidth_limits = 0
    dimension_limits = 0
    smallest_margin = math.inf
    num_baths = 360
    for sample in range(num_baths):
        q = 1.0 if sample % 7 == 0 else rng.uniform(0.18, 0.99)
        size = rng.randint(4, 12)
        if sample % 3 == 0:
            pool = [0, 1, 4, 5, 8, 9]
        elif sample % 3 == 1:
            pool = [0, 1, 4, 5, 12, 16, 17, 24, 25, 32, 36, 40]
        else:
            pool = [*range(0, 17, 2), 21, 25]
        energies = sorted(rng.choices(pool, k=size))
        sectors = {}
        for system in (0, 1):
            for index, energy in enumerate(energies):
                sectors.setdefault(energy + system * gap, []).append(index + system * size)
        unitary = [[0j] * (2 * size) for _ in range(2 * size)]
        for indexes in sectors.values():
            columns = orthonormal_columns(rng, len(indexes))
            for column, col in zip(columns, indexes):
                for element, row in zip(column, indexes):
                    unitary[row][col] = element
        p, up, coherence = bath_channel(q, energies, gap, unitary)

        bandwidth_length = 1 + (energies[-1] - energies[0]) // gap
        bandwidth_limits += bandwidth_length < size
        dimension_limits += size < bandwidth_length
        levels = min(size, bandwidth_length)
        bound = retained_coherence(q, levels, ladder_profile(q, levels, p))
        assert abs(up - q * p) < 1e-12
        assert p <= maximum_relaxation(q, levels) + 1e-12
        assert bound - abs(coherence) >= -1e-12
        smallest_margin = min(smallest_margin, bound - abs(coherence))

    assert bandwidth_limits > 0 and dimension_limits > 0
    print(
        f"Seeded arbitrary baths: {num_baths}, including strictly dimension-limited "
        f"{dimension_limits} and strictly bandwidth-limited {bandwidth_limits}"
    )
    print(f"Smallest sampled coherence margin: {smallest_margin:.6f}")


def relative_deficit(q, levels, p, profile):
    """Evaluate the deficit without subtracting nearly equal coherences."""
    s = math.sqrt(q * (1 - p) / (1 - q * p))
    residual = math.fsum((b - s * a) ** 2 for a, b in zip(profile, profile[1:]))
    return residual / (2 * s * math.sqrt(q) * partition(q, levels))


def simpson(function, intervals=512):
    return math.fsum(
        (1 if n in (0, intervals) else (4 if n % 2 else 2)) * function(n / intervals)
        for n in range(intervals + 1)
    ) / (3 * intervals)


def crossover_coefficient(b, p):
    z = -math.expm1(-b) / b if b else 1.0
    endpoint = math.exp(-b / 2)
    alpha = b / (2 * (1 - p))

    def profile(h, u):
        if h == 0:
            return 1.0
        return (math.sinh(h * (1 - u)) + endpoint * math.sinh(h * u)) / math.sinh(h)

    h = decreasing_root(
        lambda trial: simpson(lambda u: profile(trial, u) ** 2),
        z * (1 - p),
        b / 2,
    )

    def squared_residual(u):
        numerator = h * (-math.cosh(h * (1 - u)) + endpoint * math.cosh(h * u))
        derivative = numerator / math.sinh(h)
        return (derivative + alpha * profile(h, u)) ** 2

    return simpson(squared_residual) / (2 * z)


def crossover_tail_coefficient(b, p):
    """Integrate the two exponential pieces without quadrature error."""
    z = -math.expm1(-b) / b
    endpoint = math.exp(-b / 2)
    alpha = b / (2 * (1 - p))

    def coefficients(h):
        decay = math.exp(-h)
        denominator = -math.expm1(-2 * h)
        return (1 - endpoint * decay) / denominator, (endpoint - decay) / denominator

    def norm_squared(h, left, right):
        weight = -math.expm1(-2 * h) / (2 * h)
        return weight * (left**2 + right**2) + 2 * left * right * math.exp(-h)

    h = decreasing_root(
        lambda trial: norm_squared(trial, *coefficients(trial)), z * (1 - p), b / 2
    )
    left, right = coefficients(h)
    return norm_squared(h, left * (alpha - h), right * (alpha + h)) / (2 * z)


def ratios_to_text(ratios):
    return ", ".join(f"{ratio:.6f}" for ratio in ratios)


def check_asymptotics():
    p = 0.35
    q = 0.6
    s = math.sqrt(q * (1 - p) / (1 - q * p))
    constant = (1 - q) * (1 - s * s) / (2 * s * math.sqrt(q))
    dimensions = (24, 48, 96)
    ratios = [
        relative_deficit(q, levels, p, ladder_profile(q, levels, p)) / (constant * q**levels)
        for levels in dimensions
    ]
    assert abs(ratios[-1] - 1) < 0.001
    print(f"Fixed-temperature deficit ratios at L={dimensions}: {ratios_to_text(ratios)}")

    dimensions = (32, 64, 128)
    for b in (0.0, 0.4, 2.0, 6.0):
        constant = crossover_coefficient(b, p)
        ratios = []
        for levels in dimensions:
            q = math.exp(-b / levels)
            profile = ladder_profile(q, levels, p)
            deficit = relative_deficit(q, levels, p, profile)
            if b == 0:
                assert abs(deficit - (1 - p - retained_coherence(q, levels, profile))) < 1e-12
            ratios.append(levels**2 * deficit / constant)
        assert abs(ratios[-1] - 1) < 0.05
        print(f"Joint-limit deficit ratios at b={b:g}, L={dimensions}: {ratios_to_text(ratios)}")

    assert abs(crossover_coefficient(6, p) - crossover_tail_coefficient(6, p)) < 1e-9
    scaled_temperatures = (12, 24, 48)
    ratios = [
        crossover_tail_coefficient(b, p) / (b * b * math.exp(-b) / (2 * (1 - p)))
        for b in scaled_temperatures
    ]
    assert abs(ratios[-1] - 1) < 0.001
    print(f"Continuum tail ratios at b={scaled_temperatures}: {ratios_to_text(ratios)}")

    q = 0.6
    t = 1.4
    dimensions = (12, 24, 48)
    constant = math.sqrt((1 - q) * (t - (1 - q) / q))
    ratios = []
    for levels in dimensions:
        z = partition(q, levels)
        mass = q**levels * (t * q * z - 1)
        profile = profile_for_mass(q, levels, mass)
        ratios.append(retained_coherence(q, levels, profile) / (constant * q ** (levels / 2)))
        threshold_t = 1 / (q * z)
        maximum = maximum_relaxation(q, levels)
        assert abs((1 - maximum) - threshold_t * q**levels) < 1e-15
    assert abs(ratios[-1] - 1) < 1e-8
    print(f"Near-swap coherence ratios at L={dimensions}: {ratios_to_text(ratios)}")


if __name__ == "__main__":
    check_ladders()
    check_caps()
    check_baths()
    check_asymptotics()
    print("All finite-bath checks passed.")
