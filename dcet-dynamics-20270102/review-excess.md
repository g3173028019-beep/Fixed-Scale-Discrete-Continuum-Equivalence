# Audit of the extreme smooth excess and the cohomology rings at equality

The prime-square transfer lemma and the dimension obstruction in [EX](excess.md) pass the checks below. The two gradings actually give a wider transfer range. At equality the computation determines **cohomology rings** of the competing fiber and its elementary abelian quotient, beyond the Poincaré polynomial of EF. For the orthogonal example over dimension four, every connected component of the six-dimensional regular fiber has the mod-$p$ cohomology ring of $S^3\times S^3$.

**For the dimension bound alone start with §9.** In the extremal orthogonal family one can replace the prime-square subgroup by an elementary abelian group of prime exponent. The exterior variables need not be eliminated. Two determinant degrees and Poincaré duality give the missing bound. Section 10 further allows the order-36 group $S_3\times S_3$ in the four-dimensional example, even though high transfer terms need not vanish.

## 1. The geometric reduction

I use the local lifting and weighted smooth heat results cited in EX as inputs. Given those results, the following are the aspects of the geometric argument that matter to the lower bound.

* In an effective finite ball chart the germ cover of the inverse image by the competing submetry has a free finite structure group. Evaluation into the linear ball is proper over compact subsets: the projection of such a subset to the chart quotient is compact and the cover has finitely many sheets over its compact inverse image. A group-invariant horizontal complement on the germ cover transports the fiber over zero to every radial endpoint. The trivialization is equivariant, since the finite action on the ball commutes with radial dilation. Thus the stabilizer action really is free on the fiber over zero. Away from the singular axes the quotient identifies a copy of this fiber with the ordinary regular fiber, without further pointwise quotienting.
* Contracting a projected regular loop in the global regular stratum identifies its mapping class with the identity, by trivializing the proper submersion over the filling disk. A loop represented by a lift from $v$ to $hv$ has mapping class the action of $h$ or its inverse in the radial trivialization. Choices of path to the base point change the element by conjugacy. Killing the specified based generators up to free homotopy suffices, since the kernel of a monodromy homomorphism is normal. Every group element therefore preserves each connected component of the fiber and acts there trivially on cohomology. No orientation assumption on a component is used.
* The signed permutation group in EX acts by real orientation-preserving matrices on the **ambient** $r$-space. Its determinant on the rank-$k$ torus is the separate sign character used in the algebra. For $r\ge4$ the regular link has dimension at least three, so representatives of a finite collection of free loop classes can be made disjoint embedded circles by general position. Each has an oriented normal bundle within the link and hence that normal bundle is trivial over a circle. Appending the inward radial direction gives the specified framing in the ambient regular region. With product tubes the parallel circle where the radial annulus meets the surgery boundary bounds the new meridian disk after gluing. The smaller singular chart stays untouched. In dimension three the two disjoint meridian loops in the rotational dihedral link have orders $p^2$ and $2$ in the deck group. Every such pair generates since the cyclic rotations have odd order and all order-two elements are outside them. The radial longitude in the surgery is essential here.
* On the upper-bound side the frame construction uses the metric tensor factor $\rho^{2/d_r}$ on $d_r$ vertical directions. The ordinary volume element therefore acquires exactly the factor $\rho$. Over the connected regular base the number of frame components used in a chosen connected total component is constant. Finite center and singular isotropy effects introduce no additional regular density factor. Similarly the modified principal bundle in EB extends over each handle because a bundle for a connected group over the removed circle is trivial. The smooth compact total spaces realize the required weighted base heat by the closed basic form calculation in the cited results.

The lower bound concerns a smooth **competitor** over an orbifold. The local lifting theorem, not merely the existence of a metric quotient or the presence of an isotropy group, is what supplies the free finite action.

## 2. Checks on the transferred complex

Use the notation of ET. The desired computation is over $A=pA^+$, although its triangular input is first built equivariantly over $A^+\rtimes W$. That order matters.

1. In characteristic $p$ the identity $x_i^p=g_i^p-g_i^{-p}$ and the unit linear term of $g_i-g_i^{-1}$ justify the two truncated polynomial coordinates for odd $p$. The restrictions of the larger resolution terms are free over the smaller group algebra, with the stated bounded coefficient weights. For each fixed map degree the difference between the source and target leading internal weights is bounded independently of the source resolution length. Thus these product Hom complexes genuinely split by internal weight in each degree.
2. The degree-one cocycle on one periodic resolution has even-index coefficient $-z^{N-2}$. For a positive even source index its weight loss is $(N-1)-(N-2)=1$ in units of the variable weight. Its square is multiplication by $-z^{N-2}$ followed by the degree-two shift and has zero augmentation. The degree-two shift and odd-index degree-one shift evaluate to one on their respective first possible indices. Tensor permutation gives the exterior signs, and inversion changes both classes by minus one. This verifies the cohomology multiplication and the signed action. Comparison with the smaller minimal resolution is legitimate in the graded category by lifting on the individual generator weights.
3. The group algebra of $A$ is self-injective. Its finite free cellular dual modules are therefore injective. Filtering by cellular degree proves (EX4), with a finite filtration even though the projective resolution is unbounded to the left. The good truncation quotient has its lower extra term mapped injectively onto the boundaries at its upper term, so the projection to its one cohomology group is a quasi-isomorphism. Each lifted shifted resolution is bounded above and projective. Thus both the obstruction lift and correction in (EX5) use Hom preserving quasi-isomorphisms in the correct variable. The group action on cohomology being trivial is required here to use the same resolution tensor the coefficient space.
4. At a fixed drop $g$, the degree-zero triangular automorphism $1-h\alpha_g$ induces $\alpha_g\mapsto\alpha_g-\partial h\alpha_g$. Products with lower positive drops affect only larger drops. This verifies (EX7), with the minus sign on $h(\alpha^2)_g$. The homotopies may be chosen independently on the two endomorphism algebras. They need not extend one another. For restriction to $A$ the underlying graded maps on the common resolution are unchanged, so the internal weights still match.
5. In the second contraction, put $a_L=\alpha\cdot$ and $B=\partial+a_L$. From $I=i-ha_L I$ one gets
$$
       BI=i\pi a_L I+h\partial a_L I
          =iD-ha_L BI,
$$
   using $\partial a_L+a_L\partial=-a_L^2$. Hence $BI=ID$, and $\pi I=1$ gives $D^2=0$. The filtration by coefficient degree is finite, and the associated graded comparison is the inclusion of representatives. In the tree expansion, a term with $\ell$ entries from $a=\pi\alpha$ has exactly $\ell-1$ homotopies. The differential and the input coefficient degree are separate from the resolution grading. Only the latter contributes to (EX3), and the homotopies lower it by one each.

These checks give the hypotheses of the final weight argument in ET. Its original range is sufficient for EX. The following observation improves that range.

## 3. A larger transfer range by counting one variable at a time

**ET+.** Let $p$ be odd, $L=p^a$ with $a\ge1$, $A^+=(\mathbb Z/pL)^k$, $A=L A^+$ and $W$ any group of signed permutations of order prime to $p$. The conclusion of ET holds for
$$
                             m\le 2L-2.                           \tag{RE1}
$$
It holds also for $m=2L-1$ if the degree-one representation $V$ of $W$ has $(\Lambda^2 V)^W=0$. There is no extra restriction on $k$. In particular in the prime-square case $p>2m$ can be replaced by $m\le2p-2$.

Give each $x_j$ its own internal degree vector, the $j$-th unit vector, with $y_j=x_j^L$ of weight $L$ in that coordinate. Inversion preserves these weights and permutations permute them. Both contractions in §2 may be chosen to preserve every component and commute with $W$. Indeed over a representative of each orbit of weights use equivariant splittings for its stabilizer, then translate to the other weights. Unlike the total weights, individual coordinate weights need not be bounded at fixed cochain degree. Resolution indices may be redistributed between coordinates without a bound as the source degree tends to minus infinity. One need not split an infinite product into an algebraic direct sum of vector weights. The precise product convention is given just below.

At a term of the transfer expansion with $\ell$ entries write $a_{ij}\ge0$ and $b_{ij}\in\{0,1\}$ for its polynomial and exterior exponents in coordinate $j$ of the $i$-th larger-group input. Use $a_{0j}, b_{0j}$ for the input of the smaller group, and $A_j,B_j$ for the output. Weight preservation gives
$$
 pL A_j+L B_j
     =pL\left(a_{0j}+\sum_i a_{ij}\right)+L b_{0j}+\sum_i b_{ij}.
$$
Thus $\sum_i b_{ij}=Ls_j$, $s_j\ge0$. Put $c_j=A_j-a_{0j}-\sum_i a_{ij}$. We have $pc_j+B_j-b_{0j}=s_j$, so $c_j\ge0$. Comparing cohomological degrees and counting the homotopies gives
$$
                  \ell-1=(L-1)\sum_j s_j+(p-2)\sum_j c_j.      \tag{RE2}
$$
All drops of coefficient degree are positive, so $\ell\le m$. Under (RE1), $\sum s_j\le1$. If the sum is one, exactly one coordinate occurs as an exterior input, $L$ times. In this case all $c_j=0$ since $p\ge3$. Thus $\ell=L$, every input has exterior degree one, and its cohomological degree is odd and at least two, hence at least three. Every drop is then at least two, forcing $m\ge2L$, impossible. The only possibility is $s_j=c_j=0$ for all $j$ and $\ell=1$. As in ET only invariant polynomial multiplication remains.

At $m=2L-1$ the sole new possibility has $\sum s_j=2$ and $\ell=2L-1$. Every drop must equal one, so all inputs have cohomological degree two. A nonzero exterior term would therefore require an invariant exterior two-form in a matrix entry of $a$, since the action on the coefficient space is trivial. This proves the stated extension.

**Products over vector weights.** For precision, in either endomorphism complex at fixed cochain degree an element is a family of coefficient matrices, one finite matrix for each source resolution degree. Each matrix has finitely many possible internal vector weights. Partition its entries by weight. Reindexing the product over source degrees identifies the whole complex degreewise with the **product** of the weight subcomplexes, since each given finite matrix receives entries from only finitely many weights. The endomorphism differential preserves these components. Cohomology is likewise a product, and the actual cohomology in each cochain degree is finite dimensional, by the same augmentation comparison as in ET. Choose the contractions componentwise as described above. The original attaching maps can have infinitely many vector weights, but the projected $a$ has only finitely many because it takes values in cohomology and there are only finitely many coefficient drops. After the triangular normalization, (EX7) expresses the actual $\alpha$ recursively in those finitely many components. Products of homogeneous maps add their vector weights, so all expanded terms in (RE2) are genuine finite sums at the stage where the weight calculation is used. This also explains why a naive direct-sum claim for the multigrading is unnecessary.

For the single orthogonal blocks in EX, $(\Lambda^2 V)^W=0$. Individual sign changes prove it in odd dimensions, and in even dimensions a flip of one index of a pair and one outside it suffices for $k\ge3$. For $k=2$ a transposition suffices. The same transposition argument works for one unitary block. A product with several unitary blocks can have invariant exterior two-forms, so the extra endpoint is not asserted there without its hypothesis.


## 4. The actual edge homomorphism and a general coinvariant obstruction

Let $S=\mathbb F_p[t_1,\ldots,t_k]$, $S_0=S^W$, $S_{0,+}$ its positive-degree ideal and $C=S\otimes\Lambda(e_1,\ldots,e_k)$. The bottom map
$$
               C\longrightarrow H^*(C\otimes\mathcal H,D),
                  \qquad c\longmapsto[c\otimes1]                \tag{RE3}
$$
is the actual classifying pullback $H^*(BA;\mathbb F_p)\to H^*(F/A;\mathbb F_p)$ in ET, up to consistent generator choices. In particular it is a ring map into the actual cohomology ring. We do **not** need the transferred complex to be a differential graded algebra.

To check this identification, start (EX5) in degree zero with the augmentation $P\to\mathbb F_p$ times the constant cellular cochain. The triangular changes of basis fix this summand and the perturbing differential kills it. Thus (RE3) passes through the transfer map $I$ as the ordinary representative $i(c)\otimes1$ with no higher terms. Its image in $\operatorname{Hom}_R(P,D_F)$ is the augmented group cocycle times the constant.

For an explicit comparison let $D_\bullet$ be the lifted cellular chains of $F$ and regard $P$ in homological degrees here. Under tensor-Hom adjunction the last cocycle is on $P\otimes D_\bullet$ with diagonal $A$-action, obtained using $1\otimes\epsilon_F$ into $P$. A cellular classifying map into a free contractible model for $EA$ induces, after chain comparison, an augmentation-preserving chain map $j:D_\bullet\to P$. Via the ordinary quotient cochains in (EX4) the classifying pullback uses $\epsilon_P\otimes j$ instead. These two maps to $P$ are chain homotopic, since $P\otimes D_\bullet$ has projective terms and both lift the same augmentation into the resolution $P$. Projectivity here follows from tensoring a free group module with a vector space carrying an action: on a free basis the change $g\otimes v\mapsto g\otimes g^{-1}v$ removes the diagonal action on the second factor. This proves the identification. Composition on resolution endomorphisms gives the usual cohomology product: using a diagonal lift $P\to P\otimes P$, a cocycle on the first factor followed by the remaining factor gives a chain lift of that cocycle, so composition computes cup product. Opposite-order conventions change only the usual graded signs.

**Coinvariant bound.** For any $W$ to which ET or ET+ applies,
$$
     \ker(\text{classifying pullback})\subseteq S_{0,+} C.
$$
Indeed all matrix entries of the transferred differential are in $S_{0,+}$. Thus every linearly independent family of residues in
$$
                  (S/S_{0,+}S)\otimes\Lambda(e_1,\dots,e_k)
$$
has linearly independent pullbacks. If $q$ is the largest cohomological degree occurring in $S/S_{0,+}S$, then $m\ge q+k$. This quotient is finite since each $t_i$ satisfies the monic orbit polynomial over $S_0$. If its degree-$q$ piece has dimension greater than one, then in fact $m\ge q+k+1$: a connected closed manifold has top cohomology of dimension at most one over a field. More generally, in the equality case the top coinvariant representation tensored with the exterior determinant must be trivial when the acting group is isotopically trivial on the connected fiber. Indeed the nonzero top cohomology forces orientability at odd $p$, and the action on the quotient preserves orientation by lifting to the orientable fiber.

For EX and EB the determinant polynomial argument in §4 of EX is valid. The signed transpositions fixing $t_i=\pm t_j$ and, for odd blocks, the single sign changes act by $-1$ on the determinant character. Vanishing on the fixed hyperplane is an identity in the polynomial quotient by its linear equation, even over a finite field. This avoids any inference from mere pointwise vanishing on a finite set. Divisibility and averaging therefore give the obstruction at the exact degree required.

## 5. Equality forces the ring of the elementary quotient

Keep the orthogonal and unitary block cases of EX and EB, the transfer range including equality, and denote the homogeneous polynomial generators of $S_0$ by $u_i$ with cohomological degrees $d_i$ as in EF. Put
$$
                  m_0=\sum_i(d_i-1).
$$
For any competing fiber component $F$ of this minimum dimension,
$$
 H^*(F/A;\mathbb F_p)\ \simeq        S/(u_1,\ldots,u_k)\otimes\Lambda(e_1,\ldots,e_k)          \tag{RE4}
$$
as a graded ring, by the classifying pullback. In particular its total Betti number is $2^k|W|$.

Here are the module details. The variables $u_i$ form a regular sequence on $S$ and $S$ is finite free over $S_0$. For a unitary block, take elementary symmetric functions. One elementary proof of freeness adjoins the roots $t_1,t_2,\ldots$ of the universal monic polynomial successively. At each step the next root satisfies the residual monic polynomial obtained by removing the previous roots. No lower-degree relation is possible over the current fraction field: permutations of the remaining independent variables fix that field and give every remaining root as a conjugate. Thus powers up to one below each residual degree form a free basis at that step. The invariant generators are independent since all original variables are integral over them and both parameter counts equal the transcendence degree. For odd orthogonal blocks use this construction on the squares, then adjoin independent square roots. For even orthogonal blocks replace the last invariant $(t_1\cdots t_k)^2$ by $t_1\cdots t_k$. The first $k-1$ generators and this last unsquared generator are still a regular sequence on $S$, since a nonzero divisor square implies a nonzero divisor. Their algebra is polynomial by the same integrality argument. Graded lifts of a homogeneous basis of the finite quotient span $S$ over it by induction on degree. The regular sequence gives the Hilbert series of the finite quotient by multiplying that of $S$ by $\prod(1-s^{d_i})$, so the resulting graded free surjection has equal Hilbert series on both sides and is an isomorphism. Separate blocks tensor together. The rank is $\prod_i(d_i/2)=|W|$ by taking the limit of the quotient series at $s=1$.

As in EF, $D_0=(S_0\otimes\mathcal H,D)$ has cohomology only $\mathbb F_p$ in degree zero at the minimum. The split injection by the determinant polynomial times the top exterior monomial shifts by $m_0$, hence excludes all positive cohomology. There is no shift-sign problem: multiplication by the exterior element is a degree-$m_0$ map and the differential anticommutes with it with the standard sign. The whole transferred complex is extension of scalars from $D_0$ to $C$ with the graded sign on the exterior factor. Since $C$ is free over $S_0$, its cohomology is generated by (RE3), and the kernel is exactly $S_{0,+} C$. The identification in §4 proves (RE4) as a ring, not just a vector-space formula.

The final two Koszul comparisons in EF also hold. Filtering first by the finite coefficient degree and then, for the other augmentation, by exterior length gives quasi-isomorphisms since each associated map is a shifted copy of an augmentation. In particular $\dim H^*(F;\mathbb F_p)=2^k$. It is the next step that identifies its product.

## 6. A torus bundle in two directions gives the fiber ring

**Ring refinement of EF.** At equality, every connected component $F$ under consideration has
$$
                  H^*(F;\mathbb F_p)\simeq
                      \Lambda_{\mathbb F_p}(b_1,\ldots,b_k),
                \qquad |b_i|=d_i-1 .                            \tag{RE5}
$$

Embed $A$ as the $p$-torsion in a $k$-torus $T$. Use the single smooth manifold
$$
                       E=(F\times T)/A
$$
where $A$ acts diagonally, by the given diffeomorphisms and torus translations. It fibers in two ways. Throughout the proof cohomology is over $\mathbb F_p$.

**First fibration.** In $T\to E\to F/A$ the action on torus cohomology is trivial. The cohomological Serre spectral sequence has second page
$$
          H^*(F/A)\otimes\Lambda(z_1,\ldots,z_k),
                   \qquad d_2 z_i=t_i ,
$$
after compatible nonzero scalings of the $z_i$. Here and below $t_i$ on the base denotes the classifying pullback. To check the transgression, first take the universal bundle $T\to EA\times_A T\to BA$. Its total space has the homotopy type of $T/A$ by the contractible fiber of the other projection. In one coordinate the restriction to the fiber in degree one is therefore multiplication by $p$ and vanishes. The only possible differential on that degree-one class is $d_2$ to the one-dimensional $H^2(B\mathbb Z/p)$, so it is nonzero. Coordinate projections and pullback along the classifying map give the displayed formula. This argument does not require any nonzero $t_i$ to remain nonzero after restriction to $F/A$.

By (RE4) the third page is the cohomology of
$$
       \Lambda(e_1,\ldots,e_k)\otimes
               \big(S/(u)\otimes\Lambda(z_i),\ d z_i=t_i\big).
$$
The second factor is an exterior algebra on $k$ generators of bidegrees $(d_i-2,1)$. One way to see the ring and the bidegrees at once is to tensor the two Koszul resolutions over $S$, on the sequences $(t_i)$ and $(u_i)$. Each is a free resolution of its degree-zero module in Koszul length, since both sequences are regular. Augmentation in either direction is a multiplicative quasi-isomorphism after tensoring with the other bounded free complex. The opposite computation is $\mathbb F_p\otimes\Lambda(b_i)$ with zero differential. Keeping internal polynomial degree $d_i$ and Koszul length one corresponds to base degree $d_i-2$ and fiber degree one in the displayed page.

All generators now have fiber degree zero or one, so no differential of order at least three can be nonzero on any generator. By multiplicativity no further differentials occur. The total cohomology is an exterior algebra on lifts of all these generators: choose the $e_i$ as base pullbacks and lift the others through the filtration. All generators are odd and $p$ is odd, hence their squares vanish. The ordered products form a basis because their leading classes do so in the finite associated graded space. Thus
$$
                 H^*(E)\simeq\Lambda(e_1,\ldots,e_k,b_1,\ldots,b_k).
$$

**Second fibration.** In $F\to E\to T/A$ the monodromy factors through the given $A$-action and is trivial on $H^*(F)$. The total dimension of the second page is therefore $2^k\dim H^*(F)=2^{2k}$ by EF, exactly the dimension just proved. Every differential vanishes and the restriction $H^*(E)\to H^*(F)$ is onto by the edge map. Each $e_i$ restricts to zero, since its class on $F/A$ came from the covering and the composite $F\to E\to F/A$ is the original covering. Factoring through the quotient by all $e_i$ now gives a surjection of equal total dimensions. This proves (RE5).

Both spectral sequences used here are for ordinary smooth fiber bundles of compact manifolds, except for the universal one-circle transgression calculation in degrees one and two. The first computation uses multiplicativity only after establishing the genuine ring (RE4). Neither the transfer model nor an isomorphism of graded vector spaces by itself would give the products on $F$.

## 7. The intermediate normalizer quotient

There is a second exterior algebra naturally attached to the forced action:
$$
          H^*(F/(A\rtimes W);\mathbb F_p)
                         \simeq \Lambda(du_1,\ldots,du_k),
                       \qquad |du_i|=d_i-1,                     \tag{RE6}
$$
where $du_i=\sum_j(\partial u_i/\partial t_j)e_j$ denotes the formal polynomial differential. Here the subgroup is $A\rtimes W$ with the *smaller* elementary abelian normal part, and the quotient map to $F/A$ is read in cohomology by pullback from $F/(A\rtimes W)$.

Indeed the free finite quotient by $W$ computes the invariant subring of (RE4), by averaging since $p\nmid |W|$. For completeness, $C^W$ is free over $S_0$ with basis the exterior monomials $du_I$. The Jacobian determinant of the $u_i$ in the $t_j$ equals a nonzero scalar times the polynomial $P$ of EX. For elementary symmetric functions use the Vandermonde determinant, for squares apply the chain rule, and for the even orthogonal last generator divide the last row for its square by twice the product of the variables. The scalar is a unit at odd $p$. Thus the displayed differential monomials give a basis over the fraction field. For an invariant form, wedge with each complementary $du_{I^c}$ to isolate the corresponding numerator in exterior top degree. Its scalar coefficient transforms by the determinant character and is divisible by $P$ by the same hyperplane argument as in EX. Dividing leaves an invariant polynomial, proving the basis assertion. Finally averaging commutes with quotient by the ideal generated by the invariant $u_i$: an invariant element in that ideal can be expressed using averaged coefficients. This proves (RE6).

## 8. Rational and integral consequences in a larger range

There is a useful criterion stronger than separation of **all** nonzero Betti numbers by gaps. Suppose
$$
           d_i\ne \sum_{j\in I}(d_j-1)
           \quad\text{for every generator }i
                   \text{ and every subset }I\subseteq\{1,\ldots,k\}.   \tag{RE7}
$$
Then both $F$ and $F/(A\rtimes W)$ have $p$-local integral cohomology rings exterior on the displayed odd degrees, and therefore have those exterior rings rationally. In particular neither has $p$-primary torsion.

Indeed in either space (RE5) or (RE6) gives zero mod-$p$ cohomology in each degree $d_i$. The integral group in that degree with $\mathbb Z_{(p)}$ coefficients has zero reduction modulo $p$ by the coefficient sequence, hence vanishes by finite generation over this local ring. Every mod-$p$ algebra generator in degree $d_i-1$ therefore lifts. Products show that reduction is onto in all degrees, and the same coefficient sequence gives injectivity of multiplication by $p$ on every $p$-local cohomology group. The groups are free over $\mathbb Z_{(p)}$, and the lifted exterior products form a basis by reduction. Odd squares vanish since two is a unit. This proves the assertions.

In particular (RE7) holds for single $SO(2k+1)$ blocks with $k\le8$. All odd generator degrees are $3\bmod 4$; a nonempty subset summing to a multiple of four requires at least four members, whose smallest possible sum is $3+7+11+15=36>4k$. It also holds for single $SO(2k)$ blocks with even $k\le8$. Here the extra generator is $2k-1$, still $3\bmod 4$. For $k=2$ there are fewer than four generators. For $k=4,6,8$ the smallest four-member sums are $28,32,36$ respectively, exceeding the corresponding largest $d_i$. These examples include cases with adjacent nonzero mod-$p$ Betti numbers. No unrestricted rational exterior conclusion is claimed at resonant degrees.

As a concrete application in dimension four, the minimum smooth dimension ten in EX requires on **every** connected regular fiber component
$$
             H^*(F;\mathbb Z_{(p)})\simeq
                          \Lambda_{\mathbb Z_{(p)}}(b_1,b_2),
                       \qquad |b_1|=|b_2|=3 .
$$
This is stronger than the Betti count and still does not identify the fiber up to diffeomorphism.

## 9. For the extremal dimension one can remove the prime square entirely

There is a shorter alternative lower bound for the **geometric conclusion** of EX. Independently recovered here, the duality argument was also used in the original route to EX. It does not replace ET for the stronger equal-dimension ring statements above.

**Elementary normalizer theorem.** In the single orthogonal construction of EX, or any product of its orthogonal blocks, replace $A^+$ itself by $A=(\mathbb Z/p)^k$ and use rotations of order $p$. The same largest minimum dimension and the same lower bound for every competitor hold. One may also include **one** unitary block $U(a)$ with all the orthogonal blocks. It suffices that $p$ be odd, $p\nmid |W|$, and $p\ge m_0+1$ where $m_0$ is the claimed minimum fiber dimension. The original large prime of EX always works.

### 9.1. The single-group model

Use just the periodic resolution of $A$ with generators $y_i=g_i-g_i^{-1}$ of coordinate weight one and exponents truncated at $p$. For a free cohomologically trivial action of $A\rtimes W$ on a closed connected $m$-manifold, $m\le p-2$, the triangular construction gives
$$
                H^*(F/A;\mathbb F_p)\cong
                   H^*(C\otimes H^*(F;\mathbb F_p),D)
                       \quad\text{as }W\text{-modules},           \tag{RE8}
$$
where $D$ is multiplication by a matrix of **invariant polynomial-exterior elements** of cohomological degree at least two. In particular a term may multiply by exterior generators, but cannot contract them.

For the proof take the same contraction for (EX7) and the final transfer, with no group restriction. The coordinate weights now give
$$
            p A_j+B_j=p\sum_{i=0}^\ell a_{ij}
                                  +\sum_{i=0}^\ell b_{ij}.
$$
The last sum is at most $\ell+1\le m+1<p$. Hence $B_j=\sum b_{ij}$ and $A_j=\sum a_{ij}$ whenever the output is nonzero. Equality of cohomological degrees leaves no homotopy, so $\ell=1$. The remaining action is ordinary multiplication. Invariance uses the trivial action on the coefficient space and the minimum degree uses strict coefficient drop. The product convention of §3 applies unchanged.

### 9.2. The two determinant degrees

First take only orthogonal blocks. Write $\chi$ for the product determinant character in the torus representations and $P$ for the product of the determinant polynomials of EX, of cohomological degree $q$. Then the bottom class $P\otimes1$ in (RE8) survives. Indeed any boundary hitting exterior degree zero can use only purely polynomial parts of the multipliers, and these are positive-degree invariant polynomials. The same determinant projection as in EX excludes a boundary. Thus $H^q(F/A)$ contains $\chi$.

There is no copy of $\chi$ in **any** total degree below $k$ in (RE8). To see this on $C$, in one odd orthogonal block each sign change requires an odd total exponent of that coordinate in a monomial, counting polynomial and exterior powers together. Thus at least one unit of degree is needed per coordinate. In an even orthogonal block all those parities must coincide. If all are odd the same bound holds. If all are even, a monomial with two unused coordinates has zero coefficient in a determinant vector, since their transposition fixes the monomial and has negative character. Each used coordinate of positive even total exponent costs at least three cohomological degrees, the cheapest possibility being $t_i e_i$. Hence the degree is at least $3(k_{\rm block}-1)\ge k_{\rm block}$ for an even block of rank at least two. Product blocks add the bounds. The coefficient space is trivial under $W$ and supported in nonnegative degrees, and $|W|$ is invertible, so passing to cohomology cannot introduce this character sooner.

The topology in EX supplies **isotopic** triviality, which permits orienting the fiber for this duality argument. If the chosen connected component $F$ is nonorientable, replace it by its connected orientation double cover. Each group element has the canonical lift on local orientations, lifts compose, and an isotopy to the identity lifts to an isotopy of the canonical lift. The action is still free. Thus we can assume $F$ orientable and the action orientation preserving. Then $F/A$ is oriented and $W$ preserves orientation. By equivariant Poincaré duality the self-inverse character $\chi$ in degree $q$ must occur in degree $m-q$. The preceding lower bound gives
$$
                          m\ge q+k=m_0 .
$$
Under a contrary assumption $m<m_0$ the single-group transfer range holds. This proves the orthogonal claim.

### 9.3. One unitary block

For a permutation block of rank $a$ the transposition argument with unused coordinates gives a lower bound $a-1$ for the sign character in the entire polynomial-exterior algebra. Thus with one unitary block the complementary-degree bound is $k-1$. Recover the missing degree by using the invariant exterior linear form $e=e_1+\cdots+e_a$ on the unitary block. The class
$$
                             P e\otimes1
$$
is a nonzero determinant class in degree $q+1$. To check that it is not a boundary, project the degree-one exterior component to the coefficient on its invariant line using the functional taking the average of the unitary-block coefficients and killing the other coordinates. This functional takes $e$ to one. A contributing matrix entry has exterior degree zero or one. Its polynomial coefficients are of strictly positive degree, since an entry of degree one is impossible. For exterior degree zero the polynomial is invariant, and character projection of the smaller source polynomial gives zero as before. For exterior degree one the averaging functional applied to the entry gives an invariant polynomial of positive degree. Apply the same character projection. In both cases the result cannot be $P$. This includes $a=1$. Poincaré duality now gives $m\ge(q+1)+(k-1)=m_0$.

In the geometric construction the regular surgeries, local lifting, and connected group bundle upper bounds are unchanged when the rotations have order $p$ instead of $p^2$. In dimension three the rotational dihedral link has main meridian of order $p$ rather than $p^2$, still generating with any half-turn. For example the dimension-ten conclusion over the four-dimensional orthogonal base already works with the group $(\mathbb Z/7)^2\rtimes W(D_2)$ of order $196$, where $W(D_2)$ is the four-element even signed permutation group. This is a separate smaller-isotropy example. It does not require replacing the examples of EX used for the ring theorem.


## 10. Much smaller elementary groups for orthogonal blocks

The argument of §9 can be sharpened further by allowing higher terms in the transferred differential and checking only what can reach the polynomial determinant. Here the internal vector weights in §3 matter.

**Sharper elementary bound.** For any product of the orthogonal blocks alone, it suffices to take an odd prime satisfying, block by block,
$$
        p\ge 2k+1\quad\text{for }SO(2k+1),\qquad
        p\ge 2k-1\quad\text{for }SO(2k),\quad k\ge2
                    \text{ in the even case}.                    \tag{RE9}
$$
These inequalities guarantee $p\nmid |W|$. They involve only the individual block sizes. In particular the extremal four-dimensional example can use
$$
                (\mathbb Z/3)^2\rtimes W(D_2)
                       \quad\text{of order }36.                 \tag{RE10}
$$
The group in (RE10) is isomorphic to $S_3\times S_3$: the sum and difference coordinates on $(\mathbb Z/3)^2$ change the two commuting signed transpositions into independent sign changes. This statement concerns the minimum dimension, independent of the stronger ring requirements for the prime-square examples.

**Proof.** Work on the oriented fiber or orientation cover as in §9.2. Use the single-group contraction of §9.1 without its dimension cutoff. The transferred complex still has underlying $W$-module $C\otimes\mathcal H$, and every term of its differential strictly lowers coefficient degree. It is no longer asserted that all terms act by multiplication. The term with one entry still does, and all its matrix entries are invariant.

Here is what survives from the weight argument for a term of arbitrary length $\ell$ applied to a monomial input. As before $a_{ij}$ is the polynomial exponent of coordinate $j$ in the $i$-th entry and $b_{ij}$ its exterior exponent, with index zero for the source class. Expand first in the invariant normalized entries $a=\pi\alpha$ from (EX7), then in their monomials. If the output is **purely polynomial**, with exponents $A_j$, there must be integers $c_j\ge0$ with
$$
           \sum_{i=0}^\ell b_{ij}=p c_j,\qquad
           A_j=\sum_{i=0}^\ell a_{ij}+c_j,\qquad
           \ell-1=(p-2)\sum_j c_j .                            \tag{RE11}
$$
These follow from coordinate weights and the cohomological degree loss. Thus a term with $\ell>1$ has some $c_j>0$.

Let $I=S_{0,+}S$. In a block of either type, $t_j^{2k}=0$ modulo $I$, by the monic polynomial for the $k$ squares with all elementary symmetric coefficients zero there. In an even block we have in addition
$$
                   \prod_{j\text{ in block}}t_j=0,
                    \qquad t_j^{2k-1}=0\pmod I .
$$
For the last relation divide the polynomial identity $\prod_i(X-t_i^2)=X^k$ in the quotient by the monic factor $X-t_j^2$ with remainder. The constant coefficient gives $\prod_{i\ne j} t_i^2=\pm t_j^{2k-2}$. Multiply by $t_j$.

Suppose a proposed output monomial does not already vanish modulo $I$. In every even block there is then a coordinate $h$ with $A_h=0$. By (RE11) all input polynomial and exterior exponents at $h$ are zero. Since **each** of the $\ell$ entries is $W$-invariant, in every monomial of such an entry the total exponents $a_{ij}+b_{ij}$ have common parity in the even block. This follows by applying all even sign changes. The zero coordinate forces these common parities to be even. In each odd block they are even directly by the individual sign changes. In particular
$$
                            a_{ij}\ge b_{ij}
                    \qquad(i\ge1,\ \text{every }j).
$$
For a coordinate with $c_j>0$ it follows that
$$
              A_j\ge p c_j-b_{0j}+c_j\ge p .
$$
By (RE9) and the just-proved powers in $I$, this output vanishes after all. Hence every higher term of the differential has polynomial output in $I$. With one entry, a polynomial output can come only from multiplication by an invariant polynomial of positive degree. It too belongs to $I$.

The polynomial determinant $P$ of EX is nonzero modulo $I$ by the original character argument. Therefore $P\otimes1$ cannot be a boundary even in this longer transferred complex. It is closed by strict coefficient drop. Its character cannot occur below degree $k_{\rm total}$ by §9.2, independently of the form of the differential. The duality proof gives $m\ge q+k_{\rm total}$ with no small-dimension hypothesis on the transfer. This proves the sharper lower bound. The upper construction still uses the same group embeddings and surgeries as in §9.3.
