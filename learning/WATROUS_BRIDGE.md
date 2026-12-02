# From quantum channels to the finite-bath frontier

The learning anchor is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). The author's site provides the standard-layout manuscript and errata. Start with Chapter 2, then use the parts of Chapter 1 listed below as needed.

| Read | Apply it here |
| --- | --- |
| §2.1.2, Quantum states of registers, and §2.1.3, Reductions and purifications of quantum states | Treat the system and bath as finite registers. Represent the bath by a Gibbs density operator and compute the system output by tracing out the bath. Attach a reference register to see why the result describes a channel on arbitrary inputs. |
| §2.2.1, Definitions and basic notions concerning channels, and §2.2.2, Representations and characterizations of channels | Move between the bath realization, Kraus operators and the Choi matrix. Isolate the Choi block that couples the two retained populations to coherence. |
| §1.1.3, Operator decompositions and norms | Use singular values to compare the survival blocks from adjacent energy sectors. |
| §1.2.1, Analysis and convexity | Use concavity and supporting lines to compare scalar bath ladders of different lengths. |

## Read the output as a channel

The system register $`S`$ is a qubit with Hamiltonian $`H_S=\mathrm{diag}(0,\Delta)`$. The bath register $`B`$ begins in $`\tau_B=e^{-\beta H_B}/\mathrm{Tr}(e^{-\beta H_B})`$. In Watrous's notation the system channel $`\Phi\in\mathrm{C}(S,S)`$ acts by joint unitary evolution and reduction.

```math
\Phi(X)=\mathrm{Tr}_B[U(X\otimes\tau_B)U^\dagger].
```

Exact conservation of the total energy makes the channel preserve the diagonal and off-diagonal mode structure of the input. Write $`p`$ for the probability of $`1\to0`$, $`qp`$ for the probability of $`0\to1`$, and $`c`$ for the factor on $`|0\rangle\langle1|`$, where $`q=e^{-\beta\Delta}`$. The relation between the two transition probabilities follows from preservation of the Gibbs state. For an input correlated with a reference $`R`$, the same parameters specify $`\Phi\otimes\mathrm{id}_R`$.

In the Choi representation, positivity of the block with diagonal $`(1-qp,1-p)`$ and off-diagonal entries $`c,\bar c`$ gives

```math
|c|\le\sqrt{(1-p)(1-qp)}.
```

The Choi bound gives the completely positive boundary for this population and coherence structure. To find the maximum finite-bath coherence, the project also imposes energy conservation and the Gibbs weights of a finite dilation. The [model](../science/model.md) specifies this access.

## Work through a two-level bath

Take bath energies $`0,\Delta`$. The only two-dimensional total-energy sector pairs $`|1,0\rangle`$ with $`|0,1\rangle`$. A real rotation in that sector has survival amplitude $`a\in[0,1]`$, with transition amplitude of magnitude $`\sqrt{1-a^2}`$. The other two total-energy sectors are one-dimensional. Choosing identity on them aligns the phases of the two contributions to the output coherence.

```math
p=\frac{1-a^2}{1+q},\qquad
c=a.
```

The bath can thus realize $`|c|=\sqrt{1-(1+q)p}`$ for $`0\le p\le 1/(1+q)`$. The squared Choi bound is larger than the squared two-level frontier by $`qp^2`$. The difference comes from the endpoint sectors, which have no partners for an energy exchange. In a longer resonant ladder, the same mechanism appears as forced endpoint amplitudes and products between neighbors.

## Follow the argument beyond the textbook

The [frontier](../science/frontier.md) gives the project-specific steps. The energy-sector decomposition pairs survival singular values, and adjacent sectors contribute through their sorted products. A longest-ladder comparison then bounds every bath that fits the same dimension and bandwidth caps. The construction saturates that comparison with independent real rotations on one nondegenerate ladder.

The [asymptotics](../science/asymptotics.md) derive the large-bath consequences from this profile. An endpoint mismatch produces a finite-temperature coherence deficit that is exponentially small in ladder length at fixed $`q\lt 1`$. At $`q=1`$, an entire chain of small adjacent differences produces an inverse-square deficit. Fixed interior relaxation, simultaneous temperature scaling and the approach to maximal relaxation require their own parameter limits.

## Apply the channel representation to two gaps

Use the same [Watrous channel representation](https://cs.uwaterloo.ca/~watrous/TQI/), especially §§2.2.1–2.2.2, for the qutrit outer coherence. The principal Choi block now has both diagonal entries equal to $`1-p`$. Derive its scalar bound, then require equality in the Gibbs-weighted inner product of the two outer survival blocks. Equality aligns those matrices on every bath shell. Apply §1.1.3 to the common loss operator to convert a trace into a rank bound.

For a first example take $`a=\delta,b=2\delta`$ and three bath energies $`0,\delta,3\delta`$. The middle bath partners of outer bath shell $`\delta`$ are $`0`$ and $`3\delta`$. Matching the two rotation angles gives equal outer losses and exact outer coherence $`1-p`$. Track these same partner requirements across several centers in the [qutrit proof](../science/two-gap-frontier.md). A used middle slot can serve as a center of another exchange, which is how an exact cycle exhausts the middle level.

Use the [30 milestones](MILESTONES.md) to trace each step and the [verification guide](../verification/README.md) to reproduce the finite calculations.
