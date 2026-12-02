# Related work

## The unrestricted qubit boundary

Ćwikliński, Studziński, Horodecki and Oppenheim derived coherence bounds from positivity of the damping matrix and analyzed their attainability for qubits. Hu and Ding gave an explicit construction using one infinite oscillator. The complete-positivity envelope and the geometric survival profile for the infinite ladder are inherited. [Ćwikliński et al., 2015](https://doi.org/10.1103/PhysRevLett.115.210403) · [Hu and Ding, 2019](https://doi.org/10.1103/PhysRevA.99.012104)

Vom Ende characterized the closure of qubit thermal operations and identified the excluded parts of its boundary. Theorem 10 and the discussion following it also give an existential finite-size gap at each nontrivial relaxation probability. Lemma 12 and Appendix D give the bath-block channel formulas and a truncated oscillator construction. The [finite frontier](../science/frontier.md) starts from those block formulas. Its additional steps are simultaneous singular-value alignment, a scalar-chain comparison, and exact optimization of the survival profile between fixed endpoints at a prescribed population transition. These give the full upper frontier at specified bath caps. [Vom Ende, 2022](https://arxiv.org/abs/2207.11189)

## Finite baths and fixed transitions

Scharlau and Müller analyze finite Gibbs baths for diagonal cooling, including the limiting role of unmatched bath states and finite harmonic ladders. The population edge of the present problem is governed by the Gibbs weight of the last occupied shell. Coherence in the interior depends on pairs of adjacent sector survival amplitudes. [Scharlau and Müller, 2018](https://doi.org/10.22331/q-2018-02-22-54)

Ćwikliński and Studziński use finite geometric ladders with exactly prescribed population transitions as ingredients for joint coherence-retention problems. Appendix E.3 gives an error bound for that exact-population construction. It is a baseline for the [optimized finite profile](../science/frontier.md#optimal-amplitudes) and the [sharp size laws](../science/asymptotics.md). The finite profile here solves a qubit channel optimization over arbitrary bath spectra with specified caps. [Ćwikliński and Studziński, 2026, Appendix E.3](https://borowiecki.dev/pdf/2608.11872)

[Thermal-Syndrome-Decoding](https://github.com/GoGoKo699/Thermal-Syndrome-Decoding/blob/ce8c6507373d6454d1825ec824a430829e3e6a7a/science/thermal-decoder.md) uses the same decomposition into multiplicity layers to count unmatched Gibbs modes. Its four-level recovery pairs one active diagonal block with a spectator and optimizes entanglement fidelity. The present problem pairs two adjacent active survival blocks at fixed qubit relaxation. Their product determines why a nonuniform profile and a whole-chain optimization are needed.

## Two distinct gaps and a shared middle level

The mode decomposition and scalar completely positive coherence bound follow from time-translation covariance and a positive Choi matrix. The qutrit proof uses the equality condition in the Gibbs-weighted pairing of survival blocks, then optimizes the shared supply of middle-level transitions. [Lostaglio et al., 2015](https://doi.org/10.1103/PhysRevX.5.021001)

Ćwikliński and Studziński use the same collinearity principle to study when several coherence-transfer bounds can be attained by one operation. In their Appendix E, two coordinated exchanges on disjoint system labels share a Gibbs ladder. Their four-level zero-pattern constraint concerns simultaneous saturation of two coherence bounds. Here both exchanges use the middle system level and the objective is one outer coherence at prescribed populations. Orthogonality in that shared level gives the rank constraints, finite bath construction and exact dimension and span costs. [Ćwikliński and Studziński, 2026, Appendix E](https://borowiecki.dev/pdf/2608.11872)

Vom Ende studies resonant bath spectra and the discontinuity of thermal operations when Bohr frequencies coincide. Here the gaps are distinct throughout. The ratio affects whether the two resonant shifts form a finite cycle. The cycle criterion controls exact attainment of a specified point under finite bath caps. [Vom Ende, 2022, §III.B](https://arxiv.org/abs/2207.11189)

## Educational source

John Watrous develops the channel, dilation and operator-norm preliminaries in *The Theory of Quantum Information*. The [educational bridge](../learning/WATROUS_BRIDGE.md) connects the relevant sections to the finite-bath calculation. [Watrous, 2018](https://cs.uwaterloo.ca/~watrous/TQI/)
