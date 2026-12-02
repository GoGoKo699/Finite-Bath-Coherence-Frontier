# Learning milestones

The twelve background milestones build the channel and its physical resource model. The eighteen project milestones derive the ladder construction, prove its optimality over general baths, and compare the resulting coherence deficits. The [Watrous bridge](WATROUS_BRIDGE.md) identifies the textbook prerequisites and works through the two-level example.

## Background and preliminaries

### M01 · What can populations and coherence each record?

Write a qubit density matrix in the energy basis. Identify the measurement probabilities on the diagonal and the single independent complex coherence off the diagonal. Read Watrous §2.1.2 and the [qubit model](../science/model.md).

### M02 · How does the temperature weight each bath state?

Construct the Gibbs state for a finite spectrum with a degeneracy. Explain why equal-energy eigenvectors have equal weights and why levels spaced by the system gap have consecutive weight ratio $`q=e^{-\beta\Delta}`$. Uses M01 and the [bath model](../science/model.md).

### M03 · Which vectors can an energy-conserving unitary mix?

List the total energies of product vectors. Partition a small system–bath basis into equal-energy sectors and identify the independent unitary blocks. Uses M01–M02 and the [model](../science/model.md).

### M04 · Which dynamics does the qubit inherit?

Compute the reduced qubit output of a joint unitary and a fixed Gibbs bath. Write the same map in Kraus form and connect trace preservation to joint unitarity. Uses M02–M03. Read Watrous §§2.1.3 and 2.2.2 and the [bridge](WATROUS_BRIDGE.md).

### M05 · Why does a scalar describe the coherence action?

Use time-translation covariance to identify the two distinct off-diagonal frequencies and the shared zero-frequency diagonal subspace. Explain how linearity extends the resulting basis action to an input correlated with a reference. Uses M01 and M04. Read Watrous §2.2.1 and the [model](../science/model.md).

### M06 · How does Gibbs preservation constrain excitation and relaxation?

Show that the product Gibbs state is preserved by joint energy conservation. Solve its population balance for the excitation probability $`qp`$ given the relaxation probability $`p`$. Uses M02–M05 and the [channel parameters](../science/model.md).

### M07 · Where does the complete-positivity coherence bound come from?

Construct the Choi matrix from the four qubit matrix units. Isolate its coherence block and obtain $`|c|\le\sqrt{(1-p)(1-qp)}`$ from the determinant. Uses M05–M06. Read Watrous §2.2.2 and the [Choi calculation](WATROUS_BRIDGE.md#read-the-output-as-a-channel).

### M08 · When does the bath contain a usable resonance?

Find the bath energy pairs separated by exactly $`\Delta`$. Explain why a missing shell breaks a consecutive chain and count the longest possible chain under dimension and spectral span caps. Uses M02–M03 and the [model](../science/model.md).

### M09 · What does a survival block retain?

Distinguish the diagonal system blocks of a fixed-energy unitary from its transfer blocks. Use the singular values of a survival block to express survival probabilities independently of a within-sector basis. Uses M03–M04. Read Watrous §1.1.3 and the [sector proof](../science/frontier.md).

### M10 · Why does coherence couple adjacent total-energy sectors?

Trace the action on $`|0\rangle\langle1|`$ for one bath energy. Identify the two survival blocks that contribute and contrast their trace pairing with the squared survival amplitudes in the population constraint. Uses M04–M06 and M09. Read the [sector proof](../science/frontier.md).

### M11 · How do supporting lines compare attainable channels?

Distinguish the upper frontier at fixed $`p`$ from a joint linear optimization over $`p`$ and coherence. Explain why ordering supporting values orders concave frontiers when their feasible endpoints are included. Uses M06–M07 and M10. Read Watrous §1.2.1 and the [frontier](../science/frontier.md).

### M12 · What resources define this channel-design problem?

State the full task from the input reference through the discarded Gibbs bath. Given dimension and span caps, compute the maximum available ladder length and identify the feasibility and coherence questions that remain after the Choi bound. Uses M04–M08 and M10–M11. Read the [model](../science/model.md).

## Narrative and innovation

### M13 · What can one resonant bath pair achieve?

Construct the single real rotation for a bath with energies $`0,\Delta`$. Eliminate its survival amplitude to obtain the exact coherence at fixed $`p`$ and compare it with the Choi bound. Uses M06–M08 and M10. Read the [worked example](WATROUS_BRIDGE.md#work-through-a-two-level-bath).

### M14 · What changes when the bath has an entire ladder?

Assemble the disjoint sector rotations of the ladder. Derive the Gibbs-weighted sum for $`p`$, the coherence sum over adjacent survival amplitudes, and the two forced endpoint amplitudes. Uses M02–M03, M10 and M13. Read the [frontier](../science/frontier.md).

### M15 · How does Gibbs weighting turn the ladder into a path problem?

Rescale the survival amplitudes by the square roots of the Gibbs weight ratios. Write the population requirement as a fixed interior norm and the coherence objective as a nearest-neighbor quadratic form. Uses M14 and the [frontier](../science/frontier.md).

### M16 · Why does the optimal profile satisfy a second-order spatial recurrence?

Add the norm multiplier to the path objective, check the definiteness of the resulting interior quadratic form, and solve its stationarity condition with the fixed endpoint values. Uses M15 and the [profile derivation](../science/frontier.md).

### M17 · How is the profile's multiplier fixed?

Explain why increasing the multiplier decreases the interior profile and its norm. Recover the identity profile at one endpoint of the relaxation interval and the zero-interior profile at the other. Uses M15–M16 and the [profile derivation](../science/frontier.md).

### M18 · How do the profile entries specify a physical implementation?

Recover a survival amplitude and a complementary transfer amplitude from each profile entry. Build the sector rotations, then locate the accessible range of $`p`$ and the cases of a trivial bath and maximal de-excitation. Uses M13–M17 and the [frontier](../science/frontier.md).

### M19 · How are survival values shared by the two sides of a sector?

Use the cosine–sine decomposition of a general sector unitary to pair its two system-side survival spectra. Account for unmatched bath dimensions through the forced survival values equal to one. Uses M03 and M09 and the [arbitrary-bath converse](../science/frontier.md).

### M20 · Why does sorted alignment give a simultaneous coherence bound?

Apply the trace inequality to each shared bath shell, then express its upper bound as the product of the two ordered singular-value lists. Relate the order to the pairing within each joint-energy sector. Uses M09–M10 and M19. Read the [arbitrary-bath converse](../science/frontier.md).

### M21 · How does a degenerate spectrum reduce to scalar ladders?

Track a fixed singular-value index across consecutive bath shells. Start and stop each component at missing or too-small shells, and recover the original population constraint as a Gibbs-weighted average. Uses M02, M08 and M19–M20. Read the [arbitrary-bath converse](../science/frontier.md).

### M22 · Why does concavity handle the Gibbs mixture?

Square the scalar survival amplitudes so the fixed-population constraint becomes affine. Use concavity of the geometric mean to show that mixtures of populations and coherence bounds stay below a common concave frontier. Uses M11, M14 and M21. Read the [frontier](../science/frontier.md).

### M23 · Why can shorter ladders never improve the optimum?

Expand the supporting-value resolvent as weighted walks on the path. Identify the walk range that determines its allowed starting locations, and explain why its Gibbs-normalized contribution increases with ladder length. Uses M11, M16 and M22. Read the [ladder-length comparison](../science/frontier.md).

### M24 · What makes the arbitrary-bath frontier sharp?

Combine sector reduction, the ladder comparison and concavity for the converse. Match every feasible point on the upper frontier with the capped nondegenerate ladder construction and explain the different roles of dimension and bandwidth. Uses M12, M18 and M19–M23. Read the [frontier theorem](../science/frontier.md).

### M25 · How does a sum of squared differences measure the coherence deficit?

At fixed interior $`p`$, expand the squared residuals between adjacent rescaled amplitudes. Use the fixed norm and endpoints to connect that residual sum to the gap below the Choi bound. Uses M07, M15 and M24. Read the [asymptotics](../science/asymptotics.md).

### M26 · Why does the fixed-temperature error decay exponentially?

Identify the geometric profile that would saturate the Choi bound and the forced upper endpoint that prevents it at finite length. Read the leading error from the resulting residual and obtain a logarithmic dimension cost at fixed positive inverse temperature. Uses M17 and M25. Read the [asymptotics](../science/asymptotics.md).

### M27 · Why does infinite temperature give an inverse-square error?

Use equal Gibbs weights to pass from the discrete profile to its continuum limit. Relate the scaled adjacent differences to the integral of the squared profile derivative, then obtain the dimension cost proportional to the inverse square root of the target error. Uses M15–M17 and M25. Read the [asymptotics](../science/asymptotics.md).

### M28 · How do temperature and bath size interact in the crossover?

Hold $`L\beta\Delta`$ fixed as the bath grows. Track the endpoint, the Gibbs normalization and the continuum profile, and explain which features of the infinite-temperature law survive this joint limit. Uses M17 and M25–M27. Read the [asymptotics](../science/asymptotics.md).

### M29 · What changes close to maximal de-excitation?

Compare the population slack with the last Gibbs weight. Determine which term controls the retained coherence in the boundary layer and distinguish this scaling from fixed interior $`p`$. Uses M18 and M25–M26. Read the [asymptotics](../science/asymptotics.md).

### M30 · How does a second gap change the bath-design problem?

Use M03, M07, M09–M10 and M24–M29. Contrast the finite qubit coherence deficit with a qutrit example that attains the full Choi bound. Construct both exchanges at outer bath energy $`a`$ using the three bath levels $`0,a,a+b`$, then track how the middle-level partners connect several such centers. Derive the rational cycle condition and explain why the associated bath needs twice as many slots as the period. Reproduce one qutrit example and one qubit scaling check using the [verification guide](../verification/README.md). Read the [two-gap construction](../science/two-gap-frontier.md).
