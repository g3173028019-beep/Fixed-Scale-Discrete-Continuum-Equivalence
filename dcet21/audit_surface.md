# SA. Surface rigidity from one regular point and the classification of twisted products

**Verdict.** The proof of [GS](geo_surfaces.md) passes. Its compact-interval common-time and freely chosen high-rank classifications require only rank two at **one point** for a finite tuple from the observed gradient algebra. The same reduction applies at full rank in higher dimension to any two-dimensional factor of the universal Riemannian cover. In particular this gives a sharp criterion for all metrics whose universal covers split into factors of dimensions at most two, including irrational rotational monodromy and finite quotients that mix factors. The argument below uses [V](lead_valence.md) and the original scalar Jacobi and complex null-curve ideas of GS. It gives a shorter common determinant argument in the odd and double cases.

## 1. Statement

Let \(M\) be closed, smooth, connected, Riemannian, of positive dimension \(d\). Use the complete nonconstant finite band \(F\) and all-order positive-gap protocol of [V](lead_valence.md). Write \(\mathcal A=\operatorname{alg}_{1,\Gamma}(F)\) for the algebra generated using products, linear combinations and gradient inner products. Assume there are \(d\) members with independent differentials at one point. Denote by \(n_*\) either the least separated realization dimension on a prescribed infinite subset of a compact positive time interval with uniform jumps, or the least dimension admitting some finite list of rational rank above that dimension. Infinite means no such finite integer.

**Theorem SA.** If \(n_*<\infty\), every two-dimensional factor in a Riemannian product splitting of the universal cover has constant nonnegative Gaussian curvature. When all the factors have dimension at most two,
\[
 n_*=
 \begin{cases}
 d+1 &\text{if every two-dimensional factor has constant nonnegative curvature},\\
 \infty &\text{otherwise}.
 \end{cases}                                                      \tag{SA1}
\]
Equivalently in this class of splittings the positive cases are precisely universal Riemannian covers isometric to
\[
                   \mathbb R^b\times\prod_{\alpha=1}^m S^2_{r_\alpha},
                  \qquad b+2m=d,\quad r_\alpha>0.                  \tag{SA2}
\]
The positive cases admit one common lattice model on each prescribed compact positive interval with commuting positive semidefinite reversible steps. For a prescribed finite list of rank \(r\), the negative case excludes \(n<r\), and the positive case has minimum \(d+1\) if \(r\ge d+1\). On a surface the minimum in the positive case is three already at every single step. For smaller ranks in the general twisted-product case the construction gives an upper bound without asserting sharpness.

In smooth dimension four the test covers products of two arbitrary surfaces, products with a Euclidean plane and all closed local quotients of these geometries under the full-rank hypothesis, regardless of any global splitting of the observation tuple. The finite value here is five. The same factor obstruction applies if the other factors have larger dimensions. Nothing here classifies irreducible four-dimensional metrics.

## 2. Input to the local argument

If a comparison exists as above, [C](../dcet2/lead_cost.md) gives finite Laplace spectral support for every \(u\in\mathcal A\). [V, Sections 2–3](lead_valence.md) gives finite trigonometric expansions along every affinely parametrized geodesic, with a term bound depending on \(u\). The statement from V uses only its weak frame hypothesis here. Indeed the projected evaluation rows give Parseval frames, since the reached isometry is onto its image. Their spectral supports are uniformly finite by positive-time interpolation. On those rows \(L\), energy projections and the original multiplications operate within bounded-radius row spans. The double commutator gives the same for multiplication by \(u\). Thus the number of occupied energies after that multiplication is uniformly bounded on the frame vectors for each fixed \(u\), as required by V. These statements also apply to one given finite list in every candidate dimension \(n<r\).

Choose \(d\) elements \(u=(u_1,\ldots,u_d)\) from \(\mathcal A\) witnessing full rank. Let
\[
                      H=\det(\Gamma(u_i,u_j))_{i,j=1}^d .
\]
Then \(H\in\mathcal A\), \(H\ge0\) on \(M\) and \(\int_M H>0\). Since its Laplace spectral support is finite, its nonvanishing set \(O\) is dense by unique continuation on each energy after polynomial isolation. On \(O\) the coordinates \(u\), the cometric entries and the letters are locally analytic by the local Nash deduction of V. No chart at a singular value of the gradient tuple is required. Every assertion about a geodesic in the universal cover refers to the lifted functions, so the global real-time frequency property passes by projection to \(M\).

Fix a two-dimensional factor and work on any small connected product patch in the lift of \(O\). On this patch the metric is analytic. The tangent distributions of the factors, being parallel, are analytic. One can see this by extending the orthogonal projections from a point by parallel transport on short radial lines in an analytic chart. The parallel equations have analytic coefficients along these lines and unique solutions. Local product coordinates may be taken analytic by exponentiating the two complementary tangent spaces at the point. Denote by \(y\) the other coordinates and by \(g_\perp(y)\) their metric, with determinant convention one for a zero-dimensional complement.

We need regular frequency branches only on the **restricted** family of initial unit states tangent to this factor, including variations of \(y\). Using an open patch of the full unit tangent bundle without this restriction would not suffice. On a small connected open family of these restricted unit states take the maximum \(k\) of the number of distinct vector frequencies in the expansion of \(u\). At a maximizing state some real scalar combination detects all nonzero vector amplitudes. Its size-\(k\) leading derivative Hankel determinant at time zero is nonzero by Vandermonde factorization. It is analytic in the initial state by the local metric and tuple, so its nonzero set is dense and open. On this set the scalar recurrence has simple characteristic roots. Local analytic solution of that recurrence and Vandermonde inversion therefore give the vector expansion
\[
         u(\gamma_v(t))=\sum_{j=1}^k A_j(v)\exp(i t\omega_j(v)) .     \tag{SA3}
\]
The right side is holomorphic for all complex \(t\) and for \(v\) in a small complex parameter patch independent of \(t\). The representation uses only the scalar initial jets and the actual finite real-time expansion. There is no assertion of a global holomorphic geodesic map. Derivatives of (SA3) in initial parameters are exponential polynomials with polynomial factors in \(t\). The same argument in GS for an embedding, with all coordinates and their gradient products included at once, is valid. Below we need (SA3) only for \(u\).


## 3. Schwarzian poles and the moving divisor

Fix a regular factor state as above. Let \(y_1(t),y_2(t)\) be the scalar normal Jacobi solutions in the surface factor with initial pairs \((1,0),(0,1)\). A parallel normal can be chosen along the parametrized line whether or not the factor admits a specified global orientation. Their Wronskian is one. The two variations, through perpendicular initial displacement and rotation at fixed base, lie in the restricted family. Since \(du\) has full rank, choose a coordinate with nonzero normal derivative initially. The ratio of its two initial-state first derivatives, rotation over displacement, is \(q=y_2/y_1\) near zero. Thus \(q\) is meromorphic on \(\mathbb C\), the quotient of exponential polynomials. Since \(q'=1/y_1^2\) near zero, its Schwarzian
\[
       \mathcal K(t)=\tfrac12\left(\frac{q'''}{q'}
                           -\tfrac32\left(\frac{q''}{q'}\right)^2\right)
\]
agrees near zero with the Gaussian curvature on this factor geodesic. This local equality is enough. At a pole of \(q\) take its reciprocal. By Möbius invariance an ordinary unramified pole of \(q\) causes no singularity. At local mapping degree \(l\ge2\) the leading curvature term is \((1-l^2)/(4(t-t_*)^2)\), obtained from the leading nonconstant term in a finite Möbius chart. Thus it suffices to exclude branch points.

At a putative branch time \(t_*\), choose real \(c\) so \(q/(1+cq)\) is finite there, including \(c\ne0\) if \(q\) is infinite. Its derivative has a zero of positive order at \(t_*\). In the factor take an analytic transverse unit-speed arc of geodesic curvature \(-c\) at the initial point, with the chosen unit normal equal to the initial velocity. Use its normal geodesics as coordinates \(t,b\), keeping \(y\) independent. At \(b=0\) the transverse Jacobi coefficient is \(y_1+c y_2\) by the initial conditions. Thus near the initial point the metric and the positive Laplacian are
\[
 \begin{split}
 g&=dt^2+p^{-1}db^2+g_\perp(y),\\
 L&=-\partial_t^2+\frac{p_t}{2p}\partial_t
         -p\partial_b^2-\frac{p_b}{2}\partial_b + L_\perp ,
           \qquad p(t,0)=\left(\frac{q}{1+cq}\right)' .
 \end{split}                                                       \tag{SA4}
\]
Both signs of the first-order coefficients follow from the volume density \(p^{-1/2}\) in these two variables. The product is local, so no global coordinate extension or descent of an individual factor to the base is needed.

For the meromorphic extension of \(p\), the ratio of the two variation derivatives giving \(q\) may be taken at each initial state of the transverse arc, using its corresponding frame. Its derivative after the Möbius adjustment by the negative signed curvature \(c(b)\) of that arc gives \(p(t,b)\) near the origin. In fact if \(D,N\) are the displacement and rotation derivatives of the chosen coordinate, then
\[
          p(t,b)=\frac{N_tD-ND_t}{(D+c(b)N)^2}.
\]
All these terms are holomorphic for complex time and small complex \(b\) by (SA3), with \(y\) fixed at the initial value. This ratio agrees with the real patch metric coefficient for **all** \(y\) by product independence. It therefore serves as its meromorphic continuation. The alternative quotient in GS using the two-coordinate gradient determinant divided by the squared Jacobian works as well.

At \(b=0\), numerator and denominator are not identically zero and their orders at \(t_*\) have strictly positive difference. Choose a small disk in \(t\) having neither zero on the boundary and no other zero inside. This positive difference in total counts persists for small \(b\). Choose a parameter where the number of distinct zeros of their product in the disk is maximal. This maximum exists since the total counts are finite. Disjoint subdisks at its zeros must each retain just one distinct zero in a neighborhood of that parameter, or the maximum would be exceeded. The two separate multiplicities in each subdisk are fixed by the argument principle. The single location is analytic by integrating the first moment against the logarithmic derivative. On some such subdisk
\[
            x=t-a(b),\qquad p=x^k h(x,b),\quad h(0,b)\ne0,\quad k\ge1 .  \tag{SA5}
\]
The notation \(k\) now denotes divisor order. The proof need not assume that a particular zero moves simply, that the two holomorphic expressions have no common zeros, or that the generic order equals the original order.

By (SA3) the full \(d\)-dimensional Jacobian \(J=\det \partial u/\partial(t,b,y)\) continues holomorphically, and
\[
                        H=p J^2\det(g_\perp^{-1})                 \tag{SA6}
\]
holds meromorphically. Here we may define the continuation of \(H\) by the right side from its initial real equality. The Jacobian is not identically zero, since it was invertible initially. On a smaller parameter patch choose the first nonidentically zero Taylor coefficient of \(J\) at \(x=0\), restricting away from its zeros if necessary. Its order \(h_J\) is a nonnegative integer. Consequently \(H\) has order \(k+2h_J\) at the divisor. Even if the original branch lies far off the real axis, the differential identity \(P(L)H=\int_M H\), with \(P\) a polynomial isolating the constant eigenvalue in its finite spectral support, holds meromorphically there by (SA4) and (SA6). Indeed after clearing denominators on a product of the time plane and small parameter domains, both sides agree on an open real patch. This argument also applies to the polynomial annihilators and the geodesic differential identities used below.

## 4. All divisor orders

For \(w=x^j(w_0(b,y)+O(x))\) with \(w_0\) not identically zero, meromorphic along the divisor and with \(j\) any integer, the calculation in the fixed \(t,b,y\) coordinates gives
\[
              Lw=j(1+k/2-j) w_0 x^{j-2}+O(x^{j-1}).              \tag{SA7}
\]
Each fixed-\(t\) differentiation in \(b\) may lose one order. Both transverse terms therefore have order at least \(j+k-2\), even at a moving divisor. The complementary derivatives in \(y\) lose no order. The coefficient of the first-order \(t\) term is \(k/(2x)+O(1)\), including when \(a'(b)\ne0\).

If \(k\) is odd the initial order of \(H\) is odd, and no odd integer is an indicial root. Its successive \(L\)-iterates have strictly decreasing odd orders and are independent, contradicting finite support. If \(k=2\), start from \(H\) itself, which vanishes to order at least two. A nonzero iterate of order one is impossible, since its further orders would be \(1,-1,-3,\ldots\), also giving independence. Applying \(L\) to any iterate of order at least two leaves order at least one when nonzero, by cancellation of the coefficient at \(j=2\). It therefore leaves order at least two. Zero iterates cause no problem. Thus every polynomial in \(L\) applied to \(H\) vanishes on the divisor, contradicting the nonzero constant projection. This gives a direct substitute for the double-zero argument with \(f_i^2\) in GS, which also works in the pure surface case. In that argument the \(x^1\) coefficient is killed by the eigen-equation's pole, the \(x^2\) coefficient contributes zero to its constant term, and the transverse derivatives of the \(x^0\) coefficient carry at least one power of \(x\).

If \(k=2m\ge4\), use the local square root \(\sigma=x^m h^{1/2}\). Fix \(y\). At each nearby \(b_0\) solve
\[
       b'(t)=i\sigma(t,b(t)),\qquad b(a(b_0))=b_0.
\]
This equation is regular even at \(x=0\). With \(z=t-a(b_0)\), it gives \(b=b_0+O(z^{m+1})\) and \(x=z+O(z^{m+1})\). It defines a complex null curve off the divisor. If \(v=dt/du'\) for an affine parameter \(u'\), the geodesic \(t\)-equation is \(d(\log v)/dt=\sigma_t/\sigma=m/z+O(1)\), since the pertinent Christoffel coefficient is \(\sigma_t/\sigma^3\), and the square of \(db/du'\) is \(-\sigma^2 v^2\). The \(b\)-equation follows from differentiation of the null identity when \(v\sigma\ne0\), and the \(y\)-equations hold by the product form. Thus the affine derivative is \(\mathfrak D=z^m V(z)d/dz\) with \(V\) holomorphic and \(V(0)\ne0\). A globally single-valued affine parameter on the punctured disk is unnecessary.

The finite real frequency bound for each \(u_j\) makes its leading Hankel determinant of size \(K_j+1\) vanish at each real factor state with every real velocity in the factor. These jet identities are polynomials in the velocity components with meromorphic coefficients on the extended patch by the geodesic equation. They therefore hold on the punctured complex arc. For \(B(z)=u_j(t,b(t),y)\) they assert the vanishing of the \(\mathfrak D\)-Wronskian of \(B,\mathfrak D B,\ldots,\mathfrak D^{K_j} B\). Away from \(z=0\) this differs from the ordinary Wronskian by a nonvanishing power of \(z^m V(z)\), by triangular differentiation. If \(B\) is nonconstant with first nonconstant term of order \(l\), the positive iterates have successive distinct orders \(l+j(m-1)\), all with nonzero leading coefficients. The order of \(B\) itself is either zero or \(l\), below all positive iterates. The ordinary Wronskian cannot vanish identically, by its leading Vandermonde coefficient on these distinct orders. This proves constancy of every \(u_j\) on each null arc.

The map \((z,b_0,y)\mapsto(t,b(t),y)\) has derivative with determinant one at \(z=0\). Thus the arcs fill an open set on which the full Jacobian of \(u\) vanishes. That contradicts its initial nonvanishing and meromorphic continuation. All possibilities for branch points are now excluded.


## 5. The curvature test and the role of the rank hypothesis

The meromorphic curvature \(\mathcal K\) is now entire. With \(A=N'D-ND'\) at the fixed initial state, the logarithmic derivative of \(q'\) is \(A'/A-2D'/D\). Both \(A,D\) are nonzero exponential polynomials, not necessarily free of zeros, and their translated functions belong to fixed finite-dimensional spaces. On any proposed sequence of translates, separately normalize the coefficient norms for these two functions. A common subsequence converges in those spaces to two nonzero entire functions. Take one circle about zero avoiding the zeros of both limits. Their logarithmic derivatives and first derivatives are uniformly bounded on that circle along the tail of this subsequence. Normalization does not affect either logarithmic derivative. The formula for the Schwarzian and the maximum modulus principle give a uniform bound at the centers for this subsequence, contradicting any sequence of translates on which the curvature values diverge in modulus. This justifies the compactness step without any uniform lower bound on the original unnormalized determinants. Liouville's theorem makes \(\mathcal K\) constant. In particular the derivative of the actual Gaussian curvature at the starting point in the chosen direction is zero.

The regular initial states are dense in each of the considered restricted patches. The differential of curvature therefore vanishes there on every direction in the two-dimensional factor. Since the lift of \(O\) is dense, this holds on the entire factor by continuity. The factor is connected and hence has constant curvature.

If the constant were \(-a^2<0\), choose any regular state. The initial displacement variation of the lifted coordinate tuple along the real geodesic satisfies
\[
       \|\partial_{\rm disp}u(\gamma_v(t))\|
            =\cosh(at)\|du_{\gamma_v(t)}N(t)\| ,
\]
where \(N\) is a unit parallel normal in the factor. The left side is \(O(1+|t|)\) by (SA3) differentiated on the regular family. Even without global immersion, \(H(\gamma_v(t))\) is a finite sum of exponentials of real frequencies with positive value at zero. There are arbitrarily large positive return times when it exceeds half that value. For example use pigeonholing on the compact torus of phases to obtain returns arbitrarily close to the identity, and take multiples if an exact period occurs. The singular values of \(du\) are bounded above by compactness of \(M\). Their product is \(\sqrt H\), so at those times the least singular value has a fixed positive lower bound. This contradicts the displayed growth identity. This recurrence argument is the only change in the final sign check necessitated by allowing singular points of the coordinate tuple.

## 6. From the universal cover to the upper construction

For a closed surface the positive upper and fixed-step lower statements follow from [D](../dimensions_20261227/duality_max.md), [Q](../dimensions_20261227/duality_max_quotients.md) and [NH](../dimensions_20261227/duality_max_multiplicities.md) as in GS. In detail, on a flat surface a lifted Fourier support generating rank at most one forces every gradient expression into that same one-dimensional span of differential directions. Full rank at a single point thus gives rank two in Q. On the round sphere or its antipodal quotient the complete nonconstant band contains a separating first eigenspace, so the effective homogeneous dimension in NH is two. These arguments do not assume orientability. For a general product of dimension \(d\), [C](../dcet2/lead_cost.md) gives the lower bound \(d+1\) in both high-rank questions, since the \(d\) chosen gradient coordinates have joint range containing an open set. If a prescribed finite list has \(r\ge d+1\), the same reasoning excludes every \(n\le d\).

Suppose the universal cover has form (SA2). We prove the upper bound for **any** complete finite band, even without full gradient rank. Write \(\Gamma\) for the deck group and \(S\) for the product of spheres. The flat directions are the common kernels of the curvature operators. Within their orthogonal complement a nonzero tangent vector \(v\) lies in a single sphere direction exactly when the linear map \(w\mapsto R(w,v)v\) has rank one. Indeed on a round surface this rank is one for each nonzero component of \(v\), and ranks add across the factors. Hence every isometry preserves the flat directions and permutes the sphere distributions, with a permutation locally constant and therefore fixed. An isometry preserving these distributions acts separately on the factors by differentiating in the other directions. The full isometry group is thus contained in the product of the Euclidean isometry group and a compact group of sphere isometries and permutations.

The projection of \(\Gamma\) onto the Euclidean isometry group is discrete, since the inverse image in the product of any compact set there is compact, hence meets the discrete deck group in finitely many elements. Its kernel is finite and its action cocompact. By [Bieberbach's theorem, Theorem I](https://www.unige.ch/~bucherka/Affine/pdfAffine/BuserBieberbach.pdf#page=2) it has a finite-index lattice of translations. Take the subgroup lying above translations, preserving the sphere factors and their orientations and centralizing the finite kernel. It has finite index, by intersecting these finitely many finite-index requirements. Its commutators are central and lie in that finite kernel. Choose lifts \(g_1,\ldots,g_b\) of a basis of its translation image, and let \(m\) be a common even multiple of the kernel element orders. Then \([g_i^m,g_j^m]=[g_i,g_j]^{m^2}=1\). Their powers generate a finite-index subgroup projecting isomorphically onto a lattice. Passing to this subgroup gives a finite Riemannian cover \(Y\to M\) of the form
\[
        Y=(\mathbb R^b\times S)/\mathbb Z^b,\qquad
        n\cdot(t,\xi)=(t+2\pi n,\mathcal R(n)\xi)
\]
after a linear change of Euclidean coordinates. The rotations on each sphere preserve a common axis. Indeed commuting rotations including one of angle different from zero and \(\pi\) preserve that axis with orientation. If only identity and half-turns occur, replace the generators by their squares on all factors. This leaves the subgroup finite index. For \(b=0\) simply take the finite sphere-product cover, and for no spheres take a flat torus. No rationality assumption is made on the rotations.

Write \(\mathcal R(n)\) using angles \(2\pi (Bn)_\alpha\) on the spheres, with a real \(m'\)-by-\(b\) matrix \(B\), where \(m'\) counts the spheres. Take spherical harmonics \(Y_{\ell_\alpha,j_\alpha}\) with azimuthal integer order \(j_\alpha\), \(|j_\alpha|\le\ell_\alpha\). A complex orthonormal eigenbasis in probability volume consists of
\[
 e^{i(k-B^\top j)\cdot t}\prod_\alpha Y_{\ell_\alpha,j_\alpha}(\xi_\alpha),
   \qquad k\in\mathbb Z^b .
\]
Their invariance follows by cancellation of the two phase changes. For completeness and orthogonality, decompose first in the fiber harmonics on the Euclidean fundamental box. At fixed fiber label the displayed exponentials are a translated Fourier basis on that box. Their energies are
\[
            Q(k-B^\top j)+\sum_\alpha r_\alpha^{-2}
                                        \ell_\alpha(\ell_\alpha+1)
\]
for a positive definite quadratic form \(Q\). These energies plus one are comparable to the square of one plus the maximum of the \(d=b+2m'\) integral labels \((|k|,|j|,\ell)\), with componentwise absolute values. Indeed \(j\) is controlled by \(\ell\) and \(k\) by \(k-B^\top j,\ell\). The labels have uniformly bounded multiplicity and conjugate pairs have identical labels, so conversion to real sine and cosine combinations preserves the bounds.

Multiplication by a fixed eigenbasis function shifts the azimuthal indices by its own and changes each spherical degree by at most its own degree by the ordinary harmonic product rule and adjunction. The Euclidean frequency then shifts the integer \(k\) by precisely its own integer index. Absolute-value labels therefore change by a bounded distance under multiplication by any fixed finite spectral sum. Every observed function on \(M\) lifts to such a sum on \(Y\), since the cover intertwines Laplacians and all eigenspaces are finite dimensional.

Apply the commuting-extension version of [SF](../dimensions_20261227/duality_max_frame.md) to \(M\). Its isometry is pullback to \(Y\) followed by the real basis transform. Its self-adjoint matrices are the lifted multiplications on the entire cover space. They commute and have joint spectrum exactly the measured image by surjectivity and full support. The label size and displacement conditions have just been proved. In particular the finitely many surplus low modes of the cover are removed by SF's low-block correction. Merely restricting a stochastic upper construction on the cover to a smaller list of probes could retain an unwanted low eigenvector. SF gives precisely one realization in \(d+1\) coordinates at any prescribed positive spacing on each compact positive interval, with the original complete cutoff and mixed words. This finishes SA. \(\square\)

This also gives the upper option with uniform graph envelope \(C(1+R)^d L(1+R)\) for any nondecreasing finite \(L\ge1\) with \(\sum_j1/L(2^j)<\infty\), using the envelope version of SF. In the high-rank class with uniform finite row spectral supports the reciprocal condition is necessary by [O9](../dcet2/orders_return.md), since the gradient monomials from the common unit supply \(cR^d\) independent directions in every radius-\(R\) row span at all sufficiently large radii.

## 7. Relation to earlier homogeneous results

For ordinary products with no rotational twisting, the same sharp upper dimension follows already from D. In the fully normal homogeneous case the older [FO](../dimensions_20261227/duality_max_fock.md) and [SF](../dimensions_20261227/duality_max_frame.md) also give finite-dimensional common models on compact positive intervals. The contribution of [HB and HC2](hom_casimir.md) on this comparison is the general block criterion, arbitrary nested Casimir chains, uniform positive floors and all times on a common ray, rather than the mere finiteness of a compact-interval homogeneous realization. The sharp [dimension-seven result](../dimensions_20261227/duality_max_seven.md) already covers all normal homogeneous effective dimensions up to seven.
