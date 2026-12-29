# A multiscale lower bound on heat-time spread

In dimension \(m=3d+1\), no local polynomial system with the exact reversible letter equations can have a bounded number of sublinear **time intervals** per site. All transverse coefficients, including their angular and central support, are unrestricted. This is a one-coordinate conclusion with constants at every resolution. It follows by grouping many initial times in a single matrix current in [TG](focus_torus_geometry.md).

## 1. Polynomial rows

Use the setting of [VC](focus_torus_currents.md), with \(\mathcal A\) the twisted Laurent algebra on the labels \(g=(b,v,w)\), \(U=A_{1,0,0}\), and \(b\) the heat-time exponent. The scalar field is \(\mathbb C\) or a complex ultrapower with its conjugation and positive real order. Let \(P\) be a real reversible transition with positive masses \(\pi\) and degree at most \(\Delta\). The local Laurent polynomials \(u_y\) satisfy
\[
               U u_y=\sum_z P(y,z)u_z,\qquad
               A_{s_\nu}u_y\in
                      \operatorname{span}\{u_z:z\in B_1(y)\}.
                        \tag{FT1}
\]
Only a ball of radius \(2R\) about a site \(o\) with \(u_o\ne0\) is used, with equations needed in its interior. Choose \(g_0\) to be the greatest exponent of \(u_o\) in the lexicographic bi-order of [PV](focus_pivots.md), and put \(b_0=b(g_0)\). For a site \(y\in B_{2R}(o)\) put
\[
                   T_y=\{b(g)-b_0:g\in\operatorname{supp}(u_y)\}
                                       \cap[-R,2R].
\]
Let \(N_y(l)\) be the least number of intervals of length \(l\) covering \(T_y\).

**Theorem FT.** For every sufficiently large integer \(R\) and every \(1\le l\le R\),
\[
       c_d R^{m+1}
          \ \le\ C l \sum_{\substack{y,z\in B_{2R}(o)\\P(y,z)>0}}
                             N_y(l)N_z(l)
          \ \le\ C l\,\Delta\sum_{y\in B_{2R}(o)}N_y(l)^2 .
                             \tag{FT2}
\]
In a separated bounded-jump placement of dimension \(m\), this gives root-mean-square covering number at least \(c\sqrt{R/l}\) simultaneously at all resolutions. In particular for every \(K\) there is \(\epsilon>0\) forcing some row to have more than \(K\) occupied times at pairwise distance greater than \(\epsilon R\). To see this, a maximal \(\epsilon R\)-separated subset covers the times by intervals of length \(2\epsilon R\). Take \(\epsilon\) sufficiently small depending on \(K\) and the geometry.

**Proof.** Use a family \(\mathcal F_R\) of at least \(c_d R^m\) distinct positive products of at most \(R\) letters as in [CE5](compact_equality.md). Partition \([0,R]\) using consecutive half-open bins of length \(l\), including the bin containing the last endpoint. For each bin \(I\) let \(G_I\) be the products with \(b(g)\in I\). Define rows indexed by the labels in this bin, for \(-R\le k\le R\), by
\[
                    F_{I,k}(y)_g
                       =[A_{g_0}]\left(A_g^{-1} U^{-k}u_y\right),
                       \qquad g\in G_I .
                       \tag{FT3}
\]
The bracket takes the indicated scalar coefficient. The recursion \(P F_{I,k+1}=F_{I,k}\) is exact. The initial matrix over \(B_R(o)\) has rank \(|G_I|\). Indeed \(A_{g'}u_o\) for \(g'\in G_I\) belongs to the span of the physical rows there by (FT1). Apply the coefficient tests (FT3) at \(k=0\) to these vectors. The greatest exponent of \(A_{g'}u_o\) is \(g'g_0\), so the entry tested at \(g\) is zero for \(g>g'\) and nonzero for \(g=g'\). This triangular argument allows arbitrary lower monomials in the seed.

For each bin separately put a rank-at-most-one matrix on the directed edge \((k,y)\to(k+1,z)\), \(0\le k<R\),
\[
                    \pi_y P(y,z)F_{I,-k}(y)^* F_{I,k+1}(z).
\]
The outgoing sum at \((k,y)\) is \(\pi_y F_{I,-k}(y)^*F_{I,k}(y)\), which equals its incoming sum at every interior layer by reversibility. The source matrices at \(k=0\) are positive semidefinite and sum over \(B_R(o)\) to a positive definite matrix of size \(|G_I|\). For \(j=0,\ldots,R-1\), cut along the boundary of
\[
                    \{(k,y):\max(k,\operatorname{dist}(y,B_R(o)))\le j\}.
\]
The signed sum on each cut equals the sum of the enclosed source matrices, of rank \(|G_I|\). The cuts are edge-disjoint as the maximum changes by at most one on an edge. Thus at least \(R|G_I|\) different layered edges carry nonzero matrices for that bin. Summing in \(I\) gives at least \(R|\mathcal F_R|\) incidences \((y,z,I,k)\).

For such an incidence one has
\[
                   T_y\cap (I-k)\ne\varnothing,\qquad
                   T_z\cap(I+k+1)\ne\varnothing.
\]
The contributing labels in \(G_I\) need not coincide. Fix an interval covering one of the times at \(y\) and one covering the other time at \(z\), with centers \(a,b\). If \(c_I\) is the bin center, then
\[
                  |a-(c_I-k)|\le l,\qquad
                  |b-(c_I+k+1)|\le l.
\]
Consequently \(c_I\) lies within \(l\) of \((a+b-1)/2\) and the integer \(k\) lies within \(l\) of \((b-a-1)/2\). The first condition gives at most three bins. The second gives at most \(3l\) integers. This proves the first bound in (FT2), and the second follows by the symmetric degree bound and \(2uv\le u^2+v^2\). \(\square\)

## 2. Offsets and rational rows

The same proof permits arbitrary offsets \(\varphi(v,w)\), or indeed an arbitrary offset on every transverse output label \((v,w)\) at the tested site, **common across sites**. For clarity, measure the time of a monomial \(h\) by
\[
                         \theta(h)=b(h)+\varphi(v(h),w(h)).
\]
Group the initial labels \(g\) by the bins containing \(\theta(g g_0)\) and cover at a site the set of \(\theta\)-values of its occupied labels. One may restrict those labels to
\[
                  \{s_0^k g g_0:g\in \mathcal F_R,\quad |k|\le R\}.
\]
Indeed \(s_0=(1,0,0)\) changes \(\theta\) by exactly one on the left. Thus the bin counting holds unchanged, regardless of the offset range, and the initial triangular rank argument works on any sublist. In particular \(\theta=b+\alpha\cdot v\) tests every horizontal linear form with nonzero time coefficient after rescaling.

For actual compact-error comparisons in dimension \(m\), [FC](focus_torus_lower_coordinates.md) gives a polynomial chart on the span of the localized rows in \(B_{2R}(o)\), with relation radius including all letters. For a nonzero localized seed, some coordinate map takes it to a nonzero polynomial, and this coordinate alone satisfies (FT1). The conclusion applies to **every** such map nonzero on the seed. One can also clear a common right denominator on any finite list of fraction rows, with no restriction on its degree.

For the skew series in [TGR](focus_torus_geometry_rank.md), one may apply (FT2) to actual time support of the series itself, without multiplying by a denominator. Indeed normalize the fraction-valued root to \(1\) and use the full formal coefficient at time zero in lieu of \([A_{g_0}]\). This is a transverse division ring element. Follow this coefficient by any scalar linear functional on the transverse division ring taking \(1\) to \(1\) and killing every other transverse Laurent monomial. Such a functional exists by linear independence and extension of a basis. The resulting initial test matrix is the identity, and a nonzero entry still necessitates an occupied time at the indicated site. The offset extension requires the corresponding transverse coefficient tests and is not needed for the assertion about unmodified series times.
