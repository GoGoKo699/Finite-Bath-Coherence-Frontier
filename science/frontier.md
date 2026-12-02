# Exact finite-bath frontier

Write $`p`$ for de-excitation and $`c`$ for the coherence multiplier in the [channel model](model.md). The proof first solves the problem on an equally spaced ladder. It then shows why a longer ladder dominates all mixtures of shorter resonant chains, even when the original bath has degeneracies.

## A resonant ladder

Let the $`L`$ bath energies be $`n\Delta`$, $`0\le n\lt L`$. In each two-dimensional sector spanned by $`|0,n\rangle`$ and $`|1,n-1\rangle`$, choose a real rotation with cosine $`a_n\in[0,1]`$ for $`1\le n\lt L`$. The isolated endpoints give $`a_0=a_L=1`$. The sectors are disjoint, so one energy-conserving unitary implements all rotations. Tracing out the Gibbs bath gives

```math
p=\frac{1}{Z_L}\sum_{n=0}^{L-2} q^n(1-a_{n+1}^2),
\qquad
c=\frac{1}{Z_L}\sum_{n=0}^{L-1}q^n a_na_{n+1}.
```

In sector $`n`$, the unitary rotates by $`\arccos a_n`$. In the joint basis ordered as above, its diagonal entries are $`a_n`$ and its off-diagonal entries are opposite signs of $`\sqrt{1-a_n^2}`$. For general phases, the absolute coherence is at most the positive sum above, by the triangle inequality. The real rotations attain that sum. This gives both feasibility and the objective.

## Optimal amplitudes

Set $`x_n=q^{n/2}a_n`$. In these coordinates the endpoint data and fixed population give

```math
x_0=1,\quad x_L=q^{L/2},\qquad
\sum_{n=1}^{L-1}x_n^2=qZ_L(1-p)-q^L.
```

The objective is $`\sum_{n=0}^{L-1}x_nx_{n+1}/(\sqrt q Z_L)`$. For an interior feasible $`p`$, its maximum is obtained from the unique $`\kappa\gt -\frac12\log q`$ satisfying the norm equation above, with

```math
x_n=
\frac{\sinh((L-n)\kappa)+q^{L/2}\sinh(n\kappa)}
     {\sinh(L\kappa)}.
```

At $`p=0`$ use $`x_n=q^{n/2}`$. At maximal $`p`$ use zero interior entries. The profile at $`\kappa=0`$ is interpreted by continuity.

To prove optimality, let $`A`$ be the adjacency matrix of the path on the $`L-1`$ interior points. Penalize their squared norm in the unscaled objective by a multiplier $`t=\cosh\kappa`$. The resulting quadratic has negative definite Hessian $`-2(tI-A/2)`$ for $`t\ge1`$. Its unique maximizer solves $`2t x_n=x_{n-1}+x_{n+1}`$ with the endpoint values above. The inverse of $`tI-A/2`$ has nonnegative entries, by its convergent power series in $`A/(2t)`$. Positive endpoint sources give positive interior coordinates. Differentiating the interior solution with respect to $`t`$ gives the negative of this inverse applied to the profile, so each coordinate decreases strictly. The profile starts at $`q^{n/2}`$ when $`t=(1+q)/(2\sqrt q)`$ and tends to zero in the interior as $`t`$ tends to infinity. The norm equation thus has exactly one solution for every interior parameter, respects the amplitude caps, and fixes the same penalty for all contenders at that $`p`$.

Bisection in $`\kappa`$ and $`L-1`$ rotations give the attaining procedure for inputs $`(q,\Delta,D,W,p)`$. The circuit description uses joint energy-sector operations. A native gate count depends on how the bath and the sector rotations are available.

## Arbitrary spectra and degeneracies

Let $`\mathcal B_E`$ have dimension $`d_E`$. Missing energies have dimension zero. The unitary at total energy $`E`$ acts on $`|0\rangle\mathcal B_E\oplus|1\rangle\mathcal B_{E-\Delta}`$. Write its diagonal blocks as $`G_E`$ and $`B_{E-\Delta}`$ respectively. In shell $`E`$, the two staying amplitudes in the coherence are therefore from adjacent total-energy sectors.

```math
c=\frac1{Z_B}\sum_E e^{-\beta E}\operatorname{Tr}(G_E B_E^\dagger),
\qquad
p=\frac1{Z_B}\sum_E e^{-\beta E}\bigl(d_E-\|B_E\|_F^2\bigr).
```

For each sector, the cosine-sine decomposition of the unitary makes the first $`\min(d_E,d_{E-\Delta})`$ entries of the increasingly sorted singular values of the two diagonal blocks identical. The unmatched entries are ones. Von Neumann's trace inequality bounds $`|\operatorname{Tr}(G_E B_E^\dagger)|`$ by the sum of products of their increasingly sorted singular values.

Separate bath energies into cosets modulo $`\Delta`$. Within each coset, put the $`j`$th singular-value slot in every shell that has $`d_E\ge j`$. Join that slot across consecutive shells. A connected component of these slots is an ordinary nondegenerate ladder. Each absent neighboring slot forces one endpoint cosine to equal one. Each occupied neighboring pair shares the same cosine by the cosine-sine decomposition. The downward probability is exactly the Gibbs-weighted average of the component downward probabilities. The coherence is bounded by the same weighted average of the positive component coherences. The weight of a component is its share of $`Z_B`$, including the Boltzmann factor of its lowest energy. Equivalently, choosing independent real exchange rotations in the component basis realizes those products together.

Each component has length at most $`L=\min\{D,1+\lfloor W/\Delta\rfloor\}`$. To optimize globally it remains to compare components of different sizes at a common population constraint.

## Longer ladders dominate

Let $`F_m(p)`$ be the positive frontier for length $`m`$. Using variables $`y_n=a_n^2`$, the objective is a sum of geometric means and is concave, while $`p`$ is affine. It follows that $`F_m`$ is concave on its feasible interval. For $`h_m(\mu)=\max_p(F_m(p)+\mu p)`$ we will show that $`h_m(\mu)`$ grows with $`m`$ for every real slope $`\mu`$.

For $`\mu\le(1+q)/2`$, the inequalities $`F_m(p)\le C_\infty(p)\le 1-(1+q)p/2`$ show that $`h_m=1`$. Set $`t=\mu/\sqrt q`$, $`t_0=(1+q)/(2\sqrt q)`$, and let $`v_i=q^{i/2}`$ be the identity profile on the interior path. For $`t\gt t_0`$, completing the square about $`v`$ in the penalized problem gives

```math
h_m(\mu)-1=
\frac{(t-t_0)^2}{\sqrt q Z_m}\,
v^\mathsf{T}(tI-A/2)^{-1}v.
```

The resolvent expands into a positive sum of walks on the interior path. Fix a shape with minimum displacement $`\ell`$, range $`w`$, and final displacement $`b`$. A translation starting at $`i`$ has weight $`q^{i+b/2}`$. Translating the whole walk through interior sites from 1 to $`m-1`$ and dividing by $`Z_m`$ gives

```math
q^{1-\ell+b/2}\frac{1-q^{m-1-w}}{1-q^m}
```

for $`m\ge w+2`$, and zero otherwise. At $`q=1`$ the factor is $`(m-1-w)/m`$. For both temperatures it is nondecreasing in $`m`$, since the allowed walk-start range fills a larger Gibbs fraction. Summing the terms proves the support inequality.

A concave continuous frontier on its closed interval is the infimum of its affine upper supports $`h_m(\mu)-\mu p`$. The feasible $`p`$ intervals are nested, since $`q^{m-1}/Z_m`$ decreases with $`m`$. Hence $`F_m(p)\le F_L(p)`$ for $`m\le L`$ and for all feasible $`p`$ of the smaller ladder. In any arbitrary bath, bound each component coherence by $`F_L`$ at its component probability, then use concavity at their Gibbs-weighted average. This proves the upper bound with the same dimension and span caps as the attaining ladder.
