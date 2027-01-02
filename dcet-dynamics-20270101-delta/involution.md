# The two-pole problem without a continuous symmetry

**Main result.** No multiplicity calculation is needed if the first positive index is one or two. In either case the metric is round. A nonround example would have to satisfy \(\lambda_1\ge3(Q+3)\ge3(d+2)\), and even the degree-two part of its gradient algebra would consist only of constants. Sections 5–6 prove this gap by angular variations and the signed imaginary-slice test.

Use [HR-A](review-higher.md). Let \(M\) be a connected analytic Zoll sphere of dimension \(d\ge2\) and prime period \(2\pi\), with an isometric involution \(J\) fixing exactly two points \(p,p'\). The measured complete finite Laplace band is nonconstant, the gradient algebra \(\mathcal A\) has full differential rank somewhere and the analytic finite-spectral and finite-signal inputs of HR-A hold. In particular the reached finite spectral vectors \(\mathcal W\) are the algebraic sum of the finite-group invariant eigenlevels for the group \(\Gamma\) of [AQ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md). Their closure is \(\mathcal H=L^2(M)^\Gamma\). Multiplication by members of \(\mathcal A\) preserves \(\mathcal W\). We complexify freely.

In meridian coordinates \(Y=e^{is}\), \(v\in S_pM\), the functions of \(\mathcal A\) are Laurent polynomials with polynomial direction coefficients. The elements of \(\mathcal W\) are rational in \(Y,v\). We use the order
\[
                          N(f)=-\operatorname{ord}_{Y=0} f
\]
at generic direction. In particular \(N(fg)=N(f)+N(g)\). For real Laurent signals \(N(f)\) is the largest absolute meridian frequency. For complex members of \(\mathcal A\) the same assertion follows from \(f(-s,v)=f(s,-v)\), since the two extreme coefficient functions occur in opposite pairs. By HR-A every nonzero reached eigenfunction has energy
\[
                 \lambda=N(f)(N(f)+Q),\qquad Q\ge d-1.           \tag{IN1}
\]
The positive Laplacian does not increase \(N\), by the same polar formula. In particular every spectral projection of a member of \(\mathcal W\), given there by interpolation in \(L\), has order at most that of the input. Nothing here assumes that arbitrary pairs of vectors in \(\mathcal W\) can be multiplied while staying in \(\mathcal W\).

## 1. The negative branch is finite

**Theorem IN.** The direct sum of the spaces of reached eigenfunctions with \(N<0\), including zero in each summand, is finite dimensional. If \(\Pi_-\) is its orthogonal projection and \(f\in\mathcal A\), then \([\Pi_-,M_f]\) has rank finite already before this conclusion. In the high energy range the order \(N\) of every reached eigenvector is therefore the ordinary nonnegative label of (IN1).

To prove this, at level \(\lambda=l(l+Q)\), \(l\ge0\), split off the subspace of order at most \(-Q-l\), and call its orthogonal complement the positive part, including the constant at zero. These are the two possible nonzero orders \(-Q-l\) and \(l\). The negative subspace is stable under conjugation. Indeed for any rational meridian function coming from the manifold the identity \(f(Y^{-1},v)=f(Y,-v)\) gives equal orders at the two ends, and complex conjugation on the real meridian exchanges the ends. Choose an orthonormal basis adapted to this splitting, writing \(n_i=N(e_i)\). For any nonzero \(u=\sum c_i e_i\in\mathcal W\),
\[
                       N(u)=\max_{c_i\ne0} n_i.
\]
At a fixed energy this follows from the subspace definition. Across different energies the possible orders are distinct. Therefore for \(f\in\mathcal A\),
\[
      \langle e_i,f e_j\rangle\ne0 \quad\Longrightarrow\quad
                               |n_i-n_j|\le N(f).                 \tag{IN2}
\]
Use the value of \(N(fe_j)\) in one direction and the adjoint mark \(\bar f\) in the other. This is the signed bandwidth argument also used in the companion wave work. In particular a transition across the sign boundary can only involve finitely many levels.

Extend \(\Pi_-\) by zero on the orthogonal complement of \(\mathcal H\). Since every \(M_f\) reduces \(\mathcal H\), the commutator on the whole ambient space has finite rank with analytic kernel \(F_f(x,y)\). Analyticity follows from the eigenfunction equation or analytic division as in [SY §4](symbols.md). Let \(K_-\) be the distribution kernel of \(\Pi_-\). Then
\[
                   (f(y)-f(x))K_-(x,y)=F_f(x,y).                \tag{IN3}
\]

Choose two real elements \(f,g\in\mathcal A\) with differentials independent somewhere. The two analytic differences \(f(y)-f(x)\) and \(g(y)-g(x)\) have no common irreducible complex hypersurface germ anywhere on \(M\times M\). Indeed their differentials on a common zero hypersurface would have rank at most one at its smooth points. Taking just the \(x\)-derivatives and then just the \(y\)-derivatives puts this hypersurface in the product of two rank-defect sets. Each has complex codimension at least one on the respective complex coordinate chart, since no germ of the analytic wedge \(df\wedge dg\) is identically zero. The product has codimension at least two, a contradiction.

Cross-multiplication of (IN3) gives an analytic identity. Unique factorization of convergent power series now gives a globally real analytic kernel \(K_0=F_f/(f(y)-f(x))\), including at the zeros of the denominator. On the dense open complement of that zero set the kernel agrees with \(K_-\). Thus for every \(u\in\mathcal A\) the analytic identity \((u(y)-u(x))K_0=F_u\) holds everywhere. The kernel \(K_0\) is separately \(\Gamma\)-invariant in both slots, by the same property of its numerator and denominator. Denote its integral operator by \(T\). It is compact, with analytic image functions.

The bounded operator \(\Pi_--T\) commutes with all \(M_u\) on \(\mathcal H\). Applying to \(1\) gives the analytic function \(b=-T1\). Since the algebra is dense in \(\mathcal H\) by AQ, this proves \(\Pi_--T=M_b\) there. The projection \(\Pi_-\) commutes with \(L\), so \([L,M_b]\) on smooth invariant functions equals the restriction of the smooth integral operator \(-[L,T]\). For \(e^{iku}\), \(u\) a real algebra element, the differential expression has norm
\[
                     \|Lb-2ik\Gamma(b,u)\|_2 .
\]
The integral operator gives a uniform bound as \(k\to\infty\). Thus all \(\Gamma(b,u)\) vanish, and full rank on a dense set makes \(b\) constant. Consequently \(\Pi_-\) on \(\mathcal H\) is a compact perturbation of a scalar operator. Its complementary projection has infinite rank since the powers of any nonconstant algebra element have unbounded positive orders. Hence the scalar is zero and \(\Pi_-\) has finite rank. This proves IN.

The argument is local at the apparent singularities of the quotients in (IN3), including points where the measured system lacks differential rank. Only using division at ordinary points would leave open concentration of high negative modes on the singular set. Nor does IN require that all the rational reached eigenfunctions be trigonometric.

## 2. The order group is primitive or even

Let \(K=\operatorname{Frac}(\mathcal A)\), and let \(e\) be the positive generator of the subgroup \(N(K^\times)\subseteq\mathbb Z\). Here \(e\) is a ramification index, unrelated to the differential rank, which is full throughout this note.

**Theorem IR.** One has \(e=1\) or \(2\). In the second case every meridian expression is invariant under \(s\mapsto s+\pi\) at fixed direction. The meridian half-shift extends to a fixed-point-free isometry in \(\Gamma\).

Write \(\mathcal R=\mathbb C(V)(Y)\) for the polar field as in [the height review](review-higher.md). Let \(k\) be the residue field of \(K\) at \(Y=0\). It has finite index in \(\mathbb C(V)\) by the lift of linearly independent residue classes. Take \(r\in K\) of order \(v_Y(r)=e\), and \(u_1,\ldots,u_{d-1}\) of order zero with residues a transcendence basis of \(k\). For any \(\zeta^e=1\) there is a formal substitution
\[
         Y'=Y Z,\qquad Z=\zeta+O(Y),\qquad v'=v+O(Y)
\]
fixing the \(u_i\) and \(r\). Indeed use rational direction coordinates and solve \(u_i(YZ,v')=u_i(Y,v)\) and \(Y^{-e}r(YZ,v')=Y^{-e}r(Y,v)\) by formal implicit functions. The first rows have invertible angular Jacobian by independence and separability, with zero \(Z\)-derivative in the reduction. The last row has nonzero \(Z\)-derivative by the leading term of \(r\). This substitution preserves orders and induces the identity on the ambient residue field.

In fact the substitution fixes every element of \(K\). The field \(k\) is finite separable over the rational field in the residues of the \(u_i\). Choose a primitive element, lift its minimal polynomial by using the \(u_i\) themselves, and lift its simple residue root in the completion \(\widehat K\) by successive Hensel correction. This root is unique also in the ambient complete field with the prescribed residue. Thus the substitution fixes it. The lifted root and \(u_i\) generate a coefficient field mapping isomorphically onto \(k\). Every member of \(\widehat K\) is a convergent formal Laurent series in \(r\) over that coefficient field by subtracting successive leading terms, since its value group for \(v_Y\) is \(e\mathbb Z\). Hence the continuous substitution fixes \(\widehat K\).

Now put \(\psi=\log(Z/\zeta)\). The two equations of HS4 hold verbatim because the logarithmic derivative of \(\zeta\) is zero. The comparison of leading orders in [the height review §1](review-higher.md) forces \(\psi=0\), then \(D v'=0\) and hence \(v'=v\). Thus the substitution is the literal change \(Y\mapsto\zeta Y\), preserving all expressions and the polar cometric as rational identities. The cometric has a double pole at \(s=0\) and is regular at every ordinary real \(s\notin\pi\mathbb Z\). Invariance under this time shift forces \(\zeta=\pm1\). This proves the order bound.

For \(\zeta=-1\) the real map is \((s,v)\mapsto(\pi-s,-v)\) on the open meridian cylinder. It is a local isometry preserving all the measured letters. It extends across the poles by isometric continuation on the complete simply connected analytic sphere, as in AQ, and exchanges the poles. The displayed formula has no interior fixed point. The resulting isometry belongs to \(\Gamma\) since it preserves all expressions. \(\square\)

In our setting only \(e=1\) is possible. Indeed a fixed-point-free isometric involution on a homotopy sphere with all prime geodesics of the same length forces a Blaschke metric, hence the round metric, by [Lin and Schmidt, Theorem 1 and its stated Blaschke consequence](https://users.math.msu.edu/users/schmi444/RPn.pdf#page=1). Completeness of the measured nonconstant band on the round sphere then includes the degree-one coordinate eigenfunctions. This contradicts \(e=2\). In particular the orders of the nonconstant expressions generate the full integer group. Their additive semigroup contains all sufficiently large integers, since a finite subset already has gcd one.

There is also a direct useful constraint on the exceptional finite negative branch. If a negative eigenvector has \(N=-Q-l\), then no expression can have degree in the interval \(l+1,\ldots,l+Q-1\). Indeed multiplication would give a nonzero reached finite spectral vector whose order lies strictly between \(-Q\) and zero, excluded by (IN1). This observation combined with cofiniteness of the semigroup is a second proof of finiteness of the negative branch when \(Q\ge2\). If any expression has degree between one and \(Q-1\), its powers meet every such interval, so there are no negative modes at all.

## 3. Integral closure preserves sharp geodesic degree

Let \(\mathcal N\) be the integral closure of \(\mathcal A\) in \(K\). This is an intrinsic condition on configuration functions. It does not presume that they are themselves finite spectral sums or multipliers of the reached finite spectral span.

**Theorem IC.** Every \(h\in\mathcal N\) is a globally analytic invariant function, a Laurent polynomial with polynomial direction coefficients in the meridian parametrization, and a trigonometric polynomial on **every** unit-speed geodesic. Its largest geodesic degree is exactly \(N(h)\). In particular \(N(h)\ge0\) for \(h\ne0\), and its degree is zero only for constants.

First, each \(h=a/b\) with \(a,b\in\mathcal A\) defines a meromorphic germ at every real point, because the nonzero global denominator has no identically zero germ. A monic equation over \(\mathcal A\) makes the germ integral over the local ring of holomorphic germs in complexified analytic coordinates. This regular local ring is integrally closed. Thus \(h\) is analytic throughout, and invariance extends by density. The same argument in \(\mathbb C[V][Y^{\pm1}]\), a normal ring by smoothness of the affine quadric \(V\) and of \(\mathbb C^\times\), gives the claimed Laurent form. The two extreme orders agree by the meridian reversal identity.

For \(f\in\mathcal A\) the sharp global geodesic degree bound follows from (IN2) and [WB §§7.1, 7.5](review-wave-extension.md). Indeed the positive shifted labels \(\sqrt{\lambda+Q^2/4}=|n_i+Q/2|\) differ along a nonzero entry by an integer of magnitude at most \(N(f)\). To recall the symbol argument, let \(L_1,L_2\) denote left and right multiplication by \(L\) on operators. With \(\Delta=L_1-L_2\), \(R=L_1+L_2\), the differential operator
\[
        \Delta\prod_{j=1}^{N(f)}
               \left(\Delta^2-2j^2R+j^4-j^2Q^2\right)M_f
\]
annihilates every invariant eigenfunction by testing the spectral entries.
Here the displayed polynomial acts on \(M_f\) as a vector in the operator space. Smooth invariant tests follow by spectral convergence. They have arbitrary local jets at every point with trivial stabilizer, by disjoint translates, so the differential operator vanishes globally. Its top symbol on unit covectors gives
\(\partial_t\prod_{j=1}^{N(f)}(\partial_t^2+j^2) f(\gamma(t))=0\):
\(\Delta\) acts at top order by \(-2i\) times the kinetic Hamiltonian derivative, and \(R\) by multiplication by \(2|\xi|^2\). This gives the desired bound.

For \(h=a/b\), take a generic unit initial state at which the top frequency coefficients of both \(a\) and \(b\), at both extremes, are nonzero. These conditions hold on a dense open set by analyticity of the Fourier coefficients and the generic meridian signal. The quotient is a rational function of \(e^{it}\) there and its monic equation makes it integral over \(\mathbb C[e^{it},e^{-it}]\). Thus it is a Laurent polynomial. Its two extreme orders are exactly \(N(a)-N(b)=N(h)\) by multiplication. The geodesic differential identity with this degree bound extends to every unit initial state by continuity. This proves IC. An arbitrary function algebraic over \(K\) would not suffice for this proof, since rationality of the time signal was used before the monic equation.

For later use write \(\mathcal N_{\le j}\) for its degree filtration. There is an elementary finite bound
\[
             \dim\mathcal N_{\le j}\le
                 \binom{j+d}{d}+\binom{j-1+d}{d},               \tag{IN4}
\]
taking the second term as zero for \(j=0\). Jets through order \(j\) at \(p\) and order \(j-1\) at \(p'\) are injective. A member in their common kernel vanishes on every meridian with multiplicities at least \(j+1\) at time zero and \(j\) at \(\pi\). Multiplication by \(Y^j\) gives a polynomial of degree at most \(2j\) with at least \(2j+1\) zeros counted with multiplicity. All meridians vanish, proving (IN4).

## 4. A substitute for the first multiplicity

**Theorem IO.** The metric in this note is the unit round metric if and only if \(\mathcal N_{\le1}\) contains a nonconstant function. In that case \(Q=d-1\), \(\Gamma\) is trivial, and equality holds in (IN4) at every degree. In the nonround case, for the least positive normalized degree \(j\) and least positive Laplace eigenvalue \(\lambda_1=l(l+Q)\) one necessarily has
\[
                   2\le j\le l,\qquad l(l+Q)\le d j^2 .          \tag{IN5}
\]

Indeed the complete nonconstant band contains the first eigenspace. Thus (IN1) and \(Q\ge d-1\) give \(\lambda_1\ge d\), with \(l\) the degree of a first eigenfunction. If \(u\in\mathcal N_{\le j}\) is nonconstant, take a real component, subtract its mean, and denote the resulting nonzero function by \(f\). The class \(\mathcal N\) is closed under conjugation. On each unit geodesic Parseval gives the derivative square integral at most \(j^2\) times the function square integral over a period. Averaging over probability Liouville measure, using invariance and the second moment of the unit sphere in each tangent space, gives
\[
        d\int_M f^2\le\lambda_1\int_M f^2
              \le\int_M|df|^2\le d j^2\int_M f^2.
\]
When \(j=1\) all inequalities are equalities. Thus \(l=1\), \(Q=d-1\), and every geodesic signal of \(f\) has zero mean, first almost everywhere and then everywhere by continuity. It follows that the Hessian satisfies \(\nabla^2 f=-fg\). For completeness choose a maximum point \(o\), normalize \(f(o)=1\), and use any unit geodesic from \(o\) to obtain \(f=\cos t\). Differentiating \(\nabla f\) in an initial direction variation gives, on each Jacobi field \(Y\) from the point, \(\sin t\,Y'=\cos t\,Y\). Hence \(Y=\sin t\) times the parallel initial derivative.
Thus the exponential coordinates pull back the round metric for \(0<t<\pi\). Every point is reached by time \(\pi\) by periodicity, so sectional curvature is one on a dense set and hence everywhere. Completeness and simple connectedness give roundness. Conversely the round first band contains the coordinate functions, giving all polynomials of ordinary degree at most \(j\) restricted to the sphere and attaining (IN4). These functions separate points, making the group trivial. This proves IO.

In particular it suffices to recover \(z=\cos s\) in the fraction field as **integral** over the measured algebra, even without proving that its multiplication is spectrally finite or that the whole first eigenspace has a prescribed dimension. The following sufficient algebraic test makes both conditions explicit.

* Let \(\Gamma_p\) be the stabilizer in the finite isometry group at \(p\). Suppose \([\mathcal R:K]=2|\Gamma_p|\).
* Suppose there is a finite list \(f_i\) of expressions and a finite module algebra over \(\mathbb C[f_i]\) inside \(\mathcal R\) containing \(z\).

The first hypothesis puts \(z\) in \(K\) since the finite group of order \(2|\Gamma_p|\) generated by the orthogonal maps from \(\Gamma_p\) and the involution \((Y,v)\mapsto(Y^{-1},-v)\) fixes all expressions and \(z\). The second gives integrality. It asks for no finiteness of the direction variables over the measured algebra at a collapsed pole. Equivalently, one may show a bound of the following kind for all complex points of the polar domain:
\[
              |z|\le C\left(1+\sum_i |f_i|\right)^B.              \tag{IN6}
\]
Here \(B,C\) are arbitrary fixed positive constants.

In fact the existence of a monic equation implies (IN6) by the elementary bound for roots. Conversely take the Zariski closure of the joint image \((f_i,z)\) in \(\mathbb C^b\times\mathbb P^1\) where \(b\) is the number of expressions. The ordinary complex image is constructible and contains a dense open subset of its closure, hence is dense there also in the ordinary topology. Bound (IN6) excludes every point at height infinity over a finite base point. For a direct algebraic conclusion, write finitely many defining equations homogeneous in the two projective variables, with polynomial coefficients in the \(f_i\) variables. Their values at the point at infinity have no common zero in \(\mathbb C^b\). By the Nullstellensatz a polynomial combination of these leading coefficients is one. Multiply the individual equations by suitable powers of the projective numerator to equalize degrees and take the same combination. In affine height this gives the required monic equation. The argument only needs local boundedness of \(z\) above bounded observations, without a prior polynomial growth exponent.


## 5. A degree-two rigidity theorem

The next result needs no multiplicity hypothesis. It uses the angular primitive of meridian Jacobi fields twice, first on a single quadratic form and then on a family of geodesics with small angular momentum.

**Theorem IQ.** The metric is round if the measured band contains a nonconstant eigenfunction even under the two-pole involution \(J\) and of generic meridian degree two. More generally, roundness follows if \(\mathcal A\) contains a function
\[
                         h=\sin^2 s\,P(v),\qquad
                       P(v)=v^\top Bv,\quad B=B^\top\ne0        \tag{IN7}
\]
with real \(B\) in the Euclidean tangent space at \(p\).

Write \(G(s,v)\) for the angular cometric in the unit direction coordinates and \(G_0=\csc^2s\,g_S^{-1}\) for the round angular cometric, with \(g_S\) the ordinary metric of the direction sphere. The facts used from HR-A are
\[
     G=G_0+O(1)\ (s\to0),\qquad G=O(Y^2)\ (Y\to0),\qquad
           G\ \text{rational in }Y,v,\quad Y=e^{is}.             \tag{IN8}
\]
At infinity this means at generic direction, including derivatives in a rational direction chart. The real pole expansion follows from ordinary normal coordinates. Throughout this proof the rank estimate (IN2) and its differential consequence in §3 apply to every algebra expression. In particular the frequency **degree** of (IN7) is at most two on every unit geodesic, not only on the distinguished meridians.

### 5.1. Reducing even eigenfunctions to quadratic forms

A real even eigenfunction of meridian degree two has the expansion
\[
                          f=a+c\cos s+\sin^2s\,P(v).
\]
Indeed the endpoint values determine the constant and the cosine coefficients in this representation. The remaining coefficient is quadratic in \(v\) by taking the second derivative at \(p\). Viewed from the other pole, it is another quadratic \(P'(v')\), related to \(P\) by the smooth direction transfer. Their critical values and the dimensions of the corresponding critical loci agree. For a quadratic form on a unit sphere the critical values are its distinct eigenvalues and the corresponding critical loci are the unit spheres in those eigenspaces. Thus the two matrices have the same trace.

Taking the Laplace eigen-equation at the two poles now gives
\[
        \lambda(a+c)=dc-2\operatorname{tr}B,\qquad
        \lambda(a-c)=-dc-2\operatorname{tr}B .
\]
Since \(\lambda=2(2+Q)>d\), one has \(c=0\). Removing \(a\) yields (IN7).

### 5.2. The first variation

Take a unit radial trajectory, starting at some ordinary \(s=s_0\). Vary its angular momentum from zero by a covector \(\eta\), keeping the unit energy and initial position fixed. The first radial variation is zero, the first angular momentum variation is constant, and the resulting angular position variation is \(C(s)\eta\) with \(C'=G\). The additive constant can be chosen freely by varying the initial angular position too. Since \(G\) is even in \(s\), use an odd primitive with leading term \(-g_S^{-1}/s\) at zero. Such a primitive on \(0<s<\pi\) follows by integration from the convergent Taylor expansion at zero. It is rational in \(Y\) at generic direction by the primitive argument in [HS §2](higher-sphere.md). Alternatively only its action on \(dP\) is needed below.

Differentiating the degree-two signal identity produces a trigonometric polynomial of degree at most two, since the variations are through unit geodesics. In the present case the relevant vector of such variations is
\[
                          \sin^2s\,C(s)dP .
\]
It is odd by continuation at zero. Thus \(C(s)dP\) is a linear combination of \(\cot s\) and \(\csc s\) with vector coefficients independent of \(s\). The derivative of \(\csc s\) has order one in \(Y\) near zero, whereas that of \(\cot s\) has order two. The second estimate of (IN8) removes the \(\csc s\) term, and the real pole determines the other. We obtain
\[
                    G(s,v)dP=\csc^2s\,g_S^{-1} dP .              \tag{IN9}
\]

For \(h_B=\sin^2s\,v^\top Bv\) this gives
\[
                      \Gamma(h_B,h_B)+4 h_B^2=4h_{B^2}.
\]
More generally \(\Gamma(h_B,h_{B^j})+4 h_B h_{B^j}=4h_{B^{j+1}}\). To verify this, the radial product contributes \(4\sin^2s\cos^2s\,P_B P_{B^j}\) and the angular contribution, by (IN9), is \(4\sin^2s(P_{B^{j+1}}-P_B P_{B^j})\). All these functions belong to \(\mathcal A\) by induction. A polynomial in \(B\) with zero constant coefficient can be chosen to project onto any one nonzero eigenspace of \(B\). Thus we have (IN7) for an orthogonal projection onto a nonzero subspace \(U\). Denote this new function by \(F\).

If \(U\) is the full space, \(F=\sin^2s\). The function \(z=\cos s\) is smooth globally, including at the opposite pole by using the radial distance there. On an open set of geodesics near the meridians its signal crosses zero twice transversely in a period. On each of these \(z^2=1-F\) is a Laurent polynomial of degree at most two with those two double zeros. Hence \(Y^2 z^2\) is a polynomial of degree at most four with those two distinct double roots, and is a constant times the square of a quadratic. Analyticity on the real line gives \(z\) itself trigonometric of degree at most one. The corresponding differential equation continues to every initial state by analyticity. The Rayleigh argument of §4 applies to this nonconstant function, proving roundness. This argument needs no a priori membership of \(z\) in the configuration field.

### 5.3. The second variation

For the remaining case write \(T_pM=U\oplus W\), with both summands nonzero, and use
\[
    v=(\sin\theta\,u,\cos\theta\,w),\qquad
       u\in S(U),\quad w\in S(W),\quad 0<\theta<\pi/2 .
\]
Zero-dimensional spheres here simply index discrete choices. Since \(P_U=\sin^2\theta\), (IN9) shows that the metric is block diagonal between the variables \((s,\theta)\) and the variables \((u,w)\), with the first block \(ds^2+\sin^2 s\,d\theta^2\). In particular
\[
           x=(z,r,b)=(\cos s,\sin s\sin\theta,\sin s\cos\theta)
\]
is a coordinate on a patch of the ordinary unit two-sphere, and \(F=r^2\). Denote by \(K(x,u,w;\eta)\) the quadratic form of the remaining cometric block on the momenta dual to \(u,w\), with \(K_0\) its round counterpart. Put \(D=K-K_0\). For fixed \(u,w,\eta\) define
\[
               H_D=rD-\tfrac12\langle\nabla r,\nabla D\rangle_{S^2}.
\]
All the gradients in this formula are in the two-dimensional base.

To see what it measures, let \(x(t)\) be the two-dimensional component of any unit geodesic, with the other variables and momenta now allowed to vary. Hamilton's equations give the base covariant acceleration \(-\nabla K/2\), taking the partial derivative at fixed remaining variables and momenta. As \(|\dot x|^2=1-K\), extrinsic acceleration in \(\mathbb R^3\) gives
\[
                   r''+r=rK-\tfrac12\langle\nabla r,\nabla K\rangle .
\]
Compare the metric and the round model along a common meridian, starting at \(s=s_0\) with \(\theta,u,w\) fixed, base \(\theta\)-momentum zero, and remaining momenta \(\epsilon\eta\). Adjust the positive initial radial momentum separately to give unit speed.

The first variations of the base vanish since its forcing is quadratic in the remaining momenta, whose first variation stays equal to \(\eta\). Write \(R(s)\) for the difference of the coefficients of \(\epsilon^2\) in the two \(r\)-coordinates, with \(s=s_0+t\) denoting the unperturbed meridian parameter. On this open meridian interval one has
\[
                    R''+R=H_D,\qquad
            2\sin\theta\,\sin s\,R(s)\in\operatorname{Trig}_{\le2}.
\]
The second statement follows by taking the same variation of \(r^2\) on both metrics. It is crucial that the whole variation is through unit-speed geodesics, so there are no derivatives of a varying frequency.

Dividing the general degree-two trigonometric polynomial by \(\sin s\) gives a combination of \(\csc s,\cot s,1,\cos s,\sin s\). Hence, with real coefficients independent of \(s\),
\[
      H_D=2\alpha\csc^3s+\beta\cot s\,(1+2\csc^2s)+\gamma.       \tag{IN10}
\]
On the other hand (IN8) gives \(D=O(Y^2)\), including \(\partial_sD,\partial_\theta D\), at generic complex meridian infinity. The formula for \(H_D\) gives \(H_D=O(Y)\), since \(r,\partial_s r,\partial_\theta r=O(Y^{-1})\) and the base inverse angular coefficient is \(\csc^2s\). Equality (IN10) is a rational identity along the generic meridian, known on a real interval, and its limit gives \(\gamma-i\beta=0\). By reality both vanish. Near the ordinary pole the difference \(D\) is \(O(1)\) with bounded first derivatives by the smooth normal expansion, so \(H_D=O(1/s)\). This forces \(\alpha=0\) as well. Thus \(H_D=0\) throughout the real polar patch, by continuity from generic directions and polarization in \(\eta\).

### 5.4. The apparent residual angular freedom is zero

Use polar variables centered on the \(r\)-axis of the base sphere. With \(r\) varying radially, keep \((z,b)/\sqrt{1-r^2}\), \(u,w,\eta\) fixed. Then
\[
            (1-r^2)\partial_rD=2rD,\qquad
                         (1-r^2)D\ \text{is constant}.
\]
Take \(r\uparrow1\). This is an ordinary point of the original polar cylinder \(s=\pi/2,\ v=(u,0)\). Use smooth coordinates \((u,z,\mathbf b)\) there, where \(\mathbf b=bw\in W\) and \(r=\sqrt{1-z^2-|\mathbf b|^2}\). The covariant metric at \((z,\mathbf b)=0\) agrees with the round one on the full normal space of the \(u\)-sphere, and this space is orthogonal to its tangent space. Indeed at each small nonzero displacement the radial base vector in the \((z,\mathbf b)\)-direction has the round length and is orthogonal to \(u\)-variations by the base block in §5.3. Letting the displacement tend to zero in each direction gives all normal lengths and the orthogonality at the center. Polarization gives the metric assertion. Thus the inverse normal block at the center also agrees with the round one.

The covector components from \(u\) remain bounded in this smooth chart. Those from \(w\) have size \(O(1/b)\), entirely in the \(\mathbf b\)-coordinates. At fixed interior base angle, \(b\) is a positive constant times \(\sqrt{1-r^2}\). It follows from smoothness and the matched inverse normal block that \((1-r^2)D\to0\). This kills its constant value everywhere, so \(K=K_0\). The metric is round on the dense cylinder, hence has constant curvature one globally. This proves IQ.

## 6. The odd case and a spectral gap alternative

**Theorem IG.** If the metric is not round, the first nonconstant index in (IN1) is at least three. In particular
\[
                            \lambda_1\ge3(Q+3)\ge3(d+2).          \tag{IN11}
\]
Thus a single first eigenvalue below this threshold determines all the multiplicities and forces roundness. No dimension bound on the first eigenspace is used.

The first index cannot equal one by IO. Suppose that it equals two. Completeness puts the whole first eigenspace in the measured band, and \(J\) acts on it by an orthogonal involution. If any nonzero even vector occurs, IQ applies. It remains to rule out an entirely odd first eigenspace.

Use \(z=\cos s\). At generic direction write
\[
    G=z^{-2}G_2+O(z^{-3}),\qquad
    \det G=d_0(v) z^{-2Q}\big(1+d_1(v)/z+O(z^{-2})\big).
\]
The imaginary real-slice sign in HR-A gives \(G_2\preceq0\). For a reached eigenfunction with positive leading degree \(k\), write \(C_k z^k+C_{k-1}z^{k-1}+\cdots\) near infinity, choosing the branch with \(Y\to0\). The first correction is
\[
                  (2k+Q-1)C_{k-1}=\frac{k}{2}d_1 C_k.            \tag{IN12}
\]
Indeed all angular operator terms have degree at most \(k-2\). The radial part of \(L\) is
\[
 -(1-z^2)\partial_z^2+
       \left(z+\tfrac12(1-z^2)\partial_z\log\det G\right)\partial_z,
\]
and the parenthesis equals \((Q+1)z+d_1/2+O(z^{-1})\). This gives (IN12).

Take a nonzero real first eigenfunction
\[
                  f=\sin s\,\big(A(v)+z B(v)\big).
\]
Its odd parity gives this form exactly, with \(B\not\equiv0\). Since \(\sin s=i z+O(z^{-1})\) on this branch, (IN12) gives \((Q+3)A=d_1 B\). The even expression \(u=\Gamma(f,f)+4 f^2\) has degree at most three. Its two leading coefficients \(u_3,u_2\) are
\[
     u_3=-4AB,\qquad
     u_2=-3 A^2-G_2(d B,d B)\ge -3A^2 .                          \tag{IN13}
\]
Indeed the radial square plus \(4f^2\) equals
\[
        (4-3z^2)A^2+(6z-4z^3)AB+B^2,
\]
and the angular square is \((1-z^2)G(dA+z\,dB,dA+z\,dB)\).

The component of \(u\) of energy \(2(Q+2)\) vanishes, since the entire eigenspace is odd. All energies with positive leading index greater than three are excluded by the valuation bound. Lower positive indices, the constant and **any** negative-index components cannot contribute to \(u_3,u_2\). Thus both coefficients come from the degree-three component alone, or are both zero. By (IN12),
\[
     u_2=\frac{3d_1}{2(Q+5)}u_3
            =-\frac{6(Q+3)}{Q+5}A^2 .
\]
The positive factor is strictly larger than three. Comparison with (IN13) forces \(A=0\). Then \(B(v)=df_p(v)\) is a nonzero real linear form on the unit directions, giving
\[
                       f=\sin s\,\cos s\,df_p(v) .
\]
This function has four nodal domains. Indeed the two sign hemispheres in direction space and the two radial intervals cut by \(s=\pi/2\) give four connected regions. Neither pole can join any two since both are zeros.

A first nonconstant eigenfunction on a connected compact manifold has at most two nodal domains even at multiple eigenvalue. In this explicit case restrict the function to two domains, extend each by zero, and take a nonzero mean-zero combination. The pieces are in \(H^1\) by their zero boundary values and have Rayleigh quotient \(\lambda_1\) by the weak eigen-equation. Their disjoint combination also attains the minimum on the mean-zero subspace and is an eigenfunction. It vanishes on another open domain, contradicting unique continuation. This proves IG.

## 7. Consequences for candidate low spectra

The conclusion can be tested before locating the first spherical harmonic space.

* **Any** nonconstant expression of meridian degree at most two forces roundness. Only degree two needs explanation beyond IO. For \(d\ge4\) it is less than \(Q\), so §2 excludes every negative mode. The expression has only levels of index at most two by (IN1). Thus (IN11) is impossible. For \(2\le d\le6\) the next argument gives the conclusion even for the normalization.
* If \(2\le d\le6\), it suffices that \(\mathcal N_{\le2}\) contain a nonconstant function. Indeed its Rayleigh quotient after centering is at most \(4d\), whereas (IN11) gives at least \(3(d+2)\). At the only possible equality \(d=6\) Parseval forces a pure frequency-two signal on every geodesic and \(\nabla^2 f=-4fg\). This contradicts the geometry at a maximum. The radial Jacobi calculation of §4 now gives zero at \(\pi/2\) in all directions and local curvature four on the corresponding normal balls. Analyticity extends constant curvature four globally, contradicting prime length \(2\pi\) on a simply connected sphere.
* If the first index of the complete measured band is two and the band contains an even first mode, the second-variation proof works directly. If it contains only odd first modes, the spectral projection of their gradient squares matching the first index is zero, yielding the sign contradiction in §6. Thus a measured-mode test and an unmeasured normalization test have different hypotheses.

These arguments concern the exact two-pole hypotheses. They do not prove that a degree-one or degree-two element must be present, nor assign all possible multiplicities when the first index is at least three. The finite negative branch and the normalized algebra are necessary constraints in that remaining problem.

### 7.1. A forced additional level when the leading angular tensor is nondegenerate

Let \(E\) be a subspace of real measured eigenfunctions of one index \(n\ge3\) and one \(J\)-parity. In the branch \(Y\to0\), write each member as
\[
                    f=z^n(c+a/z+b/z^2+\cdots).
\]
All coefficients in this notation are real for the even parity and purely imaginary for the odd parity. One may multiply the odd subspace throughout by \(-i\) to make these coefficients real. In that case use **bilinear** gradient products on this complex phase adjustment. The functions \(c\) of independent members are independent over the real constants. A cancellation would give a nonzero Laurent eigenfunction of smaller nonnegative order at the same energy, which (IN1) excludes.

For each \(f\) the expression \(U=\Gamma(f,f)+n^2 f^2\) has order at most \(2n-1\). The leading coefficient of its projection at positive index \(2n-2\), taken to be zero if absent, is
\[
 n^2c^2+4n cb-\frac{(2n-1)(Q+1)}{4n+Q-3}a^2+G_2(dc,dc).        \tag{IN14}
\]
Indeed the two top coefficients of \(U\) are \(2nca\) and
\(n^2c^2+4ncb+(2n-1)a^2+G_2(dc,dc)\), by expanding the radial square \((1-z^2)f_z^2\). Subtract the contribution from index \(2n-1\) given by (IN12), and use \(2(2n+Q-1)a=nd_1c\). This gives (IN14).

At a generic ordinary real direction, if a constant linear combination has \(c=0\) there, then \(a=0\) there and (IN14) is just \(G_2(dc,dc)\). In particular when \(Q=d-1\), the leading determinant makes \(G_2\) generically negative definite. If \(\dim E\ge2\), take two independent coefficient functions, choose a generic direction where their ratio has nonzero differential and the denominator is nonzero, and subtract that ratio at the chosen point. Then (IN14) is strictly negative at that point. Consequently the even positive level \(2n-2\) must occur in the reached spectrum, and the product of two same-parity letters couples to it. For this last statement use \(U=(\lambda_n+n^2-L/2)f^2\), with nonzero factor at \(2n-2\). If \(Q>d-1\), the same conclusion holds provided the chosen ratio differential does not belong to the radical of \(G_2\) at some ordinary direction.

### 7.2. Quantitative separation from the round metric

If a unit-period-normalized candidate is \(C\)-bilipschitz to the unit round sphere via a diffeomorphism, then \(\lambda_1(g)\le C^{2d+2}d\). Indeed pull back a first round eigenfunction, bound its Dirichlet integral by the round one times \(C^{d+2}\), and bound the variance integral from below by \(C^{-d}\) times the minimum over constants in the round metric. Consequently a nonround candidate must satisfy
\[
                  C\ge \left(\frac{3(d+2)}{d}\right)^{1/(2d+2)}.
\]
In any continuous family satisfying the original hypotheses at every parameter and normalized to prime period \(2\pi\), roundness of one member thus propagates to its entire connected component by continuity of the first Rayleigh minimum. This does not assume an isospectral deformation.
