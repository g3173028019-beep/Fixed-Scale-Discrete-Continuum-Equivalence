# Uniform letter noise, positive spectral decompositions and placement

Let \(f_1,\ldots,f_q\) be continuous nonnegative likelihoods summing to one. Uniform letter noise of strength \(\eta\) replaces them by
\[
               f_i^\eta=(1-\eta) f_i+\eta/q,\qquad 0\le\eta\le1.
\]
All statements below concern the stationary law of all words, including mixed positive gaps. At \(\eta=1\) the law is independent uniform letters. At every smaller strength the experiment without noise is recovered by linear combinations of the noisy marks and the unit. Thus its reached Hilbert space, energy blocks and nonidentity propagation algebra are unchanged. The subtlety is that the inverse linear combinations need not be probability values at hidden sites.

Use the bounded-degree and separated Euclidean comparisons of [RR–RW](review-realize.md). Unless otherwise indicated the continuum is a closed connected smooth heat manifold, the clocks range over a fixed compact interval of positive length in \((0,\infty)\), and the real reached energy multiplicities are uniformly bounded by \(b\). Assume full reach to simplify notation. More generally the proofs work on the reached space whenever its increasing low heat kernels converge uniformly to a strictly positive continuous kernel on the interval of half-times, with the heat summability and polynomial counting estimates used in RR. Separation implies full reach. We use \(M_i\) for multiplication by \(f_i\) and \(P_\lambda\) for the spectral projections. All matrix data on the reached space are intrinsic to the word law, by pairing propagated halves and using heat spectral calculus as in [RZ §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization.md).

**Conclusions by setting.** For ordinary heat with bounded multiplicities, §§2 and 4 show that every strictly positive noise below complete erasure has the same reversible feasibility verdict. Bounded degree is characterized by the one-step energy count, and Euclidean placement by polynomial growth of actual paths. With full measured gradient rank even the one-step count suffices for finite Euclidean dimension. Section 5 removes the multiplicity bound from the bounded-degree sufficiency. The spectral matrix formula of §1 also applies to more general smoothing clocks. Section 3 constructs strictly positive smooth observations on a connected smooth two-torus, with nonlocal smoothing clocks, giving any prescribed positive critical noise below one. Either answer at the critical amount itself can occur. Thus positivity alone cannot replace the propagation tests.

## 1. The exact critical amount of noise for bounded degree

Take any real orthonormal eigenbasis and let \(A_i\) be the matrices of \(M_i\). First require
\[
        \sup_\lambda \#\{\mu:P_\mu M_i P_\lambda\ne0
                                    \text{ for some }i\}<\infty .\tag{N1}
\]
At bounded multiplicity this means the union of the entry graphs has bounded degree in any such basis. For \(k\ge2\) define
\[
  h_k=\max_i\sup_{F,H}
          \big(-\operatorname{tr}(A_i[F]H)\big)_+,\qquad
                  h=\lim_{k\to\infty}h_k,\qquad
                  \eta_*=\frac{q h}{1+q h}.                       \tag{N2}
\]
Here \(F\) ranges over finite subsets of the basis, \(A_i[F]\) is the principal submatrix, and \(H\) is a real symmetric matrix on \(F\) of trace one, positive semidefinite on every principal set of size at most \(k\). The numbers decrease and are bounded under (N1). Indeed \(|H_{jl}|\le\sqrt{H_{jj}H_{ll}}\), so the uniform absolute row sums of \(A_i\) bound the traces.

**Theorem N.** If (N1) fails, no reversible bounded-degree comparison exists at any \(\eta<1\), even on any infinite set of distinct positive clocks. Under (N1) the infimum noise for reversible bounded degree is exactly \(\eta_*\). Specifically,

* for \(0\le\eta<\eta_*\) no such comparison exists even without concentration and even on an infinite set of clocks with no accumulation point inside the interval,
* for \(\eta_*<\eta<1\) one may prescribe the compact positive interval, use reversible positive semidefinite steps with a common bounded-degree support, and retain the concentration and optional spectral cutoff of [RR](review-realize.md). The site likelihoods can have a common positive floor.

The same threshold gives a closed-form **if and only if for a positive site floor**: for \(\eta>0\) it is possible precisely when \(\eta>\eta_*\). At \(\eta=0\) the version with a floor holds precisely when a small *negative* noise, meaning a small affine extrapolation away from uniform which still has nonnegative likelihoods, admits bounded-degree realization. Endpoint feasibility without a floor requires \(h_k=h\) for some finite \(k\). A bounded-incidence decomposition at this endpoint suffices. The infimum formula by itself makes no assertion of attainment. The parameter is independent of the chosen eigenbasis and of the prescribed compact interval.

The directed answer under the concentration assumption is different: (N1) suffices even at zero noise by [RM](realize.md), and is necessary by its rank argument. At a **finite** family of clocks there is no noise requirement for either realization by [RP](realize.md) and [RR](review-realize.md).

### 1.1. Necessity and the matrix cone

The known isometry for a reversible comparison has counting-coordinate rows \(u_x\), and \(A_i^\eta=\sum_x g_i(x)u_xu_x^*\) for its site likelihoods \(g_i(x)\ge0\). Each row meets at most \(D\) energies for a uniform \(D\) by one-jump interpolation at infinitely many distinct times, as in [RX §9.2](review-realize.md). Thus it has at most \(bD\) basis coordinates. Each projected row \(P_\lambda u_x\) and its product by an observed multiplication are spanned by the rows in a fixed ball about \(x\), by interpolation on these bounded energy supports. At each \(\lambda\) choose at most \(b\) projected rows spanning the space. Their images have a uniform bound on the number of energies. Since \(\eta<1\), (N1) follows for the original marks too.

Say a positive matrix has width \(k\) if it is a sum of rank-one positive matrices with at most \(k\) nonzero coordinates in each vector, allowing a countable sum converging in quadratic forms. The factorization above proves a common width bound for the \(A_i^\eta\). On a finite principal set the width-\(k\) cone is closed. In fact group the summands by their finite supports, with one positive semidefinite matrix per support. When the total matrix is bounded, so are their traces, giving closedness by compactness. Its dual cone consists exactly of the locally positive matrices used in (N2), without trace normalization. For \(k\ge2\) every nonzero such matrix has positive trace. Finite-dimensional separation proves that \(A_i+cI\) has width at most \(k\) on every finite principal set for every \(i\) precisely when \(c\ge h_k\), for \(c\ge0\).

This finite test also gives one countable width-\(k\) decomposition. Enumerate the coordinates by positive integers; extend each finite decomposition by zero and normalize its nonzero vectors to length one in \(\|v\|_w^2=\sum_j 2^{-j}|v_j|^2\), using the original squared lengths as measure weights. The total mass is uniformly bounded by the weighted trace. The set \(\{\|v\|_w\le1,\ |\operatorname{supp}v|\le k\}\) is compact metrizable in the coordinate topology by the coordinate bounds and closedness of both conditions. A weakly converging subsequence of these measures recovers all matrix entries, since each coordinate product is continuous and bounded. Group the limiting measure by its countably many possible finite supports. Each group gives a finite positive matrix on its support, hence a finite sum of squares there. Monotone convergence on quadratic forms of finite vectors and boundedness of the target give the operator identity. This proves countable sufficiency of the test.

For \(\eta<1\) set \(c=\eta/(q(1-\eta))\). The matrix \(A_i^\eta\) is \((1-\eta)(A_i+cI)\). The lower bound, including the condition on endpoint attainment, now follows.

### 1.2. Recovering bounded incidence at arbitrarily small diagonal cost

**Lemma N1.** If a real positive bounded matrix \(A\) has finite width and a bounded-degree entry graph, then for every \(\delta>0\) it admits a decomposition of \(A+\delta I\) by uniformly sparse real rows with a uniform bound also on the number of rows meeting any one column.

**Proof.** Write \(A=W^*W\) with at most \(k\) coordinates per row. For the matrix \(U\) of entrywise absolute values of \(W\),
\[
                  \|U\|^2\le k\|A\| .
\]
Indeed the square of each row applied to a vector is bounded by \(k\) times the sum of its squared terms, and each column has squared norm \(A_{jj}\). Put \(C=U^*U\), so \(C_{jl}\) measures the sum of the absolute contributions to a pair. In particular \(\|C\|\le k\|A\|\).

Choose a large integer \(m\), and decreasing thresholds \(\tau_1>\cdots>\tau_{m+1}>0\) to be specified. Let \(G_r\) contain all off-diagonal edges of \(A\) and all pairs with \(C_{jl}\ge\tau_r\). Its degree is bounded by \(\deg(A)+\|C\|^2/\tau_r^2\), since each row of \(C\) has bounded squared norm. In each row of \(W\) separate its support into the connected components of the **induced** \(G_r\) graph on that support. Replace it by one row per component, keeping the entries unchanged there. The new Gram \(A_r\) agrees with \(A\) on the diagonal and on \(G_r\). It is supported in the graph power \(G_r^k\), of some finite degree \(B_r\) bounded in terms of the preceding degree and \(k\). Every error satisfies \(|(A_r-A)_{jl}|\le C_{jl}\). In addition \(A_r\) admits a bounded-incidence decomposition. Group all split rows by their identical supports and diagonalize each resulting positive matrix there. A given column can occur in only boundedly many such supports, all of size at most \(k\) in its fixed finite neighborhood.

The error outside \(G_r\) with \(C_{jl}<\tau_{r+1}\) has absolute row sums at most \(B_r\tau_{r+1}\). Choose the thresholds successively to make this \(<\delta/4\), starting for example with \(\tau_1=1+\|C\|\). The other errors can occur only for \(\tau_{r+1}\le C_{jl}<\tau_r\). These bands are disjoint as \(r\) varies. Hence for \(A'=\frac1m\sum_{r=1}^m A_r\),
\[
                    \big\|\,|A'-A|\,\big\|
                          \le \delta/4+\|C\|/m<\delta/2
\]
once \(m\) is sufficiently large. In the norm on the left the bars are entrywise. Disjointness bounds the sum of the band errors entrywise by \(C\), whose operator norm is controlled even if individual absolute row sums are unbounded.

Let \(E=A-A'\), a symmetric zero-diagonal matrix of bounded degree. Choose a strictly positive square summable vector \(v\) and put \(u=(I-|E|/\delta)^{-1}v\). The convergent positive series gives \(|E|u\le\delta u\). For every pair \(j<l\) with \(E_{jl}\ne0\), take the vector
\[
          \sqrt{|E_{jl}|}\left(
             \sqrt{u_l/u_j}\,e_j+
             \operatorname{sgn}(E_{jl})\sqrt{u_j/u_l}\,e_l\right).
\]
Its outer product has the required off-diagonal and the diagonal expenses sum to at most \(\delta\) per coordinate. Fill the remaining diagonal by singleton vectors. This represents \(E+\delta I\) at bounded incidence. Adding the finite mixture for \(A'\) proves the lemma.

### 1.3. Completing the threshold proof

For \(c>h\), choose a finite \(k\) with \(h_k<c\). Apply Lemma N1 to each \(A_i+h_k I\), with cost \(c-h_k\). After rescaling, the decompositions of all \(A_i^\eta\) have precisely the hypothesis (RW1) of [RW §12](review-realize.md). Their sum is still the identity. This gives the required common reversible model. For a positive floor, first realize a strictly smaller noise above threshold, then add the remaining independent uniform noise at the sites. In the reverse direction, subtract a sufficiently small common \(\delta\) from the site probabilities and divide by \(1-q\delta\). Since the word comparison is multilinear and includes the unit, this realizes the smaller noise
\[
                            \eta'=\frac{\eta-q\delta}{1-q\delta}.
\]
For \(\eta>0\) take \(q\delta<\eta\). This proves the assertion about the floor. At zero the same argument gives the stated extrapolation condition, and a positive site floor forces positive original minima by [RR §2.1](review-realize.md). The infimum is independent of interval and eigenbasis by the necessity and sufficiency just proved. Alternatively a change of basis inside multiplicity at most \(b\) multiplies the width bound by at most \(b\) in either direction.

## 2. Euclidean placement has no positive threshold at bounded multiplicity

Write \(D_\lambda(m)\) for the number of distinct final energies reached nontrivially from \(P_\lambda\) by a product of at most \(m\) original mark multiplications, with a spectral projection at every cut, including endpoints. Count the starting energy. Put \(D(m)=\sup_\lambda D_\lambda(m)\). Products of nonzero arrows can be zero, so this is not necessarily the volume of the ordinary energy graph. The number is unchanged by noise of strength less than one since the linear spans of the projections and the elementary marked arrows, including the blank, agree.

**Theorem NE.** In the bounded-multiplicity class above, the following assertions are equivalent.

1. \(D(m)\) is bounded by a polynomial.
2. For every \(0<\eta<1\) the noisy experiment has a common reversible realization in some finite separated Euclidean dimension, at any fixed positive separation and with uniformly bounded jumps on the chosen interval.
3. At some \(0\le\eta<1\) the experiment has a finite-dimensional separated stationary directed realization with \(\log N_\pi(e^{-u})=o(u)\).
4. At some \(0\le\eta<1\) it has a finite-dimensional separated reversible realization, with no concentration hypothesis.

For infinite reach put \(\rho=\limsup_{m\to\infty}\log D(m)/\log m\) when (1) holds. At every strictly positive noise less than one, both minimum dimensions in (3) and (4) are between \(\rho\) and \(\lfloor\rho\rfloor+1\), so the two are exactly \(\lceil\rho\rceil\) when \(\rho\) is nonintegral. The upper bounds include a common positive floor on the likelihoods, continuity of each transition, all positive Rényi orders, positive semidefinite steps and the optional full heat-energy cutoff as in RR. They hold at zero noise as well **if the original likelihoods are strictly positive**. The rooted summability lower bound of [C](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_cost.md) can decide the integer endpoint on the reversible side. The example [RX](review-realize.md) prevents removing the positivity qualification from (2) at zero noise.

### 2.1. Lower bounds

The directed bound \(D(m)\le b V(2m+2)\) uses the signed alternating cut of [RZ §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization.md), where \(V\) counts the largest jump ball. Its argument needs the specified mark multiplications, the cyclic vector and signed lists with positive endpoints. It does not require these likelihoods to be eigenfunctions. By packing this gives the lower bound for (3).

In a reversible model the row projections to an initial energy have the local span property of §1.1. Choose at most \(b\) such projections spanning that energy. Each further mark and output projection costs a fixed additional radius by interpolation on the bounded row supports, with the same argument on each term in a span. Every reached final energy therefore contributes a nonzero vector to the row span of the union of those \(b\) balls of radius \(C(1+m)\). Distinct outputs are orthogonal, giving \(D(m)\le b V(C(1+m))\) and the lower bound in (4). For a finite reached space the finite-dimensional case of the construction below is immediate from finite cubature and uniform positive kernels on the reached space, or from the same argument with a finite core.

### 2.2. Localizing positive matrices

By the linear splitting theorem [RS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-realization.md), the energy blocks have real orthonormal bases whose ordinary joint entry graph \(\Gamma\) has uniform ball count at most \(bD(\lceil C_b m\rceil)\) for a fixed \(C_b\). Thus its upper growth exponent is at most \(\rho\). It is connected by cyclicity, using simplicity of the constant: different components are reducing and only one contains the constant basis vector. Use this basis in the sequel.

Here is a direct localized strengthening of Lemma N1 for polynomial graph growth. Given any \(\delta>0\), all \(A_i+\delta I\) have positive factorizations of bounded incidence, with each row supported in a fixed-radius ball in \(\Gamma\). For a vertex \(v\), take the nonnegative vector \(\xi_v\) proportional to
\[
               \exp(-a d_\Gamma(v,z)){\bf1}_{d_\Gamma(v,z)\le L}
\]
on the vertex set, normalized in \(\ell^2\). Adjacent vectors can be made uniformly close, first taking \(a>0\) small and then \(L\) large. Before truncation the coordinate ratios on neighbors are between \(e^{-a}\) and \(e^a\); uniform polynomial growth makes the omitted squared norm arbitrarily small, and the retained norm is at least one. With \(C_z\) the diagonal matrices of the \(z\)-coordinates of these vectors, the positive matrix
\[
                         A_i'=\sum_z C_z A_i C_z
\]
has the original diagonal and multiplies each other entry by the corresponding overlap. It is a sum of matrices on uniformly bounded balls. The absolute row sums of the error are smaller than \(\delta\) by bounded degree, so pair and singleton corrections as in §1.2 give the result with the same locality. After rescaling use this for the desired positive noise. For strictly positive marks at zero noise, first subtract a small positive scalar from each \(A_i\). For the site floor leave room for a final independent uniform noise as in §1.3.

### 2.3. Recovering the sharp upper integer

The rows just constructed give a letter isometry \(J\) into counting slots, with \(J^*D_i J=M_{f_i^\eta}\) and diagonal letter projections \(D_i\). Assign each slot to one of its incident basis labels. The assignment has bounded fibers. Two slots sharing a basis label have bounded \(\Gamma\)-distance between their assigned labels. Use the auxiliary space and head of [RW and RY](review-realize.md): \(\Phi_j=J\phi_j\), \(W_1\) is spanned by \(D_i\Phi_j\) for \(E_j<R\), and
\[
                       T_s=\sum_{E_j\ge R}e^{-sE_j}\Phi_j\Phi_j^*
\]
at the listed half-times. Include in a finite core all slots meeting any \(E_j<R\), and change orthonormal basis there within each letter to put \(W_1\) first. This core has polynomial size in \(R\). The tail has norm exponentially small in \(R\). More importantly, **the sum of absolute values of all its entries** is at most \(R^C e^{-cR}\) uniformly in the half-time interval. Before changing basis each \(\Phi_j\) has bounded support and norm one. Sum the resulting \(\ell^1\) matrix bounds by the heat trace. The finite change of basis only costs a polynomial factor.

Fix an integer \(n>\rho\), choosing a growth power strictly between \(\rho\) and \(n\). On the slot graph before the finite basis change join all pairs sharing a label and, if necessary, edges between slots over equal or adjacent assigned labels in a bounded graph power to ensure connectedness. Every original basis coordinate occurs in some slot since \(J\) is isometric, so the assignment is coarsely onto. The slot graph has uniform growth bounded by the chosen power. Regard core labels as singleton cells at every point of \(\mathbb Z^n\). For each noncore type of graph distance \(h\) from the core, use the aligned dyadic cubes of side between \(h/2\) and \(h\) on this lattice. Two copies interact only for adjacent types and intersecting cells. The proof of [S §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) and [PA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/placement_anchored.md) puts these copies at integer positions with bounded occupancy, within \(5h\) of each point of their cells and with bounded displacements on the interacting pairs. The displacement can be bounded **independently of the core** by PA's real correction of Lipschitz constant one followed by rounding. The occupancy bound can depend on the core. For a fixed type only \(O_n(1)\) of its cells can occur at one location by their side and distance bounds. New edges due to the basis change are internal to the core or join the core to height one, where these same conclusions hold.

Use the normalized-cell compression of [RR §6](review-realize.md) with this assignment. Choose the reversible lattice baseline of [O1 §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/orders_replication.md) with arbitrarily small norm off constants, geometric mass tails and a positive symmetric counting floor on the bounded displacements. All these parameters are independent of \(R\). Realize the letter-respecting head at each location by RR §7, with an independent sign on each nonhead slot, supported on its letter and divided by the square root of that letter's mean. The conditional sup bounds are polynomial in \(R\) **per slot**, irrespective of their number. At each pair of locations the total absolute signed error before these sup factors is bounded by a constant times the total absolute sum of the entries of \(T_s\). This uses the uniform bound for copies of any fixed type and the normalized-cell coefficient at most one. Hence RR §8's positivity proof applies even if total occupancy depends badly on the chosen core.

The replicated isometry preserves all letters of the auxiliary system. The resulting half-steps restrict to its heat and can be squared as in RR. Finite outcome separation, continuity and the spectral bound follow there. This gives \(n=\lfloor\rho\rfloor+1\), the remaining implications and all claims of NE.

## 3. Arbitrarily prescribed positive thresholds for smooth compact kernels

We next isolate exactly what positivity alone can do for bounded degree. This section uses self-adjoint smoothing kernels on a connected smooth compact space, with **nonlocal** spectral generator. They are Markov at the observed positive times and all their sums. No claim about the ordinary Riemannian Laplacian or positivity at arbitrarily short times is made.

**Theorem NP.** Fix any \(0<\eta_0<1\) and \(s_0>0\). There is a finite strictly positive smooth probability alphabet on the ordinary smooth manifold \(\mathbb T^2\), with normalized volume and a cyclic simple-spectrum family \(K_s=e^{-sL}\) of smooth kernels strictly positive for \(s\ge s_0/2\), such that for every compact interval of positive length in \([s_0,\infty)\):

* a concentrated directed bounded-degree model with positive site floor exists at every noise \(0\le\eta\le1\),
* a reversible bounded-degree model exists **exactly for \(\eta\ge\eta_0\)**, and one can then impose the concentration and cutoff conclusions of RR,
* a positive site floor under reversibility is possible exactly for \(\eta>\eta_0\).

The limiting case \(\eta=1\) needs only a one-site law if no spectral embedding is requested. At all smaller \(\eta\), the nontrivial statements hold for the full reached system. A product with auxiliary smooth compact factors is unnecessary. The example has both a smooth observation and a smooth compact underlying space, even though the sign constraints causing the threshold originate in sparse finite matrices.

### 3.1. A family of matrices

We first construct a fixed integer \(\Delta\), a constant \(\kappa>0\), and finite simple connected graphs with girth tending to infinity, degrees at most \(\Delta\), average degree tending to \(\Delta\), and signed adjacency matrices \(S_N\) satisfying
\[
                              S_N\ge -(1-\kappa)\Delta I .       \tag{N3}
\]
Here each edge has a sign \(\epsilon_e=\pm1\). We include the argument to avoid any spectral assumptions on a special graph family.

Take a uniform pairing of \(\Delta n\) labeled half-edges, \(\Delta\) at each of \(n\) vertices, with \(\Delta\) large and even. Choose independent uniform signs on edges. For a set of \(k\) vertices and signs \(\sigma_j\) on that set, call an internal edge favorable when \(\epsilon_{jl}\sigma_j\sigma_l=-1\). Fix \(a=1/100\). With probability tending to one as \(n\to\infty\), simultaneously for all nonempty such choices,
\[
   \#\{\text{edges leaving the set}\}
        +2\#\{\text{unfavorable internal edges}\}\ \ge\ a\Delta k. \tag{N4}
\]
Indeed failure leaves at least \((1-a)\Delta k/2\) favorable internal pairs. For \(k/n\le1/100\), choose \(l=\lfloor(1-a)\Delta k/2\rfloor\) and bound the probability of even \(l\) internal pairs by
\[
            \binom{\Delta k}{2l}
           \frac{(2l-1)!!}{(\Delta n-1)(\Delta n-3)\cdots(\Delta n-2l+1)}
          \ \le\ 2^{\Delta k}\left(\frac{2k}{n}\right)^l .
\]
There are at most \((2en/k)^k\) choices of the set and its signs. Since \(l\ge0.48\Delta k\) for \(\Delta\ge100\), for sufficiently large fixed \(\Delta\) the product is at most \((k/n)^{2k}\) uniformly on this range. The sum tends to zero by splitting at \(k=\sqrt n\). For \(k/n>1/100\), condition on the pairing. The number of favorable edges is bounded stochastically by a binomial with \(\Delta k/2\) independent fair trials. The probability of at least a fraction \(1-a\) favorable is at most \(\exp(-c\Delta k)\) for an absolute \(c>0\), by the elementary binomial exponential bound. The union over at most \(3^n\) choices tends to zero for sufficiently large \(\Delta\). This proves (N4), counting loops by their two incident half-edges.

For a real vector \(x\) apply (N4) to the sets \(\{|x_j|^2>t\}\) with their coordinate signs and integrate in \(t\ge0\). On an edge the integral on the left is the absolute difference of squared moduli in the favorable case and the sum of squared moduli in the unfavorable case. Either is at most \(|x_j+\epsilon_{jl}x_l|(|x_j|+|x_l|)\). Cauchy–Schwarz and regularity give
\[
           a\Delta \|x\|^2
              \le\left(\sum_e |x_j+\epsilon_e x_l|^2\right)^{1/2}
                         (2\Delta)^{1/2}\|x\|.
\]
The first square is the form of \(\Delta I+S\), taking a loop twice on the signed diagonal. This proves (N3) with \(\kappa=a^2/2\), also on every principal submatrix.

For each fixed girth target \(g\), the expected number of cycles of lengths below \(g\) is bounded independently of large \(n\). For length \(j\) there are at most \(n^j\Delta^{2j}\) choices of vertices and ordered incident half-edges, each requiring \(j\) prescribed pairs with probability at most \((\Delta n-2j)^{-j}\). This includes loops and doubled edges at lengths one and two. Choose \(n\) so large that (N4) holds and at most \(o(n)\) vertices are on these cycles, for instance by requiring fewer than \(\sqrt n\) cycles for each fixed \(g\). Delete those vertices, retaining a simple graph of girth at least \(g\) and average degree arbitrarily near \(\Delta\). One connected component has at least that average. Let \(g\to\infty\) to obtain the claimed sequence.

### 3.2. Finite local tests see the unsigned degree

For any fixed \(k\ge2\) and \(0<\rho<1\), all sufficiently late graphs admit a symmetric matrix \(H\) with unit diagonal, entries \(-\rho\epsilon_e\) on edges and every principal submatrix on at most \(k\) indices positive semidefinite. Indeed choose an integer \(l\) large enough that
\[
                     k\rho^{l+1}<(1-\rho^2)/(2+2\Delta).
\]
For distances through \(l\) take the product of \(-\rho\epsilon_e\) on the unique shortest path, using zero for larger distances. For a given set of at most \(k\) vertices, the union of these short paths is a forest once the girth exceeds \(k^2 l+2l\). On that forest take root variables of variance one, and child variables given by their parent times \(-\rho\epsilon_e\) plus independent noise of variance \(1-\rho^2\). The covariance is the indicated path product on every pair in a component and zero between components. Its inverse has norm at most \((1+\sqrt{\Delta})^2/(1-\rho^2)\) by subtracting the scaled parent at every child, since the parent-copy map has norm at most \(\sqrt\Delta\). Thus the covariance and its principal restrictions have the corresponding uniform positive lower bound. Setting the remaining long correlations to zero costs at most \(k\rho^{l+1}\) in operator norm. This proves the local test.

Consequently for matrices
\[
                 A_N=a_0 I+\gamma S_N+\operatorname{diag}(\xi_{Nj}),
                      \qquad \gamma>0,\quad
                            0<\xi_{Nj}\le\epsilon_N\longrightarrow0,
                                                                    \tag{N5}
\]
any common finite width for \(A_N+cI\) requires \(a_0+c\ge\gamma\Delta\). Pair the above witness divided by the vertex count with \(A_N+cI\), let \(N\to\infty\) and then \(\rho\uparrow1\). Conversely at or above that value ordinary diagonal dominance gives a width-two decomposition with bounded incidence. The spectral positivity threshold is strictly smaller by (N3).

### 3.3. Embedding the blocks in multiplication by a smooth function

Choose the alphabet size \(q\) large enough that
\[
                \delta=\frac{\eta_0}{q(1-\eta_0)}<\kappa/8 .
\]
In (N5) set \(\gamma\Delta=2\delta/\kappa<1/4\), \(a_0=\gamma\Delta-\delta\). The eigenvalues of \(A_N\) lie in \([\delta,1/2]\) if \(0<\epsilon_N<\delta/4\), by (N3) and the ordinary degree bound. Write them, with multiplicity, as \(\lambda_{Nj}\). For instance all the \(\xi_{Nj}\) may be the same positive number tending to zero within a given block.

On \(\mathbb T^2\) with coordinates \((x,y)\), take
\[
                 f=f_1=\tfrac12+(\tfrac12-\delta/2)\cos x,\qquad
                 f_i=(1-f)/(q-1)\quad (2\le i\le q).
\]
All the letters are strictly positive. The following smooth orthonormal basis of the torus makes the multiplication matrix sparse in a particular way.

1. In the subspace independent of \(y\), keep the ordinary cosine sequence (including the constant) and the sine sequence. Multiplication by \(f\) is tridiagonal separately on each.
2. Assign the countably many nonconstant members of a real Fourier basis in \(y\) bijectively to the pairs \((N,j)\). On the copy of \(L^2(dx/(2\pi))\) for this member, take a small interval inside \((0,\pi)\) on which \(f(x)\) runs between \(\lambda_{Nj}-r_N\) and \(\lambda_{Nj}+r_N\). Use the same radius for all \(j\) of the block, with
\[
                     0<r_N<\min(\delta/4,\ \min_j\xi_{Nj}/4).
\]
On this interval take the coordinate \(z=(f(x)-\lambda_{Nj})/r_N\). Choose an even \(C^\infty\) function \(w\) on \([-1,1]\), positive inside, flat at the endpoints and normalized by \(\int w^2=1\); for instance normalize \(\exp(-1/(1-z^2))\). Use the basis
\[
                 (2\pi |z'(x)|)^{1/2} w(z(x)) P_l(z(x)),
                                      \qquad l=0,1,\ldots ,
\]
extended by zero. Here the \(P_l\) are the orthonormal polynomials for \(w^2 dz\) with positive leading terms. Change of variables and density of polynomials prove completeness on the interval. On each of the remaining subintervals of \((0,\pi)\) and the interval \((\pi,2\pi)\) use the same procedure, rescaling the range of \(f\) to \((-1,1)\) on each. Flatness gives smoothness across endpoints, including where \(z'\) has a simple zero, by the explicit exponential decay. Thus these functions times the assigned \(y\)-mode form a smooth orthonormal basis on that whole copy.
3. On the selected small intervals of one block, multiplication is \(\operatorname{diag}(\lambda_{Nj})\otimes I+r_N I\otimes J\), where \(J\) is the real tridiagonal matrix of multiplication by \(z\) in the common polynomial basis. Its diagonal vanishes by parity, its off-diagonals are positive by leading coefficients, and \(\|J\|\le1\). Apply a fixed orthogonal change of the \(j\)-coordinate at every \(l\) to get
\[
                               A_N\otimes I+r_N I\otimes J .      \tag{N6}
\]
All these changes are finite in each vector and preserve smoothness. On the remaining intervals the tridiagonal matrices have nonzero successive off-diagonals as well.

This prebasis gives a direct sum of uniformly bounded-degree matrices. The cosine chain is cyclic for polynomials in \(f\), but at present the other components are invisible from the constant. To obtain the **heat eigenbasis**, choose one vertex in each of the other connected components of the multiplication graph. There are countably many, including one for each (N6), since each \(S_N\) is connected and the Jacobi off-diagonals do not vanish. Pair these chosen vectors with distinct nonconstant cosine vectors and replace each pair by its orthonormal sum and difference divided by \(\sqrt2\). Leave all other vectors as they were. The resulting spectral matrix of multiplication has bounded degree, since a change with at most two entries in each row and column increases the degree at most by a fixed factor. Denote the real smooth orthonormal basis by \(1,\psi_1,\psi_2,\ldots\).

### 3.4. The time family, access and the exact threshold

Give the nonconstant basis vectors distinct strictly increasing energies \(E_j\ge j^2\), sufficiently large that
\[
           e^{-s_0 E_j/2}\|\psi_j\|_\infty^2\le 2^{-j-2},
       \qquad
            1+\|\psi_j\|_{C^j}\le e^{E_j/j}\quad(j\ge1).
\]
Use \(L1=0,\ L\psi_j=E_j\psi_j\). For every \(s>0\) the kernel of \(e^{-sL}\) converges smoothly by the second bound and \(E_j\ge j^2\). For \(s\ge s_0/2\) it is at least \(3/4\) by the first bound. Constants are fixed and volume is stationary. The elementary heat properties used by RM and RW thus hold on the required times and their half-times, including polynomial counting and uniform tails. This construction makes no use of an identification with the Laplace operator of a Riemannian metric.

The reached space is full. It contains all cosines by taking polynomials of \(f\). Each paired cosine has nonzero projections to both rotated eigenvectors and spectral projections preserve the reached space. Hence each chosen component vertex of the prebasis is reached. Apply multiplication by \(f\) and individual projections successively along edges of each component to reach all its other vertices, which are unrotated eigenvectors. This remains true at every \(\eta<1\) and at any given positive observed clock by self-adjointness and injectivity.

Bounded multiplicity is now one and (N1) holds, so RM gives the directed assertion. For any reversible realization on infinitely many clocks a finite-width decomposition of \(M_f+cI\) is necessary by §1.1, where \(c=\eta/(q(1-\eta))\). Undoing the pair rotations costs at most a factor two in width. Restrict to the \(l=0\) coordinates in (N6) to get the same uniform finite width on \(A_N+cI\). Thus \(c\ge\gamma\Delta-a_0=\delta\) by §3.2.

Conversely for \(c\ge\delta\) the matrices (N6) after adding \(cI\) are diagonally dominant, including their two Jacobi neighbors, since \(2r_N<\min_j\xi_{Nj}\). The complement \(I-M_f\) on these blocks is already diagonally dominant by \(2\gamma\Delta<1/2\) and the small perturbations. All remaining chains are tridiagonal positive definite, both for \(f\) and its complement. Such a matrix has a width-two bounded-incidence factorization by successive Cholesky elimination: all finite leading minors are positive and the bidiagonal factors agree on overlapping prefixes. Adding a nonnegative scalar and positive rescaling preserve these assertions. Thus all noisy likelihoods have bounded-width bounded-incidence factorizations on the prebasis. Restoring the pair rotations changes both bounds by at most a factor two. RW gives the asserted reversible model at and above \(\eta_0\). The floor assertion follows by §1.3, including its failure at equality because removing a positive site floor would lower the noise strictly below threshold.

We have an exact positive threshold with smooth, already strictly positive likelihoods. The obstruction for this family lies in how multiplication couples the eigenspaces of the chosen propagation. On an ordinary flat torus with finite Fourier likelihoods this phenomenon cannot occur by [RY](review-realize.md) after any positive noise.

### 3.5. Thresholds need not be attained

**Theorem NQ.** In the same smooth compact kernel class, for every \(0\le\eta_0<1\) one can instead make the reversible feasibility interval \((\eta_0,1]\). This includes strictly positive original likelihoods, even at \(\eta_0=0\).

Choose \(q\) with \(d_0=\eta_0/(q(1-\eta_0))<\kappa/16\), and now fix \(\gamma\Delta=1/4\), \(a_0=1/4-d_0\). In (N5) replace the positive perturbations by \(-\epsilon_N I\), \(0<\epsilon_N<\kappa/32\), \(\epsilon_N\downarrow0\). The spectra still lie in the fixed interval \([\kappa/8,1/2]\), by (N3). For each \(N\) take \(\rho_N<1\) so close to one that \(\gamma\Delta(1-\rho_N)<\epsilon_N/4\). Choose the graph of sufficiently large girth for the witness of §3.2 with \(k=N+2,\rho=\rho_N\), and average degree \(\overline d_N\) so close to \(\Delta\) that \(\gamma(\Delta-\overline d_N)<\epsilon_N/4\). At \(c=d_0\) the normalized pairing on this block is
\[
                     a_0-\epsilon_N+c-\gamma\rho_N\overline d_N
                             <-\epsilon_N/2.
\]
This excludes every finite width at the threshold and below. In §3.3 use the cosine with range \([\kappa/16,1-\kappa/16]\) and radii \(0<r_N<\min(\epsilon_N/4,\kappa/32)\). All constructions and access arguments carry over.

For \(c>d_0\) the matrices (N6) plus \(c I\) are diagonally dominant on every sufficiently late block, including its two Jacobi neighbors. The finitely many earlier blocks are each infinite in the Jacobi direction, but there is a bounded-incidence factorization on their union too. Return on each of these finitely many blocks to the eigenbasis of its finite matrix in the first factor of (N6). Each resulting chain is a positive tridiagonal matrix as in §3.4. Returning to the original block basis costs at most the largest of the finitely many block sizes in both incidences. The complement is diagonally dominant throughout (N6). Thus RW gives the reversible realization above threshold and independent uniform noise gives a site floor there. The directed conclusions are unchanged. This proves NQ.

In particular two experiments can have identical critical amount \(\eta_*\) and different answers at that amount. For NQ each finite \(h_k\) is strictly larger than \(h\) by the chosen witnesses, while for NP width two on the prebasis and bounded incidence after the pair rotations attain the threshold.

## 4. Ordinary smooth heat forces zero threshold under bounded energy degree

The distinction between a differential heat generator and the smooth spectral kernels of §3 is decisive. An elementary count of differential words produces the uniform subexponential growth needed by the positive localization argument. No analyticity, immersion or full gradient rank is needed.

**Lemma ND.** On a compact smooth \(d\)-manifold without boundary let \(D_1,\ldots,D_l\) be a fixed finite family of scalar smooth differential operators, of orders at most \(a\). The real span of their words of length at most \(m\), including the identity, has dimension at most
\[
                        \exp\big(C(1+m)^{d/(d+1)}\big).           \tag{N7}
\]
The same argument applies in finite-rank bundles after local trivialization.

**Proof.** Work in a finite chart cover. On one chart let \(g_1,\ldots,g_p\) list the finitely many coefficient functions of the original operators, including entries for a bundle. Expand each product by the product rule, moving all derivatives to the right. Every summand is a final partial derivative \(\partial^\beta\), \(|\beta|\le am\), times a commutative monomial in \(\partial^\alpha g_i\). It has at most \(m\) coefficient factors counted with multiplicity, and the sum of their derivative orders is at most \(am\): each derivative expended on a coefficient originated in one original factor. Thus the monomial has cost at most \((a+1)m\) at cost \(1+|\alpha|\) per factor. The number of formal variables of cost \(j\) is at most \(C j^{d-1}\). For \(0<t\le1\) the log of the count of monomials through cost \(M\) is bounded by
\[
                     tM+C\sum_{k,j\ge1} j^{d-1} e^{-tjk}/k
                      \le tM+C't^{-d},
\]
since \(\sum_j j^{d-1}e^{-u j}\le C_d u^{-d}\) for all \(u>0\). Choose \(t=(1+M)^{-1/(d+1)}\). The polynomial number of final derivative indices, the fixed number of matrix positions and the finite chart cover can be absorbed into (N7). Global operators are determined by these local expressions. This proves ND.

**Theorem NHt.** For ordinary smooth heat of bounded reached multiplicity in the setting of §1, the following are equivalent:

* the one-step energy count (N1) is finite,
* there is a concentrated stationary directed bounded-degree model at some noise \(\eta<1\) on an interval,
* there is a reversible bounded-degree model at some \(\eta<1\) on an infinite set of distinct positive clocks,
* for **every** \(0<\eta<1\) and every compact positive interval there is a reversible bounded-degree model with positive site floor, the concentration of RW and its cutoff conclusion.

If the original likelihoods are strictly positive, the last assertion includes \(\eta=0\). Thus within this class the only possible thresholds are zero and complete erasure. At zero noise with nonnegative marks the exact boundary can still fail by [RX](review-realize.md).

**Proof.** Under (N1), applying each mark to the constant gives a finite sum of ordinary heat eigenfunctions, hence the marks are smooth. Let the uniform count including the diagonal be \(B\). To realize any given output projection after a multiplication on a specified input energy, interpolate its indicator by a polynomial in \(L\) of degree at most \(B-1\) on the possible output energies. This interpolation holds on the whole input space. Every projected word of length \(m\) is therefore the restriction of a linear combination of words in \(L,M_i\) of length at most \(Bm\). Distinct nonzero output energies give linearly independent operators on that input. Applying ND yields the uniform estimate
\[
                     D(m)\le \exp\big(C(1+m)^{d/(d+1)}\big).      \tag{N8}
\]
The same estimate holds for the entire operator span at each fixed input, regardless of input multiplicity.

At bounded multiplicity, [RS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-realization.md) now gives an eigenbasis entry graph of uniform subexponential ball growth. Section 2.2 uses polynomial growth only to control the tails of \(\exp(-a d_\Gamma)\) for each fixed \(a>0\). It works unchanged with (N8). Consequently every \(\delta>0\) gives uniformly bounded incidence factorizations of \(A_i+\delta I\), and RW applies. A positive site floor is obtained by leaving a smaller noise as in §1.3, or by first subtracting a small constant from the original positive likelihoods when \(\eta=0\). The two necessity statements follow respectively from RM's alternating cut and §1.1. This proves NHt.

**When a full gradient chart is present**, (N8) improves to \(D(m)\le C(1+m)^{2d-1}\) by the coefficient-field proof of [V §§2–4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_valence.md). Its extension to the present likelihoods uses (N1) from the constant to obtain smooth finite spectral sums, the double commutator for the gradient algebra, and the same projected interpolation on each input. On full reach the local packets of that proof are unrestricted. The proof of the coefficient-field bound uses the locally algebraic cometric, its ordinary Laplace–Beltrami first-order coefficients and the finite original alphabet, without requiring the latter to be an eigenbasis. Thus in this case (N1) gives finite Euclidean placement at every positive noise by NE. A separating tuple has full rank somewhere by the local constant-rank theorem. For partial rank, the subexponential estimate alone does not imply polynomial growth.

For example on an ordinary circle take four likelihoods \(1/4\pm\epsilon e^{\cos x}\) and \(1/4\pm\epsilon\sin x\) with \(0<\epsilon<1/(4e)\). The tuple is separating and strictly positive, but the first mark already sends the constant into infinitely many energies. Indeed the Laurent series of \(\exp((z+z^{-1})/2)\) has a strictly positive coefficient of every integral power of \(z\). Consequently no noise short of full erasure gives a reversible bounded-degree realization for infinitely many clocks. This example fails (N1) directly. The smoothing example NP passes (N1) and instead fails the positive matrix test below its prescribed threshold.

## 5. Ordinary heat at arbitrary multiplicity

**Theorem NM.** Remove the bound on energy multiplicities. Under (N1) on ordinary smooth heat, reversible bounded degree still holds for every \(0<\eta<1\), with a positive site floor, continuity in time, the polynomial mass-cover estimate \(N_\pi(e^{-u})\le C(1+u)^C\) and the spectral cutoff of RR. Strictly positive original likelihoods allow \(\eta=0\). Here (N1) remains a sufficient condition. Its necessity in §1 used bounded multiplicity.

The main issues are that a single spectral block may contain a dense matrix of growing size, and formal walks between energy labels may grow exponentially although actual nonzero products obey (N8). We give two steps which address them separately.

### 5.1. Normalizing a local resolution at subexponential growth

Use a countable orthogonal decomposition into finite-dimensional blocks \(H_x\), and a fixed finite tuple of positive effects \(A_i\) with sum the identity. Assume the graph of nonzero blocks has degree bounded by a constant. Write \(D(m)\) for the maximal number of actual endpoints of nonzero block products through length \(m\), where adjoints are included. Suppose
\[
                          D(m)\le C e^{C(1+m)^\alpha},
                                   \qquad 0\le\alpha<1.            \tag{N9}
\]
For every \(\epsilon>0\) there are block-diagonal operators \(V_s\) such that
\[
             \sum_s V_s^*V_s=I,\qquad
             \left\|\sum_s V_s^* A_i V_s-A_i\right\|<\epsilon .
                                                                    \tag{N10}
\]
Each \(V_s\) meets only boundedly many blocks, and each block occurs in boundedly many \(V_s\). The uniform bounds may depend on \(\epsilon\).

We refine [HB3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/hom_blocks.md) at the normalization step. For each source \(s\), let \(F_{sx}(j)\) be the span in \(H_x\) of the images of paths from \(H_s\) through length \(j\), with \(F_{sx}(-1)=0\) and the identity allowed. Write \(P_{sx}(j)\) for the orthogonal difference of two successive levels. For every arrow \(T:H_x\to H_y\), the block \(P_{sy}(l)T P_{sx}(j)\) vanishes for \(|l-j|>1\), since both \(T\) and \(T^*\) advance their respective filtrations by at most one. They preserve the ultimate reachable spaces and their orthogonal complements between these two blocks.

For small \(a>0\) take \(J=\lceil a^{-B}\rceil\), with \(B>1/(1-\alpha)\), and define a column of operators and its normalization by
\[
          Z_x=\left(\sum_{j=0}^J e^{-aj}P_{sx}(j)\right)_s,
          \qquad X_x=(Z_x^*Z_x)^{1/2},\qquad W_x=Z_x X_x^{-1}.
\]
At each block \(I\le X_x\le D(J)^{1/2} I\), using the term \(s=x\) and reversal of paths. Denote the direct sum of copies of \(T\) by \(\widetilde T\) and put \(E_T=Z_y T-\widetilde T Z_x\). The three-diagonal estimate of HB3 gives
\[
                \|E_T X_x^{-1}\|+\|E_{T^*}X_y^{-1}\|
                                     \le C a\|T\| .               \tag{N11}
\]
Indeed on a fixed interior diagonal the change of weight is bounded by \(C a e^{-aj}\); summing squared norms over levels and sources controls the error by \(C a\|T\|\|Z_x u\|\) on an input \(u\). The two boundary terms cost at most \(C\sqrt{D(J+1)}e^{-aJ}\|T\|\), which is \(o(a)\|T\|\) by the choice of \(B\). No growth bound on the graph of formal walks has entered.

Set \(U=(X_y T-T X_x)X_x^{-1}\). Expanding the difference of squares gives
\[
        X_y U+U X_x=X_y C_T,\qquad
        C_T=W_y^* E_T X_x^{-1}-
                 (E_{T^*} X_y^{-1})^* W_x .
\]
In eigenbases of the two normalizers the solution multiplies each entry of \(C_T\) by
\[
                     \frac{\lambda}{\lambda+\mu}
                         =g(\log\lambda-\log\mu),
                 \qquad g(t)=(1+e^{-t})^{-1}.
\]
The Schur multiplier norm is \(O(1+\log L)\) with \(L=2+\log D(J)\), rather than \(O(L)\). To see this, multiply \(g\) by a smooth cutoff equal to one on \([-L,L]\), supported on \([-2L,2L]\), rescaled from a fixed cutoff. The resulting function and its first two derivatives have \(L^1\) norms \(O(L), O(1), O(1)\), respectively. Its Fourier transform is bounded by \(C\min\{L,|t|^{-1},|t|^{-2}\}\), so has integral \(O(1+\log L)\). Fourier inversion writes the Schur multiplier as an integral of left and right multiplication by diagonal unitaries with that total weight. This estimate is independent of the block dimensions.

By (N9)–(N11), \(\|U\|\le C a(1+|\log a|)\|T\|\). The identity
\[
              W_y T-\widetilde T W_x
                         = E_T X_x^{-1}-W_y U
\]
gives the same small bound on the normalized error. Taking \(V_s\) to be the \(s\)-component of \(W_x\) on each block proves (N10), since each row and column has bounded degree in blocks. Its incidence bounds follow from (N9) for this fixed \(J\).

### 5.2. Positive decomposition by finite groups

It follows that each \(A_i+\delta I\), \(\delta>0\), is a sum of positive operators supported on uniformly bounded **sets of blocks**, with a bounded number of such supports incident to any block. Indeed the terms \(V_s^* A_i V_s\) have this form, and the error in (N10) is supported on the original block graph. Make its norm less than \(\delta/(2+D)\), where \(D\) bounds the number of other blocks at each block. A symmetric off-diagonal pair with matrix \(T\) can be made positive by adding \(\|T\| I\) on both ends. After doing this on each pair, the remaining diagonal correction is positive by the norm bound. This gives the required positive decomposition. After rescaling for the noisy effects and factoring each positive summand, it takes the form
\[
           J:H\longrightarrow\bigoplus_z U_z,\qquad J^*J=I,
                    \qquad J^*D_iJ=M_{f_i^\eta}.                 \tag{N12}
\]
Here \(D_i\) selects all groups \(U_z\) assigned to letter \(i\). Each \(U_z\) is finite dimensional, and the matrix of \(J\) has bounded incidence in both group and original-block indices. There is no restriction on the number of scalar coordinates inside one \(U_z\).

### 5.3. Dense groups and a continuum of clocks

The following implementation of (N12) is useful independently. Assume each original block is contained in one energy, with counting and positive kernel hypotheses as in RR. Then (N12) suffices for a common reversible bounded-degree comparison on the compact positive interval. The proof uses neither a bound on the ratios of incident energies nor a lower bound on nonzero block singular values.

Use the auxiliary space \(\widehat H=\bigoplus_z U_z\), the columns \(\Phi_j=J\phi_j\), and the signed tail
\[
              T_s=\sum_{E_j\ge R}e^{-sE_j}\Phi_j\Phi_j^*
\]
at the prescribed half-times. Its group graph has bounded degree, since a pair must share an incident original block. On an individual group pair the family of these matrices belongs to a real span of bounded dimension independent of the pair and of \(R\). Indeed each common original block contributes at most one fixed matrix times its heat exponential. This remains true after applying fixed source and target projections within the two groups.

For the head first take the direct sum \(F_1\) of the spans in each \(U_z\) of projections of \(\Phi_j\) through \(E_j<R\). In each subsequent \(F_k\), \(k\ge2\), include the previous subspace, all the corresponding projections through \(E_j<R2^{k-1}\), and all within-group output components of \(T_s\) on the previous subspace over all half-times. Always take the span separately in each group. The common span bound and the degree bound show
\[
                   \dim F_k\le R^C C^k .
\]
Indeed each old dimension contributes only boundedly many new vectors, and each new eigenfunction meets only boundedly many groups. We may restrict to the closure of the union, which contains \(JH\), reduces the group projections and reduces every \(T_s\). In the orthogonal layer differences subdivided by group, \(T_s\) is tridiagonal in layer by symmetry, with norm \(\le e^{-cR2^k}\) on the \(k\)-th layer by orthogonality to the previous low eigenfunctions. This also holds for the first layer by the definition of the tail.

For each directed pair of these refined blocks choose a basis of its matrix span among the actual half-times, maximizing the absolute value of the determinant in fixed coordinates of the span. The span has uniformly bounded dimension and the family is compact, so such a basis exists on every nonzero pair. The coefficients at any other time are continuous and bounded by one by replacing a column. After multiplying the basis operators by \(e^{cR2^k}\) at source level \(k\), they are contractions. Use as a finite alphabet the target-neighbor index and basis index, since the current block is determined at each node in the construction. The coefficients for the true \(T_s\) then have absolute value at most \(e^{-cR2^k}\). This gives the same contraction networks as in [RR §§4–5](review-realize.md), with the **same edges for the entire interval**. All paths maintain their actual output group. The linear symmetric routing uses those fixed paths for each time separately. Each entry receives only finitely many terms at the incident levels, hence depends continuously on time.

To clarify the finite head, \(F_1\) contains \(W_1=\operatorname{span}\{D_i\Phi_j:E_j<R\}\). Keep the full first layer unduplicated in the signed construction and after it choose a letter-preserving orthonormal basis change inside this layer to include \(W_1\). It has dimension polynomial in \(R\), so the degree and signed amplitude estimates are unchanged after adjusting constants. In the probability step realize \(W_1\) by [RR §7](review-realize.md), since its conditional Gram is given exactly by (N12). The other first-layer directions are separate single-letter signs replicated at every location. They are orthogonal to the head and their number is polynomial in \(R\). Higher layers use the same suffix codes and one sign per occupied location as in RR. The exponential-threshold variant in RR §8 gives the asserted domination, concentration, continuity and optional norm cutoff. To obtain a positive site floor target slightly smaller noise first, as before.

This implementation together with (N8)–(N12), using the whole energy spaces as original blocks, proves NM. More generally (N9) on any fixed bounded-degree splitting into pure-energy blocks suffices, even if no such bound has been established on the graph of unrefined energies.
