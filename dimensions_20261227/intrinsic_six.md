# Sixth-order rigidity for variable interval profiles

The two-gap equality test in [Theorem F](intrinsic_finite.md) is special to a quadratic gradient coefficient. Here the coefficient is allowed to be any smooth function in a broad symmetric class. A **single sixth-order sequence** can force the full stationary process of a scalar probe and minimum smooth dimension \(k\) against arbitrary smooth competitors. The fourth sequence alone recovers \(k\) within a generic symmetric class. The accompanying [finite-data ambiguity theorem](intrinsic_ambiguity.md) shows why the number of different waits matters.

## The class and what is observed

Use the [interval notation of Theorem I](intrinsic_scalar.md). Normalize the measured eigenfunction \(x\) to mean zero and variance one, \(Hx=\lambda x\), \(\lambda>0\), with the positive Laplace convention. Its range is \([-b,b]\), its squared gradient \(q(x)\) is smooth even, positive inside with simple endpoint zeros, and
\[
            H v=\lambda x v'-q v'',\qquad k=-2\lambda b/q'(b).
\]
Assume \(k\) is a positive integer. Both endpoint codimensions equal \(k\), and the two volume coefficients agree by symmetry. These data have closed smooth unweighted realizations with complete band through \(\lambda\) by [Theorem B](intrinsic_bundles.md). For \(k\ge3\) their minimum dimension under the entire record equals \(k\). For \(k=1\) it is two. The possible \(k=2\) surface case has its extra angular test as in that theorem.

Write \(\nu\) for the scalar law and \(K=\exp(-\tau H)\) for the one fixed step, \(\tau>0\). The invariant radial space is \(L^2(\nu)\). The key hypothesis is
\[
       \overline{\operatorname{span}}\{K^n x^2:n\ge1\}
                           = L^2_{\rm even}(\nu).               \tag{1}
\]
No cyclicity on the entire ambient manifold is needed. Equivalently \(x^2\) has a nonzero component at every even radial spectral level. The spectrum of the radial operator is simple. Indeed, its eigenfunctions are smooth even in arclength distance at the two caps, and the weighted Wronskian of two solutions of the same energy is constant and vanishes at an endpoint. The weighted flux vanishes there even for \(k=1\) by evenness. Positive integer heat translates isolate every nonzero component by the spectral theorem, or by taking the lowest exponential successively in the scalar pairing. The latter proof also works on any unbounded subset of positive integers.

## A fourth sequence gives the length and the endpoint index

For \(C_4(n)\) the four equal scalar insertions with all gaps \(n\), the sequence \(e^{2\tau\lambda n} C_4(n)=\langle x^2,K^n x^2\rangle\) gives the energies and weights of all nonzero components of the square, including the constant. This follows by the successive leading-exponent argument, with nonnegative summable coefficients. An unbounded set of \(n\)'s suffices.

**Proposition S4.** Under (1), let \(0=\mu_0<\mu_1<\cdots\) be the energies so recovered. If \(L=\int_{-b}^b dx/\sqrt{q(x)}\), then
\[
       \mu_j=4(\pi/L)^2\left(j^2+\frac{k-1}{2}j\right)+O(1).
                                                               \tag{2}
\]
Hence \(\lim\mu_j/j^2\) determines \(L\), and the linear term determines \(k\). For \(k\ge3\) this identifies the minimum dimension within the class with (1).

**Proof.** The probability density \(w(s)\) of the arc coordinate on \([0,L]\) has exponent \(k-1\) and a positive smooth even factor at each endpoint. Compare it to
\[
                w_0(s)=C\sin(\pi s/L)^{k-1}.
\]
Write \(r=(w/w_0)^{1/2}\). It is positive smooth, even at the two ends, and invariant under \(s\mapsto L-s\). Multiplication by \(r\) unitarily conjugates the radial operator to the \(w_0\) operator plus the bounded real potential
\[
                      r''/r+(w_0'/w_0)r'/r.
\]
The boundedness uses \(r'=O(t)\) at distance \(t\) from either end. Both operators have the smooth even-at-the-ends functions as a common graph core in these coordinates, by the radial core proof of Theorem I. The potential identity on this core thus fixes the closed operators as well. In \(\cos(\pi s/L)\) the reference operator is triangular on polynomials with diagonal \((\pi/L)^2 l(l+k-1)\), \(l\ge0\). Orthogonalizing gives an eigenbasis, even under reflection at precisely the even degrees. The min–max principle on this reflection sector gives (2).

If the competing interval is symmetric with parameter \(k'\) but its square misses some even levels, the observed \(\mu_j\) are its even levels of indices \(m(j)\). From (2) applied to both complete even spectra,
\[
     m(j)=a j+c+O(1/j),\qquad
       a=L'/L,\qquad c=\big(a(k-1)-(k'-1)\big)/4 .
\]
The consecutive integer differences force \(a\) a positive integer, then \(c\) an integer and \(m(j)=aj+c\) eventually. If the competing length is less than \(2L\), \(a=1\), \(c\ge0\), and \(k'=k-4c\). In particular \(k=4\) forces \(k'=4\) and no missing even levels under that length bound. Without extra hypotheses one must distinguish a visible sequence from the entire spectrum.

## A sixth-order test against unrestricted smooth competitors

**Theorem S6.** Assume (1). Suppose a closed connected unweighted smooth Riemannian competitor of any dimension, with a real eigenfunction \(g\) of the same energy and normalization, matches the fourth words and the sixth words of the source for all strictly positive integer gaps. Then \(|\nabla g|^2=q(g)\), the scalar law is \(\nu\), and **every** stationary word of arbitrary order and nonnegative gaps agrees. Its only critical values are \(b\) and \(-b\). At every such point its metric Hessian is
\[
                \operatorname{Hess} g=-\frac{\lambda g}{k}\,\Pi
                                                               \tag{3}
\]
as an endomorphism, for an orthogonal projection \(\Pi\) of rank exactly \(k\). In particular every competitor has dimension at least \(k\), with no assumption of an interval quotient, cyclicity or spectral simplicity on the competitor. For \(k\ge3\) the exact set of smooth dimensions consistent with these measurements and the complete band through \(\lambda\) is \(D\ge k\).

One may use the fourth words at just an unbounded collection of middle gaps, with both outer gaps fixed at one. For the sixth words the outer gaps can also be fixed at one. The second and fourth gaps may independently range over the same unbounded set, and the middle gap need only range over an unbounded set of positive integers. No zero gap is needed.

**Obtaining transport from observations.** Let \(H'=\Delta_Y,\ K'=\exp(-\tau H')\) on the competitor. The fourth sequence identifies the spectral measure of the square on both sides. Sending each nonzero spectral component of \(x^2\) to that of \(g^2\) at the same energy gives a real isometry
\[
    U:L^2_{\rm even}(\nu)\longrightarrow L^2(Y),\qquad
       U1=1,\quad Ux^2=g^2,\quad H'U=UH.
\]
Its range reduces \(H'\). On smooth even functions \(U\) gives smooth functions by elliptic regularity and the radial core. In particular all the identities below on such functions hold pointwise after smooth representatives are taken.

After removing the two fixed outer heat factors, the sixth words give the pairings
\[
        \langle x K^i x^2,\ K^m x K^j x^2\rangle ,
\]
where juxtaposition with \(x\) means multiplication. By (1), density and boundedness, for all even \(v,w\) the spectral measures in the pairings of \(xv,xw\) and \(gUv,gUw\) agree. For sparse \(m\) use the same leading-exponent argument and polarization. These are finite signed measures of finite total variation by Cauchy–Schwarz of spectral components. Hence there is an isometry \(W\) from the odd radial space intertwining the Laplacians and satisfying \(W(xv)=gUv\). Indeed the vectors \(xv\) span a dense subspace of the odd space since zero is a null set of the scalar law. The matching of spectral components gives the isometry on the closed span of their spectral projections, with the stated action. Neither surjectivity onto the competitor nor orthogonality of the ranges of \(U,W\) is needed.

On smooth even functions put
\[
                      Bv(x)=\frac{q(x)}{x}v'(x) .
\]
At zero this is defined by smooth even extension. Comparing \(H(xv)=\lambda xv+x Hv-2x Bv\) with \(H'(gUv)\) via \(W\) gives the first-order identity
\[
                 \langle dg,d(Uv)\rangle=g\,U(Bv).              \tag{4}
\]

**Recovering multiplication from the transport identity.** For \(m\ge0\) and smooth even \(v\), define the linear functional
\[
                    L_m(v)=\int_Y g^{2m} Uv\,d\mu_Y .
\]
We show that \(L_m(v)=\int x^{2m}v\,d\nu\) for every \(m\). This is the step that turns a pair of isometries into an assertion about the full measured multiplication. It does not assume that \(U\) preserves positivity or multiplication.

For \(m\ge1\) integration by parts and (4) give
\[
\begin{aligned}
 L_m(Hv)
    &= \langle g^{2m},H'Uv\rangle
     = 2m\int_Y g^{2m-1}\langle dg,d(Uv)\rangle\,d\mu_Y\\
    &= 2m L_m(Bv).
\end{aligned}                                                  \tag{5}
\]
On the half interval \(0<x<b\), writing \(\rho=d\nu/dx\), the operator annihilated by \(L_m\) is
\[
         (H-2mB)v
           =-\frac{1}{x^{2m}\rho}\frac{d}{dx}
                                     \big(x^{2m}q\rho\,v'\big).
\]
Its range on smooth even functions consists of all smooth even functions of zero mean against \(x^{2m}\rho\,dx\). To verify the nontrivial inclusion for such a function \(w\), set
\[
         v'(x)=-\frac{\int_0^x t^{2m}\rho(t)w(t)\,dt}
                               {x^{2m}q(x)\rho(x)} .
\]
At zero this extends as \(x\) times a smooth even function. At \(b\) use zero mean to write the numerator as an integral from \(x\) to \(b\), with reversed sign. There \(\rho\) is a positive smooth factor times \((b-x)^{k/2-1}\), and \(q\) has a simple zero, so numerator and denominator factor out the same \((b-x)^{k/2}\) with smooth factors and nonzero remaining denominator. Thus \(v\) exists smooth and even up to the ends. Conversely the divergence integrates to zero.

It follows from (5) that
\[
                   L_m(v)=c_m\int x^{2m}v\,d\nu
\]
for constants \(c_m\), also for \(m=0\) with \(c_0=1\) because \(U1=1\). Crucially \(Ux^2=g^2\), so \(L_m(x^2)=L_{m+1}(1)\). All even moments of positive order are positive, hence \(c_m=1\) for every \(m\). We obtain
\[
                  \|g^{2m}\|_2^2=\|x^{2m}\|_2^2,\qquad
           \langle g^{2m},U x^{2m}\rangle=\|x^{2m}\|_2^2 .
\]
The isometry now forces \(U x^{2m}=g^{2m}\) exactly. The even moments identify the law of \(g^2\) with that of \(x^2\), by compact support. Thus \(|g|\le b\) everywhere. Polynomial approximation yields \(U v=v(g)\) for all continuous even \(v\), in particular \(Uq=q(g)\).

Finally \(H'g^2=U Hx^2=2\lambda g^2-2q(g)\) implies
\[
                          |\nabla g|^2=q(g)                     \tag{6}
\]
pointwise. The extrema of \(g\) have opposite signs and must be the two zeros of \(q\), so its range is \([-b,b]\). The stationary equation of Theorem I gives the complete law \(\nu\), including the two branches. Differentiating (6) twice at a critical point gives the Hessian assertion (3) by its trace and the simple slopes. On all polynomials the Laplacian is the original interval operator. Its self-adjoint radial closure is fixed by the polynomial core of Theorem I, so the heat evolution on the scalar subspace also agrees. Equivalently \(W(xv)=gUv\) now gives the odd part of ordinary pullback and the two isometries together are the scalar pullback. All stationary words agree between smooth realizations, including arbitrary coincident products. This proves Theorem S6.

The conclusion is equality of the entire observed scalar process. It does not identify the metric away from that process, nor does a merely atomic competitor become a smooth multiplication model from fourth and sixth data. The integration by parts in (5) uses the competing smooth Laplacian.

## One sixth-order sequence, with no eigenvalue or normalization input

**Theorem S6b.** Let the source be as in S6. Take any unbounded subset of positive integers \(n\), and measure only the six identical insertions with successive gaps
\[
                              (1,n,n^2,n^3,1).                 \tag{7}
\]
Every smooth closed connected competitor with an initially arbitrary bounded real scalar \(g\) matching these values already satisfies the conclusions of S6. Its normalization and eigenfunction relation follow from (7). No rational independence or simple spectrum assumption is made on the competitor.

**Proof.** For any bounded scalar \(g\) on a smooth competitor write \(K'=e^{-\tau H'}\), \(h=gK'g\), meaning the pointwise product \(g\cdot(K'g)\). The sequence is
\[
   \langle h,(K')^n M_g(K')^{n^2}M_g(K')^{n^3}h\rangle
     =\sum_{a,b,c} B_{abc}e^{-\tau(na+n^2b+n^3c)},\quad
                B_{abc}=\langle h,P_a M_gP_bM_gP_c h\rangle ,
\]
where the \(P\)'s are spectral projections at distinct energies. The coefficients are bounded uniformly by \(\|h\|^2\|g\|_\infty^2\), and the series converges absolutely at \(n=1\) by the finite heat trace. Equality of the two sequences forces equality of every triple coefficient. In a nonzero difference choose the lexicographically least \((c,b,a)\) of its support, using the union of the two locally finite nonnegative spectra. Divide by the corresponding exponential. Terms with strictly larger \(c\) are suppressed by \(\exp[-\tau(\delta n^3-O(n^2))]\) for a fixed gap \(\delta>0\) above that \(c\), after setting aside the absolutely summable \(n=1\) factors. For equal \(c\) and larger \(b\) the analogous bound is \(\exp[-\tau(\delta' n^2-O(n))]\), and for the final \(a\) it tends to zero exponentially in \(n\). The leading coefficient would survive on the unbounded sequence, a contradiction. In particular the data identify the entire three-independent-gap expression with the outer gaps held fixed at one.

Put \(d=\langle g,K'g\rangle=\int h\). The source is nonzero, so \(d>0\) by injectivity. The slice \(B_{0b0}=d^2\|P_b g\|^2\) gives \(d^3=\sum_b e^{-\tau b}B_{0b0}\), and then every spectral mass of \(g\). Matching the source forces exactly the single energy \(\lambda\) and unit mass, even if that energy is multiple on the competitor. Now \(h=e^{-\tau\lambda}g^2\). Holding the middle and last internal gaps fixed and sending the first internal gap to infinity in the three-gap expression gives
\[
       e^{-2\tau\lambda} e^{-m\tau\lambda}
                         \langle g^2,(K')^j g^2\rangle ,
\]
where \(m,j\) are the other two internal gaps. This gives precisely the square spectral data and all sixth pairings needed for S6. The conclusion follows.

**A different cyclicity case.** Suppose instead that the source is a nonconstant real unit eigenfunction \(x\) on a smooth closed connected manifold and the translates of \(x^2\) are dense in the entire reached space, including \(x\). The same sequence (7) forces equality of the full scalar process up to a possible global change of sign. A nonzero cubic moment fixes that sign when the scalar is marked. This case includes asymmetric interval profiles with fully cyclic square. No gradient hypothesis is used in this assertion.

Indeed the preceding coefficient argument and sixth pairings give two spectral isometries \(U,W\) from this same reached space, with \(U1=1,\ Ux^2=g^2,\ W(xv)=gUv\). For \(W\) use the closed span of all spectral projections of the vectors \(xv\). This is the full reached space since it contains the spectral projections of \(x^2=x\cdot x\). Connectedness gives \(W1=\varepsilon1\) with \(\varepsilon=\pm1\). Pairing \(W(xv)\) with \(W1\) gives \(U^*g=\varepsilon x\), hence \(Ux=\varepsilon g\) by equality of norms. It follows that \(W x^2=\varepsilon g^2=\varepsilon Ux^2\). Cyclicity implies \(W=\varepsilon U\). Therefore \(U(xv)=\varepsilon gUv\), intertwining all subsequent products and waits. The cubic is necessarily nonzero for this cyclicity case because the spectral projection of \(x^2\) at \(\lambda\) must span the nonzero reached eigenspace containing \(x\). The symmetric case (1), where \(x^2\) misses every odd spectral level, needs the separate transport argument above.

## How broad is square visibility?

Consider a fixed integer \(k\ge1\) and symmetric raw coordinates \(x\in[-1,1]\). Let
\[
       \rho(x)=C (1-x^2)^{k/2-1}\exp h(x),\qquad
       q(x)=\lambda\frac{\int_x^1 u\rho(u)\,du}{\rho(x)}
\]
with \(h\) smooth even. The raw eigenvalue is \(\lambda\); dividing \(x\) by its standard deviation gives the unit convention above. This change only multiplies the measured square by a positive constant. The formula for \(q\) gives smoothness, positivity inside and the required simple endpoint slopes by factoring the endpoint power in the integral. The scalar operator is symmetric in this law. The derivative argument of Theorem I gives the simple first positive radial eigenvalue \(\lambda\).

**Proposition S7.** For each \(k\), (1) holds on a residual dense subset of the smooth even profiles in the \(C^\infty\) topology. There are also real-analytic profiles satisfying (1), and in every finite-dimensional analytic interpolation from any analytic profile to such a witness, all but countably many parameters on a nonconstant line ending at the witness have (1).

**Proof.** Under affine changes of \(h\) by smooth even functions the simple spectral projections depend locally real analytically on the parameters. For completeness, fix the original measure as reference. The new density and the ratio of the new and old coefficients \(q\) are bounded above and below locally, with analytic dependence as bounded functions. The closed energy forms have the same domain by these bounds and the common smooth core. In the weak equation for \(H+1\), the bounded form to be inverted from the common form domain to its dual is the sum of energy and mass in the changed measure. It is coercive at the real parameters, so inversion is analytic by the local Neumann series, as is the mass operator on the right. The compact resolvents on fixed \(L^2\) thus depend analytically, and integration around an isolated simple eigenvalue gives the projection. The same argument gives continuity under \(C^\infty\) changes. Simplicity keeps the order of the levels fixed along intervals.

To show nontriviality start with \(q_0=(\lambda/k)(1-x^2)\) and the beta law. Vary
\[
                         q_\epsilon=q_0(1+\epsilon P(x))
\]
for an even analytic \(P\) vanishing at both endpoints. Formula (6) of Theorem I gives a positive density of the same exponent with an analytic profile: the changes of \(1/q\) have removable endpoint singularities. At a positive even level \(2j\), \(j\ge2\), the unit eigenfunction \(\phi_{2j}(\epsilon)\) satisfies
\[
  (\mu_j(\epsilon)-E_2^0)
     \langle x^2,\phi_{2j}(\epsilon)\rangle_\epsilon
         =-2\epsilon\langle q_0 P,\phi_{2j}(\epsilon)\rangle_\epsilon ,
                    \qquad E_2^0=2\lambda(1+1/k).
\]
At zero choose \(P=(1-x^2)x^{2j-4}\). The right pairing before multiplication by \(\epsilon\) is nonzero because this gives a polynomial of degree precisely \(2j\). The first even positive level already has nonzero pairing in the beta model. For a simultaneous analytic witness choose \(P=(1-x^2)e^{u x^2}\). At each \(j\ge2\) the entire pairing at the beta law has a nonzero Taylor coefficient at order \(j-2\), by the same calculation. Avoiding a countable union of discrete exceptional \(u\)'s and then of exceptional small \(\epsilon\)'s gives one analytic witness at all levels. Interpolating the log profile of any starting point linearly to this witness proves density at every level and the analytic line assertion. Openness for each individual level follows by continuity. Baire's theorem gives the residual statement.

**Proposition S8 (without reflection symmetry).** Fix any two positive integer endpoint indices \(p,r\). On the raw interval \([-p,r]\) use densities
\[
             \rho(x)=C(x+p)^{p/2-1}(r-x)^{r/2-1}\exp h(x)
\]
with arbitrary smooth real \(h\), without imposing symmetry. Let \(m\) be the mean, use the eigenfunction \(x-m\) before variance normalization, and put \(q(x)=\lambda\int_x^r (v-m)\rho(v)\,dv/\rho(x)\). Generically the square is cyclic in the **whole** interval space. This holds on a residual dense set of smooth profiles, and there are analytic witnesses. Consequently the second case of S6b applies, with the scalar sign ambiguity stated there.

**Proof.** The endpoints of the centered coordinate differ by exactly \(p+r\). The displayed coefficient is positive in the interior, including to the left of the mean by the zero integral of \(v-m\). It is smooth at both ends with the simple slopes giving the required indices. The same form perturbation proof as in S7 applies: near the right end the factor \(v-m\) is bounded away from zero and near the left end use the complementary integral. On compact interior intervals the original integral is bounded away from zero. Thus the required coefficient ratios depend analytically in a small neighborhood of each real parameter value, as does the mean.

For a witness take \(q_0=\kappa(x+p)(r-x)\), \(\kappa=2\lambda/(p+r)\), whose beta law has mean zero. Perturb by \(q_\epsilon=q_0(1+\epsilon P)\), \(P=(x+p)(r-x)e^{u x}\). Using the stationary formula with drift \(\lambda x\) preserves the mean zero and endpoint indices. The log profile changes by an analytic function, by the removable singularities of \(1/q_\epsilon-1/q_0\). The square has a nonzero projection at level two at \(\epsilon=0\). Its projection onto level one is also nonzero there when \(p\ne r\): by stationarity of \(x^3\), \((3\lambda+6\kappa)\mathbb E x^3=6\kappa(r-p)\mathbb E x^2\). At every degree \(j\ge3\), pairing
\[
  H_\epsilon x^2=(2\lambda+2\kappa)x^2
                 -2\kappa(r-p)x-2\kappa pr-2\epsilon q_0P
\]
with the corresponding eigenfunction kills the linear and constant terms. When \(p=r\) this same argument applies at degree one since the linear term is absent. The pairing of \(q_0P\) with each such eigenfunction at zero is an entire nonzero function of \(u\). Identical vanishing would force that eigenfunction times the positive interior factor \(q_0(x+p)(r-x)\) to be orthogonal to all polynomials. As in S7 avoid countably many exceptional choices of \(u\), then of \(\epsilon\), and interpolate to the resulting witness. This proves the claim. The eigenvalue \(\lambda\) stays simple first radially by the monotone derivative argument of Theorem I.
