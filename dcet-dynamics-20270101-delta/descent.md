# Descending the upper construction through a quotient

A measurement can be realizable by short jumps even if its preferred eigenbasis is hard to localize. We can keep high frequencies of a larger space while retaining only the measured space downstairs at low frequency. In particular **the full directed placement upper bound descends through every compact symmetry quotient** of a grid-localized heat system, with no increase in the Euclidean dimension. The symmetry itself need not act by local moves on the spectral indices.

## 1. Statement

Use the compact heat setup of [the placement theorem](realization.md), on spaces \(\widetilde X,X\), with probability measures of full support and continuous strictly positive heat kernels. Suppose \(\pi:\widetilde X\to X\) is a continuous surjection preserving the probabilities by pushforward and intertwining all positive heat steps by pullback. Fix the complete finite band \(V\) of \(X\) through \(\Lambda\). Assume there is a real orthonormal eigenbasis of the larger space and an assignment of its indices to \(\mathbb N_0^n\) with uniformly bounded fibers and bounded displacement whenever a matrix entry
\[
                 \langle \phi_j,(f\circ\pi)\phi_k\rangle
\]
is nonzero for some \(f\in V\). One may use a Parseval eigenframe with finitely many labels per energy under the same displacement condition, including \(f=1\).

**Theorem D.** For each nondegenerate compact positive time interval, all conditions of [the January directed construction (C12)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) hold in \(n\) placement coordinates for \(V\) on \(X\). This includes a common stationary probability, irreducible commuting steps, the unital band isometry, both band actions, a strict complementary norm cutoff and agreement on all stationary measured words, with arbitrary nonempty compositions as gaps. The site likelihoods can be chosen as evaluations on \(X\). Any prescribed positive spacing is possible. The absolute edge log flux ratios can be made arbitrarily small at a cost in the jump bound.

The statement concerns an upper bound supplied by spectral locality. It does not assume that an arbitrary pre-existing directed realization can be factored by \(\pi\). In particular simply retaining the larger model could give spurious low eigenvalues.

## 2. Hybrid Hilbert space

Identify \(H=L^2(X)\) with its image under pullback in \(\widetilde H\). It reduces every heat step and every measured multiplication, by invariance and self-adjointness. Let \(T>\Lambda\). Retain the reducing heat space
\[
         \mathcal H_T=H_{\le T}\oplus\widetilde H_{>T}\ \supset H.
\]
Compress the pulled back multipliers to \(\mathcal H_T\). They are bounded self-adjoint operators \(M_i^{(T)}\) of norm at most the mark norms, with blank equal to the identity. Joint multiplicativity of the compressed operators on the extra directions is unnecessary. On \(H\) their restrictions are exactly the original multipliers, they preserve this subspace, and the constant belongs to it. Hence every word between constants agrees. Heat commutes with the compression projection. No commutation with multiplication is assumed.

Use a real orthonormal basis of \(H_{\le T}\) adapted to the measured band. Use the original high eigenvectors of \(\widetilde H\) at all higher energies. For a Parseval frame, thin the original frame within each energy as in [the frame implementation](realization2.md), preserving its identity resolution, with at most \(r_e(r_e+1)/2\) labels per energy of multiplicity \(r_e\), norms at most one, and without any new edges. Use the retained high labels in that case. The resulting analysis map \(U\) of \(\mathcal H_T\) satisfies \(U^*U=I\).

Low-low matrix entries of each compressed multiplier are ordinary triple integrals downstairs. The low heat sum is precisely the ordinary truncated heat kernel downstairs, since \(H_{\le T}\) contains **all** the lower eigenspaces there. It is uniformly positive on the times in the construction for all large \(T\) by uniform heat convergence. High-high matrix entries are ordinary ones upstairs. Each mixed entry is an upstairs matrix entry using one low vector written as a linear combination of the original labels at its own energy. Thus every mixed entry uses a high label adjacent to an original low label. Moreover the least energy of any participating low vector tends to infinity. Below any fixed energy there are finitely many original labels, and each has finitely many neighbors by bounded displacement and bounded fibers.

## 3. Positive implementation and the cutoff

Group the original grid into cubes with integer side larger than the edge displacement and larger than the coordinates of all original low labels. Shift all grouped high addresses by the vector of ones. Each high-to-high edge moves by at most one in sup norm, while every high neighbor of a low vector is at most two from the origin. The maximum number of labels per cell is finite for each choice of \(T\). The scalar carrier can therefore have fixed interaction radius two independent of \(T\), and centered norm strictly below \(e^{-s_1\Lambda}\) on the given interval \([s_0,s_1]\). Its required edge probabilities have a fixed positive lower bound.

We spell out the use of [(C14)–(C18)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) because there are two source spaces. Use \(a=s_0/2\). In (C14) the matrix for each mark is
\[
              U K_a^{(T)} M_i^{(T)} K_{s-a}^{(T)}U^* ,
\]
where \(K^{(T)}\) is heat restricted to \(\mathcal H_T\). Low coordinates are repeated at all carrier positions and each high coordinate sits at its assigned address. Low-low transfers multiply by the scalar transition, low-high and high-low by its two return vectors, and high-high by one. The return identity \(b_0 B^j a_0=1\) holds for every \(j\ge0\). Initial and terminal stationary contractions use \(\rho a_0=b_0 1=1\). Thus each finite high excursion has the exact scalar factor after contraction. The surviving matrix products insert \(U^*U\), proving (C15) for this system.

In (C16) take all quadrature nodes, low factors and observed functions from \(X\), with exactness on the finite list of low triples. Give independent sign coordinates to all low vectors touching the high part and all local high labels. The uniform lower bound on low kernels and the uniform upper bounds needed in that formula follow separately from heat convergence on \(X\) and on \(\widetilde X\). For each sender take \(\zeta_j=e^{-aE_j/2}\). In the first kernel the perturbation is bounded, before terminal weights, by the sum of
\(e^{-aE_j/2}(1+\|\phi_j\|_\infty)\)
over the boundary and high indices. Use the appropriate downstairs or upstairs eigenfunctions, normalized when necessary.

In the second kernel each term is bounded by a fixed constant times
\[
             e^{-aE_j/2}e^{-aE_k}(1+\|\phi_k\|_\infty)
\]
by the uniform multiplier bound. Both sums tend to zero by (RZ4), including after thinning, since both indices escape to infinite energy. The errors are relative \(o(1)\) on the required edges. Sign centering preserves the stationary laws. Sign orthogonality and quadrature cancel the sender weights in pairs and give the exact measured transfers. This verifies positivity, stationary word agreement and the same possible asymmetry control as in [the grid audit](review-realization.md).

No measured index is on the low boundary for large \(T\), which proves the two band identities exactly as in (C18). A high blank can act by the Gram projection of its energy, and so still commutes with its heat diagonal. The time dependence in the second kernel factors through the receiving frequency. On contracting the central blank in a two-step product the scalar factors on each such frequency are symmetric in the two times, as in [the frame implementation](realization2.md). Hence the site steps commute. The baseline is the product of the scalar carrier with the downstairs grid heat and independent sign refreshment. Its norm on the reducing complement is bounded by the larger of the scalar centered norm and the largest heat multiplier at an energy strictly above \(\Lambda\), using zero if absent. Both are uniformly strictly below the required curve \(e^{-s\Lambda}\) on the compact time interval. The relative perturbations have norm \(o(1)\) by Jensen in the stationary weights, so the gap persists. Choose one sufficiently large \(T\) and separate the finite labels per cell in finite cubes. No truncation is left in the measured word equality. This proves Theorem D.

## 4. Finite quotients and intrinsic dimension

For a free finite isometric action, functions downstairs are the invariant functions upstairs and the ordinary metric quotient has intertwining heat. The same operator statement holds for invariant heat on a compact orbit space by averaging the kernel over the group. If a finite separating band downstairs has \(e\) independent differentials somewhere and the assignment upstairs uses \(e\) coordinates, [the alternating lower bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) shows the dimension is exactly \(e\). This applies as well when the differential rank is achieved by the gradient algebra at fixed finite depth.

In particular on every finite left quotient \(\Gamma\backslash SU(2)\) the complete-band minimum for sufficiently high bands is three when the cometric is axisymmetric, and infinite for three distinct axes by [TR4](triaxial.md). There is no cyclicity condition on the finite group. For \(\Gamma\backslash(SU(2)\times S^1)\) the same conclusion is four or infinity according to [the axial test](axes.md), with the quotient lower argument of [the product extension](review-axes.md). These conclusions use the mixed positive-gap conditions of [the placement theorem](realization.md).

Flat compact manifolds finitely covered by a flat \(d\)-torus give a further immediate application. Every complete finite band lifts into a trigonometric band, so the Fourier indices give a \(d\)-dimensional assignment. Whenever the band reaches full local rank the directed minimum equals \(d\). This does not require a diagonal lattice, a known origin, or a Fourier basis descending to the quotient. The same descent principle applies to finite free isometric quotients of products of round spheres and flat tori, including actions that permute isometric factors, by [the January grid construction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md).
