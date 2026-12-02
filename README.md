# Finite-Bath Coherence Frontier

**How much qubit coherence can a finite thermal bath preserve at a prescribed relaxation probability?** A single equally spaced Gibbs ladder is optimal. The bound covers every bath Hamiltonian, including degenerate spectra and disconnected resonant sectors.

For qubit gap $`\Delta`$, bath dimension cap $`D`$ and bath spectral span cap $`W`$, use

```math
L=\min\{D,1+\lfloor W/\Delta\rfloor\}
```

bath levels. Choose one energy-conserving rotation in each of the $`L-1`$ adjacent resonant sectors. The [optimal profile](science/frontier.md#optimal-amplitudes) specifies their angles from the required de-excitation probability $`p`$ by a scalar root solve. The coherence gain is the weighted sum of products of neighboring survival amplitudes. [The converse](science/frontier.md#arbitrary-spectra-and-degeneracies) reduces arbitrary baths to resonant ladders and proves that shorter ladders cannot improve the frontier.

Let $`q=e^{-\beta\Delta}`$. At feasible $`p`$, define the coherence deficit as the difference between the unlimited-bath bound $`\sqrt{(1-p)(1-qp)}`$ and the optimal finite-bath gain.

| Regime | Optimal coherence deficit |
| --- | --- |
| Fixed $`0\lt q\lt 1`$ and fixed $`0\lt p\lt 1`$ | Positive coefficient times $`q^L`$ |
| Infinite temperature and fixed $`0\lt p\lt 1`$ | Positive coefficient times $`L^{-2}`$ |
| $`L\beta\Delta\to b`$ finite and fixed $`0\lt p\lt 1`$ | $`K_p(b)/L^2`$ to leading order |

The same finite profile resolves the [nearly complete relaxation limit](science/asymptotics.md#near-the-full-de-excitation-endpoint), where feasibility and retained coherence both depend on the Gibbs weight of the last level. For fixed relaxation and small coherence tolerance, the required dimension is logarithmic in inverse tolerance at fixed positive inverse temperature and proportional to inverse square root at infinite temperature.

## Two-gap qutrit

For system levels $`0,a,a+b`$, suppose both outer levels transfer population $`p`$ to the middle and direct outer transitions vanish. A [paired exchange construction](science/two-gap-frontier.md) can preserve the full allowed outer coherence $`1-p`$. At the population edge $`p_*=(e^{\beta a}+e^{-\beta b})^{-1}`$, exact attainment requires commensurate gaps. If $`a/b=m/n`$ in lowest terms and $`\delta=a/m=b/n`$, the necessary and sufficient caps are dimension $`2(m+n)`$ and span $`2(a+b)-\delta`$ or greater. At infinite temperature, populations alone reach this edge using $`2\max(m,n)`$ bath levels when the span accommodates their equally spaced spectrum.

For irrational ratios, the largest transfer compatible with full outer coherence approaches $`p_*`$ with a gap of order $`D^{-1}`$ at fixed span $`W\ge2(a+b)`$. A finite tree calculation gives the exact saturated-coherence boundary at arbitrary dimension, span and finite temperature, including degenerate bath spectra.

## Read the science

| Question | Source |
| --- | --- |
| What constitutes one thermal operation and what is charged? | [Channel model](science/model.md) |
| What angles attain the frontier, and why can no other finite bath do better? | [Construction and converse](science/frontier.md) |
| How do the temperature and near-complete-relaxation limits fit together? | [Exact loss and asymptotics](science/asymptotics.md) |
| Is the outer coherence bound attainable with two distinct gaps? | [Qutrit rank packing, trees and cycles](science/two-gap-frontier.md) |
| Which bounds and ideas are inherited? | [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) |

The bounds apply to the entire qubit channel, including inputs entangled with a reference. Both models use a single deterministic energy-conserving interaction with the Gibbs bath and charge its dimension and span. Sector-resolved control is supplied by the operation model.

## Learn and reproduce

Start with the [Watrous bridge](learning/WATROUS_BRIDGE.md) for the channel model and a worked two-level bath. The [30 milestones](learning/MILESTONES.md) lead from the operator prerequisites to the converse and crossover. The [reading guide](llms.txt) locates the proofs and assumptions.

Run the [verification suite](verification/README.md) from the repository root.

```bash
python3 verification/verify_frontier.py
python3 verification/verify_two_gap.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
