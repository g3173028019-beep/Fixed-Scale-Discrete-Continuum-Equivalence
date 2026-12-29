# Spatial reconstruction from a complete low band

26 December 2026. Positive jump generators, fixed edge length, and no prescribed site coordinates.

The second nonconstant level of the square four-torus imposes a sharp local restriction. Each positive edge changes **at most one** of the four recovered angles. With equal edge rates and at most eight neighbors the complete finite model has to be a graph covering of a four-dimensional cycle grid. The exact additional test is a spectral gap for functions of zero mean on each fiber. Site separation or a local test counting squares forces the covering to be trivial. Without these tests there are degree-eight examples with any prescribed higher integer growth exponent over a specified finite range, and even examples with tree balls of arbitrary prescribed radius.

**Related fixed-step results.** [X6–X7](dimension_time.md) classify the smallest allowed per-coordinate jumps at four insertions, give a finite-range positive construction for arbitrary fixed observation order and cutoff, and certify an 89-mode example through seven insertions with a discrepancy at eight. [X8–X11](dimension_jump.md) prove a strictly stronger jump obstruction from the global spectral gap, an arithmetic obstruction to the optimal conditional law and a general lower bound on the number of destinations per row. The two accompanying scripts certify the concrete inequalities and the finite polynomial calculation.

Here a positive graph generator means
\[
 Hf(x)=\sum_y c_{xy}(f(x)-f(y)),\qquad c_{xy}\ge0 .
\]
It is the action of this generator on a complete band that is compared. A finite transition matching one positive heat time need not obey the same edge restrictions. The use of the generator does give exact matching of its semigroup on the band at every time.

## 1. An edge restriction independent of the dimension and of flatness

Use a unital real linear equivalence preserving the second and fourth moments, and complexify with conjugation when convenient. With strictly positive site weights and smooth functions of full-support volume, any relation among pair products is carried pointwise to the other side. Indeed its squared norm is a polarized fourth moment, with units for shorter terms. In particular an identity that a vector of functions has length one is transported. These arguments require no point map.

**Proposition X1.** Suppose two tuples \(F=(f_i)\), \(G=(g_j)\) of real functions of pointwise Euclidean length one belong to a smooth observed space on a closed Riemannian manifold. Suppose all \(f_i g_j\) belong as well. Assume equivalence as above with a finite space of functions and equality of the compressed Dirichlet quadratic forms. Then each positive directed edge keeps at least one of the two tuples fixed.

If the spaces are invariant and the generator intertwines the actual Laplacian, then on the manifold
\[
                         \langle df_i,dg_j\rangle=0
                       \qquad\text{everywhere, for all }i,j .
 \tag{1}
\]
Conversely this edge restriction ensures the mixed Leibniz rule for the finite generator. Thus once the single tuples are eigenfunctions, it also fixes the eigenvalues on all mixed products.

**Proof.** Write \(E(F)=\sum_i\langle f_i,Hf_i\rangle_w\), with \(\Delta\) and volume in place of \(H,w\) in the smooth case. On the manifold
\[
 E(F)+E(G)-E(F\otimes G)=0
\]
by the product rule and \(\sum_i f_i\,df_i=\sum_j g_j\,dg_j=0\). For the transported finite tuples the same difference is
\[
 \sum_{x,y}w_x c_{xy}
   (1-F(x)\cdot F(y))(1-G(x)\cdot G(y))
 =\frac14\sum_{x,y} w_x c_{xy}
       \|F(x)-F(y)\|^2\|G(x)-G(y)\|^2 .
 \tag{2}
\]
Every summand is nonnegative. This proof does not use reversibility. On each edge the product of the two increments now vanishes, so \(H(f_i g_j)=f_i Hg_j+g_j Hf_i\) pointwise. Under the stronger hypotheses this is a relation among pair products of observed functions. Transport it back and use the smooth Laplacian product rule to obtain (1). \(\square\)

The same proof with \(F=G\) includes the obstruction from a unit tuple and all its own quadratic products. For two different tuples it gives an obstruction even with **no squares in the band**. For example take a four-torus of angles with constant cometric \(R^{-2}(I+\eta(E_{12}+E_{21}))\), \(0<|\eta|\le1/4\). At cutoff \((2+2|\eta|)R^{-2}\) all signed mixed first characters occur. Any frequency with an entry of magnitude at least two costs at least \(4(1-|\eta|)R^{-2}\), strictly higher. Equation (1) applied to the first two circle tuples is impossible, since their phase differentials have inner product \(\eta R^{-2}\). Equivalently, the mixed frequencies have unequal energies even though the graph mixed Leibniz rule would make both energies \(2R^{-2}\). This obstruction is exact for an invariant band. The same mixed energy discrepancy also rules out equality of the compressed forms in this particular example, by testing the unit complex characters in (2) after disjointness.

For \(d\) pairwise compatible circle tuples \(u_j\) with \(Hu_j=\lambda_j u_j\), \(\lambda_j>0\), each vertex has to change every coordinate. If all positive edge rates satisfy \(2c_{xy}>\max_j\lambda_j\), no change is antipodal, by the real part of the row equation divided by \(u_j(x)\). The imaginary part then requires at least two different neighbors for each coordinate. Hence the degree is at least \(2d\). For the common-rate classification below, antipodal changes are excluded by the same inequality.

## 2. Classification at the least possible degree

Fix \(a>0\) and a positive \(\lambda\) with \(a^2\lambda<2\). Use a finite connected simple undirected graph \(X\) with all edge lengths \(a\), uniform site mass, and operator
\[
                     H=a^{-2}(\deg-A_X)
\]
where \(\deg\) denotes the degree matrix. Set \(R=\lambda^{-1/2}\). Compare the **whole** space \(H\le2\lambda\) with the complete \(\Delta\le 2\lambda\) band of a square flat four-torus of circle radius \(R\), retaining the unit, second and fourth moments and the restricted operator. The continuum band has dimension 33, with frequencies \(0,\ \pm e_j,\ \pm e_i\pm e_j\) for \(i<j\). Write \(B_M\) for the nearest-neighbor product of four cycles of length \(M\), with this same edge length and operator convention. A graph covering maps the neighbors of each vertex bijectively to those of its image.

**Theorem X2.** Any matching graph has minimum degree at least eight. Among graphs of maximum degree at most eight, the following are necessary and sufficient for equivalence.

1. There is an integer \(M\ge5\) with \(\lambda=4a^{-2}\sin^2(\pi/M)\).
2. There is a graph covering \(p:X\to B_M\).
3. For every nonzero \(f\) with \(\sum_{p(x)=b}f(x)=0\) for each \(b\in B_M\),
\[
                          \langle f,Hf\rangle>2\lambda\|f\|^2 .
 \tag{3}
\]

The covering is recovered up to a translation, sign changes and permutation of the grid coordinates. Thus the conditions can also be tested directly, without a search among independently given point maps. If \(\lambda\) is unspecified, it is the first positive eigenvalue.

**Proof of necessity.** Transport the four complex characters to unit-modulus functions \(u_j\) on \(X\). Their mixed products and conjugates are actual pointwise products in the band. Apply X1 to the real and imaginary parts of each pair. The degree bound follows from the preceding row argument. At maximum degree eight, every edge changes exactly one phase and every vertex has two changing neighbors per phase. For the pair of changes in phase \(j\) the two unit ratios sum to the positive number \(2-a^2\lambda\). Hence they are \(e^{i\theta},e^{-i\theta}\) for a common \(0<\theta<\pi/2\), with \(2-2\cos\theta=a^2\lambda\).

Following positive steps on the finite vertex set forces \(e^{i\theta}\) to have finite order \(M\), so \(\theta=2\pi k/M\) with \((k,M)=1\), \(1\le k<M/4\). Normalize the four phases to be 1 at one vertex. Each vertex now has a unique coordinate vector modulo \(M\) of exponents of \(e^{i\theta}\). The resulting map is a local bijection, onto since the target is connected. Pulling back \(e^{2\pi i b_1/M}\) from the target gives a nonconstant eigenfunction of energy \(4a^{-2}\sin^2(\pi/M)\). If \(k>1\) this contradicts minimality of \(\lambda\). Thus \(k=1\).

Adjacent fibers have equal cardinalities by the edge bijections, so the pushforward is uniform. Pullback intertwines the **full** grid operator. Its range and orthogonal complement are invariant and the latter consists exactly of the functions in (3). Completeness forces (3), since the transported 33-dimensional band already consists entirely of pullbacks.

For intrinsic recovery, a normalized first-level function with fourth norm 1 has constant modulus. In the continuum first level this happens only for an individual character times a phase. Indeed if the Fourier support contained two or more characters, a generic linear functional has a unique maximum and minimum on it. Their difference has a nonzero coefficient in the squared modulus, arising from a unique ordered pair. The fourth form therefore identifies the eight lines in four conjugate pairs even after transport. Evaluating normalized representatives and dividing their values by those at one common vertex recovers the map just proved to exist. Equivalently, on a given graph find the lines by the norm equality, pair by conjugation, form the phase exponents and test the local bijections and (3). These direct tests do not assume the equivalence.

**Sufficiency.** The grid energy of a frequency \(m\) is \(4a^{-2}\sum_j\sin^2(\pi m_j/M)\). Any least absolute residue of magnitude at least two contributes at least \(4\cos^2(\pi/M)\lambda>2\lambda\). Hence the grid has precisely the same 33 modes and energies. Products up to degree four have frequencies of each coordinate of magnitude at most four, so congruence to zero modulo \(M\) agrees with equality to zero. This gives both moments by exact Fourier averaging. Pullback and (3) give the entire claimed comparison. \(\square\)

The same argument works at any threshold \(\Lambda\) with
\[
       2\lambda\le\Lambda<\min(4,4\cos^2(\pi/M))\,\lambda
\]
after replacing the right side in (3) by \(\Lambda\). Include the eight signed triples for each three-element support when \(\Lambda\ge3\lambda\). Their pullback identities follow by multiplying a retained pair by a single. The necessity of the upper bound \(4\cos^2(\pi/M)\lambda\) for \(\Lambda<4\lambda\) follows as well, since otherwise the grid double character is an extra mode. An analogous argument applies to more general tuples of rectangular frequencies when all singles and signed mixed pairs are present and all doubles excluded.

The smooth converse in [T6](../intrinsic_moments_20261216/torus.md) makes this an intrinsic four-dimensional recognition result in the indicated class. Briefly, unit phases and their products imply harmonic phase differentials with Gram matrix \(\lambda I\). The phase map is a Riemannian submersion, which requires dimension at least four. In dimension four it is a local isometry and a finite covering. A proper covering would have a frequency of the dual covering lattice outside \(\mathbb Z^4\) with each component of magnitude at most \(1/2\), of energy at most \(\lambda\). This contradicts completeness. Thus there is just one smooth four-dimensional metric up to isometry. Higher-dimensional smooth spaces may have invisible fibers.

## 3. When the actual microscopic grid is forced

**Theorem X3.** Under the equivalent conditions of X2, the following are equivalent.

1. The band separates the sites of \(X\).
2. The graph has \(M^4\) vertices.
3. Every vertex belongs to 24 distinct simple cycles of length four.
4. The graph is the ordinary product grid \(B_M\), with the recovered covering of degree one.

**Proof.** Every band function is pulled back from \(B_M\) and the phases separate the base. The fibers have a common size. This proves the assertions involving 1 and 2. The ordinary grid has 24 squares at each vertex, one for each of \({4\choose2}2^2\) unordered pairs of signed directions in distinct axes. Any simple four-cycle in the covering projects to a nonbacktracking closed walk of length four on the base. Since \(M\ge5\), every such walk is a square, and its lift from a chosen starting vertex in a chosen orientation is unique. Thus 24 is the maximum possible, and attaining it everywhere means every square lifts closed.

Let \(T_j\) denote the permutation of sites stepping positively along axis \(j\), as recovered from the phases. Closed lifts of the squares imply \(T_iT_j=T_jT_i\). By connectivity the action of \(\mathbb Z^4\) is transitive. The stabilizer \(\Gamma\) of a site is contained in \(M\mathbb Z^4\) because all closed paths project to closed paths. Thus \(X\) is the ordinary axis graph on the finite group \(\mathbb Z^4/\Gamma\). If \(\Gamma\subsetneq M\mathbb Z^4\), some character is outside the pulled-back frequency group \(M^{-1}\mathbb Z^4/\mathbb Z^4\). Subtracting a pulled-back frequency gives another such character with frequency \(\xi\) satisfying \(|\xi_j|\le 1/(2M)\). Its energy is at most
\[
     16a^{-2}\sin^2(\pi/(2M))=\frac{\lambda}{\cos^2(\pi/(2M))}<2\lambda .
\]
Character orthogonality makes it perpendicular to all pullbacks, contrary to (3). This proves 3 implies 4. \(\square\)

Thus an intrinsic radius-two check on the unlabelled graph, in combination with the complete spectral comparison, can replace a global separation hypothesis. Counting squares without completeness would allow larger abelian coverings.

**Spatial consequences.** Write \(d_X\) for graph path distance with length \(a\), \(d_B\) for the base grid path distance, \(d_T\) for the recovered geodesic torus distance, and
\[
                         \kappa_M=\frac{\pi}{M\sin(\pi/M)} .
\]
For arbitrary sites \(x,y\),
\[
 \frac{\kappa_M}{2}d_B(p(x),p(y))
 \le d_T(p(x),p(y))\le \kappa_M d_B(p(x),p(y))
 \le \kappa_M d_X(x,y).
 \tag{4}
\]
Indeed the four reduced coordinate differences give the one-norm for \(d_B/a\) and the Euclidean norm for \(d_T/(\kappa_M a)\). The shortest distance from \(x\) to the fiber of \(p(y)\) is exactly \(d_B(p(x),p(y))\), by lifting a shortest path. Each jump costs exactly \(\kappa_M a\) in the recovered metric. Distinct **base** points are separated by at least this amount, and coordinate rounding covers the torus at this same radius. Under X3 the lower bound in (4) is \(\kappa_M d_X/2\). The shortest spectral wavelength retained is \(2\pi/\sqrt{2\lambda}=\kappa_M Ma/\sqrt{2}\). All statements hold at fixed \(a\) and one finite \(M\).

If the covering degree is \(s\), every ball of radius \(ra\) maps onto the full grid ball. For integers \(0\le 2r<M\) this yields
\[
 V_4(r)\le |B_X(x,ra)|\le s V_4(r),\qquad
 V_d(r)=\sum_{j=0}^{d}2^j{d\choose j}{r\choose j}.
 \tag{5}
\]
The count \(V_d\) chooses the nonzero coordinates, their signs and the positive parts summing to at most \(r\). Thus any upper bound \(C r^n\) with \(n<4\) requires \(C\ge V_4(r)/r^n\) already at a single radius \(r>0\) in this range. For example \(V_4(r)\ge(2/3)r^4\) by expansion. A lower bound \(c r^n\) with \(n>4\) requires \(s\ge c r^n/V_4(r)\). If every fiber has diameter at most \(Da\), a useful alternative upper bound is
\[
 |B_X(x,ra)|\le V_4(r)\left(1+8\sum_{i=0}^{\lfloor D\rfloor-1}7^i\right)
\]
by the degree bound. These inequalities retain their constants on the stated finite range. A bare power exponent on a single finite space with unrestricted constants would carry no information.

**A second convention for \(n\).** If the microscopic input is itself a Cartesian product of \(n\) cycles of lengths \(M_j\ge5\) with edge rate \(a^{-2}\), there is a simple exact test even when \(2n>8\). Order the lengths decreasingly. Equivalence at this cutoff holds exactly when \(n\ge4\), the first four lengths coincide with the \(M\) of X2, and every remaining length satisfies
\[
                     \sin^2(\pi/M_j)>2\sin^2(\pi/M).
\]
Indeed the first eigenvalue multiplicity is twice the number of longest cycles. They already supply every one of the 33 required modes. The strict inequality excludes precisely every further contribution on the remaining factors. This proves necessity and sufficiency by the same Fourier computation as in X2. Under site separation \(n=4\) is necessary. Without it, at any \(M\) permitting the strict inequality for a length of at least five, arbitrary additional factors are possible.

## 4. Eight neighbors can support every higher integer growth exponent

The next examples have no edge on which every observed function is constant. Every elementary edge moves the recovered point to a nearest neighbor. There is still no upper dimension bound from the observations and the degree alone.

**Theorem X4.** Fix \(k\ge1\), an integer \(h\ge5\), and \(L=2k+4\). Take **one** integer \(M\) divisible by \(2k\) with \(M>\pi k L h\). There is a degree-eight graph \(X\) satisfying X2 with \(h^k\) sites per fiber. With \(n=4+k\) its ball sizes satisfy, simultaneously at all sites and all integer radii \(1\le r<h/4\),
\[
             \left(\frac{r}{n(L+1)}\right)^n
                \le |B_X(x,ra)|\le (5r)^n.
 \tag{6}
\]
Thus any prescribed finite range of radii is possible by choosing \(h\) once. The constants depend only on \(n\). The same \(M\) can be used to compare the example with the ordinary four-dimensional grid.

**Construction.** Use the vertex set
\[
       (\mathbb Z/M)^4\times(\mathbb Z/h)^k,
                 \qquad (b,z)=(b_1,b_2,b_3,b_4,z).
\]
Define \(\chi\) on residues modulo \(2k\) by \(\chi(2j-2)=0\), \(\chi(2j-1)=e_j\) for \(1\le j\le k\). Put one undirected edge from every site to its image under each of the permutations
\[
 T_i(b,z)=(b+e_i,z)\quad(i=1,3,4),\qquad
 T_2(b,z)=(b+e_2,z+\chi(b_1)).
\]
The first coordinate modulo \(2k\) is well defined by divisibility. All rates are \(a^{-2}\). Projection onto \(b\) is a graph covering. At \(b_1=2j-2\bmod 2k\) the successive steps \(+1,+2,-1,-2\) return to the same base with \(z\) increased by \(e_j\). From any starting residue, reach this residue in at most \(k\) first-axis steps and undo them afterward. This realizes every elementary change of \(z\) alone in at most \(L\) steps and proves connectivity.

**Gap proof.** Let \(E_*(f)=a^2\langle f,Hf\rangle=\sum_{i=1}^4\|f\circ T_i-f\|^2\). Any fixed word \(W\) of length at most \(L\) in the steps and their inverses satisfies
\[
                       \|f\circ W-f\|^2\le L^2 E_*(f)
\]
by telescoping and invariance of the uniform measure under each permutation. For each \(j\) the word realizing \(U_j:(b,z)\mapsto(b,z+e_j)\) depends only on the starting residue of \(b_1\bmod 2k\). Split the norm into these \(2k\) classes and bound each by the full norm for its word. Therefore
\[
           \sum_{j=1}^k\|f\circ U_j-f\|^2\le 2k^2 L^2 E_*(f).
\]
On functions of zero mean in every fiber the left side is at least \(4\sin^2(\pi/h)\|f\|^2\) by the ordinary \(k\)-cycle-product spectrum. It follows that
\[
 \frac{E_*(f)}{\|f\|^2}\ge
       \frac{4\sin^2(\pi/h)}{2k^2L^2}
       \ge\frac{8}{k^2L^2h^2}>
        8\sin^2(\pi/M)=2a^2\lambda .
\]
This proves (3), using \(\sin(\pi/h)\ge2/h\) and the stated choice of \(M\).

**Growth proof.** Compare with the ordinary nearest-neighbor product metric \(d_0\) of all \(4+k\) cycles. Each edge of \(X\) costs at most \(2a\) in \(d_0\). Every elementary move of the ordinary product can be made in at most \(L+1\) steps of \(X\), by correcting the shift of \(z\) after a second-axis move. Hence
\[
                    d_0/2\le d_X\le(L+1)d_0 .
\]
The product ball of radius \(ra/(L+1)\) contains the coordinate cube of radius \(\lfloor r/(n(L+1))\rfloor\) in steps. The product ball of radius \(2ra\) is contained in the cube of radius \(2r\). These cubes have no coordinate wrap at the indicated radii, which proves (6). \(\square\)

For example \(k=1\) gives an ordinary alternating rule on even and odd first layers with one hidden cyclic coordinate. The explicit choice \(h=256,\ M=5120\) meets the strict inequality. It yields growth bounds through 63 steps while the shortest retained wavelength exceeds \(3600a\). No edges were added to the eight available at a site. The periodic rule can be specified on the graph before any continuum is considered.

## 5. Even a prescribed tree neighborhood is possible

**Theorem X5.** For every positive integer \(r\) there is a finite connected vertex-transitive degree-eight graph satisfying X2 for which the induced ball of radius \(ra\) at every vertex is the ball of the eight-regular tree. In particular it has \(1+8\sum_{j=0}^{r-1}7^j\) vertices.

**Proof.** Start with the finite set of reduced words of length at most \(2r+1\) on four letters and their inverses. Right multiplication with cancellation by each positive letter defines a partial bijection where both endpoints belong to that set. Extend each to a permutation by arbitrarily matching the remaining domain and image. For the negative letters use the inverse permutations. Let \(G\) be the finite permutation group they generate, with generators \(g_i\), using the convention of a right action. Every nonempty reduced word of length at most \(2r+1\) moves the empty word to that very word. Hence \(G\) has no such relation.

For an integer \(M\) divisible by \(|G|\), form the subgroup
\[
             A=\langle(e_i,g_i):1\le i\le4\rangle
                    \ \le\ (\mathbb Z/M)^4\times G .
\]
Use its undirected Cayley graph in these generators. Projection onto the first factor gives a covering of \(B_M\) when \(M\ge5\). Its kernel is exactly \(0\times [G,G]\). In fact a word closing in the first factor has exponent sums divisible by \(M\), hence represents zero in the abelianization of \(G\). Conversely each commutator of elements of \(G\) is represented by the commutator of two representing words, with all exponent sums zero.

Choose \(L\ge1\) so each element of \([G,G]\) can be written by such a zero-exponent word of length at most \(L\). The bound \(L=\max(1,4(|G|-1)^2)\) suffices. The commutators generate \([G,G]\) and are closed under inverses. At most \(|G|-1\) of them are needed by a shortest path, and each argument of a commutator has word length at most \(|G|-1\). Choose \(M\ge5\) divisible by \(|G|\) and larger than \(2\pi L\). This is an explicit finite prescription.

For any zero-fiber-mean \(f\), the average over the kernel of \(\|f\circ R_u-f\|^2\) is \(2\|f\|^2\) because the kernel average of the right translates \(f\circ R_u\) vanishes. Each summand is at most \(L^2 E_*(f)\) by the word estimate in X4. Thus \(E_*(f)/\|f\|^2\ge 2/L^2>8\sin^2(\pi/M)\), as required. Finally any reduced relation of length at most \(2r+1\) in \(A\) would be one in \(G\). Two distinct reduced paths of length at most \(r\) from a vertex cannot collide, and no extra edge can join their endpoints. This proves the tree claim. \(\square\)

The cost in \(M\) of this construction can be large. It asserts no fixed positive ratio of tree radius to wavelength. In X4 one can choose \(M\) as the first admissible multiple of \(2k\), in which case \(M/h\le\pi kL+2k/h\).

## 6. What more observations can and cannot distinguish

Every covering in X2 has the same stationary observations as **the finite base grid** for every number of factors drawn from the retained band, at every list of delays of the continuous-time chain. Indeed pullback is unital, multiplicative, preserves averages, and intertwines \(e^{-tH}\) on the whole base algebra. Applying these facts successively from the last factor proves the assertion. This remains true even for all functions pulled back from the base. It explains why further observations of these phases cannot detect the hidden sheets.

Comparison of any of these finite graphs to **the continuum** has a stricter scope. For example the pair product \(u_1^2\) has unit norm and its delayed autocorrelation on every covering is
\[
       \exp[-4t\lambda\cos^2(\pi/M)],
\]
whereas on the smooth torus it is \(\exp[-4t\lambda]\). This is a discrepancy in a four-insertion statistic for every \(t>0\), since the two factors at either end may be simultaneous. The exact equivalence concerns the complete low band, its measured product Gram form and its invariant generator. The strength of the microscopic nonuniqueness result survives even much richer tests comparing the finite models to one another.
