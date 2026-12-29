# A general single-step theorem for multiplicity-free normal homogeneous spaces

27 December 2026. This is the broad form of the ordered frequency and nested kernel arguments. It covers compact Gelfand pairs with the normal homogeneous metric, including cases with several radial degrees. For the upper construction a separate count of the dimension of the branching data avoids any need to write the spherical highest weights explicitly.

## 1. Statement

Let \(G\) be a compact connected Lie group and \(H\) a closed subgroup. On \(X=G/H\) take a normal homogeneous metric, induced by a bi-invariant metric of \(G\), and normalized volume. Assume that \(L^2(X;\mathbb C)\) is **multiplicity-free** as a \(G\)-representation. Each irreducible occurs at most once, although a Laplace eigenvalue may carry many irreducibles. Observe a complete finite nonconstant heat band \(V\) at any fixed positive time. All the following tests use one band factor per observation and all strictly positive integer waiting times.

Let \(J\) be the stabilizer in \(G\) of evaluation at the identity coset restricted to the observed band, and put
\[
                    Y=G/J,\qquad d=\dim Y.
\]
Thus \(H\subseteq J\). These definitions describe the continuum realization. The same number \(d\) can be read from the Gram ranks of the recorded words without the homogeneous presentation.

**Theorem MH.**

1. The observed data are those of a complete separating heat band of \(Y\) with its normal metric. The rank of the measured Gram form of propagated half words of length at most \(k\), at **unit steps**, is comparable to \((1+k)^d\).
2. On every countably atomic reversible realization with positive masses, bounded representatives and all the stated words, the uniform support-ball bound \(C(1+R)^d L(1+R)\), \(L\ge1\) finite nondecreasing, requires
\[
                              \sum_{j\ge0}1/L(2^j)<\infty.          \tag{1}
\]
In particular finite jumps on an \(a\)-separated Euclidean subset require \(n\ge d+1\). There is no assumed restriction on invisible dynamics.
3. Suppose \(G\) has a finite cover by a product of tori and simply connected compact groups of types \(A,B,D\), allowing the usual low-rank coincidences. Then \(n\ge d+1\) is also sufficient, including full spectral completeness and operator positivity. If the support envelope is also requested, the conjunction of \(n\ge d+1\) and (1) is necessary and sufficient. At the least admissible integer dimension the whole lattice \(a\mathbb Z^{d+1}\) can be used.

The hypothesis of multiplicity one is on the transitive **group representation**. A simple Laplace spectrum is unnecessary. For example the group case can be obtained from the action of \(G_1\times G_1\) on \(G_1\) by left and right multiplication. The present proof does not require the more explicit character contractions for that case or the individual addable-box coefficients for Grassmannians. The proof also works for a non-complete finite \(G\)-stable list for the lower assertion when the data retain all its functions.

## 2. Effective quotient and labels

The map \(X\to V^*\) by evaluation is \(G\)-equivariant, since \(V\) is \(G\)-invariant. Its image is the orbit of evaluation at the base point and identifies with \(Y\) as a smooth embedded homogeneous space. Indeed the orbit differential has kernel the Lie algebra of the stabilizer, and the induced injective immersion from a compact manifold is an embedding. Thus the descended band separates \(Y\) and has differential rank \(d\).

We recall the input to the harmonic calculation. The compact Peter–Weyl decomposition and highest-weight theory are given, for example, in [the Princeton representation notes, Theorems 1.6.9, 4.5.5 and 4.5.8](https://web.math.princeton.edu/~shouwu/publications/Note23.pdf). For the [Casimir formula see Schlichtkrull, Trapa and Vogan, (2.7)](https://math.mit.edu/~dav/spheres.pdf#page=6). On a normal homogeneous space the Laplacian on lifts agrees with the group Casimir. This follows using the bi-invariant group metric, the totally geodesic subgroup fibers and horizontal gradients, or by testing the energy of right-invariant lifts. In particular both quotient maps from \(G\) preserve probability integrals of lifted functions and their heat actions. A qualifying eigenfunction on \(Y\) lifts to one on \(X\), hence to a member of the original band. Since all original members descend, the band on \(Y\) is complete. Its \(L^2\) is a \(G\)-subrepresentation of \(L^2(X)\) and is again multiplicity-free.

Write
\[
             L^2(Y;\mathbb C)=\widehat\bigoplus_{\lambda\in\Lambda} H_\lambda
\]
for its irreducible decomposition indexed by dominant occurring highest weights, in the integral weight lattice of a maximal torus. In each \(H_\lambda\) use the highest-weight convention for the actual left representation on functions. The set \(\Lambda\) contains zero and is additive. Indeed two nonzero highest vectors of types \(\lambda,\mu\) have nonzero product. They are real-analytic as matrix coefficients on the connected group, so the nonzero sets of the lifts are open dense. The product has weight \(\lambda+\mu\), is killed by all raising operators by the product rule, and belongs to a finite representation since the product map is equivariant. Hence it belongs to \(H_{\lambda+\mu}\).

Let \(\Gamma\) be the integer group generated by \(\Lambda\) and \(E\) its real span, with \(s=\operatorname{rank}\Gamma\). We have \(s\ge1\) since \(V\) is nonconstant. Write \(Q\) for the time-scaled invariant dual metric on \(E\), \(D\) for its polarization, and \(\rho\) for the orthogonal projection to \(E\) of the half sum of positive roots of \(G\). By the Casimir formula, including the central torus contribution, the multiplier on \(H_\lambda\) is
\[
                b_\lambda=e^{Q(\rho)-Q(\lambda+\rho)}.              \tag{2}
\]
Projection of the half sum does not change this difference of quadratic forms.

Multiplication by the observed functions has finite displacement on \(\Lambda\). Indeed, by equivariance, if the projection of a product to \(H_\mu\) from \(H_\lambda\) is nonzero, then \(\mu\) occurs in a tensor product of \(\lambda\) with one of the finitely many observed types. The Weyl character formula implies a fixed bound on \(\|\mu-\lambda\|_D\), as proved in (4)–(5) of [Theorem L](duality_max_groups.md). In detail, after multiplication by the Weyl denominator the strictly dominant exponent \(\mu+\rho_G\) must equal \(w(\lambda+\rho_G)+v\) for a Weyl element \(w\) and an observed weight \(v\), where \(\rho_G\) is the original half sum. The distance between two dominant points does not exceed the distance between one of them and any Weyl translate of the other, by reflecting across violated simple walls. Thus the bound is at most the greatest norm of an observed weight.

Let \(F_m\) be the span of ordinary products of at most \(m\) band functions on \(Y\), including 1. It is \(G\)-invariant, finite dimensional and hence a sum of whole summands \(H_\lambda\) by multiplicity one. Thus \(KF_m=F_m\), and the positive-step half words of length at most \(m\) span exactly \(F_m\) by induction. Every \(H_\lambda\) occurs eventually, by polynomial density from separation. The dimension of \(F_m\) is at least \(\binom{m+d}{d}\), using \(d\) real band members that form local coordinates. Its highest weights are bounded in size by \(C(1+m)\), hence the eigenvalues of the Laplacian occurring there are bounded by \(C'(1+m)^2\). The [ordinary compact Weyl counting upper bound](https://www.staff.science.uu.nl/~ban00101/geoman2017/weyl_law.pdf#page=1) gives \(\dim F_m\le C''(1+m)^d\). This proves assertion 1.

## 3. A finite block of observed operations with guaranteed shifts

Take a real orthonormal basis \(u_i\) of \(V\) and write \(\Pi_\lambda\) for the orthogonal projection onto \(H_\lambda\). On operators commuting with \(G\) put
\[
                      \mathcal C(T)=T+\sum_i M_{u_i}T M_{u_i}.
\]
The basis sum is invariant under orthogonal changes of basis, so \(\mathcal C(T)\) still commutes with \(G\). Every such operator acts by scalars on the \(H_\lambda\), by multiplicity one. Let \(A_{\mu\lambda}\) satisfy
\[
                     \mathcal C(\Pi_\lambda)
                              =\sum_\mu A_{\mu\lambda}\Pi_\mu .
\]
The coefficients are nonnegative, of bounded displacement by Section 2, with \(A_{\lambda\lambda}\ge1\). At distinct labels, \(A_{\mu\lambda}>0\) is equivalent to a nonzero matrix entry from \(H_\lambda\) to \(H_\mu\) under some observed multiplier. This follows by summing squared norms on compressing to \(H_\mu\). In particular the support is symmetric. Also
\[
     \sum_i\|\Pi_\mu M_{u_i}K h\|^2
          =\sum_\lambda (A_{\lambda\mu}-\mathbf1_{\lambda=\mu})
                               b_\lambda^2\|\Pi_\lambda h\|^2 .     \tag{3}
\]
Consequently a nonzero component of **any** vector at \(\lambda\) can be advanced along a support edge by an actual observed word of length one without being cancelled by the other components. A loop can use the unit.

Choose distinct nonzero weights \(\eta_1,\ldots,\eta_t\in\Lambda\) generating \(\Gamma\) as an integer group. A finite list exists because a subgroup of a finite rank free abelian group is finitely generated, and each group generator is a finite expression in \(\Lambda\). Choose \(L_0\ge1\) so that every \(H_{\eta_j}\) is in \(F_{L_0}\). For every \(\lambda\in\Lambda\), the product of highest vectors gives a nonzero component at \(\lambda+\eta_j\) after multiplication by a member of \(F_{L_0}\). Expanding it in products of observed functions and inserting the finite intermediate decompositions gives at least one path of support edges of length at most \(L_0\) from \(\lambda\) to \(\lambda+\eta_j\). The reverse path is present as well.

Now make the fixed operator transformation
\[
                 \mathcal B=(T\mapsto K\mathcal C(T)K)^{L_0}.
\]
The exponent denotes iteration. On scalar sequences this is the nonnegative matrix \(B=(\operatorname{diag}(b_\lambda^2) A)^{L_0}\), with bounded displacement. Its support contains every shift \(+\eta_j\), and the reverse \(-\eta_j\) whenever the lower endpoint belongs to \(\Lambda\), by the preceding paths and loops. Extend the matrix by zero to the other points of \(\rho+\Gamma\). In integer coordinates of \(\Gamma\) let \(\Sigma\) be a fixed finite list containing every possible displacement of \(B\), and put \(S=\{\pm\eta_1,\ldots,\pm\eta_t\}\). The crucial feature is that \(S\) spans and has guaranteed edges sufficiently far inside the additive set. We allow arbitrary additional moves in \(\Sigma\). No explicit product formula for the spherical functions is assumed.

## 4. Eliminating unknown extra moves by local linear relations

The filter in [Q3](duality_max_quotients.md) used all available letters as a template. Here some shifts are only possible at certain labels. The following refinement uses just a generating subset of guaranteed moves as the template, while eliminating paths containing other moves unless they extend to one common lattice isometry. This section gives the construction independently.

Write \(z=\lambda+\rho\) and \(Z(z)_i=e^{-2D(z,e_i)}\) for a basis of \(\Gamma\) in integer coordinates. Let \(\mathcal I\) be the group of \(D\)-isometries preserving \(\Gamma\). It is finite because each basis element has only finitely many lattice images of its fixed norm. We will use a fixed finite set of nonzero vectors \(\mathcal D\subset\Gamma\) specified in the proof.

**Lemma MH1.** For any fixed \(C_0>0\), using linear combinations of observed words in \(M_uK\) of length at most \(C_1 k\), we can produce scalar operators on the \(H_\lambda\) with scalar
\[
             b_\lambda^{N+1}\sum_{g\in\mathcal I}
                         W_{g,k}(z) P_0(Z(g^{-1} z))                \tag{4}
\]
for every Laurent polynomial \(P_0\) of coordinate exponents bounded by \(C_0 k^2\) in absolute value. Here \(N=O(k)\), and the weights \(W_{g,k}\ge0\) are independent of the polynomial. For some fixed \(C_2\) the identity weight is strictly positive whenever
\[
 \begin{split}
    &|D(z,h)|> C_2 k \quad(h\in\mathcal D),\\
    &\lambda=\lambda_0+\sum_{j=1}^t m_j\eta_j,\qquad
                   \lambda_0\in\Lambda,\quad m_j\ge C_2 k
                         \text{ integers}.
 \end{split}                                                        \tag{5}
\]
The two constants and the finite exceptional list need not be uniform when the source or observed band changes.

**Proof.** Temporarily use the scalar space indexed by \(z\in\rho+\Gamma\), with \(K_0\) diagonal \(e^{-Q(z)}\). Consider the schedule
\[
       K_0^{t_1} B K_0^{t_2-t_1} B\cdots B K_0^{N-t_h},
                         \qquad 0\le t_1<\cdots<t_h<N .
\]
For a possible path \(W=(w_1,\ldots,w_h)\in\Sigma^h\) starting at \(z\), list the shifts in operator order from the left. Denote the product of their \(B\)-entries, read from the right, by \(c_W(z)\), zero for invalid paths. It is nonnegative and independent of the schedule. Define
\[
    a_{W,i}=Q(w_i)+2D\left(w_i,\sum_{l>i}w_l\right),
                  \qquad E_{W,i}(z)=a_{W,i}+2D(z,w_i).
\]
As in Q3, telescoping gives the contribution at \(z+\sum_i w_i\)
\[
                   c_W(z)e^{-NQ(z)-\sum_i t_i E_{W,i}(z)}.          \tag{6}
\]

Choose the same finite template sublist as in Q3, now with \(S\). First list every element of \(S\), then all pairs \((v,v)\) for \(v\in S\), then all triples \((v,w,v)\) for ordered \(v,w\in S\). The sublist sums to zero. Append a final letter \(b\in S\) to make a block of sum \(b\). Take \(k\) such blocks for each \(b\in S\), in consecutive groups by \(b\). This gives a full template \(V=(v_i)\) of length \(h=O(k)\) and endpoint zero. Every block spans \(\Gamma\). In particular there are at least two blocks.

For every consecutive pair of blocks, let \(I\) consist of their positions. These windows have bounded length and adjacent ones overlap in one spanning block. Consider any candidate short pattern \(W_I\) on this window. Regard \(V_I,W_I\) as matrices with the corresponding shifts as columns. If \(W_I\) is not one common isometry applied to \(V_I\), there is a vector \(d\in\mathbb Z^I\) with
\[
         W_I d=0,\qquad
         V_I d\ne0\ \ \text{or}\ \
                \langle a_{W_I}-a_{V_I},d\rangle\ne0 .             \tag{7}
\]
Here the \(a\)'s on short patterns are computed using only suffixes within the window. We prove this claim explicitly.

* If \(\ker W_I\not\subseteq\ker V_I\), use an integer witness by rational row reduction, since all coordinates are integral.
* Otherwise \(V_I\) has full rank \(s\) and \(W_I\) has at most that rank. Their kernels must coincide, so \(W_I=L V_I\) for an invertible real linear map \(L\). If \(L\) fails to preserve some \(Q(v)\), use the difference of the two position vectors of the sublist \((v,v)\). It is in both kernels and gives \(2Q(Lv)-2Q(v)\) in the last expression of (7). If all those norms agree but some pairing differs, use the two outside positions of \((v,w,v)\), giving \(2D(Lv,Lw)-2D(v,w)\). Agreement of every such pairing would make \(L\) an isometry by spanning, proving (7).

For each bad pattern choose one witness \(d\), extended by zero to all positions outside the window, and set \(a=\langle a_{W_I},d\rangle\). Apply to the schedule the difference operator
\[
             (\mathcal T_d-e^{-a}I)^2,\qquad
                   (\mathcal T_d F_0)(t)=F_0(t+d).                 \tag{8}
\]
This annihilates every full path with this short pattern. Indeed \(W_I d=0\) removes both the initial frequency and the entire suffix after the window from \(\langle E_W(z),d\rangle\). For the template the same difference is a nonzero constant squared if \(V_Id=0\), by (7). Otherwise the possible zero requires
\[
                  2D(z,V_Id)=a-\langle a_V,d\rangle .              \tag{9}
\]
The right side has magnitude \(O(k)\), since the full suffix is of length \(O(k)\) and the witnesses are chosen from a finite fixed list. Take \(\mathcal D\) to include every nonzero \(V_I d\) that arises. Both the short template and the short candidate run through fixed finite lists, independent of \(k\). Add to \(\mathcal D\) all nonzero vectors \(g v-v\), \(g\in\mathcal I,\ v\in S\), for later use.

Apply (8) over every bad pattern of every window. All shifts of schedules commute. Each time coordinate belongs to at most two windows and therefore moves by at most a constant \(D_0\) in the expanded expression. This constant may be large but is fixed before \(k\) varies. A slack of \(D_0+1\) at each end and baseline spacing \(2D_0+2\) between positions guarantee valid schedules throughout.

Every surviving path has \(W_I=g_I V_I\) on every window. Each \(g_I\) maps \(\Gamma\) into itself by generation, hence onto itself because its determinant has magnitude one. Adjacent windows agree on a spanning block and therefore have the same isometry. Hence \(W=gV\) for one \(g\in\mathcal I\) and the endpoint is zero. Such a path has \(E_{gV}(z)=E_V(g^{-1}z)\). The nonnegative factors \(c_{gV}(z)\) need not coincide. At \(g=I\), all template edges are present under the second condition of (5) if \(C_2\) is large enough. In fact any suffix uses at most \(h\) signed generators, leaving nonnegative coefficients of the \(\eta_j\) in that condition. Their partial sums added to \(\lambda_0\) belong to \(\Lambda\) by additivity. At the identity the factors of (8) are also positive by (7), (9) and the first condition in (5).

Remove the common nonzero scalar \(e^{-\sum_i t_i a_{V,i}}\) after the comparisons. The remaining variable factor on the path \(gV\) is \(Z(g^{-1}z)^{\sum_i t_i v_i}\). Starting from the spaced baseline, give each group of \(k\) blocks an extra reserve of \(J_0k\) steps before the next group, also reserving this amount past the final group. Increase all times in a block by the same integer from zero through \(J_0k\), nondecreasing within each group. The total shifts over the \(k\) blocks in a group run through every integer between zero and \(J_0 k^2\). Thus the exponents \(\sum_i t_i v_i\) run through a fixed baseline plus \(\sum_{b\in S}n_b b\), \(0\le n_b\le J_0 k^2\). Because \(S=-S\) generates \(\Gamma\), a fixed sufficiently large \(J_0\) covers the coordinate cube of radius \(C_0 k^2\). Absorb the positive baseline monomial into the weights. This proves the scalar polynomial assertion with \(N=O(k)\).

To implement the scalar calculation by actual words, start the operator transformation at \(T=K\). The heat shifts on scalar sequences are left composition by \(K\), with a common factor \(e^{Q(\rho)}\) per shift in comparison to \(K_0\), by (2). Each \(B\) is implemented by \(\mathcal B\). Starting from an operator with at least one trailing \(K\), the transformation \(T\mapsto K\mathcal C(T)K\) puts one heat step on each side of the inserted pair. The initial \(K\) separates the innermost pair, and every successive pair is again separated from all inner insertions. Expanded words use only \(M_uK\) and \(K\), with total length \(N+1+2L_0 h=O(k)\). Because the surviving scalar shifts have zero endpoint, the starting coefficient \(b_\lambda\) is multiplied by the external heat factor \(b_\lambda^N\), giving (4). The internal heat factors of \(\mathcal B\) were already included in the nonnegative \(c_W(z)\). \(\square\)

## 5. Moving any occupied component and isolating many of them

Fix an integer \(k\ge1\). Every starting \(\lambda\in\Lambda\) can be moved to a label satisfying (5) by a path of \(O(k)\) edges of \(A\), almost independently of \(\lambda\). First add \(\lceil C_2 k\rceil\sum_j\eta_j\). Choose a fixed \(\eta=\sum_j b_j\eta_j\) with positive integer coefficients \(b_j\) such that \(D(\eta,h)\ne0\) for all \(h\in\mathcal D\). Such a choice exists because the \(\eta_j\) span and a finite union of proper linear hyperplanes cannot cover the positive integer grid. After the first addition, a further \(m\eta\), \(0\le m\le C_3 k\), avoids every remaining slab in (5). Each \(h\) forbids at most \(1+2C_2 k/|D(\eta,h)|\) integers \(m\), giving a fixed sufficient \(C_3\). All additions are made by the guaranteed paths of Section 3. Each of the chosen paths in \(A\) can be followed by actual observed words on any vector with nonzero component in the starting label, by (3). In particular its total displacement has a uniform bound \(C_4 k\) independent of \(\lambda\).

For a site let \(h_x\) be the reached continuum row in [Q1](duality_max_quotients.md), with support \(\mathcal S_x=\{\lambda+\rho:\Pi_\lambda h_x\ne0\}\). The implication that any length-\(m\) word on this row belongs to the span of the rows in its \(m\)-ball uses just positive-gap Gram agreement. We now prove that if \(\mathcal S_x\) contains \(k\) points whose \(\mathcal I\)-orbits have pairwise \(D\)-distance greater than \(C_5 k\), then
\[
                       |B_{\lceil C_6 k\rceil}(x)|
                                  \ge k\binom{k+d}{d}.              \tag{10}
\]

Use a fixed bound \(R_0\ge1\) for the one-step displacement under the observed multipliers. A ball of \(D\)-radius \(2R_0 k\) lies in a coordinate cube of radius \(R_1 k\) for an integer \(R_1\). Use MH1 with \(C_0=|\mathcal I|(R_1+1)\). Increase \(C_2\) there if necessary so that \(C_2>4R_0\max_{v\in S}\|v\|_D\). For a point \(z\) satisfying (5), every nontrivial \(g\in\mathcal I\) has \(\|gz-z\|_D>4R_0 k\), by pairing the difference against a \(v\in S\) moved by \(g^{-1}\). From each chosen support point use the preceding movement argument separately, getting a vector in the span of words on \(h_x\) of length \(O(k)\) with nonzero component at a center \(z_i\) satisfying (5). Take \(C_5>2C_4+4R_0\). The resulting orbits of distinct centers are then mutually more than \(4R_0 k\) apart. This order of choices avoids any dependence of the required interpolation degree on the displacement used to reach a regular center.

For each \(i\) interpolate a Laurent polynomial \(P_i\) equal to one at \(Z(z_i)\) and zero at \(Z(p)\) for all other points \(p\) in the union
\[
              \bigcup_{g\in\mathcal I,\ j\le k}
                    (g^{-1}z_j+[-R_1 k,R_1 k]^s_{\mathbb Z}).
\]
Here the offsets, not the centers, are integral. The construction is the one in [Q5](duality_max_quotients.md). On each cube of radius \(b=R_1 k\) the Laurent exponents of the same radius interpolate, by the strict positive definiteness of \(\exp(2D(u,v))\) on the offsets after column rescaling. A cube containing \(z_i\) gives its cardinal polynomial. On a cube missing \(z_i\) choose a cardinal polynomial nonzero at \(z_i\) and multiply by one coordinate difference vanishing at its own node but not at \(z_i\). Normalize the product of all these factors. This uses coordinate degree at most \(|\mathcal I|k(R_1 k+1)\le C_0 k^2\). For a valid point near \(z_j\), the transformed offset \(g^{-1}(p-z_j)\) is integral and bounded by the same coordinate radius, as \(g\) is an isometry preserving \(\Gamma\).

Apply (4) with \(P_i\) to the vector obtained at the \(i\)-th center. Within the union of \(2R_0k\)-balls about the \(z_j\), the resulting vector has just its nonzero component at \(z_i\). The identity term there is strictly positive, and all nonidentity orbit points lie outside the test neighborhoods. Apply all length-\(k\) words in the observed letters and project only for the independence test to the union of the \(R_0 k\)-balls. No uncontrolled frequency can reach these smaller balls. The output within them is the whole output obtained from the isolated nonzero block. Different centers have disjoint tested supports.

Each isolated nonzero block produces at least \(\binom{k+d}{d}\) independent outputs by [the polynomial shadow estimate CG](curvature_growth.md). For its hypotheses, \(d\) real observed functions are algebraically independent by the local coordinates of Section 2. Every vector in the isolated block and all its successors are finite sums of analytic matrix coefficients, so no nonzero such vector is annihilated by a nonzero polynomial in these functions. The shadow inequality can therefore be applied after each injective heat step as in Sections 2–3 of CG. The row-span implication now gives (10).

## 6. From local sparsity to a strict lower bound

Assume the uniform ball envelope of Theorem MH and suppose (1) fails. Some subsequence has \(L(2^j)/2^j\to0\), since an eventual strictly positive lower bound would force (1). Take \(k=\lfloor(2^j-2)/C_6\rfloor\) at one sufficiently large such index. Then (10) contradicts the envelope at every center if its separated family exists. A maximal separated family has fewer than \(k\) members per row. Balls of fixed radius \(C_5 k\) about all their orbit points cover the support, since the group acts isometrically. A translated lattice has uniformly finite counts in a fixed-radius ball. Thus for one finite \(T\)
\[
                           |\mathcal S_x|\le T\quad\text{for all }x.
\]
In particular a polynomial in \(K\) of degree at most \(T\) isolates the unit from every row, because it has constant coefficient one and the constant multiplier is simple. Thus each radius-\(T\) ball has rows spanning the unit.

Use the rank count of Section 6 of [Theorem L](duality_max_groups.md). In detail \(F_m\) lies in the span of the rows in every \((T+m)\)-ball. Write \(g_m=\dim F_m-\dim F_{m-1}\), with \(F_{-1}=0\). Every such ball contains at least \(g_m\) sites whose rows project nontrivially on \(F_m\ominus F_{m-1}\). Each row can be counted for at most \(T\) different \(m\), since these spaces are disjoint unions of whole irreducible summands. Counting toward centers in \(B_R(o)\) gives
\[
 \frac{|B_{2R+T}(o)|}{|B_R(o)|}\ge
       \frac1{CT}\sum_{m=0}^R\frac{g_m}{(1+T+m)^d L(1+T+m)}.
\]
The partial sums of \(g_m\) dominate \(\binom{m+d}{d}\). By summation by parts this sum is at least the one with \(g_m\) replaced by \(\binom{m+d-1}{d-1}\). The latter diverges by dyadic grouping when (1) fails. Iteration of the eventual bound \(|B_{3R}|/|B_R|>3^{d+2}\) then contradicts the earlier subsequence. This proves (1), and Euclidean packing at separation \(a\) gives \(n\ge d+1\). \(\square\)

## 7. Why the branching coordinates compress to exactly \(d\)

Use the finite covering group in part 3, acting on \(Y\) through \(G\). The multiplicity-one property is unchanged for the pullback representations. Use a Gelfand–Tsetlin branching chain on each nonabelian factor, with one side of the chain because \(H_\lambda\) itself occurs only once. Retain a signed top frequency on each torus factor. The precise representation inputs and the verification for the \(SU(m)\supset U(m-1)\) embedding are in [Theorem L, Section 7](duality_max_groups.md). We use [Molev, Theorem 2.1 and Section 4](https://arxiv.org/pdf/math/0211289) for the interlacing rules, including the half-integral spin representations.

Let \(\mathcal P\subset\mathbb Z^b\) be the set of all actual arrays of highest weights along the chains, including the top highest weights of all occurring \(H_\lambda\), with integer coordinates on the weight lattices. The integer \(b\) can greatly exceed \(d\). Every such array determines a one-dimensional line because each restriction is multiplicity-free and the last representation is a torus character. Distinct arrays give orthogonal lines. For every \(m\), the arrays at an individual top weight \(\lambda\) count \(\dim H_\lambda\) exactly.

**The set of arrays is closed under addition.** Top weights add by Section 2. All the lower interlacing conditions survive coordinatewise addition. In the unitary chains they are linear inequalities. For \(SU(m)\) use the lift to a highest weight with final coordinate zero. This lift is additive, and the determinant twist \(\mu\mapsto\mu-(|\lambda|-|\mu|)\mathbf1\) at the first subgroup is additive in the two rows, with \(|\cdot|\) here denoting coordinate sum. In the orthogonal chains an absolute value of the last coordinate in an interlacing bound is handled by the triangle inequality. The common integer or half-integer parity of consecutive spin rows also survives addition. Any fixed doubling or change to lattice-basis coordinates is linear. The allowed top set already accounts for any kernel of the covering homomorphism.

Put
\[
                         t=\dim_\mathbb R\operatorname{span}\mathcal P.
\]
Choose \(t\) independent arrays from \(\mathcal P\). All their nonnegative integer combinations of total degree at most \(k\) are distinct actual arrays by additivity. Their top highest weights are \(O(1+k)\), since the selected list is fixed. Thus their eigenfunctions have Laplace energies bounded by \(C(1+k)^2\). The compact Weyl upper bound on \(Y\) now implies
\[
                         \binom{k+t}{t}\le C'(1+k)^d,
                         \qquad t\le d.                            \tag{12}
\]
This argument counts matrix coefficient lines of the actual homogeneous space. Merely counting possible dominant weights of the ambient group would give a different bound.

For a nonzero coefficient \(\langle v_j,v_p v_i\rangle\) among normalized line vectors, with \(p\) observed, every subgroup type of \(v_j\) occurs in the tensor product of the corresponding subgroup types of \(v_i\) and \(v_p\). This follows by subgroup equivariance of multiplication and the fact that each line lies in its specified isotypic component for every intermediate subgroup. The Weyl character estimate in Section 2, applied on each subgroup, bounds the coordinate changes by constants because the observed list is finite. Every observed band is a sum of entire top types. Thus no choice of observed basis outside the lines is required to establish these bounds.

Use an integer basis of the group generated by \(\mathcal P\) to express its points by \(t\) integer coordinates. This linear change on their real span preserves bounded changes up to a constant. Complex conjugation takes each specified type to its dual, by the linear involution \(-w_0\) on its highest weight, and acts by negation on a torus. Thus it permutes the arrays by a single linear involution preserving this integer group. Fold by the involution using the finite face construction of [Theorem D, Section 7.1](duality_max.md). Explicitly, triangulate the boundary of a full invariant polytope by flags of faces, take the cones and use the coordinates along the face centroids in order of face dimension. This gives a continuous invariant Lipschitz map with finitely many invertible linear pieces. Taking coordinatewise floors gives nonnegative integer labels of uniformly bounded multiplicity. In a conjugate pair of lines or a fixed line take a real orthonormal basis. The common folded label remains valid, since every nonzero real triple contains a nonzero complex term among the fixed conjugate choices.

We have proved the bounded-change, bounded-multiplicity condition of Theorem D with \(t\le d\) label coordinates. In fact \(t=d\). One proof is to start with the constant line and take products of length at most \(k\). The bounded-change rule permits only \(O((1+k)^t)\) final real lines, whereas \(\dim F_k\ge\binom{k+d}{d}\). This matches (12).

Apply [Theorem D](duality_max.md) at \(r=d\), or [E](duality_max_growth.md) and [F](duality_max_embedding.md) when the growth envelope is imposed. They construct the exact reversible systems with the stated completeness and fixed positive spacing. This proves Theorem MH. \(\square\)

## 8. What is needed beyond this class

The lower theorem allows arbitrary simple types of the acting group. Multiplicity one makes the invariant contractions scalar on the irreducible blocks and permits the direct rank count by whole blocks. [Theorem NH](duality_max_multiplicities.md) removes that restriction for the lower bound by using a positive matrix calculation and a reversed path. [Theorem IH](duality_max_indefinite.md) treats invariant metrics beyond the normal case under a different weight condition. The upper theorem needs the bounded-change chains of Section 7 or another proof of the same labeling condition. No assertion of such chains for all compact groups is made. The low-band data identify the effective dimension \(d\) by the positive-step Gram rank, while the ambient homogeneous dimension can be larger if the observations factor through an additional quotient.
