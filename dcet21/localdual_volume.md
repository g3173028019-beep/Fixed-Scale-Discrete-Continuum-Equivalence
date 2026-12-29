# The root word volume of angular systems with finitely supported multipliers

## 1. An exact leading coefficient

Use [LE](localdual_extreme.md) with Laurent-independent eigenphases \(U_j=e^{i\theta_j}\), \(1\le j\le s\). Assume that every specified embedding observable and every pairing \(A_{ij}\) of the angular differential forms is a Laurent polynomial in the phases. The \(U_j\) need not initially give global angular coordinates. Let \(P\subset\mathbb Z^s\) be the union of the Fourier supports of the real embedding observables, all the entries of \(A\), zero and the signed coordinate vectors. The Laurent expansions are unique by independence. For \(\varepsilon\in\{\pm1\}^s\), put
\[
                  M_\varepsilon=\max_{a\in P}\varepsilon\cdot a
                      \ \ge1,\qquad
                  \mathcal M=2^{-s}\sum_\varepsilon M_\varepsilon.
\]
Let \(W_R\) be the complex span of words through length \(R\) applied to \(1\), in the embedding multiplications and \(L\), including the empty word. In this section costs count letters, so multiplication by either signed phase costs one.

**Theorem LV.** The dimension satisfies
\[
                    \dim W_R\ge \mathcal M h_s(R)-O(R^{s-1}).
                                                                    \tag{LV1}
\]
For a single monomial direction \(a\) added to the axial moves together with its inverse, meaning \(P\subset \{0,\pm e_i,\pm a\}\), a stronger formula holds:
\[
              \dim W_R=\operatorname{vol}(\operatorname{conv}P)
                                  R^s+O(R^{s-1})
                        =\mathcal M h_s(R)+O(R^{s-1}) .           \tag{LV2}
\]
Here volume is in the given exponent coordinates. For arbitrary finite \(P\), we use the first expression in (LV2) only as an upper bound.

Consequently if \(X\) is the joint support of any fully local scalar dual and
\[
                    \liminf_R |B_X(o,R)|/h_s(R)<3/2,
\]
then \(P\) is axial and all the smooth conclusions of LE5 and LE8 hold. Indeed the orbit fits in the root ball. If any \(a\) has \(|a|_1\ge2\), symmetry of \(P\) gives \(M_\varepsilon\ge\max(1,|\varepsilon\cdot a|)\). The Rademacher estimate in [AE4–5](audit_extreme.md) gives \(\mathcal M\ge3/2\). A weaker assumption on the multipliers suffices. Under this strict ball bound and the global Laurent assumption on the angular pairings, each embedding observable is already axial by [AE4](audit_extreme.md) and the extension argument in LE4. Therefore only the Laurent assumption on the gradient entries is needed.

## 2. Overshooting a facet by Laplace powers

Write \(A(\theta)=\sum_{a\in P}A_a U^a\), with the analogous notation for prescribed observables. The eigenphase equations give local harmonic lifts of the angles and constant diagonal entries of \(A\). Hence
\[
                     L U^p=\sum_{a\in P} (p^\top A_a p)\,U^{p+a}.
                                                                    \tag{LV3}
\]
For each \(a\in P\) there is an operator \(T\) of cost one, either a coordinate multiplier, an angular multiplier, the identity or \(L\), with coefficient \(q_a(p)\) at that offset a nonzero polynomial of degree at most two. In particular this is true for every exposed vertex of the convex hull. The fact that a particular coefficient might vanish at some lattice points has to be respected.

Here is a direct proof of (LV1). Fix \(\varepsilon\) with \(M=M_\varepsilon>1\), and choose a lexicographically maximal \(a\) among the maximizers of \(\varepsilon\cdot a\). For \(1\le l\le R\) and \(0\le j\le M-2\), take \(p\) in this orthant with
\[
             |p|_1=R-l-j,\qquad |p_i|\ge M_{\max}:=\max_\eta M_\eta
                                         \quad(1\le i\le s).
\]
Discard \(p\) with \(q_a(p)=0\). The polynomial \(t\mapsto q_a(p+ta)\) is not identically zero and vanishes at at most two integers. Start at \(U^p\), apply the chosen operator \(l\) times, except that whenever this coefficient would vanish at the \(t\)-th move on the leading path, replace the corresponding factor by the exact shift \(U^a\) at cost \(|a|_1\). The total length is at most \(R+2M_{\max}\). The leading exponent for the order first comparing \(\varepsilon\cdot p'\), then lexicographic, is \(p+la\) with nonzero coefficient. Only the choices of the same extreme offset at each step can reach it.

Call this vector a contribution of height \(l\). Its leading exponent satisfies
\[
       \varepsilon\cdot(p+la)=R+l(M-1)-j
                                >R+(l-1)(M-1).
\]
All exponents \(p'\) of every vector at heights \(\le l-1\), including the starting axial ball, satisfy
\[
                  \eta\cdot p'\le R+(l-1)(M_\eta-1)
                     \quad\text{for every }\eta .
\]
At height \(l\), vectors constructed in any other orthant still satisfy this last inequality for \(\eta=\varepsilon\), because the starting \(p\) then loses at least \(2M_{\max}\) in the \(\varepsilon\) direction. Thus at the greatest height in any linear relation we can separate the orthants, and within one orthant select the greatest leading exponent. The leading exponents are distinct at that height in that orthant, since \(p\) is distinct. This proves joint independence.

The number of starting pairs \((l,p)\) at fixed \(j,\varepsilon\) is \(R^s/s!+O(R^{s-1})\) by the simplex count. The discarded polynomial zero set on this box has \(O(R^{s-1})\) points. This follows by induction on the number of variables, separating the fibers on which the polynomial vanishes identically using one nonzero coefficient, and bounding the number of roots on the other fibers by the degree. A given \(p\) for fixed \(j,\varepsilon\) determines \(l\), so the discard estimate also bounds the lost pairs. Together with the axial ball and a fixed shift of \(R\), this proves (LV1).

## 3. When the convex hull bound is exact


By (LV3) every word vector of length at most \(R\) has frequency support in \(R\operatorname{conv}P\). The number of lattice points therein is \(\operatorname{vol}(\operatorname{conv}P)R^s+O(R^{s-1})\), by using unit cubes at the lattice points. Cubes meeting a boundary face number \(O(R^{s-1})\), by projecting away a coordinate in which the normal is nonzero.

For \(P\) with just one opposite pair added to the standard cross-polytope \(K\), the enlarged volume is the sum of the old volume and the volumes of the pyramids from those two points to the visible facets of \(K\). Indeed the segment joining the two passes through zero. Any convex combination involving both can be rewritten using only one of them and the central body. The two added regions are disjoint outside \(K\): if a point outside \(K\) violates \(\varepsilon\cdot x\le1\), the corresponding apex must also violate it, so one cannot use opposite apices. Each axial facet has area \(\sqrt s/(s-1)!\), and the altitude added at that facet is \((M_\varepsilon-1)/\sqrt s\). This proves (LV2) by (LV1).

Multiple new antipodal pairs need not give the sum of just these additions. For example one can take two phases on a flat two-torus, all four axial multipliers, and the single extra real function
\[
                        f(\theta)=\cos(2\theta_1)+\cos(2\theta_2).
\]
Here the support polytope is \(2K\), with volume ratio four, and the elementary bound (LV1) only gives two. It would be erroneous to identify the geometric volume of the polytope with that lower estimate for all supports.

## 4. Sharpness in smooth dimension four

Put \(a=(0,0,1,1)\), \(t=\theta_3+\theta_4\) and
\[
       v(t)=e_2\cos t+(e_3-e_4)\sin t/\sqrt2,\qquad
       A=I+\rho(e_1v^\top+ve_1^\top),\qquad 0<\rho<1/2 .
\]
The eigenvalues are \(1\pm\rho,1,1\), the determinant is constant and the columns are divergence free since \(a\perp v,v',e_1\). Thus the angular phases are eigenfunctions of eigenvalue one. The other flat modes have energy at least two, so the Rayleigh bound \(2(1-\rho)>1\) ensures the complete cutoff consists of exactly the nine angular functions including the unit. Haar volume is automatic.

The cometric fails the axial condition since the added harmonics have \(\ell^1\)-size two. For its scalar Fourier dual the joint graph consists of axial edges together with some jumps of the single opposite pair \(\pm a\), by (LV3). Its root-ball lower volume is (LV2), while from any center the offsets after \(R\) steps lie inside the same dilated polytope. Exactly half of the sign choices give \(|\varepsilon\cdot a|=2\) and the others give zero. Therefore
\[
           \lim_{R\to\infty}\frac{V_X(R)}{h_4(R)}
            =\lim_{R\to\infty}\frac{|B_X(o,R)|}{h_4(R)}
            =\frac32 .
\]
This proves sharpness of the strict threshold within eigenphase systems with Laurent angular pairings, even with a complete cutoff. It also proves sharpness of the diagonal-jump obstruction (LE2) within that same class, with an actual common jump bound \(\sqrt2\,a_{\rm site}\) in the Fourier model. Here \(a_{\rm site}\) denotes the prescribed lattice spacing, to distinguish it from the integer frequency vector \(a\) above.

## 5. The reduced-denominator case

If the \(A_{ij}\) are only smooth to start, the bound strictly below \(3/2\) still forces the specified embedding coordinates to be axial on a common nonempty open set and every \(A_{ij}\) to be rational in the phases on a nonempty open set. Indeed [AE4](audit_extreme.md) applied with \(c=1\) excludes denominators and nonaxial support for the embedding coordinates after clearing possible annihilators. The ideal argument of LE3 with the propagation-three bounds for the gradient products excludes a trivial ideal at any such multiplier, giving the rational assertion locally. Applying it first to all gradient products and then forming the angular combinations gives the claim on a common nonempty open set. The [pole argument LP4](localdual_poles.md) supplies the missing order control on repeated Laplace applications and proves the same \(3/2\) threshold without any Laurent assumption on the cometric.
