# Uniform subexponential Jacobi growth including singular geodesics

## 1. A dynamical obstruction in every dimension

Keep the all-order comparison on a closed connected smooth Riemannian manifold \(M\) with a complete nonconstant finite band of eigenletters. Use either a fixed infinite set of times with a common finite jump cap or a prescribed finite list of rank greater than the proposed dimension. Assume only that the gradient algebra \(\mathcal A\) has full differential rank at a single point, as in [V](lead_valence.md). No local homogeneity, curvature sign or fixed set of regular states is required. Write \(G^t\) for the unit geodesic flow and use any smooth norm for its differential.

**Theorem GD.** The existence of a finite-dimensional separated comparison as above forces
\[
      \lim_{T\to\infty} T^{-1}\log
             \sup_{|t|\le T,\ w\in SM}\|d_wG^t\|=0.                 \tag{GD1}
\]
In particular the topological entropy of the geodesic flow is zero. Every periodic geodesic, even one lying entirely where the observation rank drops, has only unit-modulus monodromy eigenvalues. A single closed geodesic with a hyperbolic multiplier therefore excludes these comparisons.

More precisely, on a suitable compact finite cover, for each fixed initial state \(w\) there is an open neighborhood \(O_w\), an integer \(B_w\) and a constant \(C_w\) such that
\[
           \|d_wG^t\|\le C_w(1+|t|)^{B_w}
                           \qquad\text{whenever }G^t w\in O_w .      \tag{GD2}
\]
The estimate concerns **all** returns of that state, including short and zero returns. The constants can depend on the state. We deduce the uniform subexponential bound by a compactness argument on the projectivized tangent dynamics. The [uniform extension GU](lead_uniform.md) upgrades this to a uniform polynomial differential bound, including singular observations.

For an immersive embedding tuple the derivative along each generic regular state is already controlled by differentiating a trigonometric formula. In the present situation the original tuple can be singular on entire geodesics. The proof uses divided jets of reached eigenfunctions and the finite isometric quotient, so it also works on those exceptional trajectories.

## 2. Smooth invariant coordinates are quotients of measured functions

Pass to the connected finite Riemannian cover \(X=\widehat M\) with finite isometry group \(D\) given by [AQ](lead_analytic.md). The metric and pulled gradient expressions are analytic in its atlas. Use the same symbol \(G^t\) on \(SX\). All norm growth results descend by local isometry. The lifted reached space is the full \(L^2(X)^D\). Let
\[
        \mathcal W=\Span_{\mathbb R}\{w1:w\text{ a word in }L
                      \text{ and observed multiplications}\}.
\]
Here and below span means finite linear span. By [V §2](lead_valence.md), this is exactly the algebraic direct sum of the invariant eigenspaces on the finite cover. To recall the argument, row interpolation gives finite spectral support for each word, so every spectral projection on a single word can be made by a polynomial in \(L\) on its finite energy list. The word span therefore contains every projected generating vector and, by density and finite multiplicity in each energy, the entire reached level. The cover identification is by an intertwining isometry, so the same holds after lifting. Consequently \(\mathcal W\) is dense in \(C^\infty(X)^D\) for every fixed \(C^j\) norm by smooth spectral expansion, or by elliptic Sobolev estimates and truncating powers of \(1+L\).

Choose \(d\) algebra elements \(u_i\) with independent differentials somewhere. Put
\[
           a=\det(\Gamma(u_i,u_j)),\qquad
                     R=\mathcal A[a^{-1}] .
\]
The algebra \(R\) on \(\{a>0\}\) is stable under coordinate partial derivatives and \(L\), by the inverse gradient Gram matrix and (V3). Thus for every \(h\in\mathcal W\) there are \(m\) and \(f\in\mathcal A\) with
\[
                                  a^m h=f.                         \tag{GD3}
\]
The identity holds on **all** \(X\) by continuity, since \(a\) is a nonzero analytic function. For a finite collection of such \(h\) use a common exponent by multiplication. No regularity for division at a zero of \(a\) is inferred from the quotient representation alone. The smooth functions \(h\) already exist.

## 3. Jet bounds and division on returns

Fix any gradient expression \(f\). The positive-time comparison gives a uniformly finite trigonometric expansion for \(f(\pi G^t w)\), where \(\pi:SX\to X\) is projection. The scalar recurrence lemma of [AC §3](audit_rc.md), also used in [AS §7](audit_singular.md), supplies an analytic monic polynomial in the time derivative whose roots are imaginary and whose coefficients depend analytically on \(w\). Indeed the maximal-size nonzero leading Hankel minor gives the recurrence meromorphically, the finitely generated shift module gives integral coefficients at all real analytic germs, and the characteristic roots on the compact real state space remain imaginary by continuity. These arguments do not require immersion. The zero scalar function is harmless.

Consequently, in any fixed initial-state coordinates and at every fixed \(w\), **each finite-order derivative in \(w\)** of \(f(\pi G^t w)\) is an exponential polynomial in \(t\) with imaginary exponents and polynomial coefficients. For a direct proof differentiate the constant-time-coefficient scalar ODE in the state. Its right hand side is then a linear combination of lower initial-state derivatives and their time derivatives with coefficients evaluated at \(w\). Induction and the elementary solution of a constant-coefficient inhomogeneous ODE give the assertion, including when roots merge. Each specified jet is bounded by a polynomial in \(1+|t|\), with constants allowed to depend on \(w\).

We need a lower estimate only on intervals of a fixed positive width. Any nonzero exponential polynomial \(b(t)\) with imaginary exponents satisfies, for a fixed nonempty closed interval \(I\) with nonempty interior,
\[
               \max_{s\in I}|b(T+s)|\ge c(1+|T|)^{-m}             \tag{GD4}
\]
for some \(c>0\) and integer \(m\). On the finite-dimensional span of all frequency-polynomial monomials present and their lower powers, translation by \(-T\) has norm bounded by \(C(1+|T|)^m\) in the supremum norm on \(I\). This is a genuine norm by analytic continuation. Apply this inverse translation to the translate by \(T\). The same estimate works for the product of any fixed finite list of such nonzero functions.

Here is the division argument. Fix a finite list \(h\in\mathcal W\) with common denominator \(a^m\) as in (GD3). In a chart of \(SX\) about a fixed state \(w\), put
\[
           A(t,w')=a(\pi G^t w')^m,\quad
              H(t,w')=h(\pi G^t w'),\quad
              R_f(t,w')=f(\pi G^t w').
\]
Let \(j\) be the least order of an initial-state derivative of \(A(t,w')\) at \(w\) that is not identically zero in \(t\). Such an order exists already at \(t=0\), because \(a\) is nonzero analytic and \(\pi\) a submersion. Denote by \(A_j(t)\) the degree-\(j\) Taylor polynomial component at that state. Choose one nonzero coefficient \(b(t)\) in \(A_j(t)\). All lower components of \(A\) vanish identically along the trajectory. For a second time shifted by a fixed \(\epsilon>0\), the same lower components vanish and \(b(t+\epsilon)\) is not identically zero. Apply (GD4) to
\[
                             b(t)b(t+\epsilon).
\]
There is \(s\in I\) for which the absolute value of each factor at \(T+s\) is at least \(c'(1+|T|)^{-m'}\) for fixed positive \(c'\) and finite \(m'\), since each has a polynomial upper bound. At both times \(t=T+s,T+s+\epsilon\) this gives a polynomial lower bound for \(\|A_j(t)\|\).

Denote the other homogeneous Taylor components by analogous subscripts. At either time,
\[
               A_j H_l=(R_f)_{j+l}-\sum_{i=1}^{l} A_{j+i}H_{l-i}.
                                                                    \tag{GD5}
\]
For polynomials of fixed degrees \(j,l\) the norm of their product is at least a positive constant times the product of their norms. Indeed use compactness of their two unit spheres and absence of zero divisors. By (GD5) and induction on \(l\), every \(H_l\) through order two is bounded by a fixed polynomial in \(1+|T|\) at both times. This establishes polynomial bounds on the first and second initial-state derivatives of all the chosen smooth \(h\) at once. The two-time choice avoids the need for a velocity derivative of a quotient at a critical point.


## 4. A quadratic invariant test near the correct stabilizer

Let \(D_w\) be the stabilizer of the full unit velocity state \(w\) under \(D\). For every sufficiently small positive \(s\), the point \(\pi G^s w\) has stabilizer exactly \(D_w\). Indeed an isometry fixing the initial point but not its velocity cannot fix points of the short initial geodesic segment by exponential coordinates, and an isometry moving the initial point stays away by continuity. The group is finite, so one short segment suffices for all elements. Every point along this trajectory, at any return time, is fixed by \(D_w\).

Choose a small \(s_0>0\) in this segment and \(0<\epsilon<\operatorname{inj}(X)\) such that \(s_0+\epsilon\) is still in the segment. Around each of the two points \(x=\pi G^{s_0}w,\pi G^{s_0+\epsilon}w\), take a small ball disjoint from all its translates by elements outside \(D_w\). On the fixed set of \(D_w\) within that ball the isotropy is exactly \(D_w\). This fixed set is a smooth totally geodesic submanifold locally, with tangent space the joint fixed subspace, by exponential coordinates at a fixed point.

There is a finite list \(h_0,\ldots,h_q\in\mathcal W\) for which, at every point \(y\) on this fixed set sufficiently near \(x\), a linear combination
\[
                   H_y=h_0+\sum_{i=1}^q c_i(y)h_i
\]
has \(dH_y(y)=0\) and \(\operatorname{Hess}H_y(y)\ge c\,g_y\) for a fixed \(c>0\). The coefficients are bounded on this neighborhood. To see this, first use a local squared normal-coordinate distance from \(x\) and the linear forms of an orthonormal basis of fixed covectors, say \(q\) of them. These are invariant under \(D_w\). Cut off radially and extend by disjoint translates to smooth \(D\)-invariant functions. Approximate in \(C^2\) by elements of \(\mathcal W\), using Section 2. The linear coordinates still have independent differentials on the fixed submanifold, while the first approximant has small gradient and uniformly positive Hessian at \(x\). Solve for the gradient cancellation on the fixed tangent, reducing the neighborhood as necessary. The solution is small and bounded. There are no other gradient components by invariance. The Hessian remains uniformly positive by continuity. For a zero-dimensional fixed set the gradient vanishes without adjustment.

Choose the interval \(I\) centered at \(s_0\) small enough for the indicated neighborhoods at \(s,s+\epsilon\), and \(O_w\) a small neighborhood of \(w\) so that the corresponding base points from all states in \(O_w\) are in the same respective neighborhoods. Whenever \(G^T w\in O_w\), apply Section 3 to both lists, choosing \(s\in I\) simultaneously. At the actual target points the stabilizer condition holds, as noted above. For \(t=T+s,T+s+\epsilon\) take the corresponding combination with coefficients **frozen** at \(y=\pi G^t w\). The second initial-state derivative in any coordinate direction \(\xi\) equals
\[
   \partial_\xi^2 (H_y\circ\pi G^t)(w)
       =\operatorname{Hess}_y H_y
               \big(d_w(\pi G^t)\xi,d_w(\pi G^t)\xi\big).
\]
The derivative of the map of order two itself disappears because \(dH_y(y)=0\). The left side has a polynomial bound by (GD5). Thus \(d_w(\pi G^t)\) has polynomial norm at both selected times.

The two-point map \(w'\mapsto(\pi w',\pi G^\epsilon w')\) has a uniformly bounded inverse differential on its image for \(0<\epsilon<\operatorname{inj}(X)\). This follows from the smooth inverse short exponential map and compactness. The two position estimates therefore give a polynomial bound for \(d_w G^{T+s}\), and composing with the bounded short-time inverse \(G^{-s}\) proves (GD2).

## 5. From returns to all states and times

This implication is elementary using the usual ergodic theorem and recurrence. Consider the compact unit tangent bundle of the state manifold \(SX\), with transformation
\[
             \Phi(w,\xi)=(G^1w,d_wG^1\xi/\|d_wG^1\xi\|).
\]
The continuous scalar observable \(\ell(w,\xi)=\log\|d_wG^1\xi\|\) has partial sums exactly \(\log\|d_wG^j\xi\|\). For any \(\Phi\)-invariant probability the Birkhoff averages exist almost everywhere, and almost every \((w,\xi)\) returns arbitrarily close to itself by Poincaré recurrence, using a countable base. By (GD2) along this subsequence the limiting average is at most zero. Consequently every invariant probability has \(\int\ell\le0\). If arbitrarily long positive orbit segments had average at least a fixed \(\epsilon'>0\), compactness would yield a weak limit of their empirical probabilities, invariant by telescoping, with integral at least \(\epsilon'\). This contradiction proves the uniform upper bound at all sufficiently large positive integers. The same argument applies to the inverse using (GD2) at negative returns. Uniform bounds on the derivatives at times of absolute value at most one give (GD1).

To see the entropy conclusion directly, for fixed small separation \(\delta>0\), a \(\delta\)-separated family of orbit segments of length \(T\) must be initially separated by at least \(\delta/\sup_{|t|\le T}\|dG^t\|\). A compact Riemannian manifold of dimension \(2d-1\) has packing bound \(C r^{-(2d-1)}\) at distance \(r\). The resulting exponential growth rate is zero by (GD1). At a periodic geodesic use the positive and negative multiples of its period to bound each multiplier respectively by one in modulus and by one in inverse modulus.

Thus every negative-curvature closed-geodesic instability with an expanding multiplier is an obstruction, even if the geodesic lies entirely in a singular observation set. For instance a periodic geodesic with a periodic parallel normal line on which the normal curvature operator is the constant \(-\kappa^2\), \(\kappa>0\), has multiplier of modulus \(e^{\kappa T}\) in its Jacobi equation for period \(T\). Products with other factors do not remove this obstruction under the same full-rank condition.

The proof of GD uses the finite quotient description, recurrence coefficients and local smooth division only where explicitly indicated. It does not invoke a uniform estimate on the inverse differential of the original probes, which could fail even on a dense open set. The requirement of a complete all-order high-rank comparison remains essential to this derivation.


## 6. Upgrading the return estimate to a polynomial bound at every time

The return argument suffices for uniform subexponential growth. A further use of the gradient algebra gives a stronger pointwise statement with no restriction to returns.

**Theorem GD3.** At each \(w\in SX\) there exist \(C_w,B_w<\infty\) with
\[
                    \|d_wG^t\|\le C_w(1+|t|)^{B_w}
                              \qquad(t\in\mathbb R).              \tag{GD6}
\]
This conclusion descends to \(SM\). In particular every fixed Jacobi field has polynomial bounds in both time directions. See [GU](lead_uniform.md) for the uniform version.

**Proof.** At a point \(y\in X\), put
\[
               E_y=T_y^*X\oplus\operatorname{Sym}^2(T_y^*X),\qquad
               J(h)_y=(dh,\operatorname{Hess}h)_y.
\]
The gradient and Hessian jet map sends \(\mathcal W\) onto \(E_y^{D_y}\), where \(D_y\) is the point stabilizer. Indeed any invariant pair of tensors can be prescribed by a linear plus quadratic polynomial in normal coordinates, cut off and extended by the finite group just as in Section 4. Thus the image is dense by \(C^2\) approximation and equals the stated finite-dimensional space. Put \(r=\max_{t\in\mathbb R}\dim E_{\pi G^t w}^{D_{\pi G^t w}}\). This is a maximum of attained integers in a finite set. Choose one maximizing time and \(h_1,\ldots,h_r\in\mathcal W\) whose jets there form a basis. Set
\[
                       \Delta(y)=\det(\langle J(h_i),J(h_j)\rangle_y).
\]
This smooth invariant function has a representation \(a^m\Delta=f\) with \(f\in\mathcal A\). In fact in the regular coordinates \(u\) of Section 2, all \(h_i\), all entries of the metric and cometric, their differentiated entries and the Christoffel coefficients belong to \(R\) by the quotient rule. Thus all Hessian inner products belong to \(R\) on \(\{a>0\}\). Multiplication by one power of \(a\) sufficiently large and continuity give the global identity.

Use Section 3 with a common exponent in (GD3) for \(\Delta\) and all these \(h_i\). Write \(b(t)\) for the chosen lowest nonzero denominator jet coefficient. The function
\[
                   e(t)=b(t)\Delta(\pi G^t w)
\]
is also an exponential polynomial by (GD5) at \(l=0\), applied to the possibly different numerator for \(\Delta\). It is not identically zero because \(\Delta\) is positive on a time interval about the chosen maximizing time and \(b\) is nonzero analytic. Choose \(s\) in a fixed short closed interval with interior by (GD4) applied to
\[
                       b(t)e(t)b(t+\epsilon)e(t+\epsilon).
\]
At \(t=T+s,T+s+\epsilon\) both \(|b(t)|\) and \(|e(t)|\) are bounded below by an inverse polynomial in \(1+|T|\), and above by a polynomial. Hence \(\Delta(\pi G^t w)\) has the same lower bound with possibly different exponent. At both target points \(y\), the chosen \(r\) jets are independent. By maximality of \(r\) they span all invariant first and second jets there. Their individual norms are bounded globally by smoothness. The Gram inverse thus has norm bounded by a polynomial in \(1+|T|\), by the cofactor formula. One can realize the invariant pair \((0,g_y)\) by a linear combination of these \(h_i\) with coefficients of at most the same polynomial order. Applying the second-derivative calculation of Section 4 to that frozen combination gives a polynomial bound for \(d_w(\pi G^t)\) at both chosen times, using (GD5) for each \(h_i\). The same inverse short exponential map recovers the full differential. This proves (GD6).

Jacobi fields from variations through unit-speed geodesics are covered directly by (GD6) in the Sasaki norm. The remaining speed variation contributes a multiple of \(t\dot\gamma(t)\), which has linear size. This proves the final assertion. \(\square\)

## 7. A consequence for synchronized asymptotics at regular or singular points

For every \(h\in\mathcal W\) and every \(w\in SX\) the scalar signal \(h(\pi G^t w)\) is a quotient of two exponential polynomials with imaginary frequencies, using the lowest nonzero denominator jet as in Section 6. This includes geodesics on which the original denominator vanishes identically. The same holds for all initial-state derivatives of any fixed order by repeated use of (GD5).

The independent [AG3](audit_gd.md) gives exact quasiperiodicity and recurrence at singular states by a higher jet Poisson contraction. In particular the error term in (GD7) below can be set to zero and asymptotic states coincide. The direct division argument already gives the following estimate. For every \(h\in\mathcal W\), a bounded continuous function \(H\) on a finite-dimensional compact torus \(T\), a real angular velocity vector \(\omega\), and a constant \(C\) depending on the signal satisfy
\[
           |h(\pi G^t w)-H(e^{it\omega})|\le \frac{C}{1+|t|}
                                      \qquad(t\in\mathbb R).      \tag{GD7}
\]
The same function \(H\) works at both ends of time. In particular two geodesics approaching one another synchronously at \(+\infty\) also approach one another at \(-\infty\) after projection of their positions to the finite isometric quotient \(X/D\). This assertion does not imply equality of the two geodesics on a singular stratum.

**Proof.** Write the signal as \(A(t)/B(t)\), \(B\ne0\), with any real singularities interpreted by smooth continuation. The case \(A=0\) is trivial. Take one rational frequency basis divided by a fixed integer to express both in Laurent monomials in \(e^{it\omega}\), with the components of \(\omega\) rationally independent. Write \(b\) for the highest time-polynomial degree of \(B\). The highest time-polynomial degree of \(A\) is at most \(b\) by boundedness and the density of the phase flow at arbitrarily large times. Let \(A_b,B_b\) denote these leading Laurent coefficients, allowing \(A_b=0\).

For any phase \(z\) choose \(t_j\to\infty\) with \(e^{it_j\omega}\to z\). By compactness the states \(G^{t_j} w\) have a convergent subsequence. The limiting time signal on this trajectory satisfies
\[
                  B_b(ze^{is\omega})H_z(s)=A_b(ze^{is\omega})
                                                 \quad(s\in\mathbb R).
\]
The denominator is not identically zero on any such line by density and \(B_b\ne0\), so the continuous solution is unique. Thus \(H_z(s)=H(ze^{is\omega})\) for \(H(z)=H_z(0)\), independent of subsequences. Compactness of the joint phase-state closure and uniqueness of the scalar signal prove continuity.

For the rate, fix a short real interval \(I\) containing zero in its interior. The functions \(s\mapsto B_b(ze^{is\omega})\) have only finitely many zeros on each compact complex disk and never vanish identically. The signal \(s\mapsto h(\pi G^s w')\) is analytic in a common small complex disk about zero for all real \(w'\in SX\), with uniform bound. To see this for \(h\), use its representation as a differential word in analytic letters and the analytic metric. Compactness gives a finite atlas and a uniform local extension time. The same bound applies for \(H_z\) by its representation on limiting trajectories. By compactness of \(T\), one can choose finitely many small circular contours centered at zero inside this disk and a number \(c>0\) such that each phase \(z\) admits one of the contours with \(|B_b(ze^{is\omega})|\ge c\) throughout. Indeed choose a radius avoiding the isolated zero set at each \(z\), preserve the strict lower bound locally and use a finite cover.

Put \(z=e^{it\omega}\). Uniformly on the disk, \(t^{-b}B(t+s)\) differs from \(B_b(ze^{is\omega})\) by \(O(|t|^{-1})\), and the analogous statement holds for \(A\). On the selected contour the two quotients differ by \(O(|t|^{-1})\) for large \(|t|\). Their holomorphic continuations inside the contour agree respectively with the actual and limiting signals by the real identities. The maximum modulus principle gives the same estimate at zero, proving (GD7). The argument works also for a constant phase torus, with no nonconstant frequencies.

If two such signals approach one another at \(+\infty\), their continuous torus models coincide along the entire real line, since the pair of phase trajectories has arbitrarily large simultaneous returns to its starting point. At \(-\infty\) the two signals thus approach one another as well. Apply this to every \(h\in\mathcal W\). These functions separate \(D\)-orbits by the uniform approximation in Section 2. Compactness gives the claimed quotient-distance conclusion by a subsequence contradiction. \(\square\)


## 8. Uniform polynomial orbit complexity even at singularities

**Theorem GD4.** Under GD the full unit geodesic flow has finite polynomial entropy. More explicitly there is a finite \(N\), independent of precision, such that the number of orbit segments on \([0,T]\) distinguishable at any fixed positive accuracy \(\epsilon\) is \(O_\epsilon((1+T)^N)\), uniformly over **all** initial states. In fact the same estimate holds for the geodesic flow on the entire bounded speed disk bundle, at any fixed speed cap. A bound in terms of fixed ambient dimensions and chain lengths is given at the end of the proof.

The proof uses only finite sign-pattern counts in the ambient trigonometrically controlled coordinates. This avoids confusing (GD6), where constants may depend on the state, with a uniform estimate for the differential. The degree bounds below are sufficient for finiteness and are not optimized.


**Finite separation of the quotient.** The functions of \(\mathcal W\) uniformly approximate all continuous invariant functions and separate the finite-group orbits. There is one finite separating tuple \(h_1,\ldots,h_l\in\mathcal W\), independent of accuracy. Here is the local justification. For a pair of points in \(X\times X\), the ideal of germs of differences \(h(x)-h(y)\) is finitely generated by a finite sublist since the local analytic ring is Noetherian. On a sufficiently small neighborhood, stratify the simultaneous zero set of this sublist into finitely many connected analytic strata, and retain only strata incident to the original pair by discarding a closed set disjoint from the pair. This is the ordinary local analytic stratification of semianalytic sets, obtainable for instance from [Bierstone and Milman, *Semianalytic and subanalytic sets*](https://www.numdam.org/item/PMIHES_1988__67__5_0/). If a sublist already separates the original pair, a neighborhood follows by continuity instead. Each difference vanishes as a germ on this common zero set, hence on a relatively open subset of every retained incident stratum. The identity theorem on each connected stratum gives vanishing there. Thus a neighborhood works for all differences even if the representations by germ generators initially used different neighborhoods. A finite subcover of the compact product gives the assertion.

**The denominator trick at regular starts.** Use a common numerator tuple \(f_i\) and \(A=a^m\) with \(Ah_i=f_i\) as in (GD3). The signals of \(A,f_i\) are finite exponential sums with a fixed common maximum number \(k\) of distinct joint frequencies. This holds uniformly on the bounded speed disk by homogeneity of time, including speed zero. Fix a time step \(\tau>0\) so small that geodesic segments of speed at most the given cap are determined by their positions a time \(\tau\) apart via the short inverse exponential map. At the discrete times \(t=j\tau\), \(j=0,\ldots,\lceil T/\tau\rceil+1\), we may restrict to the dense set of initial states where all sampled \(A\)'s are positive, since the finite-time geodesic maps are diffeomorphisms of the disk bundle and \(a>0\) is dense. The same is true on the unit bundle.

On this set the sampled comparisons to a real threshold \(c\),
\[
                      h_i(\pi G^{j\tau}w)\ \lessgtr\ c,
\]
including equality, are precisely signs of \(f_i-cA\). These are polynomial signs of degree at most \(j+1\) in the real and imaginary parts of the amplitudes and the real and imaginary parts of the sampled phases \(e^{i\tau\omega_r}\), \(1\le r\le k\). Pad by zeros as necessary. For any fixed finite list of thresholds the number of signs tested is \(O_{\tau,\epsilon}(1+T)\), the degree bound is \(O_\tau(1+T)\), and the number of real variables is \(N_0=2k(l+2)\), independent of \(T,\tau,\epsilon\). The real polynomial sign-condition bound of Alon, as recorded by [Basu, Pollack and Roy, Section 3.2, p. 5](https://www.math.purdue.edu/~sbasu/combinatorica_final.pdf#page=5), gives \(O_{\tau,\epsilon}((1+T)^{2N_0})\) sign patterns, allowing zero signs. Rounding the bounded observed values to any fixed grid gives the same upper bound on distinct codes. The denominator in the test is essential near singular orbits.

**From the quotient to the whole dynamics.** A quotient position code alone could admit multiple lifts each time it crosses a singular stratum. The following stronger bound, sufficient for polynomial orbit complexity, avoids choices of a lift at each sampled time. For every fixed \(T\) consider the actual real analytic map from initial state to the parameter data consisting of the above amplitudes and sampled phases on a maximal-rank regular patch. We will bound the number of **connected pieces** of each code in the initial-state parameters. Continuity on each piece prevents branching from increasing the covering count in time.

First describe exact coordinates on a dense open set of the initial-state manifold. For \(a>0\) the \(u=(u_1,\ldots,u_d)\) are local position coordinates. The finitely many functions \(A,f_i\), all cometric coefficients and the coefficients of a generic detecting linear combination have algebraic dependence over \(\mathbb R(u)\) by V. Avoiding their finitely many discriminant and denominator loci, one may treat these quantities as local algebraic functions with finitely many branches. For each, take the minimal polynomial over \(\mathbb R(u)\) on the connected analytic manifold and clear denominators. At every point under consideration its value is a simple root. The individual roots can be ordered on the real finite-root locus. The same holds for time derivatives through any fixed order using velocity coordinates \(\xi=du(v)\), by implicit differentiation and the geodesic equation. The maximal-size leading Hankel determinant for one detecting scalar combination is nonzero on a dense open locus. The common ordered real frequencies are then algebraic over these coordinates, and the vector amplitudes are obtained by Vandermonde inversion. If one conditions on unit speed, use homogeneity of determinants so that the dense open condition persists there.

There is a fixed finite list of compact coordinate boxes covering \(X\) in analytic charts. Restrict to the interiors of slightly smaller closed boxes still covering \(X\). On each box all restricted analytic graphs just used are globally subanalytic. However, using this fact alone to count connected components of oscillating codes would not suffice. Instead we use polynomial separation of a **finite regular cover** very directly. Let \(b_0\in\mathcal A\) and \(W=(u,A_{\rm met},F,b_0)\) be as in [AT §2](lead_lifts.md), where \(A_{\rm met}\) denotes the matrix of cometric coefficients. Enlarge the code if necessary to include these coordinates. On the base at \(b_0>0\) equality of \(W\) forces equivalence under \(D\). The image of this open set in \(W\) is semialgebraic, for the following reason. Over the open parameter set where discriminants and leading coefficients do not vanish, restrict the \(u\) variables also away from the algebraic zero sets of the norms over \(\mathbb R(u)\) of the nonzero algebraic functions \(b_0,a\). On each connected component of this real semialgebraic parameter set the ordered root branches are continuous, real analytic and semialgebraic. The realized tuples of branches give open and closed subsets there. Openness uses the invertible coordinate Jacobian. Closedness follows by compactness of \(X\), continuity of the functions and the exclusion of discriminants. There are finitely many connected components. Hence the realized subset, with each additional finite root choice, is semialgebraic. The map from the regular preimage in \(X\) to this base parametrized by \(u\) and the realized branches is a finite covering of degree at most \(|D|\), since all remaining identifications are finite-group identifications and there is no isotropy at a point where \(du\) has full rank. The same applies to initial positions and velocities in the bounded disk, using \(\xi\) and the quadratic speed bound. The auxiliary variables for the remaining frequency roots and amplitudes are now algebraic graphs on a semialgebraic subset as just shown. We keep the dense subset where the maximal-rank branch formulas apply. Distinct frequency orderings can also be handled by separate finite charts.

It remains to attach the sampled phases without adding an uncontrolled number of components. On the regular parameter sets the frequencies are uniformly bounded, by the analytic recurrence with coefficients bounded on the compact state disk. Decrease \(\tau>0\) once so that \(|\tau\omega_r|<\pi/2\) throughout. Use each frequency as a separate ambient real variable, cut to a fixed slightly larger open box preserving this inequality. Adjoin \(t_r=\tan(\tau\omega_r/2)\) as Pfaffian functions on this box. They share a fixed Pfaffian chain since
\[
                     \partial_{\omega_r}t_r=(\tau/2)(1+t_r^2)
\]
and all other derivatives are zero. The complex phase is \((1+i t_r)/(1-i t_r)\). Every sign test is now a polynomial in the ordinary coordinates and the chain variables, of degree \(O_\tau(1+T)\) after multiplying by positive denominators. Include the positive-denominator tests for the sampled \(A\)'s and the fixed polynomial sign conditions defining the semialgebraic parameter sets. One may take all remaining coordinate boxes bounded as well. On real data velocities in the \(u\)-coordinates are bounded by compactness, and the amplitudes are bounded by the supremum norm of each signal using Fourier averaging. No inverses need to be introduced as unbounded variables. Fixed semialgebraic graphs can simply be used via their sign descriptions.

We invoke here the standard fixed-chain component estimates for semi-Pfaffian sets. In a fixed open box adjacent to whose closure the chain extends, finitely many Pfaffian functions of common fixed chain and degree \(O(1+T)\) number \(O_\epsilon(1+T)\). The sum of component counts of their realizable sign conditions is bounded by \(C_\epsilon(1+T)^B\) for a fixed exponent \(B\) depending only on chain and ambient dimensions. A proof and the precise reference are given below. Consequently the sum of component counts of the codes in the parameter sets, and then in the initial-state manifold by the degree bound for the finite covering, is polynomial as well. This argument uses connected components, so the elementary exponent \(2N_0\) for signs alone is **not** asserted for the lifted flow.

For two positions with close \(h\)-values their distance modulo \(D\) is uniformly small, by the compact quotient embedding. Choose the grid so that in a connected component of a code all sampled positions lie within \(\delta\) of some translate of the corresponding position of a fixed reference trajectory in this component. At each time index the connected image therefore lies in the union of at most \(|D|\) balls of radius \(\delta\), and has diameter at most \(2|D|\delta\) by a chain of overlapping balls. This is a separate conclusion at each time and does not require choosing a common group element between sample times. Uniform continuity of the short inverse exponential map then makes the velocity states close at each sample through \(T\). Uniform continuity of the flow over one step fills all intervening times. For any requested \(\epsilon>0\) choose \(\delta\) sufficiently small to make the entire segment diameter \(<\epsilon/2\). The closure of each such set has segment diameter at most \(\epsilon/2\). Since for fixed \(T\) there are only finitely many components and the coded subset was dense, their closures cover all states. Thus a separated set of segments has cardinality at most the total component count, as claimed. This proves polynomial entropy with exponent \(B\), independently of the grid size.


**Component estimate used above.** In our fixed ambient dimension \(m\), the common tangent chain has length \(k\) and derivative degree two. We test \(s=O_\epsilon(1+T)\) Pfaffian functions of second degree \(\beta=O(1+T)\). Apply [Gabrielov and Vorobjov, Theorems 3.4 and 3.7, pp. 7–8](https://www.math.purdue.edu/~gabriea/GV02.pdf#page=7). The latter bounds the number of realizable sign patterns by \(O((1+s\beta)^{m+k+1})\). Each exact sign condition is a conjunction of equations and strict inequalities, using negatives when needed. The former bounds its component count by \(O((1+s)^m(1+\beta)^{m+k})\). To work throughout with open boxes, one can equivalently change each input coordinate of the fixed bounded box by the bijection \(x\mapsto a+b x/\sqrt{1+x^2}\) from the real line onto that coordinate interval. Adjoining \((1+x^2)^{-1/2}\) in each coordinate then gives a fixed Pfaffian chain on all of Euclidean space, with bounded derivative degrees and a constant length increase. The tangent functions still satisfy polynomial differential equations in this chain by the elementary chain rule. This avoids any issue of domain boundaries for the estimates. Thus one can for instance take \(B=4m+3k'+2\) after increasing the chain length to \(k'=k+m\). The grid affects only constants. All fixed semialgebraic restrictions are unions of the resulting sign conditions. Connected components admit path lifting through the finite covering used above, by the usual local path connectedness of restricted analytic sets or the corresponding stratification, so the total bound grows by at most that fixed degree.

The present component proof is independent of uniform derivative bounds. It supplies a finite orbit-count exponent from the old data even when individual regular charts become singular on part of the manifold.
