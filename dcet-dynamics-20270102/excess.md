# The largest smooth excess is the dimension of the frame group

**Theorem EX.** Fix \(r\ge2\). Among compact connected effective Riemannian \(r\)-orbifolds with any smooth strictly positive probability density and continuous separating finite likelihood tuple, the largest possible **minimum dimension of an ordinary unweighted smooth closed connected heat realization** of the stationary word law is
\[
               r+\binom r2=\frac{r(r+1)}2 .
\]
A single common positive tick suffices. For every \(r\) there is an orbifold attaining this maximum for **every** such density and separating mark. One may in particular use ordinary orbifold heat and smooth finite probability marks. All higher dimensions are possible by products. In dimension four this gives a quotient of dimension four whose least ordinary smooth realization has dimension **ten**.

The upper bound uses the orthonormal frame manifold. The lower bound combines three facts. Surgery in the regular part forces local isotropy to act by diffeomorphisms isotopic to the identity on a competing fiber. Restricting a large prime-square group to its elementary abelian subgroup eliminates exterior terms in a short cohomological calculation. A determinant polynomial times the top exterior class then survives in the entire frame dimension.

We use the smooth heat setting and the local lifting result of [QW and QT](quotient.md), including the weighted case checked in [WT](review-quotient.md). The algebraic argument below proves only the range of degrees it needs. It makes no formality assumption on the full mod-\(p\) cochains of a finite group.

## 1. Upper bound and the reduction to free actions on a smooth fiber

Write \(d_r=\binom r2\). Over a finite effective local orbifold chart \(V/H\) take the orthonormal frame bundle of \(V\) and divide by \(H\). This action is free: an isometry fixing a frame fixes its base point and has identity derivative there, hence is locally identity. The compatible frame charts form a smooth compact manifold with locally free right \(O(r)\) action and quotient the given orbifold. Use the Levi-Civita horizontal distribution with the prescribed horizontal metric and on the vertical Lie algebra a bi-invariant metric scaled by \(\rho^{2/d_r}\), with \(\rho\) the given smooth positive density relative to orbifold volume. This is well defined by adjoint invariance. The orbit volumes over regular points are a constant times \(\rho\). If the frame manifold is disconnected take a connected component. It still maps onto the base since the projection is open and proper, and its acting subgroup consists of the components of \(O(r)\) preserving that component of the total space. The factor in regular volume only changes by a constant. The quotient metric is unchanged, and the basic energy and pushforward probability give the prescribed weighted orbifold heat, as in WT. The separating likelihoods ensure that its whole \(L^2\) space is the observed word space. This proves the upper bound.

Conversely every competing smooth manifold \(N\) carries the canonical submetry to the orbifold by QW. All smooth orbifold functions pull back smoothly by heat intertwining and elliptic regularity, and the product rule gives the gradient identities. In a small linear ball \(V/H\) at a point with isotropy \(H\), the germ cover of [RQ, §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/rigidity.md) is a principal finite \(H\)-cover of the preimage, mapping by evaluation to \(V\) by a proper submersion. Indeed the local argument needs only cutoffs of invariant functions. The weight contributes a smooth first-order term, as in WT. Equivariant radial transport gives a trivialization \(V\times F\), with the group acting freely on the closed fiber \(F\) over the origin, of dimension \(m=\dim N-r\).

If a regular path in \(V\) from \(v\) to \(hv\) projects to a contractible loop in the global regular locus, then \(h\) acts on \(F\) by a diffeomorphism **isotopic** to identity. In the local trivialization the monodromy representative on the regular fiber is \(h\) or its inverse. Other trivializations along the interval change it by isotopy and conjugacy. On the other hand a smooth bundle over the contracting disk is trivial, so the endpoint identification of this loop is isotopic to identity. Equivalently, horizontal transport in a contraction of loops varies smoothly after smoothing the contraction. In particular if such loop elements generate \(H\), every component of \(F\) is invariant and on each the action is isotopically trivial. Choose one component. This gives the required cohomologically trivial action without assuming orientability of the fiber.

## 2. A finite rotation group and a suitable orbifold

For \(r\ge3\) put \(k=\lfloor r/2\rfloor\). Take an odd prime \(p>2d_r+2\) and \(A^+=(\mathbb Z/p^2)^k\) acting on \(\mathbb C^k\) by independent rotations through \(2\pi/p^2\). Write \(A=p A^+\simeq(\mathbb Z/p)^k\). Let \(W\) be the signed permutation group on the \(k\) complex coordinates, with signs acting by complex conjugation. For \(r=2k\) take only **even** numbers of sign changes, but all permutations. For \(r=2k+1\) take all signs and act also on the last real coordinate by the product of the signs. Permuting two complex coordinates preserves real orientation. These choices give
\[
            G=A^+\rtimes W\ \subset SO(r),\qquad p\nmid |W|.
 \tag{EX1}
\]
The action of \(W\) on \(A^+\) and \(A\) is its signed permutation representation, and the character \(\chi\) used later is the determinant in that **\(k\)-dimensional** representation. It is distinct from the determinant in \(SO(r)\).

Start with the quotient of \(S^r\subset\mathbb R^r\oplus\mathbb R\) by \(G\), acting trivially on the last summand. At a pole the isotropy is \(G\) with linear chart (EX1). The regular part of the punctured local chart upstairs is connected: the nonidentity rotations fix subspaces of codimension at least two. Hence the covering over the regular part of a small quotient chart has monodromy onto \(G\). We modify only the regular locus farther out so that loops at the chart representing a generating set become contractible globally.

For \(r\ge4\), choose finitely many loops representing generators in the regular link \(S^{r-1}_{\rm reg}/G\). At a radius outside the reserved smaller chart approximate them by disjoint smooth embedded circles in that link, up to free homotopy, retaining paths to the common base point when specifying based classes. General position applies since the link dimension is at least three. Their disjoint radial annuli carry the inner loops to the embedded circles. In the oriented regular \(r\)-manifold each circle has a trivial normal bundle, as an oriented vector bundle on a circle. Choose framings with the inward radial normal a constant first vector, possible by orientability of its complementary bundle. Remove disjoint framed \(S^1\times\operatorname{int} D^{r-1}\) and glue \(D^2\times S^{r-2}\) along the product boundaries. The inward parallel circle on the boundary now bounds \(D^2\times\{\mathrm{point}\}\). Thus each inner loop contracts in the modified regular locus by its radial annulus and this disk. The surgery preserves compactness and connectedness and affects no orbifold chart at a singular point.

For \(r=3\), \(G\) is the order-\(2p^2\) rotational dihedral group. In the regular link choose disjoint small meridians around the orbit of the main rotation axis and an orbit of a half-turn axis. Their monodromies have orders \(p^2\) and two, respectively, and any such pair generates \(G\). Use the same disjoint radial annuli and choose the inward radial longitude for the surgery on both circles. This choice kills the required two loops, irrespective of the other fundamental group elements introduced by three-dimensional surgery.

The resulting compact effective orbifold admits a smooth metric, by patching invariant chart metrics or by keeping the original metric near the singular locus. Smooth finite separating coordinates exist here and on every compact effective orbifold. On each of finitely many charts in normal coordinates take finitely many invariant polynomials separating the finite group orbits and multiply them by an invariant cutoff supported in the chart and positive on a smaller covering chart. Include the cutoff as a coordinate. For explicit separating polynomials take the coefficients, as polynomials in \(w\), of \(\prod_{h\in H}|w-hv|^2\) as functions of \(v\). Their values determine the orbit as the zero set. Affine paired rescaling gives strictly positive probability letters.

By §1 any smooth competitor now gives a free smooth action of \(G\) on a connected closed \(m\)-manifold \(F\), with every element isotopic to identity. It remains to prove \(m\ge d_r\). For \(r=2\) the single teardrop of [WT](review-quotient.md) already forces excess one, equal to \(d_2\).

## 3. A short-range transfer lemma for prime-square actions

The following calculation is useful beyond this example. Let \(\mathbb K=\mathbb F_p\) for odd \(p\), \(A^+=(\mathbb Z/p^2)^k\), \(A=p A^+\), and let \(W\) be a signed permutation group acting on the coordinates with \(p\nmid |W|\). Write
\[
              C=\mathbb K[t_1,\ldots,t_k]\otimes
                             \Lambda(e_1,\ldots,e_k),
              \qquad |t_i|=2,\quad |e_i|=1 .
\]
Both sets of generators transform by signed permutations. Tensor and endomorphism products use the cohomological sign rule.

**Lemma ET.** Suppose \(F\) is a connected closed \(m\)-manifold with a free smooth \(A^+\rtimes W\)-action trivial on \(\mathcal H=H^*(F;\mathbb K)\), and \(p>\max(2m,k)\). Then \(H^*(F/A;\mathbb K)\), as a graded \(W\)-representation, is the cohomology of
\[
                        (C\otimes \mathcal H,\ D),
 \tag{EX2}
\]
where the differential is multiplication by a matrix in \(C\otimes\operatorname{End}(\mathcal H)\) of total degree one, strictly lowering \(\mathcal H\)-degree. Its entries are \(W\)-invariant **polynomials in the \(t_i\)** of positive degree.

Two aspects are essential. The model computes the quotient by the smaller elementary abelian subgroup. Its differential multiplies by polynomials, with neither wedge multiplications nor contractions in the exterior variables. A differential merely linear over the polynomial subring would allow both.

### 3.1. Two gradings on two endomorphism algebras

Write \(R^+=\mathbb K[A^+]\), \(R=\mathbb K[A]\). Take \(x_i=g_i-g_i^{-1}\) for the prime-square coordinate generators \(g_i\). The linear coefficient in \(g_i-1\) is two, a unit. Therefore
\[
 R^+=\mathbb K[x_i]/(x_i^{p^2}:1\le i\le k),\qquad
 R=\mathbb K[y_i]/(y_i^p:1\le i\le k),\qquad
 y_i=g_i^p-g_i^{-p}=x_i^p .
\]
Inversion negates the corresponding generator. Give \(x_i\) internal weight one and \(y_i\) weight \(p\).

For a variable \(z\) with relation \(z^N=0\), \(N=p^2\) or \(p\), take a free resolution in cohomological degrees \(-j\), \(j\ge0\), with generators \(v_j\) of weights
\[
    w(2a)=Na\,\mathrm{wt}(z),\qquad
    w(2a+1)=(Na+1)\mathrm{wt}(z).
\]
The differential to the preceding generator multiplies by \(z\) for odd \(j\) and \(z^{N-1}\) for positive even \(j\). Its internal weight change is zero. Exactness in negative degrees follows from the two annihilator ideals. Tensor over \(\mathbb K\) in the \(k\) coordinates. On inversion act on \(v_j\) by \((-1)^{w(j)}\) and on permutations use signed tensor permutation. This is a compatible \(W\)-action preserving both gradings and the augmentation. Denote the resulting resolutions for \(R^+\) and \(R\) by \(P\) and \(P_0\). Each term is projective equivariantly for the corresponding semidirect product: average any linear module lift over \(W\).

In particular \(P\) also resolves \(\mathbb K\) freely over \(R\), since \(R^+\) is free with basis \(\prod x_i^{c_i}\), \(0\le c_i<p\), over \(R\). Consider the inclusion
\[
 \mathcal A^+=\operatorname{Hom}_{R^+}^\bullet(P,P)
                      \ \subset\
 \mathcal A=\operatorname{Hom}_R^\bullet(P,P)
\]
with product by composition and cochain differential \(\partial\) given by graded commutator with the resolution differential. Define the weight of a map as the internal weight it subtracts. Both degrees add under products, and \(\partial\) preserves weight. Although endomorphisms use products over source degrees, only finitely many weights occur at each fixed map degree. Each basis weight in degree \(-j\) differs from \(p^2j/2\) by a uniformly bounded amount, and coefficient weights are bounded for both rings.

Each endomorphism algebra has cohomology the indicated polynomial-exterior algebra, with two different weight conventions. Here are details. Augmentation gives a quasi-isomorphism of complexes from each endomorphism complex to the corresponding maps into \(\mathbb K\). Indeed maps out of a bounded-above complex of projectives preserve quasi-isomorphisms under \(\operatorname{Hom}^\bullet\): a closed map to an acyclic complex is null homotopic by solving the homotopy equation successively from the highest source degree downwards, using projectivity at each stage. To compute the smaller group's endomorphism cohomology one may use \(P_0\) in place of \(P\) over \(R\). There are weight-preserving, \(W\)-equivariant chain comparison maps between them lifting identity, inverse up to such homotopies by the same projective lifting argument in graded modules. Conjugation by these homotopy inverses preserves products on cohomology.

For either group's own tensor resolution the augmented Hom complex has zero differential. In one variable the degree-two cocycle \(t_i\) shifts \(v_j\) to \(v_{j-2}\) for \(j\ge2\). The degree-one cocycle \(e_i\) takes \(v_j\) to \(v_{j-1}\) for odd \(j\) and to \(-z^{N-2}v_{j-1}\) for positive even \(j\). Absent indices give zero. The cocycle identities follow by alternating the two powers of \(z\). These maps commute with the degree-two shift and the square of the degree-one map vanishes upon augmentation. Tensoring gives the stated products, whose monomials with distinct exterior indices map to the full dual basis of the augmented complex. Their \(W\)-action is as claimed.

Write \(C^+=H^*(\mathcal A^+)\) and \(C=H^*(\mathcal A)\). A homogeneous class with polynomial degree \(a\) and exterior degree \(b\) has cohomological degree \(2a+b\), but internal weights
\[
            p^2a+b\quad\text{in } C^+,\qquad
            p^2a+pb\quad\text{in } C .
 \tag{EX3}
\]
The difference comes from the weight of \(z\) in the two periodic resolutions.

### 3.2. A triangular model before transfer

Lift a finite triangulation of \(F/(A^+\rtimes W)\) to \(F\), and write \(D_F\) for its cellular cochain complex over \(\mathbb K\), with the induced group action. All terms are finite free over \(R\), hence also injective over \(R\): the group algebra is isomorphic to its linear dual by the nondegenerate pairing taking the identity coefficient of a product. Therefore
\[
      H^*(F/A;\mathbb K)
       = H^*(D_F^A)
       \simeq H^*(\operatorname{Hom}_R^\bullet(P,D_F))
 \tag{EX4}
\]
equivariantly for \(W\). This can also be checked by filtering by the finitely many cellular degrees. On each term of the filtration the higher cohomology of \(\operatorname{Hom}_R^\bullet(P,D_F^j)\) vanishes by injectivity.

Over \(R^+\rtimes W\) there is an equivariant complex quasi-isomorphic to \(D_F\) of the form
\[
 T=P\otimes\mathcal H,\qquad
 d_T=d_P\otimes1+\alpha,\qquad
 \alpha\in (\mathcal A^+\otimes\operatorname{End}(\mathcal H))^W,
 \qquad \partial\alpha+\alpha^2=0 ,
 \tag{EX5}
\]
where \(\alpha\) has total degree one and strictly lowers \(\mathcal H\)-degree. Here the group acts trivially on \(\mathcal H\).

For an elementary construction use the good truncations \(D_{\le j}\) taking cycles in the top degree \(j\). The quotient \(D_{\le j}/D_{\le j-1}\) projects quasi-isomorphically to \(\mathcal H^j\) placed in degree \(j\). Thus \(P_j=P\otimes \mathcal H^j\) maps quasi-isomorphically to that quotient, by the projective lifting property just described applied to this projection. Assume by induction \(\phi:T_{j-1}\to D_{\le j-1}\) has been constructed. Lift the map from \(P_j\) to a graded equivariant map \(b:P_j\to D_{\le j}\). Its failure to commute with the differentials is a closed degree-one map into \(D_{\le j-1}\). Since \(\operatorname{Hom}^\bullet_{R^+\rtimes W}(P_j,\phi)\) is a quasi-isomorphism, after changing \(b\) by a degree-zero map into the lower truncation that failure equals \(\phi\alpha_j\) for a closed degree-one map \(\alpha_j:P_j\to T_{j-1}\). Attach \(P_j\) with that off-diagonal differential, and use \((\phi,b)\) as the new map. It is a quasi-isomorphism by the exact sequences and the quotient construction. This proves (EX5) by induction over \(0\le j\le m\).

Applying \(\operatorname{Hom}_R^\bullet(P,-)\) to (EX5) identifies the complex in (EX4), up to quasi-isomorphism, with
\[
              (\mathcal A\otimes\mathcal H,\ \partial+\alpha\cdot).
 \tag{EX6}
\]
Here \(\alpha\) acts by left multiplication on the endomorphism factor with the graded tensor convention.

### 3.3. Removing all the higher operations in the required range

Choose a contraction of each of \(\mathcal A^+,\mathcal A\) onto its cohomology \(C^+,C\), respectively, with inclusion of representatives \(i\), projection \(\pi\) and degree-minus-one homotopy \(h\):
\[
 \pi i=1,\qquad \partial i=\pi\partial=0,\qquad
 \partial h+h\partial=1-i\pi,\qquad \pi h=0.
\]
Take all maps weight preserving and \(W\)-equivariant by splitting into boundaries, representatives and complementary pairs in each weight, using \(p\nmid |W|\). Extend them to the first tensor factor when there are additional graded factors.

First work in \(\mathcal A^+\) with its contraction, and put \(\alpha\) in the form
\[
                   \alpha=i a-h(\alpha^2),\qquad a=\pi\alpha .
 \tag{EX7}
\]
Indeed proceed in increasing positive amounts \(g\) by which an entry lowers \(\mathcal H\)-degree. Denote the current part at this amount by \(\alpha_g\). Change the differential of \(T\) by the triangular conjugation \(U^{-1}d_T U\) with \(U=1-h\alpha_g\). At amount \(g\) this changes \(\alpha_g\) to
\[
       \alpha_g-\partial h\alpha_g
         = i\pi\alpha_g+h\partial\alpha_g
         = i\pi\alpha_g-h(\alpha^2)_g .
\]
Smaller amounts are unchanged, \((\alpha^2)_g\) uses only those smaller amounts, and the new projection at \(g\) is unchanged because \(\pi\partial=0\). These conjugations are actual equivariant degree-zero automorphisms of the graded \(R^+\)-module, with finite triangular inverses. This establishes (EX7) without requiring that the original attaching maps respect weight.

Now restrict to the smaller group, using the inclusion \(\mathcal A^+\subset\mathcal A\). Use the contraction of \(\mathcal A\) in the next formulas, independent of the first contraction. On \(C\otimes\mathcal H\) take
\[
       I=(1+h(\alpha\cdot))^{-1}i,\qquad
       D=\pi(\alpha\cdot)I .
\]
These finite formulas give \((\partial+\alpha\cdot)I=I D\). In fact use \(I=i-h(\alpha\cdot)I\), the contraction identity, and \(\partial\alpha=-\alpha^2\) to get
\((\partial+\alpha\cdot)I=iD-h(\alpha\cdot)(\partial+\alpha\cdot)I\).
Also \(\pi I=1\), so \(D^2=0\), and \(I\) is a quasi-isomorphism by the finite filtration by \(\mathcal H\)-degree whose associated maps are the representative inclusion.

Expand \(D\) using (EX7) recursively. Each term contains an input class \(c\in C\) and \(\ell\ge1\) entries of \(a\) in \(C^+\). It uses products, the two weight-preserving inclusions and projections, and exactly \(\ell-1\) homotopies of degree minus one. This count follows by starting with the chain \(\pi(\alpha\cdot)(-h(\alpha\cdot))^j i\): each replacement by \(-h(\alpha^2)\) in (EX7) adds one entry and one homotopy. Both contractions preserve the same internal map weight. Since each entry lowers \(\mathcal H\)-degree strictly, \(\ell\le m\). For each product of entries let the individual drops be \(g_i\ge1\), with \(\sum_i g_i\le m\). Then the sum of their degrees in \(C^+\) is \(\sum_i(g_i+1)\le 2m\).

Decompose the inputs into classes homogeneous in both degrees. Use \((a_0,b_0)\) for the polynomial and exterior degrees of \(c\), \((a_i,b_i)\) for the entries of the larger group, and \((A_0,B_0)\) for any nonzero resulting component in \(C\). Weight preservation gives
\[
           p^2 A_0+pB_0=p^2 a_0+p b_0+\sum_{i=1}^{\ell}(p^2 a_i+b_i).
\]
Reducing modulo \(p\), \(\sum_i b_i\) must be divisible by \(p\). But \(0\le\sum_i b_i\le2m<p\), so **all \(b_i=0\)**. Then \(B_0=b_0\) since \(0\le B_0,b_0\le k<p\), and \(A_0=a_0+\sum_i a_i\). Thus the output has the sum of the cohomological degrees of the inputs. The \(\ell-1\) homotopies force \(\ell=1\). The sole remaining operation is multiplication in \(C\) by the images of the entries of \(a\) under the cohomology map from \(\mathcal A^+\subset\mathcal A\). They are \(W\)-invariant since \(W\) acts trivially on \(\mathcal H\), purely polynomial by the weight calculation, and of cohomological degree one plus the positive amount of drop. This proves ET. \(\square\)

## 4. A surviving determinant class

Apply this to the action on \(F\) in §§1–2, supposing for contradiction that \(m<d_r\). The choice of \(p\) ensures \(p>\max(2m,k)\). In the polynomial variables define
\[
 P_{\rm ev}=\prod_{i<j}(t_i^2-t_j^2),\qquad
 P_{\rm odd}=\left(\prod_i t_i\right)\prod_{i<j}(t_i^2-t_j^2).
 \tag{EX8}
\]
Use \(P_{\rm ev}\) when \(r=2k\) and \(P_{\rm odd}\) when \(r=2k+1\). Write \(P_*\) for the relevant polynomial. It transforms by \(\chi\) and has cohomological degree
\[
 q=
 \begin{cases}
     2k(k-1), & r=2k,\\
     2k^2, & r=2k+1.
 \end{cases}
\]
There is no nonzero polynomial of character \(\chi\) in smaller degree. Indeed the two kinds of signed transpositions fixing the hyperplanes \(t_i=t_j\) and \(t_i=-t_j\) have determinant minus one. A \(\chi\)-polynomial must vanish on each such hyperplane as a polynomial identity, so is divisible by its linear form. In the odd case the individual sign flips give the additional factors \(t_i\). All these forms are pairwise nonassociate over the odd field.

The class \(P_* e_1\cdots e_k\otimes1\) in (EX2) is closed, since \(D\) strictly lowers the \(\mathcal H\)-degree. It is not a boundary. Otherwise projecting the degree-zero \(\mathcal H\) component of a putative boundary to its coefficient of the top exterior monomial would express \(P_*\) as a sum of products of positive-degree invariant polynomials and polynomials of smaller degree, by ET. Apply the character projection \(|W|^{-1}\sum_{w\in W}\chi(w)w\). The invariant factors come outside and the smaller factors project to zero by minimality. This is a contradiction. Thus
\[
                     H^{q+k}(F/A;\mathbb K)\ne0 .
 \tag{EX9}
\]
As \(F/A\) is a closed \(m\)-manifold, this implies
\[
       m\ \ge\
       \begin{cases}
         2k(k-1)+k=\binom{2k}2, & r=2k,\\
         2k^2+k=\binom{2k+1}2, & r=2k+1.
       \end{cases}
\]
This contradicts \(m<d_r\) and finishes Theorem EX. \(\square\)

## 5. Intermediate sharp excesses from orthogonal and unitary blocks

**Corollary EB.** Let \(r\ge3\), and let
\[
       K=\prod_{\nu=1}^u SO(r_\nu)\times\prod_{\mu=1}^v U(a_\mu),
       \qquad r_\nu\ge3,\quad a_\mu\ge1,\quad v\ge0,
\]
be a nonempty list of blocks with \(\sum_\nu r_\nu+2\sum_\mu a_\mu\le r\).
There is a compact connected effective \(r\)-orbifold on which the minimum excess for every smooth positive density and continuous separating finite mark is exactly
\[
                   \dim K=\sum_\nu\binom{r_\nu}2
                                    +\sum_\mu a_\mu^2 .
 \tag{EX10}
\]
For instance \(U(2)\) forces excess four in dimension four, in addition to the full six forced by \(SO(4)\). The proof distinguishes a single unitary block from a product of two circle blocks even though both have the same torus rank.

**Construction and upper bound.** In each orthogonal block take the finite group of (EX1), and in \(U(a)\) take \((\mathbb Z/p^2)^a\rtimes S_a\) acting by independent phase rotations and permutations. Take the same prime \(p>2d_r+2\) throughout. Their product \(G=A^+\rtimes W\) embeds both in \(K\) and in \(SO(r)\), using the remaining trivial directions. Perform the regular surgeries of §2 on \(S^r/G\). For \(r=3\) the only additional case is \(U(1)\); one meridian about the rotation axis suffices. In the same construction in any dimension, **any** embedding of this finite group in a connected compact Lie group of positive dimension gives an upper bound by that group's dimension. Indeed before surgery use
\[
                       (S^r\times K)/G
\]
with diagonal action, by left translations on \(K\). The total space is smooth, and the right \(K\)-action is locally free with quotient \(S^r/G\). Over each removed regular tube \(S^1\times D^{r-1}\) it is an ordinary principal \(K\)-bundle and is trivial. One can see this by radial transport to the core circle, then killing the transition at the ends of a cut interval by a path in \(K\). Extend it by the trivial bundle over the attached \(D^2\times S^{r-2}\), using product collars. The modified total space is closed and connected, with the same singular slice models and a locally free action over the modified orbifold. Use an invariant horizontal complement by averaging a metric; give that complement the specified orbifold metric and the orbit fields a bi-invariant metric scaled by \(\rho^{2/\dim K}\). The volume and form argument of §1 applies verbatim.

**Lower bound.** Assume the competing fiber dimension \(m<\dim K\), so ET applies. Take the product character \(\chi\) of the signed permutation determinants on all blocks, with ordinary permutation signs in unitary blocks. Multiply the polynomials (EX8) on the orthogonal blocks and the ordinary Vandermondes \(\prod_{i<j}(t_i-t_j)\) on each unitary block. Denote this product by \(P\), of cohomological degree \(q\). The same hyperplane divisibility argument makes \(P\) a lowest-degree nonzero polynomial of character \(\chi\). Write \(k\) for the sum of all torus ranks, \(\lfloor r_\nu/2\rfloor\) and \(a_\mu\). The same coefficient argument in (EX9) shows that \(P e_1\cdots e_k\otimes 1\) survives. Consequently the fiber dimension must satisfy
\[
       m\ge q+k=\sum_\nu\binom{r_\nu}2+
                           \sum_\mu\big(a_\mu(a_\mu-1)+a_\mu\big)
                =\dim K .
\]
This proves EB. \(\square\)

The ordinary frame bound and the construction with compact groups are upper bounds for the same stationary experiment. The lower bound is against arbitrary closed smooth competitors, with no initial assumption on their bundle or on any group action away from a local chart. These results do not assert that every orbifold of fixed dimension realizes the maximum or classify the least fiber dimension for each individual orbifold.

## 6. What equality forces on the smooth fibers

**Corollary EF.** In any of the examples of EX for \(r\ge3\), or EB, take a competitor in minimum dimension. For **every connected component** \(F\) of a regular fiber, its mod-\(p\) Poincaré polynomial is
\[
            \sum_j \dim_{\mathbb F_p} H^j(F;\mathbb F_p)\,s^j
                          =\prod_{\alpha=1}^k (1+s^{d_\alpha-1}),
 \tag{EX11}
\]
where \(p\) is the prime chosen in the construction. The lists of \(d_\alpha\) for the blocks are concatenated as follows, including repetitions.

| Group | Degrees \(d_\alpha\) |
|---|---|
| \(SO(2k+1)\) | \(4,8,\ldots,4k\) |
| \(SO(2k)\) | \(4,8,\ldots,4(k-1),2k\) |
| \(U(k)\) | \(2,4,\ldots,2k\) |

For example the ten-dimensional minimum over the four-dimensional orthogonal example requires six-dimensional fibers with polynomial \(1+2s^3+s^6\) on every component, over both \(\mathbb F_p\) and \(\mathbb Q\). This does not specify the diffeomorphism type of the fibers.

**Proof.** The regular base is connected. The component \(F\) may be transported to a component of the local model of §1, where it admits the required free cohomologically trivial action. The strict inequality on \(p\) was chosen to apply ET also at equality. Put \(S=\mathbb K[t_1,\ldots,t_k]\) and \(S_0=S^W\). This invariant ring is a polynomial ring on \(k\) generators \(u_\alpha\) with the listed cohomological degrees. For the unitary case use elementary symmetric polynomials, and for odd orthogonal use elementary symmetric polynomials in the squares by sign invariance. In the even orthogonal case the powers in each monomial all have equal parity; take the first \(k-1\) elementary symmetric polynomials of the squares and \(\prod_i t_i\). Its square is the remaining elementary symmetric polynomial, and independence follows by separating the two parities. Products use independent sets of variables.

By ET the differential matrix on \(C\otimes\mathcal H\) has entries in \(S_0\) of positive degree. Thus it also defines a differential on \(D_0=S_0\otimes\mathcal H\). Let \(P\) be the product polynomial of §5, of cohomological degree \(q\). The map
\[
              D_0\longrightarrow C\otimes\mathcal H ,
              \qquad v\longmapsto (P e_1\cdots e_k)\,v
\]
is a split injection of complexes after the appropriate degree shift by \(q+k\). Indeed extract the coefficient of the top exterior product, project the polynomial to character \(\chi\) by the signed average, then divide by \(P\). The division is exact by hyperplane divisibility, and the quotient is invariant. These operations are \(S_0\)-linear and commute with the differential up to the common shift sign. The composite on \(D_0\) is identity. At the minimum, \(q+k=m=\dim F\). There can be no cohomology of \(D_0\) in positive degrees, since it would inject above the dimension of \(F/A\). Degree zero is precisely \(\mathbb K\), since \(F\) is connected and the differential strictly lowers \(\mathcal H\)-degree.

Finally take the Koszul complex \(Q=S_0\otimes\Lambda(b_\alpha)\), with \(|b_\alpha|=d_\alpha-1\) and \(db_\alpha=u_\alpha\). Its projection to \(\mathbb K\) is a quasi-isomorphism by the one-variable calculation and tensor products. Compute the cohomology of \(Q\otimes_{S_0}D_0\) in two ways. Projecting \(Q\) to \(\mathbb K\) is a quasi-isomorphism here by filtering by \(\mathcal H\)-degree. This gives \(\mathcal H\) with zero differential since the matrix entries had positive degree. Projecting \(D_0\) to its degree-zero quotient \(\mathbb K\) is also a quasi-isomorphism here, by filtering by exterior length in \(Q\). This gives \(\Lambda(b_\alpha)\) with zero differential. Comparing graded dimensions proves (EX11). In the four-dimensional orthogonal case both generator degrees are four. The resulting Betti polynomial has no two adjacent nonzero coefficients. The universal coefficient theorem excludes \(p\)-primary torsion, since any such torsion would contribute to two adjacent mod-\(p\) Betti numbers. The same polynomial follows rationally. \(\square\)
