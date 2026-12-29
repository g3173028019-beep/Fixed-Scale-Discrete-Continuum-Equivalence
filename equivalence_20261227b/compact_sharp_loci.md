# A central-line obstruction to fitting the compact comparison below \(3d+3\)

28 December 2026. This is a structural lower bound for the remaining two possible dimensions in [CR](compact_reservoirs.md). It allows unboundedly many formal labels at a site, with arbitrary linear combinations and no localization assumption on the sites serving a label. It excludes, in particular, every bounded family of graphs of polynomial central coordinates over the other label coordinates. A support can contain a full lattice of the other coordinates at each site. The bound does not settle arbitrary realizations, because a general row can have much richer support.

## 1. Setup and conclusion

Use the convention of [CE](compact_equality.md), with integer group
\[
    (b,v,w)(b',v',w')=(b+b',v+v',w+w'+b'v),\qquad
       b\in\mathbb Z,\quad v,w\in\mathbb Z^d .
\]
Write \(\Gamma\) for this group and \(Z=\{(0,0,w)\}\) for its center. The horizontal coordinates are \((b,v)\). Products by the letters \(s_\nu=(1,\nu,\nu)\), \(\nu=0,\pm e_i\), are on the left. Write \(m=3d+1\).

On an \(a\)-separated set of sites in \(\mathbb R^n\), with reversible probability kernel \(P\), positive stationary masses, jumps at most \(J\) and phase labels \(D_\nu\) as in CE Section 7, take any nonzero complex arrays \(u_g(y)\) with
\[
            P D_\nu u_{s_\nu g}=c_{\nu,g}u_g,\qquad
                  c_{\nu,g}\ne0 .
 \tag{CL1}
\]
The statement is pointwise, and no size bounds on coefficients of the arrays are needed. Set \(S_y=\{g:u_g(y)\ne0\}\). Right translation of the label argument changes the scalars but preserves (CL1). The anti-isomorphism of [DC2](stencil_columns.md) converts these conventions into its right-letter conventions. We use DC2 only in its finite-radius form. If \(n\le m+1\), for any prescribed \(C\) a nonzero seed at any label forces more than \(C\) occupied labels in a bounded right-invariant group ball about that seed at some site in a bounded physical ball. Both radii may depend on \(C,a,J,d\), but not on the seed or its coefficient. In smaller dimensions one appends zero coordinates.

**Theorem CL.** Suppose \(n\le3d+2\). There must be a highest-dimensional algebraic component of the row supports invariant under translation by a nonzero *integer central vector*. In fact every maximal-dimensional component in the uniform sense of Section 2 has this property. The closure is taken in the label coordinates \(b,v,w\), not the original Fourier frequencies. Neither an arithmetic progression of actual occupied labels nor a bound on the diameters of their physical representatives is asserted.

In particular suppose there is a fixed integer \(K\) such that for every site \(y\) each central coordinate \(w_i\) of each occupied label satisfies a monic equation
\[
       w_i^{\,e_i}+\sum_{j<e_i}P_{ij,y}(b,v) w_i^j=0,
          \qquad 1\le e_i\le K,\quad \deg P_{ij,y}\le K .
 \tag{CL2}
\]
Then \(n\ge3d+3\). There are no bounds on the sizes of the real or complex coefficients. A union of a bounded number of polynomial graphs
\[
                    w=\Phi_{a,y}(b,v)
\]
of bounded degrees is covered by (CL2) by multiplying the coordinate factors. This includes arbitrary finite or infinite subsets of the graphs. For instance the prescription \(w=bv+\zeta\) permits arbitrarily many time powers in a single translated class \(T_v X^\zeta U^b\), with \(v\) arbitrary. A bounded number of fixed \(\zeta\)'s at each site, even varying by site, is excluded. For the four-torus this gives lower bound 15 under (CL2), including both 13 and 14 in the obstruction.

## 2. Uniform top-dimensional components

We give the precise meaning and the proof. Fixed-site Zariski closures over \(\mathbb C\) alone do not suffice, since supports may be finite with unbounded cardinality. The following formulation keeps track of uniform degrees. It works for one array or any sequence of arrays with common \(a,J,d,n\), allowing different site sets. For a fixed array, all choices of sites in the argument may come from that array alone.

Work over the ultrapower field \(\mathbb F\) of \(\mathbb C\) for a nonprincipal ultrafilter on the positive integers. A row sequence \(y=[y_i]\) has an ideal \(\mathfrak a_y\subset\mathbb F[b,v,w]\). A polynomial lies in the ideal if its representatives vanish on \(S_{y_i}\) on an ultrafilter-large set. Its degree is an ordinary finite integer. This is a radical ideal by pointwise multiplication. Empty sets have the unit ideal. For arbitrary choices of subsets of \(S_{y_i}\) we use the same convention. Under a fixed affine translation of the coordinates the ideal transforms by inverse substitution on the translated set. This includes every fixed left group translation.

Let \(t\) be the maximum size of a subset of the \(1+2d\) coordinate variables whose monomials through arbitrarily large degree are independent on single row supports, allowing the row to depend on the degree. In a sequence of systems, require this independence for each fixed degree on an ultrafilter-large set of systems, choosing sites there. Taking one fixed nonzero system repeatedly suffices for Theorem CL. If \(t=0\), the empty set of variables still contributes the constant one on a nonempty row. For any chosen subset of \(t+1\) variables there is a uniform finite degree bound for dependence. Take the maximum over the finitely many choices. Conversely one row sequence has an independent \(t\)-subset over \(\mathbb F\): take increasingly many successful degree tests by diagonal choice, or for a sequence of systems use the largest successful bound up to the sequence index. This tends to infinity along the ultrafilter. A dependence over the field would contradict a fixed one of these tests.

Call a prime above \(\mathfrak a_y\) a top prime if its quotient has transcendence degree \(t\) over \(\mathbb F\). At least one top prime exists. The number of such primes per row is bounded by a single finite constant \(C\), and none contains a smaller prime above that same row ideal. These are the commutative facts in [KM Section 2](../dimensions_20261227/kernel_mixed.md), here in a polynomial ring without inverses. To verify them, for a candidate independent \(t\)-subset \(B\) invert all nonzero polynomials in \(B\). The quotient by \(\mathfrak a_y\) becomes zero or a finite algebra over \(\mathbb F(B)\) of uniformly bounded dimension. Indeed each other variable has a nonzero polynomial over that field of uniformly bounded degree by dependence on that variable together with \(B\). Representatives of a relation may be normalized at one nonzero coefficient using the finite list of monomials. When \(B\) is independent, any such relation must actually involve the extra variable, and its leading coefficient is invertible after localization. The monomial degree bounds in the remaining variables give the dimension bound. An independent \(B\) gives a nonzero localization, which has a maximal ideal. Every prime has a transcendence basis among the coordinate variables. The finite-dimensional algebras have only maximal primes, and their numbers are bounded by their dimensions by the Chinese remainder theorem. Taking the union over all \(B\) gives \(C\). A smaller prime below a top prime would preserve the same independent subset and contradict maximality in that localization.

This also proves the finite partition rule we need. If one row support is partitioned in each system into a uniformly bounded number of subsets, the product of the corresponding subset ideals lies in the row ideal. Thus any top prime of that row contains the ideal of at least one such subset. The rule also holds for a finite cover.

## 3. The geometric contradiction

Fix a top prime \(\mathfrak p\) of a row sequence \(y=[y_i]\). Let
\[
                H=\{h\in\Gamma:h\mathfrak p=\mathfrak p\},
\]
with action by left translation of the underlying coordinates. Suppose \(H\cap Z=\{1\}\). Then its horizontal projection is injective, because the quotient of two elements with equal horizontal projections is central.

Let \(B_*\subset\Gamma\) be the fixed finite ball supplied by DC2 for the bound \(C\) above. We first claim there is a **forward word** \(l\) such that
\[
      l^{-1} g_j^{-1}g_i l\notin H
                 \quad\text{for all distinct }g_i,g_j\in B_* .
 \tag{CL3}
\]
Indeed for a nonidentity central difference this is immediate. For a difference \(g=(b,v,w)\) with \((b,v)\ne0\), the conjugate by \(l=(a,z,t')\) has horizontal projection \((b,v)\) and central coordinate
\[
                        w+a v-bz .
\]
At most one central coordinate can give membership in \(H\) at that projection. The forbidden horizontal parameters therefore lie on a proper real affine subspace of \(\mathbb R^{1+d}\), since the map \((a,z)\mapsto av-bz\) is nonzero. A finite union of such subspaces cannot contain the available integer cone \(a\ge |z|_1\). For example, take an integer direction inside its open cone avoiding the finitely many proper linear subspaces parallel to those affine sets, then take a large positive multiple. Every such pair \((a,z)\) is attained by an \(a\)-letter forward word by using signed unit increments and padding by zero increments. This proves (CL3).

For each system and each \(h\in S_{y_i}\), equation (CL1) permits following the fixed word \(l\) from \(y_i\) to some site carrying \(lh\). This follows one letter at a time since the output coefficient is nonzero. Apply DC2 with that label as origin. There is a site \(z_i(h)\) in a uniformly bounded physical neighborhood of \(y_i\) whose support contains
\[
                     g_1 l h,\ldots,g_{C+1} l h
\]
for distinct \(g_1,\ldots,g_{C+1}\in B_*\). The physical radius is bounded by the jump cost of the fixed word plus the radius supplied by DC2. Although these constants can be large, none depends on \(h\) or on the system index. Packing gives a bounded number of possible sites in each system. Enumerate those sites locally, and partition the row support by a witness site number and the ordered tuple of labels \(g_j\). This is a uniformly finite partition. By the finite partition rule some single branch has subset ideal contained in \(\mathfrak p\). Its site numbers give a single row sequence \(z=[z_i]\), choosing arbitrary sites on the irrelevant exceptional indices.

It follows that
\[
                   \mathfrak a_z\subseteq g_j l\,\mathfrak p
                           \qquad(1\le j\le C+1).
\]
Indeed every vanishing polynomial on \(S_{z_i}\) pulls back to a vanishing polynomial on the selected subset of the original support under each of those translations. Each translated prime still has transcendence degree \(t\). They are distinct by (CL3). This contradicts the uniform bound of \(C\) top primes at a row. Hence \(H\cap Z\) is nontrivial.

Choose \(0\ne u\in\mathbb Z^d\) with \((0,0,u)\in H\). Every polynomial \(P\in\mathfrak p\) satisfies \(P(b,v,w+j u)=0\) modulo \(\mathfrak p\) for every integer \(j\). As a polynomial in \(j\) over the fraction field of the quotient this is identically zero. Thus the entire central line direction \(u\) preserves the algebraic component. In particular (CL2) is impossible. In the ultrapower pass to a fixed tuple of degrees \(e_i\) among the finitely many choices. For an index with \(u_i\ne0\), the coefficient of \(j^{e_i}\) in the translated monic equation is \(u_i^{e_i}\ne0\), a contradiction. This proves CL. \(\square\)

## 4. Application to mixed time powers inside a coefficient row

The formulation (CL2) concerns support only. It has a direct application to an abstract presentation of physical rows for which different time powers, angular endpoint shifts and central weights can all be mixed at one site. Let \(\mathscr A\) be the twisted monomial algebra over \(\mathbb C\) with basis
\[
       A_{b,v,w}=U^b X^w T_v,\qquad
       U(p)=e^{-Q(p)},\quad X^w(p)=e^{2D(p,w)} .
\]
Here \(Q(p)=D(p,p)\) already incorporates the positive heat time. The group law is that of Section 1, with nonzero scalar factors. The measured row operation is
\[
       T_\nu U=e^{-Q(\nu)} A_{s_\nu}.
\]
Suppose a nonzero homomorphism of the corresponding left modules sends the family of evaluation rows to Laurent polynomials \(a_y\in\mathscr A\), with at most \(K\) central graphs of bounded degree as above per polynomial. A common right multiplier of all rows, if necessary to obtain Laurent polynomials, commutes with left propagation for this purpose. The word identities on the row family give
\[
         \sum_z P(y,z)D_\nu(z) a_z=(T_\nu U)a_y .
\]
Comparing monomial coefficients gives (CL1) with
\[
                  c_{\nu,g}=\exp\big(-(b+1)Q(\nu)-2D(\nu,w)\big).
 \tag{CL4}
\]
The conclusion \(n\ge3d+3\) holds for every such presentation. Equivalently one can start with scalar arrays (CE3) directly, without a homomorphism, whenever the stated support condition is known. For a packet \(T_v X^\zeta F(U)\) with arbitrarily many time powers in the Laurent polynomial \(F\), all labels have \(w=bv+\zeta\), up to nonzero scalar changes. The bound now allows arbitrarily many \(v\)'s per site if the offsets are given by one of a bounded number of bounded-degree polynomials in \((b,v)\). The previous uniformly bounded-label hypothesis of DC2 alone does not apply to these presentations.

This gives a precise difficulty for attempting to remove the extra depth coordinate in the upper construction. Arbitrarily long rows of mixed time powers with their independent central coordinate fixed, even in the right-normal ordering, still cannot reach \(3d+2\). An actual model would have to evade this entire family of coefficient descriptions. The algebraic closure obtained from compact defects in KF gives finite lists of independent translates at selected roots. It supplies no homomorphism with the extra central support bounds imposed here.

## 5. Sharpness for the coefficient equations

The lower bound \(3d+3\) in CL is exact for (CL1)–(CL2) even with the genuine torus factors (CL4), a reversible stochastic step with holding and a common positive floor, and diagonal labels of modulus one. This statement is **only for the coefficient equations**. The arrays constructed below are pointwise solutions without a Parseval or reached-isometry assertion.

Use the integer placement of [CI](compact_immersion.md) for \(g\in\Gamma\), taking \(b,v\) and the \(2d+1\) central encoding coordinates of that lemma. Its bounded jumps are for right multiplication. Apply it to the inverse \(g^{-1}\) to make all specified left steps bounded. Append one nonnegative depth coordinate \(\ell\) to obtain an injection of \(\mathbb N_0\times\Gamma\) in \(\mathbb Z^{3d+3}\) taking the edges
\[
            (\ell,g)\ \longleftrightarrow\ (\ell+1,s_\nu g),
       \qquad
            (\ell,s_\nu g)\ \longleftrightarrow\ (\ell+1,g)
\]
to bounded jumps. This edge list has uniformly bounded degree.

### Normalizing the scalar factors

For any small \(\delta>0\) there are \(q_g>0\) with
\[
           0<\kappa_{\nu,g}=c_{\nu,g}q_g/q_{s_\nu g}\le\delta
                         \quad\text{for every }g,\nu .
\]
Indeed let \(\log q_g=A b^3+B b\|w\|+C b\) with the Euclidean norm. Under \(s_\nu\) we have \(b\mapsto b+1\), \(w\mapsto w+(b+1)\nu\). The increment of \(b\|w\|\) is at least \(\|w\|-(b+1)^2\) by the reverse triangle inequality, including negative \(b\). The increment of \(b^3\) is \(3b^2+3b+1\). First choose \(B\) to dominate the coefficient of \(\|w\|\) in \(\log c_{\nu,g}\), then \(3A>B\), and finally \(C\) large enough to dominate the remaining bounded maximum of a concave quadratic plus a linear absolute-value term and \(\log(1/\delta)\). This proves the claim with every weight finite.

### A signed symmetric calculation

Write \(N=2d+1\), and enumerate the roots of unity by \(j=0,\ldots,N-1\). Let \(d_\nu\) be the columns with entries \(e^{2\pi i j l(\nu)/N}\), where \(l(0)=0\) and \(l(\pm e_i)=\pm i\) with \(i\) denoting the positive integer index. These columns form an orthogonal basis of \(\mathbb C^N\), each of squared norm \(N\). Set \(d_0=\mathbf1\) and
\[
                  M_\nu=\mathbf1 d_\nu^*/N .
\]
Thus \(M_\nu d_{\nu'}=\mathbf1\,\mathbf1_{\nu=\nu'}\), and \(\|M_\nu\|=1\).

At each depth and label use a complex channel space \(\mathbb C^N\). Fix \(\rho>1\). For the ordered label pair \(g,h=s_\nu g\), put the block \(X_\ell\) from the column at \((\ell+1,h)\) to the row at \((\ell,g)\), and put \(Y_\ell\) from the column at \((\ell+1,g)\) to the row at \((\ell,h)\). Include their adjoints. Use \(X_{-1}=Y_{-1}=0\) and define recursively
\[
       X_\ell=\rho^{-1}\kappa_{\nu,g}M_\nu-\rho^{-2}Y_{\ell-1}^*,
         \qquad Y_\ell=-\rho^{-2}X_{\ell-1}^* .
 \tag{CL5}
\]
All blocks have norm at most \(\delta/(\rho(1-\rho^{-4}))\). The two sums in the rows of \(g\) and of \(h\), applied to columns of the other label with depth dependence \(\rho^\ell\), are
\[
 \begin{split}
    \rho^{\ell+1}X_\ell+\rho^{\ell-1}Y_{\ell-1}^*
          &=\rho^\ell\kappa_{\nu,g} M_\nu,\\
    \rho^{\ell+1}Y_\ell+\rho^{\ell-1}X_{\ell-1}^*&=0.
 \end{split}
\]
Summing over all pairs gives a Hermitian finite-propagation matrix \(S\) with norm \(O_d(\delta)\) for fixed \(\rho\). For every label \(g\) take the vector \(u_g\) supported at the channels of \((\ell,g)\), with value \(q_g\rho^\ell\mathbf1\) there. Let \(D_\nu\) act diagonally with entries \(d_\nu\) on each channel. Then
\[
                 S D_\nu u_{s_\nu g}=c_{\nu,g}u_g .
\]
Indeed a row at a possible different predecessor of \(s_\nu g\) contributes zero by orthogonality of the \(d_\nu\)'s. Every forward descendant contributes zero by the second cancellation in (CL5). These are pointwise equalities on vectors not required to lie in the counting Hilbert space.

### A reversible probability realization of these arrays

Take all locations in \(\mathbb Z^{3d+3}\), including unused ones. Give them geometric product probability \(\mu(y)\propto 16^{-|y|_1}\) and let \(B\) be a fixed sufficiently large power of the product nearest-neighbor reversible walk of [D Section 4](../dimensions_20261227/duality_max.md) so that every required spatial pair has positive baseline entry with a common floor, also in counting coordinates. Write \(S\) in its usual real representation by \(2N\)-dimensional blocks and zero outside the prescribed locations. In the complexification the map \(u\mapsto(u,-iu)/\sqrt2\) intertwines the original complex matrices with their real representations. Repeat each phase tuple on the two halves.

At each location take \(2N\) equally probable indices and an independent equally probable sign. Use centered orthonormal channels \(Z_j=\sqrt{2N}\,\mathrm{sign}\,\mathbf1_{\{\mathrm{index}=j\}}\). Define the labels \(D_\nu\) on sites by the corresponding repeated phase tuple, independently of the sign. Let \(P\) act by \(B\) on conditional means, by the real representation of \(S\) on normalized counting-coordinate channels and by zero on the remaining directions. This is self-adjoint, fixes constants and has a bounded jump range. After division by the baseline probability times the destination conditional mass, the relative correction is \(Z(y)^* S(y,y')Z(y')/\widehat B_{yy'}\), where \(\widehat B\) is the counting version of \(B\) and channel values refer to the chosen outcomes. It is uniformly \(O_d(\delta)\), with a constant also depending on the fixed placement and walk. Choose \(\delta\) small before choosing \(q_g\). Thus \(P\) is a reversible stochastic step with a common holding floor and a common floor on its positive entries.

Represent each channel vector by its value against \(Z\) divided by \(\sqrt{\mu(y)}\). Site multiplication by \(D_\nu\) then induces the required diagonal action on the channels and keeps these components conditionally centered. This proves (CL1) for the new site arrays by the signed calculation. At each site at most one group label occurs. The finitely many outcomes per location are placed in a fixed replicated lattice cell to give any required positive spacing, as in CR. This proves sharpness for the stated coefficient problem. The finite-valued phase alphabet, in particular, cannot implement the compact-error torus comparison on the entire reached space. No stronger assertion for this example is used.

## 6. A uniform finite test and rational right-hand heat coefficients

**Uniform version.** Fix \(a,J,d,K\). There is an integer \(R_*\) such that for any arrays as in (CL1) on a separated set in dimension at most \(3d+2\), with \(u_1(x)\ne0\), some \(y\in B_{R_*}(x)\) fails (CL2) already on its occupied labels in the right-invariant group ball of radius \(R_*\). Here \(B_{R_*}(x)\) is a graph ball in the physical support, and the coefficients of the proposed equations may depend on the system, row and test radius.

Suppose otherwise and take counterexamples with \(R_i\to\infty\). Retain as sites sequences \(y=[y_i]\) at bounded graph distance from the root on an ultrafilter-large set, with two sequences identified when they agree there. In this pointed set every ball of fixed radius has bounded cardinality, since the original graph has a uniform degree bound. Define the ordinary-label supports
\[
             S_y^\infty=\{g\in\Gamma:u_g^{(i)}(y_i)\ne0
                                    \text{ on an ultrafilter-large set}\}.
\]
The root supports the identity. On \(S_y^\infty\) the equations (CL2) hold with coefficients in \(\mathbb F\), choosing the degrees from the finitely many possibilities and taking the ultraproduct of the coefficients. Indeed each label under consideration has fixed finite group distance.

The proof of CL uses the arrays solely through the following two support properties. A seed has a one-step successor for each forward letter, and for every fixed \(C\) it has a witness of more than \(C\) distinct nearby labels at a site within a bounded graph distance. Both pass to \(S_y^\infty\). For the second, the DC2 witness is in the root component inside a fixed physical ball, so packing gives a uniform finite graph-distance bound. The relative labels are from a fixed finite list. Applying the finite witness separately in each original system and restricting to an ultrafilter-large set of indices gives the assertion for every fixed seed of the pointed set. The first property is even more direct.

Now repeat Sections 2–3 on this family of \(S_y^\infty\), using a further ultrapower of \(\mathbb F\) for the row sequences. The algebraic proof works in characteristic zero, and the two support properties replace all uses of the original stochastic equations. The uniform bounded cardinality of fixed graph neighborhoods suffices for the finite partition. The monic equations give the same contradiction. This proves the uniform version. The reasoning also works when the input arrays are over an ordered real-closed extension and its complexification, provided the two finite support properties come from ordinary systems or are proved directly.

**Right coefficient spaces.** The consequence for powers of time extends beyond finite Laurent polynomials. Let a module map of the row family take values in the twisted monomial division ring of [KF Section 2](../dimensions_20261227/kernel_freedom.md), with every image of the form
\[
             a_y=\sum_{v,\zeta} T_v X^\zeta f_{y,v,\zeta}(U),
           \qquad f_{y,v,\zeta}\in\mathbb C(U)
 \tag{CL6}
\]
where the sum is finite at each row. No degree bound, common denominator or bound on the number of distinct \(v\)'s is imposed. Suppose that for each row all occurring pairs \((v,\zeta)\) lie on a uniformly bounded number of graphs \(\zeta=P_y(v)\) of uniformly bounded polynomial degrees. If the map is nonzero then \(n\ge3d+3\).

Indeed (CL6) is a direct sum as a right vector space over \(\mathbb C(U)\). Multiply any proposed finite dependence by a common right denominator to reduce to the monomial basis of KF. Every \(A_g^{-1}a_y\) has the same finite-sum form by left multiplication. Take the coefficient at \((v,\zeta)=(0,0)\), then a linear functional of the rational coefficient, for instance a coefficient of its Laurent expansion at zero. Choose it to make one test nonzero, which is possible after translating any nonzero entry to that class. The array formed by these tests on \(A_g^{-1}a_y\) obeys (CL1) exactly as in Section 4. A term \(T_vX^\zeta f(U)\) can contribute only at labels with
\[
                       w=bv+\zeta
\]
and that same \(v\). This is because \(A_{b,v,w}\) differs from \(T_v X^{w-bv}U^b\) by a nonzero scalar. Thus (CL2) holds on the tested labels. Applying CL proves the assertion. The result concerns row representations with the additional structural restriction in (CL6). The existence of a division-ring localization does not ensure that restriction.
## 7. Finite diagnostics

The [integer and matrix checks](compact_sharp_checks.py) verify 8,092 instances of the central conjugation and right-normal coordinate updates in dimensions \(1,2,4,7\), and 100 layers of the two coefficient recurrences with exact rational scalars. The discrete phase selector and its real representation had maximum absolute residual below \(10^{-15}\). The tests do not establish the uniform-degree argument, the pointed-limit inference or existence of a reached isometry.
