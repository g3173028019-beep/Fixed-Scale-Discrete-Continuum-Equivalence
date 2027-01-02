# Polynomial spectral multipliers and the four-dimensional placement theorem

Use the full-phase analytic setting of [angle §§1–5](angle.md), including the common torus, (LC4), and the bounded square-root frequency propagation of [LC–LF](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-label.md). Denote the continuum dimension by \(d=s\). The kinetic polynomial in integral label coordinates is \(Q(x)=x^t S x-\tfrac12 h_{\rm det}^t S x\), with \(\ker S\cap\mathbb Q^d=0\). The quotient is the recovered finite isometry quotient, with the full invariant reached eigenspaces. All grids below refer to **orthonormal eigenvectors**.

**Theorem R4.** Under these hypotheses in dimension four there is a real orthonormal eigenbasis admitting a bounded-occupancy four-coordinate grid with bounded displacement for every original measured multiplier. No arithmetic, multiplicity, Einstein, or extra quantum commutator hypothesis is necessary. In the full-rank complete-band experiment with the stated implementation hypotheses the sharp directed minimum under concentration is four and the sharp reversible minimum is five. The one-clock lower bounds use [TO](angle.md). The upper construction gives a common realization in the time range of the grid implementation results cited there.

We give a direct argument for all twists, in particular the rational indefinite case remaining after [AT14](review-angle.md). The singular case also has the independent proof [AFS](review-angle.md). The first result, in arbitrary dimension, constructs many commuting differential operators of possibly high order. A single positive definite commuting quadratic need not be available in this construction.

Sections R1–R6 give the four-dimensional proof. The independent continuation in R7–R9 shows that already the differential word algebra contains \(d\) commuting real symmetric operators with generically independent principal symbols, even for a singular twist. It also identifies the fraction field of their formal multipliers and sharpens the pole conclusion of TJ. The four-dimensional theorem does not require these later results.

Write \(c=h_{\rm det}/4\in\mathbb Q^d\), \(q(y)=y^t S y\), so \(Q(x)=q(x-c)-q(c)\). Let \(E_*=\mathbb R^d/\ker S\) with its induced nondegenerate form \(q_*\), and write \([y]\) for the image of a vector. This projection is injective on rational vectors by (TS1), even if its image of a lattice is not discrete. We use the quotient only in the polynomial construction. All lattice and packing arguments remain in \(\mathbb R^d\). When \(S\) is nonsingular, \(E_*=\mathbb R^d\) and \(c=0\) by LC.

## R1. Path polynomials realize a quotient of differential operators

Use the real Laurent alphabet of [TS](angle.md), enlarged to include the fixed independent leading gradient shifts. Write \(D\) for its finitely generated semigroup of drops at a rationally independent direction \(\xi=S v\). Write \(\Omega_f\) for the finite scattering shifts of each multiplier, so over \(\mathbb C(x)\)
\[
       L F_x=Q(x)F_x,\qquad
       M_f F_x=\sum_{w\in\Omega_f} A_{f,w}(x)F_{x+w}.
\]
Here \(F_x\) is the formal triangular eigenseries of (TS2) with leading coefficient one. Let \(G\) be the finite group of rational \(S\)-isometries permuting each \(\Omega_f\), and \(G^\pm=\langle G,-I\rangle\). The group is finite since the shifts span. For a polynomial \(p\) let \(R_p\) be the formal triangular operator diagonal in this basis with multiplier \(p(x)\). This definition is by the finite triangular changes of basis through each bounded loss, with no convergence assumption.

**Lemma R1.** There is one nonzero real analytic differential operator \(D_*\) on the compact analytic cover, built as a real finite sum of words in \(L\) and the chosen multipliers, such that for every real polynomial \(p(x)=p_*([x-c])\) with \(p_*\) invariant under the induced action of \(G\) on \(E_*\), there is another such operator \(D_p\) satisfying
\[
                          D_*R_p=D_p                             \tag{R1}
\]
as a formal identity on the projected angular chart. The same left factor works for every \(p\).

**Proof.** Choose one word \(f_1,\ldots,f_N\) and a preferred pattern of shifts \(w_i\in\Omega_{f_i}\) using every letter-shift pair. Its cumulative displacements \(u_i\), including \(u_0=0\), span the label space. Each competing pattern has cumulative displacements \(v_i\) with \(v_0=0\). Write
\[
        E_v(x)=\big(Q(x+v_i)\big)_{0\le i\le N}.
\]
The differences from the first coordinate are \(2v_i^t S(x-c)+q(v_i)\). Since the preferred shifts span and \(q_*\) is nondegenerate, the preferred pattern has an affine-linear recovery \(X_u(E_u(x))=[x-c]\). Write \(E_v(x)=\mathcal E_v([x-c])\).

There is a real polynomial \(P\) on the \(N+1\) energies which is not identically zero on \(E_u\), and which kills every competing pattern except those with \(v_i=A u_i\) for one \(A\in G\). Indeed if the classes \([v_i]\) do not span \(E_*\), their energy differences lie in a proper affine space of dimension less than \(\dim E_*\), missing generic preferred differences. Use one of the defining linear equations not holding identically for the preferred pattern. For a spanning \(v\), its image is the algebraic set given by
\[
                          E=\mathcal E_v(X_v(E))
\]
using its own affine recovery. Unless every equation holds identically on \(E_u\), use one which does not. In the exceptional case \(\mathcal E_v(B y+b)=\mathcal E_u(y)\) identically on \(E_*\) for a real matrix \(B\) and vector \(b\). Comparing the first coordinates gives preservation of \(q_*\) by \(B\), then \(b=0\) by nondegeneracy. The differences give \([v_i]=B [u_i]\). Consequently every rational relation among the \(u_i\) holds among the \(v_i\), and conversely, by injectivity of the projection on rational vectors. There is a unique invertible rational \(A\) with \(v_i=A u_i\). It induces \(B\) since the \(u_i\) span, so preserves \(S\). It permutes every alphabet by exhaustiveness and injectivity. Hence \(A\in G\). Multiplying the selected equations proves the assertion about \(P\). For every surviving pattern we therefore have
\[
                      p_*(X_u(E_v(x)))=p(x) .                   \tag{R2}
\]

Given any real polynomial weight \(H(E)\), realize a differential operator \(D[H]\) by replacing \(E_0^{j_0}\cdots E_N^{j_N}\) linearly by
\[
       L^{j_N} M_{f_N} L^{j_{N-1}}\cdots M_{f_1} L^{j_0}.
\]
Its formal action on \(F_x\) is the sum over patterns of \(F_{x+v_N}\) times
\[
                H(E_v(x))\prod_i A_{f_i,v_i-v_{i-1}}(x+v_{i-1}).
\]
Choose a generic real \(x_0\) where all these rational coefficients are regular, the preferred product and \(P(E_u(x_0))\) are nonzero, and all different patterns have distinct energy lists. This is possible since distinct patterns differ at some index and (TS1) holds. Pick one further real polynomial weight \(P_0\) equal to one on the preferred energy list there and zero on all the others there. With
\[
                  D_*=D[P_0P],\qquad
                  D_p=D[P_0P\,p_*(X_u(E))]
\]
we obtain (R1) by (R2). The coefficient of \(F_{x+u_N}\) in the first operator's expansion is a rational function nonzero at \(x_0\), even if other patterns have the same final displacement, so \(D_*\) is nonzero. This check evaluates only finitely many rational scattering coefficients. It requires no regularity of the eigenseries themselves at the test point. Equality on the formal \(F_x\) gives equality in monomial coordinates by triangular inversion at every finite loss. \(\square\)

## R2. Polynomial multipliers across the formal poles

Let \(\mathcal B\) consist of the positive losses \(b\) for which the generic hyperplane
\[
                H_b=\{x:Q(x)=Q(x-b)\}
\]
is a pole of some coefficient of \(F_x\). Here positive means \(\xi\cdot b>0\). By [TJ](angle.md) every such \(b\) is non-null, each pole is simple, and its residue in the formal eigenseries is \(c_b(x) F_{x-b}\) along that hyperplane. These are generic divisorial statements. At all but finitely many poles an element of \(G\) induces the reflection in the orthogonal hyperplane of \([b]\) for \(q_*\), by (TJ1). On \(H_b\) this sends \([x-c]\) to \([x-b-c]\). There is no assertion about the dimension of its minus eigenspace upstairs.

**Lemma R2.** Suppose \(p\) is polynomial of degree \(m\) and satisfies
\[
                 p(x)=p(x-b)\quad\text{on }H_b
                                    \qquad(b\in\mathcal B).       \tag{R3}
\]
Then \(R_p\) is a differential operator of order at most \(m\) with formal Laurent coefficients.

**Proof.** Write \(R_p z^x=\sum_{u\in D} R_u(x) z^{x-u}\) with \(R_0=p\). To compute \(R_u(x)\) use \(R_pF_x=p(x)F_x\), subtracting terms from smaller operator losses. If these earlier coefficients are polynomial, the only possible poles of \(R_u(x)\) come from the eigenseries. At \(H_b\) the residue calculation gives zero unless \(u-b\in D\). Otherwise the earlier coefficients, applied to the residue \(c_b F_{x-b}\) through loss \(u-b\), evaluate to \(c_b p(x-b) F_{x-b}\) there. They involve only operator losses strictly earlier than \(u\). The lower eigenseries itself is regular along \(H_b\) at its generic point, as in TJ. Thus the uncanceled residue contains the factor \(p(x)-p(x-b)\), which vanishes by (R3). All possible divisorial poles being simple, their absence proves polynomiality by unique factorization, including at intersections.

The formal commutator with \(L\) vanishes by diagonalization. In its coefficient at loss \(u\ne0\) the current polynomial is multiplied by \(Q(x-u)-Q(x)\), a nonzero affine linear polynomial of degree one. All other terms have degree at most \(m+1\) by induction. Indeed the terms of degree \(m+2\) cancel pairwise since integer shifts do not change the homogeneous top coefficients. Therefore \(\deg R_u\le m\). Expanding these polynomials in the commuting logarithmic derivatives gives the asserted finite differential order. \(\square\)

The degree estimate is the arbitrary-degree version of the recursion in TK. By itself it would not imply convergence or geometric descent of the operator. This is where (R1) enters.

## R3. Descent and analyticity from one differential quotient

**Theorem RQ.** For every real polynomial \(p(x)=p_*([x-c])\) invariant under \(G^\pm\) in these centered quotient coordinates and satisfying (R3), \(R_p\) is the expansion of a real analytic differential operator on the compact cover, invariant under the reached isometry group. It is formally self-adjoint and commutes with the Laplacian. On the common projected torus its coefficients are rational, with the indicated triangular action and leading multiplier \(p\).

**Rationality.** First work on the regular projected angular chart. The coefficients of \(D_*,D_p\) are rational in the torus variables by LC and their word formulas. Let \(r\) be the order of \(D_*\), whose principal symbol is not identically zero on the chart by analyticity. Read (R1) at differential order \(r+m\). Multiplication of a homogeneous degree-\(m\) symbol by the degree-\(r\) symbol of \(D_*\) is an injective linear map over the rational coefficient field, because the polynomial ring of symbols is a domain. A full-column minor solves uniquely for the homogeneous degree-\(m\) symbol of \(R_p\), whose formal values therefore come from rational functions. Formal Laurent expansion at the chosen order is injective on the rational field. One may do the calculation in the fraction field of the ring of series with supports in finitely many translates of \(-D\), or clear the nonzero minor. The latter ring is a domain by its unique top terms and admits differentiation in the logarithmic coordinates. If needed add the finitely many drops of fixed rational coefficients to the semigroup. Subtract the resulting order-\(m\) part and descend through the orders. All coefficients of \(R_p\) are rational. The formal identities (R1) and \([L,R_p]=0\) thus hold as rational differential identities on the chart.

**Global meromorphic operator.** On the cover, \(D_*\) and \(D_p\) are global real analytic differential operators invariant under the quotient group. The preceding left division has a coordinate-free meromorphic version. Use symmetrized covariant derivatives for the original analytic metric and successively solve for the symmetric coefficient tensors of a right factor, highest order first. At each order the linear system has the same principal-symbol multiplication as above, with the appropriate tensor degree. Its coefficients and right side are real meromorphic, analytic at the first step.

Use the tensor inner products of the Riemannian metric and the left inverse \((M^*M)^{-1}M^*\) for this symbol map \(M\) wherever the top symbol of \(D_*\) is nonzero. This is a real analytic construction with meromorphic extension by the adjugate formula. On a nonempty open part of the angular chart it recovers the rational answer uniquely, hence all the equations, including the lower-order compatibility equations, hold globally as meromorphic identities by connectedness. Orders above \(r+m\) in \(D_p\) vanish globally by the same argument. The recovered operator is real and invariant by construction. The commutator identity extends meromorphically too.

**Removal at real points.** We spell this out because division on the chart alone would not give a globally defined quantum observable. Let \(P\) be the already recovered analytic higher-order part of the operator, initially zero, and suppose the remaining meromorphic part has order at most \(j\). Denote its principal symbol of degree \(j\) by \(K_j(x,\eta)\), with \(\eta\) now an ordinary cotangent variable. The order-\((j+1)\) equation in
\[
                 [L,R_p-P]=-[L,P]
\]
is a transport equation \(X_H K_j=F_j\), with \(F_j\) analytic and polynomial in \(\eta\) since \(P\) is analytic. This follows from the principal-symbol commutator formula with the constant nonzero factor from the kinetic symbol absorbed into \(F_j\). If \(j=0\) it is the same degree-one transport equation for a scalar. For the first degree this is the Killing equation. At higher steps one uses the inhomogeneous equation.

Choose a dense open base set where \(K_j\) is analytic. For any missing real position choose a covector whose time-one geodesic ends over that set, using geodesic connectivity and arbitrary speeds. On a product neighborhood of this state the function
\[
                   K_j(G^1 w)-\int_0^1 F_j(G^t w)\,dt
\]
is analytic. It equals \(K_j(w)\) meromorphically, since the transport identity holds first for small times at ordinary starting positions, then as a meromorphic identity in state and time by analytic continuation on the connected cotangent bundle times \(\mathbb R\). The integral is analytic for each finite interval by analytic dependence of the real flow.

Interpolate this analytic function at finitely many covectors of the product box determining a homogeneous polynomial of degree \(j\). Its analytic coefficients agree on a dense open set with those of \(K_j\) and thus represent it throughout the box. This removes the singularity at the chosen base position. After subtracting the resulting global covariant term, repeat in the next degree. This proves global real analyticity.

**Symmetry.** On the angular projection patch the local volume density is, up to a constant sign of branch, \((\det a)^{-1/2}\) for the angular cometric \(a\) of LC. The leading exponent of this density is \(-h_{\rm det}/2=-2c\). Thus in the bilinear transpose the logarithmic derivatives acting with eigenvalues \(x_i\) give leading values \(2c_i-x_i\), with only strictly lowering corrections. Differentiating any coefficient of the operator preserves its lower order, and its constant term differentiates to zero. The transpose is therefore triangular with leading multiplier \(p(2c-x)=p(x)\). It commutes with \(L\) by transposition. The difference from \(R_p\) is a strictly lowering commuting differential operator with rational chart coefficients. If it had a first nonzero loss \(u\), its commutator there would be that coefficient on a monomial multiplied by \(Q(x-u)-Q(x)\), impossible. The loss order is discrete below every fixed cutoff by the finite generator construction. Hence the transpose coincides with \(R_p\) by rational expansion and analyticity. Reality yields the ordinary formal adjoint identity, proving RQ. \(\square\)

The polynomial restrictions to the reached finite sums now preserve each numerical eigenspace by commutation and invariant descent. They are symmetric there. In particular no domain assertion about unbounded self-adjoint realizations is needed. They commute with one another by their formal diagonal action and rational expansion. The entire construction uses real differential words as auxiliary operators on the continuum. It adds no measured letter and requires no diagonalization of singular Laurent series at integer labels.

## R4. Two higher-order operators isolate the exceptional walls

Let \(\mathcal B_0\subset\mathcal B\) be the finite set of exceptions to the reflection conclusion of TJ. It is harmless to include extra non-null poles in this set. Write
\[
           \delta_b(y)=2b^t S y-b^t S b,\qquad
           U(x)=\prod_{b\in\mathcal B_0}\prod_{A\in G^\pm}
                                      \delta_b(A(x-c))^2 .
\]
Empty products equal one. Let \(V(x)\) be a positive definite quadratic form of the centered **quotient** variable invariant under \(G^\pm\), for instance
\[
                     V(x)=\sum_{A\in G^\pm}|S A(x-c)|^2 .
\]
Both \(U\) and \(V\) are polynomials in \([x-c]\), invariant under the induced group. Then \(U\) and \(U V\) satisfy (R3). At a nonexceptional pole this follows from the quotient reflection in R2. At an exceptional pole both polynomial values vanish, since \(x-b\in H_{-b}\) and \(-I\) is included. Thus Theorem RQ furnishes two commuting real symmetric differential operators with those leading polynomial multipliers.

Use joint values
\[
                         \mathcal Q(x)=(Q(x),U(x),U(x)V(x)).      \tag{R4}
\]
At \(U\ne0\) these determine a positive definite quadratic norm on the centered quotient. At \(U=0\) the centered label \(y=x-c\) belongs to the finite union of affine hyperplanes
\[
                 \{y:2b^t Sy=q(b)\},
                                                                  \tag{R5}
\]
with \(b\) ranging over the \(G^\pm\)-translates of \(\mathcal B_0\). All these normals are obtained from non-null rational vectors. No rationality of \(S\) is needed.

**Joint probes.** The joint-projection argument of [angle §6](angle.md) applies to the possibly high order operators in (R4). For precision, each is triangular on the finite rational reached sums with the exact leading coefficient of the indicated polynomial. A common complex orthonormal basis adapted to the order flag inside a numerical energy diagonalizes the operators there, since they are symmetric and preserve every step of the flag. Its leading labels therefore determine the joint eigenspaces. Each integer leading label still occurs just once across the basis by echelon elimination and the numerical value \(Q\).

On finite formal windows the same triangular basis diagonalizes the auxiliary operators with polynomial entries \(\mathcal Q_i(x)\) on the diagonal. In the monomial coordinates each deformed entry is polynomial in the perturbation by R2. Interpolate the projections separately in the three coordinates on the finite lists and multiply. Each mismatching chain has a factor with arbitrarily high vanishing order in at least one coordinate. This gives TL for joint projections, with ordinary preparations expanded into joint ones.

Use the tests of angle §3 with these joint values, also on the bounded preliminary word. Their leading components survive by the flag property. In the finite windows of the preferred pattern, numerical energy separation already singles out the required indices and the extra coordinates have the prescribed values there. Thus detection and the bounded-rank proof apply unchanged. All elements of \(G^\pm\) acting about \(c\) preserve (R4). Pass to real forms of the tests, whose words and numerical and joint projections are real. The real probe spaces \(U_m^{\rm pr}\), indexed by the actual integer leading labels, have uniformly bounded dimension and span their corresponding joint eigenspaces. For any word \(W\) with \(k\) original measured multipliers and intervening joint projections,
\[
       U_n^{\rm pr}\not\perp W U_m^{\rm pr}
        \quad\Longrightarrow\quad
                   \min_{A\in G^\pm}|n-c-A(m-c)|\le C(1+k).    \tag{R6}
\]
Use a group-invariant Euclidean norm here and below. This is the whole-path test of [AT7](review-angle.md). There is no inference from a chain of separate nonzero entries.

## R5. A repeated color gives two independent restrictions

Form graphs separately inside each joint eigenspace using the probe indices, joining pairs of quotient distance at most \(C_1>C\) from (R6). Different components have orthogonal spans. Each path in the graph of distinct orbits lifts successively to centered representatives \(x_i=A_i(m_i-c)\) in one fixed-denominator lattice, with common \(\mathcal Q(x_i+c)\), with steps in a fixed finite set \(\mathcal D\). Simple quotient paths lift to distinct vertices. The rationality of the group gives the common lattice, and Euclidean boundedness then gives the finite step set.

When \(U\ne0\) the lifted path is on a single level of the form \(y\mapsto V(y+c)\). Its real radical is \(\ker S\), so it is positive on every nonzero rational vector by (TS1). The bounded-component proof of TC applies to this form in the original rational lattice. Thus the only possible large components have \(U=0\). Give each of their lifted vertices one color from the finite list of hyperplanes (R5) containing it, with an arbitrary tie choice. We need the following refinement of [AT7](review-angle.md).

**Lemma R5.** For a fixed finite step set and a fixed finite list (R5), there is a constant \(l_*\) such that every simple path of \(l_*\) steps on one \(q\)-level in their union has two positions \(x_i,x_j\) of the same color \(b\), \(i<j\), with
\[
   z=x_j-x_i\ne0,\qquad q(z)=0,\qquad
               z^t Sx_i=0,\qquad b^t S z=0 .                   \tag{R7}
\]
In particular \(z\) belongs to a fixed finite list of nonzero rational vectors for the lattice application.

**Proof.** Induct on the dimension of the span of the steps. Dimension zero permits no simple positive-length path. Let \(l\ge1\) suffice in smaller dimension and restrict to paths of span \(V_*\) of the current dimension. A contiguous length-\(l\) subpath with smaller span gives the claim immediately. Otherwise all such subpaths span \(V_*\). There are finitely many length-\(l\) step patterns. A pattern starting at \(x_i\) determines the functional \(a\mapsto a^t Sx_i\) on \(V_*\), since its cumulative displacements \(a\) span and satisfy \(2a^t Sx_i=-q(a)\).

Take more starting positions than the product of the pattern count and the color count. Two distinct starting positions of the same color have the same functional. Thus \(z=x_j-x_i\) is a nonzero radical vector for the restriction to \(V_*\), so \(q(z)=0\). Equality of energies implies \(z^t Sx_i=0\). Equality of colors gives \(b^t S z=0\). This proves the claim. \(\square\)

Classify a component as small if the graph diameter after identifying equal orbits is below \(2l_*\), increasing \(l_*\) if necessary to include all the bounded components with \(U\ne0\). Small components have uniformly bounded cardinality by the finite step set and finite group. At any vertex of a large component one can start a simple quotient path of length \(l_*\). Thus for every large-component label \(x\) there is a boundedly close point \(x_i\) satisfying (R7) on a hyperplane of color \(b\), allowing a group translate to return to the original representative of \(x\). Include all finite group translates among the lists.

Consequently every centered large-component label lies within a fixed distance of one of the linear spaces
\[
                    E_{b,z}=\ker(b^t S)\cap\ker(z^t S).           \tag{R8}
\]
Indeed \(z^t S x_i=0\) and \(b^t S x_i=q(b)/2\), with finitely many possible right sides. Since \(b\) is non-null and \(z\) is nonzero null, their rows are independent. Indeed \(S z=t S b\) would give \(t=0\) by \(b^t S z=0\), contradicting (TS1). In dimension four these are two-planes. Equation (R7) puts \(z\) in the radical of the restriction of \(S\) to the plane. Thus its quadratic form has rank at most one. This is the step that needs the **same color** on the two positions. Mere proximity to two walls with independent normals would not by itself force rank one.

## R6. The orthogonal grid

Here are the details of the last step, to specify how the two-plane result is used at unbounded multiplicity. On actual labels \(|m|\le C'(1+\sqrt{Q(m)})\) by LC5. Hence planes in (R8) with nonpositive restriction can support only bounded labels in their fixed-width strips. On each remaining plane let \(q(y)=\ell(y)^2\) there. Project a large-component centered label \(m-c\) to its nearby plane at \(y\). The difference between \(Q(m)\) and \(q(y)\) is \(O(1+|m|)\) and the sum of square roots at least a positive multiple of \(|m|\) for large labels. Thus
\[
                          \sqrt{Q(m)}=|\ell(y)|+O(1).
\]
Use the invariant piecewise linear fold \(F=(f,h,a_3,a_4)\) of [AT7–AT8](review-angle.md) for these finitely many planes. It is Lipschitz, invertible linear on each full cone of a finite fan, and on large-component labels satisfies
\[
                   |f(m-c)-\sqrt{Q(m)}|+|a_3(m-c)|+|a_4(m-c)|\le C_2 . \tag{R9}
\]
For the construction prescribe \(f=|\ell|\) on closed positive planar subcones covering the needed directions, with \(a_3=a_4=0\) there. Coercivity permits staying a fixed angular distance from zero directions. Use an invariant pointed fan cut by these subcones, barycentrically subdivided. Values of \(f\) on other rays may be any invariant positive choices. Choose an invariant generic linear-on-cones height \(h\) so the pairs \((f,h)\) on rays of face dimensions one and two in any maximal cone are independent. Those rays always have distinct face dimensions and hence distinct group orbits. Use the face-dimension-three and four rays for the corresponding last two unit coordinates and put zeros there on the other rays. This gives (R9). Each bounded-radius ball in the output has a uniformly bounded number of integer preimages by the finite linear inverse bounds.

Put \(h_0(m)=\lfloor h(m-c)\rfloor\). In a joint space \(H_\alpha\) let \(F_{\alpha,l}\) be the span of the \(W U_m^{\rm pr}\) ending there with \(h_0(m)+K k\le l\), where \(k\) counts the measured multipliers. By (R6) nonzero pairing with \(U_n^{\rm pr}\) requires \(|h_0(n)-h_0(m)|\le A(1+k)\) for some fixed \(A\). The filtration contains every probe there with height at most \(l\) and is orthogonal to every probe at height \(>l+A\) for \(K\ge 2A\). Each mark block and its adjoint raise the filtration by at most \(K\).

Take \(K>2A+B+2\), where \(B\) bounds the height diameter of a small component. Then every small-component span reduces the filtration projections. A generating image with \(k\ge1\) pairing with that component can pair only at heights \(\le l-B\), so the entire component is already included by the zero-length generators. At \(k=0\) use orthogonality of components. Take real orthonormal bases of the successive filtration differences separately on the small components and on the remaining summand. Each difference at height \(l\) in the latter has dimension at most the sum of the probe ranks of the large components at heights in \([l,l+A]\), since those are the only probes with which it can pair. This uses the spanning assertion, without any lower frame bound.

Assign every small component to the fold image of one of its centered labels. For the remaining layer in a joint fiber of numerical value \(\lambda\) assign the location
\[
                         (\sqrt\lambda,\ l,\ 0,\ 0).
\]
By (R9) the counted probes have fold images at bounded distances from their layer locations. Every label is counted for boundedly many layers and belongs to a unique joint fiber. The finite inverse-image bound and the bounded probe ranks prove bounded grid occupancy after taking coordinate floors.

Mark entries between small components have bounded displacement by (R6), and between remaining layers by LF and the two filtration inclusions. For an entry between a small component and a remaining layer there are two original probes in the respective spans pairing through the mark. Equations (R6) and (R9) then give the first and last two coordinate bounds. The height bound follows from the actual layer indices, since every small-component vector in a layer has a nonzero pairing with a probe of that component in its height interval. Thus even the mixed edge estimate needs no orthogonality within a probe family. This proves the four-coordinate grid. Applying the implementation theorems of [RZ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization.md) and [S](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) as in TC, and combining with TO, gives R4. \(\square\)

The proof uses TJ at the generic point of a pole hyperplane. It does not require the characteristic-divisor cancellation still conditional in [IP](isotropic.md). The higher-order operator construction concerns degree-filtered differential operators on the recovered continuum. The original fixed-spacing process is compared only through its word table. In dimension greater than four the same proof localizes possible large probe components to (R8), but these spaces can have dimension greater than two and higher restricted rank.

## R7. A full-dimensional field of quantum integrals even for singular twist

The two operators above suffice for the four-dimensional theorem. There is also an arbitrary-dimensional consequence of the path argument. We now use [the reciprocal shift theorem AB](review-angle.md), including its exhaustive-test device. This section is independent of the height filtration.

Consider the complex algebra of differential words in \(L\) and measured gradient multiplications, with numerical coefficients and finite sums and products, on the compact analytic cover. Use the real Laurent alphabet of R1 with the following harmless finite choices made **before** applying TS and defining \(G\). Let \(f_1,\ldots,f_d\) be real gradient multipliers whose leading shifts \(t_i\) are independent. Include the multiplier \(a^3\), where \(a=\det(\Gamma(f_i,f_j))\), and the finitely many gradient multipliers in the construction below. Equivalently all gradient operations may be implemented by commutator expressions in the original marks and \(L\). We use a fixed finite generating list containing all the indicated multipliers.

Let \(\mathscr A\subset\mathbb C[x_1,\ldots,x_d]\) be the algebra of multipliers in the formal basis \(F_x\) of the words in this list commuting with \(L\), and \(K_0=\operatorname{Frac}\mathscr A\). A commuting word indeed acts diagonally: its action on \(F_x\) is a finite sum of terms at \(F_{x+w}\) with rational coefficients. For \(w\ne0\) the energy difference is nonzero over the function field by (TS1), so the term vanishes. The diagonal coefficient is polynomial. It is the coefficient of the unchanged monomial in the triangular ordinary differential operator, hence a polynomial by finite differential order. Conversely, a formal diagonal word commutes with \(L\) on the chart and globally by analyticity. All these statements concern generic indeterminates, not simple numerical spectra.

**Theorem RI.** The field \(K_0\) has transcendence degree \(d\), with
\[
                   K_0([x-c])=\mathbb C(x).                     \tag{R10}
\]
Here adjoining a vector means adjoining its coordinate functions in any fixed linear basis. Moreover \(K_0\) is the invariant field of a subgroup of \(G\) acting about \(c\). The commuting word algebra contains \(d\) real formally self-adjoint operators independent already at the level of their principal symbols.

**A family with one common top shift.** In the coordinates \(f=(f_i)\), write \(g^{ij}=\Gamma(f_i,f_j)\) and \(g=(g^{ij})\). This is genuinely a coordinate system somewhere: the angular logarithmic derivative matrix of the \(f_i\), after division by each \(f_i\), has invertible leading matrix by the independent exponents. The regular projection and real analyticity give the claimed spatial independence. For every gradient expression \(h\), \(a\,\partial_{f_i}h\) is again a gradient expression, since it equals the sum of \(\Gamma(f_j,h)\) times the appropriate cofactors of \(g\). In particular
\[
    L f_j=-\sum_i\partial_{f_i}g^{ij}
             +\frac1{2a}\sum_i g^{ij}\partial_{f_i}a
\]
has \(a^2 L f_j\) in the gradient algebra. The first-order operators
\[
           B_i=a^3 f_i\partial_{f_i}\quad(1\le i\le d),
           \qquad B_0=M_{a^3},                                  \tag{R11}
\]
are restrictions of actual real differential words. Indeed
\[
  B_i=\tfrac12 M_{f_i}\sum_j M_{\operatorname{adj}(g)_{ij}}
                      \big(M_{a^2 L f_j}-M_{a^2}[L,M_{f_j}]\big).
\]
This formula defines them everywhere, independent of singular coordinate expressions.

Write \(u\) for the top exponent of \(a^3\), and \(\alpha\ne0\) for its coefficient. If \(T_0\) is the matrix with rows \(t_i^t\), the logarithmic derivative matrix of \(f\) in the variables \(z_j\) has constant top matrix \(T_0\) with strictly lower corrections. Inverting it gives the leading coefficients of \(f_i\partial_{f_i}\) on \(z^x\) as independent real linear forms \(\ell_i(x)\), the corresponding entries of \(T_0^{-t}x\). Hence all the \(B_i\) have the same top shift \(u\), with coefficients \(\alpha\ell_i(x)\) for \(i>0\) and \(\alpha\) for \(i=0\). These are also the top scattering coefficients in the formal basis, since that change of basis is unit triangular. The entire scattering list of each \(B_i\) is finite by its word expression.

**Extracting a closed path.** Take a preferred path starting with \(B_i\) using shift \(u\), then \(B_0\) using \(-u\), then an exhaustive test of all the chosen multiplier-shift pairs and the same test reversed with opposite shifts. These shifts exist by AB. The path ends at its initial label. Use the finite union of possible shifts for the first slot over all \(i\). The argument in R1 supplies **one common** mask \(P\) on the intermediate numerical energies killing all patterns except the \(G\)-translates of the preferred pattern. Indeed the alphabet-permutation conclusion uses just the exhaustive portion, which does not depend on the first slot. A missing scattering entry in that slot has coefficient zero. All surviving paths have net displacement zero.

For any polynomial \(H\) of the intermediate energies the operator weighted by \(P H\) as in R1 is therefore diagonal. Its scalar in \(\mathscr A\) is
\[
          \sum_{\gamma\in G} P(E_{\gamma u_\bullet}(x))\,
                 H(E_{\gamma u_\bullet}(x))\,C_{\gamma,i}(x),    \tag{R12}
\]
where \(u_\bullet\) is the full preferred cumulative pattern and \(C_{\gamma,i}\) is the product of all scattering factors at the corresponding shifted arguments. There is no double counting, since the preferred shifts span. The identity-pattern product for \(i=0\) is nonzero over the field and the identity-pattern energy list has nonzero mask.

Put \(K_* = K_0([x-c])\). The finitely many lists of energy points in (R12) are distinct over the field \(\mathbb C([x-c])\) by (TS1). Interpolation on these points over this field therefore shows that each \(C_{\gamma,i}\) belongs to \(K_*\) whenever the corresponding mask is nonzero. Indeed expand the interpolating polynomial in ordinary monomials \(H\). Their sums (R12) belong to \(K_0\), so only a linear combination over the adjoined field was taken. We have not inserted variable coefficients into a differential word. For the identity pattern,
\[
                  \frac{C_{1,i}(x)}{C_{1,0}(x)}=\ell_i(x).
\]
The independent linear forms give (R10).

Choose a nonzero sum (R12) with \(i=0\), possible by the extraction just proved. For any invariant polynomial \(p_*\) on \(E_*\), repeating that sum with the additional weight \(p_*(X_{u_\bullet}(E))\) multiplies its value by \(p_*([x-c])\). Thus \(K_0\) contains all quotient invariants. The coordinates of \([x-c]\) are algebraic over that field by the monic orbit polynomials. Equivalently \(\mathbb C(x)\) is the compositum of \(K_0\) and the field \(\mathbb C([x-c])\) over the latter's finite-group invariant subfield. It is a finite Galois extension of \(K_0\), and every automorphism induces on \([x-c]\) the action of an element \(A\in G\). This uses the elementary fixed-field theorem for a finite group. The action of \(G\) on the quotient is faithful since the matrices are rational and \(\ker S\) contains no nonzero rational vector. In particular \(K_0\) has transcendence degree \(d\).

## R8. The ambiguity acts linearly about the drift center

Let \(\sigma\) be an automorphism of \(\mathbb C(x)\) fixing \(K_0\), and write \(\Phi(x)=\sigma x\). From R7, \([\Phi(x)-c]=A[x-c]\) for some \(A\in G\). We show that the full map is \(c+A(x-c)\).

Take a multiplier having shift \(w\) and insert its pair of shifts \(w,-w\) at the start of a closed exhaustive path as in R7. Its identity-pattern product is nonzero. Between these first two multipliers one may also insert a commuting word of scalar \(r\in\mathscr A\). Thus on the pattern transformed by \(\gamma\in G\) the amplitude product acquires the factor \(r(x+\gamma w)\). Both the unmodified and modified path are covered by the same energy masks, since the extra diagonal operator has no shifts. In the interpolation extracting the identity pattern, applying \(\sigma\) fixes all ordinary weighted word sums and acts on the interpolation coefficients by replacing \([x-c]\) by \(A[x-c]\).

The energy points for \(\gamma\) thereby become exactly those for \(A^{-1}\gamma\), since \(Q(\Phi(x)+v)=Q(x+A^{-1}v)\). Thus \(\sigma\) sends the two extracted products to the corresponding products for \(A^{-1}\). Taking their ratio gives
\[
                   r(\Phi(x)+w)= r(x+A^{-1}w)
                                  \quad(r\in\mathscr A).        \tag{R13}
\]
The right side also equals \(r(\Phi(x+A^{-1}w))\) since \(\sigma\) fixes \(r\). The two arguments on the left and in the latter expression have identical centered quotient coordinates. By (R10) they agree as full rational vectors. In particular \(\Phi(x)-A x\) is periodic under each of the independent translations \(A^{-1}t_i\). A rational function of a variable with a nonzero real period is constant in that variable, as seen from its poles and then degree. Hence
\[
                     \Phi(x)=c+A(x-c)+b,\qquad b\in\ker S .
\]

The map \(J(x)=2c-x\) normalizes \(K_0\). Indeed the bilinear transpose of any commuting word is a commuting word, since the generators are real symmetric. In angular coordinates its multiplier is \(r(2c-x)\) by the leading density calculation of R3. Thus \(J\Phi J\) also fixes \(K_0\) and acts on the quotient in the same way as \(\Phi\). By (R10) they coincide, giving \(b=0\). This proves the invariant-field assertion of RI with a subgroup \(G_0\le G\).

**A stronger pole conclusion.** All but finitely many pole hyperplanes now give actual reflections on the full label space, including when \(S\) is singular. Indeed every \(r\in\mathscr A\) satisfies (R3) by taking the residue of its diagonal identity \(D F_x=r(x)F_x\), using the differential word \(D\). The continued lower series is regular along the hyperplane. The coefficient at its leading monomial suffices for the comparison.

Choose finitely many real invariant polynomials separating the centered \(G_0\)-orbits, for example the coefficients of the orbit polynomial of a variable linear form, also expanded in that form's coefficients. Each is a ratio of elements of \(\mathscr A\). Outside finitely many pole hyperplanes all the chosen denominators are generically nonzero there, and their values agree at \(x\) and \(x-b\). Thus the orbit invariants agree at those two points. For one \(A\in G_0\) the identity \(A(x-c)=x-c-b\) holds throughout the hyperplane, by finiteness and irreducibility. This forces
\[
                          A=I-\frac{2b b^t S}{q(b)} .            \tag{R14}
\]
In particular *all* pole directions form a finite list even with irrational kernel: (R14) fixes the direction as the image of \(I-A\), with finitely many exceptional hyperplanes. Distinct non-null positive losses give distinct hyperplanes by (TS1) as in TJ.

## R9. All variables and independent principal symbols

Theorem RQ holds more generally for every real polynomial \(p(x)\) invariant under \(G_0\) about \(c\), even about \(c\), satisfying (R3), without factoring through \(E_*\). By the invariant-field result write \(p=a/b\) with \(a,b\in\mathscr A\). The corresponding commuting differential words give (R1) with denominator the word of multiplier \(b\), by checking in the diagonal basis.

The Hermitian adjoint of a commuting word of multiplier \(r\) has multiplier \(\bar r(x)\), with coefficientwise conjugation. Indeed the adjoint commutes with \(L\) and is again a word. On the reached eigenspaces both operators preserve the same order flag by triangularity, so both are diagonal in the orthonormal flag basis and their scalars are conjugates. This identifies their polynomials since the attained leading labels contain the Zariski-dense positive top-shift monoid. By bilinear transposition, conjugation of differential coefficients acts on multipliers by \(r(x)\mapsto\tau r(x)=\bar r(2c-x)\).

The assignment from commuting words, identified as differential operators, to multipliers is injective by rational expansion and analytic continuation. Since \(\tau p=p\), one can multiply numerator and denominator by \(\tau b\) to obtain real operators. One may even take a real self-adjoint pair: replace \(b\) by the product of \(b,\bar b\) and their two reflections about \(c\), multiplying the numerator accordingly. Both polynomials are then real and even about \(c\). The proof of R2–R3 applies unchanged to their quotient. This proves the asserted extension of RQ.

For the principal-symbol assertion there is no need to realize all these quotients individually. Take homogeneous polynomials in the centered variables invariant under \(\langle G_0,-I\rangle\) whose field has transcendence degree \(d\), using finitely many by the orbit polynomials. Write each as a ratio of real self-adjoint commuting word multipliers as just proved. In the original variables their top homogeneous parts are then the ratios of the top parts of these numerators and denominators. They have transcendence degree \(d\) already since centering a homogeneous polynomial does not change its top form. Thus among the finitely many real self-adjoint word multipliers used there are \(d\) with algebraically independent top homogeneous parts. The differential order of a commuting word equals its polynomial degree: its diagonal identity gives the upper bound by the degree recursion in R2, and the zero loss coefficient gives the lower bound. Its principal symbol in logarithmic momenta has constant Laurent term the top homogeneous polynomial, and all other terms strictly lower. The momentum Jacobian determinant of the \(d\) selected symbols has nonzero constant term by algebraic independence in characteristic zero, so it is nonzero on some real regular chart. This proves RI. \(\square\)

If desired, include \(L\) among the \(d\) operators by starting the independent selection with its nonconstant quadratic. These operators commute as differential operators, and their principal symbols Poisson commute. This result requires the full-phase and finite scattering inputs. It does not assert quantum integrability for arbitrary classically integrable geodesic flows.
