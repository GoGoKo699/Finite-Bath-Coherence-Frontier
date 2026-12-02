# The two-gap qutrit frontier

A single finite Gibbs bath can attain the complete-positivity coherence bound while changing both outer populations of a qutrit. The required bath resources depend on the two gaps. A rational gap ratio permits a finite bath that exhausts the middle-level population and saturates the coherence bound. An irrational ratio requires a middle-level mode to remain unused in every finite bath.

## Channel and resources

Use the deterministic thermal operation of the [qubit model](model.md) with system Hamiltonian $`H_S=\operatorname{diag}(0,a,a+b)`$, where $`a,b\gt0`$ and $`a\ne b`$. The Gibbs bath has dimension at most $`D`$, span at most $`W`$ and finite inverse temperature $`\beta\ge0`$. Its arbitrary energy multiplicities are $`d_E`$ and $`Z_B=\sum_E d_E e^{-\beta E}`$. All bath slots count. One unitary conserves the total energy exactly and the bath is discarded.

Write $`P_{j|i}`$ for the final level $`j`$ probability from input $`i`$. Impose $`P_{2|0}=P_{0|2}=0`$ and equal outer losses $`P_{1|0}=P_{1|2}=p`$. At each joint energy, the outer-to-outer blocks vanish because the Gibbs state has full support. Row and column normalization imply equal squared Frobenius norms for each pair of opposite adjacent transitions in that sector. Shifting the bath weights gives

```math
P_{0|1}=e^{\beta a}p,\qquad P_{2|1}=e^{-\beta b}p,\qquad
p\le p_*:=\frac{1}{\alpha},\qquad \alpha=e^{\beta a}+e^{-\beta b}.
```

Let $`c_{02}=\langle0|\Phi(|0\rangle\langle2|)|2\rangle`$. This outer coherence is its own time-translation mode. If $`A_{i,E}`$ is the same-level survival block on bath shell $`E`$ for system level $`i`$, then

```math
c_{02}=\frac{1}{Z_B}\sum_E e^{-\beta E}\operatorname{Tr}(A_{0,E}A_{2,E}^{\dagger}),\qquad
\frac{1}{Z_B}\sum_E e^{-\beta E}\|A_{i,E}\|_F^2=1-p\quad(i=0,2).
```

The Cauchy–Schwarz bound is $`|c_{02}|\le1-p`$. Equality requires $`A_{0,E}=e^{i\varphi}A_{2,E}`$ with one common phase for all shells. The objective below is the largest $`p`$ compatible with this equality and both bath caps. Smaller $`p`$ on the same coherence boundary will also be attainable. The condition concerns a particular outer coherence and the specified populations.

## A fixed bath has an exact rank optimization

For any fixed bath, the maximum $`p`$ compatible with $`|c_{02}|=1-p`$ is

```math
\frac1{Z_B}\max_r \sum_E e^{-\beta E}r_E,\qquad
0\le r_E\le d_E,\qquad r_{j+a}+r_{j-b}\le d_j.
```

Here $`r_E`$ can be taken integral. Use zero for missing dimensions and ranks. The partner constraints are needed for all $`j\in\{E-a,E+b:d_E\gt0\}`$, including absent shells.

To prove the bound, use the common loss operator $`I-A_{0,E}^{\dagger}A_{0,E}=I-A_{2,E}^{\dagger}A_{2,E}`$ implied by equality and let $`r_E`$ be its rank. Its trace is at most $`r_E`$. The loss from outer shell $`E`$ enters middle bath shell $`E-a`$ from level 0 and $`E+b`$ from level 2. At middle bath shell $`j`$, the two incoming blocks have orthogonal images. Indeed their full columns are orthogonal by unitarity and, with direct outer transitions absent, their only common output system label is 1. Each incoming rank equals the corresponding input loss rank by column normalization. Summing the two ranks proves the partner constraint.

Conversely, select $`r_E`$ orthonormal bath slots at every shell, using the same selected slots for the two outer labels. Give every selected slot of energy $`E`$ one middle-level partner at $`E-a`$ and one at $`E+b`$. The constraints permit all middle-level partners to be distinct. Rotate the two disjoint pairs $`|0,E\rangle,|1,E-a\rangle`$ and $`|2,E\rangle,|1,E+b\rangle`$ by the same real angle for each selected slot. All pairs are disjoint as joint basis states and each preserves energy. Full swaps give the stated objective. Multiplying their common squared sine by a factor in $`[0,1]`$ fills the segment from the identity to that point, always with $`c_{02}=1-p`$.

The linear relaxation has an integral optimizer. Two-variable rows pair centers a distance $`a+b`$ apart. The resulting graph consists of paths in each energy coset modulo $`a+b`$. Alternating the column signs on those paths changes each two-variable row into an oriented incidence row with one plus and one minus. That matrix is totally unimodular, and the singleton rows and box constraints preserve the property. The right-hand sides are integer dimensions.

## Arbitrary bath spectra reduce to trees and cycles

For an integer solution of the fixed-bath problem, put a vertex at every bath slot. Draw two edges into each selected slot from its middle partners. A vertex has either zero or two incoming edges and at most one outgoing edge. Incoming partners have energies $`E-a`$ and $`E+b`$ at center energy $`E`$. The two incoming edges are distinguished by their gaps. Every component either is a full rooted binary tree, whose root is the unique unassigned middle slot, or has one directed cycle with trees feeding it, with every middle slot assigned. A full swap transfers all the population of each assigned middle slot. The formula for $`P_{1|1}`$ then gives

```math
p=\frac{1-\text{Gibbs weight of the unassigned middle slots}}{\alpha}.
```

Each component uses the same gap rules and can be realized as its own bath. A mixture of components attains their Gibbs-weighted average of $`p`$, so one component is sufficient for the global optimum subject to the same caps.

### Exactly exhausting the middle level

Let $`T=a+b`$. A directed cycle moves by $`+a`$ or $`-b`$. It exists only if $`a/b=m/n`$ for positive coprime integers $`m,n`$. With $`\delta=a/m=b/n`$, the shortest possible cycle has $`m+n`$ vertices. An actual cycle may be longer. Modulo $`T`$, each step adds $`a`$, so its center energies contain all $`m+n`$ residues of a translate of the $`\delta`$ grid in one period. Their span is at least $`T-\delta`$. Each cycle center needs two distinct incoming partners and all middle slots used by different centers are distinct. Thus the bath needs at least $`2(m+n)`$ slots. Among the required partners are the lowest center minus $`a`$ and the highest plus $`b`$, giving span at least $`2T-\delta`$.

For the matching construction, take the centers $`C=\{0,\delta,\ldots,T-\delta\}`$ and use the two sets of bath energies $`C-a`$ and $`C+b`$. The sets are disjoint. Every center belongs to their union since adding $`a`$ modulo $`T`$ stays in $`C`$. Use each center's two complete exchanges. The bath has exactly $`2(m+n)`$ levels, span $`2T-\delta`$, and no unassigned middle slot, so the construction attains $`(p,|c_{02}|)=(p_*,1-p_*)`$ at every finite $`\beta`$. This gives necessary and sufficient dimension and span caps for this point.

### Computing the boundary when a cycle cannot fit

A tree with $`N`$ internal vertices uses $`2N+1`$ bath slots. Shift the unmatched root energy to zero. The best tree maximizes the partition function $`Z_{\rm tree}=\sum_v e^{-\beta E_v}`$ because $`p=(1-1/Z_{\rm tree})/\alpha`$. The budget is $`0\le N\le K=\lfloor(D-1)/2\rfloor`$. Coincident energies of different nodes are separate bath slots at that energy.

To enforce the span, try intervals $`[L,L+W]`$ containing the root, where $`L\in\{-i a+j b:i,j\ge0,\ i+j\le K\}`$. This includes the lowest energy of every tree under consideration because its leaves have depth at most $`K`$. For each interval let $`Z_N(E)`$ be the maximal partition function of an admissible tree of size $`N`$ rooted at $`E`$. Use $`Z_0(E)=e^{-\beta E}`$ within the interval and mark impossible values outside it. For $`N\ge1`$ use

```math
Z_N(E)= e^{-\beta E}+\max_{0\le j\lt N}\left[Z_j(E-a)+Z_{N-1-j}(E+b)\right].
```

Only feasible child pairs are considered. The construction is recovered by recording a maximizing split and recursing on each child. Taking the greatest $`Z_N(0)`$ over the admissible intervals and sizes solves the boundary exactly. If the span is unbounded, the interval test is dropped. A span below $`T`$ allows only the trivial tree with $`p=0`$.

### Bounded-span scaling for irrational gaps

For irrational $`a/b`$, take $`N\ge1`$ consecutive points of the orbit of zero under addition by $`a`$ modulo $`T`$, represented in $`[0,T)`$. Every center except the last is a partner of the next because the orbit step is either $`+a`$ or $`-b`$. The two shifted partner sets are disjoint and the last center is outside both sets. The bath consisting of the centers and partners has exactly $`2N+1`$ levels and span less than $`2T`$, so it fits whenever $`W\ge 2T`$. It has one unassigned middle level.

For a fixed finite span cap $`W\ge2T`$ and fixed finite $`\beta`$, the Gibbs weight of any single slot in a bath of dimension $`d`$ is between $`e^{-\beta W}/d`$ and $`e^{\beta W}/d`$. Every finite bath has at least one unassigned slot when the outer coherence bound is attained, and the orbit construction realizes one in a bath of the largest odd dimension at most $`D`$. Thus the difference between $`p_*`$ and the largest $`p`$ at saturated coherence is $`\Theta(D^{-1})`$. The order holds with both gaps and the span cap fixed.

At $`\beta=0`$ and $`W\ge2T`$, the exact largest $`p`$ is $`K/(2K+1)`$, since the partition function of a tree is its number of slots. This also gives the full feasible population range at infinite temperature. For any admissible channel, a finite irrational spectrum must contain a middle shell with neither an available successor at $`j+a`$ nor one at $`j-b`$. Otherwise following successors produces a forbidden cycle. Irrespective of coherence the two endpoint transfer rank sums therefore use at most $`d-1`$ middle slots in a bath of actual dimension $`d`$. Each rank sum is at least $`dp`$, yielding $`p\le\lfloor(d-1)/2\rfloor/d\le K/(2K+1)`$.

## The coherence requirement has a separate cost

At $`\beta=0`$ and rational $`a/b=m/n`$, the population edge $`p=1/2`$ alone requires dimension $`2\max(m,n)`$ when the span is at least $`(2\max(m,n)-1)\delta`$. Indeed $`P_{1|1}=0`$ implies all middle slots are used, and the two orthogonal incoming rank sums must each equal $`d/2`$ in a bath of dimension $`d`$. Every bath energy then has at least one successor along a positive-rank transition. A directed cycle uses at least $`n`$ transfers of type $`+a`$ and $`m`$ of type $`-b`$, proving the dimension bound.

For attainment at that dimension, start with the period grid $`0,\delta,\ldots,T-\delta`$ and use its directed cycle under the two successor steps. If $`n\ge m`$, append $`n-m`$ contiguous grid levels above and assign them the step $`-b`$. If $`m\gt n`$, prepend $`m-n`$ grid levels below and assign them $`+a`$. The successor for each added level is present in the extended grid. Within each type the successor energies are distinct, so complete exchanges use disjoint joint basis pairs. There are equally many steps of each type, yielding $`p=1/2`$.

For example $`a=\delta,b=2\delta`$ requires four bath slots to reach $`p=1/2`$ for populations alone and six to reach the same $`p`$ with $`|c_{02}|=1/2`$. A saturated-coherence bath at this point also needs span at least $`5\delta`$. Exact conservation and a supplied choice of bath energies determine these costs. Approximate conservation, finite resolution of the bath spectrum, and physical control times would define different access models.
