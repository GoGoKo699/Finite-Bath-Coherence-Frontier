# From quantum channels to the finite-bath frontier

The learning anchor is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/) (Cambridge University Press, 2018). The author's site provides the standard-layout manuscript and errata. Start with Chapter 2, then use the parts of Chapter 1 listed below as needed.

| Read | Apply it here |
| --- | --- |
| §2.1.2, Quantum states of registers, and §2.1.3, Reductions and purifications of quantum states | Treat the system and bath as finite registers. Represent the bath by a Gibbs density operator and compute the system output by tracing out the bath. Attach a reference register to see why the result describes a channel on arbitrary inputs. |
| §2.2.1, Definitions and basic notions concerning channels, and §2.2.2, Representations and characterizations of channels | Move between the bath realization, Kraus operators and the Choi matrix. Isolate the Choi block that couples the two retained populations to coherence. |
| §1.1.3, Operator decompositions and norms | Use singular values to compare the survival blocks from adjacent energy sectors. |
| §1.2.1, Analysis and convexity | Use concavity and supporting lines to compare scalar bath ladders of different lengths. |

## Read the output as a channel

The system register $`S`$ is a qubit with Hamiltonian $`H_S=\operatorname{diag}(0,\Delta)`$. The bath register $`B`$ begins in $`\tau_B=e^{-\beta H_B}/\operatorname{Tr}(e^{-\beta H_B})`$. In Watrous's notation the system channel $`\Phi\in\mathrm{C}(S,S)`$ acts by joint unitary evolution and reduction.

```math
\Phi(X)=\operatorname{Tr}_B[U(X\otimes\tau_B)U^\dagger].
```

Exact conservation of the total energy makes the channel preserve the diagonal and off-diagonal mode structure of the input. Write $`p`$ for the probability of $`1\to0`$, $`qp`$ for the probability of $`0\to1`$, and $`c`$ for the factor on $`|0\rangle\langle1|`$, where $`q=e^{-\beta\Delta}`$. The relation between the two transition probabilities follows from preservation of the Gibbs state. For an input correlated with a reference $`R`$, the same parameters specify $`\Phi\otimes\operatorname{id}_R`$.

In the Choi representation, positivity of the block with diagonal $`(1-qp,1-p)`$ and off-diagonal entries $`c,\bar c`$ gives

```math
|c|\le\sqrt{(1-p)(1-qp)}.
```

The Choi bound allows all completely positive channels with this population and coherence structure. To identify the allowed channels at a finite bath size, the project imposes the energy conservation and Gibbs weights of a finite dilation on top of those channel constraints. The [model](../science/model.md) specifies this access.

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

Use the [30 milestones](MILESTONES.md) to trace each step and the [verification guide](../verification/README.md) to reproduce the finite calculations.
