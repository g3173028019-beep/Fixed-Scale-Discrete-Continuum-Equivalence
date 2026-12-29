# The sharp growth law when no finitely supported null vector is allowed

27 December 2026. An extension of [GA](growth_max_stencil_all.md) and [GE](growth_max_envelopes.md) to abstract support graphs. The extra growth exponent is forced by the absence of compactly supported null vectors, even if no lattice or common displacement set is prescribed.

## 1. The result

Fix a flat \(d\)-torus with any positive definite quadratic heat form and a finite observed band containing both real coordinates of a character basis. Use every stationary positive-gap word, bounded discrete probes, one unital identification and the matching restricted step as in C6. Discrete systems are reversible countable probability chains with positive masses. Write \(B_R(x)\) for support balls in steps, at fixed positive microscopic edge length.

**Theorem GK.** Let \(L:[1,\infty)\to[1,\infty)\) be nondecreasing and finite. A realization with
\[
       \sup_x |B_R(x)|\le C R^{d+1}L(R),\qquad
       \ker P\ \cap\ c_{00}=\{0\}                                 \tag{104}
\]
exists if and only if
\[
                         \sum_{j\ge0}\frac1{L(2^j)}<\infty.        \tag{105}
\]
Here \(c_{00}\) denotes finitely supported functions. In the existence direction one can use a positive semidefinite operator with the complete heat cutoff, and attain uniform two-sided order when \(L\) is dyadically doubling. Its full nullspace still has infinite dimension. When (105) fails, every realization with the stated upper bound obeys a stronger local conclusion: there exists a fixed finite radius \(R_*\) such that **every** \(B_{R_*}(x)\) supports a nonzero vector in \(\ker P\). The radius can be taken uniformly for a given upper envelope, \(d\) and heat form. No probability lower bound is needed.

In particular, the real exponents \(q\) permitting a uniform \(O(R^q)\) ball bound and no finite null vector are precisely \(q>d+1\), while without the condition on the kernel they are exactly \(q>d\) by GE. A common exposed displacement implies absence of finite null vectors by a single extreme-point argument. Thus GK gives a graph-theoretic reason for the extra Euclidean dimension in [GB](growth_max_stencil_box.md). On a four-torus at critical growth \(R^5\), short-support null vectors are forced uniformly densely, independently of the spectrum on the remaining hidden space.

## 2. Boundary determination when a ball has no interior null vector

The argument uses the finite-order row identities of C6. Let \(h_x=U^*(\mathbf1_x/w_x)\) be the torus row and \(z_v=\chi_v\). For each signed coordinate character the vector-valued defect
\[
                   d_i(x)=(g_i(x)-z_{e_i})h_x
\]
obeys \(P d_i=0\) by the adjoint propagated multiplication identity, and similarly for the negative character. Conjugation conventions can be fixed by using the opposite signed input letter. Scalar Fourier coefficients of these defects are ordinary null functions on the graph. Every row has constant coefficient 1. For each \(p\in\mathbb Z^d\), the sites having a nonzero coefficient at \(p\) are \(|p|_1\)-dense by C6 §3.

Call a finite ball clean if no nonzero finitely supported null vector is supported in it. Suppose \(B_{2R+2}(o)\) is clean. For some integer \(r\in[R,2R]\) the two layers
\[
        A_r=B_{r+1}(o)\setminus B_{r-1}(o)
\]
have together at most \(2|B_{2R+1}(o)|/(R+1)\) sites, by summing their sizes. The restriction to \(B_R(o)\) of every null function is determined linearly by its values on \(A_r\). Indeed if it vanishes on these layers, set it equal to zero outside \(B_{r-1}(o)\). This truncation remains a null function: on \(B_r(o)\) the row cannot see beyond \(B_{r+1}(o)\), and outside \(B_r(o)\) it cannot see \(B_{r-1}(o)\). Hence the truncated function is zero. Differences give the linear determination, including at \(r=R\). Since the spaces of restrictions are finite-dimensional, each interior evaluation is a fixed linear combination of the boundary evaluations, simultaneously for all scalar null functions. Applying this to every Fourier coefficient yields
\[
    \dim\operatorname{span}\{d_i(x):x\in B_R(o)\}
                \le 2|B_{2R+1}(o)|/(R+1).                        \tag{106}
\]
The same bound times \(|v|_1\) holds for the span of \((\zeta_v(x)-z_v)h_x\) for every fixed \(v\ne0\), by telescoping the product of signed coordinate letters as in GU9. Here \(\zeta_v(x)\) is the product of the corresponding discrete values. The product defect itself need not be null.

## 3. Uniform Fourier sparsity on the interior of clean balls

**Lemma GK1.** If (105) fails and the graph has the upper growth bound in (104), there are finite constants \(T,R_1\) such that \(|\operatorname{supp}\widehat h_x|\le T\) whenever \(B_{R_1}(x)\) is clean.

**Proof.** We record the scale choices in order to make this a uniform statement for finite clean balls. There are arbitrarily large \(j\) with \(L(2^j)\le j^2\), since the contrary would imply convergence of (105). For any fixed \(A>0\), taking \(R=\lfloor 2^j/A\rfloor\) along these indices gives
\[
       \sup_x |B_{\lfloor A R\rfloor}(x)|=o(R^{d+2}).
\]
For \(d>1\), apply GA1–GA2 at each direction of rank \(h>1\) using such a sufficiently large individual radius for the needed word schedule. The row comparison uses order \(R^{d+h}\) vectors and hence succeeds even at \(h=2\). No clean-ball condition is required for this part. Exactly as in GA3, all row supports lie in a uniformly bounded union of point slices and rational lines, from a fixed finite list of directions, each line with an integral \(D\)-orthogonal complement of rank \(d-1\). For \(d=1\) take the sole line directly. The possible directions and the bounds on their number depend only on the fixed form and growth envelope: at each stage the coefficient-independent nondegenerate-solution bound in GA2 and the finite exponent differences give these constants.

For each remaining line, (93) of GA1 and multiplication by the character of its primitive generator give the one-variable word families of GA §4. The needed polynomial dependence (86) in GU8 follows whenever their number exceeds the dimension of the span of the corresponding product defects. For a ball of word radius \(N=(A_1+1)R\), the latter dimension by (106) is at most
\[
                 2|v|_1 |B_{2N+1}(x)|/(N+1)=o(R^{d+1})
\]
along the same kind of subsequence, now using a scale constant \(A>2(A_1+1)+1\) and requiring \(B_{2N+2}(x)\) clean. The degree bound in (86) only has to be finite and uniform at each chosen radius. In that proof one may take the number of sites in \(B_N(x)\) times the bound (106) times \(|v|_1\), since the common denominator is the product over these finitely many sites.

Both the first and second families in GU8 §§2–3 have order \(R^{d+1}\) vectors each, after including the \(R^{d-1}\) tested shifts of the line. Choose a first sufficiently large scale for relation (88). Its coefficient degrees and shift indices have some finite common bound \(B_0\), independent of the site and line offset. Then choose the second scale from arbitrarily large available indices to meet the strict slope inequality in (90). These choices do not depend on the actual linear dependence or on whether the center row has finite support. The determinant and exponential-polynomial zero argument of GU8, with the linear offset in GA §4, now bounds the number of occupied points on that line uniformly, provided the finitely many required balls are clean. Taking the maximum of the needed radii and the sum of the resulting cardinality bounds over the finite list proves GK1. \(\square\)

### 3.1. Shorter proof of the line step for \(d\ge2\), including \(d=4\)

The following direct argument replaces the two-scale determinant in the preceding paragraph when a coordinate transverse to the line is available. It requires only GA1, the already obtained line cover and the dimension bound (106).

Write \(T_0\) for the bound on the number of covering lines and points for a row. Fix a tested line \(p_0+\mathbb Z v\) from the initial row's cover and choose a coordinate \(e_i\) not parallel to \(v\). Among the order \(R^{d-1}\) shifts \(u\) of GA1 keep a fixed positive fraction for which all lines
\[
                  p_0+u+k e_i+\mathbb Z v,\quad 0\le k\le T_0
\]
are pairwise disjoint as \((u,k)\) varies. Indeed for fixed \(u,k,k'\) at most one other tested \(u'\) can give a collision modulo \(\mathbb Z v\), by \(L(\mathbb R v)\cap\mathbb Z v=\{0\}\). Greedily remove the bounded number of conflicts. For the retained shifts, inspect all the rows \(h_y\) of \(B_N(x)\), \(N=AR\) as in GA1. Discard from the integer parameter \(j\) every index for which one of the points \(p_0+u+k e_i+jv\) meets a covering point or a covering line nonparallel to \(v\) of any of these rows. There are uniformly finitely many discarded indices **at this fixed scale**, since every nonparallel intersection contributes at most one per row, listed line and test line.

Restrict the rows to arrays \(a_{y,k}\) over the simultaneous indices \((u,j)\) that remain, by evaluation of their Fourier coefficients at \(p_0+u+k e_i+jv\). Similarly restrict a signed coordinate defect so that
\[
                       d_{y,k}=g(y)a_{y,k}-a_{y,k+1}
\]
for the chosen sign convention. At each fixed \(k\), the defect arrays have rank at most \(q=2|B_{2N+1}(x)|/(N+1)\) by (106). For each \(y\) at most \(T_0\) of the \(T_0+1\) row arrays can be nonzero: only the parallel covering lines remain, and they can match at most \(T_0\) disjoint test lines. To avoid any division by \(g(y)\), use the opposite signed defect on the same arrays,
\[
                    d'_{y,k}=\overline{g(y)}a_{y,k}-a_{y,k-1}.
\]
Starting from an array known to vanish and iterating backward gives \(a_{y,0}\) as a linear combination of \(d'_{y,k}\), \(1\le k\le T_0\). This proves a rank bound \(T_0 q\) on the tested row arrays. The zero array can depend on \(y\), but is common across its entire array of retained endpoints and indices.

Now use GA1 at this same time \(N\) with \(s=l v,\ 0\le l\le R^2\). There are order \(R^{d+1}\) words, exceeding the bound \(T_0 q\) on one sufficiently large scale along the subsequence in §3, with the doubled ball clean. Test a constant-coefficient dependence on a shift carrying a nonzero block of coefficients. On each retained occupied \(j\), (93) gives a nontrivial polynomial of degree at most \(R^2\) vanishing at
\[
                     e^{-2D(p_0+jv,v)} .
\]
These numbers are distinct in \(j\) since \(Q(v)>0\). The ordinary polynomial root bound and the finite discarded list give the desired uniform cardinality bound. This proves the line step without the determinant argument or any condition on the shape of \(Q\). In the rational-shape case the preceding line cover can also use elementary GU10 in place of GA3 when the growth bound is \(O(R^{d+1})\).

## 4. Absence of finite null vectors would make rare frequencies too frequent

Suppose \(B_{3R+R_1+2}(o)\) is clean. Every row in \(B_{3R+2}(o)\) has support bounded by \(T\) by GK1. For clarity use the row convention \(a_x(p)=(U\chi_p)(x)\) and the null sequence
\[
                    d_x(p)=g_1(x)a_x(p)-a_x(p+e_1).
\]
This is the unadjointed form of the same defect. Its support cardinality is at most \(2T\) in this region. Give each site there the list
\[
                  L_x=\bigcup_{l=1}^T
                          \big(\operatorname{supp}d_x+l e_1\big)
                           \quad\text{of size at most }2T^2.
\]
Fix \(x\in B_R(o)\), \(1\le|p|_1=j\le R\). There exists \(y\in B_j(x)\) with \(a_y(p)\ne0\). At the first \(1\le l\le T\) with \(a_y(p-le_1)=0\), the previous coefficient is nonzero. Thus \(d_y(p-le_1)\ne0\). For this particular index \(q=p-le_1\), the null function \(z\mapsto d_z(q)\) cannot vanish throughout **any two consecutive layers** at distances \(k,k+1\) from \(y\), \(1\le k<j\). Otherwise cutting it off inside distance \(k-1\), as in §2, gives a nonzero finitely supported null vector in the assumed clean ball. Therefore at least \(j/2\) distinct sites of \(B_j(y)\) have this coefficient nonzero, counting \(y\) itself and the disjoint pairs of layers. All their lists contain \(p\), and they lie in \(B_{2j}(x)\).

For each \(p\), count these incidences over \(x\in B_R(o)\). A fixed list site for \(p\) can serve at most \(C(2j)^{d+1}L(2j)\) starting sites. Summing over the nonnegative frequencies of each shell yields
\[
        2T^2\,\frac{|B_{3R}(o)|}{|B_R(o)|}
          \ \ge\ \frac{1}{2^{d+2}C}
              \sum_{j=1}^R {j+d-1\choose d-1}
                                    \frac1{j^d L(2j)} .             \tag{107}
\]
The right side diverges by the failed dyadic summability and monotonicity of \(L\). In particular the ratio eventually exceeds \(3^{d+2}\) whenever the enlarged ball is clean.

To obtain a uniform finite radius rather than just an existence statement, fix the first large radius \(R_b\) after which (107) gives that strict bound. Select arbitrarily large \(j\) with \(L(2^j)\le j^2\); take the largest \(s\) with \(3^s R_b\le 2^j\). If the ball of radius \(2^j+R_1+2\) were clean, iterate the ratio at \(R_b,3R_b,\ldots,3^{s-1}R_b\). The lower bound at \(3^s R_b\) is of order \(2^{j(d+2)}\), since \(3^s R_b>2^j/3\), whereas the upper bound is at most \(C2^{j(d+1)}j^2\). Fix one \(j\) large enough for contradiction. Its enlarged radius is \(R_*\) for every center. This proves the local conclusion and necessity in GK.

## 5. A lift with one vertical extreme and no compact null vector

Assume (105). By GE there is a connected reversible positive semidefinite chain \(Q\) at **half** the prescribed time, with all the required observation and completeness assertions, support-ball bound \(O(R^d L(R))\) and a positive loop at every site. Use its own undirected support graph \(Y\). Let \(\rho\) be a two-sided geometric probability on \(\mathbb Z\), and let \(K=D_b^r\) on the line as in GB1. Choose \(r\ge1\) so that \(\|K|_{1^\perp}\|<\beta/4\), where \(\beta=e^{-\tau\Lambda/2}>0\). Take \(K_+\) with interval \([-r-1,r+1]\) by GB1, within \(\beta/4\) in norm of \(K\), and average it with its weighted adjoint to make it self-adjoint. This retains stationarity, the full symmetric support and the norm bound.

On \(Y\times\mathbb Z\) with the product probability set
\[
          W((x,i),(y,j))=
             \begin{cases}
                Q(x,y)K(i,j)& x\ne y,\\
                Q(x,x)K_+(i,j)& x=y .
             \end{cases}
\]
This is reversible and stochastic. On functions constant in the last coordinate it acts as \(Q\), and on their orthogonal complement its norm is at most \(\beta/2\) by Jensen as in (103) of GB. Set \(P=W^2\). Replicating the original isometry constantly along the last coordinate proves exact positive-gap agreement at the full time, with the entire desired cutoff and a positive semidefinite step. In particular the infinite-dimensional nullspace of \(Q\) persists for functions constant along the added line.

Nevertheless \(W\) has no nonzero finitely supported null vector. Take a point \((x,i)\) with nonzero value at maximal height in a proposed finite support. The row at \((x,i+r+1)\) reaches height \(i\) only at \((x,i)\), with positive entry \(Q(x,x)K_+(i+r+1,i)\), and cannot reach any lower height. Thus its image is nonzero. The same kernel conclusion holds for \(P=W^2\) by self-adjointness. This argument requires neither a lattice placement of \(Y\) nor a lower bound on the loop probabilities.

The support of \(P\) contains the product-graph edges, since \(W\) has all loops, all the original horizontal edges at fixed height and all unit vertical edges. In one \(P\)-step the first coordinate moves at most two steps in \(Y\) and the second by at most \(2(r+1)\). For dyadically doubling \(L\) these bounds and the two-sided orders in GE give the claimed \(R^{d+1}L(R)\) order, using the product of the two radius-\(\lfloor R/2\rfloor\) balls for the lower estimate. For irregular \(L\) use the doubling minorant in GE §6 first. This proves sufficiency and finishes GK. \(\square\)

## 6. A lower density of compact null directions

Under the divergent-series hypothesis of GK let \(V_*=\sup_x|B_{2R_*+1}(x)|<\infty\). In any finite set \(A\) of starting sites, greedily choose a subset of pairwise distances greater than \(2R_*\) by deleting one \(2R_*\)-ball at a time. At least \(|A|/V_*\) centers remain selected. Their associated nonzero null vectors have pairwise disjoint supports inside the \(R_*\)-neighborhood of \(A\). They are therefore orthogonal and linearly independent. In particular every large physical lattice cube for a bounded-jump critical-dimensional model contains at least a fixed positive fraction of its site count in independent null directions supported wholly in that cube, by first taking a fixed-width interior.

## 7. Positive density of spatial changes at the critical lattice dimension

**Corollary GK1.** On the full lattice \(\mathbb Z^{d+1}\) with a fixed maximum jump sup-norm \(J\), let \(S_x\) be the set of displacements used with strictly positive probability at \(x\). Fix any real functional \(\ell\) taking distinct values on the integer box \([-J,J]^{d+1}\). Write \(z(x)\) for the unique maximizer of \(\ell\) in \(S_x\). Then \(z(x)\) changes across a nearest-neighbor edge in **every** sufficiently large fixed lattice cube. The size of this cube can be chosen independently of the rates, measured values and choice of generic \(\ell\). In particular those edges have positive lower density, uniformly in the centers of the growing cubes used to count them.

**Proof.** The ball envelope \(C R^{d+1}\) holds with \(C=(2J+1)^{d+1}\). Use GK to find a nonzero null vector \(f\) supported in the sup-cube of radius \(J R_*\) about any prescribed center. If the maximizer were a constant \(z_0\) throughout the enlarged cube of radius \(J(R_*+1)\), choose \(y\) minimizing \(\ell\) on the support of \(f\). The row at \(y-z_0\) reaches \(y\) positively and every other destination has smaller \(\ell\)-value than \(y\), so it cannot annihilate \(f\). Thus two values of \(z(x)\) occur, and a nearest-neighbor path inside the cube gives a changing edge. Disjoint translates of these fixed cubes supply the uniform lower density. \(\square\)

If all entries are at least \(\epsilon_0\) whenever positive, every such changing edge has displacement-law total variation at least \(\epsilon_0\). With adjacent log masses bounded by \(\sigma\), let \(A\) contain both endpoints of all changing edges. Its stationary probability is bounded away from zero in terms of the fixed parameters: for \(l=2J(R_*+1)+1\), partition the lattice into disjoint side-\(l\) cubes. Each contains at least one site of \(A\), with mass at least \(e^{-\sigma(d+1)l}l^{-(d+1)}\) times the mass of its cube by a nearest-neighbor path. Sum over cubes. These statements concern extremal moves, not merely changes of small interior entries.
