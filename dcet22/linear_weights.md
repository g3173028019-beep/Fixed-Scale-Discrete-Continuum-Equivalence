# LW. A filtration of leading tensors at a singular trajectory

## 1. The result for all even blocks

Use the assumptions of [LQ](linear.md) and the symplectic reduction [AG6](../dcet21/audit_gd.md) of the geodesic flow. No finite-fiber assumption of LQ will be made. The Jordan block lists below concern the nilpotent \(N\) on the **full** cotangent tangent space, so they include the radial shear. The normal part has dimension \(2d-2\) by [AN2](../dcet21/audit_ag5.md).

**Theorem LW.** If all Jordan blocks of \(N\) at one state have even length, then \(N^2=0\). This includes trajectories wholly in the singular position set. More generally, let \(m_0\) be half the number of odd-length blocks, an integer by the even total dimension. Put \(r\) equal to the number of Jordan coordinates of weight at least two in the convention of Section 3. If \(r>0\), the algebra of leading polynomials has positive-dimensional fibers upon setting the weight-zero variables to zero. More precisely the test is given in Section 4.

In particular the three-dimensional conclusion of [LJ](linear_jordan.md) follows by another route, and in dimension four a normal block list \((4,2)\) is impossible. The candidates for growth faster than linear left by this first step in dimension four are \((4,1,1)\) and \((3,3)\). Sections 5 and 6 eliminate \((3,3)\) and impose strong restrictions on \((4,1,1)\). A block of odd length of maximal size must have even multiplicity: the matrix \(\Omega(v,N^{k-1}w)\) for the maximal length \(k\) induces a nonsingular alternating form on the quotient by \(\ker N^{k-1}\) when \(k\) is odd. This elementary fact suffices to enumerate the normal blocks in these dimensions.

The main ingredient is that at **each individual position** visited by the trajectory the leading ordinary homogeneous Taylor polynomials of any admissible gradient functions have nilpotent weights bounded by their order, even at a point with full ramification. The corresponding argument for an eigenletter vanishing along a complete trajectory in LJ suffices for a single maximal Jordan block. Here we must allow a lower-order jet to vanish at only the one point, so the nonlinear jets of the flow must first be controlled at a fixed phase.

## 2. Polynomial identities for the full jets at a fixed phase

Let \(Y=T^*X\), \(w\in SX\) and \(z_t\) the analytic phase coordinates of AG6 for this trajectory. They include the actual state \(y(z_t)=G^t w\) and a symplectic frame \(R(z_t)\) giving \(d_wG^t=R(z_t)e^{tN}\). The torus can be enlarged by the phases of finitely many measured derivatives, using the closure of the joint one-parameter subgroup. All identities involving a polynomial in \(t\) with continuous coefficients in the phases extend to the corresponding polynomial identities at **every** phase by the return argument in AG5. It is enough that the scalar identity holds on visits to an open neighborhood of the phase under study.

**Lemma LW1.** For a fixed order \(k\), the \(k\)-jet at \(w\) of \(G^t\), in local target coordinates, is polynomial in \(t\) with analytic coefficients on an open phase neighborhood of the identity, possibly after enlarging the phase torus. More precisely, the expansion holds whenever \(z_t\) belongs to that neighborhood. The same holds near any chosen target phase.

**Proof.** By [AG3](../dcet21/audit_gd.md) the stabilizer in the finite isometry group \(D\) of any state in this orbit closure is the same group \(D_*\). At the target under study choose two short shifts \(s_1,s_2\) as in AG6. Their target positions have stabilizer exactly \(D_*\) in a neighborhood inside the orbit closure. The simultaneous position map
\[
           y\longmapsto (\pi G^{s_1} y,\pi G^{s_2} y)
\]
is an analytic local diffeomorphism on the full cotangent manifold at that target. In small target neighborhoods on the fixed submanifolds choose analytic parallel frames identifying the linear \(D_*\)-representations, by transport along the unique short segments from the initial target positions. All pulled-back scalar jets of members of \(\mathcal W\) at times \(t+s_i\) are polynomial in time with analytic phase coefficients by AG4 on the full cotangent bundle.

Use analytic normal coordinates centered at each moving target position, with the indicated frames. For one of the two position maps, replace the initial coordinate increment \(x\) at \(w\) by \(e^{-tN}x\). The \(j\)-th order Taylor coefficient is thus a homogeneous polynomial \(J_j(t,x)\) in \(x\) with vector output, initially with unspecified time dependence. Here \(J_0=0\), and \(J_1=B_z x\) with \(B_z=d_{y(z)}(\pi G^{s_i})R(z)\) expressed in the chosen frame. This map is onto at every phase, since the full cotangent variation is allowed. We show inductively that the coefficients of all \(J_j\) are polynomial in \(t\) with analytic phase dependence.

Take a finite family of homogeneous invariant polynomials \(p\) on the target tangent representation for which the differentials span at a dense open set of vectors. For example choose the coefficient polynomials of
\[
                      \prod_{\sigma\in D_*}(Z-\langle\xi,\sigma v\rangle),
\]
as a polynomial in both \(Z\) and \(\xi\) with variable \(v\). At a vector where the effective action is free choose an open set of \(\xi\)'s for which the distinct orbit points have distinct pairings. A common kernel vector for the derivative would give zero variation of every coefficient of this product. Differentiating logarithmically in the variation and comparing the separate residues in \(Z\) shows every variation of those pairings is zero, including a common multiplicity for the ineffective subgroup. Varying \(\xi\) in that open set proves the kernel vector zero.

For \(p\) of degree \(a\) choose a finite list of members of \(\mathcal W\) reproducing its prescribed invariant Taylor polynomial through order \(a+j-1\) at the target positions, with all terms except \(p\) zero. To justify uniformity, at the specified target choose a basis of invariant jets of that order by smooth invariant cutoffs, density of \(\mathcal W\) in smooth invariant functions and finite-dimensionality of the jet image. The same list remains a basis on a smaller neighborhood of that fixed-position locus by the constant isotropy there. Its coefficients realizing the desired jet are analytic functions of the position, by an invertible minor in the moving normal coordinates. The coefficients are frozen at each target before differentiating in \(x\).

For \(j\ge2\), take degree \(a+j-1\) of the composed polynomial. Its unknown \(J_j\)-term is
\[
                               dp_{B_z x} J_j(t,x).
\]
All other terms involve only \(J_1,\ldots,J_{j-1}\). Their coefficients have the required time-polynomial form by induction. The full expression also has this form by AG4 and the polynomial substitution \(e^{-tN}x\). On the finite-dimensional space of homogeneous vector polynomials \(J_j\), the linear map to the list \((dp_{B_zx}J_j(x))_p\) is injective by surjectivity of \(B_z\) and the spanning test on a dense open set. Hence a left inverse by an analytic minor near the selected phase gives the assertion for \(J_j\). Use this for both position maps, invert the simultaneous position map, and substitute back \(e^{tN}\) in the initial argument. Each operation takes a finite jet using only finite sums, products and analytic functions of the target phase. This proves LW1. \(\square\)

**Corollary LW2.** At any time \(t_0\) let \(P\) be the lowest nonzero degree-\(k\) Taylor polynomial of any member of the gradient algebra at \(\gamma(t_0)\), subtracting its value. Write \(B_{t_0}=d_{y(z_{t_0})}\pi\,R(z_{t_0})\). Then
\[
                \deg_T P(B_{t_0} e^{T N}v)\le k
                                        \qquad\text{for all }v .  \tag{LW1}
\]
The assertion also holds at every phase in the chosen state-frame torus.

Indeed the \(k\)-th initial jet of the composed position function is polynomial in \(T\) with degree at most \(k\) by [AG1](../dcet21/audit_gd.md) and the differentiated recurrence. Its expression via the chain rule and LW1 is also polynomial with continuous phase coefficients locally. Compare the two formulas on returns to the selected neighborhood and then set the phase equal to the chosen one. All contributions from derivatives of the flow beyond the first disappear since the lower target derivatives of the function vanish **at this phase**. One can lift any prescribed phase to the enlarged torus since the projection is onto by density. This yields the bound. The same proof on phase space gives \(\deg_T P(R(z)e^{TN}v)\le k\) for a leading phase-space polynomial of an admissible analytic function.


## 3. Proof of the all-even case

On each chain of \(N\) use the ordering \(Ne_i=e_{i-1},\ Ne_0=0\) with \(0\le i\le n\), assigning coordinate weight \(n-2i\). Different chains may have different \(n\). The weight argument of [LJ §2](linear_jordan.md) applies to their direct sum. Indeed the three derivations \(D,U,H\) there are defined separately on each chain of linear coordinate functions and extended by the product rule. The positive inner product with \(D^*=U\) uses the same factorial construction with each chain's own squared norms. On any fixed homogeneous degree the orthogonal string decomposition therefore holds, and \(D^{k+1}P=0\) implies that every monomial of \(P\) has weight at most \(k\).

Write \(E_+\) for the span of all positive-weight basis vectors. Its dimension is \(d-m_0\). It is isotropic: for chain lengths \(n+1,m+1\) the two vectors \(e_i,e'_j\) pair to zero if \(i+j<\max(n,m)\), by moving powers of \(N\) to the opposite argument. This holds for any two positive-weight vectors, and also between a positive and a zero-weight vector. The nonnegative weight subspace is therefore \(E_+^\Omega\) by dimensions. The zero-weight span \(E_0\) has dimension \(2m_0\) and is symplectically nondegenerate. Choose a Lagrangian in \(E_0\) of dimension \(m_0\), and let \(U\) be its sum with \(E_+\). Then \(U\) is a Lagrangian of dimension \(d\), invariant under \(N\) since \(N\) raises the **basis-vector** weights by two.

For a dense open set of times \(t\), \(B_t U\) is the full tangent space at the position \(\gamma(t)\). Indeed the position part of the Jacobi solution for the initial Lagrangian \(U\) is \(B_t e^{tN}|_U\). At any singular time the derivatives of a basis of its kernel give independent vectors, orthogonal to the image by the zero Wronskians. Following these columns by a basis of the complementary image, the determinant has first nonzero term of order exactly the dimension of the kernel, as in LJ §3. This argument uses the full space including the radial two-plane, with no transversality assumed at the initial point.

Fix a time of invertible position evaluation on \(U\) and identify tangent variables there by the restrictions of \(B_t\) to these basis vectors. By (LW1) every degree-\(k\) leading polynomial of the gradient algebra has only monomials of weight \(\le k\) in these variables. The same holds for all finite-frequency position functions. In the all-even case every variable has weight at least one. Every leading monomial now involves only weight-one variables. If \(N^2\ne0\), there are at most \(d-1\) such variables.

This is impossible by the following local count. Fix \(d\) functions \(u_i\) in the gradient algebra with independent differentials somewhere. The \(\binom{R+d}{d}\) monomials through degree \(R\) are independent as germs at every point by analyticity and connectedness. Every nonzero linear combination has order at most \(C_y R\) at a fixed point \(y\), with \(C_y\) independent of \(R\). In fact choose analytic coordinates there and let \(b\) be the determinant of the Jacobian of \(u\), with finite vanishing order \(p\). The meromorphic differential operators \(\partial/\partial u_i\) have coefficients analytic divided by \(b\). When applied to a polynomial in \(u\) of vanishing order \(m\) they produce a function of order at least \(m-1-p\), by the product rule and order additivity in the convergent series ring. The result is again a polynomial in \(u\) by analytic continuation. For a polynomial of total degree \(r\le R\) choose \(r\) consecutive coordinate derivatives giving a nonzero constant. This gives \(m\le(1+p)R\). Thus the sum of the dimensions of the successive leading homogeneous parts through degree \(C_y R\) is at least \(\binom{R+d}{d}\). If they depend on at most \(d-1\) variables, the same sum is \(O((1+R)^{d-1})\), a contradiction. This proves LW for all-even blocks.

## 4. The test on the slow directions

At the chosen time let \(x_1,\ldots,x_r\) be the variables of weights \(w_i\ge2\), let \(y\) denote the weight-one variables, and let \(z\) be the \(m_0\) variables of weight zero. Every monomial \(x^\alpha y^\beta z^\gamma\) of every leading homogeneous polynomial satisfies
\[
                       |\gamma|\ge\sum_i (w_i-1)\alpha_i.       \tag{LW2}
\]
In particular each leading polynomial restricted to the positive-weight tangent plane \(\{z=0\}\) loses all \(r\) fast variables. The local count in Section 3 shows that if \(r>0\), then \(m_0>0\), and arbitrarily high powers of the slow-variable ideal \((z)\) are needed to encode the fast degrees. More precisely for any \(h\), if all leading polynomials were supported only on monomials with \(|\alpha|\le h\), the dimension sum through \(C_yR\) would be \(O_h((1+R)^{d-r})\), again impossible. Thus the unbounded orders of \(z\) permitted by (LW2) are essential. Furthermore the homogeneous subalgebra of leading polynomials cannot make the polynomial ring in **all** tangent variables finite as a module over it: the map to values on the affine plane \(z=0,\ y=0\) would make the polynomial ring in the \(r\) fast variables finite dimensional over the constants. This is the precise failure of finite generation as a module on restricting the slow variables, independent of any finite-generation hypothesis on the gradient algebra.


## 5. The two remaining four-dimensional configurations

**Theorem LW4.** In dimension four a state with \(N_w^2\ne0\) must have **normal Jordan list \((4,1,1)\)**. In this case all observed positive eigenspaces are simple, and there is a common compact embedded analytic hypersurface in the original smooth manifold, containing the projected geodesic. On that hypersurface every observed eigenletter is a nonzero constant, its differential vanishes, and its Hessian has rank one. The hypersurface is nonseparating. In particular \(H^1(M;\mathbb F_2)\ne0\) on the original manifold.

Thus every individual trajectory has at most linear differential growth in dimensions through three, and also in dimension four whenever the mod-two cohomology condition fails, any observed eigenvalue is multiple, or the observed eigenletters have no such common critical hypersurface. For any fixed trajectory on which \(N_w^2=0\), the bounded-data subspace is its kernel and all remaining Jacobi data have growth comparable to \(1+|t|\) at both ends of time. The constants can be made uniform over a fixed orbit closure by AG6. These statements leave open the remaining \((4,1,1)\) possibility under the simultaneous necessary conditions just described.

Use the normal and radial splitting of AN2. Write \(N e_i=e_{i-1}\) on each chain. The frame \(R(z)\) maps normal to normal and radial to radial, by continuity from \(dG^t e^{-tN}\) along the trajectory. Its radial action in the moving velocity frame is the identity, since the original radial action is the exact free shear and this is the radial block of \(N\). Thus the radial position coordinate in the phase-polynomial expression of LW2 is exactly
\[
                             R_* = r_0 + T r_1 .
\]
The other variables below are the coordinates of normal positions, independent of both \(r_0,r_1\).

### Two blocks of length three

Call the two chains \(a_0,a_1,a_2\) and \(b_0,b_1,b_2\), with lowercase letters used for the corresponding input coefficients as well when taking polynomials. The normal Lagrangian of Section 3 can be chosen as \(\operatorname{span}(a_0,b_0,a_1)\), since \(a_1\) is a single vector from the zero-weight subspace. Work at a time of invertible evaluation on this Lagrangian. In normal position coordinates \(X,Y,Z\) based on its three projected vectors, the inputs after the shear and fixed target projection have leading terms
\[
      X=\tfrac12 a_2 T^2+O(T),\qquad
      Y=\tfrac12 b_2 T^2+O(T),\qquad
      Z=(a_2+\kappa b_2)T+O(1)
\]
for a real scalar \(\kappa\) from the projection of \(b_1\). The order symbols here and below mean polynomials of the indicated degree in \(T\) with coefficients linear in the input data, except when forming their stated products.

A monomial \(X^aY^b Z^c R_*^h\) of total degree \(k=a+b+c+h\) has degree \(k+a+b\) in \(T\). At fixed total degree and fixed largest \(a+b\), the leading coefficients are linearly independent. Separate by the power of \(r_1\), then \(c\) is fixed and the common factor \((a_2+\kappa b_2)^c\) may be canceled. The remaining monomials \(a_2^a b_2^b\) are independent. By LW2 no leading Taylor polynomial of the gradient algebra can use \(X\) or \(Y\). This contradicts the rank count of Section 3.

### One block of length four and two singletons

Write \(e_0,e_1,e_2,e_3\) for the long normal chain and let \(E'\) be the two-dimensional singleton space. The subspace \(\operatorname{span}(e_0,e_1,u)\) is Lagrangian for any fixed nonzero \(u\in E'\), since \(e_0,e_1\) are positive-weight vectors and the extra line is isotropic. At a time of invertible evaluation on this subspace, take normal position coordinates \(X,Y,Z\) in the projected basis in that order. For normal input \(\sum_{j=0}^3 x_j e_j+v'\) with \(v'\in E'\), let \(B\) denote the fixed position part of the frame. Put \(a=Z(B e_2)\) and \(b=Z(B e_3)\). Then
\[
 \begin{split}
   X&=\tfrac16 x_3 T^3+\tfrac12 x_2 T^2+O(T),\\
   Y&=\tfrac12 x_3 T^2+(x_2+c x_3)T+O(1),\\
   Z&=a x_3 T+a x_2+b x_3+\ell(v'),
 \end{split}                                                       \tag{LW3}
\]
where \(c=Y(B e_2)\) and \(\ell(u)=1\). The nonzero linear form \(\ell\) is essential below.

If \(a\ne0\), use the quadratic
\[
                             Q=XZ-\tfrac{2a}{3}Y^2.
\]
Its degree in \(T\) is three. The fourth power cancels and its cubic coefficient is \(x_3(\ell(v')/6+c' x_3)\) for some \(c'\), since the \(x_2x_3\) terms cancel. Every homogeneous polynomial of degree \(k\) in the four position variables has a unique expression in
\[
       X^i Y^j Z^l Q^p R_*^h,\qquad
            j\in\{0,1\},\quad i+j+l+2p+h=k .
\]
Indeed solve for \(Y^2\) in terms of \(Q,X,Z\) and separate the two parities of \(Y\). Each displayed monomial has time degree \(k+2i+j+p\). Within the terms of largest degree first separate the \(r_1\) powers. At fixed \(h\) choose the largest \(p\). Its power of \(\ell(v')\) cannot be canceled by smaller \(p\)'s. For fixed \(p\), \(2i+j\) specifies \(i,j\) uniquely and \(l\) follows by homogeneity. Thus there is no leading cancellation. LW2 forces \(i=j=p=0\) on the leading Taylor polynomials, again contradicting the rank count.

We may therefore suppose \(a=0\) at every such time. In that case the leading coefficient of \(Z\) has degree zero in \(T\), and is \(b x_3+\ell(v')\). The monomials \(X^iY^j Z^l R_*^h\) of common degree \(k\) have time degrees \(3i+2j+h\). Their highest coefficients at the same time degree are independent. Separate by \(h\), then by \(l\) using independence of the two linear forms \(x_3,bx_3+\ell(v')\). The quantities \(i+j\) and \(3i+2j\) then determine both exponents. Consequently every leading homogeneous Taylor term of a gradient expression obeys the stronger bound
\[
                              2i+j\le l .                         \tag{LW4}
\]
In particular the only degree-one possibilities are a radial linear term and a multiple of \(Z\).

No degree-one leading polynomial can have a nonzero \(Z\)-component. To justify the linear exclusion, suppose some \(h_0\in\mathcal A\) has differential with nonzero \(Z\)-component at the time in question, possibly with a radial component. Write \(v=\nabla h_0\). Then \(dZ(v)\ne0\) by positivity of the metric and orthogonality of the radial and normal spaces. For any leading polynomial \(P\) of positive degree \(k\) in this algebra, each directional derivative \(\partial_v^aP\) with \(a<k\), if nonzero, is again a leading polynomial, by repeated applications of \(\Gamma(h_0,\cdot)\). At each step before the final nonzero one, the relevant leading derivative is nonzero as well. In ordinary local coordinates the vector field has constant part \(v\) and higher-order terms that do not affect this leading term.

On the plane \(Z=0\) every leading polynomial by (LW4) depends only on the radial coordinate. Hence all Taylor coefficients of \(P(\xi+\tau v)\) as a polynomial in \(\tau\), for \(\xi\) on that plane, are independent of \(X(\xi),Y(\xi)\). The last coefficient is constant. The plane and \(v\) span the whole tangent space, so \(P\) itself is independent of \(X,Y\). Applying this to all \(P\) contradicts the rank count. Thus every observed letter, indeed every gradient expression, has purely tangential differential along this trajectory by continuity.

### The second variation on the long chain

For a centered eigenletter \(f\), write \(F(t)=f(\gamma(t))\). We have just proved \(df=F'(t)\dot\gamma(t)^\flat\) along the geodesic. The second variation argument in [LJ §3](linear_jordan.md) gives, at every fixed phase, a quadratic form on normal data
\[
                  Q(v)=\operatorname{Hess} f(Bv,Bv)
                               -F'(t)\langle Bv,Cv\rangle
\]
with \(\deg_T Q(e^{TN}v)\le2\), where \(C\) is the covariant velocity part of the frame. Restrict to a nonsingular time as in (LW3), where \(a=0\). Replace the top vector by \(e_3'=e_3-bu\). This is still a Jordan chain since \(Nu=0\), and **all four position projections of this chain lie in \(\operatorname{span}(B e_0,B e_1)\)**. Its restriction of the symplectic form is nondegenerate. Indeed \(e_0=N^3 e_3\) pairs to zero with \(\ker N^3\), so \(e_0\) pairs nontrivially with \(e'_3\), and the opposite middle pairing follows by skew adjointness. On this chain the proof of LJ applies even though its projected positions span only a plane. Here are the exact steps.

Write \(E_+=\operatorname{span}(e_0,e_1)\), and let \(Q(v,w)\) denote the polarized form. On \(E_+\) the weight bound permits only the term indexed by \(e_1,e_1\). Thus \(\operatorname{Hess} f(B e_0,Bv)=F'(t)\langle C e_0,Bv\rangle\) on \(E_+\), by the vanishing Wronskian there. The same equality extends to the chain since all projected positions are in its plane. It follows that \(Q(e_0,v)=-F'(t)\Omega(e_0,v)/2\) on the chain. In particular \(Q(e_0,e_2)=0\). By the length-four calculation in LJ §2 the only possible weight-two quadratic in the kernel of \(D^3\) is a multiple of \(6x_0x_2-4x_1^2\). It therefore vanishes. Now \(Q\) is zero on \(E_+\), and the same identity holds also for \(e_1\). The weight-zero part of the restricted form must be a multiple of \(6x_0x_3-2x_1x_2\). Its two antidiagonal entries have ratio \(-3\) when nonzero, whereas the corresponding symplectic entries have ratio \(-1\). This forces \(F'(t)=0\). Continuity gives the same for the entire orbit, hence \(df=0\) there.

The Hessian of \(f\) has rank at most one along the whole geodesic. Its tangential and mixed tangential entries vanish by differentiation of the zero gradient. At a nonsingular time the normal quadratic \(P\), if nonzero, is the leading homogeneous term of \(f-f(\gamma(t))\). By (LW4) it vanishes on \(Z=0\). The leading homogeneous polynomial of \(\Gamma(f,f)\) is the positive definite cometric squared norm of \(dP\), of degree two. It is nonzero when \(P\ne0\). This polynomial also has no radial variable and hence vanishes at \(Z=0\) by (LW4). It follows that \(dP\) vanishes on the plane. Thus \(P\) is a multiple of \(Z^2\). In particular this argument alone permits a \(Z^2\) term. The eigenvalue equation for \(f\) does not set it to zero if the constant value \(F\) is nonzero. The next step shows this term must be present for every nonzero eigenletter.


## 6. The residual local geometry

### Vanishing of a critical value is impossible

If a nonzero observed real eigenfunction \(f\) has value zero along the trajectory, let \(k\ge2\) be the first order of a nonzero jet somewhere on that trajectory. Such an order exists by analyticity. All lower jets vanish along the whole geodesic, so this tensor has no tangential slot by differentiation along the curve. It is trace free by the eigenvalue equation. Choose a nonsingular evaluation time with its leading polynomial \(P\) nonzero. By (LW4), \(P\) vanishes on \(Z=0\). The leading term \(|dP|^2\) of \(\Gamma(f,f)\) likewise vanishes there by (LW4), since its degree is positive and it contains no radial variable. Positive definiteness gives \(dP=0\) on the plane. Thus the harmonic polynomial \(P\) has zero value and zero normal derivative on a real hyperplane. In orthonormal coordinates one can solve the Laplace equation for the second normal derivative, forcing every normal derivative to vanish by induction. This is impossible. The same argument applies to every nonzero vector in an observed eigenspace. Its evaluation at the chosen point is therefore an injective real linear functional, so each such eigenspace has dimension one.

The critical value of every observed eigenletter is nonzero, and its Hessian has rank exactly one because the trace is the negative eigenvalue times that value. At the nonsingular times the common kernel of these Hessians is the plane \(Z=0\) including the tangential direction. Fix one such time from now on. The argument can be made on the original manifold \(M\), since the chosen local chart in the covering manifold projects by a local isometry, and all functions used below are original gradient expressions.

### Removing normal terms from a finite jet

Fix one observed real eigenfunction \(f\), put \(c=f(\gamma(t_0))\), and use analytic coordinates \((y,z)\) near \(\gamma(t_0)\) with the three \(y\)-directions on the tangent plane \(Z=0\) and the last direction orthogonal to it. Take the first \(y\)-direction along the geodesic. The derivative \(\partial_z^2 f(0)\) is nonzero. By solving \(\partial_z f=0\) for \(z\) and Taylor expanding about its graph, then rescaling the transverse variable by the square root of the nonzero analytic quadratic factor, one obtains
\[
             f(y,z)=c+\tfrac12\lambda z^2+h(y),
                   \qquad \lambda\ne0,\quad h(y)=O(|y|^3).        \tag{LW5}
\]
The rescaling can keep the metric orthonormal at the origin and the same transverse plane. Tangent coordinates can subsequently be changed to any basis of that plane. The actual geodesic lies on \(z=0\) since \(df=0\) all along it.

Let \(V=\Gamma(f,\cdot)\), a derivation on the gradient algebra. It vanishes as a vector field at the chosen point. Its linear part is \(\lambda z\partial_z\) by (LW5), in particular it preserves the ideal of Taylor series of order at least \(k+1\), for any \(k\). On the finite algebra of Taylor jets through order \(k\), the induced linear map is triangular by ordinary total degree, with diagonal eigenvalues \(a\lambda\) on monomials with \(z\)-exponent \(a\). Let \(P_k\) be a real polynomial with \(P_k(0)=1\) and zeros of order greater than the dimension of the jet space at \(a\lambda,\ 1\le a\le k\). Evaluating it on \(V\) is legitimate inside \(\mathcal A\). If the results through a degree under consideration are zero in the lower degrees, their first nonzero homogeneous term must be independent of \(z\): the polynomial kills every generalized eigenspace except that for eigenvalue zero, whose first nonzero homogeneous terms are in the zero eigenspace of the linear part.

Suppose \(h\) has first nonzero degree \(k\ge3\). On \(z=0\), all components of \(V\) are \(O(|y|^{k-1})\), and the differential of \(V^l(f-c)\) vanishes at the origin for every \(l\ge0\), since \(V\) has order at least one and \(f-c\) starts in order two. For \(l\ge1\), \(V^l(f-c)\) restricted to \(z=0\) has order at least \(k+1\). To verify the extra order, note first that \(V(f-c)=|df|^2\) is \(O(|y|^{2k-2})\) on \(z=0\). For general \(l\), the degree-two part of \(V^{l-1}(f-c)\) is a multiple of \(z^2\), since this is true for \(f-c\) and the degree-two action uses only the linear part of \(V\). Its entire differential on \(z=0\) is therefore \(O(|y|^2)\), proving the assertion.

Consequently \(P_k(V)(f-c)\) restricted to \(z=0\) has first term \(h_k(y)\ne0\) of degree \(k\). By the zero generalized eigenspace argument this is its first homogeneous term in all variables. By (LW4) its restriction to the tangent plane must be a multiple of the \(k\)-th power of the radial coordinate. However \(P_k(V)(f-c)\) vanishes identically on the original geodesic, since \(V=0\) and \(f=c\) along it. The pure radial coefficient must vanish as well, a contradiction. This proves \(h=0\) identically by analyticity.

Thus locally \(H=\{z=0\}\) is exactly the critical set of \(f\), with \(f=c\) on \(H\). Here \(V\) vanishes **everywhere** on \(H\). Every member \(g\in\mathcal A\) is constant on this local \(H\). Indeed every such \(g\) is constant along the original geodesic since this holds for the original eigenletters and their gradients vanish there. The same properties persist under multiplication and gradient pairings, by the product rule. If \(g|_H-g(0)\) had a first nonzero term of degree \(k\), the same argument with \(P_k(V)(g-g(0))\) would preserve that restriction exactly and give the same contradiction. Analyticity again excludes infinite-order exceptions. Finally \(\Gamma(g,g)\) has constant value zero on \(H\) by its value at the initial point. Thus \(dg=0\) everywhere on \(H\).

### The compact hypersurface and its topology

Choose \(f\) to be the first positive eigenfunction, changing its sign to make \(c>0\). A component of its critical set at value \(c\) containing the preceding chart is a closed embedded analytic hypersurface throughout. To justify continuation, let \(S\) be the maximal connected smooth hypersurface part obtained by continuation of the preceding graph inside that critical set. At any limit point of \(S\), the Hessian has rank one by continuity of its vanishing minors and its nonzero trace \(-\lambda_f c\). Solve again for the critical transverse derivative to obtain a connected analytic graph. All other defining equations for the critical set at \(c\) vanish on an open part of this graph where it meets \(S\) at a hypersurface point. By the analytic identity theorem they vanish on the whole local graph. Hence the limit point belongs to the continuation. This proves that \(S\) is closed, without boundary and compact. It contains the entire projected trajectory by connectedness of that trajectory and openness and closedness relative to the critical set. Every observed letter and its gradient satisfy the same identities on \(S\) by analytic continuation.

If \(S\) separated the original manifold, each complementary side has zero integral of \(f\). Indeed integrate \(Lf=\lambda_f f\) and use the vanishing normal derivative on \(S\). On each side there are positive values near \(S\), hence also strictly negative values. These are separated by \(S\) and give at least two negative nodal domains, as well as one positive domain. This is impossible for a first positive eigenfunction. For an elementary variational proof, take \(f\) restricted and extended by zero on two such negative domains. Each truncation lies in \(H^1\), and the energy equals \(\lambda_f\) times its squared norm by weak testing. A nonzero mean-zero linear combination still gives equality in the Rayleigh inequality for the first positive eigenvalue, so it would be an eigenfunction vanishing on an open set. Analyticity excludes this. One may use the two truncations \(\min(f,0)\) on the two sides directly, avoiding boundary questions at nodal singularities since both vanish on a collar of \(S\). Thus \(S\) is nonseparating. Connect the two ends of a short normal segment by a path in its connected complement. The closed loop crosses \(S\) once, giving a nonzero mod-two intersection and \(H^1(M;\mathbb F_2)\ne0\). For any two-sided \(S\) the signed intersection likewise gives a nonzero integral period class. This proves the claims of LW4. \(\square\)


## 7. Precise status in dimension four

The possible superlinear case is now exclusively normal Jordan type \((4,1,1)\), with a nonseparating common critical hypersurface as in LW4. Its genuine maximal power would be three on the full Jacobi space. No example or elimination of this configuration has been proved here. On every other orbit all data have power zero or one. In particular the linear upper bound holds without any immersion or formal-fiber hypothesis for these records on a simply connected four-manifold, including \(S^4\) and \(\mathbb{CP}^2\). This is a per-orbit bound. For a common constant on all trajectories see the additional uniform criterion [LQU](linear.md).
