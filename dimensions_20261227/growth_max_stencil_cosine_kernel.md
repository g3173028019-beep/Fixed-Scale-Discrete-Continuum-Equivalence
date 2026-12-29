# The compact-null and common-stencil thresholds from real cosine directions

27 December 2026. This extends [GK](growth_max_stencil_kernel.md) to the independent real cosine hypotheses of [GC](growth_max_cosines.md). The new points are to separate translated slices after sign averaging and to handle a line direction not parallel to any measured coordinate.

## 1. Statement

**Theorem GXC.** Assume the observation includes \(1\) and \(f_i=2\cos\theta_i\) on a Haar \(d\)-torus with any positive quadratic heat form \(Q(p)=D(p,p)\), in the sense of GC §1. No sine directions are required. For every finite nondecreasing \(L\ge1\) with \(\sum_j1/L(2^j)=\infty\), a reversible countable realization of all the positive-gap words with bounded observed functions and
\[
                    \sup_x |B_R(x)|\le C R^{d+1}L(R)
\]
has nonzero finitely supported null vectors in every ball of a common sufficiently large radius. In particular every full lattice with a common nontrivial finite stencil must have \(n\ge d+2\). For a complete band of a flat \(d\)-torus or finite free affine quotient admitting these probes, [GB](growth_max_stencil_box.md) gives the converse on the full lattice, and GK §5 gives the exact over-envelope existence criterion in the absence of finite null vectors.

As in GC, a sufficient geometric condition is that the specified real probes lift to \(2\cos(v_i\cdot\theta+\phi_i)\) for \(d\) independent lattice frequencies. Their angle map pushes normalized volume to Haar probability, with the induced quadratic heat form. The proof may also be applied to fewer independent directions, giving a lower bound with the number of those directions in place of \(d\).

Use the row functions \(h_x\) of GC §4, with coefficients \(a_x(p)=\widehat h_x(p)\). They are invariant under the group \(\mathcal G\) of coordinate sign changes constant on the connected components of the nonzero-pairing graph of \(D\). In particular \(\mathcal G\) preserves \(D\). The support of a row is the set of its nonzero Fourier coefficients. The allowed row words of length at most \(N\) are in the span of the rows of \(B_N(x)\) by the propagated multiplication identity. We use [GX, equation (111)](growth_max_stencil_cosines.md): for each \(\|u\|_\infty\le C_1 R,\ \|s\|_\infty\le C_2 R^2\) and common \(t\ge AR\) with \(A\) sufficiently large and fixed, that span contains
\[
                    \sum_{g\in\mathcal G} X_{g u} Z_{g s} K^t h_x,
\]
where \(X_u\) shifts a frequency by \(u\) and \(Z_s\) multiplies it by \(e^{-2D(p,s)}\). Using a full sum allows repeated terms from stabilizers. It is important here that the second exponent budget is quadratic in the word length.

## 2. Slices and their ranks

Use \(L(V)=\{s\in\mathbb Z^d:D(s,V)=0\}\), \(h(V)=d-\operatorname{rank} L(V)\) for any rational subspace \(V\) as in [GA](growth_max_stencil_all.md), writing \(V_{\mathbb Z}=V\cap\mathbb Z^d\). Call \(V\) closed for the pairing when
\[
                V_{\mathbb Z}=\{p\in\mathbb Z^d:
                                 D(p,L(V))=0\}.                   \tag{112}
\]
All directions used below have this property. Indeed the whole space has it, and any lattice subgroup obtained by requiring zero pairing with a specified finite collection of integral vectors is exactly the integer points of its real span and satisfies (112): the specified vectors already lie in the annihilator of that span. Intersections of such subgroups again have this form. A proper inclusion of two such directions forces strict increase of their \(h\)'s, since the corresponding annihilator lattices are saturated, nested and distinct.

We claim that under the stated upper bound each row support is covered by a uniformly bounded list of affine slices \(p_i+(V_i)_{\mathbb Z}\) with \(h(V_i)\le1\), with directions from one fixed finite list. The proof starts with the entire lattice as one slice and decreases the largest current \(h\), using the coefficient-independent nondegenerate-solution theorem cited and applied in [GA §3](growth_max_stencil_all.md). All steps here hold for any upper bound \(o(R^{d+2})\) along a subsequence allowing fixed rescalings, which is the case since \(L(2^j)\le j^2\) infinitely often.

**Selecting endpoints for one maximal direction.** Fix a current slice \(A=p_0+V_{\mathbb Z}\) with maximal \(h=h(V)\), and write \(m=d-h\). Let \(B\) have columns an integral basis of \(L(V)\). Take the candidate endpoints \(u=Bk\), \(0\le k_i\le R\), just \(0\) when \(m=0\). Let
\[
                 H_V=\{g\in\mathcal G:g u=u
                                 \text{ for all }u\in L(V)\}.
\]
By (112) this subgroup preserves \(V\). For a listed slice \(A_j=p_j+V_{\mathbb Z}\) parallel to \(A\) and a group element \(g\), the possible interference between an input shifted by \(gu\) and a test at \(p+u'\), \(p\in A\), requires
\[
                          u'-g u\equiv p_j-p_0\pmod{V_{\mathbb Z}}.
                                                                    \tag{113}
\]
In the diagonal case \(u'=u\) and \(g\notin H_V\), the solutions occupy \(O(R^{m-1})\) candidates if \(m>0\). Indeed the linear map \(u\mapsto u-gu\bmod V\) on the span of \(L(V)\) is nonzero. If \(gu=u+v\) with \(u\perp_D V,\ v\in V\), norm preservation would force \(v=0\). Hence the affine equation is proper. Remove these candidates; when \(m=0\) they do not arise. For \(g\in H_V\) the diagonal coincidence is exactly the original slice, merging duplicates if necessary.

For distinct \(u,u'\), (113) gives at most one \(u'\) for each given \(u,g,j\) by \(L(V)\cap V=\{0\}\). To bound incoming incidence when \(g\) does not preserve \(V\), we do not need injectivity in \(u\). The directed graph of all such conflicts has bounded **out-degree**, uniformly also on every induced subgraph. Thus its undirected version has at most \(C\) times as many edges as vertices on every induced subgraph. There is a vertex of degree at most \(2C\); select it and delete it and all its neighbors, repeatedly. We retain at least \(c R^m\) endpoints with no conflicts of distinct endpoints. The constants depend only on the current uniform list size and the fixed directions. For \(m=0\) retain the single endpoint.

For a listed nonparallel slice \(A_j\), remove from testing the points \(p\in A\cap(A_j-u'+gu)\) for all selected \(u,u'\) and \(g\). Each nonempty set removed is a slice of direction \(V\cap V_j\), with \(h(V\cap V_j)<h\): maximality excludes \(V\subsetneq V_j\), and equal directions were handled above. Their number is bounded for the fixed \(R\). They will be included directly in the next lower-rank cover.

**The tested coefficients.** At every remaining \(p\in A\) the coefficient of the word with endpoint \(u\) at \(p+u'\) is zero for \(u'\ne u\), and for \(u'=u\) is
\[
        a_x(p)e^{-tQ(p)}
                   \sum_{g\in H_V} e^{-2D(p,g s)} .                \tag{114}
\]
This follows by looking at the actual starting frequencies \(p+u'-gu\). No equation on an off-slice row is inferred unless the current support cover permits it. The identical endpoint selection will also be used at \(h=1\).

**Rank descent.** Suppose \(h\ge2\). Choose \(h\) integral vectors independent modulo the rational span of \(L(V)\). Form exponents \(s\) as their nonnegative combinations with each coefficient at most \(R^2\), retaining one per \(H_V\)-orbit modulo \(L(V)\). This gives at least \(c R^{2h}\) choices: \(\mathcal G\) is finite and \(H_V\) preserves \(L(V)\). The number of vectors including shifts is then at least \(c'R^{d+h}\), exceeding the row bound for a single fixed sufficiently large \(R\) along the indicated subsequence. Use a linear dependence over constants and test at the translate of one endpoint having a nonzero coefficient. By (114), after cancelling the common factor at occupied points, this yields a linear combination of the exponentials of one variable lattice point \(p\), as in (94) of GA. Terms within the same orbit which coincide modulo \(L(V)\) have strictly positive relative factors on the slice; their common coefficient cannot cancel itself. Terms from different retained orbits remain distinct modulo \(L(V)\). Thus a nontrivial relation holds on the tested occupied points.

By the minimal-vanishing-subsum argument of GA §3, using [Evertse–Schlickewei–Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2), these points lie in a bounded union of translates of subgroups obtained by adding orthogonality to at least one new integral exponent difference. The group in the theorem is the image of \(V_{\mathbb Z}\) under the exponent-difference characters and has rank at most \(\dim V\). All these directions have (112) and strictly lower \(h\). Add back the previously removed lower-rank slices. At each fixed stage the constants are independent of the row. The exponent differences and intersections come from a finite set, so this can be done for all the slices of maximal \(h\) in the old cover before passing to the next stage. Iteration proves the claimed cover, without requiring that the row has any finite support a priori.

## 3. The possible lines in clean balls

Use the terminology of GK: a ball is clean when it contains no support of a nonzero finitely supported null vector. On a clean doubled ball, the rank estimate (106) of GK applies to the cosine defects
\[
           d_i(y,p)=g_i(y)a_y(p)-a_y(p-e_i)-a_y(p+e_i),             \tag{115}
\]
where \(g_i\) is the image of \(2\cos\theta_i\). In particular for word length \(N=(A+1)R\), the rank of the span of these defect rows for \(y\in B_N(x)\) is at most
\[
                     q_R=2|B_{2N+1}(x)|/(N+1)=o(R^{d+1})           \tag{116}
\]
on suitable arbitrarily large scales, provided \(B_{2N+2}(x)\) is clean. We will use only finitely many such scales chosen in advance.

Each remaining positive-rank slice is a line \(p_0+\mathbb Z v\) for a primitive \(v\) with \(\operatorname{rank}L(\mathbb R v)=d-1\); the other slices are points. Fix such a line in the support cover of \(h_x\). Select at least \(cR^{d-1}\) tested endpoints as in §2. The points removed from testing in (114) are now only a uniformly bounded number of individual positions on the line at each fixed \(R\). Put \(s=l v\); the group \(H_V\) acts on \(v\) by either sign. Thus at \(p=p_0+jv\), apart from the nonzero scalar independent of \(j\) coming from the heat time, (114) gives coefficients
\[
      a_x(p_0+jv)\eta^{t j^2}\xi^{t j}
                         \sum_{\sigma=\pm1} n_\sigma
                               \xi^{\sigma l}\eta^{2\sigma l j},
       \quad \eta=e^{-Q(v)},\quad \xi=e^{-2D(p_0,v)},               \tag{117}
\]
where \(n_+>0,\ n_-\ge0\) count the two signs in \(H_V\). For \(l=0\) they add. These are Laurent polynomials in \(\eta^j\) of distinct largest exponents \(2l\) for distinct \(l\ge0\).

### 3.1. A line transverse to a coordinate axis

For \(d\ge2\) choose \(i\) with \(e_i\) not parallel to \(v\). Let \(T\) bound the number of covering lines and points in any row as in §2. Refine the endpoint selection by requiring that all the lines
\[
                   p_0+u+k e_i+\mathbb Z v,\qquad
                   0\le k\le 2T+2                              \tag{118}
\]
be pairwise disjoint as \((u,k)\) varies. For two different \(k\) at one endpoint this is automatic. Between distinct endpoints rule out each difference \((k-k')e_i\) modulo \(V_{\mathbb Z}\). At most one other endpoint per difference can cause a conflict since \(L(V)\cap V=\{0\}\). We still retain at least \(c' R^{d-1}\) endpoints.

Use the covers of **all rows** \(a_y\), \(y\in B_N(x)\), not only the starting row. On each line in (118), any covering point or nonparallel covering line can meet it at most once. Discard all corresponding indices \(j\in\mathbb Z\) simultaneously for all such \(y,u,k\), as well as the excluded indices for (114). This discards at most a fixed finite number at the chosen \(R\), bounded by the product of the site count, the bounded cover size and the number of lines in (118), plus the earlier exclusions. Work on arrays indexed by all retained endpoints \(u\) and the remaining \(j\), and write
\[
      A_{y,k}(u,j)=a_y(p_0+u+k e_i+jv),\quad
      D_{y,k}(u,j)=d_i(y,p_0+u+k e_i+jv).
\]
For each \(y\), at most \(T\) of the arrays \(A_{y,k}\) can be nonzero, since only parallel covering lines can still contribute and all listed lines are distinct. Therefore among \(0\le k\le2T+2\) two consecutive arrays \(A_{y,k},A_{y,k+1}\) vanish. The **same** two vanish for every endpoint and every remaining \(j\) at this \(y\). Repeatedly solve
\[
                   A_{y,l-1}=g_i(y)A_{y,l}-A_{y,l+1}-D_{y,l}
\]
downward to obtain \(A_{y,0}\) as a scalar combination of at most \(2T+1\) of the arrays \(D_{y,l}\). At fixed \(l\) the latter span a space of dimension at most \(q_R\), by (116) and restriction to the indicated coordinates. Hence the arrays \(A_{y,0}\) have rank at most \((2T+1) q_R\) **over constants**.

At a single sufficiently large scale in (116) and a single time \(t=AR\), the \(c'R^{d-1}\) endpoints and \(0\le l\le R^2\) supply more arrays of the form (114) than this bound. They are in the restricted row span by GX. Take a nontrivial constant-coefficient dependence and test the line at an endpoint carrying a nonzero coefficient. Equation (117) after cancellation gives a nonzero Laurent polynomial in \(\eta^j\) of exponents between \(-2R^2\) and \(2R^2\). By the ordinary root bound it can vanish at at most \(4R^2\) distinct \(j\)'s. Adding the finite discarded set yields a uniform bound on occupied points on the original line. This only requires cleanliness up to a radius fixed independently of the line offset and site.

### 3.2. The one-dimensional case

For \(d=1\) there is no transverse coordinate. Here the cosine defect itself gives (86) of GU8 with polynomial variable \(z+z^{-1}\) instead of \(z\). Indeed multiply by \(\prod_{y\in B_N(x)}(g_1(y)-z-z^{-1})\) and apply the same polynomial-minor argument to the span of the defects (115), using (116). The product is nonzero almost everywhere and the degrees are uniformly bounded at each of the fixed radii. Writing the resulting polynomials as Laurent polynomials in \(z\) is injective, and a common power of \(z\) clears their negative exponents.

Take \(v=1,\ p_0=0,\ \eta=e^{-Q(1)}\), so the coefficients (117) use the two signs of \(l\) with equal weights. Apply the two ordered families of GU8: at a first fixed scale use a single time and \(0\le l\le R_0^2\), and at a larger scale \(AR\le t\le(A+1)R,\ 0\le l\le R\). The rank comparison (116) suffices because both families have order the square of their scale. In recurrence (88), distinct \(l\ge0\) give disjoint exponents apart from the duplicated zero term which adds. In (89) the smallest-time terms at shift \(j\) have exponents \(2(\pm l-t_* j)\), so the ratio bound (90) becomes \(2t_*(j_*-j)-4R\). Choose \(A\ge4\) and \(R\) sufficiently large that \(t_*>B_0+2R\). The same state elimination and bounded exponential-polynomial zero count apply. This bounds the support in dimension one uniformly at sites with the finitely many required clean radii. Here the entire integer line is the slice, so no exclusions of intersection points are used.

## 4. Incidence with only real probes

We have established GK1's conclusion, a uniform finite cardinality bound for every row in the fixed-width interior of a clean ball, in the cosine setting. Call that bound \(T_1\). Visibility in GC §5 gives for any \(p\in\mathbb Z^d\) and center \(x\) a site \(y\in B_{2|p|_1}(x)\) with \(a_y(p)\ne0\). Along the negative \(e_1\) direction from \(p\), take the first consecutive zero pair \(a_y(p-l e_1),a_y(p-(l+1)e_1)\). It exists with \(1\le l\le2T_1+1\) by sparsity; the preceding coefficient is nonzero by minimality. Hence (115) at \(p-le_1\) is nonzero. Form the lists of GK §4 with \(1\le l\le2T_1+1\); their cardinalities are at most \(3T_1(2T_1+1)\). The same two-layer argument finds at least \(|p|_1/2\) distinct such incidences within distance \(3|p|_1\) from \(x\) while the ball is clean. Counting at all \(x\in B_R(o)\) gives a constant times the same divergent shell sum as (107), now with \(L(3j)\) and the ratio \(|B_{4R}(o)|/|B_R(o)|\). Iteration on powers of four contradicts the upper bound along the dyadic subsequence used in GK. This proves GXC. \(\square\)

The role of the transverse zero pair in §3.1 is to avoid treating the individual character of an unobserved mixed direction as a permitted letter. Only the given real cosine defects were propagated. Signed Fourier coefficients throughout are coordinates of the rows, irrespective of individual character reachability.
