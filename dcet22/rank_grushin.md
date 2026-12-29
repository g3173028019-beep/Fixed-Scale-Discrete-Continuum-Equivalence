# RGn. A local second-order rank-two obstruction on a four-torus

**Theorem RGn.** On one smooth four-torus with smooth positive probability density there is a conservative, symmetric, bracket-generating second-order differential diffusion and one fixed complete finite embedding cutoff such that at every finite list of positive times of rational rank \(r\ge2\), comparison of stationary words through five with all positive mixed gaps forces
\[
           |B_{\lceil CD\rceil}(o)|\ge c D^{r+1}\log D
\]
at every fixed center along an unbounded sequence of integers \(D\). In particular at two independent times a separated realization requires at least four Euclidean coordinates, with no restriction on the hidden spectra except the specified band cutoff. The entire continuum generator is local. The principal symbol is degenerate along hypersurfaces. This does not prove an exclusion for an ordinary uniformly elliptic Laplace–Beltrami generator. No four-coordinate upper bound is asserted here.

## 1. Building the observable square

Use angular coordinates \(x,y,\theta,z\), each of period \(2\pi\). On the first two circles with Haar probability set
\[
          A=-\partial_x^2-\sin^8 x\,\partial_y^2 .
\]
For \(s\ge1\), let \(\mu_s\) be the lowest periodic eigenvalue of \(-\partial_x^2+s^2\sin^8 x\) and \(\varphi_s\) a real positive normalized ground state. Positivity and simplicity follow by one-dimensional minimization, taking absolute values and uniqueness of the second-order initial value problem. For integers \(n\ge1\), put \(u_n(x,y)=\sqrt2\varphi_n(x)\cos(ny)\). These are orthonormal eigenfunctions of \(A\).

We record uniform constants for
\[
           c s^{2/5}\le\mu_s\le C s^{2/5},
       \qquad c s^{-3/5}\le\mu_s'\le C s^{-3/5}.               \tag{RGn1}
\]
The upper energy bound follows by a normalized bump of width \(s^{-1/5}\) at zero. Thus the kinetic energy is at most \(Cs^{2/5}\). The elementary one-dimensional bound
\(\|\varphi_s\|_\infty^2\le C(1+\|\varphi_s'\|_2)\)
follows by integrating the derivative of the square from one point of bounded value. Hence at most half the mass lies within distance \(\delta s^{-1/5}\) of the two zeros of the sine for fixed sufficiently small \(\delta\). The potential energy on the complement is \(\gtrsim s^{2/5}\). This gives the lower bound and both derivative bounds by \(\mu_s'=2s\int\sin^8 x\,\varphi_s^2\), integrating in normalized Haar measure. Differentiability follows from the isolated simple eigenvalue under a smooth bounded potential perturbation, or from the two variational bounds at \(s,s+h\) and continuity of the normalized ground state. Iterating the eigenfunction equation gives polynomial bounds on every fixed smooth norm of \(u_n\).

Consequently, for sufficiently small fixed \(\eta>0\),
\[
          F(x,y)=\left(1+\eta\sum_{n\ge1}
                           e^{-\log^2(2+n)} u_n(x,y)\right)^{1/2}
\]
is smooth, bounded away from zero and close to one in \(C^2\). Fix \(C_0=1\), \(G=C_0-(AF)/F\ge1/2\). The operator
\[
                       L_3=A-G(x,y)\partial_\theta^2
\]
on the three-torus is symmetric in Haar measure. It has the exact eigenfunctions
\[
          b_1=\sqrt2 F\cos\theta,\qquad b_2=\sqrt2 F\sin\theta
\]
at level \(C_0\). The function \(F^2=(b_1^2+b_2^2)/2\) is a measured pair combination.

## 2. Adding a source of independent output windows

Take the weighted circle from [U, Section 1](../dcet2/upper.md), with generator \(L_l=-\partial_z^2-2l'(z)\partial_z\), stationary probability proportional to \(e^{2l}dz\), and normalized first probe \(w\). Its square has coefficients at least \(e^{-C\log^2(2+j)}\) on even Neumann modes \(\psi_{2j}\) of levels \(\gamma_{2j}=4j^2+O(1)\) for every large \(j\). Use
\[
                         L=L_3+aL_l
\]
for a fixed \(a>0\). If desired choose \(a\) avoiding all coincidences in the simple list \(\{\mu_n+a\gamma_{2j}\}\), including the constant directions. This only excludes countably many ratios. The argument requires just the indicated tensor components.

The operator is the sum of the four quadratic-form squares of \(\partial_x,\sin^4x\,\partial_y,\sqrt G\,\partial_\theta,\sqrt a\,\partial_z\) in the product probability. It satisfies the bracket condition since at most four brackets with \(\partial_x\) recover the missing \(y\)-direction. The ordinary subelliptic estimate, compact resolvent and smooth regularity of powers apply, as in [Laurent and Léautaud, Theorem 1.4 and Appendix B.1](https://laurentca.pages.math.cnrs.fr/pageweb/papiers/Hypoelliptic.pdf#page=4). In particular iterating the Sobolev estimates bounds every fixed smooth norm by a finite graph norm of powers of \(1+L\). The form is Markov by the scalar chain rule, or use the maximum principle on smooth heat solutions and preservation of \(1\). The kernel of \(L\) consists of constants by its four vector fields. A polynomial counting bound also follows by comparing the form with the separated sum of \(A\), half the ordinary circle Laplacian in \(\theta\) and \(aL_l\). In the \(n\)-th \(y\)-frequency, (RGn1) restricts \(|n|\) to \(O((1+E)^{5/2})\) at energy \(E\), and the kinetic energy bound gives at most \(O(1+\sqrt E)\) levels in \(x\). The two remaining circle counts are polynomial as well. The differentiated heat series thus converge uniformly at positive times. Finite spectral sums approximate smooth functions in \(C^1\) by the graph-norm bounds. Approximating the usual sine and cosine embedding coordinates and using \(C^1\)-stability of embeddings on compact manifolds supplies a finite complete embedding band. Increase its cutoff once to contain \(b_i,w,b_i w\) for \(i=1,2\), as well as the unit. All are genuine eigenfunctions with the product eigenvalues. These choices precede the time list.

The pair combinations \(F^2 w\) and \(F^2 w^2\) are obtained respectively from \(b_i\cdot (b_i w)\) and \((b_i w)^2\) by summing over \(i\) and dividing by two. Include also their versions with \(F^2\) replaced by one. Positive powers of any one heat extract the indicated nonzero spectral projections, by polynomial approximation with zero constant term on the compact heat spectrum. Thus the reached pair space contains \(u_n\otimes w\) for every \(n\), and \(u_n\otimes\psi_{2j}\) for every nonzero coefficient of \(w^2\), with the \(\theta\)-constant understood. In the second assertion use the noncoincidence choice of \(a\). All the other modes of \(w^2\) belong to that same even Neumann list by symmetry, so multiplication of these input directions by \(w\) stays in the reached pair space.

## 3. Lower bound

By integration of (RGn1) the \(\mu_n\) in \([E,2E]\) number \(\asymp E^{5/2}\), and gaps there are \(\gtrsim E^{-3/2}\). In detail the endpoint indices are comparable with \(E^{5/2}\), and on the intervening real interval the upper and lower derivatives are comparable to \(E^{-3/2}\). Their nonzero input coefficients are at least \(e^{-C\log^2 E}\). This verifies [AK3](../dcet21/audit_rk.md) with \(h=5/2\). At two independent listed times take \(D=q^2\) along convergent denominators of their ratio. By [AK, Sections 4–6](../dcet21/audit_rk.md) there is a smooth subspace \(W_D\) of dimension \(\gtrsim D\log D\) of combinations of actual positive heat translates of \(F^2-1\) on the first factor. Its unit sphere has coefficient one-norm \(\le e^{CD}\). The selected times are \(O(D)\), so undoing \(e^{-as\lambda_w}\) for an actual time sum \(s\) costs at most another \(e^{C'D}\).

Any comparison at the prescribed list therefore has an isometry \(V\) from its smooth pair space with \(\|V(v\otimes w)\|_\infty\le e^{C''D}\|v\|\) on \(W_D\), by propagation of the actual bounded pair products. Compression of the middle letter \(\widehat w\) gives exactly
\[
                 V^*M_{\widehat w} V(v\otimes w)
                                          =v\otimes w^2 .
\]
Truncate the physical multiplication to the ball \(B_N(o)\), \(N=\lceil C_1D\rceil\). The error is \(O(e^{-cN})\) in operator norm for sufficiently large fixed \(C_1\), by the exponential stationary tail from the lazy step gap. In the input the energy tail above \(D^2\) is \(O(e^{-c D^2})\) by coefficient control and the strictly positive least time. Test the outputs on the first-factor spectrum through \(D^2\) and the individual \(\psi_{2j}\) for \(D^{r+3}\le j\le2D^{r+3}\). The enclosing intervals of total energy are ordered and disjoint, since the differences of the successive \(\gamma_{2j}\) are \(\gtrsim D^{r+3}\). Their least singular values and norms are within factors \(1/2\) and 2 of the corresponding coefficient of \(w^2\) in absolute value, by its lower bound. The translated-column argument of [U, Section 5](../dcet2/upper.md) gives
\[
                        |B_{2N}(o)|\ge
                          \binom{N+r}{r}\dim W_D.
\]
Indeed a dependence yields a nonzero vector exponential polynomial with at most the displayed binomial number of rates. The sum of its internal directional variations over the ordered windows is at most \(\pi\) times this number by the Gaussian sign test, and at most this many windows have a zero. A remaining window has variation tending to zero. Telescoping there from the first direction contradicts the lower singular bound. This proves RGn. \(\square\)

This construction still uses a quadratic form of first derivatives, a smooth invariant volume, positive fixed waiting times and fixed microscopic spacing. The rank loss in the smooth symbol is load-bearing. The \(y\)-frequencies contributing one ground mode apiece already exceed the quadratic energy count of an elliptic four-manifold.
