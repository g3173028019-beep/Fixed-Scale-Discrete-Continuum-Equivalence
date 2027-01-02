# The exceptional-wall path and orthogonal placement

This checks [R4–R6](rational-four.md), including the centered formulation for a singular action form. The geometric part uses [the whole-path probe argument](review-angle.md). The differential construction R1–R3 and the generic pole theorem TJ are inputs to this check.

## 1. What the extra operators need to distinguish

Write \(q(x)=x^\mathsf T S x\) with \(S\) symmetric, \(c=h_{\rm det}/4\), \(x=m-c\), \(Q(m)=q(x)-q(c)\). Assume \(\ker S\cap\mathbb Q^d=0\). The finite linear group \(G^\pm\) preserves \(S\) and the centered quotient distance. In the nonsingular case \(c=0\). For singular \(S\), all polynomial tests below can be made on \(V=\mathbb R^d/\ker S\), with its induced nondegenerate form, and pulled back. In particular one may take a nonnegative \(G^\pm\)-invariant quadratic \(V_0\) with kernel exactly \(\ker S\), by averaging a Euclidean norm on this quotient.

For a pole \(b\) outside the exceptional list, (TJ1) means reflection on that quotient. On \(2b^\mathsf T S x=q(b)\) it takes the projected \(x\) to the projected \(x-b\). Hence every invariant polynomial on the quotient satisfies the required identity there. At an exceptional pole, \(x-b\) is on the opposite wall. Thus \(U,UV_0\) satisfy the identities on every pole, since the sign extension includes \(-1\). The wall list is precisely obtained by the group transforms of the exceptional labels, using \(A^\mathsf TS=SA^{-1}\). All labels defining these walls are non-null rational vectors. This step needs neither rationality of \(S\) nor any nonvanishing assertion at multiple intersections.

Where \(U\ne0\), the joint value determines \(V_0\). This gives bounded components by the usual finite-pattern argument, even when \(V_0\) has real kernel. Indeed a repeated spanning pattern on a fixed \(V_0\)-level gives a rational difference \(z\) with \(V_0(z)=0\). Such a difference is zero since the real kernel has no nonzero rational point. At \(U=0\) the lifted labels are in the finite wall union.


## 2. Joint probes

The echelon argument is over the **complexified** finite numerical eigenspaces. For a real symmetric auxiliary operator preserving such a space, triangularity on the leading-order flag preserves every step and hence also its orthogonal complement within the next step. Those successive differences have dimension one over \(\mathbb C\). All the symmetric operators therefore diagonalize on the same differences. The diagonal entries are the polynomial values at the complex leading labels. There is no assertion that real sine and cosine vectors have distinct complex leading terms. The actual probe operators are real words with real joint projections, and the rank and spanning assertions over \(\mathbb C\) transfer to their real forms.

In the formal lift, on each fixed finite window the interpolated diagonal entries are polynomial in the deformation parameter in the monomial basis. After the meromorphic triangular change, the projection at any step can be tested by the product of three univariate Hermite interpolants. If a joint tuple mismatches, at least one factor vanishes to the required arbitrarily high order at zero. The pole bound for the other transition and basis factors is independent of these interpolants. The contributing chains thus have the required joint values. This argument also works for the bounded-rank matrix test using finite backward windows. An input joint eigenfunction of leading label \(m\) retains its leading term after the preliminary leading-word projections to the indicated joint values. The subsequent test uses a window with distinct numerical energies already, so the extra projections leave its unique successful chain unchanged. The lifting rigidity test only uses numerical energies, so the same finite ambiguity group works.

Consequently the rank-bounded real probes \(U_m\) span each joint fiber. For a nonzero pairing \(U_n\not\perp W U_m\) apply the lift to the entire product \(T_n W T_m^*\), not to successive blocks separately. For \(k\) original multipliers this gives quotient distance between \(m-c\) and \(n-c\) at most \(C(1+k)\). In particular \(k=0\) gives orthogonality of the different components at every fixed joint value.


## 3. An explicit short-subpath bound

Let \(\mathcal D\) be the fixed finite set of allowed nonzero steps, and \(B\) a positive bound on the number of colors. A sufficient integer length in dimension at most \(r\) is given recursively by
\[
 L_0=1,\qquad
 L_r=L_{r-1}+B\max(1,|\mathcal D|)^{L_{r-1}}.
\]
Consider a simple path of \(L_r\) steps of constant \(q\). Let \(V_*\) be the span of the steps in this path, not necessarily the span of the whole alphabet. If its dimension is smaller than \(r\), use the shorter assertion. Otherwise set \(l=L_{r-1}\). A single length-\(l\) contiguous subpath of smaller span gives the desired repeated color and null difference within the original bounded window by induction. If every such subpath spans \(V_*\), there are strictly more starting indices than pairs of a color and a length-\(l\) step pattern. Two distinct starts \(x_i,x_j\) therefore have the same color and the same pattern. For every cumulative displacement \(a\) in that pattern,
\[
                  2a^\mathsf T S x_i=-q(a)=2a^\mathsf T S x_j.
\]
These \(a\)'s span \(V_*\). Thus \(z=x_j-x_i\) lies in the radical of the restriction to \(V_*\), with \(z\ne0\) by simplicity. It is null, and \(z^\mathsf T Sx_i=0\) follows from the common energy. The argument only needs the witness **somewhere in the bounded window**. In the smaller-span alternative one need not transport orthogonality or the color back to the initial vertex.

For a shared color \(2b^\mathsf T Sx=q(b)\), one obtains \(b^\mathsf T S z=0\). The two rows \(b^\mathsf T S,z^\mathsf T S\) are independent even if \(S\) is singular. Both are nonzero by rationality of the vectors and the rational-kernel hypothesis. Proportionality would contradict their evaluations \(q(b)\ne0\) and zero on \(b\). Explicitly \(x_i-b/2\) belongs to
\[
               E_{b,z}=\ker(b^\mathsf TS)\cap\ker(z^\mathsf TS).
\]
The initial vertex differs from this vector by a member of a fixed finite set. This is stronger than a bounded strip estimate. The plane contains \(z\) in its radical and has dimension two when \(d=4\). Its restriction of \(q\) has rank at most one.

The passage to a simple quotient path is legitimate for a large component. All labels with the same orbit are identified and pairwise adjacency uses only the quotient distance. A path lifts successively by choosing at each step a closest representative to the preceding lift. The representatives belong to one fixed-denominator lattice since \(c\) and the group matrices are rational. Different quotient vertices yield different representatives. Diameter at least \(2L_d\) guarantees a simple path of length \(L_d\) beginning at each vertex by the triangle inequality and a shortest path to a sufficiently distant vertex. Bounded-diameter components contain boundedly many orbits by packing, and each orbit contains at most the group order many labels.


## 4. The fold and the last orthogonalization

For \(x=m-c\) in a plane strip from §3, let \(y\) be the orthogonal projection to that plane. Then \(|q(y)-Q(m)|=O(1+|x|)\). By LC5 the restriction cannot be nonpositive for arbitrarily large labels. On a remaining plane \(q=\ell^2\). Dividing the difference of the squares by the sum of square roots, bounded below by a positive multiple of \(|x|\) at large labels, gives \(|\ell(y)|=\sqrt{Q(m)}+O(1)\). On each such plane one can choose finitely many closed conical sectors containing all the needed large projected labels but avoiding the null line. For instance impose \(|\ell(y)|\ge\epsilon\|y\|_{\rm poly}\) using a common invariant polyhedral norm. Choose an invariant pointed fan refining their signs, sectors and containing planes as subfans by adding the finitely many defining linear cuts and their translates. The prescriptions \(|\ell|\) agree on intersections since both are \(\sqrt q\) there.

In the barycentric refinement every maximal cone is generated by a flag of four faces of distinct dimensions. Set \(f>0\) on normalized rays, as prescribed on the sectors, and elsewhere by arbitrary positive orbit constants. Choose a generic invariant height \(h\). The ratios \(h/f\) on the one- and two-face rays in each flag can be made distinct because face dimension is invariant and there are finitely many choices to avoid. Set the third and fourth components to the corresponding indicator values on the three- and four-face rays. Linear extension on each cone is invertible by the flag determinant. On the prescribed sectors both final components vanish. Lipschitz continuity and the strip bounds give (R9). No global injectivity is used. A fixed-radius output ball has a uniformly bounded number of shifted integral preimages by the finitely many linear inverses.

Take \(H(m)=\lfloor h(m-c)\rfloor\). The whole-path estimate gives \(|H(n)-H(m)|\le A(1+k)\) on nonzero pairings. Let \(B_*\) bound the \(H\)-diameter of small components and take **integer** \(K>2A+B_*+2\). A positive-length generator with \(H(m)+Kk\le l\) can only pair with probes of height
\[
                  H(n)\le l+A-(K-A)k\le l-B_*-1.
\]
If it pairs with a small component, all its probes are therefore present in the zero-step part of the filtration. If it does not pair, its projection there is zero. For a zero-step generator use the established orthogonality between components. Thus every small-component span reduces every filtration projection. The filtration is zero for sufficiently negative \(l\) and exhaustive in each fixed joint fiber by the finite spanning tests. No uniform lower bound on the heights across different fibers is required.

A remaining layer at height \(l\) pairs only with large probes of heights in \([l,l+A]\). Pairing against their direct sum is injective by spanning of the full fiber. This gives the rank bound without assuming a conditioning estimate. Each label contributes to only boundedly many layers and to one joint value. Their assigned locations \((\sqrt\lambda,l,0,0)\) are within bounded distance of the fold of every probe counted for the layer. Similarly a small component's representative has fold image within bounded distance of every probe there. The finite inverse bounds prove uniformly bounded occupancy even when many joint values share the same numerical energy.

For a mixed edge a nonzero pairing between the small span and a remaining layer implies some pairing between a small and a large probe through the mark, by linearity. Its large probe need not lie in the layer's height window. The first and last two coordinates are controlled by that pairing and (R9) alone. The second coordinate instead uses the assigned layer numbers, which differ by at most \(K\) by the two adjoint inclusions. The small component's height agrees to bounded error with each of its occupied layers since each nonzero layer vector pairs with a probe in its own component in the appropriate window. For small-small edges use the common fold, and for large-large edges use the two inclusions and LF. This verifies the grid conclusion under the spectral and implementation inputs of R4.


## 5. One further descent in dimension five

**Theorem RE.** In dimension five the same grid construction works if no two nonparallel exceptional normals have a degenerate two-dimensional span in the nondegenerate quotient. The possible obstruction is a degenerate pair. Work in the centered quotient of §1, and let \(d_b(x)=2b^\mathsf TSx-q(b)\), \(H_b=\{d_b=0\}\) for the finite exceptional list including all group translates. Remove duplicate walls. On \(H_b\) the translation to \(H_{-b}\) is \(x\mapsto x-b\).

For a signed wall \(b\) set
\[
      P_b(x)=\prod_{a\ne b}d_a(x)^2
                         \prod_{a\ne-b}d_a(x-b)^2,\qquad
      N_b(x)=V_0(x-b/2).
\]
Sum \(P_b\) over each group orbit of \(b\), and do the same for \(P_bN_b\). On any wall \(H_c\) only its own term can survive. Then \(P_c(x)=P_{-c}(x-c)\) and \(N_c(x)=N_{-c}(x-c)\). Hence these invariant sums satisfy R3, including the nonexceptional poles by symmetry. Use the resulting finite additional joint probes as in §2.

If any sum of \(P_b\)'s is nonzero at a label on the wall union, then each label of the same joint value lies on one wall from that same orbit, with the same \(N_b\) for its own wall. Subtract \(b/2\) from each lifted vertex along a path. The new points still have finite step increments and now lie on one \(V_0\)-level. Any two are connected by a simple path after erasing closed portions. Its length is uniformly bounded by §1. The original component therefore has bounded diameter and cardinality.


Thus large components can occur only where all these sums vanish and \(U=0\). Every point \(x\in H_b\) there satisfies either \(d_a(x)=0\) for some \(a\ne b\), or \(d_a(x-b)=0\) for some \(a\ne-b\). The rows \(b^\mathsf T S,a^\mathsf T S\) are independent. Distinct parallel walls are disjoint and in the second case the first wall at \(x-b\) is \(H_{-b}\). Color by the resulting codimension-two affine intersection, including both normals and the translation. Repeat §3. A bounded subpath gives \(z\ne0\) rational, null, orthogonal to both normals, and \(z^\mathsf T Sx_i=0\) at the witness.

If the two normals span a nondegenerate plane in the quotient then \(z\) cannot belong to that plane there. The three rows are independent and the witness lies in a fixed translate of their common kernel. The kernel in the original five coordinates is a two-plane with \(z\) in its radical. The finite list of planes and the same height proof of §4, using one further indicator for dimension five, give the required grid. More generally the argument works whenever these three rows are independent, or their common kernel contains no unbounded sequence of rational labels with the requisite positive coercivity. When the normal plane is degenerate and the new null direction belongs to its radical, the three-row gain can fail.
