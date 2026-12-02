# Model and exact result

A qubit can give energy to a reservoir while retaining part of the phase of its initial superposition. We fix its probability of relaxation and ask for the largest retained coherence when the reservoir has finite dimension and spectral span.

## Allowed operation

The system Hamiltonian is $`H_S=\operatorname{diag}(0,\Delta)`$, with $`\Delta\gt 0`$. A bath with Hamiltonian $`H_B`$ starts in the Gibbs state $`\gamma_B=e^{-\beta H_B}/Z_B`$. The following deterministic channel acts on any qubit input, including when the qubit is entangled with an untouched reference.

```math
\Phi(X)=\operatorname{Tr}_B[U(X\otimes\gamma_B)U^\dagger],
\qquad
[U,H_S\otimes I+I\otimes H_B]=0.
```

We assume finite $`\beta\ge 0`$ and use $`q=e^{-\beta\Delta}`$. At infinite temperature $`\beta=0`$, the Gibbs state is uniform and the energy-conservation constraint still applies. The bath may have arbitrary eigenvalues and degeneracies. Its dimension is at most $`D`$ and its largest energy minus its smallest is at most $`W`$. Every thermal subsystem used by the unitary counts toward the bath. The model supplies an arbitrary energy-conserving unitary and has no work battery, catalyst, extra pure ancilla or postselection.

## Channel coordinates

Let $`p=\langle0|\Phi(|1\rangle\langle1|)|0\rangle`$. The operation preserves the system's Gibbs state, so its reverse transition has probability $`qp`$. Time-translation covariance implies $`\Phi(|0\rangle\langle1|)=c|0\rangle\langle1|`$. Together $`p`$ and the complex coefficient $`c`$ determine the entire channel.

```math
\Phi(\rho)=
\begin{pmatrix}
(1-qp)\rho_{00}+p\rho_{11} & c\rho_{01}\\
\overline{c}\rho_{10} & qp\rho_{00}+(1-p)\rho_{11}
\end{pmatrix}.
```

The quantity optimized is $`|c|`$ at each fixed feasible $`p`$. The Choi matrix gives the complete-positivity bound $`C_\infty(p)=\sqrt{(1-p)(1-qp)}`$. This is the upper envelope in the closure without a finite bath cap. We study the upper frontier at finite caps.

## Optimal bath

Define $`L=\min\{D,1+\lfloor W/\Delta\rfloor\}`$, using $`L=D`$ if only the dimension is capped, and set $`Z_L=\sum_{j=0}^{L-1}q^j`$. The feasible interval is $`0\le p\le 1-q^{L-1}/Z_L`$. For $`L=1`$, only $`p=0`$ is possible and the optimum is $`|c|=1`$.

For all $`p`$ in this interval, a bath with one level at each of $`0,\Delta,\ldots,(L-1)\Delta`$ attains the greatest $`|c|`$. Its rotation amplitudes follow the [exact profile](frontier.md#optimal-amplitudes). A final energy-diagonal qubit phase can choose the phase of the attained coefficient. At $`p=0`$ the identity attains $`|c|=1`$. When $`L\ge2`$ and $`p`$ is maximal, the best retained coherence is zero.

For example, a two-level bath has one resonant exchange. If the cosine of the exchange angle is $`a`$, then $`p=(1-a^2)/(1+q)`$ and $`c=a`$. With three or more bath levels, different exchanges can have different angles. Their shared bath level makes the product of neighboring survival amplitudes determine coherence. Optimizing those products gives the finite-size laws in [Asymptotics](asymptotics.md).

## Operational meaning

A basis-state preparation and energy measurement estimate $`p`$. An equatorial input and measurements of both transverse components estimate $`|c|`$. Independently certified Gibbs preparation and energy conservation let a pair of these channel coordinates rule out bath caps whose frontier lies below the data. A finite-data test also needs confidence intervals and a calibration model. The bound charges bath dimension and span and assumes access to the sector-resolved rotations.
