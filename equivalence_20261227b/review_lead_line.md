# Independent review and a necessary analytic quotient for linear growth

**Verdict.** I found no blocking flaw in [Theorem L](lead_line.md), including the extension through disconnected levels. I obtain the following additional conclusions under its hypotheses.

* The **unsmoothed** row space \(E=\bigcup_R E_R\) itself has rank at most \(\lfloor c_o\rfloor\) over \(\mathbb R(f)\), and \(\dim_{\mathbb R}(E/KE)\le\lfloor c_o\rfloor\).
* The space of connected components of levels is a compact interval or circle with its intrinsic arclength. Its density and the eigenfunction \(f\) are real analytic in arclength, with an explicit power of the distance at each interval endpoint. This holds for smooth initial metrics, with no assumption of analyticity of the metric transverse to the quotient.
* After taking account of any further symmetries invisible to the observations, the reached space is exactly the space of functions on a weighted interval or a weighted circle. For a first positive \(f\) the interval case has simple reached spectrum and one sheet over the interior of the scalar range. The circle case has two sheets and multiplicity two for multiplication by \(f\).

The [complex-continuation argument](line_analytic_ode.md) further reduces a repeated complete first level to the flat circle and excludes it on a separated bounded-jump line. It also excludes regular-singular coefficient classes, including squarefree polynomial interval coefficients of degree at least three. These are necessary conditions. They do not assert that every remaining analytic interval or circle admits a discrete line realization.

## 1. Audit of the rank and geometric steps

The finite liminf at one center implies that every ball at that center is finite. By connectedness all vertices are eventually included. The evaluation rows have dense span by the isometry, so the spans of their heat images are dense as well. A level of a positive-energy eigenfunction has volume zero. At value zero this uses strong unique continuation. At a nonzero value the eigen-equation already precludes infinite-order contact with a constant. The finite-order points are covered by countably many smooth hypersurface charts obtained from derivatives. Thus localization at all nonzero polynomials in \(f\) is injective on the entire space. The common-denominator computation in (L3) is valid because each field coordinate axis has a pure polynomial multiple in the image. Increasing the largest leading exponent on each such axis gives the required independent directions modulo the original real space.

The multiplicity estimate is made before closure. Truncating the finitely many rational coefficients simultaneously gives a valid \(L^2\) approximation on their common bounded-value set, since the combination there equals the original vector. On compact regular product boxes, transverse \(L^2\) convergence along a subsequence holds for almost every scalar value. The span of finitely many restrictions is closed on each slice. The commutator used for \(a=|df|^2\) acts first on smooth reached vectors and extends there by boundedness of the resulting smooth multiplier. Smooth reached vectors are dense by spectral truncation, and the multiplier is self-adjoint. This proves reduction by \(M_a\) as well as membership of all powers of \(a\). The same argument with an observed letter gives the stated differential conclusions for the observations. There is no initial assumption that powers of arbitrary reached vectors belong to the reached space.

At a critical zero, the first nonzero homogeneous term of \(f\) is a nonconstant harmonic polynomial \(P\). Contracting the lowest wedge identity with the radial field gives
\[
        kP\,d|\nabla P|^2=(2k-2)|\nabla P|^2\,dP .
\]
The boundary point lemma can be applied to a ball about a positive point with radius its distance to the zero set. This gives a regular zero approached from the ball, contradicting the constant ratio on its positive component. In dimension one there is no nonzero harmonic homogeneous term of degree at least two.

At any other critical point the leading identity is \(Sv\wedge S^2v=0\) for every tangent vector \(v\). Applying it to the sum of two orthogonal eigenvectors forces any two nonzero eigenvalues to coincide. The trace \(-\lambda f(p)\) ensures a nonzero cluster of rank \(k\). In a smooth frame for the corresponding projection \(\Pi\), the derivative at \(p\) of \(\Pi\nabla f\) is \(\Pi S\) since the gradient vanishes. The derivative remains surjective onto the \(k\) frame coordinates nearby. The zero set cannot contain an open set. At each regular point the gradient is an eigenvector, and the two alternatives for the projection are locally constant on the regular set by continuity of \(|\Pi\nabla f|/|\nabla f|\). Thus the zero-projection alternative is impossible. The critical set is locally the submersion zero set, with definite normal Hessian. The resulting compact submanifold has only finitely many connected components, by a finite cover by neighborhoods each meeting just one component.

Along such a component \(C\) the value \(f_*\), rank \(k\) and normal Hessian eigenvalue \(\xi=-\lambda f_*/k\) are constant. On a normal tube the inward unit gradient differs from minus the radial field by \(O(s)\), uniformly as distance \(s\) tends to zero. The normalized gradient has zero covariant acceleration because the Hessian sends the gradient to a multiple of itself. Its inward flow reaches the critical set in at most \(2s\) for small \(s\). The geodesic extends to that endpoint, where the tangential component of its velocity is zero by the uniform estimate. Shrink the tube so that this length is below the tubular radius. Uniqueness of the normal tubular representation then makes the geodesic radial and the length exactly \(s\). This justifies the tube argument without assuming a common scalar speed on different sheets.

## 2. A global one-dimensional space and the averaging projection

Collapse each **connected component** of each level to one point, writing \(Q\) for the quotient. At a given critical value the definite tubes separate all critical components from the regular part of the level. The remaining regular part is compact, and its components are finitely many compact hypersurfaces. At other values compactness gives the same finiteness. Flowing a compact regular component a short signed normal distance gives a strip of full regular components. A parallel leaf is open and closed in its level, as it is a compact hypersurface of regular points of the same dimension. A sufficiently small critical tube is also saturated by full components, with one branch for connected normal sphere bundle and two branches otherwise.

These strips and tubes separate distinct points of the quotient with the same scalar value by disjoint saturated neighborhoods. Different values are separated by the scalar function. Thus \(Q\) is Hausdorff. Each strip gives an open interval chart in signed arclength since the speed is constant on each component. A rank-one critical component with two normal components gives another signed interval chart. A connected normal sphere bundle gives a half-interval chart. The local maps are quotient coordinates by the product strips and the radial tube maps, including at the collapsed central submanifold. Coordinate changes are translations or reflected translations, since both normal coordinates have gradient norm one on the overlap. Compactness gives a finite atlas. The resulting compact connected one-manifold is a circle or a closed interval. This also shows exactly how regular components at a singular value fit into the quotient.

In a regular strip the volume density factors as \(J(s,y)=j(s)J_0(y)\) by the eigen-equation and \(F'(s)\ne0\), writing \(f=F(s)\). The conditional law on each connected leaf is the normalized area law. Surface area and scalar disintegration differ by a factor constant on the leaf. They do **not** have to agree across two different components of the same level. The tube limit determines the law as the normalized induced measure on \(C\) times the uniform angular measure on its normal sphere bundle component. This defines one orthogonal projection on all of \(L^2\), by ordinary integration in the quotient charts. The formulas agree on overlaps because they average over the same entire leaf. The critical sets are null.

In the connected-sphere case the average is even and smooth in signed radius by integrating a smooth pullback to the normal sphere bundle and using the antipodal involution. For a one-sided normal line the two normal choices belong to the same connected cover, so the same verification applies. For a two-sided hypersurface a choice of one normal gives both averages by a single signed expression on \(C\). The limiting law on either side is the same normalized induced volume there. An even smooth function of signed distance gives a smooth radial function at an origin of any codimension by Taylor expansion with derivatives. These facts verify the claimed preservation of smoothness by the projection. On a regular strip the tangential Laplacian integrates to zero on each connected compact hypersurface, and the normal derivatives commute with the fixed conditional measure. Hence the projection commutes with the Laplacian on smooth functions, and with the heat operator by its action on eigenspaces. All observed multipliers preserve its range. This proves inclusion of the reached space in the basic space without treating the whole scalar level as one leaf.

Write the quotient probability measure as \(j(s)\,ds\). Its density is positive smooth at regular points and across a two-sided critical hypersurface, by integration of the smooth signed strip density. At a half-interval end it is \(s^{k-1}\) times a smooth positive even factor by the polar Jacobian and angular integration. On regular arcs its positive Laplacian on basic functions is
\[
                 L v=-v''-(j'/j)v' .
\]
Restriction of any smooth basic eigenspace to one strip is injective by unique continuation on the original connected manifold. Initial value and first derivative on that strip determine the solution. This proves the dimension bound two, with no extra multiplicity from separate components.

If \(Q\) is an interval, every basic eigenspace is already simple. At one endpoint \(v\) is smooth and even, so \(jv'\to0\). Integration of \((jv')'=-\nu jv\) yields
\[
            |v'(s)|\le C\nu s\,\sup_{0\le t\le s}|v(t)|
\]
because \(j(s)\asymp s^{k-1}\). If \(v(0)=0\), integration once more makes the solution identically zero on a short interval, hence everywhere by unique continuation. Thus one endpoint value determines the eigenfunction, including at singular endpoints.

## 3. Finite defects before smoothing

Let \(E_R,d_R\) be as in Theorem L, \(E=\bigcup_R E_R\), and \(W=KE\). The unit row relation gives \(W\subset E\). For
\[
            p_R=\dim_{\mathbb R}\big(E_R/(E_R\cap KE)\big)
\]
one has \(d_{R+1}\ge d_R+p_R\), since \(E_R+KE_R\subset E_{R+1}\) and \(K\) is injective. The \(p_R\) are nondecreasing. Telescoping and taking the liminf gives
\[
                  \dim_{\mathbb R}(E/W)\le\lfloor c_o\rfloor . \tag{RL1}
\]
For the stronger rank assertion let \(\mathcal V\) be the span over \(\mathbb R(f)\) of \(W\) in the localized module. Put \(a_R=\dim_{\mathbb R}(E_R/(E_R\cap\mathcal V))\). Since \(KE_R+fKE_R\) is contained in both \(\mathcal V\) and \(E_{R+1}\), (L3) gives
\[
                 d_{R+1}-d_R\ge q_R+a_R .
\]
Both summands are nondecreasing. A field basis of \(W\) together with real representatives of a basis of \(E/(E\cap\mathcal V)\) spans the field span of \(E\). Thus its rank is at most \(\sup_R(q_R+a_R)\le\lfloor c_o\rfloor\).

There is a further analytic consequence of (RL1). Define
\[
           W^\flat=\{u\in W:fu\in W\}.
\]
This has finite real codimension in \(W\), since \(fW\subset E\) and one need only take the kernel of \(W\to E/W\). The space \(W\) approximates every smooth reached function in every smooth seminorm. Indeed finite spectral truncations of such a function converge in those norms by elliptic regularity. A finite truncation is \(K\) applied to a reached vector, and \(K\) maps the dense real row span to a dense set in its range in all smooth norms by heat smoothing.

At any chosen point of \(Q\), jets along one normal geodesic are continuous smooth seminorms. Jets of \(W\) have dimension tending to infinity with jet order, since their finite-dimensional images contain those of all the polynomials in \(f\). The latter belong to the smooth reached space. The vanishing order of \(f-f_*\) at the chosen point is one at regular points and two at critical points. In particular one can select \(u\in W^\flat\) vanishing to some **finite** order \(r\ge2\) at the point. To see this, take the jet order large enough that its image has dimension greater than \(\dim(E/W)+2\), then impose the kernel condition defining \(W^\flat\) and the two zero jets. This works even if every candidate vector with a heat-smoothed product has a common zero there.

## 4. A necessary analyticity theorem, including the singular levels

**Theorem RL.** Under Theorem L, the function \(f=F(s)\) in quotient arclength is real analytic at every point. The same holds for the density \(j(s)\) in the interior. At an interval end of codimension \(k\), in distance \(s\) from that end,
\[
                  j(s)=s^{k-1}J(s^2),\qquad J(0)>0             \tag{RL2}
\]
with \(J\) real analytic. Every reached heat vector in \(\operatorname{ran}(K|_{\mathcal H})\) is real analytic in these coordinates, and even at each endpoint.

**Proof.** Work near one chosen point, with a smooth coordinate \(x\) zero there, signed at interior points and one-sided at interval ends. Arrange
\[
                  f=f_*+\varepsilon x^h,\qquad
              h\in\{1,2\},\qquad \varepsilon\in\{1,-1\}.
\]
At a regular point take \(h=1\). At a critical point \(h=2\) works by factoring the nondegenerate second-order zero in signed arclength and taking the positive square root of the nonzero factor. At the endpoint one can extend in signed distance and choose \(x\) odd. In this coordinate \(a=(dx/ds)^2\) is smooth and strictly positive. The eigen-equation for \(f\) determines the first-order coefficient of \(L\) on the punctured coordinate interval:
\[
             L v=-a v''+
           \left(\frac{(h-1)a}{x}
                 +\frac{\varepsilon\lambda f}{h x^{h-1}}\right)v',
                                                                  \tag{RL3}
\]
where primes in the proof indicate \(x\)-derivatives. This description does not assume smooth invertibility of \(f\) at its extrema.

Take the vector \(u\) of Section 3 of exact order \(r\ge2\), and put \(v=x^h u=\varepsilon(f-f_*)u\). Both are in \(W\) and hence are heat vectors at the fixed positive time. Write \(u_l=L^l u,\ v_l=L^l v\), using smooth basic representatives furnished by the actual manifold Laplacian, with \(l\ge0\). The product rule gives
\[
       x^h u_1+\varepsilon\lambda f u_0-v_1
                                      =2h a x^{h-1}u_0'.        \tag{RL4}
\]
The right side has exact order \(r+h-2\). We use both towers in (RL3)–(RL4) to recover \(1/a\) analytically. The following estimates are a regular-singular version of the heat-jet argument of [C1](../reconstruction_20261226/dimension_count.md).

For either tower \(w=u,v\) put \(r_u=r,\ r_v=r+h\) and
\[
 \begin{split}
       n_l^w&=\max(r_w-2l,0),\qquad e_l^w=\max(n_l^w-1,0),\\
       X_l^w&=x^{-n_l^w}w_l,\qquad Y_l^w=x^{-e_l^w}w_l'.
 \end{split}
\]
All these variables are smooth. In fact (RL3) lowers a zero of order at least two by at most two, and every iterate is smooth on the normal geodesic. The multipliers with exponent zero require no division. In these variables
\[
 \begin{split}
    D&=X_1^u+\varepsilon\lambda f x^{2-h} X_0^u-X_1^v,\quad Z=D^{-1},\\
    H&=1/a=2hY_0^u Z .
 \end{split}                                                     \tag{RL5}
\]
Here \(D\) is the left side of (RL4) divided by \(x^{r+h-2}\), so \(D(0)\ne0\) and all variables are smooth on a fixed smaller closed coordinate interval.

Suppress the superscript \(w\) on a single tower. Direct substitution gives the system
\[
 \begin{split}
  x X_l'&=-n_l X_l+x^{1+e_l-n_l}Y_l,\\
  x Y_l'&=\left(h-1-e_l+\varepsilon\lambda f H x^{2-h}/h\right)Y_l
                                -x^{1+n_{l+1}-e_l}H X_{l+1}.
 \end{split}                                                     \tag{RL6}
\]
Every exponent is a nonnegative integer. Include \(x\) itself as an unknown with \(x\,\partial_x x=x\), and use \(xZ'=-Z^2(xD')\) with (RL6) substituted into the derivative of (RL5). This gives fixed polynomial right sides, with uniformly bounded coefficients, degrees and numbers of terms over both towers. There is no division by a function that vanishes at the origin.

Here is a derivative majorant proving convergence at that origin. Take a fixed integer \(J_0>r+h+2\). Give \(Y_l\) weight \(\max(l-J_0,0)\), \(X_l\) weight \(\max(l-J_0-1,0)\), and \(x,Z\) weight zero. For \(l>J_0\) use the ordinary equation \(X_l'=Y_l\) in place of the first equation of (RL6). All other equations have the form \(xU'=P_U\). For an unknown \(U\) of weight \(s_0\) every monomial of \(P_U\) has at most one positive-weight factor, of weight at most \(s_0\). In particular \(X_{l+1}\) has just the weight of \(Y_l\). In the ordinary equation the weight increases by exactly one on the right.

For each fixed \(k\), the \(C^k\) bounds on the unscaled towers and their first derivatives are at most \(C_k B_0^l l!\), with \(B_0\) independent of \(k\). Indeed use one half of the fixed heat time for smoothing to \(C^{k+1}\) on the ambient manifold and the other half for the bound \(\sup_{\nu\ge0}\nu^l e^{-\tau\nu/2}\le l!(2/\tau)^l\), then restrict along the chosen geodesic and change smooth coordinates. Only finitely many low variables are rescaled at the origin. Fix \(B>\max(1,B_0)\). The finite shifts between \(l\) and the weights cost only polynomial factors absorbed by this choice. In particular for suitable \(C\ge1\) the bounds
\[
        \|U^{(k)}\|_\infty
           \le C A_0^k B^{s_0}\frac{(k+s_0)!}{(k+1)^2}          \tag{RL7}
\]
hold at \(k=0\), and for each fixed \(k\) the supremum \(M_k\) of the ratios of left to right is finite for any \(A_0\ge1\).

Assume (RL7) through order \(k-1\). The Leibniz rule, together with
\[
 {k\choose i}\,i!\,(k-i+s_0)!\le(k+s_0)!,\qquad
 \sum_{i=0}^k\frac{1}{(i+1)^2(k-i+1)^2}\le\frac{16}{(k+1)^2},
\]
shows that \(\|P_U^{(k)}\|_\infty\) is bounded by \(C_*\max(1,M_k)\) times the right side of (RL7). The constant \(C_*\) is independent of \(k,l,A_0\). Indeed only one factor in any differentiated monomial can receive all \(k\ge1\) derivatives, and the displayed convolution estimate can be applied successively with the possible positive-weight factor retained as the weighted one. For an equation \(xU'=P_U\), differentiating \(k\) times gives \(x(U^{(k)})'+kU^{(k)}=P_U^{(k)}\). Integrate along \(tx\), \(0\le t\le1\), to obtain
\[
                 U^{(k)}(x)=\int_0^1 t^{k-1}P_U^{(k)}(tx)\,dt.
\]
This gains a factor \(1/k\) even at the origin. In the ordinary equations \(X_l'=Y_l\), the bound through order \(k-1\) gives a ratio at most \(4B/A_0\) by the weight shift. Consequently
\[
      M_k\le\max\!\left(\frac{4B}{A_0},
                     \frac{C_*}{k}\max(1,M_k)\right).
\]
Choose \(A_0\ge4B\) large enough for (RL7) at the finitely many orders \(k\le2C_*+1\), possible by the fixed-order estimates. At all subsequent orders the last inequality and finiteness of \(M_k\) imply \(M_k\le1\) by induction. This closes the majorant without needing a priori analytic coordinates or a nonsingular value of \(u\) at the chosen point.

In particular the weight-zero variables are analytic by Taylor's formula, including a one-sided analytic extension at an endpoint. Hence \(H=1/a\) is analytic by (RL5). The arclength derivative \(ds/dx\) is one of the two analytic signs of \(\sqrt H\), so \(x\) and \(F\) are analytic functions of arclength. Any additional heat vector can be included as one more tower with \(n_l=e_l=0\) throughout. Its equations use the same recovered \(H\), and the same proof gives its analyticity, with evenness at an endpoint from the smooth radial representation.

Finally \(j'/j=-(F''+\lambda F)/F'\) away from extrema, now using arclength derivatives. At an extremum of normal rank \(k\), the residue at the simple zero of \(F'\) is \(k-1\), since \(F''(0)=-\lambda f_*/k\). At an interior two-sided extremum this removes the pole, leaving the same analytic coefficient on both sides and the same positive value of \(j\) by continuity. At an endpoint \(F\) is even, so the remaining analytic part of \(j'/j\) after subtracting \((k-1)/s\) is odd. Integration gives (RL2). \(\square\)

## 5. Which component identifications survive the observations

**Theorem RQ.** Under Theorem L the reached space on \(Q\) is exactly the invariant space for a finite group of circle isometries after doubling \(Q\) if necessary. In particular its own effective base is either a weighted interval of the type (RL2) or a weighted analytic circle with strictly positive density. On the interval every reached heat eigenspace is simple. For any observed nonconstant \(f\), the spectral multiplicity of its multiplier is precisely the essential maximum of the number of inverse sheets on this effective base.

**Proof.** If \(Q\) is an interval of length \(L_0\), double it to a circle of length \(2L_0\), reflect all the observed functions evenly at both ends and reflect the density with a factor \(1/2\) to retain probability. Otherwise use \(Q\) itself. Denote the resulting circle by \(S\), and its density by \(\rho\). The functions in a finite observed eigenbasis are analytic on \(S\) by RL, since each is in the heat range. The square \(\rho^2\) is globally analytic even when the density itself has an absolute-value power at a doubled end. Write \(\Gamma\) for all rotations and reflections of \(S\) preserving \(\rho\) and every observed function individually. It is finite since every image of one fixed point must belong to the finite level of the nonconstant analytic \(F\), and an isometry is determined by that image and the orientation choice. In the doubled case it contains the doubling reflection.

First the \(\Gamma\)-invariants contain the reached space. They contain the unit and are preserved by the observed multipliers. For heat, consider the finite-group average applied to the reflection extension of a smooth basic eigenfunction, or just to the basic eigenfunction in the circle case. This extension is smooth by the endpoint evenness. On the set where the density is positive, each transform solves the same eigen-equation away from the finitely many images of endpoints. The average descends to a smooth function on the original manifold since it is even at every doubled endpoint, and it solves the eigen-equation by continuity. The projection onto \(\Gamma\)-invariants therefore preserves every basic eigenspace and commutes with heat. This argument does not require imposing a heat transmission condition across a zero of the doubled density.

For the reverse inclusion use the multiplier tuple consisting of the observations and \((F')^2\). The latter is the genuine smooth multiplier obtained by the double commutator in Theorem L. The reached space therefore contains every bounded Borel function of the tuple applied to 1. I claim that this tuple separates \(\Gamma\)-orbits except on a null set. Over each interval of values avoiding the finitely many critical values of \(F\), there are finitely many analytic inverse branches. For two branches, equality of the tuple on a set of positive measure in that value interval implies equality throughout by analyticity. Equality of \((F')^2\) then makes their inverse derivatives agree up to one fixed sign. The two branches differ by a translation or reflection of arclength. The resulting circle isometry preserves every observation on an arc and hence globally. The equation \(j'/j=-(F''+\lambda F)/F'\) in arclength makes the two transformed densities proportional on that arc. Analyticity of their squares extends proportionality around \(S\), and normalization fixes the constant to one. Thus the isometry is in \(\Gamma\). All remaining accidental coincidences lie over isolated points of the open value intervals and the finite critical values, a null set. Only finitely many pairs of branches are involved. 

It follows that the tuple generates the invariant measurable algebra modulo null sets. For instance, on the finite quotient take compact subsets exhausting a conull set of injectivity in measure. On each such subset the inverse from the image is continuous. This proves equality of the reached space and the invariant space. The quotient by a finite rotation group is a circle, and adding reflections gives a closed interval. Zeros of \(\rho\) occur only at doubled endpoints, fixed by a reflection in the group, so they can only project to endpoints of an interval. A regular reflection fixed point contributes endpoint exponent \(k=1\), and a zero retains (RL2) up to a positive constant. A circle quotient has positive analytic density. The eigenvalue argument at the end of Section 2 applies on the effective interval, since smooth invariant functions are even at the reflecting ends.

On every open interval of regular values, scalar multiplication on the effective base is the orthogonal sum of its inverse branches, each with measure of positive smooth density in the value variable. Each such summand is unitarily equivalent to multiplication by the independent variable in the same Lebesgue space by adjusting the density. Critical values give no atoms. This proves the spectral multiplicity formula and implies that the maximum sheet count is at most \(\lfloor c_o\rfloor\). \(\square\)

## 6. The first positive level and its complete bands

Assume \(f\) is a first nonconstant eigenfunction on the original closed manifold. It is also first in the basic spectrum, since the basic projection commutes with heat and contains \(f\). Its zero set is regular. There are exactly two nodal domains. To verify the upper bound without requiring simplicity, if there were at least three, take a mean-zero nonzero combination of two restrictions of \(f\) to nodal domains, extended by zero. The regular nodal boundary and integration by parts give Rayleigh quotient \(\lambda\). The minimization on mean-zero functions forces the combination to be a first eigenfunction, contradicting unique continuation on an omitted open domain. Both signs occur by zero mean. Each nodal interval in the component quotient has nonempty preimage of a single sign, and preimages of distinct nodal intervals cannot be joined through the complement of the zeros. The same upper bound therefore holds on the quotient.

On an interval the endpoint values are nonzero. There is just one zero in the interior. Since \((jF')'=-\lambda j F\) has one strict sign on each successive nodal interval, and \(jF'\) vanishes at both ends, \(F'\) never vanishes in the interior. Thus the original quotient already has a one-to-one scalar coordinate. All basic functions are generated in \(L^2\) by the scalar, so the reached space is the entire basic interval. Its first energy is simple. In the scalar value \(t\), the coefficient \(q(t)=(F')^2\) is real analytic up to and including the endpoints, is positive inside and has simple endpoint zeros. In fact at either end \(F(s)-F(0)\) is a locally invertible analytic function of \(s^2\), and
\[
                   q'(F(0))=-2\lambda F(0)/k .
\]
This gives the parameters of the [intrinsic scalar interval problem](../dimensions_20261227/intrinsic_scalar.md) directly. The same conclusion holds for an effective interval obtained by reflection from a circle, then with \(k=1\) at both ends.

On a circle the first probe has exactly two zeros, since they are simple and there are two nodal domains. On each of the two sign arcs, \(jF'\) varies strictly monotonically and has opposite signs at the ends. Hence the probe has precisely one maximum and one minimum. It has two inverse sheets over its entire open range. A rotation preserving it must fix its unique maximum and is therefore the identity. A reflection preserving it fixes both extrema, which must be antipodal in that case. There are only two possibilities.

1. The two sheets are exchanged by the reflection and every observed letter is invariant. Then the reached space is the reflection-even interval of half the circle length, by RQ. For a scalar first probe alone one can test this case by equality of \((F')^2\) on the two sheets. Equality forces reflection by integrating the inverse derivatives, and the eigen-equation and continuity force equal density. 
2. Otherwise the reached space is the whole weighted circle. The multiplier \(M_f\) has multiplicity exactly two, even if the first heat level is simple. In particular \(c_o\ge2\). If the complete first band has two independent nonconstant functions, only this case is possible, since the effective interval has simple spectrum. In every case the complete first band has dimension at most three including the unit.

The distinction between these two cases can also be checked without analytic continuation for the first probe. If any reached smooth function takes unequal values at the two preimages of one regular value, it and 1 span the fibers over a nonempty open interval of scalar values. Every function in the basic orthogonal complement of the reached space must then vanish on the corresponding open arcs by testing against bounded Borel functions of \(f\). That complement reduces the heat step. A nonzero complement would contain an eigenfunction, contradicting unique continuation there. Conversely if no reached smooth function separates the branches, then every such function is a scalar function of \(f\). In particular this applies to the gradient square.

There is a useful topological constraint on the original source. If the component quotient \(Q\) is a circle, every collapsed hypersurface, including every critical one, has a signed strip chart. The projection onto \(Q\) is a smooth submersion with connected fibers. Lifting a generator by the local strips and closing the endpoints inside one fiber proves a surjection \(\pi_1(M)\to\mathbb Z\). A rank-one interval end instead has a connected normal double cover. A small transverse arc through its base, closed by a path in the connected tube sphere, intersects that hypersurface exactly once modulo two. Thus \(H^1(M;\mathbb F_2)=0\) forces the interval case with both endpoint ranks at least two. In dimension four this reduces the first-probe possibilities to unordered pairs \(\{2,2\},\{2,3\},\{2,4\},\{3,3\},\{4,4\}\) by the [intrinsic interval classification](../dimensions_20261227/intrinsic_scalar.md), with equal leading endpoint densities required for \(\{4,4\}\). These are only necessary possibilities for a line.

For a repeated complete first level take an orthonormal pair \(F,G\) of nonconstant eigenprobes on the effective circle. Their weighted Wronskian \(j(FG'-F'G)\) is a nonzero constant by the common second-order equation. Hence \((F,G)\) never vanishes and its polar angle has derivative of fixed strict sign. Since \(F\) has exactly two zeros, the winding number has absolute value one. The joint curve is a simple analytic radial graph about the origin. Moreover
\[
                \det((F',G'),(F'',G''))=\lambda(FG'-F'G)
\]
never vanishes. The curve has strictly signed curvature and is a strictly convex oval. The [polynomial growth obstruction CG](../dimensions_20261227/curvature_growth.md) forces a nonzero polynomial relation between \(F\) and \(G\) under (L1), so the oval must lie on a real algebraic curve. This restriction is stronger than mere one-variable dependence. In the special case of an ellipse centered at the origin, a linear change of the two letters makes their squared sum one. The resulting angular parametrization obeys \((\theta')^2=\lambda\) by the radial component of the eigen-equation, and \(j'=0\) by the tangential component. The full phase pair on a flat circle is excluded from a separated bounded-jump line by [C6](../reconstruction_20261226/dimension_count_flat.md). That last step uses the uniform linear ball bound of a separated line. I do not use it under only the one-center liminf.

## 7. Quantitative algebraic restrictions on the observed band

Write \(1,f_1,\ldots,f_m\) for a real eigenbasis of the observed band. Let \(\mathbb L=\mathbb R(f_1,\ldots,f_m)\) be the field of their rational expressions on the connected effective base from RQ. This is a field of almost-everywhere functions because nonzero analytic expressions have null zero sets. For **every** nonconstant real linear combination \(t\) of the observed functions and the unit,
\[
              [\mathbb L:\mathbb R(t)]\le \lfloor c_o\rfloor .
                                                                  \tag{RL8}
\]
Indeed \(t\) is analytic and its levels are null, so the proof of (L3)–(L4) applies to \(t\), even if it is not itself an eigenfunction. Among the real finite-codimensional subspaces of \(W\), select \(W_0\) with minimal rank over \(\mathbb R(t)\). This rank is positive since \(W\) is infinite dimensional and localization is injective. Put \(\mathcal V_0=\operatorname{span}_{\mathbb R(t)}W_0\) in the space of almost-everywhere functions. For each \(i\) the kernel in \(W_0\) of \(u\mapsto f_i u\bmod W_0\) has finite codimension there since \(f_i W\subset E\) and \(E/W_0\) is finite dimensional by (RL1). By minimality that kernel still spans \(\mathcal V_0\) over \(\mathbb R(t)\). Thus each \(f_i\) acts on \(\mathcal V_0\), and every nonzero polynomial in them acts injectively and hence invertibly by finite dimension. This makes \(\mathcal V_0\) a nonzero vector space over \(\mathbb L\), proving (RL8).

In particular for any independent pair \(1,f_i,f_j\), an irreducible relation \(P(f_i,f_j)=0\) has total degree at most \(\lfloor c_o\rfloor\). Choose a real \(b\) avoiding the finitely many zeros of the leading homogeneous term \(P_D(-b,1)\). Substituting \(t=f_i+b f_j\) gives an irreducible polynomial in \(t,f_j\) of degree \(D\) in the second variable, still irreducible over the rational function field by Gauss's lemma. Now apply (RL8). If \(\lfloor c_o\rfloor=2\), the repeated-first-level oval, if present, must therefore be an ellipse. Its center need not follow from this degree argument.

When \(m\ge2\), the basic squared gradient of any one of these eigenfunctions also lies in \(\mathbb L\). In fact let \(F=f_1,\ G=f_2\) have energies \(\lambda,\nu\). On a regular arc write \(G=H(F)\). Implicit differentiation of the irreducible relation shows that \(H'\) and \(H''\) are rational in \(F,G\) away from a null set. The second derivative cannot vanish identically on any arc, since an affine relation there would extend globally by analyticity. The eigen-equations give
\[
                |dF|^2=\frac{\lambda F H'(F)-\nu H(F)}{H''(F)}
                        \quad\text{almost everywhere}.
\]
The implicit differentiation formulas are independent of the selected branch, so this is one rational expression. In RQ the gradient-square multiplier is thus measurable in the original tuple. Consequently those observations alone separate the effective base on a conull subset whenever there are at least two independent nonconstant eigenprobes.

Finally the band size itself gives \(m\le\lfloor c_o\rfloor\). Here is a local proof accounting for repeated visits to the same value. The \(m+1\) independent analytic functions \(1,f_1,\ldots,f_m\) have an invertible order-\(m\) jet matrix somewhere inside an arc. Indeed their analytic germs are independent at every interior point, and eliminating successive leading powers at one point yields distinct vanishing orders. The leading Wronskian coefficient is then a nonzero product of their leading coefficients and a Vandermonde in those orders, since the falling-factorial polynomials are monic. At a point of invertible jets use a basis \(\psi_i(x)=x^i+O(x^{m+1})\), \(0\le i\le m\), in a centered local coordinate. For \(P(y)=\sum_{i=0}^m c_i y^i\) having \(m\) distinct real simple roots, the rescaled combinations
\[
               \delta^{-m}\sum_i c_i\delta^{m-i}\psi_i(\delta y)
\]
converge to \(P(y)\) in \(C^1\) on any fixed compact root neighborhood. Thus a linear combination of the observed functions has at least \(m\) simple zeros. Every sufficiently close regular value has at least \(m\) inverse sheets. The rank argument for \(t\) and the multiplicity interpretation on the effective base now give the bound. On an effective circle the number of inverse sheets of any regular value is even, so the bound improves to \(2\lceil m/2\rceil\le\lfloor c_o\rfloor\) there.

## 8. The integer slope cannot be attained up to an additive constant

The previous rank estimates have a strict geometric refinement. Suppose an integer \(q\ge1\) has been proved to satisfy \(d_R\ge qR-C\) for all sufficiently large \(R\), where \(d_R=\dim E_R\). Such an estimate holds for the field ranks and inverse-sheet counts above, since the nondecreasing integer lower bounds for \(d_{R+1}-d_R\) attain their finite suprema. Then
\[
                         |B_R(o)|-qR\longrightarrow+\infty .
                                                                  \tag{RL9}
\]
Indeed \(\ker P\) is infinite dimensional by [H3](../reconstruction_20261226/countable_boundary.md) for one nonconstant real probe. For the reached-space formulation, use the absolutely continuous spectral copy in the cyclic space of \(1\) under \(M_f\). On any compact interval of regular values of positive length, the scalar law has positive density by coarea, so a normalized copy of ordinary coordinate multiplication on that interval is reducing for \(M_f\). The [one-variable trace argument](../reconstruction_20261226/audit_compact_endpoint.md) applies directly there. The multiplication discrepancy has range in \(\ker P\) by the positive-gap identity and is orthogonal to the reached image, since \(K\) is injective. In particular finite-dimensional kernel would make this discrepancy trace class, an impossibility.

Let \(Q_R\) project onto the coordinate space of \(B_R(o)\). Inside that space the dimension of \(\ker P\) is at most \(|B_R|-d_R\) because \(\ker P\subset\ker U^*\). For \(v\in\ker P\), the vector \(P Q_{R-1}v\) is supported in \(B_R\setminus B_{R-2}\) by propagation. Rank-nullity on \(Q_{R-1}(\ker P)\) gives
\[
    \dim Q_{R-1}(\ker P)
           \le |B_R|-|B_{R-2}|+|B_{R-1}|-d_{R-1}.
\]
The left side tends to infinity, since \(Q_R\) tends strongly to the identity and therefore preserves independence of any given finite family for all sufficiently large \(R\). If \(|B_R|\le qR+C'\) on an unbounded subsequence, both terms on the right would be bounded there by the lower bounds at \(R-2,R-1\). This proves (RL9).

For a separated bounded-jump line, let \(D=\lfloor J/a\rfloor\) where \(J\) is the jump cap and \(a\) the separation. Ordering the sites gives \(|B_R|\le2DR+1\). Consequently all the preceding integer rank, degree and inverse-sheet bounds hold with **\(2D-1\)** replacing the upper bound \(2D\). In particular \(m\le2D-1\). For an effective circle \(2\lceil m/2\rceil\le2D-2\).

There is no connected nearest-neighbor realization, including in the single-probe case. In fact on a line ordered with bandwidth \(D\), if the outermost entries \(P_{i,i+D}\) are nonzero eventually on each infinite tail, the equation \(Pv=0\) propagates every solution from finitely many consecutive coordinates by forward and backward substitution, using reversibility at the other end. The kernel would be finite dimensional. For \(D=1\) a missing nearest-neighbor link disconnects the ordered support, so every such link must be positive. A finite support is already impossible by the infinite polynomial span of the observed scalar. This also excludes any fixed full translation-invariant set of permitted jumps on the full line lattice if the maximal displacement occurs everywhere.
