# Recovering a closed Riemannian manifold from local commuting operators

**Scope.** A countable array of sites carries a finite family of commuting, bounded, finite-propagation observables and a positive operator. There is no map from sites to manifold points, no common geometric background and no time step to send to zero. This chapter gives necessary and sufficient conditions for a unitary duality of the *whole* unital multiplication algebra, its root state and its Laplacian. Continuous positions correspond to the joint spectrum of the local observables. The site-diagonal algebra is a different object. [The dimension theorem](duality_dimension.md) adds finite propagation of the Laplacian and measures its cost. [The examples](duality_curvature.md) include closed analytic four-manifolds which cannot have any such fully local dual of finite polynomial capacity.

## 1. Input and target

Let \(S\subset\mathbb R^n\) be nonempty, with pairwise separation at least \(a>0\), and let
\[
 \mathcal H=\bigoplus_{s\in S}H_s,\qquad 1\le \dim H_s<\infty .
\]
Take a unit vector \(\Omega\) supported at a root \(o\). A bounded operator has propagation at most \(J\) when its matrix block from \(H_s\) to \(H_t\) vanishes for \(|s-t|>J\). For an unbounded operator the condition also requires its domain to contain the finite-support vectors. The number \(a\) stays fixed. No upper bound on continuum lengths is imposed.

Suppose \(X_1,\ldots,X_m\) are commuting bounded self-adjoint operators of finite propagation, and \(\Omega\) is cyclic for their unital algebra. Equivalently one can give a finite-dimensional real space of commuting self-adjoint observables containing \(I\) and choose a basis modulo constants. All tests below are invariant under invertible affine changes of these coordinates. Suppose \(L\ge0\) is self-adjoint, \(L\Omega=0\), and every \(p(X)\Omega\) for a polynomial \(p\) belongs to its domain. The reconstruction does not yet require \(L\) to have finite propagation.

By a smooth dual we mean a connected closed Riemannian manifold \(M\) of positive dimension, with normalized Riemannian volume, and a unitary from \(\mathcal H\) onto \(L^2(M)\) taking \(\Omega\) to \(1\), \(L\) to \(\Delta_g=-\operatorname{div}_g\nabla_g\) with its full domain, and the observables to multiplication by smooth real functions forming an embedding of \(M\). No embedding, underlying point set, eigenbasis or matching is supplied. The embedding condition asks the observables to separate points and span cotangent spaces. Without it, a question about a factor or a singular image replaces the present one.

The joint spectral theorem gives a compact \(K\subset\mathbb R^m\), a probability \(\mu\) of full support on \(K\), and a canonical unitary taking \(p(X)\Omega\) to \(p|_K\). Equivalently the moments \(\langle\Omega,p(X)\Omega\rangle\) determine \(\mu\), since all coordinates are bounded. In particular this step involves no regularity premise on \(K\). Write \(x_i\) for its coordinates.

## 2. A criterion with no manifold hypothesis on the spectrum

The spectral-count argument below is an alternative proof of the project’s [earlier recognition theorem R](../dimensions_20261227/intrinsic_reverse.md) in a commuting finite-propagation representation. That theorem needs only a lower bound on rank and also derives positivity. Here an ordered-flow factorization gives a direct proof under constant rank. The additional polynomial-orbit condition (2) can replace the spectral count at small site capacity.

**Theorem UD1.** A smooth dual exists exactly when the following tests pass.

1. The kernel of \(L\) is one-dimensional. On the polynomial orbit all triple commutators \([[[L,X_i],X_j],X_k]\) vanish. The functions
   \[
       b_i=Lx_i,\qquad
       A_{ij}=-\tfrac12 [[L,X_i],X_j]1
   \]
   in the joint spectral representation have real smooth representatives on a neighborhood of \(K\). Here \(L\) has been transported to that representation. It occurs only once in each commutator, so the displayed domain assumption suffices.
2. On \(K\), the symmetric matrix \(A\) is nonnegative of one constant rank \(d>0\). With \(N_L(\lambda)=\operatorname{rank}{\bf1}_{[0,\lambda]}(L)\), possibly infinite, require
   \[
          \liminf_{\lambda\to\infty}
                   \lambda^{-d/2}N_L(\lambda)<\infty .                 \tag{1}
   \]
3. The first two tests force \(K\) to be a smooth embedded closed \(d\)-manifold with \(\operatorname{im} A(x)=T_xK\). Give it the unique metric \(g\) with \(g^{-1}(dx_i,dx_j)=A_{ij}\). Require \(\mu\) to be its normalized Riemannian volume.

Then \(K,g\) itself is the dual. The map from any dual to \(K\) by evaluating its recovered functions is an isometry. Once the operators are matched, the unitary on the cyclic orbit, hence on the entire Hilbert space, is forced. The dimension is the pointwise rank in test 2. Under the volume test the kernel condition is equivalent to connectedness.

The count in (1) is dispensable if
\[
   \dim\operatorname{span}\{p(X)\Omega:\deg p\le R\}
             =o(R^{d+1}).                                             \tag{2}
\]
In particular it is dispensable when the available site dimensions within distance \(R\) of the root sum to \(o(R^{d+1})\). Requiring (2) restricts the class. There are legitimate embedded smooth manifolds for which it fails.

**Necessity.** The positive Laplacian product rule gives the first commutator tests and the matrix of pairwise inner products of the gradients. Smooth functions on a compact embedded submanifold extend to an ambient neighborhood. The embedding gives rank \(d\). The counting bound follows from [Weyl's law, with the frequency squared as energy](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=15). Connectedness gives the simple kernel, and the volume condition is part of the target.

### From commutators to a local product measure

The vanishing triple commutators imply that each double commutator on the orbit is multiplication by its value on \(1\). Induction by the product rule gives
\[
             Lf=b_i\partial_i f-A_{ij}\partial_i\partial_j f,
   \qquad
   \Gamma(f,h)=\tfrac12(fLh+hLf-L(fh))
                    =A_{ij}\partial_i f\,\partial_j h                \tag{3}
\]
for real polynomials. Repeated indices are summed. The same formulas hold for ambient smooth functions on \(K\). Indeed one may multiply by a cutoff, convolve on a box with a Gaussian and take Taylor polynomials of the resulting entire function, approximating through two derivatives. Closedness of \(L\) gives the domain assertion and the formula. The right sides on \(K\) are independent of extensions, first almost everywhere and then everywhere by continuity and full support.

Symmetry and \(L1=0\) yield
\[
 \langle f,Lh\rangle=\int\Gamma(f,h)\,d\mu,\qquad
 \int Y_i f\,d\mu=\int b_i f\,d\mu,\qquad
             Y_i=\sum_j A_{ij}\partial_j.                              \tag{4}
\]
Take symmetric extensions of \(A\). Near a point choose \(d\) coordinates \(u\) on which a principal block \(A_{II}\) is invertible. Smooth linear combinations \(Z_1,\ldots,Z_d\) of the \(Y_i\), using \(A_{II}^{-1}\), satisfy
\[
       Z_j u_\ell=\delta_{j\ell},\qquad
       \int Z_j f\,d\mu=\int c_j f\,d\mu
\]
for compactly supported tests in this neighborhood. The \(c_j\) are smooth by (4) and the product rule. This does not require the \(Z_j\) to commute.

Start from the transverse coordinates \(z\) in the plane \(u=u_0\). Flow successively for times \(t_1,\ldots,t_d\) along \(Z_1,\ldots,Z_d\). On a small product box \(\Phi(t,z)\) is a smooth diffeomorphism onto its image, with \(u=u_0+t\). In these coordinates
\[
                  \Phi^*\mu=w(t,z)\,dt\,d\nu(z),                     \tag{5}
\]
where \(w\) is smooth and strictly positive and \(\nu\) is a positive measure in the transverse box. To see this, the last field is exactly \(\partial_{t_d}\). Its integration identity says that the distributional derivative of the measure in \(t_d\) is \(-c_d\) times the measure. Multiplying by \(\exp(\int_0^{t_d} c_d\,ds)\) makes that derivative zero. A distribution with zero derivative in one variable is constant there, as follows by integrating test functions of zero integral in that variable. Positivity therefore factors off ordinary Lebesgue measure. The remaining \(Z_j\) have no \(t_d\) component. Test against an approximate unit in \(t_d\) at zero to obtain their identities for the residual measure on that slice. At zero the integrating factor and its tangential restriction equal \(1\) as a function and \(0\) as a derivative. On the slice the penultimate field is \(\partial_{t_{d-1}}\). Induction proves (5). Shrink the box for fixed two-sided bounds on \(w\) and all needed bounded coefficients. The support in this box is the product of the \(t\)-box with \(\operatorname{supp}\nu\).

### Why the transverse measure must be locally finite in support

Suppose that arbitrarily many distinct points of \(\operatorname{supp}\nu\) lie in the smaller transverse box. Choose \(M\) disjointly supported smooth functions \(\eta_j(z)\) there, each of nonzero \(L^2(\nu)\) norm. On a common smaller \(t\)-cube take test functions \(\eta_j(z)\psi(t)\). By (3)–(5) and boundedness of the coordinate change their Rayleigh quotients are bounded above by
\[
  C\frac{\|\nabla\psi\|_2^2}{\|\psi\|_2^2}
        + C\frac{\|\nabla\eta_j\|_{L^2(\nu)}^2}
                   {\|\eta_j\|_{L^2(\nu)}^2}.                        \tag{6}
\]
The constant \(C\) is independent of \(M\) and the chosen bumps. Fix the bumps first. For every sufficiently large \(\lambda\) the second term is at most \(\lambda/2\) for every \(j\). Choose at least \(c\lambda^{d/2}\) disjoint translates of a fixed smooth bump at scale \(C_0/\sqrt{\lambda}\) inside the \(t\)-cube, with \(C_0\) sufficiently large for the first term. The resulting \(cM\lambda^{d/2}\) functions have disjoint supports, hence their entire span satisfies the same energy bound by (3)–(4). Spectral projection gives
\[
              N_L(\lambda)\ge cM\lambda^{d/2}.
\]
The onset may depend on \(M\) but \(c\) does not. This contradicts (1). The proof works even if the original horizontal fields did not form an involutive distribution.

Under (2) there is a separate argument. Infinitely many transverse points at \(t=0\) would give infinitely many values of at least one ambient coordinate \(v\) in addition to \(u\). If a polynomial \(P(u,v)\) vanishes on \(K\), select more transverse points with distinct \(v\) than its degree in \(v\). These values stay distinct for all \(t\) in a common open subbox. Thus every coefficient in \(v\) vanishes on an open \(u\)-set, and \(P=0\). The \(d+1\) coordinates would have independent monomials of degree at most \(R\), contradicting (2). Finite propagation puts each degree-\(R\) vector in the root ball of radius \(JR\), which proves the stated site variant.

### Metric, measure, and domains

The local transverse support is now finite. Isolating one slice at a time proves that \(K\) is a smooth embedded \(d\)-manifold without boundary, and (5) gives a smooth positive density. Equation (4) forces every \(Y_i\) to be tangent. In fact, for a smooth \(h\) vanishing on a local patch of \(K\), testing with \(hf\) there gives \(\int fY_i h\,d\mu=0\), so \(Y_i h=0\) on the patch. Rank now gives \(\operatorname{im}A=TK\), and symmetry and positivity give the unique smooth cometric by restriction of covectors. Equivalently \(g\) is the inverse of \(A\) on its image using the ambient Euclidean identification.

When test 3 holds, (4) is precisely the integration identity for the ordinary Laplace–Beltrami operator. All smooth functions belong to the domain, since they extend smoothly to a neighborhood of \(K\). Thus \(L\) agrees with \(\Delta_g\) on all smooth functions. The [complete smooth Laplace eigenbasis on a closed manifold](https://canzani.web.unc.edu/wp-content/uploads/sites/12623/2018/07/Spectral-Geometry-Laval-minicourse.pdf#page=30) fixes the self-adjoint operator and its domain. Hence \(L=\Delta_g\) and the kernel condition gives connectedness. This proves UD1.

An equivalent final test, after the smoothness conclusion, is \(b_i=-\operatorname{div}_gY_i\) for every \(i\). Indeed (4) then implies the positive density of \(\mu\) relative to Riemannian volume has derivative zero along all the \(Y_i\). Each connected component has constant density ratio. Smooth indicators of the components belong to the kernel by (3) or (4), so the simple kernel and normalization finish the argument.

## 3. Consequences and boundary of the duality

* Multiplication by all continuous functions is recovered as the norm closure of the unital algebra of the \(X_i\), and all bounded measurable multipliers by its weak closure. Smooth functions are also recovered as \(\bigcap_{j\ge1}\operatorname{Dom}(1+L)^j\) by elliptic regularity. All complete spectral cutoffs, all products and all functional calculi are intertwined. Finite root moments alone need not achieve this. One can take an arbitrary fixed low-energy cutoff after the reconstruction.
* With one-dimensional sites the diagonal algebra on the array has minimal projections, while multiplication on a positive-dimensional smooth manifold with positive smooth density has none. Therefore no unitary also identifies these two position algebras. The local commuting operators are a specified microscopic structure, with generally off-diagonal entries. Preserving them enforces a genuine exchange of position observables. The duality does not preserve the separate freedom to choose a site basis, placement or jump constant.
* Rank alone does not force the dimension conclusion. On the usual two-torus take \(L=-(\partial_1+\alpha\partial_2)^2\) with \(\alpha\) irrational, the usual trigonometric embedding and Haar probability. In the integer Fourier basis the coordinates have propagation one, the root is cyclic and \(L\) is diagonal with simple kernel. The commutator matrix has rank one. Nevertheless every positive energy interval starting at zero contains infinitely many frequencies, by the density of the irrational rotation. Condition (1) fails and the joint spectrum is two-dimensional.
* The polynomial diffusion literature, for example [Bakry, Orevkov and Zani](https://arxiv.org/abs/1309.5632), studies orthogonal polynomial eigenbases and a cometric on a domain. Here the support, its smoothness and dimension are part of the conclusion, and a polynomial eigenbasis is unnecessary. The local product argument also removes the initial smooth image assumption of [the earlier partial-product criterion](../intrinsic_moments_20261216/intrinsic_geometry.md) in this different, full-algebra setting. No priority claim is intended.
