# Heat-rational rank on every separating boundary

28 December 2026. Fix the full signed basis phases on a flat \(d\)-torus and the compact multiplier errors on the whole reached space as in [KF](../dimensions_20261227/kernel_freedom.md). This gives a further necessary condition on graph cuts for **arbitrary** comparisons, without a constraint on the monomial presentation of their rows. It concerns the rank of the Fourier data carried by individual separators, as well as the number of sites. The growth exponent obtained by summing the cuts agrees with KF.

## 1. Simultaneous independence on all cuts about one root

Write \(P\) for the reversible step and \(h_y\) for the site rows normalized as evaluations, so
\[
       U h_y=\sum_z P(y,z)h_z,\qquad U(p)=e^{-Q(p)}.
\]
Use \(X^w(p)=e^{2D(p,w)}\) and \(T_v h(p)=h(p-v)\) as in KF. Assume uniformly bounded degree. For a finite vertex set \(S\) write \(\partial S\) for its **external** boundary, the vertices outside \(S\) adjacent to some vertex of \(S\). Put
\[
        N_t=(2d+6)t+1,\qquad
        J_t=(2t^2+1)^d\#\{v\in\mathbb Z^d:|v|_1\le t\}.
\]

**Theorem CB.** For each integer \(R\ge1\), with the root \(x\) chosen outside any prescribed finite set, one can arrange the following simultaneously for every integer \(1\le t\le R\) and every finite \(S\) with
\[
                        B_{N_t}(x)\subseteq S\subseteq B_{N_R}(x).
\]
At least \(J_t\) rows on \(\partial S\) are linearly independent over \(\mathbb C\). More strongly, given any prescribed finite integer \(L\ge0\), the root can be chosen so that at least \(J_t\) rows there have **jointly independent heat powers** \(U^j h_y\), \(0\le j\le L\). In particular the same choice of root forces at least \(J_t\) vertices on every such cut, including highly nonradial ones. The bound has leading order \( (4^d/d!)t^{3d}\).

**Proof.** Let \(M\) be a uniform upper bound on the size of any \(N_R+1\) ball, finite by degree. Choose \(x\) by KF with all the distinct monomials
\[
                U^j X^w T_v h_x,\qquad
      0\le j\le N_R+(L+2)M,\quad
           \|w\|_\infty\le N_R R+R^2,\quad |v|_1\le R
 \tag{CB1}
\]
independent. The point that the bound is chosen before \(S\) is important. For any \(t\) the forward words of KF Section 1 at fixed length \(N_t\) with varying endpoints and zero-endpoint displacement sums give \(J_t\) vectors
\[
             f_i=U^{N_t}X^{w_i}T_{v_i}h_x
                     =\sum_{y\in S} a_{iy}h_y .
 \tag{CB2}
\]
Here all pairs \((v_i,w_i)\) are distinct, \(w_i=N_t v_i-w_i'\) with \(\|w'_i\|_\infty\le t^2\), and the formula is up to nonzero scalars absorbed in the \(a_{iy}\). Use the \(t\) idle insertions at the start to obtain the fixed length. Subsequent arguments only use the simultaneous validity of (CB1) and (CB2).

Choose a maximal list \(z_1,\ldots,z_b\) among the boundary vertices with jointly independent powers through \(L\). If \(b<J_t\), every remaining vertex \(z\) has a relation
\[
            d_z(U)h_z=\sum_{a=1}^b p_{za}(U) h_{z_a},\qquad
                   d_z\ne0,\quad \deg d_z,\deg p_{za}\le L .
\]
This follows from maximality and the independence on the chosen list. For a chosen vertex use \(d_z=1\) and the corresponding coordinate vector for \(p_z\). With no chosen vertices only the left-hand expression occurs. Use the polynomial matrices in one formal variable \(Z\)
\[
       \widetilde D(Z)=\begin{pmatrix}
             ZI-P_{SS}& -P_{S\partial}\\
               0       &\operatorname{diag}(d_z(Z))
       \end{pmatrix},
       \qquad
       C(Z)=\binom{0}{(p_{za}(Z))_{z,a}} .
\]
The scalar heat equations and the individual boundary relations give
\[
              \widetilde D(U)\binom{h_S}{h_\partial}
                          =C(U)h_{\rm sel}.
\]
This is a polynomial identity acting coordinatewise in the Fourier variable. We never divide at an actual spectral value. Let \(A\) denote the matrix of the rows \(a_i\) in (CB2), extended by zeros on the boundary. Over the rational function field solve
\[
          \widetilde D(Z)^{\mathsf T} c-A^{\mathsf T} u=0,
                   \qquad C(Z)^{\mathsf T} c=0 .
 \tag{CB3}
\]
There are \(|S|+|\partial S|+J_t\) unknowns and only \(|S|+|\partial S|+b\) equations. The square block \(\widetilde D\) is invertible over the field, so every nonzero solution has \(u\ne0\). Taking a maximal nonzero minor and adjoining one more column gives a nonzero polynomial solution with all degrees bounded by
\[
                |S|+L|\partial S|\le (L+1)M .
\]
Indeed each interior column of \(c\) in the combined system has degree at most one, each boundary column at most \(L\), and each \(u\)-column has degree zero. These column bounds add in every minor. Substituting \(Z=U\) in the cleared polynomial equalities gives \(\sum_i u_i(U)f_i=0\), contradicting (CB1). This also covers the empty boundary with no boundary equations. Thus \(b\ge J_t\) simultaneously for all stated cuts. \(\square\)

## 2. Consequences for critical geometry

For the same projected row system, the preceding proof applies to every single-root family whose prescribed monomial independence holds up to the finite bound (CB1). In particular uniformity of the \(N_R+1\) ball counts can be replaced by any upper bound available at a root where these finite tests are known. The proof is insensitive to coefficients of the stencil and to the sizes of transition probabilities.

At the critical dimension \(n=3d+1\), all the concentric shells of radii between \(N_t+1\) and \(N_R+1\) have at least \(J_t\) sites with jointly independent heat powers through the originally prescribed \(L\). Thus at each of these radii there are at least \(J_t\) different sites each carrying at least \(L+1\) distinct energies. This follows since \(L+1\) powers on an individual row are independent only when it has that many nonzero energy projections. Taking \(t=\lfloor R/2\rfloor\) for \(R\ge2\) gives a positive fraction of the entire outer ball in such sites, by summing over disjoint shells and using Euclidean packing. The fraction depends on \(d\), separation and jump bounds, and is independent of the arbitrarily prescribed \(L\). The root may depend on \(L,R\). No general lower bound on the magnitudes of these spectral components is asserted.

Moreover every vertex separator between the inner ball \(B_{N_t}(x)\) and the exterior of \(B_{N_R}(x)\), lying in the intervening annulus and disjoint from the inner ball, has to carry these \(J_t\) jointly independent heat chains. Take \(S\) to be the set reachable from the inner ball after removing the separator. Its exterior boundary lies in the separator. A separator of smaller row rank is therefore impossible even if its raw cardinality is large. The finite graph version of the vertex-disjoint path theorem also gives \(J_t\) disjoint crossings with endpoints allowed to repeat in the two boundary regions. For that last conclusion collapse the inner ball to a source and the exterior to a terminal, or use the direct finite cut version after retaining one exterior layer.

This necessary condition concerns every site realization without an assumed decomposition into formal state columns. It strengthens the geometry forced by the volume count, while retaining the same exponent. It does not imply the monomial support condition of [CL](compact_sharp_loci.md) and therefore does not close the unrestricted interval \(3d+1\) through \(3d+3\).
## 3. Simultaneous testing by every bounded-length word polynomial

There is a stronger version of CB. Fix any positive integer \(l\). Allow as a test operator \(A\) **any** complex linear combination of words of length at most \(l\) in \(U,T_\nu U\) whose expansion has a nonzero term of positive time degree \(b\), after collecting identical monomials. Write
\[
         \partial_l S=\{z\notin S:\operatorname{dist}(z,S)\le l\}.
\]
A common choice of root works for all these \(A\) simultaneously, with \(J_t\) rows on \(\partial_l S\) having jointly independent powers \(A^j h_y\), \(0\le j\le L\), for each choice of \(A\). The selected rows can depend on \(A\). In particular the assertion is not limited to a family with any lower bounds on amplitudes or spacings in the coefficients of \(A\).

To prove this, (CTF1) in the full phase setting supplies an ordinary scalar matrix \(P_A\) of propagation at most \(l\) with
\[
                         A h_y=\sum_z P_A(y,z)h_z .
\]
The argument did not use symmetry of the local matrix in (CB3). Use \(P_A\) in its place and \(A\) in place of \(U\), enlarging the common bound \(M\) to cover \(N_R+l\) balls. The matrix of the \(f_i\)'s in (CB2) can be denoted by \(B\) to avoid conflict. All polynomial identities in the single variable remain valid under substitution. If the boundary rank assertion fails this gives
\[
                         \sum_i u_i(A) f_i=0
\]
for polynomials of degree at most \((L+1)M\), not all zero.

This is a nontrivial formal monomial combination applied to the root. Indeed let \(b_0>0\) be the largest time degree in \(A\), and \(j_0\) the highest polynomial degree with some nonzero coefficient among the \(u_i\). The terms of time degree \(N_t+j_0 b_0\) are the product of the \(j_0\)-th power of the top homogeneous part of \(A\) with a nonzero linear combination of the distinct monomials of (CB2). The twisted monomial algebra has no zero divisors. Order \((b,v,w)\) lexicographically as in CE, a two-sided invariant order, and compare the unique leading product. All possible monomials fit in a common finite set, since their word lengths are at most \(N_R+l(L+1)M\). KF can therefore enforce independence at the root for this one finite set before any operator or separator is selected. This proves the asserted uniformity.

For example, taking \(l=1\) shows that every nonzero combination of the letter operations, with an optional scalar identity added, must admit these long independent boundary chains. Mere cardinality bounds on the angular or energy supports cannot be substituted for this stronger algebraic requirement.
