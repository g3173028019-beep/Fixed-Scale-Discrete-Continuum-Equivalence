# Polynomial word ranks and exponential local growth on a compact homogeneous four-manifold

27 December 2026. This note treats a **single prescribed positive heat step** and all stationary words with one observed factor at each distinct instant. The comparison has positive atomic masses, a reversible transition and bounded representatives on the observed band. All tensors use one common linear isometry of the band, with no assigned map of points. For existence the entire spectral cutoff must match. For impossibility even the requirement on the unobserved spectrum can be omitted.

## 1. Main result

There are real analytic left-invariant metrics on the same compact connected four-manifold \(SU(2)\times S^1\) with the following properties.

* In both cases the complete first band consists of the unit, the four quaternion coordinates on \(SU(2)\) and the two circle coordinates. The six-dimensional nonconstant part has Laplace eigenvalue one. Both the band distribution and every stationary word of length at most three agree in this frame. Every word using only group coordinates agrees, and every word using only circle coordinates agrees.
* The bands separate points. Products of finite spectral sums always have finite spectral expansions. The reached space is the whole \(L^2\). For every \(k\ge 0\) the Gram rank of half words of length at most \(k\) is exactly
  \[
        \frac{(k+1)(k+2)(k^2+3k+3)}6 .
  \]
  This holds with unit waits and also if all strictly positive integer waits are allowed.
* On one metric a separated Euclidean realization with bounded jumps exists exactly for \(n\ge 5\). On the other it exists for **no finite \(n\)**. More strongly, the supremum over centers of the radius-\(2k\) support-ball sizes in any countable comparison is at least \((1+\eta)^k\) for some absolute \(\eta>0\).

These conclusions hold for every positive heat time, one time at a time. The two metrics can be specified explicitly. The second conclusion about realizability is typical in the **finite-dimensional family of all left-invariant metrics** on either \(SU(2)\times S^1\) or \(SO(3)\times S^1\) for any band containing a faithful set of group matrix coefficients and the circle phases. In this family the exceptional cometrics lie in a countable union of proper real algebraic subsets. No genericity in the entire space of smooth metrics is used.

The obstruction comes from a necessary condition on finite-dimensional quotients of short operators measured by the positive-gap records. It separates polynomial growth from a fixed starting vector, even every finite spectral vector, from the uniform local growth forced by Euclidean placement. The only spectral-gap input from outside the comparison is the algebraic-generator theorem for \(SU(2)\) used in Section 4.

## 2. An intrinsic necessary condition from finite-dimensional quotients

Use the complexification of the reached space \(\mathcal H\), with heat \(K\) and observed letter operators \(B_f=M_fK\), including \(B_1=K\). These operators are intrinsic to the records. In the half-word representation the extension operator is \(K M_{\bar f}\), so its adjoint gives \(B_f\). In particular the operators used here have no negative waits. The reached smooth space reduces the heat and is invariant under observed multiplication by injectivity of the heat. For completeness, the Gram construction joins propagated half words across their terminal waits. Equality gives a unit-preserving isometry \(U\) from the reached space into the stationary atomic \(L^2(w)\), with \(P U=U K\) and \(P M_{g_f}U=U K M_f\). These relations first hold on the half words and then on their closure. Here \(P\) denotes the reversible atomic transition and \(g_f\) the image of the band function \(f\). See [the earlier graph criterion](../reconstruction_20261226/graph_criterion.md) for the full frame formulation.

For each site \(y\), set \(h_y=U^*(\mathbf 1_y/w_y)\). The rows have total linear span after closure. Taking adjoints gives
\[
                   B_f U^*=U^* M_{g_f}P .
\]
Consequently every linear combination of words of length at most \(l\) in the \(B_f\), applied to \(h_y\), lies in the span of rows at the support-graph ball \(B_l(y)\) if that ball is finite. The infinite case is harmless for a lower bound.

**Proposition U1.** Let \(D_1,\ldots,D_s\) be such combinations, and let \(q:\mathcal H\to E\) be a nonzero bounded map to a finite-dimensional complex space satisfying
\[
                       qD_i=A_iq\qquad(1\le i\le s).
\]
Write \(W_k(v)\) for the span of words of length at most \(k\) in the \(A_i\) applied to \(v\), including \(v\) itself. The image of \(q\) is spanned by vectors with
\[
                    \dim W_k(v)\le \sup_y |B_{lk}(y)|
                         \qquad\text{for all }k\ge0.                 \tag{U1}
\]
Indeed take \(v=qh_y\). Their span is the entire finite-dimensional image by totality and the bound follows by iteration.

Call \(A_1,\ldots,A_s\) an \(\eta\)-dimension expander if for every complex subspace \(W\) of dimension at most \(\dim E/2\),
\[
                  \dim\big(W+\textstyle\sum_i A_i W\big)
                         \ge(1+\eta)\dim W .                         \tag{U2}
\]
If such quotients exist in unbounded dimensions with common \(l,\eta>0\), (U1) implies
\[
                       \sup_y |B_{lk}(y)|\ge (1+\eta)^k
                       \qquad(k\ge0).                               \tag{U3}
\]
For a given \(k\), take \(\dim E>2(1+\eta)^k\) and a nonzero row image. Iterate (U2) until the target rank is reached. Centers may depend on \(k\). If the sites are \(a\)-separated in \(\mathbb R^n\) and jumps are bounded by \(L\), disjoint open balls of radius \(a/2\) instead give the uniform upper bound \((1+2lkL/a)^n\). Thus (U3) excludes every such realization.

The quotients in (U1) are only required for the stated short combinations. Arbitrary multiplication need not descend to them. An orthogonal projection to an irreducible subspace of every individual letter would be unnecessarily restrictive.

## 3. The four-dimensional geometry and its first band

Use left-invariant vector fields \(X_1,X_2,X_3\) on \(SU(2)\) normalized by \([X_1,X_2]=X_3\) and cyclic permutations. Put \(J_i=iX_i\), \(J_v=\sum v_iJ_i\), \(J^2=\sum J_i^2\), \(H=-i\partial_\theta\), and \(z=e^{i\theta}\). The operators \(J_i\) and \(H\) are self-adjoint on their spectral domains. The Laplacian of any left-invariant metric on the product has the form
\[
     \Delta = Q(A)+ H J_b + c H^2,\qquad
     Q(A)=\tfrac12\sum_{r,s=1}^3 A_{rs}(J_rJ_s+J_sJ_r),\qquad
     \begin{pmatrix}A&-b/2\\-b^\top/2&c\end{pmatrix}>0,             \tag{U4}
\]
with \(A\) real symmetric, \(b\in\mathbb R^3\). Indeed the block matrix is the cometric in the fields \(X_i,\partial_\theta\). These fields preserve Haar measure, the normalized Riemannian volume, so the Laplace operator in divergence form has exactly the indicated sum of squares and mixed terms. The same convention applies to \(SO(3)\).

In the spin-\(j\) representation write \(J_i\) also for its Hermitian matrices. The weights \(r=-j,\ldots,j\) in steps of one give an orthonormal basis in which
\[
     J_z e_r=r e_r,\qquad
     (J_x+iJ_y)e_r=\sqrt{(j-r)(j+r+1)}\,e_{r+1},\qquad
     J^2=j(j+1)I .                                                \tag{U5}
\]
Subscripts \(x,y,z\) on \(J\) denote the three coordinate axes. These formulas follow by acting on the normalized monomials of \(\mathrm{Sym}^{2j}\mathbb C^2\) with the usual raising and lowering derivations. The Peter–Weyl decomposition uses \(j\in\frac12\mathbb N_0\) for \(SU(2)\) and \(j\in\mathbb N_0\) for \(SO(3)\). Each coefficient space at circle frequency \(m\in\mathbb Z\) has dimension \((2j+1)^2\). On coefficients \(\langle u,\rho_j(g)v\rangle z^m\) the matrices in (U4) act on \(v\). In particular the heat acts there by
\[
      K_m=\exp[-\tau(Q+mB+cm^2 I)],\qquad Q=Q_j(A),\quad B=J_b.   \tag{U6}
\]
For the representation inputs see [the Peter–Weyl discussion in L](../dimensions_20261227/duality_max_groups.md). Multiplication of coefficients corresponds to tensor product. In particular spin \(1/2\) times spin \(j\) gives spins \(j+1/2\) and, when \(j>0\), \(j-1/2\), by symmetric multiplication and contraction with the alternating form. Orthogonality makes all corresponding coefficient spaces independent. Uniform ellipticity of (U4) bounds the energy from below by a positive multiple of \(j(j+1)+m^2\), so every finite cutoff involves just finitely many coefficient spaces. This also proves finite spectral support of products of finite spectral sums.

Consider the following concrete family on \(SU(2)\times S^1\), using \(t\) as a metric parameter, not a time:
\[
     a(t)=\frac{(2t,0,1-t^2)}{1+t^2},\qquad
     \Delta_{b_0,t}=J^2+J_z^2+b_0 H J_{a(t)}+H^2,\qquad 0<b_0<1 .
                                                                    \tag{U7}
\]
This cometric is positive by the cross-term bound. In spin \(1/2\) at \(m=0\), \(J_z^2=I/4\) and \(J^2=3I/4\). The energy is exactly one, as it is for \(j=0,\ |m|=1\). The mixed spin-\(1/2\) blocks have energy at least \(1+m^2-b_0 |m|/2>1\) for \(m\ne0\). For \(j\ge1\) the lower bound \(j(j+1)+m^2-b_0j|m|\ge j(j+1)-j^2/4>1\) applies. Thus the entire closed cutoff \(\lambda\le1\) has the asserted seven real dimensions. The real span of the fundamental coefficients consists of the four quaternion coordinates. Haar volume is the same for all these metrics. The low operator and all instantaneous moments agree. Words through length three involve only the low action and these moments by moving the two outer heat powers onto the end factors. The subspaces of functions of just one group factor are invariant, with metric-independent restricted action.

For this band the half-word space of length at most \(k\) is exactly the direct sum over
\[
                            2j+|m|\le k .                          \tag{U8}
\]
Each step increases the indicated integer by at most one. Conversely, multiplication by the first-band coordinates generates every new block from the preceding ones by the preceding tensor product rule or a circle shift. Taking a span gives all coefficients of a constituent since one may choose arbitrary inputs in the tensor product and extend any linear combinations of pure tensors. The heat is invertible on each finite block and hence does not shrink this span. Starting from \(1\) gives the claim by induction, in either half-word convention. Varying the positive waits cannot enlarge it. Consequently the rank is
\[
    \sum_{u=0}^k (u+1)^2(2k-2u+1)
                    =\frac{(k+1)(k+2)(k^2+3k+3)}6 .
\]
In particular the reached space is the whole \(L^2\). More generally every fixed finite spectral vector has word growth \(O_v((1+k)^4)\), by the same block filtration. The constants in this estimate are not uniform in the vector.

For \(t=0\) the action of left \(SU(2)\), right axial circle and circle translation is transitive, isometric and multiplicity-free. The three weight coordinates can be taken as \(j,r,m\), with \(r\) the right axial weight, since the \(J_z\)-lines are simple. The energy is \(j(j+1)+r^2+b_0 m r+m^2\), with nonsingular quadratic part of determinant \(1-b_0^2/4\) in these coordinates. The band separates points. [Theorem IH](../dimensions_20261227/duality_max_indefinite.md) thus gives \(n\ge5\). For the upper bound use the label \(2j,2r,2s,m\) where \(s\) is the left weight. Fundamental coordinates change each of \(j,r,s\) by at most \(1/2\), and circle coordinates change \(m\) by one. Reality pairs \((r,s,m)\) with \((-r,-s,-m)\) at equal energy. Taking absolute values in the last three labels keeps bounded multiplicity and the displacement bound in a real orthonormal basis. [Theorem D](../dimensions_20261227/duality_max.md) gives every \(n\ge5\) at any prescribed spacing \(a>0\), including the exact cutoff.

For any metric (U4) the two short operators needed for the obstruction are
\[
                      D_1=K,\qquad D_2=B_{\bar z}B_z
                                   = M_{\bar z}K M_z K .           \tag{U9}
\]
For fixed \(j,m\) and any fixed left coefficient index, the projection onto its right coordinate intertwines these operators with \(K_m,K_{m+1}K_m\) on \(\mathbb C^{2j+1}\). Both operators preserve every such block. The scalar heat factors \(e^{-\tau cm^2}\) can be dropped from dimension tests, and scalar summands of \(Q\) may likewise be removed. In particular we are testing the pair
\[
        (F_m,F_{m+1}F_m),\qquad F_m=\exp[-\tau(Q+m B)].           \tag{U10}
\]
All integer spins are available from (U8). For a general metric a band containing the real and imaginary parts of all coefficients of a faithful group representation and both circle coordinates suffices by Stone–Weierstrass and heat injectivity. Indeed its reached space is closed under multiplication by those coordinates and contains the unit. Complexification of real comparisons justifies use of \(z,\bar z\) without any extra observation.

## 4. A uniform algebraic test for pairs of matrices

Fix the following two rotations in \(SO(3)\). Let \(U\) have angle \(\pi\) about the \(z\)-axis and \(V\) have angle \(\theta_0\) with \(\cos\theta_0=3/5,\ \sin\theta_0=4/5\), about \(a(1/2)=(4/5,0,3/5)\). Choose lifts to \(SU(2)\) with algebraic entries using the half-angle formula. The lifts of \(U,VU\) generate a dense subgroup. In fact they generate \(V\) as well. Its powers fill its one-parameter subgroup densely since \(2\cos\theta_0=6/5\) is not an algebraic integer, as it would be for a root-of-unity phase. Conjugating by \(U\) gives the circle about a nonparallel axis. The two axes and their bracket span the Lie algebra, proving density.

By [Bourgain and Gamburd, A Spectral Gap Theorem in \(SU(d)\), Theorem 1](https://arxiv.org/pdf/1108.6264#page=2), the self-adjoint average of these two generators and their inverses on mean-zero \(L^2(SU(2))\) is bounded above by \(1-\delta\) for some \(\delta>0\). The stated Zariski density follows also from ordinary density and the complex span of the Lie algebra. Peter–Weyl transfers the upper bound to every unitary representation without invariant vectors. Only an upper bound is needed.

Here is the dimension-expansion argument, following [Lubotzky and Zelmanov, Dimension expanders, Section 2](https://arxiv.org/pdf/0804.0481#page=4). In the irreducible representation of dimension \(d_j=2j+1\), let \(P_W\) project onto an \(r\)-plane, \(0<r\le d_j/2\). The conjugation action on traceless matrices has no invariant vector by Schur's lemma. For \(Z=P_W-(r/d_j)I\), the average over the four rotations of the squared Hilbert–Schmidt displacement is at least \(2\delta\|Z\|^2\ge\delta r\). The displacement by an inverse equals that by the generator. For at least one generator \(S\), in its representation,
\[
     \delta r\le \|P_W-S P_W S^*\|_{\rm HS}^2
          =2(r-\operatorname{Tr}(P_WP_{SW}))
          \le 2(\dim(W+SW)-r).
\]
The trace dominates \(\dim(W\cap SW)\). Thus the pair \((\rho_j(U),\rho_j(VU))\) satisfies (U2) for one fixed \(0<\eta<\min(\delta/2,1)\) in every dimension. Only **integer** spins will be used below.

For a fixed dimension \(d_j\), call a pair \((X,Y)\) bad if it fails (U2). This is a Zariski-closed set defined over \(\mathbb Q\). For each \(r\) put \(h=\lceil(1+\eta)r\rceil-1\). Failure requires an \(r\)-plane \(W\) and an \(h\)-plane \(L\) containing \(W,XW,YW\). This incidence is closed by the containment equations on the two Grassmannians. Its projection is closed because the Grassmannians are projective, by [properness of projective morphisms](https://stacks.math.columbia.edu/tag/01W7) and [universal closedness](https://stacks.math.columbia.edu/tag/01W0). The equations and elimination are defined over \(\mathbb Q\). Take the finite union over \(r\). Badness is unchanged by independent nonzero scalar multiples of the pair, so its defining equations can be chosen bihomogeneous by taking bihomogeneous parts. Equivalently, in the variables \(F,G\) the condition
\[
                            (F,GF)\ \text{is bad}                  \tag{U11}
\]
is also closed with bihomogeneous defining polynomials.

For every \(j\in\mathbb N\), the condition
\[
       (U11)\ \text{holds for every } F=p(Q),\ G=q(Q+B),
                           \qquad p,q\in\mathbb C[u]              \tag{U12}
\]
is a **proper algebraic** condition on the parameters of (U4), and also on those of (U7). It suffices to use polynomials of degree below \(d_j\) by Cayley–Hamilton. Expanding the equations in their coefficients gives algebraic equations for (U12), over the algebraic numbers in view of (U5). Clear denominators in the rational parametrization (U7).

To prove properness, specialize \(Q=J_z^2\) after discarding the scalar \(J^2\), take \(B=b_0 J_{a(1/2)}\), and test polynomial identities at arbitrarily large \(b_0\). In integer spin, the signs \((-1)^r\) are a function of \(r^2\), so there is a polynomial \(p\) with \(p(Q)=\rho_j(U)\). Choose \(g\) interpolating \(e^{-i\theta_0 r}\) on the weights and put \(q(u)=g(u/b_0)\). Then \(q(Q+B)\) converges to \(\rho_j(V)\) as \(b_0\) increases. Closedness and the good pair above rule out an identity in \(b_0\). This argument uses only evaluation of a polynomial identity off the physical parameter domain. A nonzero polynomial cannot vanish throughout the open positive cometric domain or throughout \(0<b_0<1\). In particular no actual metric uses an unbounded mixed term. No mesh or observation time is varied.

## 5. Rigidity of a pair of heat pencils at integer arguments

The following implication removes the quantifier over observation times from the exceptional set. It also distinguishes a genuinely fixed-step obstruction from interpolation across extra times on the same rows.

Let \(Q,B\) be Hermitian matrices of the same size \(d\) and \(B\) have distinct eigenvalues \(\beta_r\). Denote by \(\lambda_r(s)\) the algebraic eigenvalue branches of \(Q+sB\) at infinity with
\[
                  \lambda_r(s)=s\beta_r+\alpha_r+O(s^{-1}).
\]
These are convergent Laurent expansions by the simple roots of \(B+wQ\) at \(w=0\). The spectral projections \(P_r(s)\) are algebraic and analytic in \(1/s\) there, for instance by the interpolation products of \(Q+sB\) at its distinct roots. Assume
\[
    \begin{gathered}
    \sum_{a=0}^1\sum_r u_{a,r}\lambda_r(s+a)
               \ \text{is constant as a germ at infinity},\\
    u_{a,r}\in\mathbb Z,\qquad \sum_r u_{a,r}=0\quad(a=0,1)
                      \quad\Longrightarrow\quad u_{a,r}=0 .
    \end{gathered}                                                 \tag{U13}
\]

**Lemma U2.** For any fixed real \(\tau>0\), if \((F_m,F_{m+1}F_m)\) in (U10) is bad at infinitely many positive integers \(m\), then (U12) holds. The assertion applies to any algebraic bad set invariant under independent nonzero scalar multiples of its two matrix arguments.

**Proof.** Take a bihomogeneous defining polynomial \(R(F,G)\) of (U11). Insert
\[
    F_s=\sum_r P_r(s)e^{-\tau\lambda_r(s)},\qquad
    F_{s+1}=\sum_r P_r(s+1)e^{-\tau\lambda_r(s+1)} .
\]
The resulting expression is a finite sum
\[
      \sum_{\mathbf l} C_{\mathbf l}(s)\exp(g_{\mathbf l}(s)),\qquad
      g_{\mathbf l}(s)=-\tau\sum_{a=0}^1\sum_r l_{a,r}\lambda_r(s+a),
                                                                    \tag{U14}
\]
where the \(l_{a,r}\) are nonnegative integers of fixed total for each \(a\). Equal multi-indices are combined. Every coefficient \(C_{\mathbf l}\) is algebraic and analytic in \(1/s\) near zero. The difference between any two exponents is nonconstant by (U13).

First (U14) vanishes identically as a germ. Indeed group the terms by their real slope \(h\) at infinity. Each group is \(e^{hs}\) times a function analytic in \(1/s\) at zero. If some grouped coefficient is nonzero, take the largest such \(h\). Its first nonzero Taylor term gives a nonzero multiple of \(s^{-k}\) to leading order, which dominates all lower-slope terms along the positive real axis. This contradicts zeros at unbounded positive integers.

Next the exponentials in (U14) are linearly independent over algebraic functions of \(s\). Here are details for these particular branches. A nonconstant difference \(g\) of two exponents cannot have algebraic exponential. All its continuations are sums of branches of the two monic matrix characteristic polynomials. They are bounded near every finite point, including the finitely many possible branch points. At infinity all branches are Laurent series with at most a simple pole because \(B\) is simple. At least one continuation of \(g\) must have a pole there. Otherwise the elementary symmetric functions of its finite monodromy orbit would be single-valued bounded entire functions after removal of the finite singularities and hence constant. This would make the analytic germ \(g\) constant. On a branch with a pole, \(e^g\) grows exponentially along a suitable ray, impossible for an algebraic function by the polynomial bound on the roots of its defining polynomial. Continuations to this branch can avoid any extra finite exceptional set of a putative algebraic exponential.

If a nontrivial relation over algebraic functions existed, take one with the fewest terms. Divide by one full term, obtaining \(1+\sum_i a_i e^{g_i}=0\) with nonzero algebraic \(a_i\) and nonconstant exponent differences \(g_i\). Differentiate. The coefficients remain algebraic by implicit differentiation, so minimality gives \(a_i'+a_i g_i'=0\) for every \(i\). Thus each \(a_i e^{g_i}\) is constant, contradicting the preceding paragraph. This proves independence.

It follows that all \(C_{\mathbf l}(s)\) in (U14) vanish individually. They are exactly the coefficients obtained by treating the eigenvalue factors of \(F_s,F_{s+1}\) as independent variables. Consequently \(R\) vanishes also when the two exponentials are replaced by \(p(Q+sB)\) and \(q(Q+(s+1)B)\), for arbitrary fixed polynomials \(p,q\). This last identity is polynomial in \(s\) and holds near infinity, so it holds at \(s=0\), regardless of degeneracies at zero. This applies to all defining polynomials and proves the lemma. \(\square\)

## 6. The nonresonance test is generic in the actual metric family

**Lemma U3.** For every integer spin \(j\ge1\), (U13) holds outside a countable union of proper real algebraic subsets in (U4), and likewise in (U7). The exceptional equations can be taken over the algebraic numbers.

**Proof.** Exclude \(b=0\). In (U4), \(B=J_b\) has simple eigenvalues \(\beta_r=|b|r\), with \(r=-j,\ldots,j\). The Laurent coefficients of \(\lambda_r(s)\) are obtained recursively from the characteristic equation of \(B+wQ\) at \(w=0\). Each step divides only by the nonzero root derivative at \(\beta_r\). They are rational functions of the cometric entries and \(|b|\) with algebraic coefficients from (U5). In (U7) they are rational in \(b_0,t\) since \(|b|=b_0\).

Fix a nonzero integer array \(u\) of the two zero totals in (U13). If its constant relation were an identity in the parameters, every Laurent coefficient except the constant would vanish identically. We show this fails already on (U7). Rotate coordinates to put the direction of \(B\) on the \(z\)-axis. The matrices, omitting scalar \(J^2\), become
\[
   B=b_0 J_z,\qquad
   Q(t)=\left(\frac{1-t^2}{1+t^2}J_z-\frac{2t}{1+t^2}J_x\right)^2
       =J_z^2+tV+t^2 W+O(t^3),\qquad
   V=-2(J_zJ_x+J_xJ_z).
\]
At \(t=0\), the eigenvalue of \(Q(t)+(s+a)B\) with index \(r\) is \(d_r=r^2+b_0(s+a)r\). They are distinct for all sufficiently large real \(s\). The only nonzero entries of \(V\) join nearest weights, with
\[
        V_{r+1,r}=-(2r+1)\sqrt{(j-r)(j+r+1)}\ne0
                          \qquad(-j\le r<j).
\]
This is where integer spins are essential. The coefficient of \(t^2\) in the eigenvalue is
\[
                W_{rr}+\sum_{p\ne r}
                          \frac{|V_{pr}|^2}{d_r-d_p}.
\]
For example normalize the \(r\)-coordinate of the eigenvector to one. The other first-order coordinates are \(V_{pr}/(d_r-d_p)\), giving the displayed coefficient in its \(r\)-equation. Analyticity jointly near \(t=0,\ 1/s=0\) for the scaled matrix \(B+(Q(t)+aB)/s\) justifies coefficient comparison in either order.

Up to an additive constant independent of \(s\), the second-order coefficient of the purported relation is therefore
\[
       \sum_{a=0}^1\sum_{r=-j}^{j-1}
          \frac{(u_{a,r+1}-u_{a,r}) |V_{r+1,r}|^2}
                         {\,2r+1+b_0(s+a)\,}.                     \tag{U15}
\]
The poles are pairwise distinct for \(0<b_0<1\). Different rows \(a=0,1\) could collide only if an even integer equalled \(\pm b_0\). A constant expression forces all neighboring differences to vanish. The two zero totals then force \(u=0\), a contradiction.

Thus a nonconstant Laurent coefficient is a nonzero rational function for this array on (U7). In the full family it is likewise not identically zero. Clearing denominators, and in the full family taking the field norm to eliminate \(|b|=\sqrt{\sum b_i^2}\) if needed, gives a nonzero polynomial vanishing on the bad parameters. Taking real and imaginary parts as needed preserves algebraic coefficients. There are countably many arrays and spins. \(\square\)

## 7. The obstruction and explicit parameters

For each integer spin \(j\ge1\) exclude (U12), the exceptions of Lemma U3 and \(b=0\). The excluded set over all spins is contained in a countable union of proper real algebraic sets. For any remaining metric, **for every \(\tau>0\)**, Lemma U2 implies that the pair (U10) is an \(\eta\)-dimension expander for all sufficiently large positive integers \(m\) at that spin. The lower bound on \(m\) may depend on the metric, \(j\) and \(\tau\). The expansion constant is independent of all three. In particular, choose arbitrarily large integer spins and one such frequency in each. The operators in (U9) cost at most two letters regardless of \(m,j\). Equation (U3) proves the stated obstruction. No uniform bound on the cost of producing a high-frequency vector from the unit has been assumed. A site with nonzero projection exists by totality.

The complement of the excluded set is residual and has full Lebesgue measure in cometric coordinates. In the family (U7), any \(b_0,t\) algebraically independent over the algebraic numbers in the allowed range suffice. One concrete pair is
\[
                         b_0=e/3,\qquad t=e^{\sqrt2}/10 .
\]
Indeed a nonzero polynomial relation would be a nontrivial algebraic linear combination of \(e^{u+v\sqrt2}\) with distinct nonnegative integer pairs \(u,v\), contrary to the [Lindemann–Weierstrass theorem](https://metaphor.ethz.ch/x/2021/hs/401-3110-71L/ex/fourth_second_part.pdf#page=1). Compare with \(b_0=e/3,\ t=0\) for the exact five-dimensional case. The argument also gives excluded and admissible examples arbitrarily close to each other, with the exact same first band. For example, replace \(t\) by \(e^{\sqrt2}/N\) for any integer \(N\ge1\).

The conclusion does not identify the behavior at every exceptional parameter. In particular, failure of the pencil condition alone supplies no sufficient test for a geometric realization. Neither the dimension-expander obstruction nor the comparison of the two metrics uses a connection between their points and those of a proposed atomic model. The difference between the two records is intrinsic because feasibility is unchanged by any common isometry of the observed band.

## 8. One positive-gap fourth tensor recovers the relative axis

The preceding examples have identical ranks. Their actual fourth-order tensors already distinguish them without assigning group or circle probes. The following recognition statement assumes membership in the family (U7).

**Proposition U4.** Given the band inner product, unit and transition, the stationary fourth tensor with all gaps equal to one determines \(b_0\) and \(|(1-t^2)/(1+t^2)|\). These two numbers classify (U7) up to isometry. Thus within this family the fourth tensor and band data also determine the all-length record up to a common isometry. No finite-order determination is asserted among arbitrary smooth or atomic systems.

**Proof.** Set \(E=V\ominus\mathbb R1\) over the reals. The step \(e^{-\tau}\) is its one eigenvalue. Scale the given fourth tensor by \(e^{2\tau}\) to get
\[
              \mathcal T(u,v,w,h)=\langle uv,K(wh)\rangle
                                  \qquad (u,v,w,h\in E).           \tag{U16}
\]
It defines a positive form on \(\operatorname{Sym}^2 E\). Its kernel equals the kernel of multiplication there because \(K\) is strictly positive in quadratic form. In the model write \(E=U_0\oplus Z_0\) for the four quaternion coordinates and two circle coordinates. Orthonormal coordinates are \(2q_i\) for \(q\in S^3\), and \(\sqrt2\,y_i\) for \(y\in S^1\). Consequently the kernel is the one line of symmetric matrices
\[
                         \mathbb R\big(I_{U_0}/4-I_{Z_0}/2\big).
\]
Indeed a null quadratic form on the product of the two unit spheres has zero mixed part by changing the sign of \(q\). Each of the remaining two restrictions has to be constant on its own sphere. The multiplicities four and two of any nonzero member of the line recover \(U_0,Z_0\) intrinsically.

For a unit axis \(v\) let \(C_v\) be twice the real infinitesimal right-translation action on \(U_0\) of \(X_v\). In the fundamental representation \(J_v=iC_v/2\). Hence \(C_v\) is skew with \(C_v^2=-I\) by (U5) and rotation covariance. Polarization gives \(C_vC_w+C_wC_v=-2(v\cdot w)I\) for arbitrary axes, extending the notation linearly. The circle derivative on \(Z_0\) is another skew orthogonal complex structure \(C_\theta\) with \(C_\theta^2=-I\).

First recover the unoriented line of \(C_z\). Identify \(\operatorname{Sym}^2_0 U_0\) with trace-free symmetric matrices with the trace inner product. Its product map sends \(A_0\) to \(4q^\top A_0q\). This is an isometry up to squared norm factor \(4/3\), since the fourth moment of a uniform unit vector in \(\mathbb R^4\) is the sum of the three index pairings divided by \(4\cdot6\). The moment formula follows by rotation invariance of the fourth tensor and contracting twice using \(|q|=1\). The image is exactly the spin-one coefficient space at \(m=0\) by the tensor product rule and dimension nine. Its energies are two and three. The upper eigenspace of the compression of (U16) on the trace-free symmetric matrices therefore gives precisely
\[
       \mathcal C=\{A_0=A_0^\top,\ \operatorname{tr}A_0=0:
                                             [A_0,C_z]=0\}.
\]
Indeed energy two means annihilation by \(J_z\), equivalently invariance under the right axial group, whose action on quadratic coefficients is orthogonal conjugation. The skew matrices commuting with every member of \(\mathcal C\) form exactly \(\mathbb R C_z\). To check this, view \(U_0\) as \(\mathbb C^2\) using \(C_z\). Then \(\mathcal C\) is the space of trace-free Hermitian matrices. It contains the three Pauli matrices. Their products generate the full real algebra \(M_2(\mathbb C)\), including \(iI\). A real-linear map commuting with this algebra is complex linear and scalar. Its skew part is precisely the asserted line.

Next use (U16) on \(U_0\otimes Z_0\), pairing the pure tensor \(u\otimes y\) with \(w\otimes h\) by \(\mathcal T(u,y,w,h)\). Multiplication on this tensor product is isometric by product Haar volume. The resulting operator is
\[
        S=e^{-2\tau}\left(
          \cosh(\tau b_0/2)I-\sinh(\tau b_0/2)\,
                                 C_{a(t)}\otimes C_\theta\right).
\]
Indeed the mixed generator \(HJ_{a(t)}\) acts by \(C_{a(t)}\otimes C_\theta/2\). The tensor product of the two skew structures is a symmetric involution of trace zero. Thus \(b_0=\tau^{-1}\log(\lambda_{\max}(S)/\lambda_{\min}(S))\). The nonscalar part of \(S\) determines the line of \(C_{a(t)}\), since \(Z_0\) is two-dimensional and its skew operators form a single line. Normalize both recovered skew structures to square to \(-I\). Polarization now gives
\[
     \tfrac14\left|\operatorname{tr}(C_z^\top C_{a(t)})\right|
                        =|e_z\cdot a(t)|
                        =\left|\frac{1-t^2}{1+t^2}\right| .
\]
Finally two directions with the same absolute axial component differ by a rotation in \(SO(3)\) preserving the unoriented \(z\)-axis. Such a rotation is induced by an inner automorphism of \(SU(2)\), carrying one cometric in (U7) to the other when \(b_0\) agrees. Conversely a Riemannian isometry preserves the tensor and complete band. This proves the classification. \(\square\)

In particular the obstruction cannot be inferred from the two factor records separately. Their relative position in the observed fourth tensor is decisive in the displayed comparison.

The [finite checks](universal_max_checks.py) verified the rank recursion through depth 100, 240 second-order branch coefficients and the two-pencil residue ranks through integer spin ten, the two commutant dimensions in U4 and five exact mixed-angle recoveries. These are algebraic diagnostics. The uniform expansion theorem and the unbounded set of quotient dimensions use the proofs above.
