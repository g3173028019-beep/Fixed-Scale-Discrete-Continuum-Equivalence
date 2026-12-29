# Surface metrics, algebraic independence and exponential spatial growth

27 December 2026. The surface argument uses two separate differential identities. An oscillating conformal factor first forces a scalar contraction to vanish. Applying the Bochner formula to that contraction then forces a one-form to vanish. Both implications hold for **all** finite lists of functions in the specified regularity class at a single generic metric. This permits iteration on new identities.

## 1. Statement

Let \(Y\) be a closed connected smooth surface. Write \(L=\Delta_g=-\operatorname{div}_g\nabla_g\) and
\[
               \mathcal D_g=\bigcup_{\sigma>0}
                              e^{-\sigma\sqrt L}L^2(Y).
\]
This real vector space is stable under \(L\), contains every finite spectral sum and includes every positive heat range. We use real functions throughout.

**Theorem CP.** On a residual set of smooth surface metrics the positive spectrum is simple and rationally linearly independent. Every finite list of members of \(\mathcal D_g\) linearly independent modulo constants is algebraically independent as a list of functions. Both conclusions hold also residually within **each fixed smooth conformal class**. The two residual assertions have their respective ambient topologies.

**Corollary CE.** On any such metric, fix any heat time \(\tau>0\), and select the unit and \(b-1\ge1\) independent positive-energy eigenfunctions. A countably atomic reversible stationary chain matching all their strictly positive-gap words as in [C3](../reconstruction_20261226/dimension_count.md) satisfies
\[
                 |N^k(x)|\ge (b^k+b)/2\qquad(k\ge1)
\]
at **each** site \(x\), where \(N^k(x)\) is the set reachable in exactly \(k\) steps. At sites whose evaluation vectors are nonconstant one has \(b^k\) for every \(k\ge0\), and such sites exist. In particular no finite Euclidean dimension permits a positively separated realization with bounded jumps. Even for a single scalar, a subexponential volume bound at just one center is impossible. The assertion is for every fixed band and every positive step on that same generic metric. It neither excludes bounded-degree graphs of exponential growth nor constructs one.

The generic independence of ordinary eigenfunction monomials also appears in [Fürst, Hekkelman and Leimbach, Main Theorem (2)](https://arxiv.org/pdf/2610.40859#page=2). The proof of CP below is independent of that input. The use of arbitrary smoothed vectors matters for CE. Linear independence for finite eigenfunction products alone does not rule out cancellation by an infinite spectral expansion.

## 2. Compactness and the perturbation

Work in the smooth topology, using fixed auxiliary Sobolev norms and an auxiliary smooth positive measure. For the differential arguments it suffices to handle all lists of fixed finite size satisfying
\[
                      \|L^j u\|_2\le C^{j+1}(2j)!
                                \qquad(j=0,1,\ldots) .           \tag{1}
\]
Use positive integers \(C\). This covers \(\mathcal D_g\) by the spectral bound \(r^{2j}e^{-\sigma r}\le(2j)!\sigma^{-2j}\), with equivalence of volume norms. Along smoothly converging metrics, lists satisfying (1) admit subsequences converging in every \(C^m\) simultaneously by iterated elliptic estimates, Sobolev embedding and diagonal extraction. The limits satisfy the same bounds at the limiting metric. Polynomials used below can vary in any fixed finite degree and a bounded closed coefficient box.

Consequently one can exclude bad lists by countably many closed sets. Fix the size, \(C\), polynomial degree and coefficient bound if applicable, a point \(x_0\) from a countable dense set in a coordinate chart, and a positive rational lower bound on the absolute value of a specified scalar component there. Impose the requisite global identities on the list and require that lower bound on a component which should vanish. The existence of such a list is closed by the compactness just proved. Charts and components are taken from countable families. Empty interior for each such set proves the desired simultaneous implications.

To verify empty interior fix a smooth metric \(g\) in a putative open set and take an integer \(m>5\) larger than all differentiability orders defining a basic neighborhood of \(g\) in that set. Choose a smooth cutoff \(\chi\) supported in the chart, equal to 1 on a neighborhood of \(x_0\). For either coordinate \(x^p\) put
\[
       F_N=1+N^{-m+1/2}\chi\cos(Nx^p),\qquad
       g_N=F_N^{-1}g,\qquad N\ge2 .
\]
Then \(g_N\) is in the same conformal class, \(g_N\to g\) in \(C^{m-1}\), and the surface identity \(L_N=F_N L\) ensures that **all** coefficients of \(L_N\) converge in \(C^{m-1}\).

Any lists satisfying (1) for \(L_N\) obey
\[
            \|u\|_{H^{m+1}}+\|L_Nu\|_{H^{m+1}}\le C_m           \tag{2}
\]
uniformly in \(N\). Indeed, for \(0\le j\le m-1\) the fixed estimate
\(\|v\|_{H^{j+2}}\le C_j(\|Lv\|_{H^j}+\|v\|_2)\) remains valid with \(L_N\) since \(L=F_N^{-1}L_N\) and \(F_N^{-1}\) is uniformly bounded in \(C^{m-1}\). Iterate using (1), with \(H^1\) bounded by \(H^2\) at a final odd index. Products of the functions in (2) and their first derivatives are uniformly bounded in \(H^m\) since \(m>1\). Products also involving second derivatives are bounded in \(H^{m-1}\). The lists may depend arbitrarily on \(N\).

A family of scalar fields \(V_N\) uniformly bounded in \(C^1\), with \(|V_N(x_0)|\ge\epsilon>0\), is bounded away from zero on a common small coordinate box around \(x_0\) with \(\chi=1\). There
\[
       \left\|(\partial_p^m F_N)V_N\right\|_{L^2}
       =\left\|N^{1/2}\cos(Nx^p+m\pi/2)V_N\right\|_{L^2}
                              \longrightarrow\infty.           \tag{3}
\]
This contradicts any identity in which all the remaining terms are uniformly bounded in \(L^2\).

## 3. Two generic implications

For a polynomial \(P\) on a finite tuple \(u=(u_i)\), put
\[
          T_{g,P}(u)=\sum_{i,j}P_{ij}(u)
                                   \langle du_i,du_j\rangle_g .
\]
Simultaneously for all polynomials and all lists satisfying (1), a residual metric satisfies
\[
                      P(u)=0\ \Longrightarrow\ T_{g,P}(u)=0.   \tag{4}
\]
Indeed the chain rule at any metric with \(P(u)=0\) says \(T_{g,P}(u)=\sum_i P_i(u)L u_i\). At \(g_N\) the left side is \(F_N T_{g,P}(u)\) and the right side uses \(L_N\). Differentiate \(m\) times in \(x^p\) on the inner box. All terms except \((\partial_p^m F_N)T_{g,P}(u)\) are bounded in \(L^2\) by (2). Equation (3) excludes a uniform positive lower bound at \(x_0\) on \(|T_{g_N,P}(u)|\), since \(F_N\to1\) uniformly. This proves (4) by the closed-set argument.

For the second implication, we claim that a residual metric satisfies
\[
  \sum_i\langle dv_i,dw_i\rangle_g=0
       \quad\Longrightarrow\quad
        \sum_i\big[(L v_i)dw_i+(Lw_i)dv_i\big]=0               \tag{5}
\]
for all finite lists satisfying (1). The premise in this second bad set is the exact contraction identity. No earlier residual conclusion is assumed at the perturbed metrics.

Vanishing of the contraction at \(g_N\) is equivalent to its vanishing at the **fixed** metric \(g\) on the same functions. Apply \(L\) to this latter identity. The polarized Bochner formula for the positive Laplacian gives
\[
 \begin{split}
 0=\sum_i\big[&
 \langle d(Lv_i),dw_i\rangle_g+\langle dv_i,d(Lw_i)\rangle_g\\
 &-2\langle\nabla^2 v_i,\nabla^2 w_i\rangle_g
       -2\operatorname{Ric}_g(\nabla v_i,\nabla w_i)\big].
 \end{split}
\]
Write \(G_N=\sum_i[(L_Nv_i)dw_i+(L_Nw_i)dv_i]\). Substitute \(L=F_N^{-1}L_N\). The term \(\langle d(F_N^{-1}),G_N\rangle_g\) has a uniformly bounded \(H^{m-1}\) norm by this identity and (2), since **all the other terms** have that bound. Apply \(\partial_p^{m-1}\) on the inner box. There \(dF_N\) has only component \(p\). All resulting terms except
\[
            -F_N^{-2}(\partial_p^m F_N)\langle dx^p,G_N\rangle_g
\]
are bounded in \(L^2\). A fixed positive lower bound on \(|\langle dx^p,G_N\rangle_{g_N}|\) at \(x_0\) contradicts (3), using (2) for uniform \(C^1\) control. The two coordinate components and the countable family of points prove (5).

## 4. Simplicity, quadratic independence and rational nonresonance

For completeness simplicity can be imposed residually by conformal perturbations alone. For \(g_t=(1+t\psi)^{-1}g\), the first variation on a real eigenspace of positive energy \(\lambda\) is
\[
                     \lambda\int_Y \psi uv\,dV_g               \tag{6}
\]
in an orthonormal basis for ordinary volume. Indeed the energy form is unchanged, and the derivative of the mass form is \(-\int\psi uv\,dV_g\). Restricting the forms to the smoothly varying finite spectral projection of the isolated cluster gives (6) as its first-order splitting matrix. Equivalently, the projection is a resolvent contour integral, differentiable after identifying the \(L^2\) spaces by the smooth square root of the volume ratio. Derivatives of the moving basis cancel in energy minus \(\lambda\) times mass. If every perturbation were scalar on a multiple eigenspace, the off-diagonal entry would vanish for a fixed orthonormal pair \(u,v\). Arbitrary \(\psi\) would imply \(uv=0\), impossible by unique continuation, for example [Donnelly and Fefferman, Theorem 1.1](https://sites.math.washington.edu/~blwilson/Nodal/Donnelly-Fefferman1988_Article_NodalSetsOfEigenfunctionsOnRei.pdf#page=1). Thus an arbitrarily small perturbation splits the cluster. Iterating within a finite spectral prefix, including the full last cluster and preserving already opened gaps, gives density. Openness for finite prefixes and countable intersection give simplicity.

Fix a simple metric from the residual sets of Section 3, with positive-energy eigenfunctions \(\phi_i\), energies \(\lambda_i\). For any finite polynomial relation \(P(\phi)=0\), (4) and the chain rule imply \(\sum_i\lambda_i\phi_i P_i(\phi)=0\). Iteration and finite Vandermonde inversion separate the relation by total energy. For a relation through degree two fix such a total \(\Lambda\), allowing linear terms at energy \(\Lambda\). Write its quadratic part as
\[
              \sum_{\{i,j\}} a_{ij}\phi_i\phi_j,\qquad
                         \lambda_i+\lambda_j=\Lambda .
\]
Pairs are unordered with repeats allowed. By (4), \(\sum a_{ij}\langle d\phi_i,d\phi_j\rangle_g=0\). Equation (5) gives
\[
       \sum a_{ij}(\lambda_i\phi_i d\phi_j+
                         \lambda_j\phi_j d\phi_i)=0 .
\]
Taking the divergence yields \(\sum a_{ij}\lambda_i\lambda_j\phi_i\phi_j=0\), since the gradient contraction has coefficient \(\Lambda\). Repeat with these weighted coefficients. At fixed sum the products \(\lambda_i\lambda_j\) are distinct on distinct unordered pairs by simplicity and the quadratic formula. They are nonzero. Vandermonde inversion makes each \(a_{ij}\phi_i\phi_j\) vanish separately. Unique continuation excludes a vanishing product. Linear terms and the constant are then independent by orthogonality. Thus the monomials through degree two are independent, without a spectral nonresonance assumption.

On the open set of simplicity through any fixed finite prefix, suppose a fixed nonzero integer relation \(\sum c_i\lambda_i=0\) holds on a nonempty open set of metrics. Differentiating by (6) gives \(\sum c_i\lambda_i\phi_i^2=0\) at every metric of that set. Choose a metric there with the quadratic independence just proved to get a contradiction. Each fixed relation is closed on the open simplicity set, hence has nowhere dense closure in the whole space since that set is open dense. Countable intersection proves rational linear independence. The argument works unchanged inside a prescribed conformal class.

## 5. Polynomials of arbitrary smoothed vectors

Fix one metric satisfying the preceding conclusions. Suppose \(P(u)=0\) with \(u_1,\ldots,u_r\in\mathcal D_g\). By (4) the polynomial in the enlarged list \(u,Lu\) given by \(\sum_i P_i(u)Lu_i\) vanishes. Iterate, adjoining higher powers \(L^j u_i\) as needed. Thus every formal derivative at \(t=0\) of \(P(e^{-tL}u)\) vanishes. This uses only finite differentiations. Analyticity in \(t\) at zero is not assumed.

Expand each \(u_i\) spectrally. For some \(\epsilon>0\) the absolute sums of the terms times \(e^{\epsilon\sqrt{\lambda_j}}\) converge in the supremum norm. Indeed the spectral coefficients have an exponential weight in \(\sqrt{\lambda_j}\), normalized eigenfunctions have polynomial sup bounds by elliptic regularity, and eigenvalue counting has polynomial growth. For the polynomial expansion group products by total energy \(\Lambda\), writing their coefficient functions as \(a_\Lambda\). Since \(\sqrt{\sum\lambda_j}\le\sum\sqrt{\lambda_j}\), one has \(\sum_\Lambda\|a_\Lambda\|_\infty e^{\epsilon\sqrt\Lambda}<\infty\), decreasing \(\epsilon\) if necessary. The formal derivatives therefore say
\[
                    \sum_\Lambda \Lambda^k a_\Lambda=0
                           \qquad(k=0,1,\ldots).
\]
Pointwise on \(Y\), \(\sum_\Lambda a_\Lambda\cos(z\sqrt\Lambda)\) is analytic on \(|\operatorname{Im}z|<\epsilon\). Every Taylor coefficient vanishes, so the function is identically zero. Averaging its product with \(\cos(t\sqrt{\Lambda_0})\) on \([0,R]\) and sending \(R\) to infinity isolates \(a_{\Lambda_0}\), with multiplier 1 at zero and \(1/2\) at a positive frequency. Absolute summability justifies the averaging. Thus every coefficient function vanishes.

Write the tuple as \(u=a+\sum_{j\ge1}v_j\phi_j\) with \(a,v_j\in\mathbb R^r\). Rational independence ensures that each total energy corresponds to a unique multiset of positive indices. For a given multiset the coefficient function is its scalar formal coefficient in \(P(a+\sum_jv_j X_j)\) times the corresponding product of eigenfunctions. That product is nonzero on a dense open set by unique continuation. Consequently every scalar formal coefficient vanishes. Independence of the \(u_i\) modulo constants means the \(v_j\) span \(\mathbb R^r\). Keep a finite basis among them and set all other indeterminates to zero. An invertible affine substitution has made \(P\) identically zero, hence \(P=0\). This proves CP. \(\square\)

## 6. Consequences for positive-gap words

Let \(V_0=\operatorname{span}\{1,f_1,\ldots,f_{b-1}\}\) as in CE, \(K=e^{-\tau L}\) and \(B_i=M_{f_i}K\) with \(f_0=1\). For \(g_i,H\in\mathcal D_g\), CP implies
\[
    \sum_{i=1}^{b-1}f_i g_i=H
       \quad\Longrightarrow\quad
    g_i=a_i+\sum_{j=1}^{b-1} A_{ij} f_j,\qquad A^\top=-A.       \tag{7}
\]
Indeed extend the \(f_i\) to a basis modulo constants of the span of the list including \(g_i,H\). The resulting formal polynomial identity in independent variables has no mixed quadratic terms with the extra basis members and has zero symmetric part on the \(f_i\). The converse with \(H=\sum a_i f_i\) is immediate.

In fact the word ranks are exact. For finite-dimensional \(E\subset L^2(Y)\) put \(E'=\sum_i B_iE\) and \(W=K E\cap V_0=K(E\cap V_0)\). If \(\sum_i B_i v_i\) with \(v_i\in E\) belongs to \(V_0\), (7) applied after subtracting \(K v_0\) shows that \(K v_i\in V_0\) for \(i>0\), and then also for \(i=0\). Thus any kernel or return to \(V_0\) comes entirely from multiplication on \(V_0\otimes W\).

Quadratic independence identifies multiplication on \(V_0\otimes V_0\) with the map to the symmetric square, with \(V_0\) itself identified with \(1\cdot V_0\). On \(V_0\otimes W\) its kernel is the alternating square of \(W\), as is seen by extending a basis of \(W\). Also the image is the kernel of the projection to the symmetric square of \(V_0/W\). In a symmetric algebra over the reals the product of two nonzero linear forms is nonzero. Hence
\[
 \dim E'=b\dim E-{\dim W\choose2},
 \qquad
 E'\cap V_0=
   \begin{cases}
      V_0,&1\in W,\\
      W,&1\notin W.
   \end{cases}                                                  \tag{8}
\]
Starting with the line generated by a nonconstant \(h\), its intersection with \(V_0\) has dimension zero or one and never acquires the constant, since \(K\) is injective and fixes 1. The length-\(k\) rank is then \(b^k\). Starting from the constant 1, the first step gives \(V_0\), and subsequent ranks obey \(D_{k+1}=bD_k-{b\choose2}\) with \(D_1=b\). This gives \(D_k=(b^k+b)/2\) for \(k\ge1\).

As in [C3, Section 1](../reconstruction_20261226/dimension_count.md), the reached-space isometry satisfies \(B_i U^*=U^* M_{g_i^{\rm disc}}P_{\rm disc}\). Every row vector \(h_x=U^*(\mathbf1_x/w_x)\) has constant coefficient 1. Its length-\(k\) span therefore has dimension at most the number of sites reachable in exactly \(k\) steps. Some rows are nonconstant, since their span is dense in a reached space containing every polynomial in a nonconstant scalar. The preceding rank argument proves CE. \(\square\)

The argument for (8) applies verbatim whenever (7) holds, including the simple scalar sector of the earlier [C2](../reconstruction_20261226/dimension_count.md). It also gives a finite-order consequence. The Gram matrix of the length-\(k\) words on 1 has rank exactly \((b^k+b)/2\). Pairing those words ordinarily produces a coincident central product, so first propagate **each** whole word once more by \(K\). Injectivity preserves rank and the paired words now use only strictly positive gaps, each equal to one except for the central gap of two. Thus matching this finite Gram matrix alone requires at least \((b^k+b)/2\) total sites. The site-by-site assertion uses the full reached-space identification.

As one application to four dimensions, a product of such a surface with any other closed connected surface has the same obstruction for any complete band containing a nonconstant eigenfunction from the first factor. Restrict the comparison to that function and the unit. The reached space lies entirely in the first factor and the proof of CE applies unchanged. This example is a product-family statement. The surface proof uses \(L_{F^{-1}g}=F L_g\), an identity particular to dimension two.

The metric perturbations in the proof establish genericity in the space of smooth targets. They do not vary the microscopic scale or the heat step of any claimed comparison. Symmetric spaces with their special polynomial relations require the different growth test of [CS](curvature_shells.md).
