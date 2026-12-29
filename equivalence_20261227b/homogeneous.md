# Exact homogeneous records in every dimension under a one-sided rank condition

27 December 2026. The primary new algebraic fact is a \(d\)-coordinate representation of the spectral products for **every** compact normal homogeneous quotient of dimension \(d\). Its coordinate matrices need not be Hermitian. Two different systems of conditional variables turn it into an exact stationary stochastic realization. In the theorem below microscopic reversibility is relaxed, with arbitrarily small relative violations of detailed balance allowed. The result does not settle the sharp reversible problem above the previously proved classes.

## 1. Statement and scope

Take a compact connected Lie group \(G\), a closed subgroup, the normal homogeneous metric from an invariant inner product on its Lie algebra, probability volume, and a nonconstant complete finite Laplace band containing the unit. Reduce to the separated homogeneous quotient \(Y=G/J\) by stabilizing the observed evaluation, as in [NH, Sections 1–2](../dimensions_20261227/duality_max_multiplicities.md). Write \(d=\dim Y\), \(K_\tau=\exp(-\tau\Delta)\), and let \(1,f_1,\dots,f_m\) be a real orthonormal eigenbasis of the band through energy \(s\). The measured data consist of the stationary moments at all lengths with one band factor at each instant and arbitrary strictly positive integer waits at one time \(\tau>0\).

For a stationary microscopic step \(P\) with a common unital identification \(f\mapsto g_f\) of the band, take all columns
\[
 r_w=P M_{g_{f_{i_1}}}\cdots P M_{g_{f_{i_l}}}1
\]
for words \(w=(i_1,\ldots,i_l)\) of length at most \(k\), including the empty word and allowing the unit as a letter. Take the rows
\[
 \ell_w=\pi^\top M_{g_{f_{i_l}}}P\cdots M_{g_{f_{i_1}}}P ,
\]
where \(\pi\) is the stationary probability. The matrix \(H_k=(\ell_v r_w)_{|v|,|w|\le k}\) is measured using strictly positive waits. Consider the intrinsic requirement
\[
                 \dim\operatorname{span}\{r_w:|w|\le k\}
                   =\operatorname{rank}H_k\qquad (k\ge0).       \tag{H1}
\]
This tests for extra linearly independent conditional future records missed by all the paired histories of the same length bound. No identification of hidden states is involved. It is automatic under detailed balance, since then the rows are the stationary Hilbert space adjoints of the columns. For arbitrary Markov steps it is an extra condition on the microscopic realization.

**Theorem H.** In the class of countably atomic stationary Markov laws satisfying (H1), with positive masses, bounded probes, \(a\)-separated sites in \(\mathbb R^n\) for fixed \(a>0\) and a finite jump bound, exact stationary word agreement holds for some law if and only if
\[
                              n\ge d+1.
\]
The exponent \(d\) is intrinsic to the data by the growth of \(\operatorname{rank} H_k\) in NH. A simultaneous uniform bound \(C(1+R)^d L(1+R)\) on the balls of the undirected support graph, for finite nondecreasing \(L\ge1\), additionally requires and admits \(\sum_{j\ge0}1/L(2^j)<\infty\).

Without the graph envelope the construction uses the full lattice \(a\mathbb Z^n\) and includes every nearest-neighbor pair. With the envelope it fills \(a\mathbb Z^{d+1}\), embedded in a coordinate plane if \(n>d+1\). Given any \(\eta>0\), it can satisfy
\[
 |\pi_xP(x,y)-\pi_yP(y,x)|
      \le \eta\min\{\pi_xP(x,y),\pi_yP(y,x)\}                  \tag{H2}
\]
on every pair. The observed band is isometric and reducing for \(P\) and \(P^*\), with the exact heat eigenvalues. The operator norm on its orthogonal complement is strictly below \(e^{-\tau s}\). This gives the complete cutoff even by singular values. One can use the same law of sites and probes with commuting steps over any prescribed compact interval \(0<\tau_0\le\tau\le\tau_1\), matching all mixed words.

The slack \(\eta>0\) is fixed before constructing the law. No limiting passage to zero is used or justified. In particular the jump bound and conditional alphabet size can depend on \(\eta\). The sharp result for \(d=4\) with genuine reversibility was already proved by [Four](../dimensions_20261227/duality_max_four.md). The new case is arbitrary \(d\) under (H1) and the weaker stochastic hypothesis, together with the algebraic representation below.

## 2. Necessity and the role of the rank condition

Write \(v_w\) for the same column on \(Y\) using \(K_\tau\). By stationary word agreement, \(H_k\) is the Gram matrix of the \(v_w\)'s. The kernel of the map from coefficients to the microscopic columns is contained in \(\ker H_k\), and (H1) gives equality. Thus \(v_w\mapsto r_w\) defines a consistent linear map \(U\) on their algebraic span, with \(U1=1\) and
\[
                P M_{g_f} U=U K_\tau M_f.                      \tag{H3}
\]
No continuity is needed here. By NH, Section 2, this algebraic span is the direct sum of all finite isotypic blocks. In particular it contains every vector in each fixed block.

For clarity, the lower argument of NH applies even if the rows of \(U\) are just formal coefficient lists. Let \(h_x\) be the row functional of \(U\) at a site, represented by its list in the algebraic dual of the block sum using the Hilbert products of its finite blocks. Its constant coefficient is one. Taking a row of (H3) yields \(M_fK_\tau h_x\) in the span of rows of the one-ball. Observed multiplication has bounded type displacement and finite blocks, so the identity and all its finite iterates are meaningful coordinatewise. Real probes suffice and one can complexify linearly.

In [NH, Sections 3–5](../dimensions_20261227/duality_max_multiplicities.md) all the path identities and schedule filters are finite sums of finite-propagation operators on blocks. Their use on a row and their tests in specified output blocks involve only finitely many input blocks. The rank bound after isolating a block is applied to a vector of that single finite block. Thus the same separated-orbit estimate (10) of NH holds for these lists. If the dyadic reciprocal sum diverges, that estimate and the orbit covering argument of NH give a uniform bound on the number of occupied blocks of each list. These rows are now actual finite sums. Interpolation of the heat eigenvalues recovers the common constant within a uniformly bounded radius, and the subspace count [CA, Section 2](../dimensions_20261227/curvature_general.md) gives the contradiction. Euclidean separation and bounded jumps give \(L=1\) if \(n\le d\). This proves necessity. Without (H1), the map on the algebraic span need not be well-defined by the paired moments alone.

## 3. A general transverse polynomial representation

Use complex coefficient spaces until realification. Denote by \(\Lambda\) the set of occurring irreducible highest weights on the right of the Peter–Weyl formula, by \(\Gamma=\operatorname{span}_{\mathbb Z}\Lambda\) their weight lattice subgroup, and by \(r\) its rank. Write
\[
     \mathcal H_\lambda=\overline V_\lambda\otimes V_\lambda^J,
     \qquad k_\lambda=1+\|\lambda\|,\qquad
     1+E_\lambda\asymp k_\lambda^2 .
\]
Here \(E_\lambda\) is the normal Laplace energy. As usual \(u=\bar v\otimes w\) represents the function \(\sqrt{\dim V_\lambda}\langle v,\pi_\lambda(g)w\rangle\), with the inner product linear in the second variable. We use the compact representation inputs and tensor displacement proof recorded in [FO, Sections 1 and 6](../dimensions_20261227/duality_max_fock.md) and [L, Section 2](../dimensions_20261227/duality_max_groups.md).

**Lemma H3.** There are injective coefficient maps \(Q_\lambda:\mathcal H_\lambda\to\mathbb C^{I_\lambda}\) with signed integer labels of \(d\) coordinates and bounded multiplicity on the disjoint union, of size comparable to \(k_\lambda\) up to an additive constant. Their norms and the norms of left inverses are at most \(\exp(C k_\lambda)\). Every fixed representative function \(f\) has a matrix \(B_f\) of bounded label displacement such that, on finite sums,
\[
              Q M_f=B_f Q,\qquad Q=\bigoplus_\lambda Q_\lambda.  \tag{H4}
\]
The nonzero entries on output type \(\lambda'\) have size at most \(C_f k_{\lambda'}^{C_f}\). The lemma does not require \(Q\) to preserve inner products.

### 3.1. Two highest coefficients and the transverse dimension

Use the representation \(\Pi_\lambda=\overline\pi_\lambda\boxtimes\pi_\lambda\) of \(G\times G\). Let \(a_\lambda\) be a unit highest vector in this tensor product, using the same positive system in each factor. Its weight is \((\lambda^*,\lambda)\), where star is contragredient highest weight. Associate to \(u\in\mathcal H_\lambda\) the function
\[
              F_{\lambda,u}(g)=
               \langle a_\lambda,\Pi_\lambda(g)u\rangle,
                       \qquad g\in G\times G.                     \tag{H5}
\]
These are injective coordinates by irreducibility on the ambient tensor product, with \(L^2(G\times G)\) norm \(\|u\|/\dim V_\lambda\) by Schur orthogonality. Functions of distinct \(\lambda\)'s have different left torus characters. Their product is in the space at \(\lambda+\mu\) by the Cartan component in both factors and the right \(J\)-invariance on the second. Nonzero products remain nonzero by analyticity.

All local holomorphic expressions below may be interpreted by matrix exponentials in the complexified Lie algebra near real points. Real matrix coefficients are understood as functions on the compact real form with their holomorphic extensions, including for the contragredient representation. The left infinitesimal action of the negative Borel in each factor on (H5) is scalar, with the nilpotent directions acting by zero. A ratio of products of nonzero homogeneous functions of the same total weight is annihilated by those two Borels.

Let \(p\) be the maximum complex differential rank of all such weight-zero ratios, at points where they are defined. It suffices to take the maximum on the real form, since a holomorphic minor vanishing there vanishes on the local complexification. Then
\[
                              r+p\le d.                          \tag{H6}
\]
Indeed choose \(p\) ratios with independent differentials, hence algebraically independent by the local submersion theorem. Take in addition \(r\) nonzero homogeneous functions with independent weights. A polynomial relation among all of these, after clearing the ratio denominators, separates by total weight of the last \(r\) powers. Each resulting coefficient must vanish, contradicting algebraic independence of the ratios. More explicitly, all monomials in these \(r+p\) functions with exponents between zero and \(K\), multiplied by the common product of the \(p\) denominators to power \(K\), give \((K+1)^{r+p}\) independent vectors of weights of size \(O(1+K)\). The sum of dimensions of (H5) at these weights is \(O((1+K)^d)\) by the energy bound and Weyl counting on \(Y\). This proves (H6).

Choose ratios with independent differentials in the preceding sense, denoted \(R_1,\ldots,R_p\). Choose also homogeneous quotients \(L_1,\ldots,L_r\) of products with weights forming an integral basis of \(\Gamma\). They exist by the definition of \(\Gamma\). The \(L_i\)'s need not have weight zero. Choose a real point \(g_0\) where the independent minor holds and these finitely many numerators and denominators are nonzero. Each homogeneous function divided by \(L^{n(\lambda)}\), using the integral coordinates \(n(\lambda)\) of its weight, is locally a holomorphic function of \(R=(R_1,\ldots,R_p)\) alone. In submersion coordinates this follows since its derivatives in the complementary variables vanish by maximality of the rank. Its denominator requires just the fixed nonvanishing conditions. The neighborhood can be taken common to all \(\lambda,u\) by using a fixed product chart there.

As the differentials of \(R\) kill the two negative Borels, choose \(p\) positive root vectors \(X_j\) of the product whose left infinitesimal directions give full rank. The slice
\[
       g(z)=\exp(z_1 X_1)\cdots\exp(z_p X_p)\,g_0,\qquad
                           z\in\mathbb C^p                         \tag{H7}
\]
is transverse at zero. The restrictions \(F_{\lambda,u}(g(z))\) are polynomials of degree at most \(C k_\lambda\). Each root operator is nilpotent of index \(O(k_\lambda)\), since all weights lie in the convex hull of the Weyl orbit of the highest weight. For an elementary proof of the norm bound on weights, move a testing functional to the dominant chamber, where its maximum is attained at the highest weight. The local factorization by \(L^{n(\lambda)}\) and \(R\) shows that restriction to (H7) is injective at each \(\lambda\). If \(p=0\), the slice is one point and the same conclusions hold with scalar polynomials.

### 3.2. Fixed tensor couplings are bounded-order differential operations

Fix one representative function multiplying the input, first a single matrix coefficient of a representation \(U\). In the normalized Peter–Weyl product each type block is a sum of a bounded number of compressions
\[
        \sqrt{\dim V_\lambda/\dim V_{\lambda'}}\
          \overline{T(\,\cdot\,\otimes v)}
                     \otimes T(\,\cdot\,\otimes w),               \tag{H8}
\]
up to the constant normalization of the fixed function. Here \(T:V_\lambda\otimes U\to V_{\lambda'}\) is the adjoint of the isometric embedding of a copy, \(w\) is \(J\)-fixed, and \(v,w\) are fixed. This is [FO, (6)](../dimensions_20261227/duality_max_fock.md). The dimension ratio factor is bounded by \(\sqrt{\dim U}\) by duality. Both the number of copies and \(\|\lambda'-\lambda\|\) are uniformly bounded by the fixed-factor tensor estimates there.

Apply (H5) to the output. Move the intertwiner to the highest-vector slot. The result is a sum of products of fixed-factor matrix coefficients and coefficients on the input with highest vector replaced by vectors within a fixed root height of the top. Indeed the two input weights in that slot are \((\lambda'^*,\lambda')\) minus a weight of \(\overline U\boxtimes U\). Norms of the vectors obtained by taking orthonormal fixed-factor components are at most one before the scalar normalization.

Such replacement is a linear combination of bounded-order left derivatives of (H5), with uniformly bounded coefficients. Here is the uniformity argument. In one semisimple factor take normalized positive-root operators \(E_\alpha\) with compact adjoints \(E_\alpha^*\) the lowering operators. On a weight space at \(\mu\ne\lambda\), the identity
\[
       \sum_{\alpha>0}E_\alpha^* E_\alpha
        =\tfrac12\big(\|\lambda\|^2-\|\mu\|^2+
                              2\langle\rho,\lambda-\mu\rangle\big) I
\]
follows by writing the Casimir as the Cartan squares plus the symmetrized root pairs, commuting the raising operators to the right and evaluating first on the highest vector. Use root vectors dual for the invariant form, so the commutator sum is the Cartan element corresponding to \(2\rho\). The first difference is nonnegative by the weight bound above, and the last pairing is bounded below by a positive constant, since \(\lambda-\mu\) is a nonzero sum of simple roots. The same argument on a product ignores central coordinates. Consequently each vector of norm one in this weight space is a sum of lowered higher vectors with sum of norms bounded independently of \(\lambda\), by the displayed identity and Cauchy–Schwarz. Iteration for a bounded number of levels gives the claim. Moving these lowerings through the first inner-product slot gives left derivatives on the function. This also proves the claim when a contributing vector has several weight components, since the number at bounded height is uniformly bounded.

To translate such derivatives to (H7), write \(F=L^n h(R)\) locally. For any of the fixed differential monomials \(D\), put \(F_s(z)=F(g(z))\). The chain rule gives
\[
        (DF)(g(z))
         =\sum_{|\alpha|\le\operatorname{ord} D}
                     c_{D,\alpha}(z,n)\,\partial_z^\alpha F_s(z).
                                                                    \tag{H9}
\]
The coefficients are polynomials in \(n\) of bounded degree with rational functions of \(z\) as coefficients, using fixed denominators independent of \(\lambda\). To see this, differentiating \(L^n\) and dividing by \(L^n\) uses only \(n_i\) and logarithmic derivatives of the fixed \(L_i\). Along the slice the operators differentiating \(h\) in its \(R\)-variables are the inverse Jacobian of \(R(g(z))\) applied to the \(z\)-derivatives. Apply these to \(L(g(z))^{-n} F_s(z)\). The powers of \(L\) then cancel. Every ambient derivative of the fixed quotients restricted to the slice is rational, by the quotient rule and nilpotency in (H7). Fixed-factor coefficients in (H8) restrict to polynomials. Thus a single nonzero polynomial \(D_0(z)\) suffices to localize all coefficients. Take the product of the denominators defining the \(R_i\), the numerators and denominators defining the \(L_i\), and the numerator and denominator of the slice Jacobian determinant, all restricted to the slice. Higher derivative orders can raise the powers of these factors but introduce no new factors. With \(p=0\) the same calculation has only logarithmic derivative terms and constants.

### 3.3. Removing the denominators without another dimension

The following device is important. Taylor coefficients of a rational multiplier at an ordinary point could mix arbitrarily distant degrees. Instead work in
\[
                         A=\mathbb C[z,1/D_0].
\]
If \(D_0\) is constant, take the ordinary polynomial coordinates. Otherwise make a fixed invertible linear change and rescale \(D_0\) to be monic of degree \(b\ge1\) in \(z_p\). This is possible by choosing the last axis outside the zero set of the top homogeneous part. Put
\[
           s_j=z_j\ (j<p),\qquad s_p=z_p+1/D_0,\qquad
                             S=\mathbb C[s_1,\ldots,s_p].
\]
Then \(A\) is free over \(S\) on \(1,z_p,\ldots,z_p^b\). Indeed the two mutually inverse substitutions \(T=z_p,\ s_p=T+1/D_0\) and \(1/D_0=s_p-T\) identify it with
\[
        \mathbb C[s_1,\ldots,s_p,T]/
            ((T-s_p)D_0(s_1,\ldots,s_{p-1},T)+1).
\]
The defining polynomial is monic of degree \(b+1\) in \(T\), so division proves freeness as well as algebraic independence of the \(s_j\).

In this basis every fixed element of \(A\) acts by a fixed polynomial matrix over \(S\). Differentiation in \(z_j\) acts by a sum of a polynomial matrix and polynomial matrices times first derivatives in \(s\). Indeed differentiate the free basis, and use \(\partial_{z_j}s_i\in A\) on the coefficients. Therefore the bounded list of differential expressions in (H9), including their fixed polynomial multipliers, acts by matrices of polynomial differential operators of uniformly bounded orders and coefficient degrees. The numerical coefficients grow at most polynomially in \(k_\lambda\). In the coefficient array in \(s^\beta z_p^a\) this changes \(\beta\) by a bounded amount. The constant-denominator version has just the ordinary monomials.

All slice polynomials of degree \(\le Ck_\lambda\) have expansions with \(|\beta|\le C' k_\lambda\), since multiplication by a single \(z_j\) uses a fixed polynomial matrix. Take the full rows up to this bound for each \(\lambda\), including any unused ones. Their coordinates are \((n(\lambda),\beta)\), with the finite free-basis index as multiplicity. On an output type retain exactly its indicated rows after applying the polynomial differential operator. The output on physical vectors is exact by (H8)–(H9), since equality near the slice origin is equality as rational functions. There are uniformly boundedly many input types per output and conversely. This proves the displacement and entry bounds. By (H6) there are at most \(d\) label coordinates, and \(n(\lambda)\) controls the size from below. In fact injectivity and Weyl counting give \(r+p=d\) by counting rows up to energy \(K^2\).

### 3.4. Exponential conditioning, including on the boundary of the weight cone

On any fixed bounded polydisk, the slice polynomial has supremum at most \(e^{C k_\lambda}\|u\|\). The Lie matrices for the finitely many root vectors have norm \(O(k_\lambda)\), by the positive compact Casimir sum of squares and complex linearity. Thus (H7) gives this bound on a polydisk of radius at least one even after the fixed linear coordinate change. Cauchy estimates and the fixed polynomial matrices for multiplication by \(z_j\) give the same exponential upper bound for the coefficient norm, since each multiplication increases the sum of absolute coefficients by at most a fixed factor.

For the converse, first evaluate the free-basis expansion on a small slice neighborhood of zero where \(D_0\ne0\). The denominators in (H9) can be chosen nonzero at zero by the choice of \(g_0\) and of the transverse directions. The coordinates there are bounded, giving
\[
       \sup |F_s|\le e^{C k_\lambda}\|Q_\lambda u\|.
\]
On a fixed smaller open neighborhood of \(g_0\), the local representation \(F=L^n h(R)\) and the local inverse of \(R(g(z))\) give this same bound up to another \(e^{C k_\lambda}\), since the \(L_i\) and their reciprocals are uniformly bounded there.

For completeness, propagation of this bound to the entire compact real group costs only an exponential. Choose a real Lie algebra basis of circle generators of period \(2\pi\). Such generators span, since every Lie element is in a maximal torus algebra, spanned by its integral generators. Products of their exponentials cover a neighborhood of the identity, and finitely many repetitions cover the connected compact group by compactness. Use those fixed product coordinates followed by \(g_0\). Each variable gives a trigonometric polynomial of degree \(\le C k_\lambda\) by the weight bound after conjugating into a maximal torus. The small real product box maps into the neighborhood already controlled. For a single variable of degree \(m\), multiply by \(e^{imt}\) and interpolate the degree \(2m\) polynomial on \(2m+1\) equally spaced points of a fixed subarc of length less than \(\pi\). For the \(i\)-th node, \(0\le i\le 2m\), the product of chord distances to the other nodes is at least \((c/(2m))^{2m}i!(2m-i)!\), by the linear lower bound on the sine over a half quadrant. The numerator on the circle is at most \(2^{2m}\). Summing the Lagrange bounds and using \((2m)!\ge(2m/e)^{2m}\) costs at most \(C_1^{1+m}\). The constant case is immediate. Applying this one variable at a time proves the exponential propagation. Schur orthogonality in (H5) and polynomial growth of \(\dim V_\lambda\) give \(\|u\|\le e^{C k_\lambda}\|Q_\lambda u\|\). A left inverse of this norm is obtained by orthogonal projection onto the image followed by inversion. This proves Lemma H3. \(\square\)

An instructive feature of this proof is that several independent transverse directions enter with their full multiplicity. No simultaneous orthogonality of vanishing-order flags is used. The price is precisely that (H4) need not hold for adjoints on the auxiliary coefficient space.

## 4. Passing from algebraic rows to a stationary step

We give the construction for a compact time interval as in Theorem H. Fix the geometric mean transition \(B_*\) of [D, Sections 2–4](../dimensions_20261227/duality_max.md) for \(d\) type coordinates and the desired ambient dimension \(n\ge d+1\). Its norm off constants is at most \(\theta^N\), and we take \(N\) large enough that \(\theta^N<e^{-\tau_1s}\). It is self-adjoint positive semidefinite on the cluster probability space. For the graph-envelope alternative take the version of [E, Section 6](../dimensions_20261227/duality_max_growth.md) with [F](../dimensions_20261227/duality_max_embedding.md). The only properties needed below are the stated gap, the type profiles, the entrywise comparison, and the final placement.

### 4.1. Actual low eigenvectors and changed coordinates

Multiply \(Q_\lambda\) by \(e^{-C_0 k_\lambda}\) for a sufficiently large fixed \(C_0\) to make its norm at most \(e^{-k_\lambda}\). The corresponding row and column change of \(B_f\) keeps the polynomial entry bound, since the input and output \(k_\lambda\)'s differ by a bounded amount. Left inverses still have at most exponential norm. For the real observed probes use real and imaginary coordinates on this auxiliary system, restricted to real inputs. This introduces only a factor two in multiplicity. One may first do all the constructions on the complexification, then take real parts of output in any physical real basis.

Choose a large integer \(R\), to be fixed last. All energies with \(\sqrt{1+E_\lambda}\le R\) use their actual real orthonormal eigenbasis as coordinates, including \(1\) and the specified \(f_p\)'s. Call these low, and leave all remaining coefficient rows high. Use label zero on the low indices. Fold signed high coordinates by absolute value, keeping the finite multiplicity. On the altered system write \(Q\) for the coordinate map, \(B_p\) for the matrix of multiplication by \(f_p\) in the sense of (H4), and \(E_i\) for row energies. More precisely, keep the original blocks of \(B_p\) between high rows. Use the physical blocks between low coordinates. At either interface compose the actual physical multiplication block with \(Q\) on a high output or a left inverse on a high input, taking real parts on a real output when necessary. Thus \(Q\) is bounded, the heat is diagonal on the rows, and
\[
             Q M_{f_p}=B_p Q,\qquad
             (B_p)_{0i}=\delta_{pi},\qquad
             (B_p)_{j0}=\delta_{jp}.                              \tag{H10}
\]
Here index zero is the constant. The last two identities use orthogonality of \(f_p\) to all high inputs. The same reasoning gives zero across the low-high interface if the low index is observed, once all products of two observed functions lie in the low space. This holds for all large \(R\) since these are representative functions.

Put \(k_i=\sqrt{1+E_i}\). The following estimates hold with constants independent of \(R\).

* Every index has at most polynomially many neighbors in \(R\) under the finite set of matrices \(B_p\). A nonzero entry implies \(|k_i-k_j|\le C\) by the quadratic Casimir formula and bounded weight displacement, also for arbitrary changes of basis in the low energy spaces.
* The bounds \(|(B_p)_{ji}|\le e^{C(1+k_i)}\) hold across the interface, occurring only within \(C\) of \(R\), and a polynomial bound in \(1+k_i\) holds between high indices. The number of low indices is \(O(R^d)\). Label displacement is at most \(l\le C(1+R)\), \(l\ge1\), and multiplicity is \(O((1+R)^d)\). The number of high indices through size \(k_i\le K\) is at most \(C(1+K)^d\).

These estimates follow from Lemma H3 and orthogonal compression of the bounded physical multipliers. In making an interface block one may use the whole energy space. Its dimension is polynomially bounded, and type displacement controls the energy difference even when different weights have the same energy.

### 4.2. Geometric profiles

Use [D, (9)–(13)](../dimensions_20261227/duality_max.md) on nonconstant indices with the label plateau parameter there \(H=2l+1\) and \(T=4l+1\). At each cluster there are at most \(D_R\) active nonconstant indices with \(D_R\) bounded by a polynomial in \(1+R\), by the count after (10) of D. Let \(\alpha_i\) be their nonnegative unit profiles and \(W_i\) the corresponding positive semidefinite contractions on the cluster space. They vanish off the active support of \(i\), in both entries for \(W_i\). For every low index \(\alpha_i=1,\ W_i=B_*\). The identities needed here are
\[
 \begin{split}
      &0\le W_i\le C_N B_* \quad\hbox{entrywise},\qquad
                              W_i\alpha_i=\alpha_i,\\
      &W_j\alpha_i=\omega_{ij}^{-1}\alpha_j,\qquad
            1\le\omega_{ij}\le \sec(\pi l/(2T))^d
             \quad\hbox{for label distance at most }l .
 \end{split}                                                       \tag{H11}
\]
In particular \(C_N\) is independent of \(R\). No smallness of \(\omega-1\) is needed. Write \(C_{p,ji}=\omega_{ij}(B_p)_{ji}\) on the indicated pairs of nonconstant indices and zero elsewhere. For low-low entries this is the usual physical triple integral, since both labels are zero. High-high entries may be asymmetric.

### 4.3. Two finite conditional systems

At each cluster we require real variables \(A_i,D_i\) for its active nonconstant indices, with an observed tuple \(g_p=A_p=D_p\), satisfying
\[
 \mathbb E A_i=\mathbb E D_i=0,\qquad
       \mathbb E D_j A_i=\delta_{ij},\qquad
       \mathbb E D_j g_p A_i=C_{p,ji}.                            \tag{H12}
\]
Expectations in this section are conditional at a cluster. The letter \(D_i\) here denotes an analysis variable, not the geometric matrix of D. The low variables will be identical for analysis and synthesis.

First take a finite cubature for products through degree three of the real low eigenfunctions \(\phi_i\), preserving probability volume. This exists by the finite-dimensional convex hull theorem on the compact image, with polynomially many atoms in \(R\). Denote a retained node by \(y\). Independently take a common symmetric sign \(Z\) and independent symmetric signs \(V_i\) for all low nonconstant indices, including \(V_p\) for the probes. Fix \(0<\epsilon\le1/8\), independent of \(R\), and set
\[
 \begin{split}
   c&=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
   a_Z=\frac{1+\epsilon\sqrt c\,Z}{\sqrt{1+\epsilon^2}},\qquad
   b=\frac{\epsilon\sqrt{1-c}}{\sqrt{1+\epsilon^2}},\\
   A_i&=D_i=a_Z\phi_i(y)+bV_i\qquad(i\text{ low},\ i\ne0).
 \end{split}                                                       \tag{H13}
\]
Here \(0<c<1\), \(\mathbb E a_Z^2+b^2=1\), and \(\mathbb E a_Z^3=1\). Thus (H12) holds on the low indices, since the low eigenfunctions and the signs are centered and odd total sign moments vanish. Moreover
\[
 |A_i-\phi_i(y)|\le4\epsilon\|\phi_i\|_\infty,\qquad
 |A_i|\le2\|\phi_i\|_\infty .                                     \tag{H14}
\]

For each active high \(i,j\), use the following polynomials in the low signs. The sums over \(h\) use all low nonconstant, unobserved indices.
\[
       L_i=b^{-2}\sum_{p,h} C_{p,h i} V_p V_h,\qquad
       R_j'=b^{-2}\sum_{p,h} C_{p,j h} V_p V_h.
\]
Take further independent symmetric signs \(\zeta_i\) on active high indices and put
\[
 \begin{split}
    X_{ji}(V)&=\delta_{ji}-\mathbb E(R_j'L_i)+
                              b^{-1}\sum_p C_{p,ji} V_p,\\
    A_i&=L_i+\zeta_i,\qquad
    D_j=R_j'+\sum_i X_{ji}(V)\zeta_i .
 \end{split}                                                       \tag{H15}
\]
Then (H12) holds on every pair. For the low-high triples only the two sign factors of the two low variables contribute, selecting the unique pair \(V_p V_h\). If the other low index is itself observed, the result and the target both vanish. The high variables are orthogonal to all low variables and to constants. On a high-high pair the average over \(\zeta\) gives \(R_j'L_i+X_{ji}\). Its mean is \(\delta_{ji}\), and in the observed triple the contribution of \(R_j'L_i V_p\) vanishes by odd parity. The remaining linear term yields exactly \(C_{p,ji}\). This proves (H12) including diagonal entries. The use of distinct \(A_i,D_i\) avoids any positivity or symmetry claim about the array \(X\).

All joint distributions are finite, with a common upper bound on the number of conditional outcomes for the eventually fixed \(R\). Uniformly over the clusters, the active high variables have the bound
\[
                 |A_i|+|D_i|\le \exp(C_\epsilon k_i).             \tag{H16}
\]
Indeed the counts are polynomial in \(R\le k_i\), the interface costs are at most exponential there, and each matrix entry between high indices is polynomially bounded at that energy. The constant product \(\mathbb E(R_j'L_i)\) is zero unless both rows meet the interface. These estimates are independent of \(R\) once \(\epsilon\) is fixed.

### 4.4. Exact propagation, positivity and the cutoff

Give each site its cluster mass times its conditional probability. Extend the variables by zero outside the associated active clusters. For a site function \(h\), let \(h_0\) denote its conditional mean and \(h_i=\mathbb E(D_i h\mid\text{cluster})\). Define
\[
 P_\tau h=B_*h_0+\sum_{i\ne0}e^{-\tau E_i} A_i W_i h_i,\qquad
 J_0 e_0=1,\qquad J_0 e_i=\alpha_i A_i \ (i\ne0).                 \tag{H17}
\]
The operators in (H17) are well defined on the site Hilbert space by the estimates below. The conditional laws give \(P_\tau1=P_\tau^*1=1\). They also show that \(P_\tau\)'s commute, by multiplying through the identity \(\mathbb E D_j A_i=\delta_{ij}\).

Choose \(\epsilon\) so that
\[
    12\epsilon\sum_{\phi_i\ne 1}
           e^{-\tau_0 E_i}\|\phi_i\|_\infty^2<c_*/4
\]
in a full orthonormal physical basis, where \(c_*>0\) is the minimum of the continuum heat density on the chosen time interval. The summability is [D, (7)](../dimensions_20261227/duality_max.md), also uniform over orthogonal changes inside energy spaces by the heat diagonal bound. Relative to the lifted mean transition, with entries \(B_*(z,z')\) times the destination conditional probability, the low part including the mean differs from the heat density at the two retained nodes by at most this displayed cost plus the omitted physical tail, by (H14). It is at least \(c_*/2\) on all positive mean entries for sufficiently large \(R\) and is reversible.

The high part of each entry in absolute value is at most the same lifted mean entry times
\[
           \delta_R=C_N\sum_{\text{high }i}
                    e^{-\tau_0 E_i+2C_\epsilon k_i}
                              \longrightarrow0                    \tag{H18}
\]
by (H11), (H16), and polynomial row counting. On a vanishing mean entry all parts vanish. The lifted mean is a stationary Markov contraction, so (H18) bounds the high operator norm as well and gives absolute norm convergence of its series. Fix \(R\) once so large that \(\delta_R<c_*/4\), \(2\delta_R\le\eta c_*/4\), and \(\delta_R<e^{-\tau_1s}\). Then \(P_\tau\) is stochastic, its support is the full lifted mean support, and (H2) follows by reversibility of the mean and low part and the two bounds on the high part. No measurement incurs a truncation error.

The mean functions of clusters, and the full spaces of cluster functions times each low \(A_i\), form mutually orthogonal reducing spaces. This follows from orthogonality of both high systems to these variables. On them the actions are \(B_*\) and \(e^{-\tau E_i}B_*\). On the remaining orthogonal complement only the high action remains, of norm at most \(\delta_R\). Thus the observed channels are orthonormal eigenvectors of \(P_\tau\) and of \(P_\tau^*\), and the complementary norm is strictly below \(e^{-\tau s}\), using the choice of \(N\) and the strict inequality \(E_i>s\) for any unobserved physical eigenvalue. This proves the claimed complete cutoff.

Finally \(U=J_0Q\), initially on finite physical sums, is a bounded map into the site Hilbert space. Indeed the synthesis variables outside the finite interface are just the independent \(\zeta_i\)'s and their \(\alpha_i\)'s have unit norm, so there \(J_0\) is isometric. The finite remaining columns have finite norm. The coordinate map \(Q\) was bounded by construction. The conditional pair identity also shows \(J_0\) is injective on finite columns. For any \(i,j\ne0\), the incoming conditional coefficient at \(j\) from multiplying \(J_0 e_i\) by \(g_p\) is \(\alpha_i C_{p,ji}\) where \(j\) is active. The missing values off that support are irrelevant to \(W_j\). By (H11), applying \(W_j\) gives exactly \(\alpha_j(B_p)_{ji}\). The constant output is \(\delta_{pi}\) since \(\alpha_p=1\), and the constant input gives just the probe. With \(b_i(\tau)=e^{-\tau E_i}\), this proves on finite arrays
\[
    P_\tau J_0=J_0\operatorname{diag}(b_i(\tau)),\qquad
    P_\tau M_{g_p}J_0
           =J_0\operatorname{diag}(b_i(\tau)) B_p .
\]
Composing with \(Q\) proves (H3) and \(P_\tau U=U K_\tau\) on physical vectors, first on finite sums and then by continuity. Also \(U1=1,\ Uf_p=g_p\) and the stationary mean of \(Uu\) is the continuum mean of \(u\). Successive propagation from the right gives all the requested moments including mixed steps. The identities \(r_w=Uv_w\) and paired agreement give (H1) for each fixed step.

The final block placement of [D, Section 6](../dimensions_20261227/duality_max.md) now applies, since it uses only the support and the uniform finite outcome count. For the graph envelope the substitution of E and F noted above uses these same properties. For \(n>d+1\) in the envelope case one may also embed the \(d+1\) construction in a coordinate plane, if full occupancy is not requested. This proves Theorem H. \(\square\)

## 5. What remains for exact detailed balance

The exponential conditioning in Lemma H3 is harmless after a positive heat wait. It gives no uniform isometry on the reached algebra. The use of (H15) is what permits an asymmetric coupling at that point. Replacing the two systems by one would force the conditional cubic array to be symmetric, and taking the reversible part of (H17) does not preserve (H3) in general.

Specifically, if a microscopic law with the same words is reversible, (H1) strengthens to equality of the actual column Gram matrices with the measured \(H_k\). The uniquely prescribed map on propagated columns is then an isometry. The present theorem gives equality of ranks and a bounded injective map on these finite spans, with no uniform inverse required. The remaining sufficient problem from [SF](../dimensions_20261227/duality_max_frame.md) is to make a dimension-sized sparse extension isometric and self-adjoint. Neither the polynomial sparsity of (H9) nor the rank equality (H1) supplies that step.
