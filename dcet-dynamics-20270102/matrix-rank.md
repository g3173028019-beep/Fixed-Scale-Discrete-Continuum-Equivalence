# Channel ranks and bounded degree at arbitrary multiplicity

Use a finite probability alphabet, all stationary words, and compact positive intervals of mixed gaps. This note studies the gap between the rank estimates of [SR](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/sumrank.md) and the positive decomposition of [NM](noise.md). A fixed site degree bound counts possible neighbors in either direction over the entire schedule. There is no Euclidean volume requirement in the present comparison.

* **MC, §4.** Short positive resolutions with a fractional rank test give an equivalence between directed feasibility under concentration, reversible feasibility after arbitrarily small noise, and bounded incidence of resolved channels. For strictly positive original likelihoods no noise is needed. The criterion permits growing channel ranks together with unbounded energy degrees, already on ordinary heat products.
* **MG, §§1–3.** A positive channel Gram can obstruct every reversible comparison even when a uniformly conditioned nonorthogonal eigenbasis gives a genuine concentrated directed model. Strictly positive likelihoods and arbitrarily strong noise short of complete erasure do not remove the obstruction. The explicit example uses smooth nonlocal kernels.
* **MT, §5 and MF, §6.** At arbitrary multiplicity MT is an exact hierarchy of finite contraction and one-step support tests, including at the noise endpoint. It still searches finite incidence patterns. MF removes that search and characterizes simultaneous positive resolutions with controlled projected orbits. MF alone is not proved sufficient for local flows.

## 1. A noise-independent obstruction beyond propagation ranks

Let \(H_\lambda\) be a reached eigenspace and \(A_i\) the likelihood multipliers. A projected word is a product of these maps and the energy projections, with one projection between successive multiplications. For a fixed positive integer \(m\), choose any finite set of distinct terminal energies \(\mu\), and a map \(T_\mu\) to each from \(H_\lambda\) in the linear span of projected words of multiplication length at most \(m\). Form the positive block Gram
\[
                    C_{\mu\nu}=T_\mu T_\nu^* .                   \tag{MR1}
\]
Define the block width of \(C\) as the minimum \(k\) such that \(C\) is a sum of positive matrices supported on at most \(k\) terminal blocks each. This is a finite conic test. The dual inequalities require nonnegative pairing with every Hermitian matrix positive on all principal sets of at most \(k\) terminal blocks. Indeed the cone is closed, by grouping summands on each fixed support and bounding their traces, exactly as in [N §1.1](noise.md).

**Lemma MR.** Any reversible comparison on infinitely many distinct times with degree at most \(D\) forces a uniform upper bound \(C_D^{m+1}\) on the block width of (MR1), for all choices and all \(\lambda\). No assumption of concentration, spectral multiplicity or rank of an individual block is needed. The same assertion holds at every noise less than one with the original multipliers on the right.

**Proof.** Use the propagated-half isometry with counting-coordinate rows \(h_x\). By one-jump exponential interpolation each row meets at most \(D+1\) energies. All the individual projections of that row and their images by the multipliers are in the span on a fixed ball, by interpolation in positive powers on those occupied energies and the marked adjoint identity. In fact one can use **one jump** throughout: on this finite support, the unrestricted set of measured heat steps spans all multipliers of the numerical energies. For every listed step \(P_t\) the row identities are
\[
                  K_t h_x=\sum_y P_t(x,y)h_y,\qquad
              A_i K_t h_x=\sum_y P_t(x,y)g_i(y)h_y
\]
in symmetric counting coordinates. Thus every vector obtained from \(\Pi_\lambda h_x\) by any of the prescribed products lies in the span of rows in radius \(m+1\). Collecting all its possible final energies costs at most \((D+1)|B_{m+1}(x)|\). The Parseval identity on \(H_\lambda\) gives
\[
                C=\sum_x (T_\mu\Pi_\lambda h_x)_\mu
                              (T_\mu\Pi_\lambda h_x)_\mu^* .
\]
The vectors have the indicated support bound. Closedness handles the infinite sum. Noise below one preserves the span of the letters and the blank. This proves MR.

In particular, even if the outgoing channels have uniformly bounded overlap and the sum of their ranks is comparable to the source rank, the Gram can still fail the test. The construction below exhibits this failure simultaneously with a genuine concentrated directed model. Thus all rank obstructions necessary for that directed comparison can hold while every reversible model is impossible at every nontrivial noise. We will distinguish the nonlocal smoothing clocks of that example from ordinary Riemannian heat.

## 2. A directed criterion using a nonorthogonal eigenbasis

Use a real orthonormal eigenbasis of \(L\) on a compact probability space with a continuous positive kernel on the times of interest and their half-times, simple constants and continuous real eigenfunctions. Assume polynomial counting in energy and the trace and sup bounds
\[
                  \sum_j e^{-\epsilon E_j}
                            (1+\|\phi_j\|_\infty)^2<\infty
                                  \quad(\epsilon>0).
\]
We use these hypotheses on the full space. They hold for ordinary heat. We also allow a nonlocal generator if its kernels meet these conditions, are stochastic at the observed times and their half-times, and the spectral formula is available there. Assume full reach. Let the alphabet be continuous nonnegative functions \(f_i\) of sum one, omitting absent letters.

**Theorem MD.** Suppose that after a uniformly conditioned change of basis within the energies, all likelihood multiplication matrices have a common bounded-degree entry graph. Then a common stationary directed bounded-degree realization exists, with positive site floor, continuous commuting steps and finite stationary Rényi entropies of every positive order. Here uniform conditioning means both the synthesis \(S\) from the orthonormal coordinate space and its inverse have bounded norm. The new basis need not be orthogonal. In particular individual energy ranks and the number of neighboring energies are allowed to diverge.

### 2.1. The signed matrices and a height

Use the notation of [RT](realize.md), with \(a\) half the smallest gap and \(X_{t,i}=K_{t-a}M_{f_i}K_a\). On the low energies \(E<R\) use the original orthonormal basis and the quadrature \(U\) of RT. Elsewhere use the stated basis. Replacing \(S\) on the low energies by the identity does not increase its two norm bounds beyond fixed constants. In this hybrid basis write the matrices as \(X_{t,i}'\). Heat is still diagonal, the sum over letters is \(K_t\), and the constant row is independent of \(t\). The low-low part, after applying \(U\) and \(U^*\), has entries bounded below by a common positive constant times the destination grid weight, by the uniform kernel approximation in RT. There is no numerical small-gap requirement for the nonorthogonal basis change.

On the original entry graph join both orientations and let \(E(v)\) be the energy at a label. Define
\[
 h(v)=\min_w\left(\operatorname{dist}(v,w)
            +\max\left\{0,\left\lceil\log_2\frac{1+E(w)}{1+R}\right\rceil\right\}
                          \right).
\]
Adjust \(R\) to avoid equality with any energy. The zero set is exactly the low part. The height changes by at most one on edges, and at most \(R^C C^k\) labels have height at most \(k\), by bounded degree and counting. At height \(k\ge1\) energy is at least \(c R2^k\). Here and below absolute constants may depend on the fixed time interval and on the system. Hybrid high-high edges have not changed, and every low-high edge has height one at its high end. The norm bounds on the change of basis therefore give
\[
             |X_{t,i}'(v,w)|\le C e^{-cR2^k}                    \tag{MD1}
\]
on every incident high edge at height \(k\), with either orientation and including loops. The number of high neighbors of the entire low part is polynomial in \(R\).

### 2.2. A positive scalar motion

Use one scalar root for the low part, one ordinary vertex per high label and additional empty vertices to fill out levels. Arrange them as a tree with at most \(R^C\) top vertices and at most \(C'\) children at every subsequent vertex: for example fill to \(R^{C'}(C')^k\) positions per level, rounding constants to integers sufficiently large for the preceding counts. The tree need not follow the matrix edges. Add as required graph edges the nonloop high-high pairs from the original graph. They have bounded incidence, and move height by at most one.

At an ordinary vertex of height \(k\) put probability \(1/8\) on holding. In addition give each child and each required high neighbor probability \(\varepsilon e^{-2^k}\), adding probabilities on coincidences. With a fixed small \(\varepsilon\) their total is at most \(1/16\). Send the remaining probability to the tree parent. At the unsplit root hold with probability \(p=1/4\) and assign a small total \(\zeta>0\) uniformly to the top vertices. Before adding the renewal lanes, the killed ordinary motion contracts the column \(2^{\rm height}\) by at most \(21/32\) as in RP §12.3. Indeed the worst case puts the full \(1/16\) on the next level and the remaining \(13/16\) on the preceding level. The first-return masses from this ordinary part are at most \(2\zeta (21/32)^{k-2}\) at elapsed time \(k\ge2\). Choose \(\zeta\) so small that each is less than half of \(p(1-p)^{k-1}\). Install the remaining return masses on the two renewal lanes of RP and split the scalar root exactly as there, obtaining a stationary motion \(B\), probability \(\xi\) and root column and row \(a_0,b_0\) with
\[
          \xi a_0=b_0{\bf1}=1,\qquad b_0 B^j a_0=1\quad(j\ge0).
\]
Uniform degree refers to the fixed eventual \(R\). The motion is irreducible and aperiodic.

Although the ordinary support now has cross-edges, the total stationary flows across successive levels still agree. Indeed sum stationarity on the whole ordinary part strictly above level \(k\). Only levels \(k,k+1\) can cross that cut. The upward probability is bounded by \(C\varepsilon e^{-2^k}\), the downward probability is at least \(13/16\), so total level masses decay faster than exponentially. The numbers of ordinary vertices grow at most exponentially. Together with the geometric tails of the two extra lanes this proves summability of every positive power of the masses.

### 2.3. From the signed matrices to the model

Use the edge matrices of [RZ §11](review-realize.md), replacing every \(X_{t,i}\) block there by the corresponding hybrid block \(X'_{t,i}\). For precision, above every scalar location use the low quadrature and a refreshed uniform sign. The baseline is \(B\) times the low grid matrix \(U F X_{t,i}F U^*\), where \(F\) is the low projection. The correction, before multiplying by the destination grid weight and sign probability, is
\[
 \begin{array}{c|l}
 \text{root }x\text{ to high }w&
          a_0(x)\phi(r)^* X'_{t,i}(F,w)\,\tau\\
 \text{high }v\text{ to root }y&
          \sigma\, X'_{t,i}(v,F)\phi(l)b_0(y)\\
 \text{high }v\text{ to high }w&
          \sigma\, X'_{t,i}(v,w)\,\tau .
 \end{array}
\]
Here \(r,l\) are the two grid indices, \(\sigma,\tau\) the corresponding signs and \(\phi\) the column of retained basis evaluations. No other edge carries a correction. On every required high edge the baseline scalar probability is at least \(c e^{-2^k}\) at source height \(k\), and on low contacts at least an inverse polynomial in \(R\). Thus (MD1), the polynomial mode count and the subexponential sup estimates on the low basis give a uniform error smaller than half of the baseline for large \(R\).

Summing the edge matrices \(M_{t,i}\) over the letters gives the direct sum \(P_t\) of the scalar motion times low heat on the grid average channel and diagonal high heat on the occupied signs, zero on unused channels. It has stationary probability \(\nu\) equal to the product of \(\xi\), grid weights and sign probabilities. The row \(\nu M_{t,i}\) is independent of the first control \(t\). In the expansion of a word, centering of the signs forces consecutive signed excursions returning to a root. Every high contraction is now ordinary multiplication of the hybrid **coordinate** matrices: the identity between them corresponds to \(S S^{-1}=I\) in the high physical space. No Gram matrix of the new basis occurs. The root factors contract by \(b_0 B^j a_0=1\), with the two outside factors also one. Thus the stationary word is the original one. The time relation \(P_s M_{t,i}=P_t M_{s,i}\) follows on these channels from \(K_s X'_{t,i}=K_t X'_{s,i}\), as in RZ. The positive site conversion of RT §11.4 now gives the claimed commuting model with common positive floor. All auxiliary enlargements per vertex are fixed finite, and all probabilities are continuous in the gap. This proves MD.

## 3. An arbitrary-multiplicity separation at every nontrivial noise

**Theorem MG.** There is a cyclic experiment on the smooth connected two-torus, with two strictly positive smooth likelihoods and smooth compact positive self-adjoint kernels on every prescribed late compact interval, with the following properties.

* There is a common concentrated bounded-degree directed model on that interval, with positive site floor and commuting steps. Hence the directed rank and cyclic cut bounds of SR and [M](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/multiplicities.md) hold with bounded-degree volume estimates at every length.
* For every \(\eta<1\), uniform letter noise \(\eta\) leaves the experiment impossible for reversible bounded degree on any infinite set of its admissible clocks. In fact the obstruction uses rank-one outgoing channels with bounded overlap degree and a uniformly conditioned basis of initial directions.

The clock generator here is nonlocal. We do not assert an example with ordinary Laplace–Beltrami heat. This distinction is material in the count of differential words.

### 3.1. A sparse Gram which has no bounded width

Use the signed graphs of [N §§3.1–2](noise.md), of maximum degree \(\Delta\), average degree tending to \(\Delta\), girth tending to infinity, with \(S_N\ge-(1-\kappa)\Delta I\), \(\kappa>0\). Put
\[
                   C_N=(1-\kappa/2)I+\Delta^{-1}S_N .
\]
They satisfy \((\kappa/2)I\le C_N\le2I\), have bounded-degree graphs, and no fixed finite width suffices for the sequence. Indeed for every proposed width \(k\) and fixed \(1-\kappa/2<\rho<1\) the locally positive witness of N §3.2 has unit diagonal and entries \(-\rho\epsilon_{ij}\) on edges. Its trace pairing with \(C_N\), divided by vertex count, tends to \(1-\kappa/2-\rho<0\).

Write \(U_N=C_N^{1/2}\) and \(u_i=U_N e_i\) for the columns, using one ordinary Euclidean space \(B_N\) of dimension the vertex count. Let \(F_N\) be a second copy with basis \(v_i\). On \(B_N\oplus F_N\) consider the symmetric operator
\[
                   A_N=\tfrac12 I+\tfrac18
                      \begin{pmatrix}0&U_N\\ U_N^*&0\end{pmatrix}.
                                                                    \tag{MR2}
\]
Its spectrum lies in \([1/4,3/4]\). Relative to the nonorthogonal basis \(u_i,v_i\), its off-diagonal maps are \(v_i\mapsto u_i/8\) and \(u_i\mapsto\sum_j C_N(j,i)v_j/8\). Both are sparse, and the change of basis is uniformly conditioned.

### 3.2. Smooth multiplication and the heat eigenbasis

Use the construction of [N §§3.3–4](noise.md), with the following choices. On \(\mathbb T^2\) take \(f=1/2+(3/8)\cos x\) and \(1-f\). For each eigenvalue of (MR2), with multiplicity, allocate a distinct nonconstant real Fourier mode in \(y\), exhausting these modes. In the corresponding copy of \(L^2(dx/(2\pi))\), choose the interval on the decreasing half-circle where \(f\) runs over that eigenvalue plus \((-r,r)\), \(r=1/32\). Use the common normalized positive flat bump and its orthogonal polynomials on \((-1,1)\) in the variable \(z=(f-\lambda)/r\), with the change-of-variables square-root factor of N §3.3. A separate such chain on each remaining monotone interval covers the rest of the copy. Flatness at all endpoints ensures a smooth orthonormal basis. Apply the finite orthogonal change for (MR2) across the chosen intervals at each common polynomial index \(l\), so multiplication there becomes
\[
                     A_N\otimes I+r I\otimes J ,
\]
with \(J\) the same tridiagonal matrix of multiplication by \(z\), having positive successive off-diagonals and zero diagonal. The \(y\)-independent sector has its ordinary cosine and sine chains.

From each main family choose the **child** \(v_1\) at \(l=0\), and from each remaining chain except the cosine chain choose its first vector. Mix these chosen vectors separately with distinct nonconstant cosines by the orthonormal sum and difference rotation of N §3.3. The resulting basis is the orthonormal eigenbasis of the clock. Give the whole copy \(B_N\) at each fixed \(N,l\) a **single common energy**. All other vectors, including the two rotated vectors of each pair, have individual energies. The constant has energy zero. No accidental energy coincidences between the named groups are needed: enumerate the groups and choose their energies strictly increasing and arbitrarily fast.

In detail for a prescribed \(s_0>0\), choose each energy at least the square of the cumulative number of assigned vectors and so large that the whole nonconstant group number \(j\) contributes at most \(2^{-j-2}\) to the absolute kernel sum in sup norm at \(s_0/2\). Also impose \(\|\psi\|_{C^j}+1\le e^{E/j}\) on every basis vector of that group. As in N §3.4 the spectral kernels are smooth at every positive time, Markov with positive minimum for \(s\ge s_0/2\) and have all the estimates of MD. The arbitrary late interval can start at \(s_0\).

The nonorthogonal changes within the unrotated common-energy groups \(B_N\) commute with the cosine-pair rotations, since they affect different coordinates. The vertical Jacobi maps still have identity matrices between successive parent copies when expressed in the same nonorthogonal basis at every \(l\). Thus after these changes the entire multiplication graph has bounded degree by (MR2) and the finite doubling of each rotated row and column. MD applies.

### 3.3. Reach and impossibility of a reversible model

The polynomial cosine sector is generated by \(f\) from one. Spectral projection of each paired cosine gives both rotated eigenvectors, and hence the selected seed of the corresponding other component. All single Jacobi chains are reached by tridiagonality and the nonzero successive entries. In the main family, projecting the product by \(f\) of \(v_i\) to the parent block gives \(u_i/8\). Multiplying this parent direction and selecting a child then reaches all \(v_j\) on edges of \(C_N\). At the paired seed one can recover the original coordinate from the two already reached combinations. Connectedness gives all children at that \(l\), and the invertible \(U_N\) gives the entire parent. The Jacobi entries reach every successive \(l\). Hence the full space is reached even at a single admissible tick, also after any noise less than one.

Take any of the parent blocks at \(l=1\). The children \(v_i\) there have distinct energies, and the map from the parent to the \(i\)-th child by the measured letter is \(u_i^*/8\). The block Gram (MR1) for this one-step list is precisely \(C_N/64\). A common bounded width contradicts §3.1, so Lemma MR excludes every proposed reversible degree bound. The same proof uses \(C_N\) times \((1-\eta)^2/64\) for the noisy alphabet. The singular-value conditioning of the initial directions stays uniform before normalization in the noiseless case. This proves MG.

Thus the sum of ranks, or even all the necessary directed constraints taken together, cannot substitute for a positive resolution of outgoing **channel supports**. The letter matrices in MG are themselves uniformly positive, and the obstruction survives arbitrarily strong noise short of full erasure.

## 4. A short-channel classification for ordinary heat

We now return to ordinary Laplace–Beltrami heat with full reach. Energy multiplicities may be arbitrary, and one energy can have arbitrarily many neighboring energies. The new condition allows both repeated ranks and growing **inequivalent** high-dimensional channels.

At every starting energy \(H_\lambda\), choose a finite family of positive semidefinite operators \(R_a\) of range \(E_a\ne0\), concentrated on that energy, with
\[
                              \sum_{a:\lambda(a)=\lambda}R_a=I_{H_\lambda}.
                                                                   \tag{MR3}
\]
Require that each \(R_a\) be a linear combination of projected words on the measured multiplications of uniformly bounded length \(l\), including the blank. Call \(a\) and \(b\) incident if \(R_b A_i R_a\ne0\) for some \(i\), including \(A_0=I\). The support graph ignores multiplicities of edges. None of these tests requires a choice of coordinates within \(E_a\).

**Theorem MC, sufficient form.** If the incidence graph has bounded degree, then at every noise \(0<\eta<1\) the experiment admits the common concentrated reversible bounded-degree model of NM on any prescribed compact positive interval. The same holds at zero noise for strictly positive likelihoods.

**Theorem MC, equivalence form.** Assume in addition that each index \(b\) is assigned a fixed itinerary
\[
               \lambda(b)=\mu_0,\ \mu_1,\ldots,\mu_j,\qquad j\le l',
\]
with a uniformly bounded number of indices per itinerary, and that for fixed \(\gamma>0\) the following test holds. For every incident ordered pair \(a,b\), there exists an \(i\) as above and a projected word or linear combination \(D_b\) following the assigned itinerary with
\[
                \operatorname{rank}
                \big(D_b P_{\lambda(b)} A_i R_a\big)
                        \ \ge\ \gamma \dim E_a .                  \tag{MR4}
\]
The linear combination can depend on the pair; it must use only the specified successive energies. The itinerary can end back at its initial energy. Under these hypotheses the following are equivalent.

1. Incidence is uniformly bounded.
2. There is a concentrated directed bounded-degree interval model at some noise \(\eta<1\).
3. There is a reversible bounded-degree model at some noise \(\eta<1\) on infinitely many distinct positive clocks, without concentration assumed.
4. The conclusion of the sufficient form holds.

For example (MR4) is automatic if the resolution consists of short projectors described by fixed energy itineraries and every nonzero channel coupling has rank at least a uniform fraction of the source rank. The test is weaker than demanding injective couplings. No bound on either channel dimensions or the number of channels at one energy is imposed.

### 4.1. A rank estimate on a short prepared subspace

The following refinement of SR is convenient. Let \(R\) be a nonzero positive operator on one reached energy, in the span of projected words of length at most \(l\). For each distinct terminal energy \(e\), take \(C_e=T_e R\) with \(T_e\) in the span of projected words of length at most \(m\) and range in \(H_e\). Under the directed hypotheses of SR one has
\[
              \sum_e\operatorname{rank} C_e
                    \le \operatorname{rank}R\, V(2l+2m+2).       \tag{MR5}
\]
Here \(V\) is the maximum cardinality of a jump ball. Under the reversible hypotheses the same conclusion holds with another radius factor and a degree factor independent of \(R\).

Indeed \(C_e^* C_{e'}=0\) for different terminals. Each \(C_e^* C_e\) kills the orthogonal complement of \(\operatorname{ran}R\) and preserves that range. Apply the matrix-product inequality [SR3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/sumrank.md) on this smaller Euclidean space. The preparation and alternating-cut proof [SR §§3–4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/sumrank.md) is unchanged: prepare an orthonormal basis of this **range** in its starting energy, implement the finite families of maps by signed steps of length at most \(l+m+1\) on their required finite spectra, and repeat the returns. The orthogonality and range statements just proved are all that is needed from the input subspace. The original signed expansions of the returns themselves provide the maps; there is no need for a short spectral realization of the range projection. As in SR one first takes any finite set of terminals. This gives (MR5). Under reversibility, \(R h_x\) spans the range over the original rows. Choose \(\operatorname{rank}R\) of these vectors as a basis. Every \(C_e h_x\) for a chosen row belongs to the span of the fixed-radius neighboring rows by Lemma MR. The dimension of this span summed over the chosen centers bounds the sum of ranks, since the different output spaces are orthogonal. This proves the reversible version directly.

Apply (MR5) to \(R_a\) and the distinct choices of \(\lambda(b)\) from (MR4). Each first arrow already has at least the displayed rank. For each fixed first energy, bound the choices of the next energy in the same way, and continue. To justify prefixes of a linear combination, one may use all words following the prefix with all its letter choices: there are at most \((q+1)^{l'}\) such words. The full combination has rank at most the sum of the ranks of the corresponding prefix maps. Thus one prefix map has rank at least \(\gamma\dim E_a/(q+1)^{l'}\), sufficient for (MR5) independently at every terminal. Only finitely many choices are possible at each of the uniformly many stages. The itinerary multiplicity bound gives bounded incidence. This proves necessity in MC at all noise strengths short of complete erasure.

### 4.2. Why the incidence count is sufficient

Set \(S_a=R_a^{1/2}:H\to E_a\) and let \(U\) be the analysis isometry stacking these maps. Work in \(\bigoplus E_a\) with copies of pure energy \(\lambda(a)\). Define
\[
           P=UU^*,\qquad B_i=U A_i U^*+(I-P)/q .
\]
These are positive effects summing to the identity. All off-diagonal blocks of the \(B_i\) and \(P\) are in the bounded incidence graph by (MR3), since square roots have the same ranges. In particular \(U H_{\rm low}\) meets only polynomially many slots at a low cutoff \(R\): the ranges of different labels of one color in a proper coloring of the incidence graph are orthogonal. Thus their total dimensions over \(E\le R\) are at most a fixed color count times the Weyl count.

We verify the actual endpoint estimate (N9) of [NM](noise.md). For an arrow of the form \(S_b A_i S_a^*\), include the blank \(A_0=I\). A nonzero product along a slot path is unchanged in its nonvanishing if we additionally multiply on the left by \(S_b^*\), where \(b\) is its terminal slot. On the physical Hilbert space this gives a product beginning at the input \(S_a^*\) and ending in \(\operatorname{ran}R_b\), with an \(R\) at every intermediate slot and at its last slot. Each segment is one measured multiplication followed by a short projected-word combination for the next \(R\).

Every such segment can be realized on its current input range by a uniformly bounded length in \(L,A_i\) alone. From \(\operatorname{ran}R_a\) a multiplication lands in the sum of ranges of its neighbors by inserting (MR3) and using incidence. A subsequent energy projection just keeps or drops each individual range. Thus throughout a segment of length at most \(1+l\) there are at most a fixed number of possible energies. Scalar interpolation in \(L\) implements each desired projection on this subspace. At the end of the segment the new range is again a single specified \(E_{a'}\), so the cost up to length \(k\) is \(O(1+k)\). The marks themselves are smooth: the constant space has only finitely many incident ranges so (MR3) sends the constant under each mark into finitely many ordinary heat eigenspaces.

The differential word count [ND](noise.md) therefore bounds the operator span from a fixed slot by \(\exp(C(1+k)^{d/(d+1)})\). Different terminal slots of one graph color give orthogonal ranges, so their number is bounded by the same expression. The finitely many colors cost a constant. Products of the actual \(B_i\) expand into the arrows just considered and scalar identities within individual slots. At least one term of a nonzero product is nonzero and any scalar identity stays in the same slot. This proves (N9).

Apply [NM §§5.1–2](noise.md) to obtain the bounded-incidence positive group factorization \(J\) of the noisy \(B_i\). Use \(J U\) as the physical isometry, so the compressed effects are exactly the noisy physical likelihoods. The group tail for the construction in [NM §5.3](noise.md) is now
\[
             J P\,{\bf1}_{[R,\infty)}(\widehat L)
                           e^{-s\widehat L}J^* ,
\]
where \(\widehat L\) is diagonal on the slots. This identity uses \(P\widehat L=\widehat L P\). Its graph still has bounded group degree since \(J\) and \(P\) do, and the span at any group pair still uses boundedly many exponentials. The count of low projections in that proof remains polynomial: through any energy threshold only polynomially many physical eigenfunctions and incident slots occur, as shown by coloring. Taking even their product is an allowed polynomial bound. The remaining layer, positive realization and floor arguments of NM apply directly. This proves MC.

### 4.3. Both the energy degrees and the channel ranks can diverge

Take \(X=\mathbb T^2\times S^p\), \(p\ge2\), with product scales giving energies
\[
                    |k|^2+\sqrt2\, j(j+p-1),
                    \quad k\in\mathbb Z^2,\quad j\ge0.
\]
Thus each numerical energy specifies the lattice shell and the harmonic degree \(j\). Use a strictly positive affine probability encoding of the two coordinate sines and cosines on the torus and the Euclidean coordinates on the sphere. For instance for a list of \(s\) functions \(|g_i|\le1\) use the \(2s\) likelihoods \((2\pm g_i)/(4s)\). This is separating. Within each energy take the orthogonal projectors to fixed \((|k_1|,|k_2|)\) times the whole harmonic space. Their ranks are between \(\dim\mathcal H_j\) and \(4\dim\mathcal H_j\), unbounded as \(j\to\infty\).

These are short real loop combinations. For coordinate \(a\) and desired absolute value \(l\ge0\) test the intermediate energy \(\nu=\lambda+1+2l\) between two multiplications by \(\cos\theta_a\) and add the corresponding two-sine loop, with outer projections at \(\lambda\). In complex coordinates the two loops average the opposite character shifts and their inverses. This is the indicator of \(|k_a|=l\) times \(1/2\) if \(l>0\), and the indicator itself for \(l=0\). Multiply both rescaled tests. The two intermediate energies determine the chosen pair, so one itinerary per label suffices.

Torus transitions have rank at least a quarter of the source dimension whenever nonzero, using the tensor factor of the full harmonic space. A sphere coordinate between consecutive harmonic levels has either full input or full output rank. For the upward map, a vanishing harmonic projection of \(x_i H_j\) implies divisibility of this homogeneous polynomial by the squared radius. The latter is relatively prime to \(x_i\), and a harmonic polynomial divisible by it is zero. The downward statement follows by adjunction. The dimensions of neighboring harmonic degrees have bounded ratio by the dimension formula \(\dim\mathcal H_j=\binom{j+p}{p}-\binom{j+p-2}{p}\) with the lower binomial zero when \(j<2\). Thus (MR4) holds, with \(D_b=R_b\), and the stated incidence graph has bounded degree.

Nevertheless the number of neighboring **numerical energies** has no uniform bound. The shell \(5^m\) contains the real and imaginary coordinate pairs of \((2+i)^a(2-i)^{m-a}\), \(0\le a\le m\). These numbers are distinct by factorization in the Gaussian integers. At most four distinct points on a circle have the same absolute first coordinate. The first coordinate shifts produce distinct neighboring energies for the different absolute values. This verifies that MC covers a regime outside (N1), with both relevant dimensions unbounded on the same sequence of starting energies.

## 5. A general intrinsic single-step test, including the critical noise

The previous results give structural obstructions and a sufficient channel class. There is also an exact criterion at arbitrary multiplicity using finite matrix tests. It keeps the compatibility of adjacent channels instead of testing their positive resolutions separately. In contrast to the word tests of [EM](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/mixed-test.md), no products of unknown transitions occur and no arbitrarily long scalar words need to be tested once the spectral data have been recovered. The new variables are a finite incidence pattern and a contraction with bounded spectral support per row. A weighted support-function inequality on it eliminates the transition matrices themselves.

Use the cyclic reached real Hilbert space, simple unit, finite energy multiplicities, bounded likelihoods \(A_i\) and a compact interval \(I\) of positive length in \((0,\infty)\). A graph of degree \(D\) here counts distinct *other* vertices, allowing self loops throughout. The comparison sought is reversible, countable and stationary, with no separate spectral cutoff, regularity of the site kernel, concentration, or additional geometry. The following tests are intrinsic to the measured system, up to orthogonal changes of the spectral coordinates. They apply also to the nonlocal kernels considered above.

**Preliminary test.** Every input energy has only finitely many neighbors under the \(A_i\). No uniform bound is imposed. This is necessary: projected rows span each such finite-dimensional space, and a single projected row has finite output spectrum by Lemma MR. It is unchanged by any affine uniform noise short of complete erasure.

Use increasing finite lists of energies \(\Lambda_m\) exhausting the spectrum, always containing zero. Write \(F_m\) for their direct sum and \(F_m^+\) for the sum enlarged by all the neighbors in the preliminary test. Use the projection \(P_m\) to \(F_m\). Choose integers \(D,b\ge1\). At each \(m\ge1\) test the following finite data.

1. Take a rooted finite simple graph of degree at most \(D\), all of whose vertices are at graph distance at most \(m\) from the root. Thus there are at most \(1+D+\cdots+D^m\) vertices. Let the interior be the vertices at distance strictly less than \(m\).
2. On the vertices take vectors \(u_x\in F_m^+\) meeting at most \(D+1\) different energies each. Take probability vectors \(g(x)\) on the alphabet. Impose
\[
         \sum_x u_x u_x^*\le I,\qquad
         \alpha_x=\langle u_x,1\rangle\ge0,\qquad
                              \alpha_{\rm root}\ge 1/b.         \tag{MR6}
\]
3. In \(F_m^{\,q+1}\) put
\[
       C_x=(P_m u_x,(g_i(x)P_m u_x)_{i=1}^q),\qquad
       Y_x(t)=(P_m K_tu_x,(P_m A_i K_tu_x)_{i=1}^q).
\]
Require for every \(t\in I\) and all vectors \(z_x\in F_m^{\,q+1}\), taken zero outside the interior,
\[
\begin{split}
        \sum_x\langle z_x,Y_x(t)\rangle
        \ \le\ &\sum_x [\langle z_x,C_x\rangle]_+\\
              &+\sum_{\{x,y\}\ {\rm edge}}
                   [\langle z_x,C_y\rangle+\langle z_y,C_x\rangle]_+ .
\end{split}                                                       \tag{MR7}
\]
Here \([a]_+=\max(a,0)\). The output uses the full enlarged support in \(K_tu_x\) *before* applying the measured multiplier. Inserting \(P_m\) at that intermediate point would lose boundary terms.

**Theorem MT.** A common reversible bounded-degree comparison exists exactly when the preliminary test and every finite test above hold for one pair \(D,b\). The family may then be chosen Borel in \(t\). The tests are nested in \(m\) and do not require convergence of any proposed sequence of isometries. This is a necessary and sufficient test with finite data at each depth, not a bound on a sufficient depth.

**Support functions.** For fixed \(C_x\) the right side of (MR7) is the support function of the compact convex set of vectors on the interior
\[
                  \Big(\sum_y s_{xy}C_y\Big)_{x\ {\rm interior}},
\]
where one scalar \(0\le s_{xy}=s_{yx}\le1\) is used per edge and per loop. Indeed maximization separates over the edges and loops. Finite-dimensional separation proves membership in this set for \(Y(t)\). The inequalities are finite in the following sense. Restrict \(z\) by homogeneity to a coordinate box. Within each of the finitely many sign regions of the linear forms on the right, check just the vertices of the intersection with the box. For each such test the difference is a real exponential polynomial in \(t\) with finitely many frequencies from \(F_m^+\), including zero. Its maximum on a compact interval is tested at the endpoints and the finitely many roots of its derivative, unless that derivative is identically zero. The finiteness follows from Rolle induction. This describes the test for fixed candidate data, without claiming a real-algebraic decision procedure for the parameter search.

**Necessity.** Use the actual counting-coordinate analysis rows \(h_x\) and restrict to a ball about one positive-mass root in the common support graph. Project the rows to \(F_m^+\). These vectors satisfy (MR6) by the isometry, choosing \(b\) once. Their spectral supports have size at most \(D+1\) by one-jump interpolation. In (MR7) the actual symmetric counting entries are in \([0,1]\) because every reversible stochastic step is a contraction. The interior row identities of Lemma MR give the required membership exactly. No external energy outside \(F_m^+\) can contribute since the \(A_i\) are self-adjoint.

**Sufficiency.** Choose a countable dense time set and the corresponding feasible edge scalars at each level. Pass to a subsequence so that every fixed-radius rooted ball stabilizes up to compatible identifications. This is possible by finite branching of the bounded-degree rooted ball types, retaining the earlier identifications when passing to the next ball. The resulting graph can be finite or countably infinite. By diagonal compactness pass to limits of the finite spectral coordinates of all rows, the marks and all the chosen edge entries. The finite Bessel bounds give a contraction \(U\) from the reached space into counting coordinates with these limiting rows. The energy-support bound is closed on every finite collection of energies and hence persists. Its unit column \(\alpha=U1\) is nonnegative and nonzero by the root bound.

For any fixed input energy the row equations pass to the limit by finitely many neighbors in both the graph and the energy matrix. Thus for every chosen time, with \(S_t\) the symmetric edge matrix,
\[
              S_t U=U K_t,\qquad S_t D_i U=U K_t A_i ,
                           \qquad D_i=\operatorname{diag}g_i .    \tag{MR8}
\]
All the operators are bounded: for \(S_t\) the row and column sums are at most \(D+1\). The same equations admit a Borel choice on the full interval. For example the solution set in time times the product of edge intervals is closed, since each coordinate equation is a finite sum of continuous functions. Its fibers are compact, nonempty by the dense-time limit, and nested closed-ball selection works exactly as in EM.

Discard the vertices with \(\alpha_x=0\). Since \(S_t\alpha=\alpha\) and the entries are nonnegative, there is no edge of positive weight at any time from a discarded vertex to a remaining one. Symmetry gives the converse and (MR8) survives. Write \(U\) for the restricted contraction and \(G=U^*U\). The first equation gives \(G K_t=K_t G\); hence \(G1=c1\), \(c=\|\alpha\|^2>0\), since the unit eigenvalue is simple. Taking \(U^*\) on the second equation and using the adjoint of the first gives
\[
                      K_t U^*D_i U=K_t G A_i.
\]
Cancel by injectivity. The left compression after cancellation is symmetric, so \(G\) commutes with every \(A_i\) too. Cyclicity now gives \(G=cI\). This explains the one-sided Bessel inequality of (MR6): no part of an irreducible cyclic experiment can lose a different fraction of its mass in the limit.

Scale \(U\) by \(c^{-1/2}\), give site \(x\) mass \(\alpha_x^2/c\), and take transition probabilities \(S_t(x,y)\alpha_y/\alpha_x\). They are reversible and stochastic. The isometry and (MR8) give every mixed word by induction, starting at the unit and using \(U^*D_i U=A_i\) in the normalized convention. This proves MT.

**Deterministic variant.** For qualitative existence one can require the \(g(x)\) in all tests to be coordinate vectors. Indeed split each site of an actual comparison by the positive entries of its readout, assigning mass \(\pi_x g_i(x)\) and transition probability \(P_t(x,y)g_j(y)\) from \((x,i)\) to \((y,j)\). Reversibility is preserved and the common degree bound increases by at most a fixed factor and additive constant. Conversely a deterministic model is allowed in the original experiment. This change can alter the optimal degree or root bound, so keep the simplex version for fixed numerical parameters.

**Polynomial variant.** Equivalently choose an increasing sequence of finite time sets \(I_m\) with dense union in \(I\), and use just \(I_m\) at depth \(m\). The same diagonal argument recovers (MR8) on the dense union and gives all times by compactness. For each tested time the finite support-function inequality is an ordinary finite system of polynomial constraints after adjoining one scalar per edge and loop in \([0,1]\) as in its support-function proof. Thus neither continuous optimization nor infinitely many scalar words are needed inside one test. Only the finite spectral data enter its coefficients.

**Noise endpoint.** When the preliminary test holds, use the same windows with \(A_i\) replaced by \((1-\eta)A_i+\eta I/q\). At fixed \(D,b,m\) the minimum feasible \(\eta_{D,b,m}\in[0,1]\) exists. The finite graph choices are finite up to isomorphism, the contractions and simplex data lie in compact sets and each inequality is closed. At \(\eta=1\) the unit alone on a singleton passes. The feasible set is an upper interval: adding independent uniform letter noise to \(g(x)\) preserves the equations for the correspondingly noisier target. Restricting a larger ball and projecting to the smaller enlarged energy set gives exactly the previous finite test, so these minima increase with \(m\). Consequently the exact set of attainable noise strengths is
\[
                  \bigcup_{D,b\ge1}
                     [\,\sup_m\eta_{D,b,m},\,1\,] .              \tag{MR9}
\]
The original cyclic representation remains cyclic at every strength less than one. At one the word law is trivially realizable. If the preliminary test fails, only one is possible. Formula (MR9) decides endpoint inclusion as a quantified condition even when the width test of [N](noise.md) gives just the infimum. At arbitrary multiplicity the lower bound from (MR1) is independent of \(\eta<1\). In particular the additional obstruction in MG cannot be remedied by approaching one as closely as desired.

The two ingredients of the test serve different purposes. A local positive factorization such as (MR1) controls simultaneous access to many outgoing energies. It does not require the same finite family of neighbors to serve the unmarked and every marked propagation or to have mutually compatible reverse flows. The common edge expression (MR7) enforces precisely those additional requirements. The terminal-only count (MR5) omits both kinds of positivity information.

## 6. The exact content of the graph-free positive channel tests

Here is a transition-free intermediate test between the rank bounds and MT. It identifies precisely when one **countable** positive resolution works for all finite spectral sets and all word lengths simultaneously. It does not assert that any such resolution has the local reverse flows of (MR7).

Assume the preliminary finite-neighbor condition of §5. For a vector \(v\) of finite spectral support put
\[
     d_j(v)=\dim\operatorname{span}
       \{P_{\mu_l} A_{i_l}\cdots P_{\mu_1} A_{i_1} P_{\mu_0}v:
                                                     0\le l\le j\}.
\]
In particular \(d_0(v)\) counts its occupied energies. This is an all-direction test, stronger than just counting the nonzero terminal energies. Fix positive integer bounds \(k_j\). For a finite set \(F\) of energies let \(P_F\) project to their sum and let
\[
 \mathcal C(F,m)=\operatorname{cone}
   \left\{ vv^*: v=P_F v,\ \|v\|=1,\ d_j(v)\le k_j\ (0\le j\le m)\right\}.
\]
The generators are a compact set cut out by finitely many rank minors. Their traces are one, so the cone is closed and membership reduces to finite nonnegative combinations of at most \(1+\dim(P_F H)^2\) generators. For a specified noise strength write \(A_i^\eta=(1-\eta)A_i+\eta I/q\). For the path test use the original \(A_i\); the path spans agree for \(\eta<1\).

**Theorem MF.** The following are equivalent, without any multiplicity bound.

* For every finite \(F,m\) and every \(i\), the matrix \(P_F A_i^\eta P_F\) belongs to \(\mathcal C(F,m)\).
* There are countably many vectors \(v_x\in H\), each of finite energy support, assigned a single letter \(i(x)\), such that
\[
                 A_i^\eta=\sum_{x:i(x)=i} v_xv_x^*,
             \qquad d_j(v_x)\le k_j \quad\text{for every }j,x.    \tag{MR10}
\]

Their total covariance is the identity. Every reversible bounded-degree model on infinitely many clocks satisfies these conditions at \(\eta<1\) with \(k_j=(D+1)^{j+1}\) if the ball count convention starts with one root. Indeed the counting-coordinate rows, split by square roots of the site likelihoods, satisfy (MR10) by the one-jump observation of MR: each final energy projection costs a last jump and each product block \(A_iP_\lambda\) costs one. This also proves that the unmarked version with \(\sum_i A_i^\eta=I\) is necessary independent of noise below one.

**Proof.** Projection onto a finite set of input energies only removes possible initial terms, so each rank bound is preserved. This proves necessity from (MR10), using closedness. For the converse, exhaust the energies by finite sets and increase \(m\) to infinity. For each \(i\) take a finite decomposition at each stage, extending its generators by zeros outside the selected energies. Enumerate a global orthonormal energy basis by positive integers \(l\), and normalize each nonzero row by the weighted squared norm \(\sum_l 2^{-l}|v_l|^2\), giving that squared norm to its measure weight. The total measure weight is bounded by one, by the weighted trace of the effects. The weighted unit ball in the coordinate topology is compact metrizable, so a subsequence of the finite measures converges weakly. All coordinate products are continuous and bounded on this ball, giving the required covariance in the limit.

The limiting measure is supported on vectors with \(d_j(v)\le k_j\) for every \(j\). For each fixed \(j\), a violation is witnessed by a nonzero minor using finitely many words and coordinates, an open condition excluded eventually. In particular at most \(k_0\) energies occur, so every limiting vector is a genuine Hilbert vector. Partition by its exact finite support set of energies; there are only countably many possibilities. Within one such finite space, discard zero vectors and renormalize to ordinary unit length with the corresponding squared-norm weights. Their total weight is finite by that space's trace bound. The permitted unit directions, now allowing subsets of the given finite support, are compact even after **all** depth constraints, being an intersection of closed minor conditions on a compact sphere. Their integrated covariance is therefore a finite conic combination of permitted unit directions by convexity. Combining these lists gives countably many vectors. The sum identities first hold on finite spectral vectors by the coordinate pairing and then on all vectors by the isometric extension from the total covariance. This proves MF.

The width test (MR1) follows by applying the endpoint maps to the total covariance in (MR10). In the other direction the common starting-vector tests in MF also control independent directions inside one terminal energy, the marked positive weights and compatibility across different input energies. As a consequence at \(\eta<1\) any failure of the unmarked MF tests at every exponential cap excludes every nontrivial uniform-noise level. No such failure can be inferred just from the directed rank law, by MG.
