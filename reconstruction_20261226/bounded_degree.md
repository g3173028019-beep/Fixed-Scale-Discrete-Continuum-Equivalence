# Bounded-degree realization for an arbitrary fixed smooth band

This note strengthens [Theorem L](local_realization.md) to spacing and jump radius both comparable to the square root of the prescribed time. It uses the separated cubature and local correction lemmas there, and extends the finite replacement argument in [the sphere construction, Sections AL3–AL4](atomic_local.md) to general manifolds. The essential additional step is compression of the continuous heat kernel onto **piecewise restrictions of the observed space**, using accurate local quadrature without assuming local exactness of arbitrary products.

## 1. Statement

**Theorem U.** Fix a smooth closed connected Riemannian manifold \(M\), \(\dim M=d\ge2\), probability volume \(\mu\), a finite complete Laplace band \(V\) through \(\Lambda>0\), and a finite list \(\mathcal A\) of extra smooth static functions to integrate exactly. Write \(D=\operatorname{diam}M\), \(\ell=\min(\sqrt{\tau},D)\) for a prescribed \(\tau>0\). One finite model exists with all these properties:

- Positive weights and a connected reversible stochastic matrix \(P\), positive semidefinite as an operator, with positive holding probabilities.
- Its entire spectral subspace for eigenvalues \(\ge e^{-\tau\Lambda}\) is isometric by evaluation to \(V\). Its action there is exactly \(e^{-\tau\Delta}\). All functions in \(\mathcal A\) integrate exactly, so one may preserve any fixed finite order of static moments.
- The sites are distinct points of \(M\), with minimum separation at least \(c\ell\), covering radius at most \(C\ell\), and weights between \(c(\ell/D)^d\) and \(C(\ell/D)^d\). Their number is comparable to \((D/\ell)^d\).
- Each row has at most \(C\) positive entries. Each jump has geodesic length at most \(C\ell\). Give each nonloop support edge length \(\ell\). The resulting path metric on the sites and the original geodesic distance there bound one another within constant factors.

Here \(c,C>0\) depend on the fixed manifold, band and finite list, and are independent of \(\tau\). A time step is chosen once. No assertion of uniformity over all smooth metrics or over unbounded cutoffs is needed. In dimension four, scaling the metric and the time by the same constant factor in squared-length units leaves the transition data unchanged. Equivalently one may keep \(\sqrt\tau=a>0\) fixed and choose a macroscopic copy of the manifold with an independently prescribed large diameter relative to \(a\).

This is an existence theorem for each specified target. The construction consults the continuum. It gives exact finite realizability with strong geometric constraints, without claiming identifiability of the target from its band. For independently specified discrete data, combine the comparison criterion in [D1](finite_certificate.md) with rigidity tests on the realized data. The independent 27-mode example is in [curved_local.md](curved_local.md).

### Uniform heat estimates

Use \(t=\tau/2\), \(l=\sqrt t\) in the small-time case. All constants below are allowed to depend on the fixed geometric data. Write \(p_t\) for the symmetric heat kernel relative to \(\mu\). We use, for \(t\) in a small fixed interval, the following two estimates:
\[
 \begin{split}
 p_t(x,y)&\le C l^{-d}\exp(-\operatorname{dist}(x,y)^2/(5l^2)),\\
 p_t(x,y)&= l^{-d}\exp(-\operatorname{dist}(x,y)^2/(4l^2))\,b_t(x,y)
       \quad(\operatorname{dist}(x,y)\le r_0),
 \end{split}
\]
where \(r_0>0\) is smaller than the injectivity radius, and \(b_t\) is bounded above and below by positive constants with uniformly bounded first spatial derivatives in that region. The second estimate follows from the local heat expansion and symmetry. For the first estimate outside that region use the uniform logarithmic estimate with error less than \(r_0^2/5\) in \(4t\log p_t\). See the precise sources in [the proof of L, Section 2](local_realization.md). The global bound with 5 in the denominator is useful for controlling the sum of all suppressed pairs. The proof compares it to the lower bound on a shorter radius.

## 2. Local norm estimates for a fixed spectral space

Use the jet order \(J\) for \(V\) from Theorem L. For a small ball centered at \(x\) and \(f\in V\), set \(T_r=\sum_{j=0}^J r^j |\nabla^j f(x)|\). The uniform nonvanishing of the first \(J\) jets of normalized elements gives \(T_r\ge c r^J\|f\|_2\). Taylor expansion in normal coordinates and equivalence of norms of polynomials on concentric fixed balls yield, for fixed \(0<\alpha<1\),
\[
 \sup_{B(x,r)} |f|+r\sup_{B(x,r)}|\nabla f|
 \ \le\ C_\alpha \sup_{B(x,\alpha r)}|f|
 \ \le\ C'_\alpha r^{-d/2}\|f\|_{L^2(B(x,\alpha r))}.         \tag{U1}
\]
Indeed on each rescaled ball the polynomial norms are comparable to \(T_r\), and the remainder and its first rescaled derivative have norm \(O(r^{J+1}\|f\|_2)\). At the center the symmetric normal-coordinate Taylor coefficients can be used for the jets, since their orders are bounded and the change between the two lists is uniformly triangular. For larger \(r\) through the diameter the estimate follows by compactness, the fixed small ball bound and finite dimensionality.

Choose a large fixed \(K>1\), to be specified later, and \(\delta=K^{-2}\). Set the cell size \(h=\delta l\). Take the Voronoi construction used to prove (L1), with integer order \(p\) to be fixed **before** choosing \(K\). Include \(\mathcal A\) and every pair product on \(V\) in its global exact list. The uncorrected weights were exact for coordinate Taylor polynomials through \(p-1\) independently on each cell. The final multiplicative weight correction was \(1+O(h^p)\). Thus on every cell \(\Omega\) of volume \(\asymp h^d\),
\[
 \left|\sum_{x_i\in\Omega}w_i f(x_i)g(x_i)-\int_\Omega fg\,d\mu\right|
   \le C h^{p-2J}\|f\|_{L^2(\Omega)}\|g\|_{L^2(\Omega)}
                \quad(f,g\in V).                              \tag{U2}
\]
To see this use the per-cell Taylor error \(C h^{d+p}\|fg\|_{C^p}\) and the same bound for the weight correction. Each factor has global \(C^p\) norm at most \(C_p\) times its global \(L^2\) norm and this in turn is at most \(Ch^{-d/2-J}\) times its local \(L^2\) norm by the inner ball. No assertion is made about uniform jet order of linear combinations of products. This is why the high-order local rule and low-order **global** exact correction are separated.

## 3. A spectral comparison before long edges are removed

Let \(U\) be the orthogonal sum of the restrictions of \(V\) to the cells, as functions in \(L^2(\mu)\) with jumps allowed at cell boundaries. Let \(J_h:U\to L^2(w)\) be point evaluation in the corresponding cell, and \(\Pi\) orthogonal projection onto \(U\). Put \(E=J_h\Pi\). From (U2) we obtain
\[
       \|J_h^*J_h-I_U\|\le C h^{p-2J}=:\eta,\qquad
       \|E\|\le\sqrt{1+\eta}.
\]
Every row of \(E\) is integration against a real function \(\kappa_i\) supported in the site's cell of diameter \(\le2h\). Its integral equals one since \(E1=1\), and \(\|\kappa_i\|_1\le C\) uniformly by (U1): the local evaluation norm is at most \(C h^{-d/2}\), and the cell has volume at most \(C h^d\). This uniform bound uses only the spectral space and cell shapes, independently of \(K\). Signed rows are allowed at this intermediate step.

Consider \(A_0=E H_t E^*\) on the sites and its real kernel
\[
        a_{ij}=\iint\kappa_i(x)p_t(x,y)\kappa_j(y)\,d\mu(x)d\mu(y),
        \qquad (A_0)_{ij}=a_{ij} w_j.
\]
This operator is positive semidefinite. If \(b=\dim V\), \(\lambda_+>\Lambda\) the first omitted eigenvalue, then
\[
 \lambda^\downarrow_{b+1}(A_0)\le(1+\eta)e^{-t\lambda_+},\qquad
 \|A_0\Phi-\Phi D_t\|_{L^2(w)}\le C\eta .
\]
The eigenvalue bound follows by discarding a rank-at-most-\(b\) term from the spectral expansion of \(H_t\). For the action bound, \(\Phi=J_h|_V\) in an orthonormal basis and \(E^*J_h f=f+O_{L^2}(\eta)\) on \(V\). As each mass is \(\ge c_p h^d\) the entrywise defect is \(O(h^{-d/2}\eta)\). The exact global Gram makes this defect satisfy the skew compatibility condition in L2.

We need the correction with radius comparable to \(l\); the naive sufficient estimate (L2) is inefficient when \(h/l\) is constant. Instead, the local inverses used in that proof are available directly from (U2). For a cutoff equal to one on the inner ball of radius \(l/40\), the complete cells inside the inner ball cover a concentric ball of radius \(l/80\) once \(K\) is large enough. Summing (U2) on them gives a lower bound \(c l^{d+2J}\) on the cutoff Gram matrix by local independence. This is the only use of (L2) in Lemma L2. Apply its remaining construction unchanged. The resulting correction is supported within distance \(l\), and its kernel is bounded by \(C l^{-B} h^{p-2J-d/2}\). Choose \(p>B+2J+d/2+6\) once and for all. Thus \(A=A_0+\text{correction}\) fixes constants, is self-adjoint, has exact prescribed band action and differs from \(A_0\) by \(O(l^6)\) in operator norm. All such bounds hold for each sufficiently small positive \(l\), with \(K\) fixed. In particular
\[
 \lambda^\downarrow_{b+1}(A)\le e^{-t\lambda_+}+O(l^6),\qquad
                     A\succeq-O(l^6)I.                         \tag{U3}
\]

## 4. Local positivity and exact removal of the tails

Our intermediate kernel can be signed far from the diagonal. For pairs of sites at distance \(s\le Kl\) it has, after correction, kernel \(\ge c l^{-d}\exp(-s^2/(4l^2))\). Indeed within the supports of the two rows the distance changes by at most \(4h\). The logarithm of the leading Gaussian changes by at most \(2K\delta+4\delta^2\), and the amplitude changes by \(O(h)\) relatively, uniformly on the fixed small normal neighborhood. Since \(\delta=K^{-2}\), this relative oscillation can be made less than \(1/(4\sup_i\|\kappa_i\|_1^2)\). The row integrals equal 1, so the double integral has the claimed lower bound by subtraction of the central value. The small additive correction lies within radius \(l\) where it cannot spoil this bound. At \(s>Kl\) the absolute kernel is at most \(C l^{-d}\exp(-s^2/(6l^2))\) by the global Gaussian bound and \(s-4h\ge s(1-4/K^3)\). The constants in these two estimates can be taken independently of large \(K\), once \(l\) is sufficiently small depending on \(K\).

Pass to the symmetric flows \(F^0_{ij}=w_i A_{ij}\). Let \(b=h^{2d}l^{-d}\). Every entry with \(s\le2Kl/3\) is at least \(c b\exp(-K^2/9)\), while every entry at \(s>Kl\) is bounded in absolute value by \(C b\exp(-s^2/(6l^2))\). For each pair \(i,j\) at distance \(s>Kl\), construct a signed symmetric replacement for its unit edge acting identically on \(\Phi\), as follows.

Take a geodesic midpoint \(o\). By (U1) and the fill distance, values at \(x_i,x_j\) on \(V\) are bounded by a constant times the maximum on all sites within \(s/8\) of \(o\). Indeed apply (U1) at \(o\) with inner ball \(s/16\), approximate its maximum point by a nearest site, and use the gradient bound on the larger ball. The error is \(O(h/s)\) times that inner maximum, which can be made uniformly \(<1/2\) times it by taking \(K\) large. The same assertion holds at every subsequent replacement distance \(s>2Kl/3\). Extend the two functionals from this finite evaluation subspace by the supremum-norm Hahn–Banach theorem. This gives signed vectors \(u,v\) supported on those sites with
\[
             u^T\Phi=e_i^T\Phi,\quad v^T\Phi=e_j^T\Phi,
             \qquad\|u\|_1+\|v\|_1\le C .
\]
Here \(e_i\) are point indicators. Writing \([u,v]=uv^T+vu^T\), replace \([e_i,e_j]\) by
\[
                 [e_i,v]+[u,e_j]-[u,v].
\]
The difference \([e_i-u,e_j-v]\) annihilates \(\Phi\). Every resulting edge has length at most \(5s/8\). Repeat on every generated pair longer than \(2Kl/3\), keeping diagonals. This is a finite recursion. At each level the absolute total coefficient increases by at most a fixed factor \(C\) independent of \(K,l\), so the final signed matrix \(H_{ij}\) satisfies
\[
 H_{ij}\Phi=[e_i,e_j]\Phi,\qquad
 \sum_{\alpha,\gamma}|(H_{ij})_{\alpha\gamma}|\le C (s/l)^a
\]
for a fixed finite exponent \(a\). Every affected site lies within \(Cs\) of both original endpoints by summing a geometric series. This argument is the general-manifold version of the finite interpolation move in [AL3](atomic_local.md).

Replace every original flow at distance \(>Kl\) by \(F^0_{ij}H_{ij}\), counting each unordered pair once. Call the new flow \(F\). Short pairs with distance in \((2Kl/3,Kl]\) were never changed. To bound the correction at one affected entry, group deleted edges by \(ul\le s<2ul\), \(u=2^j K,\ j\ge0\). Both endpoints lie in a ball of radius \(Cul\) about the affected entry, so at most \(C(u/\delta)^{2d}\) pairs can contribute by packing. The absolute change there is at most
\[
 Cb\delta^{-2d}\sum_{j\ge0} (2^j K)^{2d+a}
                       \exp\bigl(-(2^j K)^2/6\bigr).
\]
Relative to \(c b\exp(-K^2/9)\) this is bounded by a polynomial in \(K\) times \(e^{-K^2/18}\), since \(\delta=K^{-2}\). For any prescribed small \(\varepsilon>0\), fix \(K\) large enough to make that ratio less than \(\varepsilon\). This proves nonnegativity of every final flow including the holding entries. The exact identity \(F\Phi=F^0\Phi\) preserves the desired action and in particular row masses.

## 5. No unwanted spectral levels

Let \(Q=D_w^{-1}F\). The final signed corrections on short pairs cost at most an \(\varepsilon\) fraction of either of the short-pair forms with integrands \((f_i-f_j)^2\) and \((f_i+f_j)^2\). For the removed tails in the first form, join the endpoints along a minimizing geodesic, with consecutive steps of length at most \(Kl/3\) before rounding to nearest sites. All rounded steps are shorter than \(2Kl/3\), and there are at most \(C u\) of them on the dyadic shell \(u\). The squared endpoint difference is at most the path length in steps times the sum of the squared step differences. Even allowing repeated steps, the charge to any one short edge from a given path is at most \(C u^2\) times the absolute original flow. Both original endpoints must lie within \(Cul\) of that edge. The preceding shell estimate with \(a\) replaced by 2 shows that the total deleted contribution in absolute value is at most \(\varepsilon\) times the original short form after increasing \(K\). For the plus form, use \((f_i+f_j)^2\le2f_i^2+2f_j^2\) and charge to the positive diagonal entries \(F^0_{ii}, F^0_{jj}\) using the same estimate with exponent 0. This takes care of possible negative original tails as well.

For a symmetric row-mass preserving flow the forms with the two signs, divided by two, are the quadratic forms of \(I-A\) and \(I+A\), respectively, even if some individual entries were signed. The contribution of the original short pairs is at most \(1/(1-\varepsilon)\) times the original full form, since all nondeleted flows are nonnegative and the tails have just been controlled. It follows that simultaneously
\[
 I-Q \succeq (1-\eta_*) (I-A),\qquad
 I+Q \succeq (1-\eta_*) (I+A),\qquad
               \eta_*=\frac{2\varepsilon}{1-\varepsilon}.
\]
Take \(\varepsilon\) small enough that \((1-\eta_*)\lambda_+>\Lambda\) and \(\eta_*<1/4\). By (U3) and exact invariance of \(\Phi\), the largest eigenvalue of \(A\) on the complement is at most \(e^{-t\lambda_+}+O(l^6)\). Indeed this is strictly below every prescribed multiplier for small \(l\). On that complement,
\[
       I-Q\succeq (1-\eta_*) (1-e^{-t\lambda_+}-O(l^6)) I
                    \succ (1-e^{-t\Lambda})I .
\]
The final strict inequality holds throughout a positive interval by \(t=l^2\), the strict chosen gap and the elementary exponential Taylor bound. On the entire space \(I+Q\succeq(1-\eta_*)(1-O(l^6))I\), so every negative eigenvalue has magnitude less than \(1/2<e^{-t\Lambda}\) in this interval. Squaring gives \(P=Q^2\) with the exact complete band and positive semidefinite spectrum. Its range of jumps is at most \(2Kl\). It has positive entries for all pairs within \(2Kl/3\) by the diagonal and the short-edge positivity. The number of possible destinations is bounded by \(C(K/\delta)^d\), independent of \(t\).

The chosen spacing \(h=\delta l\) is comparable to \(\ell\) with a fixed possibly small constant. The covering and packing bounds follow from the net. The support graph metric bounds follow by rounding a geodesic as above in one direction and bounding the length of each jump in the other, using minimum separation to absorb a single extra step. This proves the theorem for \(0<\tau\le\tau_0\).

## 6. All larger steps and scope

For \(\tau\ge\tau_0\) a single set of sites suffices. The heat kernel for those times is bounded below by the positive minimum of \(p_{\tau_0}\) by the semigroup property. Choose a single finite spectral cutoff containing \(V\) such that the diagonal kernel tail at \(\tau_0\) is smaller than this minimum. The tail at every later time is bounded by the same number, also off the diagonal by Cauchy–Schwarz. Truncating at the chosen finite level gives a strictly positive finite-rank kernel for every such step, with exact action on \(V\). Integrate all products of the finitely many eigenfunctions and the fixed list \(\mathcal A\) by one positive cubature, as in [Lemma B](time_moments.md). Taking the larger cutoff to contain at least two independent functions ensures at least two sites. Their separation and weights are positive. The full graph has bounded size independent of these later times, and \(\ell\) lies between two fixed positive bounds. After enlarging the constants, all claims follow.

The proof uses no neighborhood hypothesis on eigenfunction products except that the **space to be propagated** is a fixed spectral subspace. If every half word up to \(r\) factors has finite spectral support in the sense of [Theorem B](time_moments.md), choose a full larger finite spectral band containing those finitely many reached eigencomponents. Include the finite list of required products and, when needed, the central trilinear forms. The same construction now handles all waits for \(2r\) or \(2r+1\) insertions on the original band. One may choose the larger band independently of the positive heat step since spectral projections of polynomials in the heat operator isolate the same finite eigenspaces for every such step.

The appearance of \(t\) in estimates on a positive interval quantifies a family of individually exact constructions. It does not require taking a limit of the site set, assigning length zero, or defining a comparison by convergence. No near-optimal constants for the vertex degrees are asserted.
