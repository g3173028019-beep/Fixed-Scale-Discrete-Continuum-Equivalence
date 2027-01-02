# Reversible placement with redundant spectral coordinates

Use the all-order comparison with bounded marks, fixed spacing, a complete finite band, and common reversible steps indexed by a compact interval of strictly positive times. Write \(d\) for the smooth dimension. The lower bound \(d+1\) below assumes that the observed gradient algebra has full differential rank somewhere, as in [Theorem C](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_cost.md).

* **Sharp families.** PF2 covers arbitrary quotient stabilizers and connected subgroup chains in products of \(A_1,A_2\) with tori. PF3 gives every normal quotient of \(Sp(2)\) and \(SU(4)\). Section 5 gives the root-color classification for products of \(A_1,A_2,A_3,C_2\).
* **Sufficient tests.** PF handles a sparse Parseval Gram. PF4 permits a dense Gram if the copies admit local adjoint couplings. It applies at arbitrarily early positive times.
* **What fails.** PF5–PF7 exclude any bounded number of bounded-order highest-function evaluations per row, even on the hard multiplicity side. PF8–PF9 show why checking each starting vector's growth and the total covariance misses this obstruction. PF10 replaces the count of evaluations by a local matrix-rank test. The unrestricted \(3+2\) split of \(U(5)\), the group \(Sp(4)\) and general normal homogeneous spaces still lack a universal sharp reversible construction here.

## 1. A sparse Parseval resolution suffices in the sharp dimension

**Theorem PF.** Let a closed connected Riemannian manifold have a real Parseval frame of heat eigenfunctions, finite per energy. Suppose its labels have bounded fibers on an integer grid of dimension \(d\). Suppose the entries
\[
       \langle \psi_i,M_p\psi_j\rangle
\]
have bounded grid displacement for each measured multiplication, including the identity. Then there is a common reversible realization in \(d+1\) dimensions with commuting positive semidefinite stochastic steps, the complete norm cutoff and all mixed words. The conclusion holds on a finite free isometric quotient if the hypothesis applies upstairs to the pulled-back marks. Under the rank assumption downstairs the dimension is sharp.

The same proof works if the frame is on an auxiliary reducing subspace containing the desired heat and marks, provided the low kernel comes from the desired manifold, the sup-norm summability below holds, and the stated grid estimates apply. One can use the uniform graph growth hypothesis (S1) of [Theorem S](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) in place of the grid.

**Proof.** Let \(P\) be the Gram of the Parseval frame. It is an orthogonal projection commuting with diagonal energy. Its rows have at most \(b\) nonzero entries, for a fixed \(b\). Each nonzero label therefore has at most \(b\) nonzero Gram neighbors including itself. The number of labels per energy is at most \(b\) times the multiplicity. Indeed, a basis selected from the frame at that energy has a union of Gram neighbors meeting every label. Discard zero vectors. Each frame function has norm at most one, so the weighted sup-norm sums used in S converge at every positive time by the smooth eigenfunction bound and Weyl counting.

Use the grid graph including all specified displacements, with the bounded number of slots per site. Include its ordinary nearest-neighbor edges, padding with unused slots. Let the core consist of all labels through energy \(D\), chosen as in S. Replace those labels by a genuine orthonormal basis through \(D\), keeping just the downstairs basis on a finite cover. Every high label meeting this new core by multiplication already had an edge into the old core, by the frame expansion. Thus the profile construction and the core-to-neighbor identity of [RO §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/reversible.md) apply. Degrees on edges wholly outside the core remain uniformly bounded.

On the high labels replace the cubature functions for S §6 by
\[
     \widetilde\phi_i(y,\sigma)
           = \psi_i(y)+\sum_j (I-P)_{ij}\sigma_j .
\]
Here \(P\) is restricted to the high part, and \(\sigma_j\) are independent symmetric signs, independent of the continuum variable \(y\). For low labels use the unchanged orthonormal basis. The new functions are centered and orthonormal. This uses \((I-P)^2=I-P\). Their triples with each measured label are the **original** matrix entries, since terms linear in the signs vanish and the term with two signs is multiplied by the mean of a centered measured function. Their sup norms are at most \(\|\psi_i\|_\infty+1+\sqrt b\). Only finitely many signs occur at each cubature site. In particular the new signs can be chosen independently of the additional signs used to correct the profile overlap in S.

Now S §§3–6 apply verbatim to these conditional functions, with the actual low heat kernel unchanged. In the high tail use the preceding sup bounds in (S10), and include only active indices when taking finite cubature. For precision about the final operator identity, let \(U\) be the isometry of the coefficient space supplied by the conditional variables. The matrices of required triples on that space are \(T_p=W M_p W^*\), where \(W\) is analysis into the hybrid low basis and high frame. The proof of (S9) gives \(P_t U=U e^{-tD_{\rm diag}}\) and \(P_t M_{Ue_p} U=U e^{-tD_{\rm diag}}T_p\) on the full coefficient space. On the desired space \(W^*W=I\), \(W1=e_0\), \(W f_p=e_p\), and \(W\) intertwines energy. Composing with \(W\) proves the required identities, also on the lifted downstairs subspace since it reduces the upstairs operations. Extra channels have energies above \(D\). The remaining cutoff and positivity estimates are those of S. This proves PF.

**A useful consequence.** Suppose instead the starting degree-bounded overlap graph is that of a family of positive, bounded-rank spectral operators \(B_i\) that sum to the identity. Use columns of \(B_i^{1/2}\) on orthonormal bases of their ranges. Their ordinary and marked Gram entries vanish whenever \(B_i M_p B_j=0\), including the blank. Thus any common bounded-fiber grid for those incidences already suffices. No positive lower bound on the eigenvalues of the \(B_i\) is required.

## 2. Every subgroup chain for products of the first two unitary types

**Theorem PF2.** Let \(G\) be compact connected with arbitrary central torus and with every simple ideal of type \(A_1\) or \(A_2\). Allow any closed \(H\), including arbitrary diagonal identifications between factors, and any chain of compact connected intermediate subgroups ending at \(H^0\). On \(X=G/H\) the reversible upper bound is \(d+1\), \(d=\dim X\), for the normal homogeneous metric. More generally it holds whenever the lifted Laplacian is scalar on the whole list spaces of the chain as in [JC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/normal.md). The upper bound has the conclusions of PF and is sharp under the rank assumption. There is no bound on the number of simple factors or the dimension of the multiplicity spaces.

**Proof.** Use the orthogonal order method [RO](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/reversible.md) and its exact label count [CH1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chains.md). It is enough to refine each connected inclusion to steps with ratio rank at most one. The condition concerns ratios of highest representative functions in the same branching degree, and is preserved on restricting the list of occurring degrees. Lifting the whole group to a finite central cover and the stabilizer to its connected preimage component is harmless. The quotient changes by a finite Riemannian covering, and descending can use PF. Equivalently one can perform the argument at the level of Lie algebras and discard the nonintegrable labels. The toral directions used below are rational since the subgroups are compact and closed.

Here are the only semisimple transitions needed, besides discarding factors through further ordinary unitary chains.

1. Restrict \(SU(3)\) to a simple three-dimensional subgroup. On the defining representation the subgroup acts by \(2+1\) or by the irreducible \(3\). In the first case one can retain the commuting circle and use the ordinary \(2+1\) unitary step. In the second case the rank is at most one. In fact the left Borel has codimension three and the right child Borel has dimension two. Its orbit on a generic left flag has dimension two. For the irreducible action, identify the three-space with binary quadratics. A generic projective quadratic has two distinct roots away from the distinguished point of the Borel, and the affine transformations preserving this unordered pair form a finite set. This gives orbit dimension two already on the projective plane. In the reducible case a generic vector on the affine chart with last coordinate one has trivial stabilizer under the upper triangular \(SL(2)\) Borel. In either case the differentials of the ratios vanish along both Borel actions and have rank at most \(3-2=1\).
2. Restrict \(K\times K\) to a diagonal \(K\) for \(K=SU(2),SU(3)\), allowing either embedding to be twisted by an automorphism. The common right Borel acts on two full flags. At the first opposite flag its stabilizer is a maximal torus. A generic line in the second flag has only finite stabilizer in that torus, since all its coordinates are nonzero in a weight basis. The same argument applies after an automorphism by transporting the flags. The rank bound is
\[
                 2b_K-(b_K+\operatorname{rk}K)
                        = b_K-\operatorname{rk}K\le1 ,
\]
where \(b_K\) counts positive roots. All orbit arguments are over the complexified groups. The nonvanishing minors also occur on the compact real form, by uniqueness of analytic continuation.

For completeness, let \(L\) be any connected child subgroup of a product of the stated simple factors and tori. Each simple ideal of its algebra maps either to zero or injectively in each parent factor. In \(\mathfrak{su}(3)\) the only possibilities are the full algebra and a copy of \(\mathfrak{su}(2)\). Indeed the rank is at most two, and among the simple rank-two root systems only \(A_2\) has dimension at most eight. The three-dimensional representations of \(\mathfrak{su}(2)\) give the two cases above. Their centralizers are at most a circle, so distinct simple ideals cannot act in the same parent factor. The same conclusion in \(\mathfrak{su}(2)\) follows immediately from simplicity and dimension.

First restrict each affected parent factor to its projected simple subgroup, retaining the commuting scalar circle on a \(2+1\) decomposition. In factors with no simple projection, put the projected central torus inside a maximal torus and use the ordinary chains to that torus. These choices retain the entire child since its center commutes with its simple part. Next merge all occurrences of each child ideal by successive binary diagonal restrictions. Finally restrict the remaining central torus to the actual central subgroup. Pure torus restrictions have one-dimensional local spaces. Spectator factors can be left unchanged throughout and contribute only lines at these transitions. Every intermediate algebra integrates to a compact closed subgroup containing \(L\). This proves the refinement. The same argument also shows that every later connected parent has only the two specified types.

The opposite free side can be taken down the ordinary unitary chains. The inserted labels refine the old list spaces and so do not disturb a scalar heat operator. RO now gives a real orthonormal label grid in \(d\) coordinates, using the actual restricted degrees throughout. Apply PF and descend to \(H\), since \(H/H^0\) acts freely. This proves PF2.

For example, \(SU(3)^m/\Delta SU(3)\), \(m\ge2\), has sharp reversible minimum \(8(m-1)+1\) under the rank assumption, with the same result for every binary hierarchy of intermediate diagonal mergers on which the metric has the stated chain form. The occurrence of unbounded local multiplicities in the proof can be checked without a tensor-product formula. For the unrestricted \(SU(3)\times SU(3)\) diagonal transition there are at most six independent labels and the unresolved child contributes three positive roots. The parent factors have six positive roots and four independent highest-weight coordinates. Thus a uniformly bounded multiplicity would cost at most nine powers of the radius in place of the required ten. This compares the count of vectors in the two descriptions of the sum of all tensor products through the given parent radius. Consequently this transition actually has ratio rank one.

### A two-sided extension

In the double-quotient notation of [JN §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-normal.md), take a connected subgroup of \(G\times G\) acting freely by left and right multiplication. For the quotient with its **ordinary** Riemannian heat, assume the operator on invariant functions is the restriction of the parent Casimir, for example when the fibers are minimal. Then PF2 also gives the sharp bound \(\dim G-\dim H+1\) under the rank hypothesis. Indeed the allowed top types are constrained to the dual pairs \((\lambda^*,\lambda)\), with multiplicity one. The highest functions at each branching step are still those of RO. The counting proof of (RO1) works with the dual-pair restriction since the set of such pairs is additive. Use Weyl counting on the smooth quotient in place of the unconstrained product group. The top tensor projection in multiplication couples the two small legs by the fixed Peter–Weyl contraction. Inserting the intermediate irreducible projections gives the same local tensor maps as in RO, so both order bounds hold. This also works for any refinement of such a two-sided chain on which the actual quotient Laplacian acts by the required scalars. A general Riemannian submersion with fibers of varying volume cannot be treated as minimal in this argument.

## 3. All normal quotient stabilizers in two further simple groups

**Theorem PF3.** If the derived Lie algebra of \(G\) is a single \(\mathfrak{sp}(2)\) or \(\mathfrak{su}(4)\), with any central torus, the sharp reversible conclusion holds for every closed \(H\) with the normal metric. In particular the irreducible cubic inclusion \(SU(2)\subset Sp(2)\subset SU(4)\) is allowed, giving dimensions eight and thirteen for the respective seven- and twelve-dimensional quotients of the simple groups.

It suffices again to treat connected stabilizers, passing to finite covers if necessary. In the following discussion of the semisimple part of \(G\), any residual torus of \(G\) can be carried along and restricted at the end. A central tie to the stabilizer is retained by including the appropriate commuting directions at each step.

**The symplectic case.** In the four-dimensional complex defining representation an irreducible proper connected subgroup has semisimple algebra and is the irreducible \(SU(2)\) on binary cubics. Indeed an irreducible center acts by scalars, and the symplectic condition leaves only finite scalars. A product with two nontrivial factors would act by \(2\otimes2\), preserving a symmetric form but no alternating form. In rank at most two, dimension at most ten, the remaining simple possibility apart from \(A_1,C_2\) is \(A_2\), which has no irreducible four-dimensional representation by the Weyl dimension formula.

For this cubic subgroup \(K\), use **one terminal fixed-vector step**. Its orbit on the full complex symplectic flag variety has dimension three at a generic flag. In fact all lines are isotropic and the action on the first line already has finite stabilizer, since a generic binary cubic has three distinct roots. The full flag has dimension four. Ratios for the terminal fixed-vector spaces are invariant under this right \(K_{\mathbb C}\) and the left Borel, so their differential rank is at most one. Here using only the child's Borel would leave two dimensions.

If the restriction is reducible, the subgroup is contained in a conjugate of \(Sp(1)\times Sp(1)\) or \(U(2)\). To see this use the invariant quaternionic structure \(J\). A preserved complex line together with its \(J\)-image gives a preserved quaternionic line. For an irreducible complex two-plane, its intersection with its \(J\)-image is either full or zero. In the latter case if the symplectic form on that plane is nonzero it supplies a quaternionic structure on the irreducible two-dimensional type. The full representation is then two copies of this type, and a preserved quaternionic line exists. Indeed the invariant conjugate-linear isometry on the multiplicity space has square \(+1\), and therefore has a unit fixed vector. If the symplectic restriction vanishes the plane is Lagrangian, with compact stabilizer \(U(2)\).

The first product is the ordinary \(\operatorname{Spin}(5)\) to \(\operatorname{Spin}(4)\) step. For \(U(2)\), the complexified Levi is \(GL(2)\) on \(W\oplus W^*\). A generic Lagrangian plane is the graph of a nondegenerate symmetric form on \(W\). Its stabilizer in \(GL(2)\) is an orthogonal group of dimension one. A generic line in this graph reduces that stabilizer to a finite group. Consequently even the three-dimensional child Borel has full orbit dimension three on a generic symplectic flag, giving ratio rank at most one. All remaining restrictions are covered by PF2. The free side uses ordinary orthogonal branching.

**The unitary case.** A reducible child preserves a split of type \(3+1\) or \(2+2\). Retain the full connected block group of determinant one. The first restriction is multiplicity free and the second has rank one by [SF](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-sumrank.md). Passing from unitary to special unitary parent causes no change here, since the omitted common scalar acts by a fixed character on each parent and the flags are the same. Further steps follow from PF2.

For an irreducible proper connected child the center in \(SU(4)\) is finite. A product acts by \(2\otimes2\), giving the connected orthogonal subgroup \(SO(4)\). This terminal fixed-vector restriction is multiplicity free. For example every special unitary matrix has the form \(o_1 a o_2\) with the \(o_i\) real special orthogonal and \(a\) diagonal special unitary, by simultaneous real orthogonal diagonalization of the real and imaginary parts of \(g^\top g\) and sign corrections. Thus transpose preserves double cosets and reverses convolution, as in [ST3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chains.md). The simple proper alternatives are the cubic \(SU(2)\) and \(Sp(2)\), both inside the defining symplectic subgroup. This follows from the root systems of rank at most three and dimension below fifteen: \(A_2\) has no irreducible four-dimensional representation, \(G_2\) has none by the Weyl formula, and the defining \(C_2\) representation is its sole such type. Now use the multiplicity-free step \(\operatorname{Spin}(6)\to\operatorname{Spin}(5)\) followed by the symplectic argument. On each irreducible branch the connected projected center is trivial, so toral ties cause no additional restriction. Use the ordinary unitary chain on the free side. This proves PF3 by RO and PF.

## 4. Coupled Parseval copies with dense Gram

The following alternative has **no sparsity assumption on the Gram projection**. It is useful when a representation is realized inside a larger local system and the orthogonal projection to the representation loses locality. It also allows an ordinary compact interval arbitrarily close to zero.

Let \(X\) be a compact connected homogeneous Riemannian manifold, \(f=(f_1,\ldots,f_m)\) a real centered orthonormal basis of a nonconstant complete band, \(M_p=M_{f_p}\), and \(L\) the positive Laplacian. Suppose there are an analysis isometry \(W:L^2(X)\to\ell^2(I)\) and diagonal nonnegative energy \(D\) with \(DW=WL\). Use a bounded-fiber grid for \(I\) in \(q\ge1\) integer coordinates. Require the addresses of the labels through energy \(R\) to have radius at most \(C(1+R)^C\). Suppose also that there are real symmetric finite-displacement matrices \(B_p\) on this grid with
\[
                           B_pW=WM_p.                         \tag{PF1}
\]
The identities are needed only on algebraic finite-energy sums. The entries at a column of energy \(E\) may grow polynomially in \(1+E\), with nonzero entries meeting rows of energy \(E'\) such that \(1+E'\asymp1+E\). Commutation on the auxiliary space is unnecessary.

**Theorem PF4.** These data imply a common reversible positive semidefinite realization of the full mixed record with the complete norm cutoff in \(q+1\) dimensions. In particular \(q=d\) is sharp at full measured rank. The constructed steps need not commute off the visible system.

One way to meet (PF1) is by two Parseval analyses \(W_1,W_2\), using the respective label systems in the same grid, and rectangular matrices \(C_p\) satisfying
\[
               C_p W_1=W_2 M_p,\qquad C_p^* W_2=W_1 M_p .
\]
Take \(W=(W_1,W_2)^{\mathsf T}/\sqrt2\), with \(B_p\) the symmetric off-diagonal matrix of \(C_p,C_p^*\). More generally any finite regular graph of such copies works by averaging the incoming arrows. A pair of unrelated one-sided lifts would not give the adjoint identity.

### 4.1. Finite polynomial marks

Write \(Y=f(X)\) and give it the pushed-forward probability measure. The transitive isometry group acts orthogonally on the band. Hence \(Y\) is a compact homogeneous orbit on the sphere \(|z|^2=m\). For any \(\delta>0\) there are finitely many real polynomials \(b_a\) and tuples \(d_a\in (1+\delta)\operatorname{conv}Y\) such that, on \(Y\),
\[
                \sum_a b_a(z)^2=1,\qquad
                \sum_a d_a b_a(z)^2=z .                         \tag{PF2}
\]
Indeed, normalize \(k_N(z,y)=c_N(1+z\cdot y/m)^{2N}\) to have integral one in \(y\). The normalizer is independent of \(z\). Its operators tend uniformly to the identity on each continuous function: the integral off a fixed neighborhood decays exponentially relative to the integral over a smaller neighborhood, uniformly by homogeneity. They commute with the acting compact group, and the sum of the finitely many full isotypic spaces containing the coordinate functions is finite dimensional by Peter–Weyl on the orbit. On this sum the inverses therefore exist for large \(N\) and converge to the identity. Apply the inverse to the coordinate tuple, obtaining \(d(y)\) uniformly close to \(y\). Since zero is interior to \(\operatorname{conv}Y\) by centering, orthonormality and full support, this lies in \((1+\delta)\operatorname{conv}Y\). Now use finite positive cubature in \(y\) for the coefficients in \(z\) of \(k_N\) and \(d(y)k_N\). Incorporating the square roots of the weights and \(c_N\) into the polynomials gives (PF2).

Replace \(b_a\) by the corresponding matrix \(R_a=b_a(B)\), using a fixed order of factors. The special polynomials above need only powers of one linear combination of the \(B_p\). The matrices \(R_a\) and their transposes have bounded displacement and polynomial growth in the column energy by the hypotheses. In view of (PF1), if \(R\) is the column stack, then
\[
           R^*R W=W,\qquad R^* \operatorname{diag}(d_{pa}) R W=W M_p .
                                                                  \tag{PF3}
\]
The inverse of \(R^*R\) on unseen vectors never enters.

### 4.2. Attenuating the finite head

Use the conditional probability input of [O1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/orders_replication.md) at half-times \(s\ge s_0>0\) in the chosen compact interval. Its fixed parameters \(\delta,\vartheta,b\) are available from the positive smooth kernel and summable heat estimates. Split at energy \(R_0\) into low and high, write \(H\) for the high space and \(A_p=\Pi_H M_p|_H\). Denote by \(W_H\) the high analysis into the high labels \(I_H\). On these labels write \(D_H\) for the energy. Restrict the **columns** of \(R\) to the high labels, calling this new map \(R_H\). Its output may include low labels. Formula (PF3) then holds with \(W_H,A_p\).

For high energies define an integer level
\[
                  j(E)=\left\lfloor \log_2\frac{1+E}{1+R_0}\right\rfloor .
\]
Every \(A_p\) has level bandwidth at most a constant \(l\), by (PF1) and energy comparability. All cross products from a low eigenfunction land, after high projection, in the first \(l+1\) levels, enlarging \(l\) if necessary. Let \(H_0\) be their enclosing initial levels, \(E_0:H_0\hookrightarrow H\) inclusion. Define \(u_j=\cos\theta_j,\ v_j=\sin\theta_j\), with \(\theta_j=\vartheta\) on these initial levels, increasing linearly to \(\pi/2\) over \(N\) more levels and then constant. Write \(U,V\) for the corresponding diagonal operators on \(H\), and \(V'\) for the \(v_j\) weights on \(I_H\). Let \(V_*\) contain all levels before the final plateau. For fixed \(N\) the dimensions of this space and of any enlargement by a fixed number of levels are polynomial in \(R_0\).

The required extra marked correction on \(H\) is
\[
          \Delta_p=V^{-1}(A_p-U A_p U)V^{-1}-A_p .
\]
It is supported on a finite enlargement of \(V_*\) and has norm \(O_\vartheta(N^{-2})\). Indeed its block multiplier equals
\[
      \frac{1-\cos(\theta_j-\theta_k)}
           {\sin\theta_j\sin\theta_k}
\]
on the \(2l+1\) possible diagonals, each of operator norm bounded by \(\|A_p\|\) before multiplication. Extend the correction to the labels by \(W_H\Delta_p W_H^*\), which is supported in a polynomial radius about the origin. Its entries may be dense there.

Choose a fixed \(0<\epsilon<1\) so small that \((1+\delta)/(1-\epsilon)\le1+2\delta\). Use the primary ordinary slots of the matrix \(\sqrt{1-\epsilon}\,R_H\), with marks \(d_a/(1-\epsilon)\). Reserve extra ordinary slots with total Gram \(\epsilon I\) and marked Grams \(W_H\Delta_p W_H^*\). To do this, take \(c>0\) with \(0,\pm c e_p\in\operatorname{conv}Y\). On the finite enlarged label space just used, take separately for each \(p\) an orthonormal eigenbasis of its correction scaled by \(\sqrt{\epsilon/m}\), with only the \(p\)-th mark nonzero, equal to \(m/\epsilon\) times the eigenvalue. Choose \(N\) sufficiently large so these lie in the prescribed interval \([-c,c]\). Elsewhere use \(\sqrt\epsilon I\) with zero marks. Call the full stack of primary and extra ordinary rows \(Z\), and the diagonal marks on these rows \(D^{\rm ord}_p\). We have
\[
      Z^*Z W_H=W_H,\qquad
      Z^*D^{\rm ord}_p Z W_H=W_H(A_p+\Delta_p).
                                                                  \tag{PF4}
\]

### 4.3. A sparse symmetric high step

On the head \(V_*\oplus H_0\) and the ordinary slots together, define the following map from high labels:
\[
              K=\begin{pmatrix} \Pi_{V_*}U W_H^*\\ 0\\ Z V'\end{pmatrix},
              \qquad Q=K W_H .
\]
Use \(J\) supported on the head with entries \((E_*/\cos\vartheta,bI)\), where \(E_*:H_0\hookrightarrow V_*\) is inclusion. Let \(D_p^{\rm slot}\) have the compression of \(A_p\) to \(V_*\) on the first head summand, zero on the second and \(D_p^{\rm ord}\) elsewhere. Equations (PF4) and the definition of \(\Delta_p\) give
\[
      K^*K W_H=W_H,\qquad
      K^*D_p^{\rm slot} K W_H=W_H A_p,\qquad K^*J=W_HE_0 .
\]
Consequently
\[
                         S_s=K e^{-sD_H} K^*
\]
satisfies every identity of (O1.1) on the entire high space. All these identities hold first on finite-energy sums. The isometry \(Q\) extends by continuity, and \(S_s\) has norm at most \(C e^{-cR_0}\) uniformly for \(s\ge s_0\). For the norm estimate apply the row and column sum bounds to \(K e^{-sD_H/2}\), using polynomial column counts and entry bounds on the finite head region, and bounded degrees and polynomial entry growth elsewhere.

Outside the finite enlarged region, the ordinary slots use the original grid with finitely many copies, and a common-column product in \(S_s\) has bounded displacement. Put the head and all exceptional finite slots at zero, grouping the entire grid into cubes of polynomial side large enough to absorb the radius of the finite region and its fixed neighborhood. The resulting displacements are bounded independently of \(R_0\) and occupancy grows at most polynomially, as allowed by O1. The head of \(Q\) is exactly \((U,0)^{\mathsf T}\) on the stated subspace. Thus the one-extra-coordinate construction in O1 §3 gives the asserted \(q+1\) dimensions. For a compact time interval all half-step bounds are uniform and the conditional laws, positions and support can be chosen once, exactly as in [HB §7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/hom_blocks.md). Squaring the half-steps gives the positive semidefinite conclusion.

This argument separates the Gram matrix of the physical frame from the locality of its symmetric multiplication extensions. The directed synthesis of [NH](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/normal.md) by itself supplies neither a Parseval normalization preserving those extensions nor the adjoint equations for two coupled copies.

## 5. Root colors and a single-tick consequence

For a product with simple ideals in \(A_1,A_2,A_3,C_2\), allow any root-plane colors and arbitrary positive Cartan form in the setting of [EX](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-roots.md), including a quotient by a subtorus and a further free finite isometric quotient. At full measured differential rank the reversible minimum for the interval comparison is exactly \(d+1\) on the EX hierarchy locus and infinite off it.

Indeed each full-rank regular hierarchy refines to steps of ratio rank at most one. For \(A_3\) these are the two unitary splits above and their refinements, since a closed root subset in type \(A\) is given by blocks. In \(C_2\) the roots are the two long lines \(2e_i\) and two short lines \(e_1\pm e_2\). A subsystem containing a long and a short line generates both short lines by reflection, hence both long lines by closure. Therefore the proper subsystems lie in the pair of long lines, or in a single short line. After adding the full Cartan these choices lie respectively in \(Sp(1)\times Sp(1)\) and \(U(2)\), handled in PF3. Continue by PF2, retaining the final torus weights. Independent factors can be resolved one at a time. Restriction to the subtorus-invariant labels gives the reduced dimension by (RO1), including the allowance for different simple factors tied by central characters. The obstructions of EX apply to the reversible comparison by the full norm cutoff. This proves the classification.

In PF2 and PF3 with a normal metric, and on the finite colored locus just described, the upper dimension is already sharp for **one prescribed positive time with all word lengths**, by [CC6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md). Indeed the energy on the chain is a quadratic plus linear form in its labels. The same statement applies in PF2 to other metrics with that joint quadratic property. The interval impossibility off the colored locus makes no single-time assertion.

## 6. Why bounded collections of coherent jets cannot supply the missing frame

Here is a restriction on **every** reversible comparison at full measured gradient rank on a compact homogeneous space. Even arbitrarily redundant copies fail if all the rows are made out of a bounded number of bounded-order coherent jets. The obstruction is local and quantitative. It does not assume an upper bound on the number of copies per energy.

### 6.1. The infinitesimal action has bounded propagation

Let a connected compact group \(G\) act transitively by isometries. Use the reached space of a complete band, and suppose its measured gradient algebra \(\mathcal A\) has full rank somewhere. Every infinitesimal generator of this action on functions is a linear combination of words of **uniformly bounded length** in \(L\) and the original measured multiplications \(M_p\). Here and below the word identities for differential operators are on smooth vectors.

Indeed, the span of all \(G\)-translates of any finite tuple from \(\mathcal A\) is finite dimensional and still in \(\mathcal A\). This follows inductively from invariance of the original finite band and equivariance and bilinearity of multiplication and \(\Gamma\). Choose a tuple whose gradients span somewhere, and replace it by a real orthonormal basis \(g_i\) of that invariant span. It now has full differential rank everywhere. Set
\[
                  C=\sum_i \nabla g_i\otimes dg_i .
\]
This is an equivariant positive definite tangent endomorphism, so its eigenvalues are constant and \(C^{-1}=P(C)\) for a fixed polynomial. For a Killing generator \(X\) put \(a_i=dg_i(C^{-1}X)\). Then \(X=\sum_i a_i\nabla g_i\), and the \(a_i\) lie in \(\mathcal A\) since \(Xg_i\) lies in the invariant span and the intervening entries are \(\Gamma(g_i,g_j)\). The divergence of \(X\) is zero. With the nonnegative Laplacian convention one obtains
\[
        X=\frac14\sum_i \big( M_{a_i}[M_{g_i},L]
                         +[M_{g_i},L]M_{a_i}\big).                \tag{PF5}
\]
Each summand is the vector field \(a_i\nabla g_i\) plus half its divergence. Formula (C1) of [Theorem C](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_cost.md) implements all the intervening multipliers. This also avoids assuming that \(\mathcal A\) is invariant under \(L\).

For an actual reversible comparison on an infinite set of positive times with a common finite jump cap, or on a list whose rational rank exceeds the ambient dimension, take the counting-coordinate rows \(h_x\) of its reached isometry. By [F](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_frame.md) and [C §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_cost.md) they have uniformly finite energy support and both \(Lh_x,M_p h_x\) belong to the span of the rows in a fixed ball about \(x\). Thus for a fixed radius \(a\)
\[
                       Xh_x\in\operatorname{span}\{h_y:y\in B_a(x)\}
                              \qquad(X\in\mathfrak g).            \tag{PF6}
\]
Take one Lie algebra basis for a uniform radius. In the PF4 test, (PF6) holds directly for the eigenframe rows by (PF1) and diagonal energy. It also holds for the rows of any eigenframe admitting a bounded-displacement one-sided synthesis lifting the multiplications, without symmetry of that lift. The latter assertion uses \(S T_p=M_p S\) on the individual synthesized rows. In each case \(b=\sup_x|B_a(x)|<\infty\).

### 6.2. A rank bound in each irreducible

Complexify and take an isotypic summand \(V_\mu\otimes U\) in the reached space, with multiplicity space \(U\). The reached space is \(G\)-stable by equivariance of the band and heat. The projection onto the summand intertwines the Lie action, so (PF6) holds for the projected rows \(q_x\) as well. Take one nonzero Dynkin coefficient \(m\) of \(\mu\), with corresponding fundamental weight \(\omega\). On the simply connected semisimple cover, use the Cartan-product inclusion
\[
           V_\mu\otimes U\ \subset\
           \operatorname{Sym}^m V_\omega\otimes E,\qquad
                   E=V_{\mu-m\omega}\otimes U.                   \tag{PF7}
\]
The toral character can be left on the spectator factor. This inclusion just sends the highest vector to the product of the highest vectors and takes the generated irreducible subspace.

For \(0\le k\le m\) define \(s_k(q)\) to be the least number of projective centers needed to express \(q\) as a sum of elements of
\[
           J_k(v)=v^{m-k}\operatorname{Sym}^k V_\omega\otimes E,
                            \quad 0\ne v\in V_\omega .
\]
The zero vector needs no centers. We allow **all** projective centers and arbitrary spectator coefficients. Thus the result applies in particular to jets of order at most \(k\) of the usual highest-vector coherent orbit. For \(k=0\) this is the simultaneous rank by pure powers in the first leg.

**Theorem PF5.** If \(q_x\ne0\) and \(0\le k<m\), then
\[
         \max_{y\in B_{(k+1)a}(x)}s_k(q_y)
                      >\frac{m+1}{(b+1)(k+2)} .                 \tag{PF8}
\]
In particular in every fixed-radius neighborhood \(B_a(x)\) of a nonzero projected row some row has pure-power rank at least a fixed multiple of the Dynkin coefficient. This holds even if only one of the fundamental-weight directions in (PF7) is tested.

**Proof.** For any \(t\) distinct projective centers the spaces \(J_{k+1}(v_i)\) are linearly independent as subspaces whenever \(m\ge t(k+2)-1\). In dual form one can prescribe jets of order \(k+1\) at all these points independently by homogeneous degree-\(m\) polynomials. To prescribe the jet at one point use, for each other point, a linear form vanishing there but nonzero at the chosen point, raised to the power \(k+2\). Their product is locally invertible at the chosen point. Multiply by a representative of the desired jet divided by that product and homogenize in an affine chart. The extra degree needed is at most \(k+1\). Tensoring with \(E\) preserves the direct sum assertion.

Suppose the ranks on the displayed ball were at most an integer \(s\) with \((b+1)s(k+2)\le m+1\). Use one such decomposition of each row, combining identical centers and deleting zero summands. At any nonzero row consider a center \(v\) with a component of maximal actual order \(j\le k\), meaning that it belongs to \(J_j(v)\) but not \(J_{j-1}(v)\). Choose a Lie generator with \(Xv\notin\mathbb C v\). Such a generator exists since \(V_\omega\) is nontrivial irreducible of dimension greater than one. Differentiating the factor \(v^{m-j}\) produces the symbol at order \(j+1\) equal to
\[
             (m-j)\, (Xv\bmod\mathbb C v)\,P_j ,
\]
where the nonzero symbol \(P_j\) is in \(\operatorname{Sym}^j(V_\omega/\mathbb C v)\otimes E\). It stays nonzero by injectivity of multiplication by a nonzero linear factor. Differentiating the other factors cannot contribute at this higher order.

In (PF6) the total number of centers on both sides is at most \((b+1)s\). By the direct sum just proved, some row on the right has a component at the same center of order at least \(j+1\). Apply the argument to that row, using its own largest order. Starting at \(x\), at most \(k+1\) such moves are possible within the ball before the order must exceed \(k\). This is a contradiction, proving (PF8).

For any fixed \(k\) there must consequently be at least
\[
           \frac{\dim(V_\mu\otimes U)}{\sup_z|B_{(k+1)a}(z)|}
\]
rows above the rank threshold, with the usual interpretation when the numerator is infinite. Indeed the nonzero projected rows span the summand and all lie within that distance of the rows above threshold. On a homogeneous space with nontrivial effective semisimple action, the obstruction occurs at arbitrarily large \(m\). Some function in the measured algebra has nontrivial semisimple type because its invariant immersion detects the orbits. Take a nonzero highest such function and its successive powers, which are nonzero and highest of the successive multiple weights. These functions lie in the reached space by the double-commutator formula.

This explains a limitation of replacing a large branching block by many independent point evaluations, even if Haar averaging gives the correct ordinary covariance. Exact local multiplication and heat propagation force increasing jet order or increasing superposition rank in nearby rows. An orthogonal weight basis, in contrast, can already have such growing pure-power rank. The argument makes no claim that this rank is an additional placement coordinate.

### 6.3. One time already suffices on normal spaces and subgroup chains

For every normal homogeneous space (PF8) holds for a reversible comparison of all words at **one positive tick**, without concentration, cutoff or bounded energy support of its rows. For [JC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/normal.md) it holds separately on each list block \(V_\mu\otimes U_\sigma\). In the count following (PF8) use the dimension spanned by the projected reached space in that block. A joint projection need not preserve the reached space.

To prove this version, use (PF5) on an input in just the specified list block. Every fixed-length differential word visits only a bounded number of list blocks, uniformly over the initial list. Indeed each observed function is a finite representative sum and the changes of all highest weights are bounded by tensoring with fixed small representations and their duals, as in JC §6.3. The Laplacian is scalar on each list. On these finitely many numerical energies, both the identity and \(L\) are polynomials without constant terms in \(e^{-tL}\) of degree at most the number of energies, by interpolation at distinct positive numbers. Hence \(X\) on this input is a signed sum of positive-step words of uniformly bounded elapsed length. Insert interpolated identities between multiplications and at the ends. Coefficients can depend on the list and their sizes are irrelevant.

Apply the reached-space projection to this equality. It commutes with the heat, marks and \(X\), since the reached space is invariant under the compact group. Therefore, pairing against a reached evaluation row and using the reversible isometry gives
\[
        -\langle h_x,Xv\rangle
              =\sum_{y\in B_a(x)}c_{xy,\sigma}\langle h_y,v\rangle
\]
for every \(v\) in the specified block, with one radius independent of the block. This is (PF6) for its projected rows. The action of \(X\) on those finite-dimensional rows is legitimate even if \(h_x\) itself is outside the domain of \(X\). The proof of PF5 now goes through unchanged.

## 7. The same obstruction inside an arbitrary fixed-vector multiplicity

The hard factor in \(G/H\) can be \(V_\lambda^H\) even if an orthogonal chain is available on the unrestricted side. A stronger argument reaches this factor without needing transitivity of a group of symmetries on the multiplicity. In this section use a **separating complete band** on a normal homogeneous space. A single positive reversible tick suffices. The result also applies to a metric scalar on the lists of JC under the extra qualification in §7.4 below.

### 7.1. A fixed finite set of local operations acts irreducibly

Write \(U(\mathfrak g_{\mathbb C})^H\) for the operators in the complex enveloping algebra invariant under \(\operatorname{Ad}H\). A fixed finite generating set \(D_1,\ldots,D_r\) acts as generators of the full matrix algebra on **each** nonzero \(V_\lambda^H\). Here are proofs of the two points.

* The polynomial invariant algebra on \(\mathfrak g_{\mathbb C}^*\) is finitely generated. In the degree-graded polynomial algebra choose finitely many homogeneous positive-degree invariants generating the ideal of all such invariants, by Noetherianity. Express any homogeneous invariant of positive degree in that ideal and average its coefficients over \(H\). Induction on degree proves generation. Symmetrize the generators into the enveloping algebra and induct on the Poincaré–Birkhoff–Witt filtration, since the leading symbol of an invariant operator is an invariant polynomial.
* In an irreducible finite-dimensional \(V_\lambda\), the image of the complex enveloping algebra is the full matrix algebra by irreducibility and the finite-dimensional double commutant theorem, using closure under adjoints. Extend a prescribed endomorphism of \(V_\lambda^H\) by zero on its orthogonal complement. Averaging any enveloping preimage over \(H\) gives an invariant preimage, since each filtration space is finite dimensional and the extension is \(H\)-invariant.

Include adjoints among the generators if needed, and bound their orders by \(l\). The action on \(V_\lambda^H\) is realized by right differentiation of representative functions,
\[
                 h_{\ell,w}(g)=\ell\,\pi_\lambda(g)w,\qquad
                 D h_{\ell,w}=h_{\ell,d\pi_\lambda(D)w} .
\]
This differentiation descends to \(G/H\) by \(H\)-invariance. Moreover each \(D_i\) is a fixed word combination in \(L\) and the marks. Indeed the right differentiation path \(g\exp(t_1 Z_1)\cdots\exp(t_j Z_j)\) can be written with \(\exp(t_i\operatorname{Ad}_g Z_i)\) on the left of \(g\), holding \(g\) fixed in the coefficients. Upon differentiation this gives words in the left action generators of (PF5), in the appropriate reversed order and sign convention, with coefficients from \(\operatorname{Ad}_gD_i\). They are representative functions descending to \(G/H\).

Every such coefficient is a polynomial in the measured functions. The polynomial algebra is \(G\)-invariant and dense by separation and Stone–Weierstrass. Its projection onto an isotypic space stays in the algebra since each polynomial lies in a finite-dimensional invariant span. Every isotypic space in \(L^2(G/H)\) is finite dimensional, so the projected algebra exhausts it. The band has full differential rank since its equivariant orbit map is injective and has constant rank. This proves the word claim using (PF5).

In a reversible comparison take the complex linear functionals obtained by restricting its rows to one fixed left covector \(\ell\ne0\) and arbitrary \(w\in V_\lambda^H\). Denote these restrictions by \(q_x\in(V_\lambda^H)^*\). They span that dual since the reached space contains the polynomial algebra. On the normal space the one-tick interpolation of §6.3 gives a radius \(a\), independent of \(\lambda\), such that
\[
                  q_x\circ d\pi_\lambda(D_i)
                    \in\operatorname{span}\{q_y:y\in B_a(x)\}
                            \quad(1\le i\le r).                  \tag{PF9}
\]
The original mark and heat calculations may pass temporarily through other left covectors. The final differential operators preserve the chosen copy. The same conclusion applies directly to the coefficient-frame hypotheses of §6.1.

### 7.2. Passing to a ray of multiplicities

Fix an occurring highest type \(\lambda\) with \(\dim V_\lambda^H\ge2\). For each \(n\) choose the coherent highest covector in the dual of \(V_{n\lambda}\), using compatible tensor powers. Realize \(V_{n\lambda}^H\) by its highest functions on \(G\) as in [NH §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/normal.md). Their graded sum is an integral domain, since products are representative functions of the sum degree and nonzero analytic functions have nonzero product. It is finitely generated. Before taking fixed vectors the algebra of this ray is generated by the degree-one space, by the Cartan product and irreducibility. Take invariants under the right \(H\)-action and use the Noetherian ideal and averaging argument of §7.1 in this finitely generated graded algebra.

After replacing \(\lambda\) by a fixed multiple \(\lambda_0\), the resulting ray algebra is generated in degree one. To check this, for homogeneous generators of positive degrees \(d_1,\ldots,d_u\) let \(p\) be a common multiple. In a monomial group powers of each generator into packets of degree \(p\). The unused remainder has degree less than \(up\). If the original degree is a positive multiple of \(up\), combine the remainder with enough packets to make degree \(up\), then divide the rest into packets of that same degree. Thus \(\lambda_0=up\lambda\) works. Denote the resulting highest function spaces by \(F_n\), and put \(B=F_1\), of dimension at least two by the domain property.

The dual multiplication map embeds \(F_n^*\) into \(\operatorname{Sym}^n B^*\). At a point \(g\) of the group where the evaluation \(v_g\) on \(B\) is nonzero, let its projective class be the center \(z=[v_g]\). Evaluation on \(F_n\) is \(v_g^n\) in this embedding. An order-\(k\) differential evaluation maps to
\[
                   v_g^{\,n-k}\operatorname{Sym}^k B^* .
\]
For each center \(z\) let \(J_k(z)\) be the span of such evaluations at **all** points with that center and all orders through \(k\). Points where \(v_g=0\) contribute nothing for \(k<n\) by the product rule. One may include points in the local complexifications of the group as well. For \(k<n\) every \(J_k(z)\) is proper: choose nonzero \(h\in B\) vanishing at the center. The element \(h^n\) is nonzero and annihilated by all these jets. The dimension of each \(J_k(z)\) is at most
\[
                        r_k=\binom{\dim B-1+k}{k}.
\]
Finally composition with a right differential generator carries \(J_k(z)\) into \(J_{k+l}(z)\). This statement uses the actual differential evaluations, with all points of a center permitted. No formal tensor action outside \(F_n^*\) is needed.

### 7.3. A local lower bound at every nonzero row

Let \(s_k(q)\) now mean the least number of these centers in an order-\(k\) jet expansion of \(q\in F_n^*\). Such an expansion always exists using just evaluations. Choose the coherent left covector in (PF9) and let \(b=\sup_x |B_a(x)|\).

**Theorem PF6.** For \(0\le k<n\) and every nonzero \(q_x\) one has
\[
                 \max_{y\in B_{a r_k}(x)}s_k(q_y)
                         >\frac{n+1}{(b+1)(k+l+1)} .            \tag{PF10}
\]
In particular there is no construction by an arbitrary number of independently placed copies, each row a combination of boundedly many bounded-order highest evaluations on the multiplicity side. For ordinary evaluations (\(k=0\)) a linear number of centers is needed at a row within **one** fixed-radius ball. This remains true in the presence of an unrestricted left factor.

**Proof.** The claim is immediate if the right side is below one. Otherwise suppose all ranks in the ball are at most \(s\) with \((b+1)s(k+l+1)\le n+1\), and fix one such decomposition at each row. At any one use of (PF9), the centers in all decompositions on the two sides together number at most \((b+1)s\). By the interpolation argument of §6.2 their order-\((k+l)\) spaces are in direct sum. Thus (PF9) holds **separately for each center**, retaining its coefficients and inserting zero at rows where the center is absent.

Pick a nonzero component at a center \(z\) of the starting row. All products of at most \(r_k\) dual generators applied to that component lie in \(J_k(z)\), by induction along (PF9). But the unital algebra they generate acts irreducibly by §7.1. Starting with one nonzero vector, its successive word spans strictly increase at each step until they fill the entire dual. They cannot stay in a proper space of dimension at most \(r_k\) for \(r_k\) steps. This contradiction proves PF6.

The obstructions of PF5 and PF6 are independent of the number of placement coordinates. They concern a specific choice of rows. For example, the diagonal \(SU(3)\) multiplicity in \(SU(3)^3/\Delta SU(3)\) has a ray with a fixed-vector multiplicity greater than one, by the count in §2 and tensor duality. PF2 gives the sharp placement there. PF6 shows why ordinary low-order coherent evaluations on the multiplicity space cannot replace its order layers.

### 7.4. Which heat operators are used

For the mixed comparison with the row support conclusion of F, the same argument works for any homogeneous metric at a separating complete band. Right differentiation still preserves the fixed left covector and (PF9) follows by composing the bounded-radius operations \(L,M_p\) directly on the rows. For a single tick on a JC metric it suffices that only a uniformly bounded number of numerical energies occur over each top type in the chosen ray and the bounded number of neighboring top types visited by the fixed differential words. Then §6.3 still interpolates on those entire isotypic spaces. A general chain can have an unbounded number of list energies over one top type. The single-list assertion in §6.3 alone would not establish (PF9) on that whole multiplicity.

## 8. Inside every branching step, even at a single tick

There is a way to use single-list locality for the **individual** multiplicities of a chain, without the extra energy qualification of §7.4. Use a separating complete band on a JC space and fix an occurring list \(\sigma\). At a step \(U=G_j\supset K=G_{j+1}\) write
\[
               B_{\alpha,\beta}
                    =\operatorname{Hom}_K(V_\beta,V_\alpha)
\]
for the local factor in (NH9). Suppose its dimension is at least two. At a terminal step use \(V_\alpha^H\) instead. All positive multiples of the list occur by the highest-function product of [JC §6.1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/normal.md).

**Theorem PF7.** Along a fixed multiple of this list ray, (PF10) holds for the local factor, at a single measured tick. Fix arbitrary nonzero vectors in all the spectator factors and the free top leg when testing the rows. In particular an expansion of joint rows by local jets with unrestricted spectator coefficients must have linearly many centers locally for any fixed order, at every row with nonzero joint component.

**Proof.** Use \(U(\mathfrak u_{\mathbb C})^K\) in §7.1. Its generators act on \(B_{\alpha,\beta}\) by \(C\mapsto d\pi_\alpha(D)C\) and generate the full matrix algebra there. Indeed averaging the matrix preimage now uses the extension of a prescribed multiplicity endomorphism by the identity on the irreducible \(K\)-leg and by zero on all other \(K\)-types. The generators are also \(H\)-invariant. On the full homogeneous space they act by right differentiation in the subgroup \(U\), hence by fixed words in the original measured operators. They preserve every list and act trivially on all other factors. To see this directly, move each subgroup derivative past the intertwiners above \(U\). Its action at \(U\) commutes with \(K\), so at that level it is a multiplicity endomorphism tensored with the identity on the child. The projected rows after fixing the spectators therefore satisfy (PF9) by the **one-list** interpolation of §6.3.

For finite generation use the graded algebra with degree \(n\) component \(V_{n\alpha}\otimes V_{n\beta}^*\), multiplying by Cartan products in the two legs. It is generated in degree one since the two Cartan projections are onto. Take invariants under the diagonal compact \(K\) to obtain precisely \(B_{n\alpha,n\beta}\). Its realization as functions on \(U\) is
\[
                     C\longmapsto \ell_{n\alpha}\pi_{n\alpha}(y)C v_{n\beta}.
\]
The realization is injective since the highest child vector is cyclic and the parent irreducible. It is multiplicative by the highest choices in the two legs, with compatible Cartan normalizations. Thus it is a domain and the compact averaging and Veronese arguments of §7.2 apply unchanged. Right differentiation by the generators acts by differential operators of fixed order on these very functions. This proves the direct sum and center propagation hypotheses of §7.3. At a row with nonzero joint component choose spectator vectors yielding a nonzero restriction there. Restricting spectator coefficients elsewhere cannot increase the number of centers. The terminal case uses §7.2 directly. This proves PF7.

For the unrestricted \(U(5)\to U(3)\times U(2)\) split the multiplicities cannot all be one. Resolving all parent types through radius \(N\), the five parent labels and ten positive roots contribute order \(N^{15}\) vectors. On the child side the one row-sum constraint leaves at most nine joint labels and there are four positive child roots, giving at most \(O(N^{13})\) at bounded multiplicity. For \(Sp(4)\to Sp(3)\times Sp(1)\) the same two counts give exponents \(4+16=20\) and \(8+10=18\). Thus both first unresolved steps have rays to which PF7 applies. This is an obstruction to a particular mechanism for a local frame, and permits orders increasing with the labels. It leaves the sharp reversible minimum on the unrestricted steps open.

## 9. Uniform growth from every vector in a multiplicity space

The irreducibility argument admits a uniform quantitative strengthening. A growing branching dimension forces a lower power of the radius in **every** local span starting from any nonzero vector, up to the full scale of the representation. No generic starting vector, lower bound on singular values or assumption on the motion of a chosen basis enters.

**Theorem PF8.** On a fixed JC chain let \(F\) be one branching factor of a list, its fixed-vector factor, the free top representation, or any tensor product of distinct such factors. Write \(M=\dim F\) and \(R=2+\|\lambda_{\rm top}\|\). There is a fixed finite alphabet of operators preserving every list and a constant \(C\) independent of list and vector with the following property. For any \(0\ne v\in F\) or \(F^*\), write \(D_v(t)\) for the dimension of its span under words through length \(t\), using the corresponding action or dual action and including the identity. Then
\[
    D_v(CR)=M,\qquad
    D_v(Ct)\ \ge\ c_s\min\{t^s,\ M(t/R)^{s-1}\}
                    \quad(1\le t\le R,\ s=1,2,\ldots).          \tag{PF11}
\]
Lengths may be rounded up. Thus if \(M\gtrsim R^s\), all these local ranks are \(\gtrsim t^s\). For the whole list there are rays with \(s=d-r\), where \(r\) is the rank of the lattice of lists. When \(s=0\) the lower bound means just one.

For a separating complete band, all these lower bounds apply to the span of projected reversible rows in the ball of radius \(C't\) about **every site with nonzero projection**, even at one tick. For a subcollection of factors first fix spectator vectors at which that row has nonzero restriction. The same applies to bounded-displacement eigenframe lifts as in §6.1. In PF7, on rays with whole-list exponent \(s\), at least \(c_k t^s\) sites in a ball of radius \(C't+a r_k\) must exceed the rank threshold (PF10), for each fixed order \(k\) below the degree. The constants are uniform in the starting site and degree on the chosen ray.

### 9.1. A linear order bound for all matrix units

Use the invariant enveloping algebra of §8 or §7.1 for each selected local factor and the ordinary enveloping algebra for the free representation. Their actions commute between distinct factors by the intertwiner description. Use their abstract tensor product with the sum filtration, and the finite generating sets chosen by lifting homogeneous invariant generators. Every element of filtration degree at most \(b\) is a linear combination of words of weighted degree at most \(b\) in those generators. Indeed this follows by matching the leading symbols and descending in degree. The weights are fixed positive integers.

On a full irreducible of highest weight \(O(R)\), a projector onto the highest line belongs to filtration degree \(O(R)\). Choose a fixed strictly dominant integral Cartan test, with sign adjusted to give its unique largest eigenvalue at the highest weight. All eigenvalue differences are integers of size \(O(R)\). Interpolation therefore costs \(O(R)\). The ordered lowering words of length \(O(R)\) on this line span the whole irreducible, since every negative root lowers the test by at least one. Multiplying the projector by these words on one side and their adjoints on the other spans all matrix units in filtration degree \(O(R)\). For the invariant algebra, average preimages of the prescribed multiplicity matrix units as in §8. Averaging does not increase filtration degree. Taking tensor products over the fixed number of factors proves the same bound on \(F\). This proves the first assertion of (PF11).

### 9.2. A down-set estimate

Filter the cyclic space from \(v\) by the preceding degree. Its associated graded module is cyclic over a quotient of a commutative polynomial ring with a fixed number \(p\) of weighted variables. This is because the enveloping filtration has commutative symbols, also on the invariant subalgebras. The same holds for the opposite algebra on the dual. Thus the graded space is a polynomial ring modulo a homogeneous ideal. Standard monomials for a graded monomial order form a basis, with exponents a down-set \(\mathcal T\subset\mathbb N_0^p\). Explicitly, discard any leading monomial of an ideal element. Multiples are again discarded and elimination in each homogeneous degree proves the basis assertion. We have
\[
                  |\mathcal T|=M,\qquad
                  \mathcal T\subset[0,C_0 R]^p .
\]
The second property is §9.1. For an integer \(1\le t\le R\), if any exponent has at least \(s\) coordinates \(\ge t\), the down-set has at least \(t^s\) points inside \([0,t]^p\). Otherwise partition the exponents according to the set \(J\) of coordinates \(\ge t\). We have \(|J|\le s-1\). Holding the other coordinates fixed, each nonempty class has at most \((1+C_0R)^{|J|}\) choices there and contributes at least \(t^{|J|}\) points to the small cube by downward closure. For fixed \(J\) these contributions are disjoint between choices of the other coordinates. Sum over the at most \(2^p\) choices of \(J\). This gives
\[
              |\mathcal T\cap[0,t]^p|\ \ge\
                    c_s M(t/R)^{s-1}
\]
in the second case. The small cube lies in weighted degree \(O(t)\), proving (PF11). The argument does not infer small-radius growth by reversing an asymptotic Hilbert polynomial.

### 9.3. The sharp exponent on a ray and the row consequence

Choose the common degree containing independent highest-function ratios at all resolved nodes as in [CH1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chains.md). Add to it representatives of independent occurring degrees spanning the list lattice to ensure every active root is positive. At successive multiples the independent powers of the ratios and the Weyl formula give dimensions \(\gtrsim R^{d-r}\), by (CH1). To include a chosen PF7 step with nontrivial multiplicity one may further add the corresponding list before taking multiples and then pass to the Veronese subsequence. Multiplication by a fixed nonzero element remains injective in the graded domain.

Each generator acts on a projected row by a fixed-radius operation by §§6–8. Concatenating these row identities costs a linear radius because the generators themselves preserve the chosen list. This proves the local rank bound at one tick. A span of dimension \(c t^s\) needs at least that many nonzero projected rows. Each of those rows has a witness to (PF10) within distance \(a r_k\), and for fixed \(k\) the number of sites sharing a witness is bounded by the corresponding uniform ball size. This gives the last assertion of PF8.

## 10. A quadratic price for coherent Parseval frames

On any one of the generated rays of §§7–8 let \(F=\bigoplus F_j\) be the highest-function algebra generated by \(B=F_1\), with \(\dim B\ge2\). We may also take the unrestricted parent representation itself, with its highest realization. Write \(d_j=\dim F_j\). Equip each space with its function norm for Haar probability on the parent. The usual representation norm differs only by a scalar depending on the degree by Schur orthogonality. For \(q\in F_{2N}^*\) define its middle catalecticant
\[
                C_q(u,v)=q(uv),\qquad u,v\in F_N .
\]
This is a complex bilinear matrix. Its rank \(\rho(q)\) measures how many independent pairings the row can distinguish on products of two degree-\(N\) functions. In particular an ordinary nonzero point evaluation has rank one.

**Theorem PF9.** Every finite or countable Parseval family of functionals \(q_x\) on \(F_{2N}\) satisfies
\[
                           \sum_x \rho(q_x)^2\ge d_N^2.            \tag{PF12}
\]
The minimum number of rows for an exact Parseval family of ordinary evaluations with scalar weights is of order \(d_N^2\). The same lower order holds for any uniformly bounded number of uniformly bounded-order derivative evaluations per row, even at complex centers. These counts concern covariance alone.

**Proof.** For a basis \(e_i\) of \(F_N\) the \(d_N^2\) products \(e_i\overline{e_j}\) are linearly independent on the compact group. Indeed all the \(e_i\) transform by a common character under the complexified left Borel. A putative relation extends to an open complex neighborhood by multiplying the whole relation by the squared modulus of this character. The product of the complex Borel with the compact group contains such an open set since their Lie algebras span the complex algebra over the reals, as is seen on each opposite root pair. On that open set the identity \(\sum c_{ij}e_i(z)\overline{e_j(z)}=0\) polarizes by its convergent Taylor series to the identity in independent \(z,\overline w\). Independence of the holomorphic \(e_i\) on every open patch implies \(c_{ij}=0\).

The Gram matrix of these products has full rank \(d_N^2\). Using the inner product linear in the first argument, its entries are
\[
            \int e_i\overline{e_j}\,\overline{e_k}e_l
            =\langle e_i e_l,e_k e_j\rangle
            =\sum_x C_{q_x}(e_i,e_l)\overline{C_{q_x}(e_k,e_j)} .
\]
With row index \((i,j)\) and column index \((k,l)\) each summand has rank \(\rho(q_x)^2\), by swapping the column indices in a tensor product. This proves (PF12). A degree-dependent rescaling of the Haar norm multiplies the matrix by a positive scalar and leaves the rank argument unchanged.

The product rule bounds \(\rho(q)\) uniformly for a bounded sum of bounded-order jets. Conversely cubature applied to the evaluation projectors on \(F_{2N}\) gives a positive Parseval family with at most \(d_{2N}^2+1\) evaluations. The Hilbert function of the finitely generated degree-one algebra \(F\) is eventually polynomial. For a direct proof use a monomial initial ideal of its relations. The series for the surviving monomials is a polynomial divided by \((1-z)^{\dim B}\), by inclusion-exclusion on the finitely many generating monomials. Thus \(d_j\asymp (1+j)^c\) for an integer \(c\ge1\), with positivity of the exponent following from powers of a nonconstant ratio. In particular \(d_{2N}\asymp d_N\). This proves the asserted order and PF9.

The quadratic price is independent of PF6. Plenty of sites would pay the ordinary covariance cost. Even an arbitrary supply of such sites cannot make bounded-order evaluations propagate locally at fixed degree bound.

**Sharpness of the small-radius exponent in PF8.** Each individual evaluation \(q\) in the cubature upper bound has word rank through length \(t\) at most \(C(1+t)^c\), using the same fixed invariant generators. Every such word is a differential evaluation through order \(l t\). Choose \(h\in F_1\) nonzero at this point. The images of \(F_{2N}\) through jets of order \(j\le2N\) are already spanned by those of \(h^{2N-j}F_j\). Expand each degree-one factor as a multiple of \(h\) plus a factor vanishing at the point. Products with \(j+1\) vanishing factors give zero. This proves the upper bound \(d_j\), and for \(j>2N\) just use \(d_{2N}\). Together with PF8 this gives the exact order \((1+t)^c\) through \(1\le t\le N\) for the minimum over nonzero starting vectors in the dual. Consequently even a Parseval family all of whose rows attain the smallest possible growth exponent may fail every local lifting requirement in PF6. Individual orbit growth and compatibility between different starting vectors are separate tests.

## 11. Intrinsic matrix rank grows linearly in every local ball

The rank of a sum of coherent powers can be difficult to measure. The catalecticant only needs a matrix rank. It obeys a local obstruction stronger than testing bounded collections of ordinary jets: colliding centers and nonreduced point conditions are included automatically.

**Theorem PF10.** Use the local operations on a fixed generated ray of §§7–8 and \(q_x\in F_{2N}^*\) as there, with any fixed nonzero choice of spectators. There are constants \(c_0,C_0>0\), independent of \(N\), \(x\) and that choice, such that for \(q_x\ne0\),
\[
                    \max_{y\in B_{C_0 t}(x)} \rho(q_y)
                               \ \ge\ c_0 t,\qquad 1\le t\le N.   \tag{PF13}
\]
The same applies on the free highest-vector ray using the Lie generators of §6. The proof uses neither a frame count nor the positivity of the ordinary covariance. In particular a uniformly bounded matrix rank on a growing sequence of interior balls is impossible for these lifts.

### 11.1. An elementary low-rank lemma

Put \(S=\operatorname{Sym} B\), identifying degree-one generators with linear polynomials on \(B^*\). Let \(q\ne0\) act on \(S_{2N}\), with middle pairing rank \(s\le N-1\). Then it is a sum of projective jet functionals at distinct centers \(z_i\in\mathbb P(B^*)\), of orders at most \(s_i-1\) with
\[
                             \sum_i s_i=s .
\]
These are initially formal projective centers, allowed outside the group orbit.

Define the graded quotient \(A\) by killing in degree \(j\) all \(p\) for which \(q(p S_{2N-j})=0\), and all degrees above \(2N\). This is an ideal by multiplication. The dimensions satisfy \(h_j=h_{2N-j}\) by transposing the pairings, and \(h_N=s\).

We first check that if \(h_j\le j\), multiplication by a generic linear form \(\ell\) is onto \(A_j\) from \(A_{j-1}\). In the dual \(A_j^*\subset\operatorname{Sym}^j B^*\) it suffices to prove injectivity of contraction with \(\ell\). If a generic contraction has a kernel, choose \(\ell\) at maximum rank and \(P_0\ne0\) in its kernel. Choose \(v\in B\) with \(v^j\mathbin{\lrcorner}P_0\ne0\). The kernel has constant dimension near \(\ell\), so solving with an invertible minor gives an analytic kernel section \(P(t)=\sum_{i\ge0}t^iP_i\) through \(P_0\) for contraction with \(\ell+t v\). Then
\[
           \ell^i\mathbin{\lrcorner}P_i=(-v)^i\mathbin{\lrcorner}P_0\ne0,
                 \qquad \ell^{i+1}\mathbin{\lrcorner}P_i=0
                       \quad(0\le i\le j).
\]
The \(j+1\) coefficients are independent, an impossibility. This proves the claim. Once \(A_j=\ell A_{j-1}\), degree-one generation implies \(A_{j+1}=\ell A_j\) as well.

Apply the claim at \(N\). It gives \(h_{N-1}=h_{N+1}\le s\le N-1\). Applying it at \(N-1\) gives \(s\le h_{N-1}\), hence equality. Thus both maps from \(A_{N-1}\) through \(A_N\) to \(A_{N+1}\) by \(\ell\) are isomorphisms. On \(A_{N-1}\) define \(T_b\) by \(\ell T_b u=b u\) in \(A_N\) for \(b\in B\). These matrices commute, since multiplying their two possible products by \(\ell^2\) gives \(b b' u\) in \(A_{N+1}\). Also \(T_\ell=I\). They are symmetric for the nondegenerate bilinear form \(\beta(u,w)=q(\ell^2 uw)\) by the defining identity.

With \(e=\ell^{N-1}\), for every homogeneous \(p\in S_N\) one has \(\ell p(T)e=p\) in \(A_N\). To verify this, replace factors \(\ell\) of \(e\) successively by the first \(N-1\) factors of a monomial, using \(\ell T_b u=b u\) and injectivity of the first map. The last factor uses that same equality. Thus for \(p,p'\in S_N\),
\[
                     q(pp')=\beta(e,(pp')(T)e).
\]
These products span \(S_{2N}\). Decompose the commuting matrices into simultaneous generalized eigenspaces of dimensions \(s_i\). The joint characters are affine points \(z_i\) with \(\ell(z_i)=1\). On each summand the differences \(T_b-b(z_i)I\) are simultaneously strictly upper triangular after a change of basis. Any product of \(s_i\) of them vanishes. Taylor expansion on the affine chart therefore proves the asserted jet bound.

### 11.2. Respecting the relations and local operations

Now take \(q\in F_{2N}^*\) and pull it back to \(S_{2N}\). Its middle pairing has the same rank, by surjectivity of \(S_N\to F_N\). Let \(D_0\) bound the degrees of homogeneous generators of the ideal defining \(F\). Provided \(2N-D_0\ge s-1\), each jet term supplied by §11.1 descends separately to \(F_{2N}\). Indeed for a relation \(f\) of degree \(e\le D_0\), apply \(q\) to \(f p\) as \(p\) varies in degree \(2N-e\). The separate terms on \(p\) have the same centers and orders at most \(s_i-1\). They are independent **between different centers** by the interpolation proof of §6.2, now allowing unequal orders with total degree requirement \(\sum_i s_i-1\). They must each vanish. This proves descent by generation of the ideal.

Use \(J_j(z)\) here for the full descended jet subspace at a formal center. It consists of functionals on \(F_{2N}\) annihilating all degree-\(2N\) products containing \(j+1\) linear factors vanishing at \(z\), by the ordinary Taylor test. Its dimension is at most \(d_j\). In fact modulo these products the space is spanned by \(\ell^{2N-j} F_j\) for a linear form \(\ell(z)\ne0\), by expanding every degree-one factor into a multiple of \(\ell\) and a vanishing linear form.

The differential generators carry these descended jets to jets of order at most \(j+l\) at the same center, **even though a formal center need not have a representative chosen on the group**. They act on the whole graded algebra of highest functions, preserving degree. They are differential operators of order at most \(l\) in the algebraic sense that \(l+1\) commutators with multiplication vanish, by the ordinary product rule on the group. Move such an operator past \(j+l+1\) vanishing linear factors. In each nonzero term at least \(j+1\) of those factors remain outside. Evaluation by the original jet therefore gives zero, as claimed.

### 11.3. Propagation forces the rank increase

Let \(b,a\) be as in (PF9). Suppose the ranks on a ball are all at most an integer \(s\) with \(1\le s\le\epsilon N\), for a small constant \(\epsilon\) independent of the degree. Take \(N\) sufficiently large. At each row use the jet decomposition above. The sum over its centers of order plus one is at most \(s\). Zero rows have no terms. On a use of (PF9) the total required order budget after applying the differential operator is at most \((b+1)(l+1)s\). Choose \(\epsilon\) small enough to ensure this is at most \(2N+1\) and all hypotheses of §§11.1–2 hold. By independence, (PF9) is valid separately at each formal center throughout the interior of the ball.

Choose a nonzero component at \(z\) of the starting row. If the ball has radius at least \(a u\), all its generator words through length \(u\) must lie in \(J_{s-1}(z)\), of dimension at most \(d_{s-1}\le C s^c\). Here \(c\ge1\) is the Hilbert exponent of §10. But \(d_{2N}\gtrsim N^c\), and the top representation size on this fixed list ray is comparable to \(N\). Thus PF8 gives a lower bound \(c' (A s)^c\) for words through length \(C' A s\), provided \(A s\) is within the representation scale. First fix \(A\) large enough to contradict the preceding upper bound. Then decrease \(\epsilon\) so that the scale condition holds. A ball of radius \(C''s\) cannot have ranks uniformly at most \(s\).

For \(1\le t\le N\) use \(s=\lfloor\epsilon t\rfloor\) and adjust constants for bounded values of \(N,t\), where the nonzero initial row suffices. This proves (PF13).

**Sharp local example in dimension four.** Take \(SU(2)\times S^1\) with a product normal metric and a separating complete band. Its usual two-sided weight basis, together with the circle frequency, has bounded displacement by the \(SU(2)\) weight shifts and tensor rule. In a fixed free \(SU(2)\) leg the ray is \(F_j=\operatorname{Sym}^j\mathbb C^2\). Up to nonzero scalars its rows in degree \(2N\) extract coefficients of \(x^{2N-i}y^i\). The corresponding matrix on degree \(N\) monomials has nonzero entries exactly where the two \(y\)-exponents sum to \(i\). Its rank is
\[
                         \min(i+1,2N-i+1).
\]
In a radius-\(t\) neighborhood of the highest-weight row the index \(i\) changes by at most \(C t\), so the linear exponent in PF10 cannot be increased in general. This example uses the eigenframe version of the local test. The five-coordinate reversible comparison itself follows from PF2 and the one-tick lower bound in §5.
