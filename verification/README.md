# Reproduce the finite-bath checks

Run from the repository root with Python 3.9 or newer. The script uses the standard library and a fixed seed.

```bash
python3 verification/verify_frontier.py
```

| Check | Coverage |
| --- | --- |
| [Ladder profile and frontier](../science/frontier.md) | Evaluates 270 profiles across five temperatures and lengths 2 to 10, includes both population endpoints, and checks the elementary two-level formula. An independent coordinate search maximizes the path objective over the constrained sphere and box. Its largest discrepancy from the analytic coherence was $`1.1\times10^{-15}`$. |
| Implementing channel and caps | Evaluates the channel directly from the joint ladder unitary, including its coherence phase and Gibbs balance. Seven additional cases exercise width thresholds, a one-level ladder, and both active resource caps. |
| [Arbitrary baths](../science/frontier.md) | Builds 360 seeded baths with varying multiplicities, resonance gaps and energy cosets. Draws complex unitaries separately in the exact joint-energy sectors, computes their channels by tracing out the Gibbs bath, and checks the simultaneous dimension and width bound. |
| [Asymptotic regimes](../science/asymptotics.md) | Compares finite calculations to the predicted leading constants for fixed temperature, the joint high-temperature limit including zero inverse temperature, and the approach to full relaxation at fixed positive inverse temperature. |

The fixed-temperature deficit is evaluated as a sum of squared residuals to avoid cancellation between nearly equal coherences. In the joint limit the script solves the continuum norm condition by bisection and integrates the squared residual by Simpson quadrature. It integrates the continuum tail separately in closed form to resolve the exponentially small coefficient. Each printed ratio compares a numerical result with its predicted leading term and should approach one in the stated limit.

The script ends with `All finite-bath checks passed.` These checks test finite examples and convergence. The linked proofs establish the global bounds and limits.
