# From trigonometric geodesics to a torus factor and smooth calibrations

## 1. Statements and the immersion check

Say a closed connected Riemannian manifold has the frequency property if some smooth embedding \(F\) into a real vector space has a finite trigonometric expansion on each affinely parametrized geodesic. The frequencies are real and may depend on the geodesic. The arguments of [RF](../dcet2/review_frequency.md) and [DG](../dcet2/audit_geodesic.md) give the following inputs.

* The metric and embedding are Nash in an atlas of coordinate projections. In particular the unit tangent bundle, as represented by \((F,dFv)\), is compact semialgebraic. The maximum number of vector frequencies is finite.
* The fundamental group has a finite-index free abelian subgroup of rank \(b\le d\). At rank \(d\) the metric is flat.
* On the dense generic set of initial states, the closure of the geodesic in the tangent bundle is an embedded torus, with geodesic flow given by a translation. The local frequency and amplitude branches are algebraic functions, and the phase tori on each regular component are constant on the generic set there.

**Theorem RC.** Take any connected finite Riemannian cover \(M\) with \(\pi_1(M)=\mathbb Z^b\). If \(b>0\), each nonzero real cohomology class of degree one has a unique smooth closed representative of least supremum norm. Its pointwise norm is constant. Its dual flow generates a smooth action of a compact torus. The action preserves the representative and is isometric for an auxiliary smooth metric. The original metric is not assumed invariant under this action. Moreover a connected finite cover of \(M\) is diffeomorphic to
\[
                         \mathbb T^b\times N,\qquad
          N\ \text{closed, connected and simply connected}.       \tag{RC1}
\]
This last assertion includes \(b=0\). In particular \(b=d-1\) never occurs. For \(d=4\), \(b>0\), the possibilities for a finite cover are \(T^4,T^2\times S^2,S^1\times S^3\). Flatness holds at \(b=4\). The last two identifications use classification of closed simply connected surfaces and [the three-dimensional Poincaré theorem](https://www.claymath.org/millennium/poincare-conjecture/), with the usual unique smooth structure in dimension three. The splitting asserted in (RC1) concerns the smooth manifold. A general Riemannian product splitting is a separate question.

**Application and independent check of [IA](../dcet2/lead_aspherical.md).** IA passes, including its use of iterated gradient letters in place of observed ones. The reducing projection preserves smooth vectors since it commutes with all powers of the heat generator on their domains. Commutation with the double-commutator expressions for the gradient products on that common core passes by bounded extension to their multipliers. The active local sheets of the projection are isometries preserving the enlarged immersion by [IC2](../dcet2/review_immersions.md). Their finite equivalence closure gives a covering since all linking paths stay in one uniformly finite immersion fiber and meeting sheet germs coincide by local injectivity. Smooth functions pulled back from the quotient are fixed by the projection, by the coefficient sum one. Conversely their space contains the entire original reached space. Thus the original letters reach all of the quotient and its observed band is complete by lift.

On this quotient the determinant of a coordinate cometric belongs to the gradient algebra. Equal evaluations on that algebra give equal coordinate jets because each coordinate derivative acts in the localization at this determinant. The geodesic equation identifies all radial jets of the gradient-algebra functions in corresponding tangent coordinates, and [DR](../dcet2/duality_record.md) gives real analyticity on each radial line. This yields a local isometry at each pair of equal evaluations. Their closed relation is locally a graph by the immersive coordinates. On each connected component the two covering projections pull back the original words identically, hence all smooth functions identically by full reach and continuity. The relation is diagonal. The local injectivity neighborhoods and a finite separating subcover of the remaining compact set of pairs indeed give an embedding with the frequency property.

Consequently RC applies to the fully reached quotient in IA, including the case of a complete embedding band. It also applies to the original immersive source by passing to a common finite cover. Throughout this application the observation conditions are **all orders**, one simultaneous finite-dimensional separated comparison with either infinitely many distinct times and a common jump bound or a finite list of rational rank \(r>n\) for the proposed dimension \(n\). For a prescribed finite list all exclusions by this argument are restricted to \(n<r\).

## 2. Uniform rotation vectors

The covering \(M\to M_0\) of the manifold with the embedding is fixed. Use \(F\) also for the lifted immersion. Let \(\widetilde M\) be the common universal Riemannian cover. Fix a smooth map \(A:M\to\mathbb R^b/\mathbb Z^b\) inducing the chosen identification of the fundamental group. Such a map is obtained by integrating smooth closed one-forms representing a basis of integral cohomology. Its lift \(\widetilde A\) is equivariant for deck translations. For each \(w=(x,v)\) define \(a_t(w)\) as the displacement of \(\widetilde A\) along the lifted geodesic, starting with any lift.

There is a continuous map \(D:TM\to\mathbb R^b\), homogeneous of degree one and odd in the velocity, constant along each geodesic orbit, such that
\[
                        |a_t(w)-tD(w)|\le C                       \tag{RC2}
\]
uniformly for all \(w,t\). It is semialgebraic in the lifted Nash charts.

Here are the details. On a connected regular component of \(SM_0\), the phase functions have a common generic torus \(T\), and the position map \(P_w:T\to M_0\) is given in embedding coordinates by \(\sum A_j(w)z_j\). At exceptional arithmetic velocities in this component use the same enlarged \(T\), by continuity as in DG. Choose one fixed positive integer \(p\) divisible by the exponent of the finite monodromy group of the cover \(M\to M_0\). Composing \(P_w\) with multiplication by \(p\) on \(T\) permits a unique lift based at the specified \(x\in M\). This follows by the lifting criterion, since all \(p\)-th powers of based loops lift closed from every sheet. The lifted maps vary continuously locally in the lifted component by homotopy lifting. Their Lipschitz constants are bounded uniformly. Indeed the ambient amplitudes are bounded by the Fourier means of \(F\), and \(dF\) has a uniformly bounded inverse on its tangent images. Use any fixed integral coordinate system on \(T\), with period one.

Composing the lift with \(A\) gives a torus map. Its integral matrix \(B\) on fundamental groups is constant in each connected lifted regular component. On the universal cover the map is \(Bz+B_0(z)\) in additive coordinates, where the periodic remainder has uniformly bounded oscillation by the common derivative bound on a period cube. Thus (RC2) holds with \(D\) the matrix \(B\) applied to the phase velocity divided by \(p\), using the factor \(1/(2\pi)\) for angular frequencies. All these formulas are semialgebraic in local Nash charts. There are finitely many regular components and lifts, since the maximal scalar Hankel determinant has Nash nonzero locus and the cover is finite. One can use countably many local lifted charts or finitely many trivializing Nash balls. In each such ball the connected pieces of the regular locus are semialgebraic and finite in number.

The uniform error implies that \(a_t/t\) is uniformly Cauchy as \(t\to+\infty\) on the dense regular set and then on the entire unit bundle by continuity. Its limit is continuous and semialgebraic by closure of the local graphs. The cocycle identity for \(a_t\) gives invariance, and rescaling, including time reversal, gives (RC2) on \(TM\). For \(d=1\) the circle case follows immediately in arclength coordinates.

Every lifted geodesic state is recurrent. Downstairs each orbit is a translation in its actual phase torus (the closure using its numerical frequencies), by DG2. Precomposing by the same \(p\)-fold multiplication and lifting this one torus to \(M\) puts the lifted orbit on a compact torus translation too. This argument also covers exceptional velocities.


## 3. The invariant graph of a prescribed cohomology class

Write \(h:\mathbb Z^b\to\mathbb R\) for a nonzero homomorphism, extended linearly to \(\mathbb R^b\). For a base lift \(o\) set
\[
       m(h)=\sup_{k\in\mathbb Z^b\setminus0}
                   \frac{h(k)}{d(o,k o)}\in(0,\infty).
\]
Finiteness follows by integrating a bounded smooth representative. The supremum can be approached along unbounded \(k\), since positive multiples of each deck translation have displacement at most the corresponding multiple of its initial displacement. Changing the base affects these lengths by a bounded additive constant, so \(m\) is independent of \(o\). Normalize \(m(h)=1\). The function
\[
            u(y)=\inf_{k\in\mathbb Z^b} \big(h(k)+d(y,k o)\big)
\]
is finite by the triangle inequality and the bound at \(o\). It is 1-Lipschitz and changes by \(h(k)\) under \(k\). Thus \(u-h\widetilde A\) is bounded, where juxtaposition denotes composition. For unit velocities (RC2) gives \(hD(w)\le1\). At each \(x\) take minimizing segments from a lift of \(x\) to its translates approaching the above supremum at unbounded lengths. Their initial unit velocities have a cluster point \(w\) with \(hD(w)=1\), by uniformity and continuity in (RC2).

For each such maximizing state \(w\) the lifted geodesic satisfies
\[
             u(\widetilde\gamma_w(t))-u(\widetilde\gamma_w(s))
                                    =t-s \qquad(t\ge s).           \tag{RC3}
\]
Indeed its nonnegative additive loss \(t-s-\Delta u\) is bounded independently of \(s,t\) by (RC2). If the loss were positive on some interval it would exceed a fixed positive number on infinitely many disjoint translated intervals by recurrence and continuity. The loss over an interval of fixed duration is a continuous function of the initial state downstairs by equivariance. This contradicts additivity and nonnegativity.

For a small fixed \(\epsilon>0\) below the injectivity radius, use the two supporting functions at \(x\), in lifted balls,
\[
  u(\widetilde\gamma_w(\epsilon))-d(y,\widetilde\gamma_w(\epsilon))
       \ \le u(y)\le\
  u(\widetilde\gamma_w(-\epsilon))+d(y,\widetilde\gamma_w(-\epsilon)).
\]
Both are smooth near \(x\), attain equality there and have differential \(g_x(v,\cdot)\) at \(x\). Compactness gives common bounds on their second derivatives on fixed smaller neighborhoods. Consequently \(u\) is differentiable at every \(x\), there is exactly one maximizing velocity \(V(x)\), and \(du=V^\flat\) is Lipschitz. For the last statement the contact inequalities give a uniform quadratic Taylor remainder in local coordinates. Comparing the remainders at points \(x,y\) and \(y+|x-y|e\) bounds the difference of the directional derivatives along any coordinate vector \(e\) by \(C|x-y|\). The same proof works for **every** equivariant 1-Lipschitz \(u\). Hence all have the same differential. In particular the normalized extremizer, once proved smooth below, is the unique minimizing smooth closed representative. Every representative has norm at least one by integrating from \(o\) to \(ko\).

Since \(D\) is invariant, the graph of \(V\) is invariant under the geodesic flow. The maps \(\phi_t(x)=\exp_x(tV(x))\) form a group of bi-Lipschitz maps for fixed times. The graph is semialgebraic in the lifted charts, being exactly \(\{|v|=1,\ hD(x,v)=1\}\).

## 4. Uniform linear bounds for vertical Jacobi fields

At every fixed \(x,v\) and for any Jacobi field \(J\) with \(J(0)=0\) along \(\gamma_v\),
\[
                  |J(t)|\le C_{x,v}(1+|t|)\,|\nabla_t J(0)|.       \tag{RC4}
\]
Only finiteness of \(C_{x,v}\) is needed. To verify the bound also at velocities with colliding or disappearing frequencies, use the polynomial maximal Hankel determinant at the fixed origin, as in [RF §1](../dcet2/review_frequency.md). Choose a basis \(b_i\) of directions so the lines \(v+u b_i\) each meet its nonzero locus. This is possible since that locus is dense and open in the full tangent space. Along a small interval of each line the scalar recurrence gives real frequencies meromorphic after reordering, including through a possible zero of the determinant at \(u=0\). The analytic-root argument of RF1 uses the rescaled monic polynomial whose roots are the frequencies times the determinant. Its coefficients are analytic and its roots real for real parameters. The vector amplitudes given by Vandermonde inversion are also meromorphic.

In fact every relevant singularity is removable. For \(u\ne0\), Fourier means of derivatives of the observed vector along these bounded-speed geodesics give uniform bounds on \(\omega_j(u)^l A_j(u)\) for each integer \(l\ge0\), by compactness and smoothness. Thus the amplitudes have no pole. A pole of \(\omega_j\) would force \(A_j\) to vanish to infinite order, impossible for a nonzero analytic germ. The finite expansion holds at zero by continuity in \(u\) for each fixed \(t\). Its derivative with respect to \(u\) there is a finite combination of \(e^{it\omega_j}\) and \(t e^{it\omega_j}\). The inverse of the differential of the lifted immersion on its images is uniformly bounded. This gives (RC4) on the basis and hence for all vertical initial variations. The same argument proves the corresponding finite expansion of the observed variation, not only its growth bound.

## 5. Elimination of the linear shear on the graph

There is a finite semialgebraic decomposition in the local charts of \(M\) such that on every full-dimensional open piece \(V\) is smooth and the vector expansion of \(F(\phi_t(x))\) has smooth real frequencies and smooth nonzero vector amplitudes with constant number of terms. Here the main input is the semialgebraic graph of \(V\). For each scalar coordinate on this graph the initial time jets are Nash in the state, restricted to a semialgebraic set. Stratify by the largest nonzero leading Hankel determinant, allowing the identically zero function. The monic recurrence and its ordered simple roots, then the amplitudes and mergers of equal frequencies between different coordinates, are semialgebraic on these strata. Refine into smooth Nash cells, as in [DG §3](../dcet2/audit_geodesic.md). The omitted lower-dimensional pieces have measure zero.

Work on an open piece at \(x\). Let \(Y(t)=d_x\phi_t\), written in a parallel orthonormal frame along the trajectory and with \(Y(0)=I\). The maps are bi-Lipschitz individually, so \(Y(t)\) is invertible for each real \(t\). Its columns are Jacobi fields, and \(Y'(0)=\nabla V\) is symmetric by local exactness. In the fixed ambient coordinates of the immersion,
\[
                  dF\,Y(t)=W_x(t)+t Z_x(t),                       \tag{RC5}
\]
where both matrices are finite trigonometric sums. In particular the exterior \(d\)-th power of the right hand side is a polynomial in \(t\) of degree at most \(d\) with trigonometric coefficients. We show first that for almost every \(x\) every positive degree coefficient of this exterior power is zero.

Indeed the integral over \(M\) of \(|\det Y(t)|\) is the volume of \(M\) for each \(t\). This is the change-of-variables formula on the smooth pieces, using injectivity and the Lipschitz images of the null remainder. The ambient exterior norm has therefore bounded integral uniformly in \(t\). Its average over \(0\le t\le T\) has the same bound. At any point where the exterior polynomial has a nonzero leading coefficient of degree \(j\ge1\), this average tends to infinity. A nonzero trigonometric polynomial has positive mean squared norm by orthogonality, hence positive lower mean norm on \([T/2,T]\) by boundedness. The leading \(t^j\) term thus dominates every lower one. Fatou's lemma proves the assertion. Consequently \(|\det Y(t)|\) is bounded at almost every fixed \(x\), uniformly in time, since the exterior power of the immersion is bounded below on unit \(d\)-vectors.

At any such \(x\) write \(J(t)\) for the vertical Jacobi tensor with \(J(0)=0,\ J'(0)=I\). The Wronskian identity \(Y^\top Y'=Y'^\top Y\), following from the Jacobi equation and symmetry at zero, gives
\[
       J(t)=Y(t)P(t),\qquad
       P(t)=\int_0^t Y(s)^{-1}Y(s)^{-\top}\,ds .                  \tag{RC6}
\]
Differentiating verifies this with the required initial conditions. For \(t>0\) put \(a(t)=\operatorname{tr}P(t)>0\). By (RC4) and (RC6)
\[
     a(t)\le \|Y(t)^{-1}\|_{\rm HS}\|J(t)\|_{\rm HS}
                   \le C(1+t)\sqrt{a'(t)}.
\]
Integrating \(a'/a^2\ge C^{-2}(1+t)^{-2}\) from \(t\) to infinity yields
\[
                    \int_0^t\|Y(s)^{-1}\|_{\rm HS}^2\,ds
                                       \le C^2(1+t).              \tag{RC7}
\]

If \(Z_x\ne0\) then \(\|Y(t)\|\ge c t\) on a set of times of positive lower fraction in \([T/2,T]\) for all large \(T\), by (RC5) and the trigonometric mean argument. In dimension one this already contradicts bounded determinant. In dimension \(d>1\), the product of the other \(d-1\) singular values is \(O(1/t)\) there. Thus \(\|Y(t)^{-1}\|\gtrsim t^{1/(d-1)}\), contradicting (RC7). We conclude \(Z_x=0\) almost everywhere.

The linear coefficients in (RC5) are precisely the distinct-frequency terms \(iA_j\,d_x\omega_j\). Since \(A_j\ne0\), each frequency has derivative zero almost everywhere on the smooth piece, hence identically there. On connected pieces each is constant. The pieces are finite in number, so one finite set \(\Lambda_h\) of frequencies works throughout the dense open set and then on the entire graph. For this last assertion, choose fixed times \(t_i\) at which the evaluation matrix of the distinct exponentials in \(\Lambda_h\) is invertible, for example equally spaced times with no colliding phase factors. The amplitudes are fixed linear combinations of \(F(\phi_{t_i}(x))\), continuous and Lipschitz on all of \(M\). Thus the formula persists at every point.


## 6. Smoothness from a finite differential test

The formula from Section 5 and its time derivative show that the \(\phi_t\) are uniformly Lipschitz in \(t\) on \(M\). To justify this for a lifted immersion, use the positive uniform lower bound for \(dF\) on unit vectors. The length of \(F\phi_t\) on any smooth curve is bounded by a constant times the curve length by the common amplitude bound on Lipschitz norms. The lifted curves are individually Lipschitz, so their lengths upstairs obey the same estimate with a fixed factor. The inverse maps \(\phi_{-t}\) have the same bound. In particular \(Y(t)\) and \(Y(t)^{-1}\) are both uniformly bounded on the open smooth pieces, at all times. Equation (RC6) now gives
\[
                   |J(t)w|\ge c t |w|,\qquad t\ge0               \tag{RC8}
\]
with uniform \(c>0\), since \(P(t)\ge c_1 t I\) and \(Y(t)\) has uniformly bounded inverse. This vertical Jacobi tensor is defined from an initial state by the smooth geodesic flow without using derivatives of the graph. Thus (RC8) holds on the whole graph by continuity for each fixed \(t\).

Interpolate any function of time from its values at the fixed \(t_i\) in the span of the exponentials in \(\Lambda_h\), adjoining opposite frequencies if necessary so the interpolation is real. Denote its cardinal functions by \(B_i(t)\). Consider the smooth vector functions on \(TM\) parametrized by real \(t\),
\[
     G_t(x,v)=F(\exp_x(tv))-\sum_i B_i(t) F(\exp_x(t_i v)).
\]
Every \(G_t\) vanishes on the graph. At any graph point the common kernel of their vertical differentials is zero. Otherwise the ambient vertical variation would be a bounded trigonometric sum, contradicting (RC8). Select \(d\) scalar components among these functions giving invertible vertical derivative at the point. The implicit function theorem and continuity of \(V\) prove smoothness of \(V\) near that point. This proves smoothness everywhere and the extremizer assertion. In fact the graph is locally real analytic in the lifted charts, by the real analytic geodesic equation and the same implicit argument.

## 7. A smooth compact torus action

First suppose \(M=M_0\), so \(F\) embeds. The closure of the phase trajectory of the fixed frequencies in Section 5 is a compact torus \(T_h\). Replacing their exponentials by an arbitrary phase in \(T_h\) in the common formula for \(F(\phi_t(x))\) gives a smooth action on \(M\) by compactness, smoothness of the amplitudes and density. The group and inverse identities extend from the one-parameter subgroup by continuity.

The same conclusion holds on the finite cover. Here is one way to see the lifting issue explicitly. Put \(f_z(x)=\sum_j A_j(x)z_j\) on \(T_h\times M\) using the common frequency formula. This always lies in \(F(M)\) by density. Regard it as a smooth map to the embedded \(M_0\). Precompose on the torus by multiplication by \(p\) as in Section 2. This map on the product lifts to \(M\), with the identity slice lifted as the identity on \(M\), because the two fundamental-group factors both have image in the covering subgroup. Along the one-parameter subgroup with the divided frequencies \(\omega_j/p\), the lifted maps agree with \(\phi_t\) by uniqueness of path lifting. This subgroup is dense since scaling time does not change its image. The action identity follows by continuity. Averaging any smooth metric over this torus gives an invariant metric. The one-form \(V^\flat\) itself is invariant, because \(\mathcal L_V V^\flat=d|V|^2+\iota_V dV^\flat=0\) and the action is smooth.

## 8. All rotation directions and the finite product cover

For clarity define a norm on \(\mathbb R^b\) by the stable displacement formula. On the lattice put
\[
        \ell(k)=d(o,ko),\qquad \nu(k)=\lim_{j\to\infty}\ell(jk)/j.
\]
The limit exists and equals the infimum by subadditivity. Equivariance and bounded differential of \(\widetilde A\) give a linear lower bound, and the coordinate generators give a linear upper bound. The triangle inequality, symmetry and integer homogeneity of the limit give a norm on the rational span and then on all of \(\mathbb R^b\) by continuity. Moreover
\[
                     m(h)=\max_{\nu(z)\le1}h(z)
\]
by taking multiples and using density of rational directions. Each unit velocity satisfies \(\nu(D(w))\le1\) by Section 3 and duality.

Fix any \(z\) of norm one. There are \(k_i\in\mathbb Z^b\) going to infinity with \(k_i/\ell(k_i)\to z\). Choose rational rays tending in direction to \(z\) and then sufficiently large multiples on each ray. At every \(x\) choose minimizing segments to the corresponding translates of a lift of \(x\). Their lengths differ from \(\ell(k_i)\) by a bounded amount at this origin. Every cluster velocity satisfies \(D(x,v)=z\) by (RC2). For a supporting \(h\) with \(m(h)=h(z)=1\), this implies
\[
                            D(x,V_h(x))=z                         \tag{RC9}
\]
at every \(x\), by the uniqueness in Section 3. Thus every exposed face is a single point. Further every boundary point has just one supporting functional normalized in this way. Indeed two such functionals give the same field \(V\) by (RC9) and uniqueness of the velocity at a point with drift \(z\). Their forms and hence cohomology classes coincide. In particular the stable unit ball and its polar are both strictly convex.

Choose \(z\) with rationally independent coordinates. A positive rescaling of a generic vector suffices. For its support \(h\), the torus action from Section 7 has orbit map inducing an integral matrix \(B:\pi_1(T_h)\to\mathbb Z^b\), the same at all points after identifying these abelian groups. The drift is \(B\) times the velocity of the acting subgroup, since the lifted torus map composed with \(A\) differs from its linear part by a bounded periodic function. Thus \(B\) has rank \(b\). Restrict to a coordinate subtorus \(S\cong\mathbb T^b\) given by independent columns. Its evaluation matrix \(B_0\) is invertible over the rationals.

Average the \(b\) closed integral one-forms of \(A\) over \(S\). Their periods are unchanged by isotopy. Their evaluations on the infinitesimal generators of \(S\) are constant by Cartan's formula, and these constants form \(B_0\) by integration along the coordinate circles. Integration gives a smooth submersion \(a:M\to\mathbb T^b\) with
\[
                    a(sx)=a(x)+B_0s,\qquad a_*:\pi_1(M)\cong\mathbb Z^b.
\]
The pullback by the finite torus covering \(B_0\) is diffeomorphic to \(S\times N\), \(N=a^{-1}(0)\), by \((s,y)\mapsto(s,sy)\) in the pullback. This pullback is connected since \(a_*\) is onto. Its projection to \(S\) induces an isomorphism on fundamental groups by the pullback construction and \(a_*\) being an isomorphism. Hence \(N\) is connected and simply connected. This proves (RC1). In virtual rank zero the initial finite simply connected cover already suffices. \(\square\)

**Additional exact converse on products.** If \(N\) itself has a frequency embedding, then the direct Riemannian product of \(N\) with a flat torus has one by concatenating the embeddings. This concerns the geometric frequency condition. It makes no assertion that arbitrary smooth heat data on the product give a separated comparison. In the all-order question the elementary examples with sphere or flat factors still use the separate stochastic construction [D](../dimensions_20261227/duality_max.md).
