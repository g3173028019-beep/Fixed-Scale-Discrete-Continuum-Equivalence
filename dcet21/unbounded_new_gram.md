# UG. A converse from local Gram factorizations without a local identity resolution

**Guide.** Section 11 gives the short converse when a polynomial in the centered letters with zero constant term equals one. Only depth three is needed for rank-one transitions. Sections 3–4 give a different converse from local semidefinite tests. Section 6 treats bounded transition ranks, and Section 8 exhibits an exact obstruction to localization at support size three. The [grid packets](unbounded_new.md) distinguish these hypotheses from bounded-valence resolution of the identity.

## 1. The intrinsic data and conclusion

Use the all-order smooth high-rank setting of [UB](unbounded.md). Assume that the measured gradient algebra has differential rank \(d\) at one point. Fix real centered eigenletters \(f_1,\ldots,f_b\). We assume for now that
\[
           \operatorname{rank}\Pi_\mu M_p\Pi_\lambda\le1
                       \quad\text{for all }\mu,\lambda,p>0
                       \text{ and also for energies zero}.        \tag{UG1}
\]
Here and below \(p>0\) indexes only the nonconstant probes. If a choice of eigenbasis is required it can be made entirely on the recovered band. This rank condition bounds the rank of a transition. It permits arbitrarily many output energies at a level and unbounded spectral multiplicities. Section 6 gives a replacement using grouped features of bounded rank.

At a fixed energy \(\lambda\), introduce one label \(i=(\lambda,\mu,p)\) for each nonzero arrow \(B_i=\Pi_\mu M_p\Pi_\lambda\). Write \(r_i\) for a unit vector spanning \(\operatorname{ran}B_i^*\subset H_\lambda\), and \(\bar i=(\mu,\lambda,p)\). Then
\[
                         B_i=a_i r_{\bar i}r_i^*,\qquad a_i\ne0 .
\]
The signs of the vectors do not affect the tests. Give the labels a graph \(\Gamma\) by joining \(i\) to \(\bar i\) and joining labels at a common initial energy when \(\langle r_i,r_j\rangle\ne0\). The Gram matrix at \(\lambda\) is
\[
                C_\lambda=(\langle r_i,r_j\rangle)_{i,j\in I_\lambda}.
\]
We require finite \(I_\lambda\) for each \(\lambda\). This is necessary under [UJ7](unbounded_channel.md), since finitely many tested vectors span \(H_\lambda\) and each has finitely many first outputs. The \(r_i\)'s span \(H_\lambda\). Indeed all the \(M_p\) jointly have trivial kernel on each energy, since a nonzero smooth eigenfunction cannot be supported on the common zero set of the measured letters. For this last assertion the nonzero set of just one nonconstant eigenletter is dense by unique continuation, and all vectors of \(H_\lambda\) are continuous.

Define a finite semidefinite constraint at each \(\lambda\). For one fixed integer \(l\ge1\) ask whether
\[
            C_\lambda=\sum_{\substack{S\subset I_\lambda\\
                           \operatorname{diam}_\Gamma S\le l}} C_{\lambda,S},
      \qquad C_{\lambda,S}\succeq0,\qquad
                 \operatorname{supp} C_{\lambda,S}\subset S\times S .
                                                                  \tag{UG2}
\]
The distance can use other energies. This condition is invariant under the independent choices of sign of the \(r_i\). It differs from the identity resolution of UB. Our new factors are local only after taking their scalar products with the transition directions.

**Theorem UG.** In this rank-one setting the following hold.

1. Existence of an admissible comparison in dimension \(n\) implies \(V_\Gamma(k)=O((1+k)^n)\). This follows more generally from UJ7 with exponent \(n\). In fact (UJ7) at fixed exponent \(a\) implies \(V_\Gamma(k)=O((1+k)^a)\), and the qualitative condition \(V_\Gamma(1)<\infty\) alone implies
\[
                     V_\Gamma(k)\le C(1+k)^{2d-1}.               \tag{UG3}
\]
2. Suppose (UG2) holds. Then finite admissible dimension is equivalent to \(V_\Gamma(1)<\infty\), or equivalently to UJ7 at some finite exponent. In the finite case, with \(\rho=\limsup\log V_\Gamma(k)/\log k\),
\[
          \max(d+1,\lceil\rho\rceil)\le n_*
                      \le\lfloor\rho\rfloor+1\le2d .             \tag{UG4}
\]
The lower dimension at a positive integral \(\rho=k\) suffices under \(V_\Gamma(R)=O(R^k/\log^b(2+R))\) for some \(b>k+1\).
3. Under the complex null-direction condition of [UV](unbounded_symbol.md), if (UG2) holds, the exact answer is \(d+1\) when \(V_\Gamma(1)<\infty\), and infinity otherwise.
4. Condition (UG2) follows if every level has a Parseval family each of whose members is active on at most two features, meaning \(\#\{i:\langle r_i,v\rangle\ne0\}\le2\). At arbitrary support sizes it follows from sparse positive decomposition on a chordal completion whose additional edges all have bounded \(\Gamma\)-length. Section 8 shows that three active labels no longer suffice for (UG2) in general, even in packets of uniform linear growth. In particular a forest of same-level Gram edges suffices. Two more local criteria are given below. The finite grid packets of [UX](unbounded_new.md) admit (UG2), while they have no uniform-valence resolution even in the broad signed sense.

These criteria are geometric restrictions on a proposed converse, not deductions that all smooth data satisfy (UG1)–(UG2). Sections 5–6 extend the argument to higher ranks. The overlap growth obstruction there does not require local Gram factorizations.

## 2. Necessary control and a geometric count

At a fixed exponent \(a\), UJ7 gives, inside each \(H_\lambda\), a finite spanning family whose individual projected orbits through length \(k\) have dimension at most \(C(1+k)^a\). This follows by taking a convex combination for the identity. For \(i\) choose one such starting vector \(v\) with \(\langle r_i,v\rangle\ne0\). Two projected letters \(B_i^*B_i\) carry \(v\) to a nonzero multiple of \(r_i\). To follow a reversal edge use \(B_i\). To follow an overlap edge \(i\to j\), use \(B_j^*B_j\) on \(r_i\). Thus every label \(j\) within \(k\) steps gives a nonzero output at the **target energy** of \(B_j\), by a further single use of \(B_j\), at total cost at most \(2k+3\).

This count needs a bounded valence estimate first. For \(k=1\) consider only overlap neighbors of \(i\). Their initial energy is fixed at \(\lambda\), so at most \(b\) labels have the same target energy. Distinct target energies give orthogonal nonzero outputs. Thus \(V_\Gamma(1)\) is uniformly bounded, including the one reversal neighbor. For general \(k\), color the graph of same-level overlaps in at most \(V_\Gamma(1)\) colors. Distinct labels in one color give orthogonal \(r_j\)'s, also across different starting energies. The earlier argument ending at \(r_j\) now bounds
\[
             V_\Gamma(k)\le V_\Gamma(1)\,C(2k+3)^a .
\]
In fact one may start with a single prescribed-depth cap \(C_{2k+3}\) of UJ7 after establishing bounded valence by \(C_5\). Nothing here uses a uniform lower bound on overlaps.

For (UG3), suppose \(V_\Gamma(1)\le D\). At each energy color as above. The argument of [V](lead_valence.md) can now be applied without assuming a uniformly conditioned frame. On any one energy choose an arbitrary basis among the \(r_i\)'s. Each \(r_i\) has at most \(D\) output directions under each \(M_p\), and each output direction is another \(r_j\). Thus every member of the gradient algebra sends each \(r_i\) to at most a bounded number of different energies. 

By the [spanning theorem](lead_spanning.md) these are precisely the hypotheses needed for the positive reached kernel and the differential normal form of V. There is also a direct proof in our rank-one case. We include it to make the conditioning issue explicit.

Take the weighted family \(|a_i|r_i\). Its frame operator at \(\lambda\) is
\[
         \sum_i a_i^2 r_i r_i^*
              =\sum_p \Pi_\lambda M_p^2\Pi_\lambda
                                         \quad\text{on }H_\lambda .
\]
The upper frame bound is uniform. The lower frame bound is at least \(c(1+\lambda)^{-C}\), with constants for the smooth source. Choose one nonzero eigenletter \(f\). On the closed manifold there exist \(C,\alpha>0\) with
\[
                      \mu\{|f|<s\}\le C s^\alpha\quad (0<s<1).
\]
Indeed by strong unique continuation some finite derivative in some coordinate direction is nonzero at each point of the zero set, after a fixed linear change in a chart. A finite collection of boxes suffices, each with a derivative of order \(m\) bounded below in absolute value along parallel lines. The one-dimensional sublevel length is \(O(s^{1/m})\). For a subset of length \(l\) in one such line choose \(m+1\) points with pairwise separation at least \(l/(3m)\) by successive exclusion of intervals. The divided difference is bounded by \(C_m s/l^m\) and equals the \(m\)-th derivative at some intermediate point divided by \(m!\). Integrate over the other coordinates. The complement of the boxes has \(|f|\) bounded below. Now every unit vector in \(H_\lambda\) has sup norm bounded by \(C(1+\lambda)^C\) by elliptic regularity. Take \(s=c_0(1+\lambda)^{-C'}\) with \(C'\) sufficiently large and \(c_0\) small so the \(L^2\) mass on this sublevel set is at most \(1/2\). This proves the polynomial lower bound.

The weak frame argument of V now applies by taking a sufficiently large fixed power of its determinant as in [H](lead_horizontal.md). At each energy the sum of squared norms of the weighted frame is at most \(C\dim H_\lambda\). The Hilbert–Schmidt norm squared of a tested operator is at most \(C(1+\lambda)^C\) times its squared action sum on that frame. In H each fixed power \(l\) of the ordered differential determinant saves \(l\) derivative orders on every frame vector, by moving the rightmost annihilating column factor to act first and paying a commutator with the whole suffix, then continuing to the left. Thus the polynomial conditioning loss is absorbed by any \(l\) sufficiently large relative to its exponent and \(d\). The symbol test yields the same vanishing. Alternatively use the coordinate waves on a rank-\(d\) patch of V, making the loss \(o(R^{d+2p})\) in squared Hilbert–Schmidt norm for nominal order \(p\). The sigma-field argument of V needs only algebraic spanning in each energy. Consequently the reached kernel is positive and the uniform count of differential words through length \(k\) on a single eigenspace is \(O((1+k)^{2d-1})\).

For a fixed label \(i\), each \(M_p r_i\) is supported in the sum of at most \(D\) output energies and lies in the span of the corresponding terminal vectors \(r_{\bar j}\) for overlapping starting labels \(j\). A single arrow to one such vector can therefore be simulated by a polynomial in \(L\) of degree at most \(D-1\) after applying \(M_p\), since the relevant \(j\) is uniquely specified by the target energy, starting energy and \(p\). Reversal and overlap paths from \(r_i\) to any \(r_j\) through \(k\) edges now have cost \(O(k+1)\) as differential words. The color argument gives (UG3).

The same proof with [UV](unbounded_symbol.md) gives the improved bound \(O((1+k)^d)\) under its complex null-direction hypothesis. Indeed each \(r_i\) has uniformly bounded spectral spread after every fixed multiplication in the gradient algebra, so the simultaneous finite-type equations of UV apply to its line. Their differential coefficients have uniform filtration complexity independent of the energy differences. The lower bound \(d+1\) for realizations is [C](../dcet2/lead_cost.md).


## 3. Positive realization from the Gram matrices

Assume now (UG2) and \(V_\Gamma(1)\le D\). Factor each positive matrix in (UG2) into at most \(|S|\) outer products of real vectors supported on \(S\), or omit it when zero. At a fixed level let \(W_\lambda\) be the matrix with these vectors as rows. The identity \(W_\lambda^* W_\lambda=C_\lambda\) gives an isometry \(Q_\lambda\) from \(H_\lambda\) carrying \(r_i\) to the \(i\)-th column of \(W_\lambda\). Indeed equality of Gram forms gives the same null relations and the directions span \(H_\lambda\). Take \(Q=\bigoplus Q_\lambda\), and use the diagonal energy on the new rows. Each column has support of uniformly bounded cardinality. For a given \(i\), each relevant set \(S\) is a subset of the \(l\)-ball about \(i\), with boundedly many possibilities and bounded rank cost. Each row can be assigned any one incident label as its location in \(\Gamma\). The number of rows assigned to a given label is uniformly bounded.

The symmetric matrix \(\widehat M_p=Q M_p Q^*\) has bounded displacement on this graph, since it is the sum of the matching rank-one arrows between the corresponding column supports at reversed labels. The maximum displacement is \(2l+1\). Distinct rows of the lifted model can be kept as separate points with one additional edge of bounded cost within each fiber. The number of rows at any given energy is \(O(\dim H_\lambda)\), since \(\# I_\lambda\le D\dim H_\lambda\) by coloring overlaps. There is **no requirement** that \(QQ^*\) itself have bounded displacement.

To apply [S](../dcet2/lead_spectral.md), one can include inactive dummy slots at all unoccupied vertices in \(\Gamma\) and use the old graph as the core geometry. There is no need to attach new energy variables to these empty addresses. More explicitly, take the graph with one auxiliary vertex at each label of \(\Gamma\), containing that graph and with each actual row attached to its assigned label. The power graph for a fixed radius contains all multiplier edges between rows. Its uniform growth has the same upper estimates by bounded displacement and bounded fibers. It is connected. In fact two different components of the original label graph would span orthogonal reducing spaces, since the reversal arrows stay inside and nonorthogonal labels share a component. This contradicts cyclicity from the simple unit space. Every low cut has polynomially many old rows by the count above, and may be surrounded by one extra layer of auxiliary vertices at fixed cost.

Delete the extra low directions through the core energy threshold as in [UB, Sections 5–6](unbounded.md). All old high entries are retained, every new low-to-high interaction has old distance one to the core in the power graph, and the old core distances are used for every other row. The construction in S uses the whole connected graph for its moving types, including the auxiliary addresses, and only actual rows for the isometry and the conditional variables. For clarity, when making a profile at an actual noncore row, average on the graph ball of all types including auxiliaries as in S, keeping one additional type per auxiliary vertex in each geometric count. The weight, valence and occupancy bounds only use that larger graph's growth. The low pure coordinates are the original smooth eigenfunctions. The other rows use the sign representation of UB. The absolute heat tail bound there follows from the same polynomial enlarged energy count and the individual spectral sup bounds. The sign variables supply exactly the compressed triples of \(\widehat M_p\) even if \(QQ^*\) is dense. The compression columns on physical inputs satisfy \(\widehat M_p Q=Q M_p\), giving the correct propagated identities. This proves sufficiency in every \(n>\rho\) and at the stated logarithmic endpoint, with one common fully positive cutoff comparison on any prescribed compact interval of positive times. Finitely many eigenletters are used, and no spectral-gap ratio estimate enters.

## 4. Local Gram tests

A fixed-level Parseval family \((v_j)\) with at most two active labels per term gives a decomposition
\[
             C_\lambda=\sum_j
              \big(\langle r_i,v_j\rangle\big)_i
              \big(\langle r_i,v_j\rangle\big)_i^\top .
\]
Group the terms according to their support. For a pair of distinct labels with inner product zero, the grouped off-diagonal entry is exactly zero, since no other support can contribute to that entry. Thus that pair contributes only a positive diagonal, which can be split into two singletons. The remaining pairs already have graph distance one. This proves (UG2) with \(l=1\). The argument allows countably many rows because the grouped entries converge absolutely by Cauchy–Schwarz.

More generally suppose that on each fixed level the same-level Gram graph has a completion with a perfect elimination ordering, and all extra edges have \(\Gamma\)-length at most a constant \(l\). A perfect elimination ordering means that the remaining neighbors of the first vertex form a clique at every elimination step. A finite chordal graph admits such an ordering. For completeness, this follows by induction from the existence of two nonadjacent simplicial vertices in a noncomplete chordal graph. In disconnected graphs take simplicial vertices in distinct components. In a connected noncomplete graph choose a minimal vertex separator of two nonadjacent vertices. It must be a clique, since two nonadjacent vertices in the separator can be joined by chordless paths in each of the two separated sides and would give an induced cycle of length at least four. For each side the induced graph together with the separator is smaller, and has a simplicial vertex outside the separator, either by completeness or by the induction hypothesis and the clique condition. Such a vertex remains simplicial in the whole graph. This gives the induction.

At each positive pivot in this ordering subtract the outer product of that column divided by its diagonal square root with itself. The remaining matrix is positive by the Schur complement, and supported on the remaining completion graph since the pivot neighbors form a clique. A zero pivot has zero row and can be skipped. All rows so obtained have uniformly bounded diameter in \(\Gamma\), establishing (UG2). For forests one may just remove leaves.

Another useful criterion is the existence of any positive \(b_i\) such that
\[
              \sum_{j\ne i}|(C_\lambda)_{ij}| b_j\le b_i .
\]
For each nonzero pair allocate the off-diagonal entry and the two diagonal contributions \(|(C_\lambda)_{ij}| b_j/b_i\) and \(|(C_\lambda)_{ij}| b_i/b_j\). The pair matrix is positive of rank one, and the remaining diagonal is positive. This also gives (UG2) at radius one.

On a central packet of UX the directions \(r_i\) are the normalized edge differences. Their Gram matrix is \(dd^*/2\). The columns of \(d/\sqrt2\), one for each vertex, give an exact decomposition with support on cliques of incident edges and diameter one. At a singleton energy all overlapping nonzero labels form one clique. This explains why the Gram criterion succeeds without a sparse identity resolution. The smooth conclusions of UG apply only when the smooth hypotheses hold, as emphasized in UX.


## 5. Converse from low active counts and higher-rank channels

These local criteria extend beyond rank-one transition matrices. For each **ordered nonzero** block \(\Pi_\mu M_p\Pi_\lambda\), take its singular value decomposition in the two energy spaces. Match it to its transpose by reversing the left and right singular vectors, and at \(\lambda=\mu\) use the ordinary real symmetric diagonalization with signed eigenvalues. Let \(i\) now include the singular index and use all such singular directions in the same-level Gram test. Make the reversal and overlap graph exactly as in Section 1. It remains intrinsic in the sense that bases in repeated singular spaces are chosen on recovered data. Assume for now only that every level has finitely many incident nonzero blocks. This follows from UJ7. Also assume every original arrow between two specified energies has rank at most a common finite \(s\).

**Theorem UG-S.** If these choices are made with simple nonzero singular values on each arrow, all conclusions of UG hold with the same exponents and altered fixed constants. The local criteria in UG refer to the resulting singular-direction labels. The same holds for repeated singular values under the following test. On the corresponding singular subspace of each arrow there is a list of real symmetric measured operators leaving it invariant whose restrictions generate a real algebra containing the projections onto the singular lines used in its decomposition. The operators may depend on the pair of levels, but each must be a linear combination of loops of uniformly bounded length starting at the corresponding energy. The singular-line condition is needed in the direction from measured products to \(\Gamma\) in this particular test. It is removed in Section 6.

**Proof.** On a source energy at which \(B=\Pi_\mu M_p\Pi_\lambda\) is nonzero, \(B^*B\) has rank at most \(s\). Projecting onto one of its positive eigenvalues is a polynomial in \(B^*B\) of degree at most \(s\), interpolating also at zero. On the selected eigenspace, which has dimension at most \(s\), the additional algebra expressions are linear combinations of words of degree at most \(s^2\), by stabilization of spans. Thus the projection onto any \(r_i\) is a real linear combination of uniformly bounded-length original paths, applied after the spectral selection. To follow a reversal edge use the prescribed \(B\) on this vector. To follow an overlap select the next initial direction by its bounded-length projection. The UJ7 rank argument and coloring are unchanged with a fixed factor of \(s\) in counting labels at the same initial and final energies.

Conversely bounded degree ensures that each \(M_p r_i\) is a sum of boundedly many terminal directions. Every bounded-length path, including the projection polynomials just described, can be simulated at bounded differential cost on each \(r_i\) by interpolating on the uniformly bounded number of occupied energies in each prefix. The frame-operator formula and its polynomial lower bound remain true, since the singular value expansion gives the same identity on summing squares. The proof of (UG3) and the improved null bound follow as before. Under (UG2) the positive realization uses the singular rank-one terms exactly as in Section 3. This proves UG-S.

## 6. Removing the singular-line selection entirely

There is a basis-free test involving only the **ranges** of the original transition blocks. At each energy use one label \(i=(\lambda,\mu,p)\) for each nonzero original transition \(B_i\). Let
\[
       F_i=\operatorname{ran}B_i^*,\qquad P_i=\mathbf1_{(0,\infty)}(B_i^*B_i).
\]
Assume that \(\dim F_i\le s\) uniformly. Use on the spaces \(F_i\) these arrows, together with their adjoints and identities:

* a reversal \(B_i|_{F_i}:F_i\to F_{\bar i}\),
* an overlap \(P_j|_{F_i}:F_i\to F_j\) for labels at the same initial energy.

Let \(\mathcal D_i(k)\) be the dimension in the **orthogonal sum** of the \(F_j\) of all values of composable products of length through \(k\) on \(F_i\). Use the conventions of AM, and put \(\mathcal D(k)=\sup_i\mathcal D_i(k)\). No measured resolution of the identity has been assumed. Use [AM](../dcet2/audit_multiplicity.md) to choose bases of the \(F_i\) whose scalar graph \(\Gamma_*\) for this arrow list has controlled actual paths. For (UG2) use the Gram matrix of all those basis vectors at each original energy. Its off-diagonal graph edges are exactly the nonzero scalar overlap arrows between different labels. In particular this test never includes \(QQ^*\) as an additional interaction on the final grid.

**Theorem UG-B.** With these conventions, suppose the diameter constraint (UG2) holds for the chosen bases in \(\Gamma_*\). Then a finite \(n_*\) is equivalent to
\[
               \sup_i\#\{j:\lambda_j=\lambda_i,\ P_jP_i\ne0\}
                         <\infty .                              \tag{UG5}
\]
It is also equivalent to UJ7 at some finite exponent. The bounds (UG4) hold with \(\rho=\limsup\log\mathcal D(k)/\log k\), and the null-direction conclusion holds without any additional singular-line selection condition.

**Proof.** The projection \(P_i\) is a polynomial of degree at most \(s\) in \(B_i^*B_i\). Thus each arrow in this new graph acts by a uniformly bounded-length original word combination. Assume UJ7 at exponent \(a\). For any \(i\), project at most \(s\) test vectors to \(F_i\) giving a basis, since the test vectors span their energy. For any \(j\) with \(P_jP_i\ne0\), some such projected vector has nonzero image under \(B_j\). The original projected orbit cap at a fixed length suffices to bound the number of \(j\)'s, since each target energy gives at most \(b\) labels on this fixed level. This proves (UG5) without any choice of lines.

Coloring the overlap graph gives finitely many orthogonal classes of \(F_i\) at each energy, using (UG5). Thus projecting the same tested bases through longer lifted paths costs only one fixed factor for remembering the final label, and \(\mathcal D(k)\le C(1+k)^a\). Necessity of the lower dimension exponent follows.

Conversely every vector in \(F_i\) is taken by any one letter into a sum of a bounded number of \(F_{\bar j}\), using (UG5). The rank-one frame bound in Section 2 is still available by taking the singular frames of these same block ranges with the singular values as weights. Those vectors need not be the eventual bases of AM. A bounded number of letters on these vectors occupies uniformly boundedly many energies, and thus V applies. The original words expressing the new arrows can be interpolated at bounded differential cost on a whole \(F_i\), precisely as for UG-S. Hence \(\mathcal D(k)\le C(1+k)^{2d-1}\) by V, the bounded initial rank and the coloring. The improved exponent holds by UV. AM now gives \(V_{\Gamma_*}(k)\le s\mathcal D(C_s(1+k))\) and the converse bound \(\mathcal D(k)\le s V_{\Gamma_*}(k)\).

Under (UG2) the factorization of Section 3 still gives the isometry \(Q\), and the blocks \(B_i\) have entries between the corresponding basis vectors and their reversal target vectors. Nonzero entries are precisely scalar reversal edges, so their application after compression still has bounded displacement. The number of enlarged coordinates of energy \(\lambda\) is \(O(\dim H_\lambda)\) by coloring and bounded size of the factorizations. Distinct connected components of \(\Gamma_*\), if any, span orthogonal subspaces invariant under the original spectral projections and observed letters, by the explicit expansion via the reversal arrows. The cyclic unit therefore gives a single component. Apply Section 3. This proves UG-B.

Finally, the restriction to AM bases in (UG2) can be weakened by allowing an arbitrary scalar basis at each \(F_i\), provided one separately verifies the polynomial growth bound of the corresponding scalar graph. The AM choice is what gives the uniform radius estimate automatically. In either approach no bounded-rank loop resolution of the identity on the underlying energy spaces is needed.


## 7. Independent check of the reached-space block-rank method

The above direct proof with a polynomially conditioned frame is special to the transition directions with bounded overlap. The more general [spanning argument SV](lead_spanning.md) passes the following check in the presence of a single point of full gradient rank. We give details on the potentially problematic multiple-sheet lower bound. The only spectral estimate used for the upper rank is the ordinary ambient Weyl bound. No assumption of a separate local spectral counting law on the reached subspace is necessary.

Use the functions \(u=(u_1,\ldots,u_d)\) and \(a=\det\Gamma(u,u)\) of V at a regular point. All these functions lie in the gradient algebra. At a fixed regular \(u\)-value choose a smooth cutoff \(\chi(u,a)\) supported near that value and with \(a>\varepsilon\), equal to one on a small neighborhood in the desired sheet. More explicitly, the compact set over the chosen \(u\)-value where \(a\ge\varepsilon/2\) consists of finitely many points by local invertibility. Choose disjoint open inverse-coordinate charts around them and a common open \(u\)-box on which the inverse branches are defined. On a smaller box, compactness of the complement ensures that every point with \(a\ge\varepsilon\) belongs to one of these disjoint charts. Restricting the amplitude to this box gives a uniform bound on the number of sheets, with uniform Jacobian bounds. Crucially the entire amplitude, and every wave multiplied by any smooth function of \(u\), belong to the reached space by the sigma-field result of V. A spatial restriction to one of the sheets may fail this requirement. Make such a restriction only on the **output**.

Use SV's translated operator matrix \(Q_h\) and indicator \(E_h\). The rank upper bound
\[
                  \operatorname{rank}(Q_h E_h^{\oplus N})
                                  \le C K h^{-d}
\]
uses only the span on each energy. Indeed on a chosen basis input the output column on the \(i\)-th row at time \(t_i+t_j\) factors as a sum of exponentials in \(t_j\) with at most \(K\) different output energies. The estimate is independent of \(N\), of the real times, and of all basis norms.

Disjoint \(u\)-cubes of side \(c=\sqrt h\) and frequency mesh \(2\pi c\,\mathbb Z^d\) give the packets of SV Section 3. Normalize the interior amplitude in the unit cube to have \(L^2\) norm one. The squared norms of the restrictions to our selected sheet are bounded below by the minimum coordinate volume density on a compact box. For a Bessel bound on these restrictions, let \(w(y)\) be that density and cut the input into the disjoint cells. At a cell \(\nu\) the Fourier coefficients are the coefficients on the unit cube of the functions \(c^{d/2}\psi(z) w(y_\nu+cz)g(y_\nu+cz)\), with the amplitude conjugated as appropriate. Parseval and summing cells cost at most \(\|\psi\|_\infty^2\sup w\) times the input squared norm. For channel-valued packets tensor with any orthonormal family depending on the cell-frequency pair. Applying ordinary finite-dimensional Bessel first at that pair and then summing the scalar bounds over the channels preserves this same constant. Thus there is no factor \(N\) in the bound. The full packet norms are bounded uniformly by summing over the fixed number of sheets.

At every sheet center the frequency covector is \(\sum_j\xi_j du_j\). Choose the fixed spectral cap above their maximum squared norm on the enlarged compact support by a positive amount. The sheetwise estimate \(\|(h^2 L-p_{\nu k})w_{\nu k}^{\rm sheet}\|=O(c)\) follows from differentiating in \(u\) and the smooth coefficients, including the fixed amplitude. Use the spectral theorem on the **ambient** space for each such piece. Reassemble the finitely many pieces before identifying the result with \(E_h w_{\nu k}\). This proves the \(O(c)\) truncation estimate in the correct input space even if the sheet energies differ. Applying the bounded \(Q_h\) at a fixed time list preserves the \(o(1)\) error. The fixed-time Egorov and packet symbol formula of SV then supplies the desired matrix on one sheet. Contributions from the other sheets vanish there to \(o(1)\) since compactly cut off conjugation gives a pseudodifferential operator, and these inputs have disjoint compactly separated spatial supports. This argument uses no propagation bound on the cutoff time; limits are taken for a fixed list.

Let the matrix symbol on the sheet have singular value \(\sigma>\eta\) at a center. The full input packet tensored with the right singular vector divided by \(\sigma\), after projection and application of \(Q_h\), approximates the restricted packet tensored with the corresponding left vector to \(o(1)/\eta\) on the selected sheet. The range after **output** restriction has dimension at most \(CKh^{-d}\). Each selected projected output vector has squared norm bounded below by a fixed positive constant for small enough \(h\). The channel Bessel bound then proves that the sum of the singular-value counts times \(h^d\) is bounded independently of \(N,\eta\) after taking the limit for fixed \(N,\eta\). Since one cell of the product mesh has volume \((2\pi)^d h^d\), lower semicontinuity gives precisely (SV2). Monotone convergence over a nested sequence of rational lists does not require any estimates uniform in the Egorov times.

The last passage of SV avoids the pitfall that pointwise vanishing of sufficiently high Hankel minors at one time could concern a jet which fails to equal its Taylor series. Almost-everywhere finite rank for the matrix of **translates** gives actual finite trigonometric restrictions first. At a fixed base point the homogeneous velocity determinants of arbitrarily high order have a common-tail zero set of positive measure for some finite tail, hence vanish as polynomials. To make this uniform in the origin take a positive-volume set of good origins with a common tail, and use \((x,v)\mapsto(x,\exp_x v)\). This smooth map between equal-dimensional manifolds is surjective by compactness and completeness, and carries local null sets to null sets. For almost every pair with second point in that set there is a good segment. On any such good geodesic the largest nonzero leading determinant is the actual frequency count, unchanged by time shift. The positive-measure endpoint set gives a positive-measure velocity set at almost every starting point by the same null-set observation. The uniform high determinants vanish there, then on all velocities by polynomiality, and everywhere by continuity. The interval recurrence proof of DR now applies. This verifies SV and its use in Section 2 without a conditioning assumption.



## 8. Arbitrary Gram support extensions and an exact obstruction to locality

The metric used in (UG2) can be replaced by any larger-edge graph \(\Gamma'\) on the same labels, retaining all reversal and original overlap edges. If its uniform exponent is \(\rho'<\infty\), the proof of Section 3 goes through with \(\Gamma'\) and gives \(n_*\le\lfloor\rho'\rfloor+1\) or the logarithmic endpoint bound when applicable. The lower bound still uses the original \(\Gamma\). In particular one may add edges to accommodate a chosen decomposition whose factor supports are not local in the original graph. It is enough to add a clique on the support of every factor. The infimum over such decompositions and extensions provides another upper exponent. A matching choice \(\rho'=\rho\) recovers (UG4). This observation applies also in Section 6.

Here is an example showing that this freedom matters even for uniformly bounded-degree one-dimensional packets. It is entirely finite-dimensional at each size. For \(N\ge5\) on the cycle of length \(N\), let \(\sigma_j=1\) except \(\sigma_{N-1}=-1\), and define
\[
        C_{jj}=1,\qquad C_{j,j+1}=C_{j+1,j}=
                        -\frac{\sigma_j}{2\cos(\pi/N)} ,
\]
with indices modulo \(N\) and all other entries zero. The functions \(e^{i(2l+1)\pi j/N}\), \(0\le l<N\), are the character basis for the antiperiodic boundary condition. Thus the eigenvalues are \(1-\cos((2l+1)\pi/N)/\cos(\pi/N)\), all nonnegative, and \(\operatorname{rank} C=N-2\). Use any unit real vectors \(r_i\) of Gram matrix \(C\) spanning \(E=\mathbb R^{N-2}\). As in [UX](unbounded_new.md) attach one leaf energy per label with the off-diagonal arrow from \(E\) to it given by \(r_i^*\), and an arbitrary bounded diagonal on the leaves. All transitions have rank at most one, including the leaf diagonals. The natural graph of labels at the central energy is the cycle. Leaves and their diagonal labels add only bounded pendants, with no shortcuts.

**Local obstruction.** No positive factorization of \(C\) can have every factor supported in a set of cycle diameter \(\le l\) when \(3l<N\). On an ordered pair \(i,j\) of distance at most \(l\) let \(\tau_{ij}\) be the product of edge signs on the unique shortest arc. On any set of diameter at most \(l\), these pair signs factor as \(u_i u_j\) with \(u_i=\pm1\). Indeed the composed three shortest arcs on any triple have total length at most \(3l<N\), hence winding zero and sign product one. Fix one base index to recover the signs. Conjugating each proposed positive term by its own diagonal sign matrix preserves positivity and multiplies every covered pair by the same factor \(\tau_{ij}\). Thus the resulting sum would have to be the matrix with all edge coefficients \(-1/(2\cos(\pi/N))\). That matrix is negative on the constant vector. This contradiction proves a lower bound \(N/3\) on the necessary diameter. The original graph itself gives the trivial upper bound \(\lfloor N/2\rfloor\).

**Small support and polynomial growth.** In contrast, there is always a factorization with supports of size at most three, on a graph extension with uniform linear ball growth. Successively eliminate the two ends of the ordered path \(0,\ldots,N-1\) alternately, joining the new ends after each removal. At every elimination the remaining graph is a cycle, an edge or a singleton. Thus Section 4 gives the three-coordinate factorization. Its graph extension consists of the original cycle and the chords between the two ends of each remaining interval. The map \(j\mapsto\min(j,N-1-j)\) has fibers of size at most two and changes by at most one across all these edges, giving the asserted growth bound. This also proves the **sharp** smallest possible support size, namely three. A size-two decomposition would imply a radius-one decomposition by Section 4, which is impossible.

Every factorization into rows supported on at most three labels gives a Parseval family at the central energy with the same bound on the number of active labels, by the isometry argument in Section 3. Thus UJ7 holds with exponent one, by following the lifted finite-propagation multiplier on the zigzag extension. Alternatively dyadic packet attachment at the positions \(2^j\), with packet lengths \(2^j\), gives uniform linear growth of the resulting infinite graph. The proof of UX Section 5 applies unchanged with \(d\) replaced by the feature analysis map \(E\to\mathbb R^N\), with \(d d^*=C\) and exponent \(N-2\) in the characteristic polynomial in place of \(N-1\). The nonzero overlap graph is connected, the feature map has full column rank, and its norm is uniformly bounded. A single infinite cyclic spectral example therefore has high-rank minimum **two**, with no local factorization of its original label Gram matrices at any fixed diameter. The lower bound follows from the common unit argument along the spine, the upper from the extended graph and US. This is another abstract spectral example, and does not specify a smooth Laplacian.

These packets separate uniform sparse support from uniform support diameter. In particular (UG2) on the original graph is a useful sufficient hypothesis. UJ7 alone does not imply it by finite-dimensional linear algebra, even at active support size three. Allowing alternative support extensions is essential for a broader converse.



## 9. Conditioned transition bases need no Gram hypothesis

The following sufficient condition is stronger than spanning but does not refer to any channel or joint support projection. In UG or UG-B assume the original vectors \(r_i\), or the bases of the \(F_i\) there, together form Riesz bases at each energy with uniform Riesz constants. Equivalently the original ranges form a direct-sum decomposition with uniformly bounded coordinate maps in the Hilbert direct-sum norm. Then the Gram condition follows from finite valence (UG5), so a comparison in the two stated regimes exists exactly when the first overlap count is bounded. In the null case the answer is precisely \(d+1\) or infinity. Orthogonality of the transition ranges is not required.

Indeed the Riesz condition is independent of orthogonal choices within each \(F_i\). Use the AM bases in UG-B. The uniform upper growth bound gives at most \(C(1+R)^C\) labels per graph ball. Write \(A\) for the same-level Gram matrix. Its spectrum lies in \([a,b]\), \(0<a<b<\infty\), with fixed constants, and it has propagation one in the chosen extended label graph. Choose a real polynomial \(p_N\) of degree \(N\) approximating \(\sqrt{t-a/2}\) on \([a,b]\) with error \(C e^{-cN}\), using its Taylor series about \(b\) with radius \(b-a/2\). Then
\[
           A=p_N(A)^2+(a/2)I+Z,\qquad
                  \|Z\|\le C'e^{-cN},\qquad \operatorname{prop}Z\le2N .
\]
The absolute row sums of \(Z\) are at most \(C''(1+2N)^C e^{-cN}\). Fix \(N\) large enough for this to be below \(a/2\). The first square admits a decomposition into positive terms on radius-\(N\) balls by splitting its intermediate coordinate. The remainder is diagonally dominant. Allocate each off-diagonal pair its normalized two-coordinate positive correction as in Section 4 and fill the diagonal. This proves (UG2) at some fixed diameter. In the argument a coordinate change within an entire \(F_i\) costs at most \(s\) entries in a single slot. There is no analogous claim for singular \(A\) from the size of its nonzero eigenvalues alone.

A more flexible version allows finitely many uniformly bounded clusters of redundancies. Suppose one can partition the labels at each energy into pieces of at most \(C\) labels so that each piece has graph diameter at most \(C\). Assume the only kernel relations of \(A\) are generated within individual pieces and all nonzero eigenvalues lie in \([a,b]\) uniformly. Project onto the orthogonal complement of those piecewise kernels by a block-diagonal projection \(P\). Then \(A=PAP\) and \(A+(I-P)\) is uniformly coercive with finite propagation. Apply the preceding construction to this latter matrix and compress every resulting positive term by \(P\). This enlarges support diameter by at most \(2C\) and recovers \(A\) exactly. The same conclusion holds when the orthogonal projection onto \(\ker A\) has uniformly bounded propagation for any other reason. Section 8 shows why a general diameter requirement cannot be replaced merely by counting nonzero entries of individual factors.


## 10. Bounded-rank paths can replace bounded-rank transitions

A direct extension removes (UG1) even for arrows of unbounded rank. It suffices that there is a **linear expansion of the observed multiplications**, rather than the identity, in bounded-rank short paths. The distinction matters for UX, where no bounded-rank bounded-length identity expansion exists.

Let \((R_i)\) be a countable family of nonzero real maps \(H_{\lambda_i}\to H_{\mu_i}\), closed under adjoint with specified involution \(i\mapsto\bar i\). Require the following.

* Each \(R_i\) has rank at most \(s\). There are finitely many labels at each initial energy. Each \(R_i\) is a linear combination of projected words of uniformly bounded length with its specified initial and final energies, with the bounded reuse condition of UB1. In particular these maps can be selected without choosing a nonlocal orthonormal basis.
* For each \(p,\lambda,\mu\) one has the finite equality
\[
               \Pi_\mu M_p\Pi_\lambda
                  =\sum_{i:\lambda_i=\lambda,\ \mu_i=\mu} c_{pi}R_i .
                                                                  \tag{UG6}
\]
The real coefficients satisfy \(c_{p\bar i}=c_{pi}\), by symmetrization if necessary. No numerical bound on the \(c_{pi}\)'s is required.
* Put \(F_i=\operatorname{ran}R_i^*\), with orthogonal projections \(P_i\). Use the reversal and overlap arrows of Section 6 with \(R_i\) in place of \(B_i\). Require the local Gram condition (UG2) on AM's scalar graph for these arrows. The sufficient tests of Sections 4 and 9 apply as before.

**Theorem UG-P.** The conclusions of UG-B hold for these data. In particular finite \(n_*\) is equivalent to finite overlap degree, and the null-direction test gives \(n_*=d+1\) whenever finite. Without the Gram assumption the degree remains necessary for any actual comparison, and finite degree alone gives the projected operator growth bound and all conclusions of the spanning theorem SV.

**Proof.** Projected rows reach every \(P_i\) at bounded spatial cost by interpolating its indicator in \(R_i^*R_i\), of rank at most \(s\). At any one site only boundedly many \(P_i\)'s can give nonzero answers, since \(P_i v\ne0\) exactly when \(R_i v\ne0\), and only boundedly many specifications of the bounded-length paths can act nontrivially there. This uses the bounded reuse hypothesis and the row-ball estimate, as in UB Section 2. Project at most \(s\) rows to each \(F_i\) to obtain a basis. Only boundedly many other \(P_j\)'s can act nontrivially on this basis, proving the degree bound. Repeated use of these same bounded-radius operations gives the actual dimension lower estimate, by coloring as before.

For the asserted equivalence with UJ7 one can repeat this argument on the finite family of tested spanning vectors at a level. At each bounded depth there are only boundedly many possible intermediate energies of nonzero paths on one tested vector, since every such energy supports a nonzero element in the original projected orbit and different energies are orthogonal. This bounds the number of path specifications, and hence the number of active \(R_i\)'s, including on applying \(P_i\) first at a bounded extra cost. The same proof with the cap at \(C'(1+k)\) bounds \(\mathcal D(k)\) by a constant times that cap. This gives the lower exponent using only UJ7 as well.

Conversely assume the overlap degree bound. The \(F_i\)'s span each reached energy by (UG6) and the trivial common kernel of the original multiplications. For \(v\in F_i\), each \(M_p v\) lies in the sum of the \(F_{\bar j}\)'s with \(P_jP_i\ne0\), again by (UG6). Thus every fixed gradient-algebra multiplier has uniformly bounded energy spread on this spanning family. Apply [SV](lead_spanning.md) directly. The argument with the weighted family in Section 2 is unnecessary here. The known word expansions for \(R_i,P_i\), each of uniformly bounded length, become differential expressions of bounded cost on individual \(F_i\)'s by spectral interpolation at each prefix, since the number of possible output energies is uniformly bounded on the whole initial space. Starting with at most \(s\) independent vectors in \(F_i\) and coloring the terminal ranges gives the same \(O((1+k)^{2d-1})\) estimate as in Section 6. The refined null-direction count follows by UV.

Finally the sparse lift after Gram factorization has individual matrix entries obtained by a finite expansion of (UG6) in the reversal bases. Although the expansion coefficients are unrestricted, the lifted operator itself is \(QM_pQ^*\), of norm bounded by the original multiplier norm. The support is contained in the union of the fixed-displacement interactions. Coloring counts the enlarged eigenbasis through each energy as before, and Section 3 proves the full positive result.

**A differential source of linear expansions.** Suppose every original letter is a real linear combination of the functions \(\Gamma(f_p,f_q)\) and the constant, or more generally of a fixed finite list of differential words treated as operators. By the identity
\[
          M_{\Gamma(f_p,f_q)}=-\tfrac12[[L,M_p],M_q],
\]
inserting energy projections gives a linear expansion as in (UG6) in the resulting bounded-length paths, with scalar coefficients depending on the energies. To use UG-P one still has to verify the rank, bounded reuse, and Gram hypotheses for the actual nonzero terms after any cancellations. A separate constant term may produce an identity block of unbounded rank, so this possibility is not automatically covered. The criterion applies to an exact final linear expansion, including after canceling such terms algebraically.


## 11. An algebraic converse with no Gram hypothesis

The local Gram condition can be removed in an important class of smooth examples. The new hypothesis is a finite **algebraic relation with nonzero constant term**, not a choice of channels, projections or frames.

Suppose all original transition blocks have rank at most \(s\) as in Section 6. Let \(\mathcal A_+\) be the real linear span of all positive-degree monomials in the centered observed letters, with no unit added for free. Suppose
\[
                                1\in\mathcal A_+ .                 \tag{UG7}
\]
Examples include every identity \(\sum c_{ij} f_i f_j=1\) and every identity \(P(F)=0\) with \(P(0)\ne0\). A bounded-coefficient extension to identities involving iterated gradients is given below. The test is on the recovered operators by the double commutator formula. The equality is literal, not convergence of a series.

**Theorem UG-I.** Under (UG7), the full gradient rank point and uniformly bounded original transition ranks, the following are equivalent.

1. Some high-rank comparison in finite dimension exists, with either time convention in UG.
2. UJ7 holds for some finite exponent.
3. The individual convex-frame tests at one fixed depth \(k_s\) have a common finite rank cap across all energies.
4. The overlap degree in (UG5) is finite.

Here one can take \(k_s=2s+1\), independently of the length of the relation (UG7). In 3 the tested vector direction set consists of unit vectors with projected orbit dimension through \(k_s\) bounded by the same constant, and the normalized identity must be in the convex hull of their rank-one projections. In fact it suffices that those vectors span at each level. For a positive answer choose the least integer dimension with the usual high-rank convention. With the upper uniform projected orbit exponent \(a_{\rm vec}\) of UJ7 it satisfies
\[
              \max(d+1,\lceil a_{\rm vec}\rceil)\le n_*
                        \le\lfloor a_{\rm vec}\rfloor+1\le2d .
\]
Under the null-direction condition of UV the minimum is exactly \(d+1\) and the alternative is infinity. No local Gram factorization hypothesis, singular-line selection, or numerical conditioning assumption occurs here.

**Proof.** The implications \(1\Rightarrow2\Rightarrow3\) follow from UJ7. For \(3\Rightarrow4\), given a nonzero \(B_i\), choose at most \(s\) tested directions whose projections \(P_i v\) span \(F_i\), where \(P_i\) is the projection onto the range of \(B_i^*\). The polynomial in \(B_i^*B_i\) for \(P_i\) uses degree at most \(s\). If \(P_jP_i\ne0\), then \(B_jP_i v\ne0\) for at least one such direction. Each distinct target energy of the \(B_j\)'s now contributes a nonzero vector of the tested orbit through \(2s+1\) at one of these at most \(s\) starts. There are at most \(b\) choices of letter per energy. This proves a uniform overlap bound. Every level has finitely many incident nonzero blocks since a spanning family at each finite-dimensional energy suffices at depth one.

For \(4\Rightarrow1\), the differential count and positivity of Sections 2 and 6 apply independently of any Gram hypothesis. In particular all finite spectral vectors remain spectrally finite under finite differential words, and V holds by [SV](lead_spanning.md). Expand the finite identity of (UG7) as a linear combination of multiplication words, each containing at least one observed letter. Compress to a single energy at both ends and insert energy projections between consecutive multiplications. Each nonzero path is then a loop of uniformly bounded length of rank at most \(s\), times a real scalar that can depend on the intermediate energies. At each energy the sums are finite. The reverse path is also allowed. Group equal specifications, symmetrize, and write the resulting signed loop operators as \(R_\alpha\) with
\[
                  \sum_\alpha R_\alpha=I,\qquad
                    \operatorname{rank}R_\alpha\le2s .            \tag{UG8}
\]
We verify the remaining hypotheses of UT.

For a polynomial relation in the original letters alone, there are no powers of \(L\) in this expansion. Every path norm is bounded by a constant depending only on the finite relation and the original letter norms. Reuse of individual paths is bounded by the finite number of terms in that relation. Every nonzero path is a sequence of incident transition labels in the overlap and reversal graph, and a given starting or final label is incident with only boundedly many such paths, since the lengths are bounded and the graph has bounded degree. More explicitly one may follow the nonzero expanded block product by reversing each edge and selecting an overlapping next feature at its target energy. The range of the symmetrized term is contained in the sum of two feature spaces, namely the source feature of its first block and the terminal feature of its last block. If two such slot ranges are not orthogonal, a feature pair has a nonzero overlap. If two slots interact through \(M_p\), there is a path of length at most three in the feature graph, by expanding this multiplication between the endpoint features into its original transition blocks. Since each feature belongs to boundedly many paths, the signed resolution has bounded valence. Theorems [UT](unbounded_dual.md), [UV](unbounded_symbol.md) and (UJ8) give the claimed existence and sharp dimension estimates in this case.



**Extensions of (UG7).** A relation involving iterated gradients also suffices if, after expanding \(\Gamma\)'s by double commutators and combining cancellations, each remaining symmetrized path term in (UG8) has bounded norm uniformly in every energy. No bound on individual scalar coefficients before accounting for the path norms is necessary. For the path representation in (UB1), the eigenvalue factors are scalar and do not change the number of possible specifications. The degree proof uses only bounded length, not the norm. The divided differences enter only when interpolating on bounded families of energies.

One can verify the same criterion by an energy-normalized identity involving first-order commutators. Suppose a finite operator identity on smooth reached vectors expresses \(L+c\), \(c\in\mathbb R\), as a finite sum of words in the observed multiplications, their first commutators \(D_p=[L,M_p]\) and scalar coefficients. Each word is required to contain a multiplication or commutator and at most two commutators. Then (UG7) can be dropped in the theorem. Indeed on a fixed energy expand the identity into paths, dividing by \(\lambda+c\) on the levels where it is nonzero. A possible exceptional level of finite dimension is kept by its identity projection. Every product of projected blocks of a fixed such word on an input at level \(\lambda\) has norm at most \(C(1+\lambda)\), uniformly over all intermediate energies. Each ordinary multiplication preserves \(H^j\) boundedly for \(0\le j\le2\), each \(D_p\) has order at most one and is bounded \(H^j\to H^{j-1}\) for \(j=1,2\), and every spectral projection is a contraction in the spectral Sobolev norms, equivalent to those ordinary Sobolev norms. The \(H^2\) norm of a unit input is \(O(1+\lambda)\). Thus the divided paths have uniformly bounded norm since the spectrum is discrete. A product containing at least one letter or commutator has rank at most \(s\) on individual paths because
\(\Pi_\mu D_p\Pi_\lambda=(\mu-\lambda)\Pi_\mu M_p\Pi_\lambda\).
This gives the signed slots of (UG8). Interactions with the exceptional slot are finite since each original level has finite valence in the sense of finitely many output levels, and vice versa. Hence UT applies.

An analogous argument works for a polynomial \(P(L)\) of degree \(m\) on the left if every word on the right has positive letter count and total differential order at most \(2m\), generated by iterated \(\operatorname{ad}_L^i M_p\) of assigned order \(i\). Use spectral Sobolev orders through \(2m\), divide by \(P(\lambda)\), and keep its finitely many exceptional energies separately. An operator relation with only lower-degree terms on the right does not automatically supply this criterion. Equality of its top symbols is a necessary check.

In particular the UG-I converse only needs a spanning test through **three** operations when each original transition has rank one, and through \(2s+1\) for rank at most \(s\). The algebraic relation and the transition rank bound are genuine hypotheses. A general converse without some support assumption is not claimed here.
