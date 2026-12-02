# Finite-bath coherence loss

Fix a downward transition probability $`p`$ and let $`C_L(p;q)`$ be the [attainable coherence frontier](frontier.md) for $`L`$ bath levels and $`q=e^{-\beta\Delta}`$. The [channel model](model.md) gives the complete-positivity bound $`C_\infty(p;q)=\sqrt{(1-p)(1-qp)}`$. Write $`\delta_L=C_\infty-C_L`$ and $`Z_L=\sum_{n=0}^{L-1}q^n`$.

## An exact expression for the loss

For the optimal profile $`x_n`$, the two sums $`\sum_{n=0}^{L-1}x_n^2`$ and $`\sum_{n=0}^{L-1}x_{n+1}^2`$ equal $`Z_L(1-qp)`$ and $`qZ_L(1-p)`$, respectively. Set $`s=\sqrt{q(1-p)/(1-qp)}`$. Expanding the square gives

```math
\delta_L=\frac{1}{2s\sqrt q\,Z_L}
\sum_{n=0}^{L-1}(x_{n+1}-s x_n)^2.
```

The identity holds when $`s\gt 0`$. Equality with the complete-positivity bound would require $`x_n=s^n`$ at every level. For $`q\lt 1`$ and feasible $`p\gt 0`$, the upper endpoint $`x_L=q^{L/2}`$ exceeds $`s^L`$. For $`q=1`$, equality would require a constant profile, which has $`p=0`$. The loss is therefore strictly positive whenever $`p\gt 0`$. For two channels with the same populations and aligned coherence phase, their half-diamond distance equals half the absolute difference of their coherence gains. Their difference is that gain difference times $`(\mathrm{id}-\mathrm{Ad}_Z)/2`$, which has diamond norm one.

## Fixed positive inverse temperature

Fix $`0\lt q\lt 1`$ and $`0\lt p\lt 1`$ while $`L\to\infty`$. The sharp loss is

```math
\delta_L=\frac{(1-q)(1-s^2)}{2s\sqrt q}\,q^L[1+o(1)].
```

To see the two contributions to the profile, write $`t_L=e^{-\kappa_L}`$ for the finite optimizer's decay parameter. At a trial $`t\in(0,\sqrt q)`$ the profile has the form

```math
x_n(t)=\alpha_L(t)t^n+\gamma_L(t)t^{L-n},\qquad
\alpha_L(t)=\frac{1-q^{L/2}t^L}{1-t^{2L}},\qquad
\gamma_L(t)=\frac{q^{L/2}-t^L}{1-t^{2L}}.
```

On each compact subinterval of $`(0,\sqrt q)`$, $`\alpha_L=1+o(q^L)`$ and $`\gamma_L=q^{L/2}[1+o(1)]`$ uniformly. The cross term in $`\sum_{n=0}^{L-1}x_n(t)^2`$ is $`O(L(\sqrt q\,t)^L)=o(q^L)`$, so that sum is $`(1-t^2)^{-1}+O(q^L)`$. At the optimizer it is $`Z_L(1-qp)`$, which approaches $`(1-s^2)^{-1}`$ with an error of order $`q^L`$. Monotonicity of the finite profile norm brackets $`t_L`$ in a compact neighborhood of $`s`$. The derivative of $`(1-t^2)^{-1}`$ is positive there, giving $`t_L-s=O(q^L)`$.

In the exact loss formula the left-end term of $`x_{n+1}-s x_n`$ is $`\alpha_L(t_L-s)t_L^n`$. Its Euclidean norm is $`O(q^L)`$. The right-end term is $`\gamma_L(1-st_L)t_L^{L-n-1}`$, whose squared norm is $`q^L(1-s^2)[1+o(1)]`$. The cross term is smaller by Cauchy–Schwarz. Since $`Z_L\to(1-q)^{-1}`$, these estimates give the claimed coefficient.

## High-temperature crossover

Fix $`0\lt p\lt 1`$ and let the temperature depend on the size, with $`b_L=L\beta_L\Delta\to b`$ for a finite $`b\ge0`$. Define $`I_b=\int_0^1 e^{-bu}\,du`$ and $`a=1-p`$. The limiting survival profile in the rescaled coordinate $`u=n/L`$ is

```math
f(u)=\frac{\sinh(h(1-u))+e^{-b/2}\sinh(hu)}{\sinh h},
\qquad \int_0^1 f(u)^2\,du=a I_b,
```

where the norm condition determines a unique $`h\gt b/2`$. The crossover coefficient is

```math
\lim_{L\to\infty}L^2\delta_L(p;e^{-b_L/L})=K_p(b),\qquad
K_p(b)=\frac{1}{2I_b}\int_0^1
\left[f'(u)+\frac{b}{2a}f(u)\right]^2\,du.
```

For a fixed boundary value $`e^{-b/2}`$, the continuum profile solves $`f''=h^2 f`$ with $`f(0)=1`$. Increasing $`h`$ strictly decreases the interior solution by the scalar maximum principle. At $`h=b/2`$ the squared norm is $`I_b`$, and the norm tends to zero as $`h\to\infty`$. This proves existence and uniqueness for every $`a\in(0,1)`$.

Let $`h_L=L\kappa_L`$. At each trial $`h`$ above $`b/2`$, the discrete height at $`n/L`$ is the continuum expression with $`b_L`$ in place of $`b`$. Its normalized squared norm converges by a Riemann sum. The required norm, $`Z_L(1-q_Lp)/L`$ with $`q_L=e^{-b_L/L}`$, tends to $`a I_b`$. Bracketing that norm at trial values on either side of $`h`$ proves $`h_L\to h`$. The interpolating profiles then converge in $`C^1([0,1])`$, so the rescaled differences $`L(x_{n+1}-x_n)`$ converge uniformly to $`f'(n/L)`$. In the loss identity, $`1-s^2=(1-q_L)/(1-q_Lp)`$ gives $`L(1-s)\to b/(2a)`$. Substitution yields the integral. The coefficient is positive since zero loss would force $`f(u)=e^{-bu/(2a)}`$, incompatible with the right endpoint when $`b\gt 0`$ and with the norm condition when $`b=0`$.

At $`b=0`$ the profile reduces to $`f(u)=\cosh(h(u-1/2))/\cosh(h/2)`$, with $`\int_0^1 f^2=a`$ and $`K_p(0)=\frac12\int_0^1(f')^2`$. This includes exactly infinite temperature. For fixed $`p`$, the minimum dimension for a small coherence deficit $`\varepsilon`$ is therefore asymptotic to $`\sqrt{K_p(0)/\varepsilon}`$ at $`\beta=0`$. At fixed positive $`\beta\Delta`$ it is $`\log(1/\varepsilon)/(\beta\Delta)+O(1)`$.

The crossover coefficient itself obeys $`K_p(b)\sim b^2e^{-b}/(2a)`$ as $`b\to\infty`$ after taking the continuum limit. To obtain this tail, write $`f(u)=\alpha e^{-hu}+\gamma e^{-h(1-u)}`$ using the two fixed endpoints. The norm condition first gives $`h\sim b/(2a)`$, since the norm is $`[1+o(1)]/(2h)`$ as $`h\ge b/2\to\infty`$. Because $`a\lt 1`$, this also gives $`h-b/2`$ proportional to $`b`$. The endpoint coefficients then satisfy $`\alpha=1+o(e^{-b})`$ and $`\gamma=e^{-b/2}[1+o(1)]`$. Integrating the norm more precisely gives $`[1+e^{-b}+o(e^{-b})]/(2h)`$, so $`h-b/(2a)=O(be^{-b})`$. In the derivative residual the left-end term is smaller in norm than the right-end term. The squared norm of the latter is asymptotic to $`(b/a)e^{-b}`$. Multiplying by $`1/(2I_b)\sim b/2`$ gives the stated tail.

## Near the full de-excitation endpoint

Fix $`0\lt q\lt 1`$ and take $`1-p_L=t_L q^L`$, with $`t_L\to t`$ finite. The exact feasible threshold is

```math
t_L\ge\frac{1-q}{q(1-q^L)}.
```

Along feasible sequences, $`t\ge(1-q)/q`$ and the normalized frontiers obey

```math
\lim_{L\to\infty}\frac{C_L(p_L;q)}{q^{L/2}}
=\sqrt{(1-q)\left(t-\frac{1-q}{q}\right)},\qquad
\lim_{L\to\infty}\frac{C_\infty(p_L;q)}{q^{L/2}}
=\sqrt{(1-q)t}.
```

The interior squared norm is $`N_L=qZ_L(1-p_L)-q^L`$, so $`N_L/q^L\to qt/(1-q)-1`$. In the coherence objective the first contribution is $`x_1\le\sqrt{N_L}`$. The sum of interior adjacent products is bounded by $`N_L`$, and the last contribution is at most $`q^{L/2}\sqrt{N_L}`$. Both are $`O(q^L)`$. For large $`L`$ the trial profile with $`x_1=\sqrt{N_L}`$ and all other interior coordinates zero is feasible, and its first term attains the leading bound. Dividing by $`\sqrt q Z_L`$ proves the finite-bath limit, including zero at the limiting threshold. The unrestricted limit follows directly from $`C_\infty`$.
