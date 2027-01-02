# Checking the joint slice and extending it to double quotients

The transverse encoding in [NH and JC](normal.md) works. It admits a direct higher-jet formula which avoids commuting differential operators with variable coefficients. It also extends to **double quotients**, allowing singular orbits and arbitrary connected intermediate subgroups. In particular the upper dimension for the heat induced on a compact Lie group by taking invariants of any left-right subgroup is exactly the **generic orbit codimension** whenever the measured algebra has full differential rank there.

## 1. Checks on NH and JC

The following are the points where the label count or the analytic control could have failed.

* In (NH2) first project the isotropy intersection to the Cartan algebra, then count the kernel of that projection in the positive nilpotent algebra. At a common nonzero point of the chosen highest functions the Cartan image is annihilated by all their weights. For a vector in the kernel supported only on active roots, choose a nonzero coefficient of smallest height. Bracketing with the opposite root gives a Cartan term only there. Any distinct surviving bracket is a positive root: at equal height a nonzero root cannot have height zero. At least one chosen label detects the Cartan term since those labels span all occurring labels. This proves the dimension estimate even for a nontrivial center or disconnected final subgroup.
* In (NH3) a local complex chart suffices. Exponentiating the selected complex negative root directions on the representation side gives a polynomial extension of the slice values. The local submersion and uniqueness of analytic continuation apply on the connected ambient group. No complexification of a disconnected stabilizer is required.
* The localization (NH4) is genuinely free over the indicated polynomial ring. The inverse sends \(1/f\) to \(u-x\), since \((u-x)f=1\). The monic relation gives unique reduction with no hidden relation among \(y,u\). In \(D=0\) rescale the constant to one. A derivative of a basis monomial either drops one unbounded exponent and multiplies by a fixed element of the localization, or differentiates a bounded slot. Thus all shifts are uniformly bounded at each fixed differential order. Truncation is made only **after** applying a complete differential operation. Truncating between derivatives could lose contributions which return from outside the box.
* At level \(j\) the norm convention on intertwiners in (NH10) gives \(\langle C v,Dv\rangle=\operatorname{tr}(C^*D)/\dim V_{j+1}\) by Schur's lemma for any common unit vector \(v\) in the child representation. In particular the norm formula survives sums of tensors. The product-variety encoding is faithful despite its ambient dimension exceeding the quotient dimension.
* The weight lists need only generate a lattice. They need not be saturated or freely generate a monoid. Products of nonzero highest functions on the connected product are nonzero by real analyticity. For independent ratios the common-denominator argument in (NH11) produces \(\binom{n+c}{c}\) independent vectors **at each** of the \(r\)-parameter family of distinct lists. It is legitimate to use the normal Casimir for counting these spaces, even when the metric to be realized assigns different energies.
* Tensor coupling on a local intertwiner block in (NH13) requires both highest legs. The left one uses the bounded lowering expansion on the large dual. The right one uses that expansion on the large child and transfers by the intertwiner to a right derivative on its parent group. Finite-depth lowering coefficients are polynomially bounded by [LC §2.1](Lie2.md). Right and left invariant frames are related by adjoint coefficients. Taking the Hilbert adjoint moves the fixed small legs across each tensor map with the normalized dimension ratios. This is the same contraction as in [SF1](review-sumrank.md). It does not require a well-conditioned basis of actual multiplicity vectors.
* In conditioning, the ratio-fiber identity gives a bound on a fixed complex product chart before interpolation. The periodic-generator cubes can then be chosen once on the whole connected compact product of groups. The \(e^{CR\log R}\) loss stated in NH suffices. In fact the interpolation loss here can be taken \(e^{CR}\): for \(2n+1\) equally spaced nodes on a small fixed arc, the denominator at node \(j\) is bounded below by \((c/n)^{2n}j!(2n-j)!\). Summing the Lagrange bounds \(2^{2n}(n/c)^{2n}/(j!(2n-j)!)\) gives an exponential in \(n\) by the factorial estimate. There are only a fixed number of variables. This improvement concerns the transverse encoding; separate unrestricted lowering synthesis can still have factorial growth.

## 2. Higher jets by implicit differentiation

Here is an alternative proof of the delicate differential statement of JC. It will be useful again below.

Let \(\mathcal F_\lambda\) be finite-dimensional spaces of representative functions on a connected compact product \(Y\), indexed by occurring integral lists with the graded multiplication property of JC. Suppose all their elements are eigenfunctions for left Borel actions in each group variable, with character determined by the list. Let \(r\) be the rank of the list lattice and choose \(r\) independent occurring lists \(\gamma_i\) with nonzero functions \(f_i\). Let \(R=(R_1,\ldots,R_c)\) be a maximal independent tuple of equal-degree ratios as in (NH11). Choose a common regular point \(y_0\) of \(R\) where all these denominators and \(f_i\)'s are nonzero. Maximality is for the complex rank on the complexified tangent. It suffices to test that rank at real points because the minors continue holomorphically.

The ratios are killed by each left Borel, so \(c\) negative-root directions in the product give an invertible derivative minor. Let \(s(z)\) denote the corresponding product exponential slice at \(y_0\), \(s(0)=y_0\). Then \(r_0=R\circ s\) has a local holomorphic inverse. Use the notation \(z(y)=r_0^{-1}(R(y))\) on a fixed small product chart with connected fibers of \(R\). For \(\lambda=\sum a_i\gamma_i\), \(h\in\mathcal F_\lambda\), and \(p_h=h\circ s\), one has
\[
 h(y)=p_h(z(y))
  \exp\left(\sum_i a_i\{\log f_i(y)-\log f_i(s(z(y)))\}\right).
 \tag{JN1}
\]
Indeed raising \(h\) to clear denominators and compensating by the \(f_i\)'s gives an equal-degree ratio. Its differential kills \(\ker dR\) by maximality and analytic continuation, including through zeros wherever the selected denominators are nonzero. Equivalently the differential of \(h\prod f_i^{-a_i}\) kills this kernel, initially away from zeros and then by continuity. This normalized function is constant on the connected fibers. Take consistent local logarithms. Formula (JN1) avoids extracting roots of \(h\), which may vanish identically along some fibers.

Every fixed left- or right-invariant derivative of \(R\) or \(f_i\), evaluated at \(s(z)\), is rational in \(z\) with denominator nonzero at zero. This follows because these derivatives preserve the representative-function ring before division, and the chosen root exponentials are polynomial in every finite-dimensional representation. Differentiate
\[
                        r_0(z(y))=R(y)
\]
in an ordered word of invariant directions. In the highest order unknown derivative of \(z(y)\) the coefficient at \(y=s(z)\) is just \(Dr_0(z)\). All remaining terms use lower-order derivatives, so induction proves rationality of each fixed jet on the graph. The exponential factor of (JN1) is exactly one on that graph. Its derivatives there are therefore rational in \(z\) and polynomial in the \(a_i\). In particular **no nonintegral powers of rational functions** remain in the differential formula. For finitely many words of bounded length choose a single product \(f\) of all denominators. This proves the finite-shift conclusion using (NH4)–(NH5). When \(c=0\), (JN1) simply determines everything by the value at \(y_0\).

The character coordinates on a fixed chart are bounded by \(O(R_*)\) when the input list has size \(O(R_*)\), with \(R_*\ge2\). The exponential multiplier in (JN1) thus has modulus at most \(e^{CR_*}\) there. The slice parameters remain in a fixed compact neighborhood avoiding \(f=0\). Consequently the proof of (NH6), with the preceding refinement, gives
\[
       e^{-CR_*}\|h\|_{L^2(Y)}
        \le\|I h\|\le e^{CR_*}\|h\|_{L^2(Y)}
 \tag{JN2}
\]
for the module coefficient array \(I h\) when all involved representation weights are \(O(R_*)\). For the upper bound expand the finitely many root exponentials in the representation matrices. The sum of their absolute operator-coefficient norms is at most \(e^{CR_*}\) by the generator norm bounds. For linear combinations use the orthogonal Peter–Weyl basis in the product of the fixed types, whose total dimension and normalization costs are polynomial in \(R_*\). A fixed coordinate change and \(O(R_*)\) fixed-matrix multiplications in the module increase the bound by at most another exponential.


## 3. Two-sided branching and potentially singular double quotients

Let \(G\) be compact connected and put \(P=G\times G\), acting on \(G\) by
\((a,b)g=ag b^{-1}\). Take **any** chain
\[
                 P=P_0\supset P_1\supset\cdots\supset P_s
                                      \supset K
\]
with \(P_j\) closed connected and \(K\) closed, possibly disconnected. Put \(X=K\backslash G\) for the orbit space of this action and give it the pushed probability Haar measure. Define
\[
                   d=\dim G-\max_{g\in G}\dim(Kg)>0 .
\]
Here \(Kg\) denotes the orbit for the left-right action. Neither freeness nor finite stabilizers are assumed. This includes \(H_1\backslash G/H_2\), free biquotients, and conjugation quotients. The intermediate groups need not respect the two factors of \(P\). For instance independent left and right chains can be interleaved, or a diagonal subgroup can occur in the chain.

Write \(V_0=U_\alpha^*\boxtimes U_\alpha\) for the multiplicity-one \(P\)-types of \(L^2(G)\), with \(U_\alpha\) irreducible for \(G\). Restrict these through the chain and take \(K\)-invariants at the end. Fix an occurring list \(\lambda\) of irreducibles \(V_j\) at every level, labeled by their dual highest weights. The corresponding Hilbert block of \(L^2(X)\) is
\[
                  \mathcal D_\lambda=
           \bigotimes_{j<s}\operatorname{Hom}_{P_{j+1}}(V_{j+1},V_j)
                                      \otimes V_s^K .            \tag{JN3}
\]
Use the normalized intertwiner norms of JC. Formula (JN3) has no free top factor. Both sides of the original matrix coefficient have been combined in \(V_0\).

**Theorem BQ.** Suppose the compact Markov heat hypotheses of [realization](realization.md) hold on \(X\). Suppose its generator acts as one scalar \(E_\lambda\) on each entire (JN3). For \(R_\lambda=2+|\alpha|\), require
\[
          E_\lambda/R_\lambda\longrightarrow\infty
                \quad\text{as }R_\lambda\to\infty
                \text{ through occurring labels}.                \tag{JN4}
\]
Then every complete finite band admits the full directed realization (C12) in \(d\) separated coordinates. The same conclusion holds on any further quotient whose probability pullback is reducing for the heat, with the compact positive-kernel hypotheses downstairs. For the quotient assertion the measured marks pull back to actual multiplication operators. If the measured multiplication and heat expressions of linearly bounded depth contain all monomials through order \(n\) in \(d\) functions with image containing an open set, then both concentrated directed minima equal \(d\). In particular this lower bound applies to a separating finite band on \(X\) itself, or to a measured gradient algebra of rank \(d\) in the diffusion setting.

The superlinear bound is a sufficient hypothesis for this encoding. A second-order elliptic operator upstairs dominating the bi-invariant Laplacian up to positive scale and an additive constant automatically gives it on invariant functions. The stronger growth of ordinary elliptic energies is not needed in the proof.

### 3.1. An elementary orbit count in place of the Weyl law

Write \(W(n)\) for the span in \(L^2(G)^K\) of the indicated \(P\)-types through \(|\alpha|\le n\). Then
\[
                         \dim W(n)\asymp (1+n)^d .               \tag{JN5}
\]

For the upper estimate choose a point of maximum orbit dimension. There are \(d\) periodic generators of \(G\), normalized to period \(2\pi\), whose left motions at this point complement the orbit tangent. Indeed all periodic generators span, by the maximal torus argument of NH. Take the product of these exponentials before the chosen point as a transverse parameter map. The union of nearby \(K\)-orbits of its image contains a neighborhood by the submersion theorem. An invariant representative function is therefore determined by its restriction to that map, by analyticity and connectedness of \(G\). For \(|\alpha|\le n\) this restriction is a trigonometric polynomial of degree \(O(1+n)\) separately in \(d\) parameters. This proves the upper estimate. In particular the estimate need not count any exceptional singular orbit with its larger tangent codimension.

For the reverse estimate the invariant representative functions separate orbits, by uniform approximation with matrix coefficients and compact-group averaging. They are real analytic. Choose a maximal independent finite list of real differentials among them, of size \(a\), at some point. Independence persists on an open set. This set intersects the locus of maximum orbit dimension by analyticity of the action and the nonvanishing of an appropriate infinitesimal-action minor on a dense open set. There \(a\le d\). Locally the chosen list is a submersion and every other invariant representative function has differential in the span of the list. All these functions are therefore constant on a connected local fiber. Separation forces the fiber to lie in a single orbit. Its dimension is \(\dim G-a\), which cannot exceed the orbit dimension, proving \(a=d\). The chosen functions have independent monomials of degrees through \(k\) by the open image. These lie in \(W(Ck+C)\) by the tensor weight bound. This proves (JN5).

The same local submersion argument applies to any finite separating band since its members belong to \(W(n)\) for some finite \(n\). When it is a separating family downstairs, it separates the orbits after pullback. Independent monomials have cost at most linear in degree: the heat-depth filtration contains ordinary products, by strong approximation of the identity through signed heat steps. [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) or [SR](sumrank.md) gives the lower bound. On a singular orbit space the rank is tested only on a patch of maximum orbit dimension. The hypothesized monomial condition on a further quotient is separate, since further identifications can change dimension.

### 3.2. Exact count of transverse coordinates

On \(Y=\prod_{j=0}^s P_j\) use the joint highest functions of (NH10) on the tensors in (JN3). The injection and its \(L^2\)-normalization are unchanged. The spaces form a graded algebra: products have the summed highest weights on the left and the right, and the terminal fixed condition. At the top the dual pairing of the two labels is preserved because taking the highest weight of the dual, \(\alpha\mapsto-w_0\alpha\), is linear. Thus the sum list is again allowed by Peter–Weyl on \(G\). All nonzero products stay nonzero since \(Y\) is connected. The top constraint is crucial: counting two independent representations of \(G\) would be an overcount.

Let \(r\) be the rank of the occurring list lattice, \(c\) the maximal rank of equal-degree ratios. Then
\[
                              r+c=d .                            \tag{JN6}
\]
Indeed choose \(r\) independent degrees and \(c\) independent ratios. The common-denominator construction in (NH11) gives \(\gg n^r\) distinct degrees of size \(O(n)\), each with \(\gg n^c\) independent functions. Each such degree corresponds to its actual multiplicity block in \(W(Cn)\). Thus \(r+c\le d\) by (JN5). Conversely every occurring list over a top \(|\alpha|\le n\) has size \(O(1+n)\) by restriction, so there are \(O((1+n)^r)\) possibilities. The polynomial slice in §2 has degree \(O(1+n)\) in \(c\) variables and determines every such highest function. Thus the total dimension is \(O((1+n)^{r+c})\), forcing the reverse inequality by (JN5). This also proves exact equality \(r+b+c=d\) for the count (NH11) of JC by taking the corresponding free top factor into account there. Its dimension is \(O((1+n)^b)\) by Weyl's formula on the active roots, and the normal homogeneous Weyl lower bound supplies the reverse inequality.


### 3.3. Tensor couplings and positivity

An eigenfunction in a fixed finite band belongs to \(W(n)\) for some finite \(n\) by (JN4). Expand a mark into finitely many pure tensors for its small lists. On the top \(P\)-modules take the **actual** product of functions on \(G\), projected onto an output type \(V'_0\). This is a \(P\)-equivariant linear map
\[
                 J_0^*: V_0\otimes U_0\longrightarrow V'_0 ,
\]
where \(U_0\) is the small top type. Its norm is uniformly bounded: expand in a fixed orthonormal basis of \(U_0\), use the sup norms of those finitely many functions, then use that projection has norm one. In particular this procedure needs no assumption about tensor multiplicities or nonzero projections of every abstract tensor type.

At every child level insert an orthogonal decomposition of the restricted tensor product with isometric embeddings \(J_j:V'_j\to V_j\otimes U_j\). Each contribution on intertwiners is
\[
         C_j\mapsto J_j^*(C_j\otimes D_j)J_{j+1},
             \qquad w\mapsto J_s^*(w\otimes v)
\]
at the terminal fixed-vector space, using the small tensors \(D_j,v\). The case \(s=0\) uses just the last formula with \(J_0^*\). Consecutive insertions are resolutions of the identity, so the sum is the actual product on \(L^2(X)\). Every occurring output list differs by a bounded amount at each level by tensor shifts in both directions. The number of terms and all dimension normalizations are at most polynomial in \(R_\lambda\).

On the joint highest functions these block maps use bounded-order differential operations with polynomially bounded coefficients in the representation scale, by the two-leg argument in §1. Section 2 supplies matrices of bounded displacement for the resulting maps of module arrays. In fact to use adjoint synthesis one may apply this directly to the reverse **multiplication block**, since a real measured mark is self-adjoint. If \(I_\lambda\) is the injective encoding on (JN3) and
\[
       I_\lambda M_{\lambda\mu}=D_{\lambda\mu} I_\mu,
\]
then \(M_{\mu\lambda}I_\lambda^*=I_\mu^*D_{\lambda\mu}^*\). Summing over the blocks gives \(ST_i=M_iS\) with \(S_\lambda=I_\lambda^*\), and for the blank take \(T_0=I\). A right inverse of \(S_\lambda\) and \(S_\lambda\) itself have norms at most \(e^{C R_\lambda}\) by (JN2) and the polynomial normalization in (NH10).

A basis of the list lattice gives \(r\) integer labels, and (NH5) gives \(c\) more with a fixed finite slot. Realifying complex coefficient arrays and folding signs gives a bounded-fiber grid with bounded displacements in \(d\) dimensions by (JN6). The number of labels for \(R_\lambda\le n\) is polynomial by the slice support bound. Condition (JN4) gives all subexponential energy estimates required by [PB1](review-Lie.md): for every fixed \(\epsilon>0\), the high-scale estimates \(e^{C R_\lambda}\le e^{\epsilon E_\lambda}\) hold eventually, and label counts below any energy are polynomial by the eventual linear lower growth. The block-scalar hypothesis makes the synthesis and its right inverse energy preserving. Real positivity of the placement is exactly the conclusion of PB1. It uses the genuine low kernel on the measured quotient. The auxiliary label matrices need not be positive. This completes BQ.

## 4. Concrete operators and sharp limits of the assumptions

### 4.1. A full family on possibly singular quotients

Give \(G\) any positive bi-invariant metric and restrict its heat to the invariant functions for any closed \(K\le G\times G\). The compact orbit space has a compatible metric, for instance the minimum of the invariant distances between representatives. Its invariant heat has continuous strictly positive kernel
\[
              \overline k_t(Kx,Ky)=\int_K k_t(x,k y)\,dk
\]
with respect to the pushed Haar probability. The expression is well-defined since the action is isometric and the heat commutes with it. Integration against invariant functions gives the original semigroup on their pullbacks. The full support and simple constants descend. The Laplacian acts by the top Casimir on all of (JN3). Thus BQ applies even at orbits where the quotient is singular.

Every sufficiently high complete band here has sharp minimum \(d\). Indeed the independent invariant representative functions of §3.1 belong to a finite union of top types, all of finite energy, so some finite band contains them. The same argument applies to any of the scalar operators of BQ. In particular a large separating family does not have to be supplied in advance to obtain eventual sharpness.

For example, for conjugation on a compact connected \(G\) the dimension is \(\operatorname{rank}G\). Each element is in a maximal torus. A regular torus element has exactly that torus as the Lie algebra of its centralizer by inspection of the root characters, giving the claimed maximal orbit dimension. This yields the sharp comparison on the compact space of a maximal torus modulo its Weyl group, with its induced weighted heat, including singular orbit types. For \(SO(2)\backslash SO(3)/SO(2)\), the generic orbits have dimension two since the two axial stabilizer lines differ at a generic rotation. The sharp placement is one-dimensional for sufficiently high bands.

### 4.2. Coupled intermediate subgroups

Write the infinitesimal \(P\)-operators on \(G\) as self-adjoint generators. Use any real linear combination of invariant quadratic Casimirs of the \(P_j\), and a real quadratic form in the central generators of the different levels. These central generators commute pairwise by nesting. The Casimirs commute with one another and with the central generators, again by nesting. On a branch list they have scalar values by the specified representation and central characters. Each term commutes with the terminal \(K\). If the resulting differential operator on \(G\) is positive definite in its principal quadratic form everywhere, it gives a symmetric elliptic diffusion for Haar measure. Indeed each generating vector field is divergence free, so the symmetric quadratic expression has the energy form of its principal cometric and kills constants. Uniform ellipticity dominates a fixed positive multiple of the bi-invariant form. Its heat is smooth and strictly positive by compact elliptic regularity and the strong maximum principle. It preserves the top \(P\)-types and acts diagonally on the specified list subspaces. Restriction to invariant functions gives the required kernel by the same averaging argument; here one only needs that the terminal symmetry commutes with the operator.

There is a useful weaker condition for a free action. It suffices that the principal form be positive on the annihilator of the orbit tangent at every point. Invariant functions then define a smooth uniformly elliptic positive diffusion downstairs by taking the differential operator on their pullbacks. The form identity and positivity hold on these functions before completion. Its energies dominate the normal invariant form by compactness on the horizontal unit bundle. This argument requires no ellipticity or positivity on the unused upstairs directions. It also applies on smooth homogeneous quotients of constant orbit type where the projection is a submersion.

One must distinguish the weighted diffusion so obtained from the Laplace–Beltrami operator of the downstairs principal metric. In the free case, relative to Riemannian volume \(dv_g\) let the pushed probability have positive smooth density \(w\). The descended generator is
\[
                    -w^{-1}\operatorname{div}_g(w\nabla_g).
\]
It equals the ordinary nonnegative Laplacian precisely when \(w\) is constant. Indeed the first-order discrepancy acts by the gradient of \(\log w\) up to sign. This qualification is essential for biquotients with varying orbit volumes. For example on \(G=SU(2)\) the free right circle action alone gives the homogeneous two-sphere with constant fiber volume. The conjugation action by a circle instead has exceptional fixed points, and the averaging proof concerns the induced measure and operator throughout.

Disconnected intermediate groups are allowed for this **quadratic differential** construction by replacing them by their identity components. Retain \(K^0\) for the terminal connected chain and then restrict by the finite residual group \(K/K^0\) via PB1, provided the operator and measured space have the stated residual symmetry and heat properties. The orbit dimension is unchanged. Scalarity for representations of disconnected intermediate groups alone would not in general imply scalarity after forgetting the component labels.

The unrestricted non-scalar case remains different. Even a bounded-order differential expression on the joint multiplicity coordinates does not automatically give a local matrix for every positive time. The proof uses scalarity only to make the heat diagonal on the finite array blocks. It gives no argument for arbitrary motion within a large branching block.


## 5. Removing the exponential conditioning loss

The superlinear condition (JN4) can actually be weakened to
\[
                 E_\lambda/\log R_\lambda\longrightarrow\infty .
                 \tag{JN7}
\]
The key is a finite change of basis over a long interval of scales. It gives good conditioning only near the low space while keeping all label transitions uniformly controlled. It does not orthogonalize the whole infinite synthesis.

### 5.1. A balancing lemma

Suppose abstract finite-dimensional labels \(L_\lambda\) map surjectively by \(S_\lambda\) to physical blocks \(H_\lambda\), each block assigned energy \(E_\lambda\). Assume the following.

* The number of labels with scale \(2\le R_\lambda\le n\) is polynomial in \(n\).
* The nonzero singular values of \(S_\lambda\) lie between \(e^{-C R_\lambda}\) and \(e^{C R_\lambda}\).
* For each measured mark a lift \(T\) satisfies \(ST=MS\) with \(M\) bounded. Its nonzero entries have bounded grid displacement, connect only scales with \(|R_\lambda-R_\mu|\le C_0\), and the block norms have polynomial growth in the scales. The unit lift is the identity.
* The usual compact positive heat assumptions on the measured space and (JN7) hold, with an optional reducing pullback as in PB1.

Then the conclusion of PB1 holds in the same grid dimension. All these assumptions for BQ follow from (JN2), bounded list shifts and bounded differential order when (JN7) holds.

**Proof.** Write
\[
     L_\lambda=A_\lambda\oplus N_\lambda,\qquad N_\lambda=\ker S_\lambda,
        \qquad S_\lambda|_{A_\lambda}=U_\lambda D_\lambda
\]
with \(U_\lambda\) unitary onto the physical block and \(D_\lambda>0\). In a block \(T_{\mu\lambda}\) the component from \(N_\lambda\) to \(A_\mu\) vanishes. For the component \(B:A_\lambda\to A_\mu\),
\[
                D_\mu B D_\lambda^{-1}=U_\mu^*M_{\mu\lambda}U_\lambda .
\]
The norms of \(D_\mu^t B D_\lambda^{-t}\), \(0\le t\le1\), are bounded by the larger of \(\|B\|\) and \(\|M\|\), by three-lines applied to the scalar matrix elements. Imaginary powers are unitary and the finite-dimensional functions are bounded on the strip for each pair.

Fix a low-energy threshold \(h\). Choose \(R_0\) so large that \(R_\lambda\le R_0\) includes every block at energy \(\le h\) and all its interacting neighbors. Put \(\theta_\lambda=1\) through \(R_0\), interpolate linearly down to zero on \([R_0,2R_0]\), then keep zero. For \(K>C\) put
\[
   Q_\lambda=D_\lambda^{\theta_\lambda}
       \oplus e^{-K R_\lambda\theta_\lambda} I_{N_\lambda},
   \qquad \widetilde S=SQ^{-1},\qquad \widetilde T=QTQ^{-1}.     \tag{JN8}
\]
On the low blocks and their neighbors \(\widetilde S\) is a coisometry with unit-norm right inverse. For adjacent scales,
\[
 R_\mu|\theta_\mu-\theta_\lambda|=O(1),\qquad
 |R_\mu\theta_\mu-R_\lambda\theta_\lambda|=O(1),
\]
uniformly in the threshold. Indeed a nonzero difference puts both scales below \(2R_0+C_0\), and the slope is bounded by \(1/R_0\). The component between the two \(A\)-spaces is therefore polynomially bounded by the three-lines estimate at \(t=\theta_\lambda\) followed by the bounded factor \(D_\mu^{\theta_\mu-\theta_\lambda}\). The kernel-to-kernel component changes by a bounded factor. The component from \(A_\lambda\) to \(N_\mu\) incurs a factor at most
\[
                 \exp(-K R_\mu\theta_\mu+C R_\lambda\theta_\lambda),
\]
also uniformly bounded. The reverse component is zero. This proves a common polynomial bound on the changed block matrices.

### 5.2. The positive implementation after this change

Apply (PB2) at the same threshold \(h\) with \(\widetilde S,\widetilde T\) and the indicated low right inverse. Only the low blocks and their neighbors use the norm bounds on synthesis or its right inverse, and those bounds are one. The high-to-high term uses only \(\widetilde T\). Thus all mixed or high entries obey the required subexponential energy bounds uniformly in \(h\). Indeed for each \(\epsilon>0\) and finite \(B\),
\[
       \sum_\lambda(1+R_\lambda)^B\dim L_\lambda\,
                    e^{-\epsilon E_\lambda}<\infty
\]
by comparison with arbitrarily high inverse powers of the scales. These bounds absorb the finite-dimensional summations, including low-energy basis changes in a reducing subspace. The least affected low energy tends to infinity, since each bounded energy range contains finitely many blocks with only finitely many neighbors. Block support did not enlarge.

There can be long label displacements **inside** the finitely many blocks affected by (JN8). Before grouping, take the central cube large enough to contain every label through \(2R_0+C_0\), including all low labels. All changed edges then lie inside it. The remaining edges retain the initial displacement bound. Group the grid as in [descent §3](descent.md), shifting high cells by the vector of ones. This gives the same fixed carrier radius and fixed lower bounds on required carrier probabilities. Grouped label multiplicities are uniformly finite for each chosen threshold, with no requirement of an absolute bound over the sequence of thresholds.

The relative error estimates of PB1 now tend to zero by the common summable bounds, since they sum over labels and need no factor for the number in the central cube. Its algebraic identities require the right inverse only on the low physical space, and every finite product from the unit has finite support. No norm bound for remote synthesis enters. Choose one sufficiently large threshold. This proves the lemma and (JN7). \(\square\)

**Fractional powers.** For the naturally induced elliptic operators in §4 take \(0<\alpha<1\) and replace \(L\) by \(L^\alpha\). The reference Casimir comparison gives (JN7). The fractional heat is a positive time mixture of the original heat. To recall why, \(x^\alpha=c_\alpha\int_0^\infty(1-e^{-sx})s^{-1-\alpha}\,ds\) by substitution for a positive normalizing constant. On disjoint dyadic intervals take independent Poisson point processes with intensity \(t c_\alpha s^{-1-\alpha}ds\). The sum of their points is positive and finite almost surely: above one the count is finite, below one the expected sum is finite and the expected count infinite. The Laplace transform of the sum is \(e^{-t x^\alpha}\) by the Poisson generating function and passage to the limit. The mixture kernel is strictly positive because a compact time interval of positive mixture probability gives a common positive lower bound. It is continuous by uniform convergence of the fractional spectral expansion: normalized eigenvectors in a top block have polynomial sup bounds by Peter–Weyl, and dimensions grow polynomially against the decay \(e^{-c_t R^{2\alpha}}\). Equality of the operators transfers the kernel lower bound everywhere by continuity and full support. Thus the same placement conclusions hold at arbitrary fixed positive fractional powers. The independent monomials for sufficiently high bands in §4.1 need no locality of the fractional generator.
