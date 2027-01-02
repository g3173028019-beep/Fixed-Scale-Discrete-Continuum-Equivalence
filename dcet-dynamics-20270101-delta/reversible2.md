# Local Parseval frames, and why independent copies cannot be made reversible

For compact groups with bi-invariant heat one can convert the redundant lowering labels into **exact countable Parseval coordinates** without increasing the local growth exponent. One can also get a bounded symmetric local compression of every measured multiplication on the same graph. The resulting signed equations isolate a further obstruction: any reversible completion with these coordinates must couple different copies. This exclusion persists even if all matrix entries inside each copy can be changed. It does not exclude other reversible models.

## 1. Input to the conversion

Let the real Hilbert space \(W\) have a complexification which decomposes into finite-dimensional, mutually orthogonal blocks \(W_\lambda\), each an irreducible unitary representation of a compact connected group \(K\). Assume the heat is scalar on each block. In this note the blocks are pairwise inequivalent. Write \(p_\lambda=\dim_{\mathbb C} W_\lambda\), \(N_\lambda=2+\lceil |\lambda|\rceil\) in highest-weight coordinates. Assume a fixed finite measured multiplication space stable under \(K\), containing the constant, with nonconstant real orthonormal basis \(f_1,\dots,f_b\). The group acts by transformations of the measured probability space. Write \(M_i=M_{f_i}\).

Use the following input from [PB](review-Lie.md) or the multiplicity-free case of [LC §6.2](Lie2.md).

* In each block use the nonzero ordered lowering monomials \(u_{\lambda,a}\) on the unit highest vector, including the vector itself at \(a=0\). They have \(|a|\le C N_\lambda\) and \(\|u_{\lambda,a}\|\le(CN_\lambda)^{|a|}\).
* On the full label grid of dimension \(d\), multiplication by a measured mark on these vectors has coefficient expansions with bounded displacement and polynomially bounded coefficients in \(N_\lambda\). The degree of the undirected support graph is uniformly bounded, and \(|N_\lambda-N_{\lambda'}|\) is bounded along its edges. These conclusions are uniform over bounded sets of marks in the given finite space.

For a compact connected group \(G\) with bi-invariant heat take \(K=G\times G\) acting by left and right translations. Its Peter–Weyl blocks are irreducible for \(K\), and \(d=\dim G\) by PB. For any compact connected multiplicity-free \(G/H\) take \(K=G\) acting on the left, with an arbitrary invariant Riemannian metric. Here \(d=\dim(G/H)\) by LC. No orthogonal branching tower for the groups is needed.

## 2. Simultaneous discrete averaging with controlled changes of weights

For each integer \(N\ge2\) let \(\mathcal E_N\subset C(K,\mathbb R)\) be the real span of the constant and the real and imaginary parts of the coefficients of \(\pi_\lambda\otimes\overline{\pi_\lambda}\) for \(N_\lambda\le N\), using the action on \(W_\lambda\). Its dimension \(D_N\) is polynomially bounded by the Weyl dimension formula and the weight-lattice count. It is translation invariant. Its real reproducing kernel \(K_N(g,h)\) for Haar probability satisfies
\[
                      |K_N(g,h)|\le D_N
\]
by constancy of the diagonal, integration and Cauchy–Schwarz.

Choose for every \(j\ge2\) a finite positive probability quadrature \(\xi_j\) exact for products of two members of \(\mathcal E_j\). Finite convexity gives at most \(1+D_j^2\) atoms. Keep atoms tagged by \(j\), including repeated group points. With \(w_j=c j^{-2}\), normalized on \(j\ge2\), set
\[
 \Omega_N=\sum_{j\ge N} w_j,\quad
 h_N(g)=\sum_{j<N}w_j\int K_N(g,h)\,d\xi_j(h),\qquad
 \epsilon_N=(4D_N)^{-1}.
\]
On this one countable set of tagged atoms use the weights
\[
  d\mu_N(j,g)=
   \begin{cases}
      \epsilon_N w_j\,d\xi_j(g),&j<N,\\
      (1-\epsilon_N h_N(g))\,w_j\,d\xi_j(g)/\Omega_N,& j\ge N.
   \end{cases}                                                     \tag{RP1}
\]
They are strictly positive, since the second prefactor before \(w_j/\Omega_N\) lies between \(3/4\) and \(5/4\). For every \(v\in\mathcal E_N\), integration against the second line gives its Haar mean minus \(\epsilon_N\int v h_N\), by product exactness. Reproduction cancels this last term against the first line. Thus \(\mu_N\) is a probability and exact on \(\mathcal E_N\). The ratio to the fixed atomic masses \(\omega(j,g)=w_j \xi_j(\{g\})\) lies between an inverse polynomial in \(N\) and \(C N\), and is bounded below by \(c_1N\) for \(j\ge N\). All these comparisons are uniform in the atoms.

## 3. Parseval conversion

Define \(v_{\lambda,a}=(C_0 N_\lambda)^{-2|a|}u_{\lambda,a}\) with \(C_0\) sufficiently large. Then
\[
               1\le Z_\lambda=\sum_a\|v_{\lambda,a}\|^2\le 2.
\]
Indeed the number of exponents of size \(l\) is bounded by a fixed polynomial in \(l+1\), and the squared norms decay geometrically with arbitrarily small base once \(C_0\) is large. The rescaling changes local expansion coefficients by at most polynomial factors. The exponent changes are bounded and \((N_{\lambda'}/N_\lambda)^{O(N_\lambda)}\) is uniformly bounded when the two sizes differ by a bounded amount.

For a tagged atom \(\gamma=(j,g)\) put
\[
 q_{\gamma,\lambda,a}
     =\left(\frac{p_\lambda\,\mu_{N_\lambda}(\gamma)}
                          {Z_\lambda}\right)^{1/2}
                  \pi_\lambda(g)v_{\lambda,a}.
\]
The rows obtained by taking the inner products with these vectors give an isometry \(Q\). Indeed (RP1) and Schur orthogonality give the average outer product \(\|v_{\lambda,a}\|^2 I/p_\lambda\) before the scalar normalization, and summing over \(a\) gives the identity. Each row is pure in heat energy. For the real system take real and imaginary parts as separate scalar rows restricted to the real Hilbert space, retaining the same norm and at most doubling the label occupancy.

For every real measured mark there is a sparse matrix \(T_i\) with
\[
                            T_i Q=Q M_i .                         \tag{RP2}
\]
To see this, multiply each translated synthesis vector by the mark, moving the group element to the outside and acting first by the translated-back mark on the original lowering vector. This uses a bounded subset of the finite mark space. Apply the input expansions and restore the normalization. By (RP1) the ratios of weights at neighboring sizes are polynomially bounded, uniformly in the anchor. Taking row coefficients gives (RP2), including its realification. For the blank take \(T_0=I\). These identities hold rowwise with finitely many terms. Multiplication by an exponential heat weight on the row makes the matrices bounded whenever \(E_\lambda\ge c N_\lambda^2-C\), which holds in both applications.

The graph so far is a disjoint union of copies of the same bounded-displacement grid. Its balls are uniformly bounded by \(C(1+r)^d\) and the multiplicity at each grid point **within a copy** is bounded. There are countably many rows at a given energy across all copies. This distinction matters for the remaining step.

## 4. Bounded local compression at the same time

In the two transitive applications the measured nonconstant marks satisfy
\[
                             \sum_i M_i^2=b I
\]
because their squared sum is group invariant with integral \(b\). Stack the analysis
\[
               J=2^{-1/2}\big(Q,\ b^{-1/2}Q M_1,\ldots,
                                            b^{-1/2}Q M_b\big)^\top .
\]
Then \(J^*J=I\). Let \(D_i\) be the constant matrix connecting slot zero to slot \(i\) and back, with coefficient \(\sqrt b\) at the same row. Thus \(J^*D_iJ=M_i\) exactly. The \(D_i\) can simultaneously be replaced by bounded diagonal marks using the same finite isometry at every row. For example choose \(A\ge b\max_i\|D_i\|\), stack the square roots of \(I/(2b)\pm D_i/(2A)\), and use the corresponding mark values \(\pm A\) on these copies for mark \(i\), zero elsewhere. Their ordinary Gram is the identity and the marked Grams are \(D_i\). The diagonalized model is still only a compression.

Write \(K_t=e^{-tL}\) on the continuum and \(H_t\) for the diagonal heat weights on the original row labels. The column operator \(U=2^{-1/2}(I,b^{-1/2}T_1,\ldots,b^{-1/2}T_b)^\top\) satisfies \(J=UQ\) rowwise. Let \(P_0\) extract the first stack slot. Then
\[
   R_t=\sqrt2 U H_t P_0,\qquad
   R_t J=JK_t,\qquad R_tD_iJ=J K_t M_i .                          \tag{RP3}
\]
These are bounded local matrices at every fixed positive time. The relations follow by \(H_t Q=Q K_t\), \(P_0J=Q/\sqrt2\) and \(P_0 D_iJ=QM_i/\sqrt2\). If the finite diagonalization above is used, conjugate \(R_t\) by that isometry on its two sides. The identities persist since the middle compression gives exactly \(D_i\). At most a bounded number of original energies occur per stacked row by (RP2).

Thus one obtains Parseval normalization, bounded marks, exact marked compressions and all directed row equations simultaneously. These are signed, generally nonsymmetric matrices. No positivity or cutoff statement about them is inferred.

## 5. Local balance is a separate obstruction

The following observation excludes a whole class of possible symmetrizations, including ones that make no use of the formulas for \(R_t\). Suppose an isometry \(J\) and bounded symmetric \(D_i\) obey at one positive time
\[
                    S J=JK,\qquad S D_i J=J K M_i
\]
for a bounded self-adjoint \(S\), with \(K\) injective, self-adjoint and having simple eigenvalue one at the constant. For any projection \(P\) commuting with \(S\) and every \(D_i\), put \(C=J^*P J\). Then
\[
             CK=KC,\qquad
             K J^*P D_iJ=C K M_i,\qquad
             J^*P D_iJ=C M_i=M_i C .                            \tag{RP4}
\]
The first two equations follow by using the adjoint on the left. Cancel \(K\) by injectivity and take adjoints for the last equality. In particular, if \(1\) is cyclic under heat and the measured multiplications, necessarily
\[
                            J^*P J=\|P J1\|^2 I .                 \tag{RP5}
\]
Indeed \(C1\) is a scalar by simplicity, and commutation propagates this equality to the whole cyclic subspace. A separating band has the needed cyclicity by polynomial density. Commutation with one heat step also gives commutation with every positive step by spectral calculus.

**Consequence.** In the infinite-dimensional, fully reached case no bounded symmetric realization of (RP3) can preserve the individual tagged copies of §3 with the displayed \(J,D_i\). In fact no partition into bounded finite groups of those copies suffices. This holds before or after the diagonalization in §4 and after arbitrary isometric replication inside each group.

For a finite nonempty set of anchors \(F\) let \(P_F\) retain their stacks and write \(\omega(F)=\sum_{\gamma\in F}\omega(\gamma)\). Since \(1\) and the finitely many \(M_i1\) involve fixed finite blocks, (RP1) gives
\[
                         \|P_FJ1\|^2\le C\,\omega(F).
\]
On the other hand for a single anchor \(\gamma\) and a type \(\lambda\), the zero exponent there has squared complex row norm \(p_\lambda\mu_{N_\lambda}(\gamma)/Z_\lambda\). Splitting into the real and imaginary rows preserves their total squared norm, so at least one real row has at least half of it. Keeping just this row in the first stack slot gives
\[
                  \|J^*P_F J\|\ge
                  \tfrac18 p_\lambda \mu_{N_\lambda}(\gamma),
                               \quad\gamma\in F.                 \tag{RP6}
\]
If all anchors were independent then choosing \(j\ge N_\lambda\) arbitrarily large and using (RP1) would contradict (RP5). To see the stronger partition statement, suppose every group contains at most \(B\) anchors. Choose a type with \(N_\lambda\) arbitrarily large. Only finitely many anchors are tagged below \(N_\lambda\), so there is a group \(F\) with all tags at least \(N_\lambda\). Take its largest-mass anchor, of mass at least \(\omega(F)/B\). By (RP1) and (RP6) the operator norm is at least \(c p_\lambda N_\lambda\omega(F)/B\), incompatible with (RP5). Replication preserving the groups does not change either compression.

The obstruction says any successful symmetric correction of this frame must transfer between copies at unbounded scales of the averaging designs. It does not estimate how many Euclidean coordinates those transfers require.

## 6. All joint homogeneous spaces pass the individual Parseval orbit test

For [JC](normal.md) there is an intrinsic necessary test for reversibility that can be settled even without the transitive irreducibility assumption of §1. Write \(\mathcal W_m\) for the signed projected words with at most \(m\) measured multiplications and spectral projections at every seam. The projections can even be onto entire **joint type lists** when proving the following upper estimate.

**Theorem RP.** On every space of JC, including every compact normal homogeneous space, there is a real Parseval frame of pure-energy vectors \(q_i\), polynomially many through energy \(E\), such that
\[
                \sup_i\dim(\mathcal W_m q_i)\le C(1+m)^d .         \tag{RP7}
\]
The same conclusion holds after finite isometric quotient by orthogonally projecting the frame and using lifted marks. No single common sparse graph for these finite-per-energy rows is claimed.

**Relevance.** In a reversible model in \(n\) dimensions on an infinite mixed schedule, every row \(v_x\) of the reached isometry gives the analogous estimate with exponent \(n\). Indeed the rows over one jump span all measured heat translates of \(v_x\), so \(v_x\) has only uniformly boundedly many distinct energies by exponential interpolation. On that finite spectral support the same one-step span contains every energy projection, and the adjoint marked relation gives the same conclusion after multiplication by one mark. This is the local argument of [C](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_cost.md). Iterating shows that projected words on each row lie in a ball of linear radius in \(m\). Project the rows individually to their energies, retaining the Parseval identity within each energy and allowing one extra jump. Thus lack of enough directions of small individual orbit dimension would obstruct a reversible comparison. Theorem RP shows that this particular mechanism alone cannot give a counterexample in the JC class at full reach.

**Proof.** Use the joint highest-function model (NH9)–(NH10). The Hilbert space at a fixed list is \(V_0^*\otimes\mathcal M_{\boldsymbol\lambda}\). On the first factor take translates of its unit highest vector by \(G\), with the square-root dimension weight. Haar integration of their outer products gives the identity. On the second factor take evaluation vectors at \(y\in Y\) for (NH10), multiplied by \(\prod_j\sqrt{\dim V_j}\). Their Haar outer-product integral is exactly the identity by the norm formula in NH §6.1. Take the product family.

Restrict \(y\) to the common regular set of NH §6.2, of full Haar measure by real analyticity of the fixed finite list of nonvanishing tests. At any such point use the same local slice construction, centered at that point. The number \(c\) of transverse variables, the root choices and all polynomial degrees in the finite-shift calculations have uniform bounds independent of the center. Here are details about uniformity. The independent ratios and weight representatives there are fixed. A transverse set of negative roots is chosen from a finite list by a nonvanishing derivative minor. All chart coefficients are rational combinations involving a fixed finite number of differentiations of fixed representative functions, restricted to ordered negative exponentials. Moving the base point changes constant matrices, with no increase in polynomial degree. The linear coordinate direction making the denominator monic and its scalar normalization may depend on the center but never increase the degree. Consequently the module sizes and shifts in (NH4)–(NH5) are uniformly bounded; the **sizes** of coefficients need not be uniform for this argument.

In (NH4) replace \(u\) by \(u-1/f(0)\), so all \(y,u,x\) module coordinates vanish at the origin of the slice. This translation keeps the free-module and shift proof intact. Evaluation at the chosen center now reads the single constant coefficient. Thus the multiplicity evaluation vector is a scalar multiple of a synthesis column in the corresponding centered construction. Translating the highest vector on the left merely translates the small input marks within a fixed finite-dimensional space of representative functions invariant under \(G\). Equivalently apply the left action to all synthesis columns and use the expansions of the inversely translated marks. The Laplacian and joint type projections commute with that action.

For the chosen center and translate, every product through length \(m\) on the indicated synthesis column belongs to the span of columns within distance \(Cm\) of that label, since the lifts of the small multiplications have bounded displacement, and the projections act diagonally on labels. If the constant-coefficient label is a zero vector, it can simply be omitted. The grid bound (NH11) gives the uniform \(O((1+m)^d)\) estimate. The real and imaginary parts separately satisfy this with a factor of at most two for the union with the conjugate span. The complex covariance identity gives real Parseval covariance upon this splitting.

Finally, on each finite block the integral can be replaced by finitely many regular samples with positive weights. The integral of a bounded vector in a finite-dimensional space lies in the convex hull of a full-measure set of its values, allowing removal of any prescribed null set. For completeness restrict first to the affine span of its essential values. A supporting hyperplane through the mean of the closed convex hull would force almost-sure equality in the support inequality, contradicting that span. The mean is therefore relatively interior, hence belongs to the convex hull itself by approximation of a small surrounding simplex. Apply finite convexity to the covariance matrices, retaining at most one plus the real matrix-space dimension many terms. The block counts and dimensions through energy \(E\) are polynomial by Weyl counting. Scaling and projecting to a reducing subspace do not increase the individual orbit dimensions for the restricted marks and heat projections. This proves (RP7). \(\square\)

### 6.1. Interior of the cone, not just a resolution of the identity

On every complex joint block in (RP7), the identity lies in the **interior** of the cone generated by the outer products of regular probes, in the entire real space of Hermitian matrices. This means arbitrary additional prescribed frame rows of sufficiently small total squared norm can be included on this block, followed by exact positive completion using regular probes alone. There is no uniform lower bound on the size of this neighborhood across blocks.

To verify fullness, each local multiplicity evaluation vector is the orthogonal projection, after a fixed linear identification, of the orbit of a highest or lowest unit vector under a compact group. Indeed \(C\mapsto C v_\beta\) is an isometry to its image, and the evaluation against \(\ell_\lambda \pi_\lambda(g)\) simply restricts a translated extremal covector to that image. This also holds for the last fixed-vector factor. The top left probe already is such an orbit. In each factor the projective extremal orbit has holomorphic local representatives on an open complex disk: act on the highest vector by a product of complex negative-root exponentials. Near the identity their projective images belong to the compact orbit. One direct reason is that the real compact Lie algebra plus the complex Borel spans the entire complex Lie algebra over the reals, by the compact root-plane decomposition. The product map from the compact group and the Borel is a local submersion and the Borel scales the highest line. Reverse the signs for a lowest line.

These local holomorphic vectors span the whole factor before projection, by ordered lowering monomials as Taylor coefficients. Their projections still span the desired subspace. Tensoring the separate local representatives gives a holomorphic vector \(v(z)\) whose values span the entire joint block. If a Hermitian form \(B\) vanishes on all regular probe lines, it vanishes on all the original compact probes by continuity and density. Thus \(v(z)^* B v(z)=0\) throughout the disk. Expanding in \(z,\bar z\) annihilates every pairing of Taylor coefficients, forcing \(B=0\). This proves full linear span of the rank-one matrices. A nonzero supporting form for the cone through the identity would be nonnegative on all probes and have mean zero by the Parseval integral. It would vanish on all probes, a contradiction. Finite-dimensional convexity gives the assertion for the actual cone by the simplex argument above.

### 6.2. Exact marked compressions with finite rows on each spectral window

Apply the stack and finite splitting in §4 to the finite-per-block frame of (RP7), using the invariant complete band upstairs. This step uses only Parseval covariance and the sum of squares, without (RP2). The resulting isometry \(J\) has bounded diagonal marks with \(J^*D_iJ=M_i\). Each of its rows is a combination of \(q\) and the finitely many \(M_i q\) for one original row \(q\). Thus it occupies uniformly boundedly many joint labels by the tensor shift bounds. It still satisfies (RP7), since \(\mathcal W_m M_i q\) belongs to the span at depth \(m+1\) using the finite spectral expansion on that input. There are polynomially many rows meeting energies below each threshold, since the neighboring top weights change by bounded amounts and both metrics are uniformly comparable to the normal Casimir. For a finite free isometric quotient, compress to its reducing subspace and take the corresponding linear combinations of the upstairs diagonal marks.

This is a signed compression on a frame space. Neither the identity \(D_iJ1=JM_i1\) nor a reversible local heat operator is automatic. What is ruled out is an obstruction based solely on the absence of finite-per-energy Parseval rows of the right individual growth, even when one prescribes these bounded marked compressions.

### 6.3. A common algebraic graph at arbitrary multiplicity

One can instead keep (RP2) and the marked compression together at the cost of countably many slots at each energy and loss of a uniform coefficient bound. For each block, the interior conclusion gives a finite family of regular probes whose outer-product cone contains the identity in its interior, by taking a small surrounding simplex and finite conic representations of its vertices. Collect the countable set of corresponding chart centers and top group translates over all blocks. Each chart works at every level, since the independent ratios and weight representatives defining regularity were fixed in [JC](normal.md).

For every center retain the **entire** sparse synthesis system at all levels, translated as in the proof of (RP7). Its constant-exponent labels include the selected probes, up to nonzero scalar normalization. In each block give all nonzero synthesis columns across this countable union strictly positive weights so small that the total outer-product norm lies inside the allowable neighborhood of zero from §6.1. This is possible by enumerating the rows and bounding their individual weighted squared norms by a small fixed geometric sequence at that block. Fill the remaining covariance by the selected probes with the finite interior cone. The ordinary analysis is now Parseval. Each local one-sided equation survives rescaling by multiplying its entries by the ratio of the two nonzero amplitudes. A zero column may always be dropped from these expansions.

Thus the resulting real frame satisfies (RP2) rowwise on a disjoint union of graphs of uniform ball growth \(O((1+r)^d)\). The degree and displacement constants are uniform by the rational calculation in §6. The stack of §4 supplies the marked compression and the finite rowwise equations of (RP3). Their formal matrices need not be bounded on the full label space. This argument separates the algebraic task of imposing covariance plus directed equations from the analytic and symmetric routing tasks.

## 7. Boundary of the result

The finite-per-block construction controls each probe orbit but uses different anchors at different levels. The common graphs of §§3 and 6.3 solve the associated linear equations in each chart and average the covariances across charts. The local balance obstruction of §5 explains why such averaging alone cannot generally produce a reversible lift by processing each chart separately. A general sharp reversible theorem still needs an inter-chart construction or another way to realize the joint covariance. None of these arguments gives a counterexample to sharp reversible placement itself.
