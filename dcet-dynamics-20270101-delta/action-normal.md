# Quadratic rigidity in regular action coordinates

A finite-dimensional space of degree-two functions closed under the Euclidean gradient product can contain nonquadratic functions on a cone. The higher homogeneous observables remove this ambiguity. Only their behavior under the gradients of **idempotents** is needed. Neither a nonsingular frequency map nor a globally defined action chart is necessary.

## 1. Statement in Euclidean coordinates

Let \(C\) be a connected open cone in a Euclidean space \(E\) of dimension \(s\). All statements also hold on a connected open patch where homogeneity means Euler's equation. A fixed positive definite gradient pairing can be reduced to this one by a constant linear coordinate change. Write
\[
                 f*g=\tfrac14\langle\nabla f,\nabla g\rangle,\qquad
                 D_f g=\tfrac12\langle\nabla f,\nabla g\rangle .
\]
Let \(V\) be a finite-dimensional real space of smooth functions homogeneous of degree two on \(C\) with \(V*V\subset V\). For a nonzero idempotent \(e*e=e\) put \(X_e=\nabla e/2\).

Here is one precise higher-degree hypothesis. For each such \(e\) there are finitely many real functions \(F\) satisfying the following requirements.

1. Each \(F\) belongs to a finite-dimensional space \(W\) of smooth functions stable under \(D_e\). The gradient pairings \(\langle\nabla F_i,\nabla F_j\rangle\) of a basis of \(W\) belong to finite-dimensional spaces stable under \(D_e\). Different \(F\)'s may use different spaces.
2. On a dense set of \(x\), if \(dF_x v=0\) for every selected \(F\), then \(d(X_e)_x v=0\).

Condition 2 holds in particular if the selected functions include the elementary symmetric polynomials of
\[
                         \ell_1(X_e),\ldots,\ell_b(X_e),            \tag{AN1}
\]
where the fixed linear forms \(\ell_i\) span \(E^*\). Indeed, work on the open dense set where the equality pattern amongst the entries is locally constant, obtained by avoiding the boundaries of finitely many closed coincidence sets. A derivative preserving the coefficients to first order kills each distinct entry. In the logarithmic derivative of the root polynomial its simple-pole residues are the entry derivatives multiplied by their fixed multiplicities. The same reasoning allows any joint list of spanning arrays, each separately symmetrized. On fibers where all entries coincide there is no need for a discriminant denominator.

**Theorem AN.** Under these assumptions every member of \(V\) is the restriction of a constant quadratic form on \(E\). More precisely, under \(x^\mathsf T A x\leftrightarrow A\) the space identifies with a linear subspace of real symmetric matrices closed under
\[
                           A*B=(AB+BA)/2 .                         \tag{AN2}
\]
Its unit on its effective subspace is an orthogonal projection. If one member has gradient image spanning \(E\), this is the identity. Smoothness and the finite-dimensional differential hypotheses suffice. There is no algebraicity assumption on the action variables in this theorem.

## 2. Straight idempotent trajectories rule out focal eigenvalues

Put \(X=X_e\), \(P=dX=\tfrac12\nabla^2 e\). Differentiating \(|X|^2=e\) gives \(PX=X\). Consequently the local flow of \(X\) through \(x\) and its initial derivative are exactly
\[
       y_t=x+(e^t-1)X(x),\qquad J_t=I+(e^t-1)P(x),                 \tag{AN3}
\]
because \(X(y_t)'=X(y_t)\). This is only a local real calculation. No completeness of the cone is needed.

For each of the functions \(F\) in condition 1, \(F_t=\exp(-tD_e)F\) belongs to \(W\). Its evaluations satisfy \(F_t(y_t)=F(x)\) locally in \(t,x\). Differentiation in \(x\), with \(t\) fixed, gives
\[
 \begin{aligned}
 \nabla F_t(y_t)&=J_t^{-\mathsf T}\nabla F(x),\\
 \langle\nabla F_t(y_t),\nabla F_t(y_t)\rangle
       &= \sum_{\mu\in\operatorname{Spec}P(x)}
                 \frac{|\Pi_\mu\nabla F(x)|^2}
                      {(1+(e^t-1)\mu)^2}.                        \tag{AN4}
 \end{aligned}
\]
The left side in the second identity has an **entire continuation** in complex \(t\). Indeed the coefficients of \(F_t\) are matrix exponentials. Each scalar basis pairing evaluated at \(y_t\) is locally \(\big(\exp(tD_e)\langle\nabla F_i,\nabla F_j\rangle\big)(x)\), another matrix exponential in its own finite-dimensional space. These are bilinear pairings continued from real time. One does not continue a Hermitian squared norm.

The right side is meromorphic. If a real eigenvalue \(\mu\) were outside \(\{0,1\}\), choose any complex solution of \(e^t=1-1/\mu\). The corresponding denominator has a simple zero before squaring, and none of the other distinct eigenvalues gives that pole. By the identity theorem \(\Pi_\mu\nabla F(x)=0\) for every selected \(F\). The numerator is a nonnegative real number calculated at the original real point, so there is no isotropic cancellation. Condition 2 then says the \(\mu\)-eigenspace lies in \(\ker P(x)\), impossible. Thus \(P^2=P\) on a dense set and hence everywhere.

A symmetric projection-valued Hessian is constant. In fact \(\mathrm{tr}\,P\) and \(|P|^2\) equal its locally constant rank and \(\Delta e=2\mathrm{tr}\,P\). Therefore \(\Delta P=0\) entrywise and
\[
                         0=\Delta |P|^2=2|\nabla P|^2.
\]
Euler's equation now gives
\[
                              e(x)=x^\mathsf T P x                \tag{AN5}
\]
on the connected chart, with a fixed orthogonal projection \(P\).

For a hierarchy \(S_m\) of homogeneous observables of degree \(m\), it suffices that \(D_e S_m\subset S_m\) and \(\langle\nabla S_m,\nabla S_m\rangle\subset S_{2m-2}\), with these spaces finite-dimensional. A constant is allowed at degree zero. Only the degrees needed for the finitely many detecting polynomials and their pairings enter the argument.


## 3. Every quadratic-degree function is spanned by idempotents

The remaining argument is purely real. It works whenever **all** idempotents have been proved quadratic by any method. We include it to cover singular angular velocities and the case where the original gradient span has no assumed radial unit.

### 3.1. Existence and elementary spectral restrictions

Choose finitely many points where joint evaluation on \(V\) is injective, possible by selecting one functional at a time until the common kernel is zero. Let \(\ell\) be the sum of their evaluations. Euler's equation gives
\[
               \ell(f*f)>0\quad\text{whenever }f\ne0.             \tag{AN6}
\]
For a nonzero subalgebra the map \(f\mapsto(f*f)/\ell(f*f)\) on \(\ell(f)=1\) has bounded image by compactness of the unit sphere and (AN6). A sufficiently large closed ball in the affine hyperplane maps into itself. Brouwer's theorem yields a fixed point, which after rescaling gives a nonzero idempotent.

Let \(e\) be an idempotent and \(P\) its projection. Write \(x=(u,v)\) according to \(P E\oplus (1-P)E\). On \(V\), \(D_e=u\cdot\partial_u\). After complexification, if \(D_e f=\lambda f\), the flow formula gives locally
\[
 \begin{split}
  f(e^t u,v)&=e^{\lambda t}f(u,v),\\
  4(f*\bar f)(e^t u,v)&=e^{(2\operatorname{Re}\lambda-2)t}|\nabla_u f|^2
                         +e^{2\operatorname{Re}\lambda t}|\nabla_v f|^2 .
 \end{split}                                                       \tag{AN7}
\]
All rates in the second line with a nonzero coefficient must be eigenvalues of \(D_e\) on \(V_\mathbb C\) by linear independence of exponential polynomials. A zero \(u\)-gradient identically forces \(\lambda=0\). A zero \(v\)-gradient identically forces \(\lambda=2\) by Euler's equation. Hence the minimal real part cannot be negative, nor the maximal real part greater than two. For any eigenvector with both gradients nontrivial this forces \(\operatorname{Re}\lambda=1\). At the endpoints the eigenvalues are the real numbers zero and two and the opposite block gradients vanish identically.

Moreover \(D_e\) is semisimple. For a generalized eigenvector the first line of (AN7) has an additional polynomial in \(t\) with function coefficients. The two norm terms have the same displayed exponents and polynomial coefficients, sums of squared norms. At exponent \(\lambda=0\) the first term would give rate \(-2\) if any \(u\)-gradient of those coefficients were nonzero, impossible. Thus the original vector has \(D_e f=0\). At \(\lambda=2\) the analogous argument at rate four gives \(D_e f=2f\). Now take a nontrivial Jordan chain with real part one. Its highest coefficient is a nonzero eigenvector with both gradients nontrivial. Thus at least one of the endpoint rates in the second line of (AN7) carries a nonconstant polynomial, contradicting the endpoint semisimplicity just proved. This proves the assertion without using algebraicity of the functions.

### 3.2. Primitive projections

Choose a family \(e_1,\ldots,e_b\) of pairwise orthogonal nonzero idempotents of maximum cardinality, meaning \(e_i*e_j=0\) for \(i\ne j\). Their projections \(P_i\) have orthogonal ranges. Indeed \(P_i P_j+P_jP_i=0\), which on the range of \(P_i\) gives \(\langle P_j x,x\rangle=0\). Thus there are at most \(s\) members. Their sum \(e\) is an idempotent.

The zero eigenspace of \(D_e\) consists of functions with zero gradient in \(PE\), \(P=\sum_iP_i\). It is a subalgebra since all such functions are locally independent of these variables. If nontrivial it would contain another idempotent by (AN6). The rates with real part one are now impossible by (AN7) because they produce a nonzero endpoint term at rate zero. Hence \(D_e=2\) on the whole space and \(e\) is the unit of \(V\). All gradients lie in \(PE\).

For each \(i\) the eigenspace \(V_{i,2}\) at two is a unital subalgebra with unit \(e_i\), consisting of functions with gradients supported on \(P_iE\). We claim \(V_{i,2}=\mathbb R e_i\). To see this in any such unital algebra with unit \(u\), suppose the dimension exceeds one and take the complement \(W=\ker\ell\) there, using \(\ell(u)>0\). Let \(B(f)\) be the projection of \(f*f\) to \(W\) along \(u\). On a Euclidean unit sphere in \(W\), some \(f\) has \(B(f)\) parallel to \(f\), allowing zero. For dimension one this is automatic. Otherwise, if never parallel, normalization of the tangential component gives an even map of that sphere to itself everywhere orthogonal to \(f\). It is homotopic to the identity by normalized straight interpolation, yet has even mod-two degree because it factors through the two-sheeted antipodal quotient. This is impossible.

For this \(f\), \(f*f=a f+c u\) with \(c=\ell(f*f)/\ell(u)>0\). The two-dimensional subalgebra on \(f,u\) is the polynomial algebra modulo \(t^2-at-c\), with two distinct real roots. The two interpolation polynomials for these roots give two nonzero orthogonal idempotents summing to \(u\). Applied to \(u=e_i\) this would enlarge the chosen family. The claim follows.


### 3.3. Off-diagonal functions

The generators \(D_{e_i}\) commute since their coordinate projections are orthogonal. Simultaneously diagonalize them over \(\mathbb C\). The eigenvalues on every joint eigenvector sum to two by the unit identity. Apart from the lines \(\mathbb C e_i\), the only possibility is a vector \(f\) with two active blocks \(u=P_i x\), \(v=P_j x\), with corresponding eigenvalues \(\lambda,2-\lambda\), \(\operatorname{Re}\lambda=1\). All other block derivatives are zero.

Write \(a=\nabla_u f\), \(b=\nabla_v f\) and \(M=\partial^2_{uv} f\). In the decomposition of \(4f*\bar f\) under \(D_{e_i}\), the two terms \(a\cdot\bar a,b\cdot\bar b\) have distinct rates zero and two and are therefore themselves in \(V_\mathbb C\). Under the other active block their rates are two and zero respectively. By the primitive assertion,
\[
                a\cdot\bar a=A|v|^2,\qquad
                b\cdot\bar b=B|u|^2,\qquad A,B>0.                 \tag{AN8}
\]
Here the dot product is bilinear and the bars are explicit.

If \(\lambda\) were nonreal, the two terms in \(4f*f\) would have rates \(2\lambda-2,2\lambda\), nonreal with real parts zero and two. Those are not allowed eigenvalues. Hence \(a\cdot a=b\cdot b=0\). Differentiating the latter identities in the opposite variables gives \(M^\mathsf T a=0,\ Mb=0\). Differentiate the first equation of (AN8) in direction \(b\) in the \(v\)-variables and the second in direction \(a\) in the \(u\)-variables. The terms with \(M\) vanish and the two terms with \(\bar M\) coincide. Thus
\[
                2A(2-\lambda) f=a^\mathsf T\bar M b
                                      =2B\lambda f .
\]
This forces \(\lambda\) real, a contradiction.

We can therefore work with a real basis and \(\lambda=1\). Differentiating the two identities (AN8) the same way now gives \(2A f=2a^\mathsf T M b=2B f\), hence \(A=B\). Consequently for \(g=2f/\sqrt A\),
\[
         g*g=e_i+e_j,\qquad (e_i+e_j)*g=g.
\]
Both \((e_i+e_j\pm g)/2\) are idempotents. By §2 they are quadratic, and so is their difference \(g\). This exhausts the joint eigenvectors and proves AN. In particular no prior Jordan identity, associative inner product or common coordinate splitting of the Lie flows was assumed.

## 4. Application to the central hierarchy

Use the regular coordinates of [AA](action-algebra.md), where \(\omega=\partial_I H\), and the fixed frequency rows \(m_i\) span the action dual. Choose the Euclidean chart making the positive contraction matrix \(\sum_i m_i m_i^\mathsf T\) the identity. Let \(S_j\) be the real spaces of central homogeneous polynomial-velocity integrals of degree \(j\) there. The precise hypotheses used from that construction are finite dimensionality, the inclusion \(H\in S_2\), homogeneity under action scaling, and membership of the coefficients of
\[
                      \prod_i(Z-m_i\cdot\nabla F)
\]
in the corresponding homogeneous spaces for every \(F\in S_j,\ j\ge2\), together with the gradient pairing of degree two against degree one. In particular the first two elementary symmetric functions give
\[
                 |\nabla F|^2=(\text{first})^2-2(\text{second})
                                   \ \in S_{2j-2}.
\]
Here ordinary products add degrees in the hierarchy. Polarization within one degree gives the pairings in §1. For degree one the gradients of linear action forms are constant. If one does not assume linearity of all degree-one elements, their gradient pairings are still constant whenever the degree-zero closure holds. Alternatively use only the detecting power sums of orders \(2,3,\ldots,b+1\) in (AN1) and their pairings. The missing first power sum causes no difficulty. On the fixed coincidence strata nonzero entries and their multiplicities are detected by a Vandermonde matrix using these orders, and entries locally equal to zero have zero differential. Thus degree one is unnecessary for the idempotent test. Stability under \(D_e\) is the degree-preserving gradient contraction in AA, required here at degrees at least two.

Theorem AN now shows **all** central quadratic integrals have constant Hessians in the same action coordinates, including those whose own angular frequency arrays have repeated or identically zero entries. In particular \(H=\tfrac12 I^\mathsf T S I\) for a constant real symmetric \(S\), and \(\omega=S I\). The conclusion is local in actions. No definiteness of \(S\) outside that cone follows merely from positivity of the kinetic energy there. The coordinate changes of the local angular lattice must still be respected on overlaps. The proof is independent of the straight-characteristic argument for the energy in AA.


## 5. Sharpness of the extra input

In dimensions one and two no higher-degree input is necessary. Indeed \(PX=X\) by the idempotent equation and \(Px=X\) by homogeneity, so \(P(x-X)=0\). Where both vectors are nonzero they are orthogonal eigenvectors and span in dimension two. On any open part where one vanishes, \(P\) is identically zero or the identity there. This proves \(P^2=P\) on a dense set and hence everywhere, so the end of §2 and all of §3 apply. The next example shows this conclusion is dimensionally sharp.

On the cone \(y^2+z^2>0\) in three variables put \(R=\sqrt{y^2+z^2}\), \(q=x^2+R^2\) and
\[
                       e=\tfrac12(x+R)^2 .
\]
Then \(q*q=q,\ q*e=e,\ e*e=e\). The two-dimensional algebra they span is real analytic and Nash, and it contains positive definite homogeneous functions that are not quadratic forms. For instance \(q+e\) has positive Hessian on the subcone \(x>0\). The projection of \(dX_e\) to the transverse angular direction is multiplication by \((x+R)/(2R)\), outside \(\{0,1\}\) at generic points. On a ray with constant angle the idempotent motion changes the signed radius to
\[
                        R_t=R+(e^t-1)(x+R)/2 .
\]
The pole at \(R_t=0\) is precisely what the denominator in (AN4) detects. Thus replacing the hierarchy by finite-dimensional degree-two gradient closure, even together with algebraicity, convexity on a patch and a radial unit, would lose an essential condition.

## 6. Consequences on the joint regular locus

For each central quadratic with matrix \(A\), its real spectral projections for **nonzero** eigenvalues belong to the matrix algebra of (AN2). Indeed use interpolation polynomials with zero constant term and ordinary powers of \(A\), which coincide with its Jordan powers. The same holds for the Moore–Penrose inverse. In particular the orthogonal projection onto \(\operatorname{ran}S\) is a central quadratic on the action chart. The local action-gradient rank of the geodesic frequency list on the unit shell is \(\operatorname{rank}S-1\). To see this, \(dI\) is onto on the speed cone, while tangent vectors on the energy shell map onto \(\omega^\perp\). Since \(\omega=SI\ne0\), \(\ker S\subseteq\omega^\perp\) and restriction loses exactly one rank. The fixed spanning frequency rows do not change this rank.

The projection onto the entire ambient kernel of \(S\) belongs to the algebra if and only if the effective support is the whole action space. Indeed adding it to the projection onto the range gives the ambient identity, and conversely one can subtract the latter from the identity. This distinction allows rank-deficient twists without presuming that their real kernels are rational subspaces for the period lattice.
