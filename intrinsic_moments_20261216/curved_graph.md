# An intrinsically selected curved four-dimensional band on 1,200 sites

## The result

**Theorem C1.** A finite symmetric stochastic matrix constructed below from \(\mathrm{SL}_2(\mathbb F_5)\), a ten-cycle and two algebraic holding parameters has a 26-dimensional spectral subspace for eigenvalues at least \(7/10\). With uniform probability, the following data on that **whole** spectral subspace are equivalent to those on the whole corresponding heat cutoff of a product of a round three-sphere and a round circle:

- the constant, the second and fourth norms on every vector, and the polarized product Gram tensor,
- the restricted transition matrix and every one of its integer powers,
- the products that remain in the band, and projection of every pair product onto the band.

Among closed connected four-dimensional Riemannian manifolds with normalized volume and a fixed heat time, these data determine the product up to isometry. Among arbitrary dimensions they determine it as a Riemannian quotient. In particular they force dimension at least four. The continuous product has nonzero sectional curvature on planes tangent to the sphere and zero curvature on mixed planes.

The microscopic input uses only a group, a conjugacy class, a cycle and two specified stay probabilities. There is no embedded sphere or point correspondence in the input. The two probabilities are tuned to two spectral identities. This is an explicit sufficient construction, not a generic assertion about finite groups. We give a finite arithmetic certificate in [curved_graph_checks.py](curved_graph_checks.py), with the proof of why its checked identities suffice.

## 1. The graph and its calibration

Let \(G=\mathrm{SL}_2(\mathbb F_5)\), \(S\) the conjugacy class of \(\left(\begin{smallmatrix}4&1\\0&4\end{smallmatrix}\right)\), and \(A\) adjacency by right multiplication by the elements of \(S\). The class has 12 elements, is inverse closed, and \(G\) has 120 elements. Let \(C\) denote the neighbor average on \(\mathbb Z/10\). Put
\[
 x=(1+\sqrt5)/4,\qquad y=(1+\sqrt5)/6,\qquad v=(\sqrt5-1)/4,
 \qquad l(t,z)=1-t(1-z).
\]
Select the least real roots \(p\in(616/1000,617/1000)\) and \(q\in(348/1000,349/1000)\) of the equations
\[
 l(p,y)^3=l(p,x)^8,\qquad l(q,v)=l(q,x)^4 .
\]
Each left side minus right side changes from positive to negative at the stated rational endpoints. These exact signs in \(\mathbb Q(\sqrt5)\) are part of the certificate. The least-root convention just makes the input unambiguous. Every root in the indicated intervals works.

On \(X=G\times\mathbb Z/10\) take the transition
\[
 P=((1-p)I+pA/12)\otimes((1-q)I+q C).
\]
The elementary length of each edge of the separate factor graphs can be any fixed \(a>0\). A simultaneous transition moves by at most \(2a\) in the Cartesian graph distance. The matrix is symmetric and stochastic. Observe its complete spectral space for eigenvalues \(\ge7/10\). No projection is specified separately.

Write \(u=l(p,x),\,w=l(q,x)\). For one fixed heat time \(\tau>0\) define
\[
 R^2=\frac{3\tau}{-\log u},\qquad r^2=\frac{\tau}{-\log w}.
\]
The target will be \(Z=S^3_R\times S^1_r\) with its product metric. The transition by itself gives \(\tau/R^2\) and \(\tau/r^2\), so an absolute metric requires specifying \(\tau\). This length calibration is independent of the graph spacing. For example \(\tau=100a^2\) is one possible calibration, not a scale relation derived from the group. The example gives a low spectral restriction and does not assert a large intrinsic graph diameter compared with \(a\).

## 2. Finite algebraic proof of the spherical factor

We include all the arithmetic tests required in this proof. Let
\[
 \mathcal E=(12,\ 3+3\sqrt5,\ 2+2\sqrt5,\ 3,\ 0,\ -2,\ -3,\
                      3-3\sqrt5,\ 2-2\sqrt5).
\]
The following finite identities can be checked by the accompanying 120-entry recursions. They are equalities over \(\mathbb Q(\sqrt5)\). They do not require floating point eigenvalue estimates or a preexisting geometric model for \(G\).

1. The polynomial \(\prod_{s\in\mathcal E}(A-sI)\) vanishes. The projectors \(P_s=\prod_{t\ne s}(A-tI)/(s-t)\), with \(t\in\mathcal E\), have ranks \(1,4,9,16,25,36,16,4,9\), respectively.
2. Set \(P_1'=P_{3+3\sqrt5}\), \(P_2'=P_{2+2\sqrt5}\), and \(D=30P_1'\). Then \(D_{gg}=1\) and
   \[
     120(P_2')_{gh}=3(4D_{gh}^2-1).
   \]
3. For each \(1\le j\le8\), the row mean of the entrywise \(j\)-th powers of \(D\) is zero for odd \(j\), and \((j-1)!!/[4\cdot6\cdots(4+j-2)]\) for even \(j\).

For clarity, the exhaustive verification consists of these instructions. Enumerate the \(5^4\) possible matrices, keep determinant 1 modulo 5, form the set of conjugates by them, and start with the indicator of the identity. To apply \(A-tI\) to a row function \(h\), replace its entry at \(g\) by \(\sum_{s\in S}h(gs)-t h(g)\). The full product gives the zero row. Omitting one factor and dividing by its interpolation denominator gives the row of that projector. Multiply its identity entry by 120 for the rank. Left translations commute with the adjacency, so one row verifies all rows and the trace formula. The remaining checks compare the second row formula pointwise and take eight rational means. All checks are implemented using pairs of fractions. This is a finite computer-assisted part of the proof.

**Derivation of the coordinates.** Choose any real orthonormal basis \(h_1,\ldots,h_4\) of the first four-dimensional eigenspace in probability normalization, and put \(\xi(g)=\tfrac12(h_1(g),\ldots,h_4(g))\). The coordinate Gram matrix is \(D\), so \(\xi\) maps into the unit three-sphere. Choice of basis only rotates the result.

For \(j=1,\ldots,8\) let \(T_j\) and \(U_j\) be the averages of \(z^{\otimes j}\) under the recovered finite sample and under round sphere probability, respectively. With the Euclidean tensor inner product,
\[
 \|T_j\|^2=120^{-2}\sum_{g,h}D_{gh}^j,\qquad
 \langle T_j,U_j\rangle=\|U_j\|^2=m_j .
\]
Here \(m_j\) is the round moment of one coordinate, given by the numbers in check 3, by rotation invariance and the recurrence in [the sphere note](sphere.md). Check 3 proves \(\|T_j-U_j\|^2=0\). Hence **all** mixed moments through degree eight agree. It is unnecessary to guess the position of a single group element in space.

Finally the degree-two harmonic projector on the sphere in probability normalization has kernel \(3(4(z\cdot z')^2-1)\). For a direct proof, the centered symmetric tensors \(zz^T-I/4\) have inner product \((z\cdot z')^2-1/4\) and covariance \(1/12\) on trace-free symmetric matrices by the fourth moment formula. Evaluation is isometric on these harmonics. Check 2 identifies their image with the full nine-dimensional second eigenspace. Both their eigenvalue and their multiplication into the higher product space are now fixed.

**Context.** These finite identities reflect classical design geometry. The binary icosahedral connection with a regular 600-cell is described in [*Binary Icosahedral Group and 600-Cell*](https://www.mdpi.com/2073-8994/10/8/326), and the design property is discussed in [*Hybrid Spherical Designs*](https://link.springer.com/article/10.1007/s00454-026-00861-7). The finite proof above does not assume either identification.

## 3. Complete cutoff and exact moments

The cycle characters of absolute frequencies 0, 1 and 2 have neighbor-average eigenvalues \(1,x,v\). Their two forms agree with the circle band since \(10>8\). On the sphere factor the three highest adjacency averages are \(1,x,y\). After holding, the first positive levels of the two factors have multipliers \(u,w\). The second levels have multipliers \(u^{8/3}\) and \(w^4\) by calibration, exactly as required by \(j(j+2)/R^2\) and \(k^2/r^2\) for the heat operator.

The exact bounds checked at the rational endpoints are
\[
 .882<u<.883,\quad .715<u^{8/3}<.717,\quad
 .933<w<.934,\quad .758<w^4<.760 .
\]
All other spherical graph multipliers are positive and below .54, and the other cycle multipliers are positive and below .55. The corresponding higher continuum multipliers are at most \(u^5\) and \(w^9\), both below .70. Taking products, precisely the pairs \((j,|k|)\) with \(j+|k|\le2\) have multipliers at least .70 on both sides. For example the mixed pair \((1,1)\) is above .82, while \((2,1),(1,2)\) are below .67 and .68 respectively. The multiplicities sum to
\[
 1+4+2+9+2+8=26.
\]
No hidden low modes were discarded.

In the recovered sphere and circle coordinates this is exactly the restriction of all polynomials of total degree at most two in the two coordinate tuples. A product of four such vectors with any conjugations has degree at most eight on each factor. The spherical tensor computation and the ten-cycle character identity therefore give the two exact norms. The spectral calculation gives the exact restriction of \(P=e^{-\tau\Delta}\) under the equivalence, meaning equality on the two subspaces. Projections of pair products follow by pairing with one band vector and the constant. Arbitrary integer powers agree on the subspaces by invariance. At times other than integer multiples, positive real powers on the band agree by spectral calculus, with no assertion of entrywise positivity of a matrix extension.

## 4. Rigidity among smooth completions

**Proof of the final assertion of C1.** On the band, \(-\tau^{-1}\log P\) recovers the actual Laplacian in every smooth heat realization. Only six distinct retained positive multipliers are used, including 1. This is finite functional calculus, with no short-time inference. The simple constant fixes the unit. Normalize real orthonormal bases of the four- and two-dimensional first factor eigenspaces as above on the sphere and by \(1/\sqrt2\) on the circle. The multipliers and multiplicities distinguish these spaces. Products of the recovered coordinates \(p_1,\ldots,p_4\) and \(q_1,q_2\) lie in the band, and \(\sum p_i^2=\sum q_i^2=1\) pointwise in every smooth realization by the product Gram identities.

Write \(p,q\) for the resulting maps to unit coordinate spheres, on which we take metrics of radii \(R,r\). The actual coordinate eigenvalues are \(3/R^2,1/r^2\). The trace-free quadratic blocks have eigenvalues \(8/R^2,4/r^2\), and the mixed products have eigenvalue \(3/R^2+1/r^2\). The positive Laplacian product rule gives
\[
 \langle dp_i,dp_j\rangle=R^{-2}(\delta_{ij}-p_i p_j),\quad
 \langle dq_i,dq_j\rangle=r^{-2}(\delta_{ij}-q_i q_j),\quad
 \langle dp_i,dq_j\rangle=0 .
\]
Thus the simultaneous evaluation is a surjective Riemannian submersion onto \(S_R^3\times S_r^1\). The coordinate equations remove the vertical mean-curvature term as in [G1](intrinsic_geometry.md). Every smooth function of the base intertwines the full Laplacians. This forces dimension at least four.

In dimension four the map is a finite Riemannian cover. The universal cover is \(S_R^3\times\mathbb R\), with deck group generated by translation by \(2\pi r\) in the real coordinate. Every connected finite cover of degree \(k\) is thus the product with a circle of radius \(kr\). If \(k>1\), its first circle eigenvalue \(1/(kr)^2\) is smaller than either observed first eigenvalue, so it supplies an extra mode above the transition threshold. This contradicts completeness. Hence \(k=1\), proving uniqueness. A product with a sufficiently small extra factor still gives an indistinguishable higher-dimensional realization. \(\square\)

## 5. Why this does not contradict the graph-generator obstruction

For the spherical coordinate tuple and its pair products the Dirichlet identity in [sphere.md, Theorem 3](sphere.md) precludes a positive microscopic jump generator with the same compressed infinitesimal action. The present graph has a positive single-step transition. Its restricted logarithm is a nonnegative self-adjoint operator. Any extension agreeing with the indicated energies cannot have every off-diagonal jump rate nonnegative. In particular \(I-P\) is a positive graph Laplacian but has the wrong retained eigenvalues for the continuum generator. This separates two precisely stated equivalence problems at a fixed observation scale.

The graph can be used as a one-dimensional cell complex, or its two factors can be retained as a product structure. Extra connected finite factors with sufficiently small nonconstant multipliers leave this band intact. No general identification of microscopic \(n\) follows. All constants and spaces here are finite or fixed. The proof identifies a curved continuum by exact restricted data. It does not identify the full site algebra with the full continuum function algebra.

## 6. Fixed lengths and the scope of the curved example

The certificate checks a stronger fact about \(D\): its maximum off the diagonal is \(x=\cos(\pi/5)\), attained precisely for pairs whose difference belongs to the 12-element conjugacy class \(S\). Orthogonal recovery of the four first eigenfunctions therefore gives an injective map in the sphere factor, and its graph edges are exactly the nearest pairs at distance \(\pi R/5\). The cycle also has nearest distance \(\pi r/5\). The support of \(P\) consists of staying still, moving across such a factor edge, or moving across one of each at once. The angular separations arise from the recovered evaluations. No graph isometry with the whole geodesic space follows.

One can match a positive prescribed minimum separation \(a\) on the recovered point set by fixing \(\tau\) so that \(\pi\min(R,r)/5=a\). Then each radius is only a fixed multiple of this spacing. In particular the finite graph C1 gives a low spectral comparison and local neighbor correspondence, without an arbitrarily large ratio between its curvature radius and recovered nearest-site distance. Increasing \(\tau\) alone rescales both. In the flat examples the large wavelength to spacing ratio can be prescribed independently by a single finite choice of cycle length.

### A curved family with an independently selectable length ratio

If the microscopic requirement is a fixed minimum separation and a finite positive transition, but the transition need not be local or specified by a sparse graph, a different construction gives an exact quantitative hierarchy. It uses **subdivision of a finite design by rotations**, not a limit. It also illustrates the extra cost of choosing the dynamics from spectral projections.

Take the recovered 120-point set \(D_0\subset S^3\) from Section 2 and its sphere harmonics through degree two. Identify its ambient four-space with the quaternions by any orthonormal frame. Left multiplication by \(e^{i\alpha}\) is a rotation moving every point by angular distance \(|\alpha|\) for \(|\alpha|\le\pi\). Fix **one** integer \(N\ge2\), let \(\delta=\pi/(20N)\), and unite \(N\) rotated copies \(e^{ij\delta}D_0\) for \(j=0,\ldots,N-1\). Distinct points from the original design, even after these rotations, remain at distance at least \(\pi/5-(N-1)\delta>\delta\) by the triangle inequality. Each column from a single point has minimum distance \(\delta\). Thus the union has \(120N\) distinct points and exact minimum angular separation \(\delta\). Each copy has the same uniform moments through degree eight, hence so does their equally weighted union. Multiply by the ten-cycle. The resulting \(1200N\) labels remain separated, and all quadratic and quartic observations on the same 26 functions agree exactly.

Here is a precise choice of operator that uses this finite structure. Let \(E_{j,k}\) be the orthogonal spaces obtained by evaluating sphere harmonics of degree \(j\) and circle absolute frequencies \(k\) with \(j+k\le2\), and \(P_{j,k}\) their orthogonal projections. These can also be recovered by splitting coordinate polynomials on the two factors into successive orthogonal degree spaces. Take equal radii \(R=r=a/\delta\), so recovered minimum separation is exactly \(a\). Write
\[
 T=\sum_{j+k\le2}\exp\{-t[j(j+2)+k^2]/R^2\}\,P_{j,k}.
\]
In this equal-radius case the full continuum cutoff through \(8/R^2\) additionally contains \((1,2)\) with eigenvalue \(7/R^2\), so this 26-dimensional prescription by itself is only a selected invariant band. To obtain a **complete** cutoff while keeping the same number of functions, instead take
\[
 R=a/\delta,\quad r=R/\sqrt{2},\quad t=2R^2,\quad
 T_*=\sum_{j+k\le2}\exp\{-t[j(j+2)+2k^2]/R^2\}\,P_{j,k}.
\]
The shortest spherical distance remains \(a\) and the shortest circle distance exceeds it. The largest retained dimensionless eigenvalue is 8, the smallest omitted one is 10 from \((2,1)\), and the cutoff for the transition is \(e^{-16}\). The sum of the 25 nonconstant kernel terms in absolute value relative to uniform mass is bounded by \(25e^{-4}<1\): each projection has normalized diagonal equal to its dimension by rotation invariance on the continuum and exact sampling, and its kernel satisfies the Cauchy–Schwarz bound. Hence \(T_*\) is strictly positive, symmetric and stochastic. On the orthogonal complement it is zero. The entire corresponding heat cutoff matches exactly and the submersion and cover proof still applies, using the distinct first coordinate levels 3 and 2. The second-degree eigenvalues now coincide, which leaves all the needed product identities unchanged.

The radius to nearest-site ratio is the fixed number \(20N/\pi\), chosen in advance. The shortest retained wavelength is \(2\pi R/\sqrt8\). The finite set has clusters and need not be a spatially uniform mesh. The transition is dense and the construction deliberately uses the two coordinate degree structures. It is a realization from exact designs and projections. It does not have the independent sparse group transition of C1. The same rank and rigidity tests apply after forgetting the coordinates, so equivalence can be verified from the resulting matrix and its moments alone.

## 7. A sharp constraint on microscopic jump lengths at one heat time

This section extracts a scale from the comparison itself. It applies to any finite positive stochastic transition matching a spherical heat band through degree two, alone or as a retained factor of a larger space. Its conclusion concerns distances between the **recovered evaluations**. A claim for a separate graph metric needs a relation between that metric and the recovered distances.

**Theorem C2 (extremal jump bound).** Let \(p(y)\) be the recovered unit tuple for a round \(S_R^d\) with \(d\ge1\). Assume the band contains all \(p_i,p_i p_j\). Let \(P\) be any row-stochastic matrix with nonnegative entries acting exactly on these observables as heat at a fixed \(\tau>0\). Write
\[
 u=e^{-d\tau/R^2},\qquad v=e^{-2(d+1)\tau/R^2},\qquad
 b_d(u)=\frac{1-2u+(1+dv)/(d+1)}{1-u}.
\]
For every row \(y\), among the positive transitions that change \(p\), both of the following inequalities hold:
\[
 \min_{z:P_{yz}>0,\ p(z)\ne p(y)}(1-p(y)\cdot p(z))
 \ \le\ b_d(u)\ \le\
 \max_{z:P_{yz}>0}(1-p(y)\cdot p(z)).
\]
Equality on either side holds exactly when every jump changing the tuple has the same angular distance \(\arccos(1-b_d(u))\) in that row. Its conditional probability of moving, given the initial site, is then \((1-u)/b_d(u)\). In particular the greatest jump length in the recovered factor is at least \(R\arccos(1-b_d(u))\). If a positive minimum separation \(a\) is required between distinct factor values, then necessarily \(a\le R\arccos(1-b_d(u))\). These bounds hold for a single fixed observation time.

**Proof.** The retained identities give \(Pp_i=u p_i\) and
\[
 P(p_i p_j)=v p_i p_j+(1-v)\delta_{ij}/(d+1).
\]
For \(s=p(y)\cdot p(z)\) with \(z\) distributed according to row \(y\), they imply \(\mathbb E_y s=u\) and \(\mathbb E_y s^2=(1+dv)/(d+1)\). Therefore
\[
 b_d(u)=\frac{\mathbb E_y(1-s)^2}{\mathbb E_y(1-s)}.
\]
The denominator is positive and the quotient is a weighted mean of the strictly positive values of \(1-s\), with weights proportional to \(P_{yz}(1-s)\). This proves both inequalities and the equality test. In the equality case the common moving value times the probability of a change is \(1-u\). \(\square\)

**Exact attainment by C1.** In the three-sphere component of our graph every nontrivial edge has inner product \(x=(1+\sqrt5)/4\), and in the ten-cycle component the same holds. Thus \(b_3(u)=b_1(w)=1-x\), and the probabilities of changing the respective factors are precisely \(p\) and \(q\). The two algebraic calibrations from Section 1 are exactly the equality conditions for these prescribed neighbor angles. Among all positive transitions with these heat data the example simultaneously minimizes the greatest jump in each factor and attains the largest permitted minimum separation of distinct projected values. This does not assert optimality of maximum product distance or uniqueness of the transition probabilities among individual neighbors.

**Circle formula.** For \(d=1\), \(v=u^4\), giving \(b_1(u)=(1-u)(u^2+2u+3)/2\). Thus on a circle with specified radius a known elementary separation is tested directly against the one observed multiplier. The obstruction for a jump generator and the nonzero-time bounds for a positive transition are logically distinct.
