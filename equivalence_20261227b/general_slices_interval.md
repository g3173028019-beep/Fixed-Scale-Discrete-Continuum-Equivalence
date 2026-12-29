# A boundary-jet dichotomy for an arbitrary smooth positive interval weight

28 December 2026. This gives the endpoint argument used by [GS Section 7](general_slices_product.md). It also gives an exponential-growth obstruction on a regular weighted Neumann interval from a single odd derivative of its density. The interval is the continuum being observed, with no assumed smooth completion across its two ends.

## 1. Statement

Let \(j(s)>0\) be smooth up to both ends of \([0,L]\), with probability proportional to \(j(s)\,ds\), and let
\[
        H=-\partial_s^2-h\partial_s,\qquad h=j'/j ,
                    \qquad u'(0)=u'(L)=0
\]
be the self-adjoint weighted Neumann Laplacian. Fix \(K=e^{-\tau H}\), \(\tau>0\), and any nonconstant real eigenfunction \(f\) of positive energy \(\lambda\).

**Theorem GI.** If at least one odd Taylor coefficient of \(j\) at either endpoint in inward distance is nonzero, there is an integer \(D\) depending on the interval and \(f\) such that every reversible countable positive-mass realization of the scalar words at strictly positive integer waits, all orders, satisfies
\[
                      |B_{D+k}(x)|\ge D+2^k
                     \qquad(x\text{ arbitrary},\ k\ge0).
 \tag{GI1}
\]
This uses absolute integrability of the measured words and no common amplitude bound. It holds also if these scalar observations are retained on one factor of a product, simply by restricting to them.

If every odd jet vanishes at both ends, reflection gives a smooth positive periodic density. The scalar comparison then has the obstruction of [LS](line.tex). On a product with the normal homogeneous companion of [GS](general_slices_product.md), the lower bound (GS1) holds for **every** such smooth positive Neumann density by the two alternatives. A singular endpoint at which \(j\) vanishes is outside this jet argument. The smooth-source version of GS already includes interval quotients coming from such sources.

## 2. Compatibility of the jets

Choose the inward coordinate at an offending endpoint and call it \(s=0\). The first nonzero even Taylor coefficient of \(h\) occurs at order \(2l\) for some finite \(l\ge0\). Indeed \(j\) is positive and \(\log j\) has a nonzero odd jet exactly when \(j\) does. Write \(h_{2l}\ne0\) for the coefficient using Taylor series divided by factorials. In a reversed inward coordinate use the reflected density and its own logarithmic derivative.

Every \(v\in\operatorname{ran}K\) is smooth and satisfies
\[
               ((\partial_s^2+h\partial_s)^a v)'(0)=0
                                \qquad(a=0,1,\ldots).
 \tag{GI2}
\]
This is the Neumann condition on every power of \(H\), since heat maps into all their domains. No nonzero heat vector can vanish to infinite order at this end. If \(v=K u\) were flat there, the analytic function \(t\mapsto(e^{-tH}u)(0)\) for \(t>0\) would have every derivative zero at \(\tau\). Analyticity follows from the spectral theorem and continuity of the trace in the graph norm of \(H\) by the one-dimensional elliptic estimate. For the latter one may first control the weighted \(L^2\) norm of the derivative by the energy form and then use \(u''=-Hu-hu'\). Isolating the lowest nonzero spectral component as \(t\to\infty\) gives a Neumann eigenfunction vanishing at zero, impossible by the ordinary differential equation and its zero derivative there. The eigenvalues are simple by the same initial-value uniqueness.

Let \(v\) vanish to a positive finite order at zero and satisfy (GI2). Its order is even, say \(2m\) with \(m\ge1\), since at order \(2m+1\) the pure second derivatives in (GI2) with \(a=m\) would already give a nonzero value and every other term would vanish. Put \(v_{2m}=a\ne0\) in the Taylor coefficient notation. All odd coefficients of \(v\) below degree \(2m+2l+1\) vanish. At the first possible odd degree one has
\[
     v_{2m+2l+1}=-a h_{2l} C_{m,l},\qquad
     C_{m,l}=\frac{(2m)!}{(2m+2l+1)!}
               \sum_{i=1}^m\frac{(2i+2l-1)!}{(2i-1)!}.
 \tag{GI3}
\]

To verify this, work with finite Taylor jets in (GI2), taking \(a\) there to be a nonnegative integer index independently of the leading coefficient above. On a monomial the term \(h_b s^b\partial_s\) in place of \(\partial_s^2\) costs \(b+1\) extra degrees in the output. To contribute an odd power from an even input, the total extra cost must be odd. The least possible such cost is \(2l+1\), attained only by a single insertion of \(h_{2l}s^{2l}\partial_s\). At every odd degree before \(2m+2l+1\) the condition (GI2) therefore kills that coefficient by induction, because all lower odd coefficients were already zero. At degree \(2m+2l+1\), use \(m+l\) applications of the differential expression. Its linear output coefficient receives the pure term \((2m+2l+1)!v_{2m+2l+1}\) and the terms with one such insertion starting at \(a s^{2m}\). If \(m-i\) second derivatives precede the insertion, the monomial at that point has degree \(2i\), and the remaining \(i+l-1\) second derivatives reduce the inserted term to degree one. Its coefficient is
\[
                     a h_{2l}(2m)!
                            \frac{(2i+2l-1)!}{(2i-1)!} .
\]
Summing from \(i=1\) to \(m\) proves (GI3), including \(l=0\).

## 3. A finite-dimensional space of allowable products

The difference \(f-f(0)\) has exact order two, since \(f'(0)=0\), \(f(0)\ne0\) and \(f''(0)=-\lambda f(0)\ne0\). It lies in \(\operatorname{ran}K\). Suppose \(v\) and \(fv\) both lie in this range and \(v\) has order \(2m\ge2\) as above. Then \((f-f(0))v\) also lies in the range and has order \(2m+2\). Applying (GI3) to all three functions, and comparing the first possible odd coefficient in the product, gives
\[
                       C_{m+1,l}=C_{m,l}+C_{1,l}.
 \tag{GI4}
\]
There are no other contributions at this degree since each factor has all the preceding odd coefficients zero. The sum in (GI3) instead gives
\[
 C_{m+1,l}=
  \frac{(2m+2)(2m+1)}{(2m+2l+3)(2m+2l+2)} C_{m,l}
             +\frac{2m+2}{(2m+2l+3)(2m+2l+2)} .
\]
Since \(C_{m,l}>0\), the increment is at most \(1/(2m+2)\). But \(C_{1,l}=2/((2l+2)(2l+3))>0\). Thus (GI4) is impossible for all sufficiently large \(m\).

Choose \(m_*\ge1\) large enough that \(1/(2m_*+2)<C_{1,l}\). The map to jets of degrees \(0,\ldots,2m_*-1\) is injective on
\[
                 \mathcal D=\{v\in\operatorname{ran}K:
                                        fv\in\operatorname{ran}K\}.
\]
Indeed a nonzero element in its kernel has a finite first nonzero Taylor order by the heat argument and its order would violate (GI4). In particular \(\dim\mathcal D\le D=2m_*\).

## 4. Consequence for row propagation

For any radius with finite ball let \(E_R\) denote the span of the scalar reached rows at distance at most \(R\) from \(x\), and \(d_R=\dim E_R\). Infinite balls cause no issue for the bound at those or larger radii. At finite radii the half-word isometry and the finite-row calculation of LS give \(K E_R+f K E_R\subseteq E_{R+1}\) whenever that next ball is finite. All rows pair to one with the unit. As in [HA](lead_analytic.md), the map \(K E_R\to E_{R+1}/K E_R\) given by multiplication by \(f\) has kernel contained in \(\mathcal D\). Hence
\[
                        d_{R+1}-d_R\ge d_R-D.
\]
Also \(d_{R+1}\ge d_R+1\), because otherwise \(K E_R\) would be a nonzero finite-dimensional invariant space for multiplication by \(f\). This multiplication has no eigenvector. A critical point of \(f\) is nondegenerate by the eigen-equation and uniqueness, and every level has measure zero. As \(d_0=1\), we obtain \(d_D\ge D+1\). The recurrence doubles \(d_R-D\) thereafter, proving (GI1).

When all odd jets of \(j\) vanish at both ends, its reflected extension to the double is smooth. The same reflection gives a smooth eigenfunction by uniqueness for the regular differential equation with the reflected coefficients and Neumann initial data. The even subspace of the circle carries the original interval heat and multiplication. The warped smooth realization of GS Section 7 now gives the claimed alternative. \(\square\)

The [finite diagnostics](general_slices_checks.py) verify 91 exact instances of the boundary-jet coefficients and the recurrence with odd lower-order drift terms present. The proof uses only the eventual inequality of the coefficients and does not need a bound uniform in the first offending Taylor order.
