# Derivatives in action coordinates from polynomial first integrals

The central polynomial integrals of the full-rank experiment carry a second operation. It is a Euclidean gradient pairing in local action variables, and the Euclidean structure comes from the observed characters. In particular a finite-dimensional space of quadratic Killing tensors is closed under a nonlinear Hamilton–Jacobi evolution. This gives a way to study the singularities of the angular generators in [SF](sharp-flow.md). No assumption about bounded spectral multiplicity enters.

## 1. The regular observations and their central algebra

Work under the hypotheses of [SE](singular-entropy.md) on the connected analytic cover \(X\), using nonzero covectors with their variable length. Write \(H=|p|^2/2\). Take the real tuple \(U\) of [SF](sharp-flow.md), adjoining all entries of the cometric in the chosen regular gradient coordinates. Include \(1\). Use one scalar linear combination \(f\) detecting the generic list of \(k\) distinct frequencies \(\lambda_l\). The monic polynomial with these roots has global coefficients polynomial in covectors. Use a connected open regular patch on which the amplitudes of \(f\) are all nonzero and the gradient coordinates are regular. The rational relation space among the analytic frequency functions is constant on this patch. Its orthogonal complement in \(\mathbb R^k\) is \(E\), of dimension \(s\). Write \(Q\) for orthogonal projection to \(E\).

Use ambient angular coordinates, so the flow translates by \(t\lambda\) in \(E\), and let \(I\in E\) be the momentum of the local action of phase translations, computed against the tautological one-form. Finite covers of the phase torus only change its period lattice in this convention. By [AS4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_singular.md) and [AC §§4–6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_rc.md),

* \(I\) is of degree one in \(p\) and is a submersion. A constant \(a\in E\) generates the Hamiltonian vector field of \(a\cdot I\).
* For each \(l\), the complex amplitude \(c_l\) transforms under \(a\) by the infinitesimal character \(i a_l\). In particular \(\nabla_I H=\lambda\).
* The Poisson center \(\mathcal Z=\bigoplus_{j\ge0}\mathcal Z_j\) of the polynomial-in-covectors first integrals has degree pieces of finite dimension, with analytic coefficients. On a dense subpatch its germs are functions of \(I\) and \(s\) of these functions have independent differentials. Indeed the central functions constructed in AS4 recover the \(I_j\) locally, and the annihilator of the polynomial first integrals is exactly the phase distribution. These facts still hold after adjoining the indicated gradient tuple. The phase dimension is unchanged if one starts with all the marks and augments by any finite list in their gradient algebra, by [SE §6](singular-entropy.md).

Throughout, a dot product on \(E\) is the one inherited from \(\mathbb R^k\). A different choice of tuple can change this form. For \(K\in\mathcal Z_j,\ j\ge1\), define \(\theta_K=\nabla_I K\), of degree \(j-1\). Use \(X_K\) with the sign for which \(X_H\) is forward time. We have on the patch
\[
 X_K c_l=i(\theta_K)_l c_l,\qquad
 X_K\theta_L=0,\qquad X_K\lambda=0 .                            \tag{PA1}
\]
These identities are local. We need no completeness of complex flows.

## 2. Closure with a degree drop of two

**Theorem PA.** For any positive-degree homogeneous \(K_1,\ldots,K_b\) in \(\mathcal Z\), the multiset of simultaneous angular velocities
\[
                 \big((\theta_{K_1})_l,\ldots,(\theta_{K_b})_l\big),
                     \qquad 1\le l\le k ,
\]
has global polynomial central symmetric data. More precisely, every polynomial in this table invariant under simultaneous permutations of its \(k\) rows defines a global element of \(\mathcal Z\) when evaluated on the regular patches. Degrees are the weights \(\deg K_a-1\) on the entries of column \(a\). In particular
\[
   \mathcal B(K,L)=\nabla_I K\cdot\nabla_I L
                    \in \mathcal Z_{j+l-2}
      \quad (K\in\mathcal Z_j,\ L\in\mathcal Z_l).                 \tag{PA2}
\]
A constant argument gives zero. All the moment polynomials of the velocity list also belong to the center.

**Proof.** For a fixed real linear combination \(K\) of the given list and \(H\), the analytic sequence \(s_m=i^{-m}X_K^m f\) on \(T^*X\) satisfies on the patch
\[
                     s_m=\sum_l c_l(\theta_K)_l^m .
\]
For all choices of coefficients outside a finite union of hyperplanes the velocities are distinct at one common regular point, since \(\theta_H=\lambda\). Then the leading \(k\)-row Hankel minor is nonzero at that point. The recurrence coefficients given by the Hankel system are global meromorphic functions. All larger Hankel minors vanish everywhere by analytic continuation. Recall the short integral-closure argument of [AC §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_rc.md). In the fraction field of any analytic local ring, the shifted sequences span a space of dimension \(k\), with the first \(k\) coordinates injective. Embed the module of their analytic linear combinations into the free module of those \(k\) coordinates. The analytic local ring is Noetherian, so a finite list of generators suffices. The shift preserves this module and is annihilated by a monic polynomial over the local ring by the determinant identity on those generators. Hence every root of the minimal recurrence is integral there. Its coefficients belong to the fraction field and are integral, hence analytic by normality. This applies at every point, including the zero section. On each other patch the same generic set of velocities is distinct on a dense subset, because the same Hankel minor cannot vanish identically on any open set. This proves the global analytic extension of the elementary symmetric functions, with exactly the prescribed row multiplicities.

Apply polynomial interpolation in the real linear-combination parameters, including the coefficient of \(H\), using only generic choices. This yields all coefficients of the angular power sums of every order, by Newton's identities and polarization. These power sums generate all simultaneous permutation invariants over \(\mathbb R\). Indeed a product of power sums sums over unrestricted choices of row indices. Subtract the terms with coincidences, already expressible by induction on the number of indices, to obtain each distinct-index sum. The latter span by orbit averaging.

On the regular patches these analytic functions are functions of \(I\), and thus commute with all polynomial first integrals. They are homogeneous in positive covector dilations at each fixed weight. Both identities extend globally. Analyticity at the zero section now makes a function of weight \(m\) a homogeneous polynomial of degree \(m\) there and on the entire bundle. This proves PA. \(\square\)

There are two useful refinements. First, the monic polynomial for \(\theta_K\) is hyperbolic on the entire real bundle by continuity from the dense regular set. Its ordered real roots are locally Lipschitz by [the theorem of Parusiński and Rainer](https://arxiv.org/abs/1309.2150). Hence each regularly labeled \((\theta_K)_l\) has bounded first derivatives on the regular part of a compact annulus, uniformly through collisions. Indeed at an interior point take directional difference quotients and a subsequence with constant ordering index. Second, PA applies without using spatial separation by all reached eigenfunctions. Only the regular local action and the polynomial center in §1 enter.


## 3. Straight characteristics and a finite span of rational functions

The argument below combines the straight characteristics of [AA](action-algebra.md) with the gradient norm test of [AN](action-normal.md). The finite span is in the **characteristic parameter**. We will need no analytic continuation of the Hamilton–Jacobi solution to a caustic.

**Theorem PB.** In a regular chart every element of \(\mathcal Z_2\) is a quadratic form in the actions. In particular there is a constant real symmetric linear operator \(S:E\to E\) with
\[
          H=\tfrac12\langle I,SI\rangle,\qquad \lambda=SI.        \tag{PA3}
\]
The matrix may have a kernel. Neither convexity on all of \(E\) nor rationality of its image is assumed.

**Proof.** Put \(V_j=\mathcal Z_j\) in action coordinates. Fix \(K\in V_2\). By (PA2) solve the local ordinary differential equation in \(V_2\)
\[
           \dot K_t=-\tfrac12 \mathcal B(K_t,K_t),\qquad K_0=K .
\]
Denote the action variable by \(x\). The characteristic curves of \(\dot y=\nabla K_t(y)\) starting at \(x\) are \(y_t(x)=x+t\nabla K(x)\), because differentiating \(\nabla K_t(y_t)\) gives zero. On each \(V_j\), the linear equation
\[
                \dot F_t=-\mathcal B(K_t,F_t),\qquad F_0=F
\]
therefore has \(F_t(y_t(x))=F(x)\). In the other direction evaluation of a fixed basis of \(V_j\) at \(y_t(x)\) solves a linear system with coefficient matrix depending on \(t\) alone. Indeed its derivative evaluates the basis after applying \(\mathcal B(K_t,\cdot)\). These statements are identities of germs at \(t=0\) for every \(x\) of the chart.

For fixed \(F\in V_j,\ j\ge1\), the function of \(t\)
\[
                 |\nabla F_t(y_t(x))|^2
\]
thus belongs to a finite-dimensional space of analytic germs **independent of** \(x\). Use the coefficient products of \(F_t\) in a fixed basis and the preceding evaluation system for \(V_{2j-2}\), using constants at degree zero. But differentiation of the transport identity with respect to \(x\) gives the same function explicitly as
\[
 \left|(1+t\,\nabla^2K(x))^{-1}\nabla F(x)\right|^2
             =\sum_\mu \frac{|\Pi_\mu(x)\nabla F(x)|^2}{(1+t\mu)^2}, \tag{PA4}
\]
where \(\Pi_\mu\) are orthogonal eigenspace projections of the real Hessian. A finite-dimensional family of rational germs has only finitely many possible poles, since a basis can be chosen from the family.

Take as \(F\)'s the elementary symmetric polynomials of the ambient entries of \(\theta_K=\nabla K\), available by PA. On a dense open set the equality pattern of these entries is locally constant. There a variation killing all \(dF\) kills \(d\theta_K\), by logarithmically differentiating the monic root polynomial and reading each residue with its multiplicity. Thus each nonzero eigenspace of \(\nabla^2 K(x)\) is detected by some \(F\) in this finite list. By (PA4) all its nonzero eigenvalues belong to a fixed finite set. Continuity gives this everywhere. Both the trace and squared Hilbert–Schmidt norm of the Hessian are consequently constant on the connected action chart. The Hessian is entrywise harmonic since \(\Delta K\) is constant. Applying the Laplacian to its squared norm gives \(2|\nabla^3K|^2=0\). Euler homogeneity removes the affine part. This proves PB. \(\square\)

Analytic continuation gives one matrix on each connected regular piece with fixed ordered labels. Indeed the components of \(I\) are analytic locally by the lifted phase formulas, and their defining infinitesimal generators agree on overlaps. We can use the finitely many definable regular pieces of SF, working on cones over their unit parts. For (PA3) an equivalent gluing argument uses \(d\lambda=S\,dI\) and surjectivity of \(dI\). Homogeneous rescaling adds no new piece.

## 4. Why irrational missing directions do not cost entropy

The small denominator problem admits an exact solution once (PA3) is known. Merely controlling derivatives in a space of irrational directions would not suffice for arbitrary smooth torus maps. Here the common clearing denominator has a fixed character list.

**Theorem PC.** Under the full-rank hypotheses of [SE](singular-entropy.md), on the actual unit tangent bundle upstairs or downstairs,
\[
               N(T,\epsilon)\asymp_\epsilon(1+T)^{r_*}            \tag{PA5}
\]
for all sufficiently small fixed tolerances. On each regular component the frequency rank on the unit bundle is \(\operatorname{rank} S-1\). The exponent is read from the measured tuple alone. There is no restriction on collisions, on the generic torus dimension or on the rank of the twist.

**Proof.** Take the torus \(\mathbb T_E\subset(S^1)^k\) with Lie algebra \(E\), using radian angles. Use the finite power \(M\) in [SF §1](sharp-flow.md) killing the lifting monodromy. At a generic unit state \(w\) the phase map \(R_w:\mathbb T_E\to SX\) satisfies
\[
           R_w(1)=w,\qquad
           G^t R_w(z)=R_w(z\exp(it\lambda(w)/M)).
\]
The \(U\)-signal there is obtained by multiplying its \(l\)-th amplitude by \(z_l^M\). In particular these are trigonometric polynomials on a fixed torus with a fixed list of characters. The conclusions hold on each regular component separately.

Let \(W=\operatorname{ran}S\subset E\). Its exponential is dense in \(\mathbb T_E\). Indeed at any generic \(w\) even the single line \(\mathbb R\lambda(w)\) generates a dense subgroup. For a constant \(a\in W\) put \(b=S^\dagger a\) with \(S^\dagger\) the inverse on \(W\) and zero on its orthogonal complement. Then
\[
                  a\cdot I=b\cdot\lambda .
\]
The regular derivative of the right side is uniformly bounded by \(C|a|\) on unit states by PA and hyperbolicity of the original recurrence. Thus the Hamiltonian field generating phase translation by \(a\) has norm at most \(C'|a|\). This estimate uses the full variable-speed chart. If the point on a generic torus has singular position coordinates, use a limit of regular returns along its dense phase line. The amplitudes remain nonzero, with distinct frequencies, and the clearing determinant is nonzero at a dense set of times by analyticity. The local phase maps at those returns agree by unique lifting. The power \(M\) multiplies the generator by \(M\). We obtain, with a componentwise uniform constant,
\[
       d(R_w(z\exp(ia)),R_w(z))\le C_0|a|,\qquad a\in W.           \tag{PA6}
\]

Write \(A,Ah\) for the cleared observables of SE §2, with \(h\) separating the finite quotient \(X/D\). Pull them back by \(\pi R_w\) and divide both by the norm of the coefficient vector of the first. Denote the results by \(B_w,P_w\). The norm is nonzero, the normalized denominator has coefficient norm one and the numerator has uniformly bounded coefficients by orthogonality and \(\sup|h|<\infty\). Both have uniform angular Lipschitz bounds on the entire torus by fixed support. For each \(\delta>0\),
\[
 \inf_{w,z}\max_{a\in W,\ |a|\le\delta}
                         |B_w(z\exp(ia))|>0.                      \tag{PA7}
\]
Indeed a failure gives by compactness a trigonometric polynomial of coefficient norm one vanishing on a translated open disk of \(W\). Real analyticity on \(W\) and density force global vanishing. The characters \(z_l^M\) are distinct since the original frequencies are generically distinct.

Given a quotient position tolerance choose \(\delta\) small by (PA6). At any angle \(z\) move by a vector of length at most \(\delta\) supplied by (PA7). Apply the same translation to a nearby angle \(z'\). The difference of the two \(h\)-values after translation is bounded by a constant times \(d(z,z')\) divided by the lower bound in (PA7), by subtracting \(P=Bh\) at the two points. The denominator needs to be large only at the first. Use uniform continuity of the inverse of \(h\) on the compact quotient, and undo the two translations using (PA6). This proves uniform equicontinuity of the quotient positions at **all** angles.

For clarity, the passage to actual positions requires no uniform choice of inverse sheet. Connect nearby angles by a short arc. Its projected quotient image stays in one small ball of radius \(\eta\). The connected upstairs position image thus lies in a union of at most \(|D|\) such balls around the translates of one reference position, with diameter at most \(2|D|\eta\). Apply the same estimate at angles translated by \(\exp(i\tau\lambda(w)/M)\) for one fixed \(0<\tau<\operatorname{inj}(X)\). The two positions determine the state with a uniformly continuous inverse. This gives equicontinuity of the actual \(R_w\)'s.

Finally cover the torus maps by a fixed finite sup-norm net and the frequency image by balls of radius \(c_\epsilon/(1+T)\) as in [SF §3](sharp-flow.md). Equal net cells give small orbit diameter through \(T\). Since \(dI\) is onto, on the unit shell its image is exactly \(\lambda^\perp\cap E\). This contains \(\ker S\), and the rank of \(d\lambda\) there is \(\operatorname{rank}S-1\). The frequency image is contained in the compact portion of the smooth quadric in \(W\) given by \(\lambda\cdot S^\dagger\lambda=1\), so the desired count follows directly. Take closures at each finite horizon to cover every singular state. Projection gives the upper bound downstairs. The lower bound upstairs and downstairs and equality with the original mark rank are [SE §§1 and 6](singular-entropy.md). This proves PC. \(\square\)

## 5. Scope of the argument

The equations give additional exact information. The Hessians of \(\mathcal Z_2\) form a real subspace of symmetric matrices closed under \(A B+B A\), since this is the Hessian of the gradient pairing. The orthogonal projector onto \(\operatorname{ran} S\) is a polynomial in \(S\) without constant term by interpolation, hence itself occurs as the Hessian of a central quadratic integral on the patch. The position law of the experiment need not be invariant under arbitrary phase translations. Neither (PA5) nor equicontinuity of the phase maps controls the transverse derivatives of those maps. Uniform linear growth of the full Jacobi cocycle is a separate question.

The key local inputs in this chapter are the analytic center and the regular phase chart, together with the hyperbolic recurrence of the observed tuple. The clearing argument in §4 uses the finite-character list for the ratios and the finite quotient. It does not require trigonometric restrictions of arbitrary reached eigenfunctions.
