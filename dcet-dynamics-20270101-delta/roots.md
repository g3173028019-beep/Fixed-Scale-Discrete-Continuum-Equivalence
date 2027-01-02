# A local classification in every simply laced type

The triangle and path tests of [LT](Lie.md) acquire one additional configuration in type \(D_4\). It passes all the \(A_3\) tests. Rotating a passive sphere detects it. Together the three tests characterize the torus-invariant cometrics with finite placement in types \(A,D,E\), including the three exceptional simply laced types.

## RT1. Statement

Let \(G\) be compact connected, with simply laced semisimple part. Assume the positive left-invariant cometric commutes with the adjoint action of a maximal torus. Thus it is arbitrary on the Cartan and acts by positive scalars, called colors, on the real root planes relative to a fixed invariant inner product. Use a complete finite heat band on \(G\) or any finite free isometric quotient, with gradient algebra of full differential rank somewhere. Use the positive mixed gaps and the two directed criteria of [realization](realization.md), including concentration for the stationary word comparison.

Identify a root with its negative when discussing colors. Normalize each irreducible root system to squared length two. For a subsystem of type \(A_{s-1}\) label the root lines by the edges of \(K_s\) in the usual difference-root model.

**Theorem RT.** The following are equivalent.

1. Either of the two directed minima is finite.
2. Both minima equal \(\dim G\).
3. Every matrix coefficient along every geodesic upstairs is a finite trigonometric sum in affine time.
4. The following three patterns are absent on root subsystems, allowing all root identifications and permutations of colors:
   * A rainbow \(A_2\).
   * An \(A_3\) with one color on a three-edge path and a second color on its three complementary edges.
   * A \(D_4\) with the following two colors, in signed coordinate roots:

| Pair \(ij\) | 12 | 13 | 14 | 23 | 24 | 34 |
|---|---|---|---|---|---|---|
| \(e_i-e_j\) | R | B | R | B | R | R |
| \(e_i+e_j\) | B | B | B | R | R | B |

5. Each irreducible component admits this recursion. Choose a color and a proper closed root subsystem, possibly empty. The complement has that color. Repeat in each irreducible component of the subsystem, allowing colors to recur.

The proof of \(1\Rightarrow3\) is [SR](sumrank.md) and [FL](review-triaxial.md). An irreducible subsystem here need not come from a subset of the simple roots. In a simply laced system every reflection subsystem is closed under addition whenever the sum is a root: two such summands have inner product \(-1\), and reflection produces their sum. Thus the corresponding root spaces and the Cartan form a compact regular Lie subalgebra invariant under the cometric. The subgroup is closed, since the compact semisimple root subgroup and the maximal torus are compact and the torus normalizes it. We use the standard root models, Weyl reflections and classification of finite root systems, as in [MIT 18.755](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/resources/lecture-notes/).

## RT2. Why the third test is needed

An invariant subalgebra retains the Euler equation with the restricted cometric. Indeed \(\dot p=[p,Ap]\) stays in the subalgebra and reconstruction stays in the subgroup from the identity. On a compact connected subgroup or its finite compact covering, these paths inherit the finite-frequency conclusion in (3). One can take a faithful orthogonal representation of \(G\) and restrict to that cover. The matrix of the representation of the covering group is an equivariant immersion with finite kernel, so [FL](review-triaxial.md) applies. The first two exclusions now follow by [LT §2](Lie.md) on the real skew subalgebra in types \(A_2,A_3\).

For the table use \(\mathfrak{so}(8)\) with four oriented coordinate planes \(x_i,y_i\) and Cartan their infinitesimal rotations. Write \(F_{uv}\) for a unit skew generator, using the same norm on every coordinate pair. The subalgebra on the \(x_i\) and the subalgebra on the \(y_i\) form an invariant \(\mathfrak{so}(4)\oplus\mathfrak{so}(4)\). In fact the sum and difference of \(F_{x_i x_j},F_{y_i y_j}\) are in the difference and sum root planes, respectively, as one sees by passing to complex coordinates \(x_i+\mathrm i y_i\). Thus on each such pair the diagonal entries are the mean of the two colors and the cross entry is half their difference.

Subtracting the common scalar part and factoring out the common nonzero half-difference amounts to using \(R=1,B=-1\) in this calculation. Split each copy by the two Hodge ideals as in LT, using pairs of edges
\[
               (12,34),\qquad(13,24),\qquad(14,23).
\]
Call the four three-dimensional factors \(X_+,X_-,Y_+,Y_-\). In direction one the two cross entries before splitting are \(1,1\), giving couplings \(X_+Y_+,X_-Y_-\). In direction two the individual diagonal entries are \(-1,1\), giving couplings \(X_+X_-,Y_+Y_-\). In direction three the cross entries are \(1,-1\), giving couplings \(X_+Y_-,X_-Y_+\). All these couplings are rank one, with no others. Choice of orientation can change signs but preserves the three perpendicular incident directions. The individual diagonal blocks after restoring the common scalar are scalar.

This contradicts finite frequencies already on \(SU(2)^4\). At \(X_+\) activate a momentum rotating about direction one by holding \(Y_+\) along its own incident direction one and keeping the other two momenta zero. The field from \(X_+\) at \(Y_+\) is axial, so it stays fixed. The passive \(X_-\) sees a constant field plus a nonzero sinusoid along direction two alone. This is forbidden by [the passive-sphere test CP3](couplings.md). Thus \(3\Rightarrow4\). The table itself passes the smaller tests: on any three indices the six signed lines split \(2+4\) between colors, as they do on the difference roots of any four sign-chosen coordinate vectors. These exhaust \(A_3\) subsystems in \(D_4\), since a connected signed-edge support of rank three uses at most four vertices and is sign-balanced if it uses four.

## RT3. A directed relation on root lines

First merge the colors into any two classes. The binary coloring still avoids the path test. In every \(A_3\) the original assignment has a tree by LT, and changing labels on that tree preserves the two smaller exclusions. It also avoids the signed \(D_4\) table. Indeed if the table appeared after merging, all its red roots already had one common original color. Consecutive pairs in the following list belong to triangles whose third line is blue, so the original no-rainbow rule forces equality:
\[
       34^-,\ 14^-,\ 24^+,\ 12^-,\ 23^+,\ 24^- .
\]
Likewise use \(13^-,12^+,14^+,13^+,34^+,23^-\) for the blue roots. Here the superscript is the sign between the two coordinate vectors.

Write \(a\to b\) for two nonorthogonal root lines of different binary colors for which the third line \(s_a b\) has the color of \(b\), with \(s_a\) the Weyl reflection. Thus \(a\) also points to \(s_a b\). Every nonorthogonal pair of different colors has exactly one direction. The following local operation will be useful:
\[
       a\to b\to c\quad\Longrightarrow\quad
       a\to s_a b\to s_a c,\qquad
       \operatorname{col}(s_a c)=\operatorname{col}(c).            \tag{RT1}
\]
Indeed a two-arrow path generates an \(A_3\): it cannot lie in a single \(A_2\), and its three generating roots are connected. Label \(a=12,b=13\) in \(K_4\), of colors R,B respectively. Then \(23\) is B, and \(c\) is \(14\) or \(34\), both R by the second arrow. The remaining \(24\) must be R by the path test. Hence exchanging \(1,2\) preserves the coloring in this subsystem and proves (RT1).

**Lemma RT3.** This directed graph is acyclic.

First exclude a directed four-cycle \(a,b,c,d,a\) in that order. It cannot lie in rank at most three: in the local \(A_3\) tree each arrow strictly increases the least cluster containing both ends of the edge representing its root. If both opposite pairs are nonorthogonal, the four distinct roots are pairwise nonorthogonal. Every cyclic triple generates \(A_3\), so after normalizing squared lengths to two the product of its three pairwise inner products is positive by the Gram determinant. Choose signs making all off-diagonal inner products \(+1\). This is the Gram matrix of the four roots \(e_i-e_5,\ i=1,\ldots,4\) in \(A_4\). They generate that subsystem and the same tree obstruction applies.

If one opposite pair is orthogonal, say \(a\perp c\), the replacement \(b\mapsto s_a b\) is allowed by (RT1). If \(b,d\) are nonorthogonal this makes them orthogonal, since the new inner product is even and coincidence of lines would contradict the two opposite arrows involving \(c\). Thus we may take both opposite pairs orthogonal. The product of the four consecutive inner products must be negative, since otherwise signs can make them all \(-1\), giving a singular Gram matrix. After signs the cycle has exactly the Gram matrix of
\[
               a=12^-,\quad b=23^-,\quad c=34^-,\quad d=14^+ .
\]
These roots generate \(D_4\), since the first three generate permutations and the last supplies a sum root. Label \(a,c\) red and \(b,d\) blue. The arrows force both \(13\) lines blue and both \(24\) lines red. Each of the four unused cycle signs must have the opposite color to the used one: if even one agreed, flip that sign alone in the cycle, making its signs realizable as differences of four signed coordinate vectors. Together with the two diagonals this produces the forbidden two-color path on that \(A_3\). Thus the colors are exactly the excluded table.

Now let a shortest directed cycle have length at least six, necessarily even. Any two nonconsecutive vertices of opposite colors must be orthogonal: either direction of a chord would shorten the cycle. Suppose six consecutive vertices \(a,b,c,d,e,f\) have \(a\) nonorthogonal to \(c\). Apply (RT1) to \(c,d,e\), replacing \(d,e\) by \(s_c d,s_c e\). The arrow to \(f\) persists. Indeed \(c\perp f\), so the third line for \(s_c e,f\) is \(s_c(s_e f)\). The line \(g=s_e f\) has the color of \(f\), and \(e\to g\). If \(s_c g\) changed color it would have the color of \(c\), giving \(g\to c\) and the forbidden four-cycle \(c,d,e,g,c\). This proves persistence.

Now \(a\) is nonorthogonal to \(s_c d\) because \(a\perp d\) and both \(a,d\) are nonorthogonal to \(c\). This gives a forbidden chord of the new cycle. A repeated vertex of the closed directed walk would already yield a shorter cycle. Thus on every shortest cycle vertices at distance two are orthogonal. But for consecutive \(z,a,b,c\), replace \(b\) by \(s_a b\) using (RT1) and \(a\perp c\). This retains the cycle while making \(z\) nonorthogonal to \(s_a b\), a contradiction. This proves the lemma.

## RT4. Producing the hierarchy

In a binary coloring of an irreducible subsystem, a sink \(a\) exists by RT3. Its orbit under all reflections with the opposite color consists of sinks of its own color. Indeed for such a line \(b\) nonorthogonal to \(a\), the arrow \(b\to a\) also gives \(b\to s_b a\). If \(s_b a\) had an outgoing arrow, (RT1) would produce an outgoing arrow at \(a\). Hence the opposite color cannot generate the whole root system by reflections, since the Weyl group of an irreducible simply laced system is transitive on roots.

We need one color whose **whole complement** fails to generate, even if there are more than two colors. First, absence of rainbow triangles alone gives at least one color generating the irreducible system. Induct on rank, the rank-one case being immediate. Delete a leaf of a simple-root diagram to leave a connected smaller system \(\Psi\). By induction a color \(c\) generates \(\Psi\). Let \(\alpha\) be the removed simple root. If the orbit \(W_\Psi\alpha\) meets color \(c\), the latter generates the full system. Otherwise the orbit is monochromatic: move along reflections in color-\(c\) roots of \(\Psi\), observing that the two orbit roots and the reflecting root, for each nontrivial move, form a triangle. Its other two colors cannot differ. This orbit itself generates the whole system. Indeed it contains \(\alpha\) and \(\alpha+\beta\) for the adjacent simple root \(\beta\), hence generates \(\beta\). The subsystem generated by the orbit is \(W_\Psi\)-stable, so contains \(\Psi\) by transitivity, and contains \(\alpha\) as well.

Merge all colors other than a generating color \(c\) into a single class, unless all lines already have color \(c\). The binary sink argument and the preservation of the exclusions under merging now show that the complement of \(c\) generates a **proper** subsystem. Choose this subsystem and recurse on its irreducible components. Each new subsystem has fewer roots, and all excluded configurations remain excluded on restriction. This proves \(4\Rightarrow5\).

## RT5. From the hierarchy to the placement

Refine the hierarchy by replacing one irreducible component at a time by its chosen subsystem. Add the entire Cartan at every stage. This gives a chain of connected closed compact subgroups down to the maximal torus. The invariant quadratic corresponding to the simple factor of any active component contributes coefficient one to each of its root planes in the inherited metric and zero to all other root planes. Give that Casimir the color of the removed layer minus the preceding containing layer's color, starting from zero at each top component. The coefficients telescope at every root. All remaining discrepancy is an arbitrary quadratic on the final torus. This is precisely the class of [LC](Lie2.md). Its chain construction based on [PB1](review-Lie.md) gives the sharp upper and the regular-chart lower bound gives equality, proving \(5\Rightarrow2\Rightarrow1\).

In particular a torus-invariant left-invariant metric on the compact groups of types \(E_6,E_7,E_8\), with finite free isometric quotients allowed, has minimum \(78,133,248\), respectively, or no finite placement. It suffices to inspect configurations on at most four independent roots. Numeric ordering of distinct coefficients plays no role. The signed table illustrates why testing only all embedded type-\(A\) subsystems would not suffice, even though each individual type-\(A\) result is sharp.

## RT6. Short and long roots in rank two

The equivalence of finite placement, sharp minimum, finite geodesic Fourier support and explicit color tests extends to all classical types. At each step the rank and placement hypotheses of RT1 are unchanged. We may replace the Cartan block as desired in the **classical tests**. The torus momentum components are conserved by torus invariance. Adding any quadratic in them commutes with the full Hamiltonian and just composes the group path with a fixed-generator right torus rotation. Either direction preserves finite frequencies.

**Rank-two test.** In a closed subsystem of type \(B_2=C_2\), if the two short lines have different colors, both long lines must have the same color, equal to one of the short colors. Model the subalgebra by \(\mathfrak{so}(5)\), with two coordinate planes \(x_i,y_i\) and an extra axis \(u\). The short lines have colors \(a,b\), the long lines \(c,d\). The skew subalgebra on \(x_1,x_2,u\) and that on \(y_1,y_2\) together are invariant by the sum and difference calculation of RT2. The three-dimensional factor has diagonal \(a,b,(c+d)/2\), and coupling to the circle \((c-d)/2\) in the last direction. Suppose \(a\ne b\). A third distinct diagonal value would give a triaxial orbit. If the last entry repeats one of \(a,b\), its coupling is transverse to the unique axis. A nonzero coupling is impossible: at circle momentum zero the sphere momentum rotates about that unique axis, and circle speed would vary nontrivially. A circle coordinate of modulus one must have constant speed for a trigonometric sum. The lifting to the sphere and circle coordinates is legitimate by RT2.

## RT7. Orthogonal groups of type \(B_n\)

Give the short lines \(e_i\) colors \(s_i\), and the long pairs \(e_i\pm e_j\) the two edge colors. On the closed long subsystem \(D_n\) use RT1, with the usual decompositions for small ranks. Impose RT6 at each pair. There is just one more forbidden pattern, up to relabeling:
\[
 \begin{gathered}
 s_i=s_j=d,\qquad s_k=e\ne d,\\
 \text{both }ik\text{ colors }d,\qquad
 \text{both }jk\text{ colors }e,\qquad
 \text{at least one }ij\text{ color }e .
 \end{gathered}                                                   \tag{RT2}
\]
These tests are necessary and sufficient.

**Necessity.** Any \(ij\) color lies in \(\{d,e\}\) here by a long-root triangle. In \(\mathfrak{so}(7)\) take the skew subalgebras on \(x_i,x_j,x_k,u\) and on \(y_i,y_j,y_k\). Their sum is invariant. Restrict momentum to a Hodge ideal of the four-axis block. All other ideal components of the gradient commute with this momentum. Its Euler equation is that of the compression, with entries \((d+e)/2,d,(e+m)/2\), where \(m\) is the mean of the \(ij\) colors. These are distinct since \(m=e\) or \((d+e)/2\). The triaxial orbit contradicts finite frequencies.

**Sufficiency.** Group indices of each fixed short color \(d\) by connected components of the edges on which at least one long color differs from \(d\). Between different short colors both long colors are equal to one of the two short colors by RT6. Across any two groups of different short colors the long color is uniform. Indeed, fixing one endpoint \(k\), a change across a grouping edge \(ij\) gives (RT2): its color differing from \(d\) must be \(s_k\) by the long-root triangle. Propagate along paths on both sides. Between distinct groups of the same short color \(d\) all long colors equal \(d\).

On groups of different short colors draw an arrow from the group whose short color differs from the cross color toward the group whose short color equals it. There are no arrows between groups of the same short color. A shortest directed cycle has no chord between different short colors. A three-cycle contradicts the long-root rainbow test. A longer one must alternate two colors and have length four, by completeness between different colors. Its two same-color diagonals have their respective short colors. The four alternating cross colors together with these diagonals give the forbidden two-color path in the ordinary difference-root \(A_3\). Thus some group \(S\) is a sink. Its short roots and all long edges to its exterior have its color.

Remove this common layer. What remains is the closed subsystem \(D_S\times B_{S^c}\), with \(D_1\) empty. Apply RT on the first factor and recurse on the second. The same Cartan-completed subgroup chain as in RT5 proves sharp placement. The minimum is \(n(2n+1)\) or infinity.

## RT8. Symplectic groups of type \(C_n\)

Use the complete graph on the \(2n\) vertices \(\pm e_i\). Color the edge from \(u\) to \(v\) by the coefficient on the root line \(u-v\), including long lines \(2e_i\) on antipodal pairs.

**Theorem RC.** The sharp finite case \(n(2n+1)\) occurs exactly when this graph has neither a rainbow triangle nor a two-colored induced path pattern of LT. Otherwise the minimum is infinite.

**Sufficiency.** The canonical tree obtained by the recursion of LT §3 respects the antipodal involution. Indeed on any nontrivial vertex cluster at most one color has connected spanning graph: that color's complement is disconnected. Thus the split and the color are canonical. Group child clusters into involution orbits. An invariant cluster is the full signed set over its indices and gives type \(C\). A pair of disjoint exchanged clusters gives one type \(A\), by choosing one sign per index. Within each invariant parent the distinct child orbits use disjoint index sets. Their root systems therefore form a closed product. Inside a type \(A\) parent simply continue the ordinary tree. All roots omitted at each split have the parent's color. Apply RT5.

**Reduction of necessity to two patterns in \(C_3\).** On vertices of distinct absolute indices the selected signs give closed type-\(A\) subsystems and LT applies. Triangles with an antipodal pair obey the no-rainbow test by RT6. A four-vertex set consisting of two antipodal pairs cannot have a two-color path: the two cross colors either agree, or RT6 fixes both antipodal edges to the same one of them.

Suppose a forbidden path uses \(i,-i,j,k\), abbreviating signed unit vectors by their indices. Put \(h\) for the color of \(2e_i\) and \(\lambda\ne h\) for the other color. Call a pair of absolute indices mixed if its two short root colors differ. At least one of \(ij,ik\) is mixed, since otherwise the antipodal vertices are twins and cannot occur in this path. Suppose \(ij\) mixed. RT6 gives color \(h\) at \(2e_j\).

* If both pairs are mixed, the \(jk\) edge in the path is \(\lambda\) by counting three edges of each color. Its two endpoints must meet opposite signs of \(i\) via their \(\lambda\) edges, or those edges form a triangle. Changing coordinate signs, the three sum roots have color \(\lambda\), and the difference roots on \(ij,ik\) have color \(h\). The \(jk\) difference can have either color by RT6. All long colors are \(h\).
* If only \(ij\) of the two pairs is mixed, counting forces both \(ik\) colors to be \(\lambda\) and the selected \(jk\) color to be \(h\). If \(jk\) is mixed as well, its other color must be \(\lambda\) by a triangle with the \(ij\) color \(h\) and an \(ik\) color \(\lambda\). Now recenter at \(j\) to get the first pattern, since both \(ik\) colors are \(\lambda\). Otherwise \(jk\) has both colors \(h\). The long color at \(k\) is then unrestricted.

We use the quaternionic skew-Hermitian model of \(\mathfrak{sp}(3)\), with indices \(1,2,3\) for \(i,j,k\). Take the diagonal Cartan along imaginary quaternion unit \(I\), and let \(J\) be a perpendicular imaginary unit. The difference line on each pair uses the off-diagonal plane \(\operatorname{span}(1,I)\), the sum line uses \(\operatorname{span}(J,IJ)\), and the long line uses this second plane on the diagonal. These descriptions follow by conjugating an entry by the two unit complex phases from the Cartan.

**First pattern.** Choose a scalar Cartan block. Swapping indices \(2,3\) preserves the cometric, and its fixed subalgebra is \(\mathfrak{sp}(2)\oplus\mathfrak{sp}(1)\) on the first coordinate with \(u=(e_2+e_3)/\sqrt2\), and on \(v=(e_2-e_3)/\sqrt2\), respectively. Keep momentum in the first ideal alone. Its equation is that of the compressed cometric on this ideal, since the other gradient component commutes with the momentum. The reconstructed group trajectory in this first factor has finite frequencies as well by subgroup lifting and projection. The short colors on \(1,u\) are \(h,\lambda\). The long values at \(1,u\) are \(h,(h+\lambda)/2\), respectively, since a long generator on \(u\) has equal squared norm in the old diagonal part and the old \(23\) sum plane. This contradicts RT6.

**Second pattern.** Choose signs so that the \(12\) difference color is \(\lambda\). Inside \(\mathfrak{sp}(3)\) the ordinary skew-Hermitian matrices over \(\operatorname{span}(1,J)\) form an invariant \(\mathfrak u(3)\). In this calculation identify \(J\) with the ordinary imaginary unit \(\mathrm i\). Subtract \(h\) times the identity from the cometric operator, which leaves the Euler equation unchanged, and rescale time by \(\lambda-h\). With momentum and transformed gradient
\[
 p=\begin{pmatrix}
  \mathrm i q & a+\mathrm i b&w\\
  -a+\mathrm i b&-\mathrm i q&v\\
  -\bar w&-\bar v&0
 \end{pmatrix},\qquad
 U=\begin{pmatrix}0&a&w\\-a&0&0\\-\bar w&0&0\end{pmatrix},
\]
the form of \(p\) is preserved by \(\dot p=[p,U]\), since the last diagonal entry and trace remain zero. This accounts for the arbitrary long color at \(3\). Direct multiplication gives
\[
   \dot q=-2ab,\qquad
   \dot a+\mathrm i\dot b=2\mathrm i qa+w\bar v,\qquad
   \dot w=\mathrm i q w-a v,\qquad
   \dot v=\mathrm i b w .                                      \tag{RT3}
\]
Start with \(q=0,\ a=b=w=1,\ v=1+\mathrm i\). Both real functions \(a,b\) are nonconstant. Finite geodesic matrix coefficients would give finite sums for all momentum entries since the body momentum is the inverse adjoint translate of the fixed spatial momentum.

Let \(A,B>0\) be the largest frequencies in \(a,b\), and \(W\) the largest frequency in \(w\). By conjugating the entire solution if necessary assume \(W\ge0\), changing signs of \(b,q\) as appropriate. Use subscripts for Fourier coefficients. The first and last equations force the largest frequencies of \(q,v\) to be \(A+B,B+W\), respectively, with
\[
             q_{A+B}=\frac{2\mathrm i\,a_A b_B}{A+B},
             \qquad v_{B+W}=\frac{b_B w_W}{B+W}.
\]
The coefficient at \(A+B+W\) in the equation for \(w\) must vanish. After division by the nonzero \(a_A b_B w_W\), it is \(-2/(A+B)-1/(B+W)\), strictly negative. This contradiction excludes the last pattern and proves RC.

## RT9. Scope of the classical tests

For several simple factors the maximal torus forces all off-Cartan interactions between distinct factors to vanish, since their root characters differ. The tests apply on each factor by zeroing all other momenta. Combine the chains one refinement at a time, retaining the full common Cartan until the end to accommodate its arbitrary cross terms. The minimum is then the full manifold dimension if all tests pass, and infinity if any fails. The arguments use fixed positive mixed gaps and exact observation laws, with no quantitative margin asserted near a collision of colors.

## RT10. Full flags and arbitrary torus quotients

The same tests decide finite placement for the induced metrics on \(G/T'\), for **any closed connected subtorus** of the chosen maximal torus, including that torus itself. Use the coefficient hypotheses of RT1 and types \(A,B,C,D,E\). Allow further finite free isometric quotients. The sharp finite answer under the rank hypothesis is \(\dim G-\dim T'\). This classifies every \(G\)-invariant metric on the full flag in those types, since the invariant cometric is diagonal on the inequivalent root planes. The upper bound follows from [LC §6.1](Lie2.md) as the subgroup chain terminates at the maximal torus.

For necessity, by [SR](sumrank.md) lift finitely many gradient expressions of full joint rank somewhere from the measured space to \(G/T'\) and take a basis of the span of all left translates. As in [CG](review-triaxial.md) the span is finite by finite spectral support and isometric left translations. Its evaluation map \(F\) is equivariant and immersive everywhere. Its coordinates restrict to trigonometric sums on every geodesic on \(G/T'\), since left translation followed by projection through a possible finite isometric quotient takes geodesics to geodesics.

Suppose an obstruction geodesic upstairs through the identity has initial momentum perpendicular to the maximal Cartan and stays in a compact subgroup \(H\) whose Lie algebra intersects that Cartan trivially. Its projection is a geodesic by horizontal conservation. The map \(h\mapsto F(hT')\) on \(H\) is immersive by equivariance and the infinitesimal intersection condition. Thus [FL](review-triaxial.md) on \(H\) or a finite compact cover forces all matrix coefficients of the original path to be trigonometric sums, the same contradiction as upstairs.

* The type-\(A\) skew blocks are orthogonal to the diagonal Cartan. The \(D_4,B_2,B_3\) skew blocks split each Cartan rotation's two coordinates into different blocks, so are also orthogonal. In the second \(C_3\) pattern the unitary subgroup over \(\operatorname{span}(1,J)\) has diagonal entries along \(J\), orthogonal to the \(I\)-Cartan.
* In the first \(C_3\) pattern take the rank-two test subgroup of the compressed \(Sp(2)\) times the entire other \(Sp(1)\), in the basis \(1,u,v\) of RT8. The test subgroup is orthogonal to the compressed \(I\)-Cartan by the skew \(B_2\) calculation with the Cartans identified under the root isomorphism. The momentum lives only in that test subalgebra. Projection of the original Cartan onto the compressed \(Sp(2)\) is contained in its \(I\)-Cartan, so the momentum is horizontal. The path stays in the indicated product since the other gradient component may be arbitrary in the second ideal. Any original Cartan element in this product must commute with the \(2,3\) swap. Its last two entries therefore agree, so its entries on \(u,v\) also agree. Vanishing of the compressed Cartan part then forces the entire element to vanish.

The groups used here are compact or images of compact finite covers. Changing the Cartan completion could affect the metric on a proper subtorus quotient, but it leaves these paths unchanged. Their Cartan momenta vanish identically by conservation, so the two Hamiltonian vector fields coincide along them. This proves the extension.
