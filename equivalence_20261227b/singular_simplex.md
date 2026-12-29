# A nonproduct simplex record with two independent dimension tests

Fix one positive step \(\tau\), and require a complete first band, including the unit, with one argument per instant and strictly positive integer gaps. The record below has regular differential rank \(s\ge2\). Its reached measure has faces and corners, and the mixed gradients do not vanish. Its minimum separated Euclidean placement dimension is always \(s+1\). Its minimum smooth dimension can be larger by an arbitrarily large amount. The complete low-band condition has a topological consequence even after all the corner ranks have been satisfied.

## The record and the results

Let \(p_0,\ldots,p_s>0\) be real, \(N=\sum_i p_i,\ A=N/2,\ \mu_i=p_i/N\), and \(\kappa>0\). On the closed simplex
\[
               \mathcal S=\{X_i\ge0,\ \sum_{i=0}^s X_i=1\}
\]
take Dirichlet probability with parameters \(p_i/2\), hence density proportional to \(\prod_i X_i^{p_i/2-1}\) in any \(s\) barycentric coordinates. Put \(\lambda=\kappa A\). The nonnegative generator on polynomials is
\[
   H=\lambda\sum_i (X_i-\mu_i)\partial_i
      -\kappa\sum_{i,j}(X_i\delta_{ij}-X_iX_j)\partial_i\partial_j .
                                                               \tag{1}
\]
All sums can be taken over the \(s+1\) coordinates, since the expression restricts independently of extension off their affine hyperplane. The band is all affine functions, with complete cutoff \(\Lambda=\lambda\). Use \(K=\exp(-\tau H)\) and ordinary multiplication to define the stationary words. The use of coordinates specifies a family of records. Their recognition from intrinsic tensors is proved below.

**Theorem DS.** For these records the following hold.

1. A reversible positive semidefinite stochastic model matching the complete band and all positive-gap words exists at any fixed spacing \(a>0\) on the entire \(a\mathbb Z^n\), with bounded jumps and all nearest-neighbor pairs, exactly for \(n\ge s+1\). The obstruction holds on every separated subset. A uniform support growth envelope \(O((1+R)^s L(1+R))\), considered separately from Euclidean placement, is possible exactly when \(\sum_{j\ge0}1/L(2^j)<\infty\) for finite nondecreasing \(L\ge1\).
2. A closed connected unweighted smooth model exists in some dimension exactly when every \(p_i\) is integral. Every larger dimension than a realizable one works. For **dimension four** the exact list up to permutation is
   \[
             s=2,\qquad (1,1,1),\quad(1,1,2),\quad
                         (1,2,2),\quad(2,2,2).
   \]
   Their least smooth dimensions are respectively \(3,4,4,4\). Thus the last three have the sharp pair \((n_{\min},d_{\min})=(3,4)\).
3. For integer parameters let \(l=\#\{i:p_i=1\}\). If \(l>0\) the following is the full classification.

   | Condition | Least smooth dimension |
   |---|---|
   | \(l=1\) | \(N-1\) |
   | \(l=2\) | \(N\) |
   | \(l=3,\ s=2\) | \(N=3\) |
   | \(l\ge3,\ s\ge3\) | \(N+1\) |

   If \(l=0\), then \(N-\min p_i\le d_{\min}\le N-c\) for each \(c\in\{1,2,4\}\) dividing every \(p_i\). The stronger [periodicity theorem DSP](singular_period.md) gives \(d_{\min}=N-\gcd(4,p_0,\ldots,p_s)\) except for the octonionic triple \(888\), where the minimum is 16, and equal triples \((m,m,m)\) with \(16\mid m\). The latter have an exact [sphere-bundle criterion](singular_triangle.md) but no general numerical minimum here.
4. In the family, the restricted step and the third tensor already recover all parameters up to permutation. For an unrestricted smooth competitor, those data together with **two quartic forms** at gaps 1 and 2 force the complete stationary law. Thus all smooth dimension conclusions apply to this finite protocol as well. An arbitrary discrete input agreeing on the finite protocol can still disagree at longer lengths.

Part 1 and the intrinsic finite test are proved here. Parts 2 and 3 are proved in [the smooth proof](singular_smooth.md). In particular no manifold or pointwise correspondence has to be supplied to the dimension test.

## The polynomial step

Write \(F_m\) for polynomials of degree at most \(m\) and \(H_m=F_m\ominus F_{m-1}\), including \(H_0=\mathbb R1\). The symbol \(H_m\) denotes a space, while \(H\) in (1) is an operator. On independent coordinates the matrix \(a_{ij}=X_i\delta_{ij}-X_iX_j\) is nonnegative, by the variance identity on \(s+1\) entries with the missing entry zero. For density \(\rho\), direct differentiation gives
\[
             \rho^{-1}\sum_i\partial_i(\rho a_{ij})
                         =p_j/2-A X_j .
\]
Thus (1) is in symmetric divergence form. Flux terms vanish at the boundary. For example truncate by \(X_i\ge\epsilon\) in every barycentric coordinate. The outward conormal row of \(a\) at \(X_i=\epsilon\) is \(O(\epsilon)\), including the dependent coordinate by summation. Integrating the other factors of \(\rho\) over that truncated face is bounded by the full rescaled beta integral. Consequently the flux against any two fixed polynomials is \(O(\epsilon^{p_i/2})\). This proves symmetry and nonnegativity.

The leading homogeneous part at degree \(m\) gives
\[
        H|_{H_m}=E_m I,\qquad E_m=m\lambda+\kappa m(m-1),
           \qquad \dim H_m={m+s-1\choose s-1}.                    \tag{2}
\]
Indeed \((H-E_m)F_m\subset F_{m-1}\) and symmetry makes the orthogonal difference invariant. Polynomial density gives a unique self-adjoint closure by the complete orthogonal eigenbasis. Multiplication by an affine letter changes degree by at most one, by orthogonality. The spaces \(F_m\) are exactly generated from 1 by at most \(m\) letters with positive waits, since \(K\) acts invertibly on each \(F_j\). All polynomial vectors are therefore reached.

For every \(t>0\) the eigenbasis expansion yields a continuous strictly positive heat kernel. Here are details for arbitrary positive parameters, including the nonintegral ones. On a fixed interior coordinate cube the density is bounded below. Expand a unit polynomial of degree \(m\) in tensor Legendre polynomials on that cube. Its expansion coefficients are bounded by a common constant. On every fixed complex polydisk each normalized tensor polynomial of degree at most \(m\) is bounded by \(C\exp(Cm)\) by the three-term scalar recurrence and the normalization of order \(\sqrt{j+1}\) in each degree \(j\). There are \(O((1+m)^s)\) terms. Thus the heat expansion is entire in the two sets of independent coordinates and
\[
                  \sum_j e^{-t E_{\deg\phi_j}}\|\phi_j\|_\infty^2<\infty
                                                               \tag{3}
\]
for any orthonormal basis chosen by degrees.

At a minimum of a polynomial on the simplex, the second derivative matrix restricted to its smallest face is nonnegative. The covariance matrix \(a\) has range tangent to that face, and the drift of \(-H\) points toward the interior point \(\mu\). Thus \(-H\) applied there is nonnegative. For a nonnegative polynomial initial condition, add \(\epsilon(1+t)\) to the finite polynomial heat solution and exclude a first zero. This proves positivity preservation. Approximation by squares of polynomials, kernel continuity and full support give pointwise nonnegativity of the kernel. For any \(X,Y\), both half-time rows are real analytic and of integral one. Their positive sets in the interior are dense and open, with nonempty open intersection. Composition gives strict positivity at \((X,Y)\), including for boundary arguments. Compactness supplies a uniform positive minimum at fixed \(t\).

## Lattice necessity and construction

Theorem [SF](singular_filter.md) applies with \(Q_m=\tau E_m\) and \(r=s\). Its descending condition is simply \(F_1 F_{m-1}\) spanning \(F_m\), and the word-rank condition follows by the leading-polynomial argument there. It yields the lower bounds in part 1.

For the upper construction one needs labels for the entire orthonormal basis, including multiplicity within (2). Split the last coordinate \(t=X_s\) from the normalized remainder \(Y_i=X_i/(1-t)\), \(i<s\). By the density formula, \(t\) has a beta law, written \(\nu\), independent of the lower simplex tuple \(Y\) with the remaining parameters. For a normalized lower polynomial \(P_\alpha\) of exact orthogonal degree \(h\), take
\[
          (1-t)^h P_\alpha(Y)\,R_{h,j}(t),\qquad j\ge0,
\]
where \(R_{h,j}\) is a degree-\(j\) orthonormal polynomial for \((1-t)^{2h}d\nu(t)\). The result is a polynomial in \(X\) of degree at most \(h+j\). Orthogonality follows first from \(Y\), then from \(t\). Counting up to any total degree gives exactly \(\dim F_m\), by induction from the one-dimensional beta basis. Hence each member has exact orthogonal degree \(h+j\).

Label by the \(s\) successive total degrees in the recursive construction, including the final \(h+j\). The labels have multiplicity one. In a triple product with an observed polynomial of degree at most \(b\), the top two unobserved degrees differ by at most \(b\). If all three factors are basis elements, the integral splits into the lower triple and a scalar integral, so the same assertion holds recursively for every lower label. Expansion handles an arbitrary observed polynomial. Thus label change is at most \(b\) in sup norm, in particular at most 1 for the affine band.

These are the inputs to [Theorem D](../dimensions_20261227/duality_max.md). Its spatial construction, conditional cubature and entrywise positivity proof use compactness of the value space and continuity of finitely many active functions, the kernel minimum, (3), the spectral cutoff and the label bound. All were verified above. The same inputs give the general envelope construction via [Theorem P, spatial and arbitrary-time sections](../dimensions_20261227/intrinsic_plane.md), which uses the real conditional construction of D. No additional smoothness on the boundary of the simplex is required. The argument also gives the sharp placement threshold for any larger finite complete polynomial band, since the affine subrecord remains. The smooth conclusions of part 3 concern the specified first band.

## Recovering the simplex using the third tensor

Let \(V\) be the centered observed space, of dimension \(s\ge2\), with a common positive energy \(\lambda\), and put \(\eta=e^{-\tau\lambda}\). The ordered third word with all gaps one on \(V\), divided by \(\eta^2\), is the symmetric tensor denoted by \(\langle T(h,g),k\rangle\). In a smooth realization it is exactly the integral of the product, by self-adjointness. The tensor itself and the band inner product are intrinsic. On the model identify \(h\in V\) for calculation with the function
\[
              \sqrt{A+1}\sum_i h_i X_i,\qquad \sum_i\mu_i h_i=0.
\]
For integers \(b_i\ge0\), iterating the ordinary beta integral yields
\[
         \mathbb E\prod_i X_i^{b_i}
               =\frac{\prod_i(A\mu_i)_{b_i}}{(A)_{\sum b_i}},
\]
where the subscript is a rising factorial. Expansion gives
\[
 \langle h,g\rangle=\sum_i\mu_i h_i g_i,\qquad
 T(h,g)=c\big(hg-\langle h,g\rangle1\big),\qquad
                     c=\frac{2\sqrt{A+1}}{A+2},                 \tag{4}
\]
with coordinatewise product in the middle formula. Consequently
\[
     T(T(h,g),k)-T(h,T(g,k))
               =c^2\big(\langle g,k\rangle h-\langle h,g\rangle k\big).
                                                               \tag{5}
\]
Choose orthonormal \(h,k\) and set \(g=k\) to recover \(c^2\). The function \(2\sqrt{A+1}/(A+2)\) decreases strictly from 1 to 0 on \(A>0\). This recovers \(A\) uniquely and hence \(\kappa=\lambda/A\).

To reconstruct the individual masses from the tensors define the product on \(\mathbb R\oplus V\)
\[
         (a,h)(b,g)=(ab+\langle h,g\rangle,\,
                                   ag+bh+c^{-1}T(h,g)).         \tag{6}
\]
For recognition require a symmetric third tensor, (5) for all triples and \(0<c<1\). These conditions suffice to make (6) a unital commutative associative algebra with all multiplication maps self-adjoint in the direct-sum inner product. Associativity on three centered arguments is precisely (5) and symmetry of the scalar triple. Simultaneous diagonalization identifies the algebra with all of \(\mathbb R^{s+1}\) under coordinatewise multiplication. Indeed the regular representation is injective by the unit and the dimensions agree. Its primitive idempotents \(e_i\) are unique up to permutation and mutually orthogonal. Thus \(\mu_i=\langle e_i,1\rangle=\|e_i\|^2>0\) and \(\sum_i\mu_i=1\). This gives \(p_i=2A\mu_i\). The candidate barycentric coordinates as **affine band vectors** are
\[
                      X_i=\mu_i1+(e_i-\mu_i1)/\sqrt{A+1}.        \tag{7}
\]
No axes, ordering of faces or pointwise measurement rule on a discrete system enters this recovery.

## Two delayed quartics force the smooth completion on the observed algebra

For \(h\in V\), put \(a=\|h\|^2,\ b=T(h,h)\) and let \(C_4^h(n)\) be the fourth stationary word with all four factors \(h\) and all gaps \(n\). Test the two forms
\[
 \begin{aligned}
 W_n(h)&=\eta^{-2n} C_4^h(n)-a^2-\eta^n\|b\|^2,\qquad n=1,2,\\
 W_n(h)&=e^{-n\tau E}\,
         \frac{(4\lambda/3)a^2+(\lambda/3)\|b\|^2}{E-4\lambda/3},
                 \qquad E=2\lambda+2\kappa .                    \tag{8}
 \end{aligned}
\]
These are two polynomial identities on a finite-dimensional vector space, so they can be tested at finitely many arguments by polarization. They hold in the simplex model by (2) and the following energy identity.

In any smooth competitor write \(v=h^2-a-b\), using actual functions for the transported vectors. By the cubic information \(v\) is orthogonal to the constants and \(V\). Self-adjointness gives \(W_n=\langle v,K^n v\rangle\). Testing \(\Delta h=\lambda h\) against \(h^3\) yields \(\langle h^2,\Delta h^2\rangle=(4\lambda/3)\|h^2\|^2\), also valid by the same product rule in (1). Hence
\[
       \langle v,(\Delta-4\lambda/3)v\rangle
                    =(4\lambda/3)a^2+(\lambda/3)\|b\|^2 .
\]
For \(u=e^{-\tau(x-E)}\), \(c_0=4\lambda/3\), the supporting inequality of [Theorem F](../dimensions_20261227/intrinsic_finite.md) reads
\[
 (x-c_0)-[2(E-c_0)+\tau^{-1}]u+[E-c_0+\tau^{-1}]u^2
                    \ge (E-c_0+\tau^{-1})(1-u)^2 ,
\]
by \(-\log u\ge1-u\). Integration against the spectral measure of \(v\) gives zero on the left by (8). Therefore \(\Delta v=Ev\), including the case \(v=0\). Polarization gives the entire Laplacian of products in \(F_1F_1\), identical to that of the candidate model constructed from (4)–(7). In particular the product rule forces, pointwise,
\[
          \Delta X_i=\lambda(X_i-\mu_i),\qquad
          \langle dX_i,dX_j\rangle=
                      \kappa(X_i\delta_{ij}-X_iX_j).             \tag{9}
\]
The diagonal identity forces \(0\le X_i\le1\), and (7) gives sum one. The chain rule gives (1) on every polynomial. Integrating and using the strictly positive leading energy in (2) determines all moments inductively from the mass of the unit. The compact law is therefore exactly the Dirichlet law by polynomial density. Every finite word, even with coincident factors on the smooth side, is computed by (1) on finite polynomial spaces. This proves part 4.

To decide the entire positive-gap comparison for an independently given chain, one must still compare the recovered polynomial words with the actual longer words, or equivalently check the isometry on their reached spaces. For example, choose positive cubature on \(\mathcal S\) exact through degree five by taking a convex decomposition of its finite monomial moment vector. For orthonormal polynomials through degree two, define a transition on the nodes \(x,y\) with positive weights \(w_y\) by
\[
      P(x,y)=w_y\sum_{j:\deg\phi_j\le2}
                 e^{-\tau E_{\deg\phi_j}}\phi_j(x)\phi_j(y).
\]
At a given \(\tau\), choose \(\kappa\) sufficiently large to ensure strict positivity on the finite set. Cubature gives orthonormality, so the transition is reversible, stochastic, positive semidefinite and has the complete first band. Its compressed products through degree two agree exactly by degree-five cubature. Every affine word of length at most five, at positive gaps, stays within these degrees on a path from 1 back to 1, since degrees change by at most one. A sixth word in any fixed nonconstant affine letter at unit gaps has an additional strictly positive contribution in the simplex from the path \(0,1,2,3,2,1,0\). The all-raising polynomial has nonzero top degree and the descent is its adjoint. The node system has no such path through a nonzero heat channel. This identifies the precise limitation of the finite recognition test.
