# Rank one at arbitrary ambient dimension

## 1. Criterion and exact minimum

Use the all-order problem of [H](lead_horizontal.md), a closed connected smooth probability-volume manifold \(X\), nonnegative Laplacian \(L\) and nonconstant complete finite band with real centered eigenletters \(f_1,\ldots,f_m\), of energies \(\lambda_i>0\). Assume the maximum differential rank of the observed gradient algebra \(\mathcal A\) is one. There may be singular points. No global parametrization, regularity of the critical fibers or symmetry group is assumed.

Use a fixed infinite time subset of a compact positive interval and one uniform jump bound, or ask for the minimum positive dimension admitting any finite list of rational rank exceeding that dimension. As elsewhere, the exclusion for any **prescribed finite list** of rank \(r\) only applies in dimensions \(n<r\).

The following tests refer entirely to the smooth data. The global condition on regular germs is necessary since smooth eigenfunctions can agree with special functions on just a patch.

**Test A.** There exist \(\omega>0\) and real trigonometric polynomials \(F_i(t)\) with frequencies in \(\omega\mathbb Z\), \(F_1\) nonconstant, realizing the following identity on a dense union of open patches of \(X\). On each patch \(df_1\ne0\) and \(t\) is local unit arclength transverse to its levels, so \(\Gamma(t,t)=1\), \(dt\) is parallel to \(df_1\), and
\[
                          f_i=F_i(t)\qquad(1\le i\le m).            \tag{GR1}
\]
The origin and sign of \(t\) may vary with the patch. This uses only one real parameter, not a dictionary on microscopic sites. There is an equivalent global polynomial test on \(F=(f_i)\) and the matrix \(\Gamma(F,F)\) for each candidate tuple of trigonometric polynomials, given in Section 3.

**Test B.** Put \(z=e^{i\omega t}\), \(D=d/dt=i\omega z\,d/dz\), and write the following rational functions using the tuple in Test A.
\[
        B=-\frac{\lambda_1 F_1+D^2F_1}{DF_1},\qquad
        P=-D^2-BD,\qquad V=\tfrac12 D B+\tfrac14 B^2 .          \tag{GR2}
\]
At every pole of \(B\) on \(\mathbb C^\times\), use \(y=t-t_*\) as the local complex variable. This is well-defined up to the period. Require a simple pole. At each such point require at least one of the following alternatives.

1. Every \(F_i\) is even in \(y\).
2. The coefficient of \(y^{-1}\) in \(B\) is \(2s\) for an integer \(s\ne0\). Put \(l=\max(-s,s-1)\), so the coefficient of \(y^{-2}\) in \(V\) is \(l(l+1)\). In the Laurent expansion of \(V\) the coefficients of \(y^{-1},y^1,y^3,\ldots,y^{2l-1}\) all vanish. In each \(F_i\) the coefficients of \(y^1,y^3,\ldots,y^{2l-1}\) vanish.

For \(l=0\) only the \(y^{-1}\) condition on \(V\) remains. These are finite checks on rational functions and jets once Test A is passed with a specified tuple.

**Theorem GR.** Under the rank-one hypothesis finite dimension is equivalent to Tests A and B. When they pass the minimum is exactly two. A common model on any prescribed compact positive interval exists on the entire lattice in two coordinates, with commuting positive semidefinite reversible steps and the full cutoffs. No assumption of bounded ambient spectral multiplicities is needed.

The proof is organized so that one need not invoke a classification of exceptional orthogonal polynomials, isoparametric functions, or one-dimensional singular metrics. The potential \(V\) is a convenient device for the necessary finite pole tests. We first prove a structural version and then convert it to the tests above.

## 2. Regular transverse coordinates

Here are elementary facts used throughout the proof. A nonzero finite spectral sum cannot vanish on a nonempty open set or even a positive-measure set. At a density point of such a zero set all jets vanish by Taylor expansion in a cone. Polynomial spectral projections and strong unique continuation for individual eigenfunctions give the assertion, as in [V §2](lead_valence.md). Also \(df_1\ne0\) almost everywhere. If \(df_1\) vanished on a set of positive measure, every jet of \(df_1\) would vanish at a density point. The eigenfunction equation with positive energy then forces the zeroth jet of \(f_1\) to vanish there as well.

On a small regular patch, every \(h\in\mathcal A\) is a function of \(f_1\), by rank one. In particular \(\Gamma(f_1,f_1)>0\) is a smooth function of this coordinate. Integrating its inverse square root gives a local \(t\) with unit gradient. Its gradient curves are geodesics since \(\operatorname{Hess}(t)(\nabla t,\cdot)=0\). Locally \(L\) on functions of \(t\) is
\[
                    Lh=-h''-B(t)h',\qquad
                    B(t)=-\frac{\lambda_1 f_1(t)+f_1''(t)}{f_1'(t)} .
\]
In particular the drift is basic on each regular chart, even when \(d=\dim X>1\). In a coordinate \(x=f_1\) the alternative formula
\[
               Lh=\lambda_1 x\,\partial_x h
                            -\Gamma(f_1,f_1)\,\partial_x^2 h        \tag{GR3}
\]
holds. On functions of \(x\), \(\partial_x h=\Gamma(f_1,h)/\Gamma(f_1,f_1)\), so (GR3) preserves fractions from \(\mathcal A\) with denominators powers of \(\Gamma(f_1,f_1)\).

Suppose a finite high-rank comparison exists. The row interpolation argument of [C](../dcet2/lead_cost.md) shows that all differential words in \(L,M_{f_i}\) on the unit have finite spectral support. Write \(\mathcal W\) for their real linear span or its complexification as appropriate. It contains \(\mathcal A\) by double commutators and is invariant under multiplication by its elements. It is the algebraic direct sum of all reached energy spaces. Indeed polynomial projection on each finite energy list gives invariance under all spectral projections and all heats. Its closed span is the reached Hilbert space. Its projection onto any reached finite-dimensional level is surjective by density, as in V §2.

## 3. Necessity of the trigonometric test

On one transverse arc the functions \(F_i(t)=f_i(\gamma(t))\) are finite exponential sums with real frequencies by [H](lead_horizontal.md), since the initial velocity is proportional to a generator gradient. They have a common frequency lattice. Here are details showing why a possibly quasiperiodic tuple reduces to a periodic one.

The same theorem gives transcendence degree one for the observed gradient algebra. We use this conclusion on the observed gradient pair below. Choose a generic real linear combination \(f\) of the letters detecting all their nonzero frequencies, and let \(P\) be its Laurent polynomial on the torus parametrizing a basis of the additive group generated by those frequencies. The corresponding derivation \(D\) acts on a monomial \(X^a\) by multiplication by \(i a\cdot\Omega\), where the basis entries of \(\Omega\) are rationally independent. The frequencies along the chosen arc are faithful on all monomials. Since \(f,\Gamma(f,f)\) are algebraically dependent, \(P,DP\) are algebraically dependent: the second member before taking a square root is \((DP)^2\).

If the frequency group had rank \(b\ge2\), the convex hull of the support of \(P\) in \(\mathbb R^b\) would be full dimensional, centrally symmetric and contain zero in its interior. Choose an edge. Among its support points let \(a\) be an endpoint and \(c\) the next point along the edge. They are linearly independent, as the edge lies in an exposed supporting hyperplane away from zero. The logarithmic Jacobian two-form \(dP\wedge d(DP)\), expanded in \(dX_i/X_i\), has at exponent \(a+c\) a nonzero coefficient proportional to
\[
                P_aP_c\,i(c-a)\cdot\Omega\ (a\wedge c).
\]
Indeed any contributing pair must be on this edge and the two indicated points are the only pair, up to interchange, summing to \(a+c\). This contradicts algebraic dependence by differentiation of a minimal polynomial in characteristic zero. Thus the frequency group is cyclic, giving a common \(\omega>0\).

We next prove **global compatibility of the germs**. Let
\[
       G(z)=(F_i(z),\, DF_i(z)DF_j(z))_{i,j},\qquad
       U=(f_i,\Gamma(f_i,f_j))_{i,j}.
\]
Here the \(F_i\) have become Laurent polynomials and \(G\) lists each letter once and all its paired derivatives. For formal variables \(X,\xi,W\) use
\[
           \mathcal R(X,\xi,W)=
                 \prod_{\zeta:F_1(\zeta)=X}
                                      \xi\cdot(W-G(\zeta)).        \tag{GR4}
\]
Include multiplicities of the roots. Here the symbol X in the formula is a scalar indeterminate. The expression is polynomial in all variables. If \(a\ge1\) is the largest positive exponent of \(F_1\), the equation \(\zeta^a(F_1(\zeta)-X)=0\) has degree \(2a\) with nonzero constant leading and constant terms. Symmetric Laurent polynomials in its roots are polynomial in \(X\), by the ordinary elementary symmetric function theorem and the constant nonzero product of roots.

All coefficients in \(\xi\) of \(\mathcal R(f_1,\xi,U)\) vanish on the open transverse patch where the chosen arc lies. They are in \(\mathcal A\), hence finite spectral sums. They vanish on all \(X\), now using \(X\) also for the manifold. Conversely, for a proposed tuple of real Laurent polynomials with \(F_1\) nonconstant, vanishing of these coefficients everywhere is equivalent to GR1 on a dense union of patches. Necessity follows by continuity. For sufficiency, at each point some root \(\zeta\) gives \(U=G(\zeta)\), since a finite product of linear forms vanishes identically only when one factor does. Away from the finitely many critical values of \(F_1\) and on \(df_1\ne0\), there are finitely many local analytic inverse branches of \(F_1\) in its scalar variable. The closed equality sets for these branches cover the patch, hence the union of their interiors is dense there. On such an interior with a fixed inverse branch, \((df_1/dt)^2=(DF_1(\zeta))^2\). Consequently \(\zeta(t)=c\,e^{\pm i\omega t}\) for a fixed complex nonzero \(c\), by differentiation of \(F_1(\zeta(t))=f_1(t)\). Reality of \(f_1(t)\) on an interval and comparison of the two extreme conjugate coefficients of the real Laurent polynomial \(F_1\) force \(|c|=1\). Translating and possibly reversing \(t\) gives (GR1). Excluded critical values have preimages with empty interior by the positive eigenvalue equation and unique continuation. This proves Test A, as well as a global way of verifying it for a proposed tuple.


## 4. Finite spectral support as a local rational problem

Fix a passing tuple of Test A. Let \(\mathcal W_{\rm rat}\) be the linear span of words in \(P,M_{F_i}\) on \(1\) in \(\mathbb C(z)\). Restriction to any patch of (GR1) identifies the corresponding smooth word span \(\mathcal W\) exactly with this rational space. All patches use the same rational expressions after sign and origin have been chosen. Annihilating a rational function on one open arc annihilates it identically. The smooth word is then zero on the whole manifold by density. No unique continuation is needed for this implication of Test A. In particular \(P F_i=\lambda_i F_i\) as rational identities.

Suppose first every such word has finite \(L\)-spectral support. Every element \(w\in\mathcal W_{\rm rat}\) lies in a finite-dimensional \(P\)-invariant space. The word space contains the algebra \(\mathcal A_{\rm rat}\) generated by the \(F_i\) under sums, products and \(Du\,Dv\), and is stable under multiplication by every element of this algebra by double commutators. At any chosen finite nonzero point of the \(z\)-plane, use the local coordinate \(y=t-t_*\), so \(D=d/dy\). The coefficient \(B\) is holomorphic except possibly at finitely many poles. Analyze one such pole.

**No higher poles.** For a pole of order \(q>1\), an element of nonzero order \(j\) has \(P\)-image of order \(j-q-1\), since \(B D\) strictly dominates. Finite-dimensionality of the iterates forces every nonzero order to be a positive multiple of \(q+1\). In the eigen-equation for \(F_1\), its constant term at the pole cannot vanish, since otherwise its order would strictly decrease. The order of \(F_1-F_1(0)\) in the local coordinate is then \(q+1\) by that equation. But \((DF_1)^2\) has order \(2q\), which is not divisible by \(q+1\). This excludes higher poles.

**A parity dichotomy.** Suppose \(B\) has a simple pole of residue \(\rho\ne0\). If every nonzero element of \(\mathcal A_{\rm rat}\) has even order at this point, then all \(F_i\) are even power series in \(y\). Here is a proof. Take \(f=F_1-F_1(0)\) of order \(2a>0\) and choose an analytic coordinate \(u\) with \(f=u^{2a}\). Extend the even-order condition to the fraction field by subtraction of valuations. For any member \(g\) of the algebra we claim that its analytic expansion in \(u\) has only even coefficients. Consider the cyclic substitutions \(u\mapsto \zeta u\) with \(\zeta^{2a}=1\). The field of formal Laurent series \(\mathbb C((u))\) is a cyclic extension of \(\mathbb C((u^{2a}))\) of degree \(2a\), by grouping Laurent coefficients modulo \(2a\). The intermediate field obtained by adjoining \(g\) to \(\mathbb C((u^{2a}))\) is the fixed field of the subgroup of these substitutions preserving \(g\). If that subgroup failed to contain \(-1\), its order \(a'\) would be odd and \(u^{a'}\) would belong to the intermediate field. Thus \(u^{a'}\) is a polynomial in \(g\) with coefficients Laurent series in \(u^{2a}\), by finite algebraic extension. Truncating those coefficients to sufficiently high order gives an element of the original fraction field with odd order \(a'\), impossible. Thus \(g\) is even in \(u\). Apply this to \((Df)^2=(2a)^2 u^{4a-2}(Du)^2\). It follows that \((Du)^2\), and then \(Du\) with its nonzero constant term, are even functions of \(u\). Integrating \(dy/du\) from zero shows that \(y\) is odd in \(u\), and its inverse is odd too. This proves the claim in \(y\).

If the first alternative in Test B fails, some \(w\in\mathcal A_{\rm rat}\) therefore has odd positive order. For any element of order \(j\), the indicial term is
\[
                 P(w_0 y^j+\cdots)=
                     -j(j-1+\rho)w_0 y^{j-2}+\cdots .             \tag{GR5}
\]
Descending along odd orders must terminate by finite spectral support. Hence \(1-\rho\) is an odd integer and \(\rho=2s\) with \(s\ne0\) integral. Moreover order \(1-2s\) is attained in \(\mathcal W_{\rm rat}\), by iterating on the odd element until reaching that order. Order zero is attained by the unit.

## 5. The resonance at a simple pole

Use the local meromorphic gauge \(G=\exp(\tfrac12\int B\,dy)=y^s g(y)\) with \(g\) analytic and nonvanishing. Conjugation gives
\[
          Q=GPG^{-1}=-D^2+V,\qquad
          V=l(l+1)y^{-2}+\sum_{j\ge-1} v_j y^j,\qquad
                         l=\max(-s,s-1)\ge0 .
\]
The space \(\mathcal T=G\mathcal W_{\rm rat}\) is invariant under \(Q\) and all \(F_i\). All its elements have finite-dimensional \(Q\)-orbits. The indicial roots are \(-l,l+1\), of opposite parity. Thus each nonzero member has order in
\[
            \{-l+2a:a\in\mathbb N_0\}\ \cup\
            \{l+1+2a:a\in\mathbb N_0\},                            \tag{GR6}
\]
since every other order could descend indefinitely. In particular an element of order \(-l\) exists, by the attained orders \(0,1-2s\) before gauging.

There exist infinitely many different \(\lambda\) for which \(\mathcal T\) contains a meromorphic solution of \(Q u=\lambda u\) of order \(-l\). Indeed the full smooth word space is spanned algebraically by reached eigenvectors by polynomial projection, hence so is \(\mathcal T\) in the local equation. Suppose all eigenvalues admitting order \(-l\) were in a finite list. Take \(u_0\in\mathcal T\) of order \(-l\) and any nonconstant \(f\in\mathcal A_{\rm rat}\) vanishing at the pole with positive even order \(2a\), for example \((F_1-F_1(0))^2\). For \(p\ge1\), \(f^p u_0\) has order \(-l+2ap\). Apply \(Q^{ap}\). Each intermediate leading coefficient is nonzero by the indicial roots, so the resulting order is \(-l\). Let \(R\) be a monic polynomial vanishing on the purported finite list. For \(ap\ge\deg R\), the vector
\[
                     Q^{ap-\deg R}R(Q)(f^p u_0)
\]
still has order \(-l\) by the same leading term, since all lower powers contribute higher orders. But its spectral expansion would contain only solutions of order \(l+1\). This contradiction proves the assertion.

Normalize such a solution to \(u=y^{-l}\sum_{j\ge0}a_j y^j\), \(a_0=1\). Its equation below the resonance and at the resonance is
\[
       j(2l+1-j)a_j=\lambda a_{j-2}-
           \sum_{r=-1}^{j-2}v_r a_{j-2-r},\qquad 1\le j\le 2l+1,
                                                             \tag{GR7}
\]
where coefficients with negative index vanish. The right side at \(j=2l+1\) must vanish identically as a polynomial in \(\lambda\), since infinitely many energies occur.

Here is the coefficient argument forcing \(v_{-1},v_1,\ldots,v_{2l-1}=0\). Expand the right side of the resonant equation as paths from index zero to \(2l+1\). A step of size two carries \(\lambda-v_0\). A step of other positive size \(j\) carries \(-v_{j-2}\). Divide at each intermediate index \(a\) by \(a(2l+1-a)>0\). If the smallest nonzero odd step had size \(2h+1\), the highest possible power of \(\lambda\) would be \(l-h\). Its coefficient is \(-v_{2h-1}\) times a positive sum of reciprocal denominators, from exactly one such odd step and the remaining steps of size two. This is impossible. The argument also covers \(l=0\), where just the step of size one is tested.

It follows from (GR7) that every eigenvector of order \(-l\) has no odd coefficients through \(2l-1\) after factoring \(y^{-l}\). Every other eigenvector starts at \(l+1\). Thus
\[
                \mathcal T\ \subset\
            \mathcal J_l=y^{-l}\{a(y)\text{ analytic}:
                                 a_1=a_3=\cdots=a_{2l-1}=0\}.   \tag{GR8}
\]
Since each \(F_i\) preserves \(\mathcal T\), multiplying a vector with leading order \(-l\) shows that the identical odd-jet conditions hold on each \(F_i\). This proves the necessity of Test B.


## 6. Sufficiency of the local tests

Suppose Tests A and B pass. At a pole of the first kind all letters are even, and the formula (GR2) makes \(B\) odd there. The simple pole condition then ensures that \(P\) maps even analytic germs to even analytic germs. All words stay holomorphic there.

At a pole of the second kind the space \(\mathcal J_l\) in (GR8) is invariant under \(Q\) and all \(F_i\). For \(Q\), on a monomial \(y^{-l+j}\) the indicial term is \(j(2l+1-j)y^{-l+j-2}\). Thus the first even term (\(j=0\)) and the first allowed odd term (\(j=2l+1\)) cause no forbidden terms. The other terms of the potential have precisely the needed zero odd coefficients. This argument includes \(l=0\), when the potential is analytic. The gauge \(G\) belongs to \(\mathcal J_l\) because \(QG=0\) and its leading order is \(s=-l\) or \(s=l+1\), applying (GR7) in the first case. Hence every rational word has a pole of order at most \(l+s\) at this point. At all other finite nonzero points the iteration is holomorphic.

At zero and infinity \(B\) is bounded since the two extreme terms of the nonconstant real trigonometric polynomial \(F_1\) are nonzero. If \(a\) is its largest positive exponent, the leading value at infinity is
\[
                B_\infty=i\omega\kappa,\qquad
                         \kappa=\lambda_1/(\omega^2 a)-a .
\]
At zero it is \(-i\omega\kappa\). Therefore \(P\) cannot increase the largest exponent at infinity or the largest pole order at zero. Let \(V_j\) be the space of rational words whose pole order at both zero and infinity is at most \(j\), using the complex word span and \(j\ge0\). This space is finite dimensional by the global pole bounds, since multiplying by a fixed common polynomial denominator and \(z^j\) produces polynomials of bounded degree. It is \(P\)-invariant, stable under real conjugation on the circle, and every word belongs to some \(V_j\). Here rational poles in the complex domain are allowed, since the corresponding smooth expressions on \(X\) were already defined by the differential words. Their equality on the dense patches makes \(P\) genuinely symmetric for the smooth \(L^2\) inner product. Hence the words are finite spectral sums.

In the inclusion \(V_{j-1}\subset V_j\) for \(j\ge1\), the two leading coefficients at zero and infinity inject the quotient into \(\mathbb C^2\). Thus its dimension is at most two. The space \(V_0\) is finite dimensional. In fact \(P\) acts on each nonzero quotient \(V_j/V_{j-1}\) by \(\omega^2 j(j+\kappa)\) from the leading coefficients. Orthogonal successive differences consequently give a real orthonormal eigenbasis of the closure of the smooth word space. This closure is the reached space, by the polynomial projection argument in Section 2. If a repeated energy meets the observed band, the entire corresponding eigenspace is observed, so the adapted eigenbasis causes no issue.

Let \(b\) be the largest positive frequency index of any letter. Multiplication by a letter carries each \(V_j\) into \(V_{j+b}\) by the rational bounds. By symmetry the basis graph of the actual multipliers has edges only between layers whose indices differ by at most \(b\). It follows that the graph has uniform ball growth \(O(1+R)\).

## 7. Positivity on the reached space and sharp placement

The reached space is the \(L^2\) space of the completed sigma algebra of \(\mathcal A\). To see this, it contains all of \(\mathcal A\), whose closed span is that \(L^2\) space by polynomial approximation on finite joint images and elementary density of cylinder functions. Conversely (GR3) puts every differential word into the fraction algebra described in Section 2 on the full-measure set where \(df_1\ne0\). Indeed the quotient rule and \(\partial_x h=\Gamma(f_1,h)/\Gamma(f_1,f_1)\) apply to the same fractions on every patch, with \(x=f_1\). Thus the words are measurable for that sigma algebra almost everywhere. The closure argument of Section 6 gives equality. In particular the reached space is closed under absolute values. The [reached-kernel positivity lemma](../dimensions_20261227/spectral_graph.md) supplies a positive minimum on all compact positive time intervals.

Apply [S](../dcet2/lead_spectral.md) to the basis graph with \(n=2\). Its linear volume bound is more than sufficient. This gives one common positive-semidefinite comparison with all the required properties. Alternatively apply the label proof [D](../dimensions_20261227/duality_max.md) in label dimension one on the reached subspace. The lower bound \(n\ge2\) follows from [C](../dcet2/lead_cost.md) since the nonconstant letter has interval range. This completes Theorem GR.

## 8. Consequences and scope

The core equivalence also admits a simpler structural statement. In rank one, a nonconstant complete band admits finite all-order high-rank placement exactly when it satisfies the common trigonometric parametrization in Test A and all differential words on \(1\) have finite spectral support. The rational pole conditions eliminate the latter infinite test once the profiles are given. The global polynomial condition (GR4) verifies compatibility without any hypothesis that regular level sets of the given letters be connected. The result does not assert an algorithm for finding an unknown trigonometric tuple or a priori bounds on its degree from a finite record.

These tests do not force a round or flat ambient metric. Take the product of a round circle with any closed connected factor whose first positive energy exceeds the chosen nonconstant circle cutoff. Then the only letters come from that circle, with \(B=0\) and minimum two irrespective of the dimension or curvature of the invisible factor.

For closed surfaces the cases of maximum gradient rank one and two exhaust all nonconstant bands. Combine GR with the [maximum-rank extension](audit_surface.md) of [GS](geo_surfaces.md), using [V](lead_valence.md) on the regular patch. This gives independent tests of finite-dimensional existence and exact minima two and three in the respective passing cases. The occurrence of the larger rank does not follow merely from choosing a two-dimensional source.



## 9. Explicit passing and failing tests

The following smooth examples have the same rank one. One passes by the exceptional second pole alternative. The other fails despite the presence of trigonometric profiles at every regular point. These examples use actual Laplace bands. Scaling a letter to normalize its \(L^2\) norm has no effect on the test.

**A finite example in dimension four.** Put \(x=\cos t\), \(0<t<\pi\), and \(y=x-3\). Use the angular profile
\[
       w(t)=\frac{\cos^3(t/2)}{(3-x)^2}.
\]
The weighted radial operator is \(P=-\partial_t^2-(w'/w)\partial_t\). Its action on powers is
\[
     P y^k=k(k-\tfrac12)y^k+6k(k-2)y^{k-1}
                                 +8k(k-3)y^{k-2}.                \tag{GR9}
\]
Indeed the coefficient \((\log w)'\) equals \(-\tfrac32\tan(t/2)+2\sin t/(x-3)\), and substitution gives (GR9). The polynomials in \(1,y^2,y^3,\ldots\) span an invariant algebra with one missing degree. In particular
\[
                    F=y^2-\tfrac{16}3,\qquad PF=3F .
\]
The eigenvalues on this polynomial filtration are \(0,3,15/2,\ldots\), since every finite truncation is invariant and triangular with distinct diagonal entries. The span is dense in \(L^2(w(t)\,dt)\), as \(y^2\) separates the interval and its polynomials are already dense. The free endpoint at \(0\) has even radial functions. The endpoint at \(\pi\) is a smooth pole of codimension four.

Here is one direct unweighted realization verifying the spectral cutoff. Put \(A(t)=(8w(t)\cdot16)^{1/3}\). At \(t=\pi\) one has \(A(t)=(\pi-t)(1+O((\pi-t)^2))\) with smooth even ratio, and \(A\) is positive and even at \(0\). The metric \(dt^2+A(t)^2g_{S^3}\) caps smoothly at \(\pi\) and the collar at zero closes by the free reflection \((t,\xi)\mapsto(-t,-\xi)\). Its radial functions have exactly the operator \(P\). To raise all nonradial eigenvalues above 3 without changing this operator, replace the angular round metric in the open interval by
\[
              A(t)^2\big(e^{2u(t)}g_{\rm hor}
                             +e^{-4u(t)}g_{\rm vert}\big)
\]
using the circle Hopf splitting of \(S^3\). Preservation of volume follows from horizontal dimension two, vertical dimension one. Take \(u\le0\), a large negative constant away from a small neighborhood of the point end, smoothly tending to zero and identically zero near the point end, even at zero. The horizontal energy on every nonconstant round harmonic of degree \(j\) and vertical frequency \(k\), \(|k|\le j\), is \(j(j+2)-k^2\ge2\). This spectral formula follows from round harmonic polynomials and the common circle phase as in [D §7.4](../dimensions_20261227/duality_max.md). Thus the angular energy per unit norm is at least \(2e^{-2u}/A^2\), made uniformly greater than 3 first near the point by smallness of \(A\), then away from it by choice of \(u\). The angular mean and its orthogonal complement reduce the Laplacian by this same decomposition or integration on each orbit. The complete band through 3 consists exactly of the unit and \(F\).

In the transverse operator the two complex roots of \(x=3\) have residue \(-2\) for \(B=w'/w\). Around either point, \(F=(x-3)^2-16/3\) has nonzero cubic term since \(x'\ne0\) and \(x''=-3\). It is not even. Thus the second alternative of Test B genuinely occurs. Every differential word has finite support by (GR9), so the high-rank minimum is exactly two.


**A failing example on a closed surface.** Let \(b>0\), \(x=\cos t\) and
\[
          F=x+b x^3,\qquad
          \lambda=\frac{1+3b}{1+b},\quad
          w=(1+3b x^2)^{-(3b+4)/(3(b+1))}.
\]
Use the quotient of the \(2\pi\)-periodic \((t,\theta)\)-torus by the free involution \((t,\theta)\mapsto(-t,\theta+\pi)\), with the invariant metric \(dt^2+\epsilon^2 w(t)^2d\theta^2\). The radial direction has Neumann endpoints at zero and \(\pi\), and its Laplacian is \(-D^2-(w'/w)D\). Substitution gives \(PF=\lambda F\). This is its first nonconstant Neumann eigenfunction. One elementary verification uses that \(F\) is strictly monotone and has exactly one simple interior zero \(t_0\). On each half interval integration by parts in the eigen-equation gives \(\int w(|u'|^2-\lambda|u|^2)\ge0\) for every smooth \(u\) with \(u(t_0)=0\), by writing \(u=Fv\) there. The cross term gives the boundary term \(wFF'v^2\), zero at each end. No two-dimensional subspace can lie strictly below \(\lambda\). Neumann simplicity follows from uniqueness for the regular initial-value equation. With \(\epsilon\) small, the angular spectral gap exceeds \(\lambda\) by the ordinary periodic inequality and boundedness of \(w\). Thus \(1,F\) span the entire cutoff.

The drift \(B=w'/w\) has simple poles of residue \(-(3b+4)/(3(b+1))\) at the simple complex roots of \(1+3bx^2=0\). The residue lies strictly between \(-4/3\) and \(-1\). At such a root one has \(F'=0\) and
\[
                         F'''=6b x'(1-4x^2)\ne0
\]
using derivatives in \(t\). Neither alternative in Test B holds. Hence this complete rank-one band on a smooth Klein bottle has infinite minimum in the high-rank problem, despite the trigonometric expression for \(F\) and its gradient products. In the same construction \(b=0\) gives a flat example with minimum two.

The [exact diagnostic](geo_rank_checks.py) checks the coefficient recursions and the differential identities of both examples. The proof of the infinite assertions uses the analytic estimates and the algebraic arguments in the text.


## 10. Relation to the classical resonance lemma

The local odd-coefficient condition on \(V\) at an inverse-square pole is the classical Duistermaat–Grünbaum condition for absence of logarithmic terms, stated for example in [Hemery and Veselov, Lemma 2.1](https://arxiv.org/pdf/1404.7234#page=5). Section 5 supplies the short calculation here. The issues specific to the observation problem are why infinitely many energies must see the smaller indicial root, how even local multiplier germs can instead avoid the resonance test altogether, the additional jet constraints on the letters, and the conversion of all these conditions into uniform spectral layers and an exact placement threshold.
