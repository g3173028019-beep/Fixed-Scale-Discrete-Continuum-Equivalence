# Subexponential growth forces analytic metric coefficients in observed coordinates

## 1. A test involving only smooth heat vectors

Let \(K=e^{-\tau\Delta}\) on a closed connected smooth Riemannian manifold of positive dimension \(d\). Take any real observed Laplace eigenfunctions \(f_1,\ldots,f_m\), including at least one nonconstant, and the unit. The reached smooth-side Hilbert space \(\mathcal H\) reduces the heat operator and the observed multipliers. We use one fixed \(\tau>0\). For an integer \(s\ge1\) define
\[
   \mathcal D_s=\{u\in K\mathcal H:
          f^\alpha u\in K\mathcal H\quad
                         (|\alpha|\le s)\},\qquad
   N_s={m+s\choose s}-1 .                                      \tag{HA1}
\]
Here \(\alpha\) runs over all nonnegative integer multi-indices of length \(m\). Different products may have different preimages. No uniform upper bound on their norms is assumed.

**Theorem HA.** Suppose a reversible atomic comparison with positive masses and bounded representatives reproduces the positive-gap records of all orders. The support graph can be arbitrary. If \(\dim\mathcal D_s=D<\infty\) for any one \(s\), then from each site \(x\)
\[
       |B_{D+j}(x)|\ \ge\ D+(1+1/N_s)^j\qquad(j\ge0).          \tag{HA2}
\]
Consequently if \(\liminf_k |B_k(x)|^{1/k}=1\) at even one site, every \(\mathcal D_s\) is infinite dimensional. This latter conclusion holds in particular at any finite Euclidean dimension with positive separation and bounded jumps.

Where \(d\) observed eigenfunctions give coordinates \(t=(f_{i_1},\ldots,f_{i_d})\), the existence of even one nonzero \(u\in\mathcal D_2\) forces the metric to be real analytic in those coordinates off the closed zero set of \(u\). This exceptional set has volume zero and is contained in a countable union of smooth hypersurface patches. Thus a single such chart whose nonanalytic locus has positive volume implies
\[
                       |B_j(x)|\ge(1+1/N_2)^j
                   \quad\text{at every site}.                   \tag{HA3}
\]
For (HA3) one may take just the \(d\) coordinate eigenfunctions in (HA1), so \(N_2=d(d+3)/2\). In dimension four the resulting explicit base is \(15/14\). A stronger test allows any nonanalytic locus which cannot lie in the indicated countable union of hypersurface patches.

The restriction to observed coordinates matters. Pulling back an analytic metric by a smooth change of chart can change the appearance of its coefficients. Analyticity in eigenfunction coordinates is a condition on the observed geometry itself. The conclusion makes no supposition about a generic metric, the distribution of its eigenvalues, the spectral width of products, or the sign of the hidden spectrum.


### Proof of the growth statement

Let \(U\) be the isometry on reached states and put \(h_y=U^*(\mathbf1_y/\pi_y)\), \(E_k=\operatorname{span}\{h_y:y\in B_k(x)\}\), \(d_k=\dim E_k\). The unit has pairing 1 with every row. The adjoints of the propagated identities give
\[
          W=K E_k\subset E_{k+1},\qquad f_i W\subset E_{k+1}
                                  \quad(1\le i\le m).            \tag{HA4}
\]
Assume all balls under consideration are finite. If a ball becomes infinite the bound there and at larger radii is immediate. By injectivity \(\dim W=d_k\). Write \(\delta_k=d_{k+1}-d_k\).

Order all nonconstant monomials of degree at most \(s\) by nondecreasing degree. Start with \(u\in W\), then require each monomial times \(u\) to belong to \(W\). At any one stage the monomial equals \(f_i\) times a previously imposed monomial or the unit. Its product with \(u\) therefore belongs to \(E_{k+1}\) by (HA4). Requiring its class in \(E_{k+1}/W\) to vanish costs at most \(\delta_k\) dimensions. The final subspace has dimension at least
\[
                           d_k-N_s\delta_k.                      \tag{HA5}
\]
It lies in \(\mathcal D_s\). In addition \(\delta_k\ge1\) for every finite step, since otherwise multiplication by a nonconstant \(f_i\) would preserve the nonzero finite-dimensional space \(W\). No such multiplication has an eigenvector, by the null volume of every level as in [Theorem L](lead_line.md). It follows that \(d_D\ge D+1\). The bound \(\delta_k\ge(d_k-D)/N_s\) now iterates to (HA2).

### Heat vectors have no flat zeros

For \(0\ne u=K h\), a zero of infinite order at a point \(z\) would make every spatial derivative of \(\Delta^j u\) vanish there for every \(j\), by locality. For each fixed derivative the corresponding evaluation of \(e^{-w\Delta}h\) is holomorphic on \({\rm Re}\,w>0\) by spectral calculus and elliptic estimates. Every derivative in \(w\) vanishes at \(\tau\), hence the evaluation vanishes for all positive \(w\). Removing the slowest exponential as \(w\) tends to positive infinity forces the lowest nonzero spectral component of \(h\) to have a flat zero at \(z\). Strong unique continuation for a single eigenfunction rules this out. This is the pointwise jet version of [CG](../dimensions_20261227/curvature_growth.md). At each zero of order \(l\), some derivative of order \(l-1\) vanishes with nonzero differential. The corresponding charts along the strata of fixed derivative and order cover the zero set by countably many hypersurface patches. In particular the complement is open, dense and conull.


## 2. Finite identities recovering the principal coefficients

Relabel the \(d\) coordinate functions \(t_i\) with energies \(\lambda_i\). On the coordinate chart the Laplacian is
\[
             L=-\sum_{i,j=1}^d a^{ij}\partial_i\partial_j+
                          \sum_{i=1}^d\lambda_i t_i\partial_i,
                   \qquad a^{ij}=\langle dt_i,dt_j\rangle .      \tag{HA6}
\]
Set \(Y=(u,t_i u,t_it_j u)_{i,j}\), and \(V_l=(L^l Y,L^{l+1}Y)\) for \(l\ge0\). The two halves overlap between successive levels. This avoids a derivative loss below. All entries of \(Y\) are heat vectors at the same time. Direct expansion gives
\[
    2a^{ij}u=t_i L(t_j u)+t_j L(t_i u)
                              -L(t_i t_j u)-t_it_j L u .         \tag{HA7}
\]
All coefficients \(a^{ij}\) are rational expressions in \(t,V_0\) with sole denominator \(2u\). Fix a relatively compact ball in the chart where \(|u|\) is bounded below. Constants may depend on this ball and on \(Y\). The principal matrix is uniformly positive definite.

Finite systems of nonlinear elliptic equations have classical analytic regularity results, for example [Morrey, Section 6.7](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf#page=139). The present tower has infinitely many members. The factorial weights below control the shift \(LV_l=V_{l+1}\) directly.

Write \(D^k\) for all ordered partial derivatives of order \(k\), taking the maximum in norms. On a fixed slightly smaller ball \(B\) write \(\delta(x)=\min(1,\operatorname{dist}(x,\partial B))\) and
\[
                     [v]_k=\sup_{x\in B}\delta(x)^k |D^kv(x)|.
\]
There are constants \(C_0,H\ge1\) with \([V_l]_0\le C_0 H^l l!\). Split the heat time in half, use the bound on \(t^l e^{-\tau t/2}\) for \(t\ge0\) and fixed smooth heat evaluation on the other half, including the one extra Laplacian in \(V_l\).


The only local elliptic estimate needed is
\[
         |Dv(x)|\le C\left(r^{-1}\|v\|_{\infty,B_r(x)}
                       +r\|Lv\|_{\infty,B_r(x)}\right).           \tag{HA8}
\]
Rescale and use the interior \(W^{2,p}\) estimate with \(p>d\), followed by Sobolev embedding into \(C^1\). The rescaled coefficients have common Lipschitz and ellipticity bounds and the drift is multiplied by \(r\). This is the usual interior estimate of Gilbarg and Trudinger, *Elliptic Partial Differential Equations of Second Order*, Theorem 9.11.

For positive constants \(M,A\) chosen below, the goal for \(k\ge1\) is
\[
                [V_l]_k\le M H^l A^{k-1}
                             \frac{(k+l)!}{(k+1)^2}.              \tag{HA9}
\]
Choose \(M,H\ge1\) large enough for order one for all \(l\) by heat smoothing. Increase \(M\) to control the coordinate functions in the same way. These constants are now fixed independently of \(A\).

If (HA9) holds through order \(k\), (HA7) gives
\[
            [a^{ij}]_s\le C_a A^{s-1}\frac{s!}{(s+1)^2}
                      \qquad(1\le s\le k).                      \tag{HA10}
\]
Here \(C_a\) can be fixed independently of \(k\) and of all sufficiently large \(A\). The weights in the Leibniz formula satisfy
\[
     \sum_{l=0}^j(l+1)^{-2}(j-l+1)^{-2}\le C_*(j+1)^{-2}
\]
by splitting at the midpoint. Each product with both derivatives of positive order saves a factor \(1/A\). To bound \(1/u\), differentiate \(u(1/u)=1\), isolating \(uD^j(1/u)\). After division by the lower bound on \(|u|\), the only endpoint term uses \(D^j u\) and the undifferentiated reciprocal. Choose a bound twice this size, then \(A\) large enough to absorb the internal sum into the remaining half, uniformly in \(j\). Induction and the finite products of (HA7) give (HA10). The same estimate holds for the drift.


### Closing the elliptic estimates

Let \(k\ge1\) and assume (HA9) up through order \(k\) for all \(l\). Apply (HA8) to \(D^k V_l\) with \(r=\epsilon\delta(x)/(k+1)\), \(0<\epsilon<1/4\). The ratios \((\delta(x)/\delta(y))^{k+2}\) are bounded by an absolute constant for \(y\in B_r(x)\). Multiply by \(\delta(x)^{k+1}\), use \(LV_l=V_{l+1}\) and expand the commutators. With \(a\) also denoting the list of coefficients and \(b\) the drift, the estimate is
\[
 \begin{split}
 [V_l]_{k+1}\le C\bigg(&\frac{k+1}{\epsilon}[V_l]_k+
             \frac{\epsilon}{k+1}[V_{l+1}]_k\\
    &+\frac{\epsilon}{k+1}\sum_{s=1}^k {k\choose s}
       \big([a]_s[V_l]_{k-s+2}+[b]_s[V_l]_{k-s+1}\big)\bigg).
 \end{split}                                                     \tag{HA11}
\]
The constant \(C\) does not depend on \(\epsilon,k,l,A\). In the second-order sum move the term \(s=1\) to the left at cost at most \(C\epsilon C_a[V_l]_{k+1}\). This is legitimate for each fixed \(k,l\) since that derivative is already bounded on the closure of \(B\), with no quantitative bound yet claimed.

Divide the remaining terms by the desired right side of (HA9) at \(k+1\). The first two terms cost at most \(C'(1/(\epsilon A)+\epsilon H/A)\). For the second-order sum \(s\ge2\) the powers of \(A\) cancel. The factorial estimate is
\[
     \frac{k!}{(k-s)!}\frac{(k-s+2+l)!}{(k+1+l)!}
               \le\frac{k!}{(k-s)!}\frac{(k-s+2)!}{(k+1)!}
               \le k+1 .
\]
The first inequality uses \(s\ge2\). It cancels the denominator \(k+1\) in (HA11), and the convolution of the remaining weights costs only a constant. The ratio from this sum is at most \(C'' C_a\epsilon\). The drift sum has only \(s=1\), of cost at most \(C''' C_a\epsilon/A\). Choose \(\epsilon\) small and then \(A\) large enough to make the total, including the absorption cost, strictly below one. This proves (HA9) by induction. At \(l=0\) the resulting factorial bounds imply analyticity of \(V_0\) on each smaller concentric ball by Taylor's theorem, and hence of the cometric by (HA7). Its inverse is analytic as well. This proves HA. \(\square\)

## 3. Detecting the obstruction intrinsically

The spaces \(\mathcal D_s\) use the recovered multiplication operators and the range of the prescribed step in the reached representation. They make sense independently of a geometric chart. If the observed eigenfunctions give local coordinates, their squared-gradient matrix is obtained by the double commutator
\[
           [[\Delta,M_{t_i}],M_{t_j}]=-2M_{a^{ij}}
\]
on smooth reached functions, where \(\Delta=-\tau^{-1}\log K\). Thus both the domain test and the coefficient restrictions originate in the observations. For an immersion a finite collection of these charts covers the manifold. On its conull open set the induced real analytic structures agree, since all the observed \(f_j\) there are ratios of analytic heat vectors \(f_j u\) and \(u\) by the same tower estimate. This conclusion is local and does not yet assert analyticity at common zeros of all available heat products.

If the chart is already analytic for the metric, condition (HA1) can still fail. Even if all smooth-side eigenfunction products have finite spectral support, the stronger operator growth obstruction of [the tilted homogeneous family](universal_max_axes.md) can exclude every finite dimension. HA is a necessary test and not a sufficiency assertion.
