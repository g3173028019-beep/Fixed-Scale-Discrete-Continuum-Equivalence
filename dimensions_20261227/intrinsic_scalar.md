# A singular scalar quotient with an exact four-dimensional test

This section treats positive-gap words of every length at one fixed heat step. The observed cutoff consists of the unit and a real eigenfunction. On its value interval the observable differential rank is one in the interior and zero at both ends. Nevertheless the data can force a minimum dimension of six. They can also distinguish two models having the same endpoint ranks and the same integer normal dimensions.

We use the reached representation of the [December 26 reverse theorem](../reconstruction_20261226/reverse.md). The nonnegative Laplacian convention is \(\Delta=-\operatorname{div}\nabla\). Assume that the canonical step is positive, injective and compact, that \(H=-\tau^{-1}\log T\) has a simple zero, and that the complete cutoff through \(\Lambda\) is \(\langle 1,f\rangle\) with \(Hf=\lambda f,\ 0<\lambda\le\Lambda\). Write \(A=A_f\). These are tests on the data. A full cutoff on the original discrete chain must of course be checked on that chain as well.

## The intrinsic interval class

Suppose \(A\) is bounded self-adjoint with spectrum \([a,b]\), \(a<0<b\). Require \(p(A)1\in\operatorname{Dom} H\) for all real polynomials and
\[
 H p(A)1=\big[\lambda x p'(x)-q(x)p''(x)\big](A)1,              \tag{1}
\]
where \(q\) is smooth on the closed interval, positive in its interior, with simple zeros at the endpoints. One may require \(1\) cyclic for \(A\), although the sufficiency proof will show why this is redundant in the passing cases. The function \(q\) is recoverable from \(p=x^2\) in the vector law. For definiteness require that this law have full support on \([a,b]\). No parametrization by a continuum point is given.

Set
\[
 s(x)=\int_a^x\frac{du}{\sqrt{q(u)}},\qquad L=s(b),\qquad X=s^{-1},
 \qquad
 k_-=\frac{-2\lambda a}{q'(a)},\qquad k_+=\frac{-2\lambda b}{q'(b)}.
\]
Both numbers are positive. Let \(w\) be the unique positive solution, normalized to integral one, of
\[
  (\log w)'=\frac{-\lambda X-X''}{X'},\qquad 0<s<L.             \tag{2}
\]
Near either end, writing \(t=s\) or \(t=L-s\) respectively,
\[
       w=c_\pm t^{k_\pm-1} W_\pm(t^2),\qquad
       c_\pm>0,\qquad W_\pm(0)=1,                              \tag{3}
\]
with \(W_\pm\) smooth and positive near zero. Indeed \(s\) near \(a\) is an odd smooth function of \(\sqrt{x-a}\) with nonzero first derivative, and similarly at \(b\) for \(L-s\). Thus \(X\) is smooth even in the distance from either end, \(X''=q'(X)/2\), and \(d\log w/dt=(k_\pm-1)/t+t\,B_\pm(t^2)\) for smooth \(B_\pm\). This proves (3) and integrability.

**Theorem I (scalar interval).** In the interval class, a closed connected smooth unweighted Riemannian realization in some finite dimension exists if and only if both \(k_-,k_+\) are positive integers. Every realization in dimension \(D\) satisfies \(D\ge\max(k_-,k_+)\). A realization exists in every dimension at least
\[
  1+(k_--1)+(k_+-1)+{\bf1}_{\{\min(k_-,k_+)=1\}}.             \tag{4}
\]
In dimension **exactly four**, the necessary and sufficient conditions are

1. \(k_-,k_+\in\{1,2,3,4\}\).
2. The unordered pair is different from \(\{3,4\}\).
3. If \(k_-=k_+=4\), then \(c_-=c_+\).

These statements preserve the given complete cutoff, including any prescribed finite threshold \(\Lambda\) satisfying the canonical cutoff condition. They use the interval data without prescribing a lift or a manifold. Smooth manifolds here can be nonorientable.

The statement also applies with \(f\) merely one specified eigenfunction of positive eigenvalue when no full cutoff is required. In that variant omit the condition on the spectrum through \(\Lambda\).

## Why the interval assumptions can themselves be forced

**Proposition I0.** For a complete band \(\langle1,f\rangle\) with \(f\) a nonconstant eigenfunction, suppose either of the following intrinsic conditions holds.

* The unit is cyclic for the single bounded self-adjoint operator \(A=A_f\).
* The vector \(A^2 1\) belongs to \(\operatorname{Dom} H\), and \(\lambda A^2 1-\tfrac12 H A^2 1\) lies in the \(L^2\)-closed span of the \(p(A)1\).

If there is any smooth closed connected realization, then **all** the interval assumptions before Theorem I hold. In particular the endpoints must be simple zeros and the coefficient must be smooth, even if the original test gives only a measurable function of the scalar value. Thus under either condition, failure of an interval assumption excludes a realization. Together with Theorem I and [the dimension classification](intrinsic_bundles.md) this is an if-and-only-if test for the entire class defined by either condition.

**Proof.** In a smooth realization the image of the reached space reduces actual multiplication by \(f\) and the Laplacian, as below. The second condition, which is automatic in the first case for such a realization, says
\[
                       |\nabla f|^2=Q(f)\quad\text{a.e.}
\]
for a Borel function \(Q\), by the spectral theorem on the cyclic subspace. The vector law has full support on the full range \([a,b]\), which is nontrivial with \(a<0<b\) because \(\int f=0\). The bounded self-adjoint restriction \(A\) has spectrum contained in this range and containing the support of that law.

Every interior level \(c\) has a regular point. For \(c\ge0\), choose a point of \(\{f>c\}\) sufficiently near its nonempty boundary. The ball centered there whose radius is its distance to the complement is contained in \(\{f>c\}\) and touches the level \(c\). Take the radius below the injectivity radius. The function \(f-c\) is positive inside, zero at the contact point and superharmonic for the ordinary divergence-of-gradient operator since \(\operatorname{div}\nabla f=-\lambda f<0\) there. The boundary point lemma gives a nonzero derivative. For \(c<0\) apply the same argument to \(-f\).

Near each such regular point use a submersion chart with first coordinate \(x=f\). By Fubini, for almost every \(x\) the continuous squared gradient is the same \(Q(x)\) at every transverse point of the chart. Restricting to a fixed transverse section gives a smooth representative \(q(x)\), positive after shrinking the chart. On overlapping value intervals representatives agree by almost-everywhere equality with \(Q\). They define a smooth positive function on \((a,b)\). At any regular point, even outside the selected charts, the submersion argument gives \(|\nabla f|^2=q(f)\). Regular points are dense because a constant value on any open set must be zero by the eigenfunction equation, and the regular-point conclusion on the interior extends to the closure of the regular set. More explicitly, if the closed critical set had an interior component, that component would have value zero, and some boundary point of the critical set at value zero would be approached by regular points. The positive \(q(0)\) contradicts vanishing of the gradient there. Hence there is no such component. This proves the identity throughout the interior levels, with no critical point there.

At a maximum \(\operatorname{tr}\operatorname{Hess} f=-\lambda b<0\), so a smooth curve through the point has strictly negative second derivative of \(f\) there. Parametrize it near zero so that \(f=b-t^2\), by factoring the double zero and changing parameter. The smooth function \(|\nabla f|^2\) along this curve equals \(q(b-t^2)\) for \(t\ne0\). It is even, hence smooth as a function of \(t^2\) up to zero. Its quadratic term is strictly positive because the Hessian applied to the curve tangent is nonzero. This gives a smooth extension of \(q\) with simple zero at \(b\). The same argument applies at \(a\). The chain rule gives (1) on all polynomials. This proves the proposition.

## What the step and the scalar force

In any smooth realization, the reached space reduces the heat step and the actual multiplier \(M_f\), by injectivity of the full smooth heat operator. Thus (1) at degree two implies everywhere
\[
                 |\nabla f|^2=q(f),\qquad \Delta f=\lambda f. \tag{5}
\]
The interval is the exact range, by full support of smooth volume. Conversely, the vector law \(\nu\) of \(A\) is fixed by (1). Applying \(H1=0\) and taking \(p'=\phi\) gives
\[
             \int q\phi'\,d\nu=\int \lambda x\phi\,d\nu
\]
for all smooth \(\phi\), by polynomial \(C^1\) approximation. In the open interval the distributional ODE \((q\nu)'=-\lambda x\nu\) gives
\[
    d\nu=Cq(x)^{-1}\exp\!\left(-\lambda\int_{x_0}^x u/q(u)\,du\right)dx .
                                                               \tag{6}
\]
This follows directly by an integrating factor. The interior law in \(s\) is proportional to \(w(s)\,ds\). The interior boundary terms in the integration by parts vanish, since \(q\,d\nu/dx\) has order \(t^{k_\pm}\). No endpoint atom can remain because \(\lambda a,\lambda b\) are nonzero. Normalization yields exactly \(w(s)\,ds\).

At any critical point differentiate the first identity of (5) twice. The metric Hessian endomorphism \(S\) satisfies \(2S^2=q'(f)S\). Taking \(\operatorname{tr}S=-\lambda f\) gives rank \(k_\pm\), hence integrality and the lower bound on dimension. The two critical sets are smooth submanifolds, of these codimensions, with nondegenerate normal Hessian. The following local argument supplies the detail even when a codimension is one.

At a minimum write \(g=f-a\) in local coordinates \((u,v)\) adapted to the nonzero and zero spaces of its Hessian. Solve \(g_u=0\) for \(u=U(v)\) and set \(h(v)=g(U(v),v)\). At the origin \(h,Dh,D^2h\) vanish. On this graph \(h\ge0\) and \(|Dh|^2\ge c h\) for some \(c>0\), by the simple zero of \(q\) and bounded coordinate metric. On a ball where \(\|D^2h\|\le\delta\), Taylor comparison at \(v-Dh(v)/\delta\) gives \(|Dh(v)|^2\le2\delta h(v)\) on the half ball. The comparison point stays in the ball by \(Dh(0)=0\). Choose \(2\delta<c\). Thus the graph is the entire minimum set locally. Apply the same proof to \(b-f\) at maxima.

The open regular region is a product \((0,L)\times N\) by the flow of \(\nabla s\), since \(|\nabla s|=1\) and closed subintervals have compact preimage. Close to either end the level is the unit normal sphere bundle of the corresponding critical set. For example the radial coordinate is distance to the minimum set, since the backward unit gradient curves are geodesics reaching that set in time \(s\), and \(|\nabla s|=1\) bounds the decrease along any path to the set. For the latter bound one can stop the path at its first small positive level and use the same estimate on regular subarcs. These conclusions also follow from the classical structure theory of transnormal functions. See [Ge and Tang, pp. 1–2](https://www.intlpress.com/site/pub/files/_fulltext/journals/ajm/2014/0018/0001/AJM-2014-0018-0001-a006.pdf#page=2) and [Qian and Tang](https://arxiv.org/abs/1303.6028) for the broader context.

When both codimensions are at least two, the regular region is connected. Indeed one can perturb a path between regular points to avoid the two submanifolds by transversality. Each critical set and \(N\) are then connected. In dimension four, an end of codimension four in this case is a single point, forcing \(N\cong S^3\). A codimension-three end would give an \(S^2\)-bundle over a circle, with fundamental group \(\mathbb Z\). This proves condition 2. When both ends are points the leading area of either distance sphere is \(|S^3|t^3\). Coarea and probability normalization give \(c_\pm=|S^3|/\operatorname{vol}M\), proving condition 3.

## A common construction and its spectral test

All the following metrics on the regular part have the form
\[
                  ds^2+h_s,\qquad d\operatorname{vol}_{h_s}
                         =C w(s)\,d\sigma_N,                  \tag{7}
\]
where \(\sigma_N\) is a fixed smooth volume on a closed connected \(N\), and \(C>0\) is constant. At the two ends we fill in smooth disk bundles or use a free reflection quotient as described below. Then \(f=X(s)\) is smooth on the filled space and (2) gives (5). The orthogonal projection onto radial functions is angular averaging at each \(s\). In these constructions this projection preserves smooth functions since a compact isometry group acts transitively on each regular level and extends to the caps. Equivalently use rotation groups of the round factors, or \(U(2)\) in the Hopf case, including the full orthogonal groups for the round factors as needed. Averaging therefore reduces the Laplacian. The radial operator is
\[
                     -w^{-1}(w\,\partial_s)'.
\]

We justify exact operator equality on the reached space. Smooth radial functions are a graph core for the radial Laplacian by averaging a full smooth core. A smooth radial function is even in \(t\) at both ends, by restriction to a normal line and, at a reflection cap, the symmetry of the quotient. It is therefore a smooth function of \(X\) up to both endpoints, since \(X-a\) and \(b-X\) have nonzero derivative as functions of \(t^2\) there. Polynomial \(C^2\) approximation on \([a,b]\) gives graph approximation by (1). Thus the radial operator on polynomials in \(X\) is essentially self-adjoint. Under (6) it agrees with (1). Its closure on the cyclic subspace of \(A\) is self-adjoint there and contained in the canonical \(H\), hence that subspace reduces \(H\) by the resolvent identity. It also reduces \(A\) and contains \(1\), so minimality of the reached representation makes it the entire reached space. This proves equality of all the prescribed words, and of the complete radial cutoff. The argument applies first to the filled models constructed below, so no self-adjoint boundary condition on an abstract interval needs to be imposed.

For the full cutoff it remains to push all eigenvalues on the orthogonal complement of the radial functions above \(\Lambda\). A sufficient condition is that the first positive angular eigenvalue of \(h_s\) exceed \(\Lambda\) uniformly, by integration of the angular Poincaré inequalities on mean-zero slices. We will also use a variant allowing a single small collar where \(w\asymp t\). With functions valued in \(L^2(N,\sigma_N)\), one has
\[
 \int_0^\delta w\|u\|^2
 \le C_0\int_\delta^{2\delta}w\|u\|^2+
                 C_0\delta^2\int_0^{2\delta}w\|u'\|^2.          \tag{8}
\]
Indeed compare \(u(t)\) with \(u(z)\) for \(z\in[\delta,2\delta]\) by the fundamental theorem of calculus and Cauchy–Schwarz with weight \(v\). The difference squared is at most \(\log(2\delta/t)\int_0^{2\delta}v\|u'(v)\|^2dv\). Integrate in \(t\) with weight \(t\) and average in \(z\) with weight \(z\). This proves (8) with a constant independent of small \(\delta\). If the angular gap off the collar is at least \(M\), then
\[
       \|u\|^2\le[(1+C_0)/M+C_0\delta^2]\,\mathcal E(u,u)
\]
on the nonradial subspace, in the same normalization on both sides. Choose \(\delta\) small and \(M\) large. This proves the required gap even if the angular geometry in the collar is large.

## Round product levels

For (4), take a product of round spheres, one \(S^{k_\pm-1}\) for each end with \(k_\pm>1\). If either end has \(k_\pm=1\), add just one \(S^1\). For a larger requested dimension add a small flat torus of the extra dimension, or take the product of the final closed manifold with that torus. At an end of codimension \(k>1\) collapse the corresponding round sphere with radius exactly \(t\) near zero, giving a smooth normal disk. At a codimension-one end use the quotient of the signed collar by \((t,z)\mapsto(-t,\iota z)\), where \(\iota\) is antipodal on a circle factor and the identity on the rest. It is free, and the metric coefficients extend evenly. The end is a smooth one-sided hypersurface.

Choose the remaining positive radii \(r_i\) so that
\[
                         \prod_i r_i^{m_i}=Cw,
\]
where \(m_i\) are the dimensions of the sphere factors. Near a collapsing end of codimension \(k\), there is at least one noncollapsing factor. Give all noncollapsing factors the same radius \((Cw/t^{k-1})^{1/p}\), where \(p\) is their total dimension. At a reflection end give all factors radius \((Cw)^{1/p}\), with \(p=\dim N\). Formula (3) gives smooth positive even extensions for the noncollapsing factors. Between collars set all radii to \((Cw)^{1/\dim N}\). Use smooth cutoffs to interpolate their logarithms on overlapping regions, preserving the required product. By taking the collars sufficiently short and then \(C\) sufficiently small, all radii are uniformly smaller than any prescribed positive bound. The round angular gap is then uniformly arbitrarily large.

For dimension four with both codimensions at most three, use \(N=S^1\times S^2\) regardless of the pair. At either end collapse the \(S^1\) for codimension two or the \(S^2\) for codimension three, even if the same factor is collapsed at both ends. Use the reflection construction for codimension one. The preceding argument applies verbatim.

## A point cap in dimension four

Suppose one codimension is four. Take \(N=S^3\) with its unit round metric split into the horizontal plane and unit circle direction of the Hopf fibration \(S^3\to S^2\). Denote the two summands by \(g_{\rm h}\) and \(\eta^2\), respectively. Put
\[
           h_s=A(s)^2g_{\rm h}+B(s)^2\eta^2,\qquad
           A(s)^2 B(s)=Cw(s),\qquad C=1/c_{\rm point}.
\]
At every point end put \(A=B=(Cw)^{1/3}\) near it. This is \(t\) times a smooth positive even function with value one at zero. It gives a smooth polar cap, since the deviation of the squared angular radius from \(t^2\) is \(t^4\) times a smooth function of \(t^2\). If both ends are points, condition 3 is exactly what makes one constant \(C\) work at both.

At a codimension-one end put \(A\) a small positive constant, \(B=Cw/A^2\), with the free reflection quotient using the antipodal map of \(S^3\). At a codimension-two end put \(B=t,\ A^2=Cw/t\) near zero. Here the smooth filling is the associated complex line disk bundle of the Hopf circle bundle. In a local gauge \(\eta=d\theta+\alpha\), the normal part \(dt^2+t^2(d\theta+\alpha)^2\) is smooth in Cartesian disk coordinates, and the horizontal coefficient is smooth positive even by (3). These constructions have the required transitive level actions.

To control the rest of the spectrum note the estimate
\[
                \lambda_1(h_s)\ \ge\ 2/A(s)^2.                \tag{9}
\]
On the unit round sphere the harmonics of degree \(\ell\ge1\) have spherical energy eigenvalue \(\ell(\ell+2)\). The Hopf circle weights \(m\) satisfy \(|m|\le\ell\) by the expression of homogeneous polynomials in \(z_j,\bar z_j\). Thus the horizontal energy on each weight is \(\ell(\ell+2)-m^2\ge2\), in the unit round norm. The volume of \(h_s\) is a constant multiple of the same volume on that slice, and the vertical energy is nonnegative. This proves (9).

Choose \(A\) as small as desired away from a possible codimension-two collar. This is compatible with the point caps by taking them short. Smoothly interpolate positive \(A\) on the interior, keeping it small outside that collar, and define \(B=Cw/A^2\). Formula (9) and, for the codimension-two collar, (8), give the full spectral requirement. The metrics are chosen at fixed positive sizes once the threshold is fixed. This finishes the proof of Theorem I.

## Two different dimension obstructions

For integers \(p,r\ge1\), take \(a=-p,\ b=r,\ q=(x+p)(r-x),\ \lambda=(p+r)/2\). Then \(k_-=p,\ k_+=r\). The law is the affine beta law with parameters \(p/2,r/2\). The operator is triangular on polynomials with diagonal \(j(j-1+\lambda)\), \(j\ge0\). Orthogonalizing the monomials diagonalizes it by symmetry. In particular \(\Lambda=\lambda\) gives exactly the stated band.

* For \((p,r)=(3,4)\), the minimum dimension is **six**. Dimension four fails by Theorem I. In dimension five the common connected regular level would be an \(S^3\)-bundle over a circle and an \(S^2\)-bundle over a closed connected surface. The first has fundamental group \(\mathbb Z\), the second the fundamental group of the surface, which is never \(\mathbb Z\) by the classification of closed surfaces. Formula (4) supplies dimension six.
* For \((p,r)=(4,4)\), dimension four works by symmetry. Keep \(a,b,\lambda\) and both endpoint derivatives fixed and change
\[
 q_\epsilon=(16-x^2)\,[1+\epsilon x(16-x^2)]
\]
for sufficiently small \(\epsilon>0\). From (6) and the identical leading change of variables at both endpoints,
\[
  \log(c_+/c_-)=-4\int_{-4}^4 x(1/q_\epsilon-1/q_0)\,dx
      =4\epsilon\int_{-4}^4\frac{x^2\,dx}{1+\epsilon x(16-x^2)}>0 .
\]
The minimum dimension becomes **five**. For the upper bound use the round product construction with \(S^3\times S^1\) collapsing the \(S^3\) at both ends. The fixed complete cutoff \(\Lambda=4\) works as explained next.

For these perturbed examples the radial monotone eigenfunction still gives the first positive radial eigenvalue, with multiplicity one. Indeed, for any smooth radial eigenfunction \(v\) of positive eigenvalue \(\alpha\), denote \(h=v'\) and \(g=X'>0\) in the interior. Both satisfy the differentiated radial equation with potential \(-(\log w)''\), at \(\alpha\) and \(\lambda\), respectively. Subtraction and integration by parts give
\[
          (\alpha-\lambda)\int w h^2
                     =\int w g^2\, |(h/g)'|^2 .
\]
The boundary terms vanish by (3) and by smooth evenness of \(v,X\), with \(g\) vanishing to first order. Hence \(\alpha\ge\lambda\), with equality only for \(v\) proportional to \(X\) after removing the constant. Smooth radial eigenfunctions exhaust the radial spectrum by the compact smooth construction above.

Both examples admit fixed countable reversible realizations for all positive-gap words by the [December 26 atomic construction](../reconstruction_20261226/audit.md). The dimension obstructions refer to smooth targets of those words. They do not identify a graph growth exponent or prescribe a point correspondence.

## A fixed bounded-degree chain even when every smooth dimension fails

For the unperturbed beta family the parameters \(p,r\) can be arbitrary **positive real numbers**. At any prescribed time \(\tau>0\) and elementary edge length \(a_0>0\) there is a countably infinite bounded-degree graph with a finite-propagation reversible positive semidefinite stochastic transition, exactly the two-dimensional cutoff through \(\lambda\), and precisely the interval words at every strictly positive gap. If either parameter is nonintegral, no closed smooth manifold in any dimension realizes those same observations. For \(p=3,r=4\) the same construction gives the example of minimum smooth dimension six.

Here are the details needed to apply the proof of [Theorem TN](../reconstruction_20261226/dimension_bands_sphere.md) to this singular interval. In \(L^2(\nu)\) take normalized real orthogonal polynomials \(P_j\), of exact degree \(j\), starting with \(P_0=1\). Their completeness follows from uniform polynomial approximation. Symmetry and triangularity give the eigenvalues \(E_j=j(j-1+\lambda)\) as before and define a self-adjoint diagonal operator on its natural domain. The label is \(j\) on nonconstant modes. Multiplication by the first mode changes that label by at most one by orthogonality, including the constant transition if it is labeled zero.

On every compact complex disk the \(P_j\) have suprema at most \(C\exp(Cj)\), with \(C\) allowed to depend on the disk and the two parameters. Indeed restrict to a fixed inner subinterval where the density is bounded below. The ordinary Lebesgue \(L^2\) norms there are bounded. Expand in affine normalized Legendre polynomials on that subinterval. Their recurrence gives an exponential bound on the disk, with the normalization factor of order \(\sqrt{j+1}\) absorbed by the exponential. The coefficients in the expansion are bounded by the preceding \(L^2\) bound. Thus
\[
       K_t(x,y)=\sum_{j\ge0}e^{-tE_j}P_j(x)P_j(y)
\]
is entire in the two variables for \(t>0\), and \(\sum_j e^{-tE_j}\|P_j\|_\infty^2<\infty\) on the real interval.

The kernel is nonnegative. For polynomial nonnegative initial data its solution is a finite sum and satisfies \(\partial_t u=q u''-\lambda x u'\). At a spatial minimum the right side is nonnegative, including at the endpoints by the inward drift. Adding \(\epsilon(1+t)\) and excluding a first zero proves preservation of nonnegativity. Approximate any nonnegative continuous initial function by squares of polynomials, using uniform approximation of its square root. Continuity and full support yield pointwise kernel nonnegativity. For each \(x,y\), the functions \(K_{t/2}(x,\cdot)\) and \(K_{t/2}(\cdot,y)\) are analytic, nonnegative and have integral one. Their positive sets therefore intersect on an open set. The semigroup identity gives \(K_t(x,y)>0\), hence a strictly positive minimum on the compact square.

These are exactly the heat kernel and summability inputs of TN. Its finite conditional cubature uses only compactness of the value space and continuity of the active functions, valid here. All remaining steps of TN use only the real orthonormal basis, the bounded label change, the bound on the number of modes per label (here one), the kernel estimates above and the spectral gap above the cutoff. Applying that construction on this interval therefore gives the claimed graph. The scalar in (1) is \(x\), obtained by multiplying \(P_1\) by its fixed normalization factor and choosing sign. Its multiplier is cyclic on the interval by polynomial density, and the strictly positive continuum step implies that all of this space is reached. The canonical representation of the graph is consequently the claimed interval representation.
