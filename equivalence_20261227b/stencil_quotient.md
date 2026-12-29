# The sharp common-stencil threshold for flat quotient bands

This completes the [unfinished stencil argument](../dimensions_20261227/growth_max_quotient_draft.md). The lower bound allows a single arbitrary real Fourier sum and the unit. In particular, no individually observed character, coordinate cosine, free action on the reduced torus, or rationality of the metric is required.

## 1. Result and scope

Use the fixed positive heat step on a closed flat manifold and a complete finite spectral cutoff containing a nonconstant function. Lift the observed functions to a finite covering torus. Write \(S\) for the union of their nonzero Fourier frequencies, \(\Gamma=\langle S\rangle_{\mathbb Z}\), and \(r=\operatorname{rank}\Gamma>0\). By [Q, §§2, 6–7](../dimensions_20261227/duality_max_quotients.md), one can work on the angle torus of \(\Gamma\), with Haar probability and
\[
 K\chi_p=e^{-Q(p)}\chi_p,\qquad Q(p)=D(p,p),\qquad p\in\Gamma\simeq\mathbb Z^r,
\]
for a real positive definite form \(D\). The growth degree of the unit-wait half-word Gram ranks recovers \(r\) intrinsically.

**Theorem SQ.** Compare all stationary words of every length with strictly positive integer waits by one unital band isometry, including the restricted step and the complete cutoff. The microscopic systems are countably atomic reversible probability chains with positive masses and bounded observed functions.

1. On all of \(a\mathbb Z^n\), \(a>0\) fixed, with the same finite support of displacements at every site, existence is equivalent to
   \[
                              n\ge r+2.
   \]
   Above and at the threshold every sufficiently large integer box of displacements is possible. The probabilities can vary with the site. The full visible rank four case has minimum six.
2. On general support graphs write \(B_R(x)\) for a ball in steps. For finite nondecreasing \(L\ge1\), the two requirements
   \[
      \sup_x |B_R(x)|\le C R^{r+1}L(R)\quad(R\ge1),\qquad
      \ker P\cap c_{00}=\{0\}
      \tag{1}
   \]
   are jointly attainable exactly when \(\sum_{j\ge0}L(2^j)^{-1}<\infty\). If the sum diverges and the ball bound holds, **every** ball of some fixed finite radius supports a nonzero null vector of \(P\). The radius is uniform for given growth bound and continuum probes.
3. Both conclusions hold for a finite list of real trigonometric polynomials and \(1\) on any flat torus if only their inner products and positive-gap words are requested, with no completeness assertion on that list. In the lower direction the argument uses only one real linear combination with support \(S\) and the unit.

The sum criterion concerns abstract graphs. The first assertion concerns existence with a common stencil, without prescribing its smallest size. All statements concern exact matching of the specified observations. No pullback between the underlying point sets is imposed.

## 2. Rows, null defects and a growth subsequence

Choose a real observed combination of mean zero
\[
                f=\sum_{s\in S}c_s\chi_s,\qquad c_s\ne0,
                \qquad S=-S .
\]
This is possible by avoiding finitely many proper real subspaces. Let \(g\) denote its discrete image. On the reached Hilbert space the half-word isometry of [Q, Lemma Q1](../dimensions_20261227/duality_max_quotients.md) gives rows \(h_x\) of constant Fourier coefficient one. With \(a_x(p)=\widehat h_x(p)\) and \(\mathcal W_N\) the words of length at most \(N\) in \(K,M_fK\), including the identity, one has
\[
 \mathcal W_N(h_x)\subseteq\operatorname{span}\{h_y:y\in B_N(x)\},
 \qquad
 d_y(p)=g(y)a_y(p)-\sum_{s\in S}c_s a_y(p-s),\qquad
 P d_\bullet(p)=0 .
 \tag{2}
\]
Indeed \(K h_x=\sum_y P(x,y)h_y\) and \(M_fK h_x=\sum_y P(x,y)g(y)h_y\). No single frequency needs to lie in the reached space.

Call a ball clean if it contains no support of a nonzero finitely supported null vector. If \(B_{2N+2}(x)\) is clean then
\[
       \dim \operatorname{span}\{d_y:y\in B_N(x)\}
           \le q_N(x):=\frac{2|B_{2N+1}(x)|}{N+1}.
 \tag{3}
\]
For some \(j\in[N,2N]\) the two layers \(j,j+1\) contain at most the right side in total. A null function zero on those layers can be truncated to \(B_{j-1}(x)\) while remaining null, so vanishes also on \(B_N(x)\). This gives linear determination by those layers simultaneously for all coefficients in (2), as in [GK, §2](../dimensions_20261227/growth_max_stencil_kernel.md).

Assume henceforth the ball bound in (1) with divergent sum. There are arbitrarily large \(b\) with \(L(2^b)\le b^2\). For any fixed \(A>0\), taking integer \(k\) of order \(2^b\) with \(2\lceil Ak\rceil+3\le 2^b\) gives
\[
     \sup_x|B_{2\lceil Ak\rceil+3}(x)|=o(k^{r+2}),
     \qquad \sup_x q_{\lceil Ak\rceil}(x)=o(k^{r+1}).
 \tag{4}
\]
Only finitely many such scales will be fixed, one after another. Constants at later stages may depend on earlier choices.

## 3. Filters on affine slices with a uniform initial margin

For a rational real direction \(V\) let
\[
  V_{\mathbb Z}=V\cap\Gamma,\quad
  L_V=\{u\in\Gamma:D(u,V)=0\},\quad m=\operatorname{rank}L_V,
  \quad h=r-m .
\]
Use directions satisfying \(V_{\mathbb Z}=\{p\in\Gamma:D(p,L_V)=0\}\). This holds for the full space and is preserved by intersections and by adding integral pairing equations and taking the real span of their lattice solutions. Indeed the equations defining the subgroup already belong to the annihilator of its real span. Proper inclusions of such directions strictly increase \(h\), by saturation and reversal of the annihilator inclusions. Always \(\dim V\le h\).

Set
\[
  \mathcal D=(S-S)\setminus\{0\},\quad G=\{\gamma\in O(D):\gamma S=S\},
  \quad z(p)^w=e^{-2D(p,w)} \quad(w\in\Gamma).
\]
The finite group \(G\) acts integrally and the tuple \(z(p)\) is injective. On a slice \(A=p_0+V_{\mathbb Z}\) of positive \(h\), call the pairings with \(b\in\mathcal D\cap L_V\) normal. They are constant on \(A\). Call the slice good when their absolute values exceed \(T_V\), chosen below solely from \(V,D,S\). With no normal pairings this is automatic.

**Filter lemma.** For each good slice and integer \(k\ge1\) there are \((k+1)^m\) candidate endpoints
\[
              u=Bk b_1+\sum_{i=1}^{m} j_i b_i,\qquad
                     0\le j_i\le k,\qquad b_i\in L_V,
 \tag{5}
\]
with the \(b_i\) independent, or just \(u=0\) when \(m=0\). For any prescribed fixed \(C_0\) one can realize, in words of length at most \(C_1 k\), the operators
\[
 \chi_p\longmapsto e^{-NQ(p)}
       \sum_{\gamma\in G}\alpha_{u,\gamma}
         H_{u,k}(\gamma^{-1}p)\,F(z(\gamma^{-1}p))\,\chi_{p+\gamma u}
 \tag{6}
\]
for every Laurent polynomial \(F\) with coordinate exponents bounded in modulus by \(C_0 k^2\). Here \(N\), the nonzero constants \(\alpha_{u,\gamma}\), and the Laurent polynomial in \(z(p)\) denoted by \(H_{u,k}(p)\) are independent of \(F\) for each endpoint. At least one \(p_*\in A\) has trivial \(G\)-stabilizer and \(H_{u,k}(p_*)\ne0\). At fixed \(k\) and direction the exponent sets lie in a fixed finite set independent of the offset.

**Proof.** Use the schedule and comparison polynomials of [Q, Lemma Q3, equations (9)–(12)](../dimensions_20261227/duality_max_quotients.md). Recall that a block \((A_0,s)\) is a fixed zero-sum list followed by \(s\), of length \(m_0\). The first sublist of \(A_0\) is a permutation of \(S\), followed by repeated pairs and triples \((v,v)\), \((v,w,v)\) for all respective choices. In any concatenation of these blocks the comparisons at index distances at most \(2m_0\) force every surviving list to be the image of the whole template by one common \(\gamma\in G\). Distinct letters in the first sublist must remain distinct, the same permutation must apply on adjacent blocks, and the repeated pairs and triples force all norms and pairings. This argument uses no condition on the total endpoint. The squared comparison polynomials have a fixed finite set of excluded energy differences and require bounded scheduling slack per position.

For \(m>0\) choose \(m\) independent lattice vectors \(b_i\) in the open cone of \(\operatorname{span}_{\mathbb R}L_V\) whose pairings with all normal \(b\) have the signs of \(D(p_0,b)\). The orthogonal projection of \(p_0\) onto that span witnesses nonemptiness. When there are no signs to prescribe, use any lattice basis. Choose one such list per sign pattern. Express each \(b_i\) by a fixed finite string of blocks, possible because \(S=-S\) generates \(\Gamma\). In **application order**, from right to left, first run \(Bk\) strings for \(b_1\), then the zero-sum middle template of Q3 with \(k\) blocks for each \(s\in S\) in consecutive groups, then \(j_i\) strings for each \(b_i\). Omit both outside portions for \(m=0\).

For template letters \(v_i,v_j\), \(i<j\), \(j-i\le 2m_0\), the energy difference in the comparison is
\[
    2D\left(p+\sum_{\ell>j}v_\ell,v_i-v_j\right)
       + Q(v_i)-Q(v_j)+2D\left(v_i,\sum_{i<\ell\le j}v_\ell\right).
 \tag{7}
\]
The terms outside the leading pairing have a common absolute bound. For equal letters the template value is expressly omitted from the roots. For a normal difference \(b=v_i-v_j\), the completed outside strings increase the signed pairing, while an incomplete string loses at most a fixed amount. In the middle the entire excursion in any such pairing is bounded by \(Ck\) for a constant independent of \(B\). Choose \(B\) with \(B|D(b_1,b)|> C\) for every normal \(b\) and each pattern having normals. Thus the signed pairing of the suffix in (7) costs at worst a fixed loss at every position, uniformly in \(k\). Choose \(T_V\ge1\) larger than that loss plus the local bound and the absolute values of all excluded differences. For nonnormal \(b\) choose \(p_*=p_0+t v\) with \(v\in V_{\mathbb Z}\) avoiding the finitely many kernels \(D(v,b)=0\) for nonnormal \(b\), and take an integer \(t\) sufficiently large for this template. All nonnormal comparisons then avoid the roots. The distinct \(D(p_*,s)\) give trivial stabilizer.

For the quadratic exponent range, space all insertion times with the fixed slack required by the comparison polynomials. In each middle group allow nondecreasing common shifts of the \(k\) blocks in written order, each in \([0,Jk]\), reserving that much extra slack at the end of the group. The final outside portion in written order starts after all these reserves. The shift sums fill every integer from \(0\) to \(Jk^2\) in each group independently. Thus the variable exponent is \(\sum_{s\in S}n_s s\), \(0\le n_s\le Jk^2\), covering the desired cube for fixed sufficiently large \(J\). A common \(N=O(k)\) fits all schedules. The baseline monomial times the comparison product gives \(H_{u,k}\). The schedule scalar from the constant energy increments is common to all surviving images and can be divided out. The products \(\alpha_{u,\gamma}=\prod_i c_{\gamma v_i}\) need not be equal. Formula (6) follows from Q3's telescoping energy identity. The finite word combinations act on arbitrary \(L^2\) inputs. This proves the lemma.

**Reducing arbitrary offsets to good ones.** Suppose a vector \(w\) has a nonzero coefficient at \(p\in A\). By [Q, Lemma Q2 and the preceding Vandermonde argument](../dimensions_20261227/duality_max_quotients.md), some word \(W\) in \(K,M_fK\) of length at most a constant \(M_V\) has a nonzero coefficient in \(Ww\) at \(p+\delta\) with \(|D(p+\delta,b)|>T_V\) for all \(b\in\mathcal D\). In particular \(A+\delta\) is good. The possible words and displacements belong to finite lists independent of \(k\). If the support of \(w\) was covered by a bounded list of slices then each \(Ww\) is covered by their finitely many translations. When \(w=h_x\), subsequent words of length \(N\) on \(Ww\) use only rows in \(B_{N+M_V}(x)\). We may prove a uniform cover, or a cardinality bound, for all these good translated slices and transfer it back by a finite union. We need no single word working for all \(p\).

## 4. Separation and descent to lines

Start with the whole frequency lattice as the one-slice support cover of each row. At a given stage suppose each row has a bounded number of covering slices with directions from a fixed finite list as in §3. Choose a slice of maximal \(h>0\). Use the last paragraph of §3 and write \(w=W h_x\), \(A=p_0+V_{\mathbb Z}\) for the translated good slice. Include all translated covering slices of \(w\), with duplicates merged. Their number remains bounded and \(h\) remains maximal.

For the endpoints of (5) let \(G_V\) be the subgroup fixing \(L_V\) pointwise. It preserves \(V\) by the defining pairing property of \(V\). A contribution from a parallel slice \(p_j+V_{\mathbb Z}\) of \(w\), shifted by \(\gamma u\) in (6) and tested at \(p+u'\), \(p\in A\), requires
\[
                   u'-\gamma u\equiv p_j-p_0\pmod{V_{\mathbb Z}}.
 \tag{8}
\]
For \(u=u'\) and \(\gamma\notin G_V\), discard all these solutions. There are \(O(k^{m-1})\) for \(m>0\), since \(u\mapsto u-\gamma u\bmod V\) is nonzero on \(\operatorname{span}L_V\). Indeed if \(\gamma u=u+v\) with \(v\in V\), orthogonality and norm preservation give \(v=0\). A proper affine equation on the independent \(j_i\) has the indicated bound uniformly in its translate. For \(m=0\) this case is absent. For \(u=u'\) and \(\gamma\in G_V\) only the original slice contributes.

For distinct endpoints direct an edge from \(u\) to \(u'\) whenever (8) holds for any \(\gamma,j\). Since \(L_V\cap V=\{0\}\), each \(u,\gamma,j\) admits at most one \(u'\). The resulting directed graph has uniformly bounded out-degree. Every induced undirected subgraph therefore has bounded average degree, so greedy selection at a minimum-degree vertex retains at least \(c k^m\) endpoints without conflicts. For nonparallel covering slices \(A_j\), exclude from testing the intersections \(A\cap(A_j-u'+\gamma u)\) over all choices. These are empty or slices of strictly smaller \(h\), since maximality excludes a proper containment of \(V\) in their directions. Their number is uniformly bounded at the chosen \(k\).

The coefficient at a remaining \(p+u'\) from (6) on \(w\) is zero for \(u\ne u'\). For \(u=u'\), choose a polynomial \(F_0\) equal to one at \(z(p_*)\) and zero at \(z(\gamma^{-1}p_*)\) for all other \(\gamma\in G_V\), using a product of at most \(|G|-1\) affine coordinate factors. The finite stabilizer test of §3 makes this possible. For \(s\in\Gamma\) use
\[
  F(z)=F_0(z)\sum_{\rho\in G_V} z^{\rho s}.
\]
The orbit factor is invariant. The tested coefficient is
\[
  \widehat w(p)e^{-NQ(p)}\,H^*_{u,k}(p)
                     \sum_{\rho\in G_V} z(p)^{\rho s},
  \quad
  H^*_{u,k}(p)=
      \sum_{\gamma\in G_V}\alpha_{u,\gamma}
          H_{u,k}(\gamma^{-1}p) F_0(z(\gamma^{-1}p)).
 \tag{9}
\]
The Laurent polynomial \(H^*_{u,k}\) is nonzero on the slice at \(p_*\), even with arbitrary coefficient phases. It is independent of \(s\). The constant \(C_0\) in §3 can be chosen in advance for all exponents below, using only the fixed directions and \(G\).

We use the following zero-set fact from [GA, §3](../dimensions_20261227/growth_max_stencil_all.md). A fixed finite set of Laurent exponents gives, on \(A\), a uniformly bounded union of smaller-\(h\) slices covering the zeros of any combination not identically zero there. The allowed directions come from a fixed finite list. To see this, combine terms equal modulo \(L_V\), absorbing their constant ratios on \(A\). For a minimal vanishing subsum divide by one of its terms, writing \(p=p_0+v\). The tuple of exponent-difference characters \(e^{-2D(v,s_i-s_0)}\) belongs to a multiplicative group of rank at most \(\dim V\). The uniform bound for the nondegenerate equation with arbitrary nonzero complex coefficients is [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2). Each resulting tuple cuts out a translate of the lattice defined by the additional pairing equations, with at least one difference outside the saturated \(L_V\). This strictly lowers \(h\). Distinct characters on \(V_{\mathbb Z}\) are linearly independent, for instance by restricting to an integer direction avoiding all their pairwise difference kernels and using Vandermonde. A single nonzero term has no zeros. This proves the assertion with a bound independent of the coefficients and the offset.

Exclude the zeros in (9) of \(H^*_{u,k}\) for every retained endpoint, adding the indicated lower-rank slices to the exceptional cover. When \(h\ge2\), take \(h\) integral vectors independent modulo the rational span of \(L_V\), form their integer combinations with coefficients in \([0,k^2]\) and retain one \(s\) per \(G_V\)-orbit modulo \(L_V\). Their number is at least \(c'k^{2h}\). The orbit sums in (9) remain linearly independent on the whole slice. Different orbits have disjoint character sets there, and within an orbit coincident terms have positive constant ratios.

There are at least \(c'' k^{r+h}\) resulting word vectors. They lie in the span of rows in \(B_{\lceil Ak\rceil}(x)\) for fixed \(A\) including the initial word cost. For \(h\ge2\) choose one sufficiently large scale from (4), obtaining a nontrivial linear dependence. Test at an endpoint whose block has some nonzero coefficient. At every remaining occupied \(p\) one may cancel the factors preceding the orbit sum in (9). The resulting nontrivial exponential polynomial vanishes there. The same zero-set fact covers these points by lower-\(h\) slices. Add all earlier exceptions and transfer the cover back as in §3. Process every slice of the current maximal \(h\) using the old cover before updating it. This uses only finitely many directions and scales, independent of the row. Iterating gives a uniform bound \(T\) on the number of covering points and lines of every row. Each line has \(h=1\) and primitive integral generator in a fixed finite list. No cleanliness has been used yet.

More generally, if for integral \(s_0\in[0,r-1]\) the uniform ball sizes are \(o(R^{r+s_0+1})\) along an unbounded sequence of radii, the same descent stops at \(h\le s_0\). For \(s_0=0\) use the dependence also at \(h=1\). Fixed rescalings in the comparisons follow by monotonicity of ball size and taking \(k\) to be the corresponding integer fraction of each radius.

## 5. Transverse elimination on a remaining line, \(r\ge2\)

Keep the notation \(w=W h_x\) and \(A=p_0+\mathbb Z v\) of §§3–4 after the bounded initial move. Here \(v\) is primitive and \(m=r-1\). In (9) take \(s=l v\), \(0\le l\le k^2\). The group \(G_V\) acts on \(v\) by signs. With \(X(j)=e^{-2D(p_0+jv,v)}\), the orbit factors for these choices span all polynomials of degree at most \(k^2\) in
\[
    Z(j)=
    \begin{cases}
       X(j),&\text{if the action on }v\text{ is trivial},\\
       X(j)+X(j)^{-1},&\text{otherwise}.
    \end{cases}
 \tag{10}
\]
In the second case both signs have equal multiplicity and the symmetric Laurent sums have successive degrees \(0,1,\ldots\) by the two-term recursion. The values \(Z(j)\) are distinct on each strict side of \(D(p_0+jv,v)=0\).

**The transverse identities.** Split the lattice integrally as \(\Gamma=\mathbb Z v\oplus\Lambda\) and write its letters as \(s=a v+b\), \(b\in\Lambda\). Let \(\mathcal B\) be the set of transverse letters \(b\), and let \(E\) be the shift \(E A(u,j)=A(u,j-1)\). Put
\[
                  C_b(E)=\sum_{a:\,av+b\in S}c_{av+b}E^a .
\]
Each is nonzero. A linear functional on \(\Lambda_{\mathbb R}\) separating the distinct members of \(\mathcal B\cup\{0\}\) has a unique maximizing \(b_0\in\mathcal B\) with positive value, since \(S=-S\) spans and \(r\ge2\). Define
\[
 C(E)=C_{b_0}(E),\qquad
 \Delta=\{b_0\}\cup\{b_0-b:b\in\mathcal B,\ b\ne b_0\}.
\]
All increments in \(\Delta\) have strictly positive value. Let \(\mathcal Z\subset\Lambda\) consist of sums of at most \(T\) of these increments, including zero. This is a fixed finite set independent of \(k\).

Thin the endpoints of §4 so that the lines \(p_0+u+z+\mathbb Z v\) are pairwise disjoint as \((u,z)\) varies over retained endpoints and \(z\in\mathcal Z\). At the same \(u\) this holds by the splitting. For given \(u,z,z'\) at most one other \(u'\in L_V\) creates a collision, since \(L_V\cap\mathbb Z v=\{0\}\). A fixed positive fraction survives, still at least \(c k^{r-1}\) endpoints. Let \(N_0=\lceil Ak\rceil\) contain all words under consideration, including the initial move. For \(y\in B_{N_0}(x)\), use arrays on all \((u,j)\) with \(j\in\mathbb Z\)
\[
 A_{y,z}(u,j)=a_y(p_0+u+z+jv),\qquad
 D_{y,z}(u,j)=d_y(p_0+u+z+jv).
\]
The identity (2) becomes
\[
 C(E) A_{y,z}
   =g(y)A_{y,z+b_0}
      -\sum_{b\ne b_0} C_b(E) A_{y,z+b_0-b}
      -D_{y,z+b_0}.
 \tag{11}
\]
The sum is over \(b\in\mathcal B\). In particular ties in the original maximizing face appear in the one nonzero polynomial \(C\). We never divide by that polynomial.

Form one common finite set \(J\) of longitudinal indices. Include the exclusions for (9), which on a line are points, and every index where a covering point or nonparallel covering line of **any** row \(h_y\), \(y\in B_{N_0}(x)\), meets **any** tested line \(p_0+u+z+\mathbb Z v\), \(z\in\mathcal Z\). Each latter intersection has at most one point. Thus \(|J|\) has a uniform bound for this fixed \(k\), even though it need not be small compared with \(k^2\).

For each \(y\) call \(z\in\mathcal Z\) active if some parallel covering line of \(h_y\) equals a tested line at that \(z\). There are at most \(T\) active \(z\)'s by disjointness. An inactive \(A_{y,z}\) is supported on \(j\in J\) simultaneously for all endpoints. Expand \(C(E)^T A_{y,0}\) by (11) on active branches only, using one power of \(C\) at each expansion. Stop a branch as soon as the current \(z\) is inactive. Every path has strictly increasing transverse functional, so among the \(T+1\) offsets through depth \(T\) some offset is inactive. This is a simultaneous stop over the entire endpoint array at that \(y\).

Let \(M=\max_{av+b\in S}|a|\), \(W_0=TM\), and \(J'=J+[-W_0,W_0]_{\mathbb Z}\). Every stopped row term vanishes outside \(J'\), since it has at most \(T\) Laurent factors of width \(M\), counting unused powers of \(C\). All other terms are scalar combinations of \(E^i D_{y,z+b_0}\), \(z\in\mathcal Z\), \(|i|\le W_0\). The scalars may depend on \(y\), while the restriction and shift maps are common. By (3), whenever \(B_{2N_0+2}(x)\) is clean,
\[
 \dim\operatorname{span}\left\{
     (C(E)^T A_{y,0})|_{j\notin J'}:y\in B_{N_0}(x)\right\}
   \le |\mathcal Z|(2W_0+1)\,q_{N_0}(x).
 \tag{12}
\]

**A lower rank after the same convolution.** Write \(C(E)^T=\sum_{d\in D_0}\lambda_d E^d\) with all listed coefficients nonzero, and fix \(d_0\in D_0\). The set is nonempty since the Laurent polynomial ring is a domain. Put \(b_k=\lfloor(k^2+1)/|D_0|\rfloor\). Suppose the occupied indices \(j\) of \(w\) on \(A\) are sufficiently numerous. Choose \(b_k\) of them, denoted \(j_i\), outside \(J+[-2W_0,2W_0]_{\mathbb Z}\), at pairwise distances greater than \(4W_0\), on the same side of the center in (10) and farther than \(2W_0\) from it. This is possible once the count exceeds a uniform finite bound at the chosen \(k\), by removing the indicated finite sets, taking the larger side, and greedy spacing.

Test the convolved array at \(j_i+d_0\notin J'\). It reads only the pre-convolution indices
\[
                    j_i+d_0-d,\qquad d\in D_0 .
\]
All these indices over all \(i,d\) are distinct, off \(J\), and on one strict side. For one endpoint at a time interpolate a polynomial in (10) equal to one at a chosen \(j_i\) and zero at all other indices in this display over every \(i,d\). It has degree at most \(b_k|D_0|-1\le k^2\). In (9) the chosen coefficient is nonzero before convolution and is multiplied by \(\lambda_{d_0}\ne0\) at the corresponding test. All other selected tests vanish, including those at the other endpoints by §4. This gives at least \(c k^{r-1} b_k\) independent arrays in the span on the left of (12), by (2).

Choose a single sufficiently large scale from (4). The last lower bound is of order \(k^{r+1}\), while (12) is \(o(k^{r+1})\) on those scales, with all constants already fixed. Thus the occupied count on the good line has a uniform finite bound. Transferring back by §3, then summing over the bounded number of lines and points, gives constants \(T_1,R_1\) for which
\[
                |\operatorname{supp} a_x|\le T_1
                   \quad\text{if }B_{R_1}(x)\text{ is clean}.
 \tag{13}
\]

## 6. Rank one for an arbitrary real sum

For a complete flat quotient band with \(r=1\), the reduced affine group acts on a circle. Every translation in it is trivial since its phase is one on the generating \(S\), so the effective group is trivial or a reflection. A first cosine after shifting the origin is available, and [GXC, §3.2](../dimensions_20261227/growth_max_stencil_cosine_kernel.md) gives (13). We prove (13) for the larger class in assertion 3 as well.

Write \(z=\chi_1\) for the circle character, \(\eta=e^{-Q(1)}\), and \(a_p=a_x(p)\). For any \(J>q_N(x)\) vectors \(F_i\) in the span of the rows of \(B_N(x)\), with \(B_{2N+2}(x)\) clean, one has
\[
                    \sum_{i=1}^{J} P_i(z) F_i=0
 \tag{14}
\]
for polynomials not all zero and of degrees uniformly bounded at this fixed \(N\). Indeed put \(d=\max_{s\in S}|s|\). Each \(z^d(g(y)-f(z))\) is a nonzero polynomial. Multiply all the \(F_i\) by their product over sites \(y\) in the ball. The resulting vectors are combinations of a fixed basis of at most \(q_N(x)\) defects from (2), with polynomial coefficients of degree at most \(2d|B_N(x)|\). A maximal nonzero minor and one more column of this coefficient matrix give a polynomial relation by determinants, with degree bounded by the minor order times this degree bound. A zero matrix allows a constant relation. Cancel the common product away from its finite zero set.

In [Q, Lemma Q3](../dimensions_20261227/duality_max_quotients.md) the group in rank one is \(\{1,-1\}\). Use the zero-endpoint template with invariant exponent factors and pad by pure heat on the input side. For every \(Ak\le t\le(A+1)k\), \(0\le l\le k^2\), with \(A\ge4\) fixed sufficiently large, this gives vectors with coefficients
\[
         a_p\,\eta^{t p^2}\,H_k(X)\,(X^{2l}+X^{-2l}),
               \qquad X=\eta^p.
 \tag{15}
\]
Here \(H_k(X)\) is the sum of the two image filters of Q3, Laurent in \(X\), nonzero by their positivity for sufficiently large \(|p|\), and common to all \(l,t\) at that \(k\). The word lengths are at most \((A+1)k\). No observed cosine is needed.

We give the elimination details since the extra filter in (15) could otherwise affect the slope estimate in [GU8, §§2–3](../dimensions_20261227/growth_max_uniform_rows.md). Choose one sufficiently large \(k_0\) from (4) and use \(t_0=Ak_0\) and \(0\le l\le k_0^2\). By (14) a polynomial relation exists. Taking coefficient \(p\) and dividing by \(\eta^{t_0p^2}\) gives
\[
                   \sum_{j=0}^{L_0} A_j(X)a_{p-j}=0.
 \tag{16}
\]
Before removing leading zero shifts, at each shift \(j\) the coefficient is
\[
 \eta^{t_0 j^2} X^{-2t_0j} H_{k_0}(\eta^{-j}X)
       \sum_l [z^j]P_l(z)\left((\eta^{-j}X)^{2l}+(\eta^{-j}X)^{-2l}\right).
\]
The symmetric polynomials are independent. Translate \(p\) once to make \(A_0,A_{L_0}\) nonzero. All absolute exponents and \(L_0\) have a fixed finite bound \(B_0\). If \(L_0=0\) the root bound gives (13).

Otherwise choose a larger \(k\) from (4) and use \(Ak\le t\le(A+1)k\), \(0\le l\le k\). These again give more than \(q_{(A+1)k}(x)\) vectors. Let \(t_*\) be the smallest time whose polynomial coefficients in (14) are not all zero. Division by \(\eta^{t_*p^2}\) gives
\[
      \sum_{j=0}^{L_1} B_j(X,Y)a_{p-j}=0,
                      \qquad Y=\eta^{p^2}.
 \tag{17}
\]
The coefficients are Laurent in \(X\) and polynomial in \(Y\), with each time carrying \(Y^{t-t_*}\). At \(Y=0\) they have precisely the displayed coefficient form of (16) with \(t_*,k\) and the polynomials at \(t_*\). For the largest \(j_*\) with \(B_{j_*}(X,0)\ne0\), and \(j<j_*\),
\[
       \operatorname{ord}_0\frac{B_j(X,0)}{B_{j_*}(X,0)}
                 \ge 2t_*(j_*-j)-4k.
 \tag{18}
\]
The potentially large order of \(H_k(\eta^{-j}X)\) is identical at all shifts and cancels here.

Use state \((a_{p-j_*-i})_{0\le i<L_0}\). A shift by \(b\) places forward or backward is expressed by (16) via a matrix over \(\mathbb C(X)\) with pole orders at zero at most \(2B_0 |b|\), by successive division by translates of \(A_0\) or \(A_{L_0}\). The degrees and exceptional denominator zeros are uniformly bounded for \(|b|\le L_1\) at the fixed scales. Apply (17) at \(p-i\), \(0\le i<L_0\), with \((X,Y)\) replaced by \((\eta^{-i}X,\eta^{i^2}X^{-2i}Y)\), and substitute those state matrices. At \(Y=0\) normalize each row by \(B_{j_*}(\eta^{-i}X,0)\). The resulting matrix tends to the identity as \(X\to0\), by (18) with \(t_*>B_0+2k\). Hence clearing denominators and Laurent powers gives a nonzero polynomial determinant in \(X,Y\) of uniformly bounded degree.

Such a polynomial has uniformly boundedly many zeros at \((\eta^p,\eta^{p^2})\). Indeed take a nonzero real or imaginary part. Its monomials give distinct real exponential functions \(e^{a p^2+b p}\). For sums with polynomial amplitudes of degree at most \(D_0\), divide by one exponential and differentiate \(D_0+1\) times. This removes that term and leaves nonzero polynomial amplitudes of degree at most \(2D_0+1\) on all the other distinct exponent pairs. Induction and Rolle's theorem give a uniform bound on distinct real zeros, with the single term case immediate. Thus except at boundedly many \(p\) the state must vanish. This proves (13) also for \(r=1\), using only two fixed clean radii.

## 7. Local incidence and the sharp obstructions

For a finite row support of size at most \(T_1\) and any occupied \(p\), there exists \(q\) with \(d_y(q)\ne0\) and \(\|q-p\|_\infty\le D_1\) for fixed \(D_1\). To see this set \(A_0=\max_{s\in S}\|s\|_\infty\) and join support frequencies at distances at most \(2A_0\). In the component of \(p\) choose the unique maximum \(p'\) of a functional separating the lattice, and take its maximizing letter \(s'\in S\), of positive value by symmetry. Put \(q=p'+s'\). If occupied, \(q\) would be in that component, contradicting maximality. Any contributing \(q-s\) is also in the component, and maximality forces \(s=s'\). Hence \(d_y(q)=-c_{s'} a_y(p')\ne0\) and \(D_1=2A_0 T_1\) suffices. Give site \(y\) the list
\[
          \mathcal L_y=\operatorname{supp} d_y+
                          ([-D_1,D_1]^r\cap\Gamma).
\]
In the range of (13) the cardinality is at most a fixed \(T_2\), by (2).

Use the progression of [Q, §§5–6](../dimensions_20261227/duality_max_quotients.md). There exist distinct \(p(l)=q_0+\sum_{i=1}^r l_i b_i\) for \(l\in\mathbb N_0^r\) such that from every \(x\) some \(y\in B_{C_2(1+|l|_1)}(x)\) has \(a_y(p(l))\ne0\). This follows from the constant coefficient one, a fixed admissible path to a regular \(q_0\), then independent chamber paths, and the positive-wait Vandermonde rule of Q. Fix an integer \(C_3\ge2C_2\). For \(j=|l|_1\ge1\) the first such \(y\) is within \(C_3j\).

Suppose \(B_{(1+2C_3)R+R_1+2}(o)\) is clean. For \(x\in B_R(o)\), \(1\le j\le R\), obtain \(y\) as above and the corresponding \(q\) with nonzero defect there. The null function \(d_\bullet(q)\) cannot vanish on any two consecutive layers of radii \(i,i+1\) from \(y\), \(1\le i<j\). Otherwise truncation as in §2 gives a nonzero compact null vector. Including \(y\) this gives at least \(j/2\) distinct list sites for \(p(l)\) in \(B_{2C_3j}(x)\). All these sites obey (13). Count the pairs of starting sites and list sites, first for each \(l\) and then over the shells. A fixed list site for a given \(l\) can serve at most \(C(2C_3j)^{r+1}L(2C_3j)\) starting sites. With \(D_2=1+2C_3\) this yields
\[
      T_2\frac{|B_{D_2 R}(o)|}{|B_R(o)|}
        \ \ge\ c\sum_{j=1}^R
               \frac{\binom{j+r-1}{r-1}}{j^r L(2C_3 j)} .
 \tag{19}
\]
The sum diverges by dyadic grouping and monotonicity. For every \(R\ge R_b\) with the indicated larger ball clean, the ratio exceeds \(D_2^{r+2}\). Choose a large \(b\) with \(L(2^b)\le b^2\) and the largest \(s\) with \(D_2^s R_b\le 2^b\). Cleanliness of \(B_{2^b+R_1+2}(o)\) would force, by iteration, size at least \(c'2^{b(r+2)}\) in \(B_{2^b}(o)\), exceeding \(C2^{b(r+1)}b^2\). A single such \(b\) works at all centers. This proves the local null-vector assertion.

For a fixed finite common stencil on the full lattice, a functional separating the lattice has a unique maximizing displacement \(z_0\). At a minimizing site \(y\) of any nonempty finite support, the row at \(y-z_0\) hits \(y\) with positive weight and every other target has smaller functional value. Hence there is no nonzero finitely supported null vector. Bounded jumps on \(a\mathbb Z^n\) give uniform \(O(R^n)\) balls. For \(n\le r+1\) this contradicts the preceding conclusion with \(L=1\). The same argument excludes even a common exposed displacement when other moves can vary.

## 8. Sufficiency and a local consequence

For a complete flat quotient cutoff, use [Q, §7](../dimensions_20261227/duality_max_quotients.md). The finite affine action descends to the angle torus of \(\Gamma\). The original observed band equals the invariant sector of its cutoff, by lifting in both directions. Reduced invariant multiplication and heat therefore reproduce the original words. The reduced action need not be free.

The upper construction of [GB, §§2–5](../dimensions_20261227/growth_max_stencil_box.md) applies to this invariant sector in dimension \(r\). To check the change of hypothesis, the part of [GU, §4](../dimensions_20261227/growth_max_uniform.md) using [GM, §§7–9](../dimensions_20261227/growth_max.md) averages over a separate uniform group label. Its left action on that label is free irrespective of fixed points of the affine torus action. The frequency orbits, the cancellation of affine phases on resonant triples, and the averaged strictly positive heat density require only a finite isometric action. The orbit restriction of the finite conditional laws has the same number of outcomes over each cell. The complete spectral statement follows by taking invariants of the intertwining and of the cutoff projection. Identifying this invariant Hilbert space with functions on a smooth reduced quotient is unnecessary. GB then works in cell dimension \(n-1\ge r+1\), with its last coordinate carrying the repeated internal labels. Its stationary intermediate matrix \(W\) and \(P=W^*W\) attain every full box \(\prod_i[-R_i,R_i]_{\mathbb Z}\) for all \(R_i\) sufficiently large. Positive entries have a common positive floor for each box.

For the graph assertion with convergent sum put \(\widetilde L(t)=L(\max(1,t/4))\). The reciprocal dyadic sum still converges. By Q and [Theorem E](../dimensions_20261227/duality_max_growth.md) take the positive semidefinite realization \(Q_0\) at half the specified heat time with ball upper bound \(C(1+R)^r\widetilde L(1+R)\). Its diagonal is strictly positive by positive semidefiniteness and stochasticity. Use the lift of [GK, §5](../dimensions_20261227/growth_max_stencil_kernel.md) on the product with a geometric-probability line. Each horizontal transition carries a reversible stationary vertical kernel of radius \(b\), except horizontal holding carries one of radius \(b+1\). Both have norm on the mean-zero vertical subspace less than half the half-time cutoff multiplier, by [GB, Lemma GB1](../dimensions_20261227/growth_max_stencil_box.md) and symmetrization. Denote the resulting reversible step by \(W\).

On vertically constant functions \(W\) acts by \(Q_0\). On their orthogonal complement the same strict norm bound follows by Jensen's inequality. Therefore \(P=W^2\) realizes the prescribed full time and cutoff using the vertically copied isometry. At a maximal height \(i\) of a purported finite null support, the row above a nonzero site \((y,i)\) at height \(i+b+1\) sees that site alone in the support. This excludes compact null vectors of \(W\), hence also of \(W^2\). In \(R\) steps of \(P\) the horizontal coordinate is within \(2R\) in the \(Q_0\)-graph and the vertical displacement is at most \(2(b+1)R\). The bound is consequently \(O(R(1+2R)^r\widetilde L(1+2R))=O(R^{r+1}L(R))\). The initial rescaling of \(L\) avoids any doubling assumption.

For a partial list use a complete band of the reduced torus containing every frequency in the list and restrict the resulting isometry to the requested probes. This proves all three assertions of SQ. \(\square\)

**Consequence at critical growth.** In the divergent case let \(R_*\) be the uniform radius from §7. In any finite set of centers \(A\), one can choose at least \(|A|/\sup_x|B_{2R_*}(x)|\) centers at pairwise distance \(>2R_*\). Their null vectors have disjoint supports inside the \(R_*\)-neighborhood of \(A\). In particular on a full critical lattice with bounded jumps, every sufficiently large physical cube contains a positive fraction of its volume in independent compact null directions. The argument of [GK, §7](../dimensions_20261227/growth_max_stencil_kernel.md) also forces changes of the extremal displacement in every sufficiently large cube, for any functional separating the allowed finite displacement box.

**Finite checks.** [stencil_checks.py](stencil_checks.py) checks (11)–(12) on a three-letter maximizing face with both signs of coefficients, all choices of up to three active offsets among seven, and discarded intersection indices. It also constructs exact symmetric Laurent interpolation on 21 nodes and isolates three tests after convolution. The run passed 4,224 coefficient comparisons and all three rational interpolation tests. These examples exercise the two local calculations of §5. The infinite statements rely on the proofs above.
