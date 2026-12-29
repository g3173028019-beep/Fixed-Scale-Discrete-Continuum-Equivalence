# NC. The obstruction from long components at a fixed label scale

## 1. Geometry of the incidence graph

Fix \(d\ge2\) and a nonabelian torsion-free finitely generated nilpotent group \(Y\) of polynomial growth degree \(Q=d+1\), with any word distance. Write \(A\) for a bounded-degree graph of states carrying a regular map \(f:A\to Y\) and a map \(\pi:A\to\mathbb Z^d\) which is a Lipschitz quotient. Regular means Lipschitz with uniformly bounded point fibers. Take graph metrics on the vertices and \(\ell^1\) on the labels. For the quotient we require a fixed Lipschitz bound and
\[
             B(\pi(a),r)\subseteq\pi B_A(a,Cr)
                   \quad (a\in A,\ r\in\mathbb N).
\]
The conclusion below uses no weights, stationarity, or positivity.

**Theorem NC.** Fix \(T\ge1\). There is a uniform bound on the radii \(R\) of balls \(B_A(o,R)\) such that every \(a\) in that ball lies in a connected component of diameter at least \(R\) of the induced graph on \(\pi^{-1}B(\pi(a),T)\). The bound depends only on \(T,d,Y\) and the map constants. Equivalently, no pointed limit can have unbounded components through every state at a single fixed label radius. Replacing ordinary connectedness by connectivity at any fixed jump scale, or permitting a bounded distance to the long component, gives the same exclusion.

This covers in particular \(Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3}\) for \(d\ge3\). In that case the ambient Hirsch length equals \(d\). For other nonabelian types of degree \(d+1\) it can be smaller. One can also use graphs admitting a regular map into such \(Y\) by composition.

For the torus application use a state for each Fourier coefficient occurring in an evaluation row. At high time rank there are uniformly few such coefficients at each site. An adjacent label can be lifted within a bounded distance, as explained in [NI](nil_incidence.md). Any model on this nilpotent geometry must avoid both the type of large region in NC and the bounded-component obstruction of [RL](regular_lifts.md). These restrictions are complementary but by themselves need not cover arbitrarily irregular intermediate cases.

## 2. The limiting space

Suppose there are such balls of radii \(R_i\to\infty\). Recenter maps at their roots by translations of the two target groups. For a vertex \(a\) let \(1\le r\le R_i/2\), with \(a\in B_A(o,R_i/2)\). There are at least \(c_T r^d\) labels separated by more than \(2T\) in the label ball of radius \(r/(3C)\) about \(\pi(a)\), adjusting \(c_T\) at small scales. Lift them to points within \(r/3\) of \(a\). From each lift there is a path inside its bounded label patch reaching distance \(\lfloor r/3\rfloor\) from that lift, since its component has diameter at least \(R_i\). These paths give disjoint sets of at least \(c r\) vertices inside \(B_A(a,r)\), by their disjoint label patches. The upper bound follows from regularity of \(f\). Consequently
\[
                   c r^{d+1}\le |B_A(a,r)|\le C' r^{d+1}.       \tag{NC1}
\]

Use scales \(s_i\to\infty\) with \(s_i/R_i\to0\). The rescaled graphs have a pointed limit \(Z\) after taking a subsequence. It is proper, geodesic and Ahlfors \(Q\)-regular. For clarity, on bounded balls in the scaled metrics, separated sets at spacing \(\eta>0\) have size \(O_\eta(1)\) by disjoint balls of radius \(\eta/3\) and (NC1). Taking nested maximal finite nets on increasing balls at decreasing spacings, retaining all older vertices, and passing diagonally in the distance matrices gives the limit by completion. Finite refinements can always include retained vertices by using the same spacing or a smaller one. Approximate midpoints give geodesics. The scaled counting measures \(s_i^{-Q}\) have a subsequential limit on these balls, for instance by transporting to a sequence of successively finer nets in the completion and extracting on compact sets. The inequalities on slightly smaller and larger balls give \(c r^Q\le\mu B(z,r)\le C' r^Q\). A direct covering proof also works. The least cardinality of an \(\eta\)-net in a radius-\(r\) ball is comparable to \((r/\eta)^Q\), and for arbitrary finite covers by small balls the sum of their radii to power \(Q\) is at least \(c r^Q\) by lifting the cover with slightly enlarged radii. In particular \(\mathcal H^Q\) itself gives these ball bounds.

The label spaces limit to \(\mathbb R^d\). The group limits to the stratified nilpotent Lie group \(G\) with its sub-Finsler distance, of homogeneous dimension \(Q\), by [Pansu's asymptotic cone theorem as stated by Breuillard and Le Donne, Theorem 2.2](https://arxiv.org/pdf/1204.1613#page=5). Its first stratum has dimension \(h<Q\) since \(Y\) is nonabelian and torsion-free. The projection \(p:G\to\mathbb R^h\) onto that stratum is a Lipschitz group homomorphism. The only path property needed below is that any Lipschitz path with constant \(p\)-projection is constant. Indeed the horizontal distance controls every coordinate of weight \(j\) of a group difference by \(C\,{\rm dist}^j\), by homogeneity. If all the coordinates through weight \(j-1\) are constant along the path, the degree-\(j\) component of any group difference is the ordinary difference in weight \(j\), by the triangular group law. This coordinate is then \(j\)-Hölder and constant for \(j\ge2\). Induction proves the property.



Pass jointly to maps \(F:Z\to G\) and \(P:Z\to\mathbb R^d\) on the nested nets. Both are Lipschitz. The label lifting bound passes to all points and scales by taking approximate lifts and subsequences inside bounded balls. There is an integer \(M\) such that
\[
 \#\{z_j: F(z_j)\in B_G(y,r),\ d_Z(z_j,z_k)>r\ (j\ne k)\}\le M
                                      \quad(y\in G,\ r>0).        \tag{NC2}
\]
For a finite test list lift the points to the sequence, and use the disjoint graph balls of radii \(s_i r/3\) around them. By (NC1) these contain at least \(c (s_i r)^Q\) vertices each. All their images lie in one group ball of radius \(C'' s_i r\) about the first listed image, with bounded point multiplicity. This gives (NC2). In particular point fibers have cardinality at most \(M\) and this conclusion, with a fixed enlarged \(M\) if needed, persists under all rescalings and pointed limits. In such a limit translate the base image to the identity in \(G\), then use the group dilations to scale distances.

Finally the fiber of \(P\) through each \(z\) contains a compact connected set through \(z\) of diameter at least one in \(\overline B_Z(z,1)\). Take in the graph the initial part of a path of its confined component until it first reaches distance \(\lfloor s_i\rfloor\) from a vertex approximating \(z\). It has a convergent subsequence as a compact set, by extracting on the finite nets. Its limiting labels are constant and the vanishing step sizes force connectedness. This also explains why the theorem is unchanged for any fixed jump scale or bounded access distance, with changed label and ball constants in (NC1).

## 3. Some horizontal coordinate supplies a missing dimension

In a compact ball \(K=\overline B_Z(o,L)\) with \(L>2\), the sets \(K\cap P^{-1}(u)\) have finite \(\mathcal H^1\) for Lebesgue almost every \(u\). To see this cover \(K\) by \(O_L(\eta^{-Q})\) balls of radius \(\eta\). For a given label use only balls whose center labels are within \({\rm Lip}(P)\eta\) of it. The integral of the resulting upper bound on one-dimensional Hausdorff contents at scale \(2\eta\) is \(O_L(\eta^{-Q}\eta^d\eta)=O_L(1)\). Fatou's lemma applied along any sequence decreasing to zero proves the assertion.

For \(u\) in a sufficiently small label ball about \(P(o)\), lift \(u\) inside \(B_Z(o,1)\). For almost every such \(u\) there is a nondegenerate finite-length continuum in \(K\cap P^{-1}(u)\). On this continuum \(F\) cannot be constant by (NC2). A finite-length continuum has a Lipschitz surjective parametrization by a compact interval, by [Alberti and Ottolini, Theorem 4.4](https://arxiv.org/pdf/1705.09941#page=16). The preceding horizontal path property shows that some coordinate \(g_j=(pF)_j\) is nonconstant on the parametrization.

For integer \(l\ge1\) let \(E_{j,l}\subseteq K\) consist of all \(z\) such that for all \(|t|\le 1/l\) there is \(z'\) satisfying
\[
    P(z')=P(z),\quad g_j(z')=g_j(z)+t,\qquad d_Z(z',z)\le l|t|.
                                                               \tag{NC3}
\]
These are compact sets by properness. On the parametrization above, \(g_j\) is Lipschitz and nonconstant, so the parameter set of nonzero derivatives has positive measure. Its image by that scalar function has positive Lebesgue measure. One way to verify this last fact is to decompose the parameter set into countably many subsets where the derivative is bounded away from zero and every nearby secant to each point, on a common radius, has absolute slope bounded below by half that bound. On sufficiently short pieces the scalar function is bi-Lipschitz. At every interior point with nonzero derivative continuity and the two one-sided difference estimates give (NC3) for some \(l\).

Thus for almost every \(u\) in the label ball, the union of the finitely or countably many sets \(\{g_j(z):z\in E_{j,l},\,P(z)=u\}\) has positive length. Fubini on the compact images \((P,g_j)(E_{j,l})\) implies that at least one of those images has positive \((d+1)\)-dimensional volume. Fix that \(j,l\), put \(E=E_{j,l}\), \(g=g_j\). Since \((P,g)\) is Lipschitz, \(E\) has positive \(\mathcal H^Q\) measure.

At a density point of \(E\), take another pointed limit, now at scales tending to zero. Density points for the Ahlfors regular measure can also be obtained directly. For any \(\varepsilon>0\) and open \(U\supset E\), centers in \(E\) with arbitrarily small balls in \(U\) having complementary proportion at least \(\varepsilon\) are covered by fivefold enlargements of disjoint such balls, by the usual disjoint-ball selection. Their measure is at most \(C\mathcal H^Q(U\setminus E)/\varepsilon\), which tends to zero by outer regularity. This excludes nondensity on taking a countable sequence of \(\varepsilon\)'s.

The new space \(Z'\) remains Ahlfors \(Q\)-regular, the maps \(F',P'\) retain (NC2) and the quotient property respectively, and \(g'=(pF')_j\) is the limit of the rescaled centered \(g\). Every point of \(Z'\) is approximated by points of \(E\), because a missing ball of positive rescaled radius would violate density by the lower volume bound. Thus (NC3) passes to every point for every real \(t\) in the limit, with the same constant \(l\). It follows that
\[
                     H=(P',g'): Z'\longrightarrow\mathbb R^Q
\]
is a Lipschitz quotient. First lift the desired label change under \(P'\). Correct the last coordinate by (NC3) in that new fiber. Lipschitz continuity of \(g'\) and the two lifting estimates bound the total distance by a constant times the target displacement.

## 4. A contradiction using only Euclidean differentiation

On any compact ball in \(Z'\), almost every fiber of \(H\) is finite. The ball cover argument of Section 3 now uses the count of covering balls, without the factor \(\eta\), since the image dimension is \(Q\). The liminf gives an upper bound on the number of distinct points of each fiber. Apply this to two concentric closed balls \(K_0\subset K_1\) of radii \(1,2\). The set \(H(K_0)\) contains a Euclidean ball. For some \(\varepsilon>0\), a positive-measure subset of it has fibers in \(K_1\) that are \(\varepsilon\)-separated. The exceptional label sets are measurable since forbidden pair distances in \((0,\varepsilon)\) are a countable union of compact distance intervals, whose incidences project to compact sets.

Cover \(K_0\) by finitely many compact pieces of diameter at most \(\varepsilon/4\). On a positive-measure subset \(U\) of a sufficiently small label ball we may use one such piece to select the unique corresponding preimage \(s(u)\) in that piece. Then \(s\) is bi-Lipschitz. Indeed a lift of a small change \(u\to v\) starting at \(s(u)\) travels less than \(\min(1,\varepsilon/2)\), hence stays inside \(K_1\) and must coincide with \(s(v)\) by separation. The lower estimate follows from Lipschitz continuity of \(H\).

Extend \(pF's\) coordinatewise to a Euclidean Lipschitz map on \(\mathbb R^Q\), for instance by infima of Lipschitz cones. Take a density point \(u\) of \(U\) at which this extension is differentiable, by [Rademacher's theorem](https://abel.math.harvard.edu/archive/212b_spring_05/handouts/Rademacher.pdf). Its derivative \(D\) has a nontrivial kernel since \(h<Q\). Blow up \(F's\) at \(u\), after translating its image to the identity, along a subsequence of scales tending to zero. The domains become dense in each fixed Euclidean ball. Extraction on nets gives a Lipschitz map \(\Phi:\mathbb R^Q\to G\) with
\[
                           p\Phi(x)=Dx .
\]
Inequality (NC2) and the lower Lipschitz bound on \(s\) imply uniformly finite point fibers of \(\Phi\). Indeed for any finite list of distinct preimages of a point, the approximating \(s\)-images, in rescaled distances, remain separated by a common positive radius while their \(F'\)-images lie in a single ball of smaller radius. This contradicts the constant horizontal projection property on every line parallel to the nonzero kernel of \(D\). This proves NC. \(\square\)

The use of \(H\) is important. Regularity of \(F\) without the auxiliary label quotient would not justify assuming that \(F\) has a bi-Lipschitz piece. Only the equal-dimensional **quotient** \(H\) was used to extract a section. All metric limits in this proof test consequences of a single fixed-spacing realization. They do not supply the realization by approximation.
