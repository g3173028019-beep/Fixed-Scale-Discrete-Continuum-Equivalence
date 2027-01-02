# Sharp reversible branching beyond multiplicity-free towers

Use [the orthogonal criterion RO](reversible.md), with its all-order reversible comparison, compact positive time interval and fixed positive site spacing. The upper bounds give commuting positive semidefinite steps and the complete norm cutoff for every complete finite band. They are sharp when the measured gradient algebra has differential rank \(d\) somewhere, including for sufficiently high complete bands. Further finite free isometric quotients are allowed under the corresponding rank hypothesis downstairs.

## 1. Exact accounting with active roots

At any intermediate stage of the two-sided decomposition in RO, leave some final representation factors unresolved. Let \(r\) be the rank of the lattice of the occurring label lists, \(c_j\) the local ranks of the equal-degree ratios at the already resolved transitions and fixed-vector factors, and \(b_i'\) the numbers of active positive roots of the unresolved irreducible factors. Then
\[
                    r+\sum_j c_j+\sum_i b_i'=d .                \tag{CH1}
\]
This formula refers to the actual occurring labels, including any terminal fixed-vector constraints.

The inequality \(\le\) follows exactly as in (RO1) with Weyl dimension factors left at these last nodes. More explicitly, choose a finite independent family of lists spanning all the degrees and a maximal family of independent ratios at each transition. Ratios can be supported on separate variables by using identical nonzero factors at the other nodes. Clear a common denominator via multiplication of the highest functions. In degrees obtained from \(n\) copies of that common degree and \(n\) to \(2n\) copies of each independent degree, one gets \(\gg n^r\) distinct lists and \(\gg n^{\sum c_j}\) independent vectors per list before the unresolved factors. Each active positive coroot pairs positively with at least one of the independent degrees, by dominance and spanning. Thus the unresolved dimensions contribute \(\gg n^{\sum b_i'}\) by the Weyl formula. All these types fit in a normal Casimir window \(O(n^2)\). Weyl counting gives the claim.

Conversely, use the ratio slice argument of [JN1](review-normal.md) at each local transition. For a fixed pair of occurring labels, restriction at \(c_j\) negative-root parameters is injective and polynomial of degree \(O(n)\) when the top norm is \(O(n)\). For clarity, at each transition choose a point where a maximal ratio tuple has full rank and where one designated representative of every occurring pair is nonzero. There are countably many pairs, so Baire and analyticity suffice. Every ratio to that representative is locally constant on connected fibers of the maximal tuple by the differential rank property. The slice is transverse to these fibers. Vanishing on the slice gives vanishing on a neighborhood and hence everywhere. Each local multiplicity is therefore \(O((1+n)^{c_j})\). All lists over the top window have size \(O(n)\), there are \(O((1+n)^r)\) of them, and each unresolved factor costs \(O((1+n)^{b_i'})\). The normal Weyl lower bound proves equality.

For a refinement resolving one unrestricted parent into one or several children, the local ratio rank added at this step is precisely the loss of active-root count minus the gain in list rank. This is a counting device, and does not by itself orthogonalize a space of ratio rank greater than one.

## 2. The compact exceptional symmetric space \(E_6/F_4\)

**Theorem EIV.** On the compact simply connected symmetric space \(E_6/F_4\) of dimension \(26\), with any normal scale, the sharp reversible minimum is **27** under the rank hypothesis. There are two consecutive branching steps with unbounded multiplicities. Both admit orthogonal order labels.

Take the compact simply connected \(E_6\). On the unconstrained side use
\[
          E_6\supset F_4\supset\operatorname{Spin}(9)
                \supset\operatorname{Spin}(8)\supset\cdots
\]
and continue along the ordinary orthogonal chain to a circle and then the trivial group. On the other side use just the \(F_4\)-fixed space. The small tensor and restriction data used below are recorded in [Slansky, Tables 44–47](https://math.soimeme.org/~arunram/Teaching/RepThy2008/slansky.pdf#page=107). We give the counts to avoid relying on a multiplicity-free assertion.

The minuscule \(27\) and its dual have independent fundamental highest weights at the two long-arm endpoints. They each have an \(F_4\)-fixed vector. Their remaining \(26\) dimensions are the first nontrivial \(F_4\)-type, since the restriction is nontrivial and \(F_4\) has no smaller nontrivial type. The inactive \(E_6\) subdiagram after removing the two endpoints is \(D_4\), so at least \(36-12=24\) positive roots are active. Consequently (CH1) uses all \(26\) dimensions before resolving the free top representation. The top rank is exactly two, and the fixed-vector factor has ratio rank zero, hence is a line whenever nonzero.

The Cartan product of \(27\) and its dual has dimension \(650\) by the Weyl formula. It has a fixed vector by the graded highest-function multiplication in (CH1). Indeed its degree is the sum of the two occurring degrees. The entire tensor product is \(1+78+650\), since it contains the scalar and adjoint representations and the dimensions add. The adjoint restricts to \(52+26\), by the subalgebra and the nontrivial complementary \(26\)-dimensional module. The latter is nontrivial because if it commuted with the subalgebra the latter would be an ideal. Using \(26\otimes26=1+26+52+273+324\), subtraction gives
\[
                         650|_{F_4}=1+2\cdot26+273+324.
\]
In particular the first free-side transition has ratio rank at least one: two linearly independent highest functions of one pair give a nonconstant ratio. Its child labels include independent \(26,273\) differences at fixed parent. These are the two short-side fundamental nodes \(\omega_4,\omega_3\); removing them leaves \(A_2\). Thus \(24-3=21\) or more positive roots of \(F_4\) are active. The count is already \(2+2+1+21=26\), making the first transition rank exactly one and the list rank four.

Now use the restrictions of \(26\) and \(273\) to \(\operatorname{Spin}(9)\):
\[
              26=1+9+16,\qquad 273=9+16+36+84+128 .
\]
The first row supplies the two independent child differences \(\omega_1,\omega_4\) of \(B_4\). The second row adds \(\omega_2-\omega_1,\omega_3-\omega_1\), since \(36=\bigwedge^2 9\) and \(84=\bigwedge^3 9\). One can keep the preceding list fixed in each row. All four new coordinates are available and all sixteen positive roots are active. The new rank is eight, since the child has rank four. Equation (CH1) now gives the second transition ratio rank \(26-8-16-1=1\). The remaining orthogonal restrictions are multiplicity-free by [the usual branching rules](https://arxiv.org/pdf/math/0211289). Both rank-one transitions have unbounded multiplicity by taking powers of a nonconstant ratio with a common denominator. Applying RO proves the theorem.

The same count gives the sharp **\(d+1\)** upper and, under full differential rank, the sharp minimum for any other metric on this space whose Laplacian is diagonal on this full chain of blocks, provided finite bands consist of finite representative sums. In particular one may use the same label proof whenever an elliptic quadratic combination of the corresponding chain operators gives that Laplacian for the normalized homogeneous measure.


## 3. Three summands and the exceptional Wallach manifold

Here is a useful obstruction that does not require a formula in octonions. Suppose \(G/H\) is compact with an invariant inner product on the group algebra and an orthogonal \(H\)-module decomposition
\[
                \mathfrak g=\mathfrak h\oplus
                      \mathfrak m_1\oplus\mathfrak m_2\oplus\mathfrak m_3
\]
such that brackets of two different summands land in the third, with some such bracket nonzero. Take a cometric of positive scalar weights \(a_i\) on these summands.

**Lemma WT.** If all three weights are distinct, no finite reversible placement is possible at full differential rank. The same obstruction holds under the concentrated directed assumptions of [SR](sumrank.md).

Maximize \(\langle [v_1,v_2],v_3\rangle\) on the product of the three unit spheres. Its maximum \(\kappa\) is strictly positive. At a maximizing triple, varying one component at a time gives
\[
                     [v_1,v_2]=\kappa v_3
\]
and both cyclic identities by invariance of the inner product. Hence the horizontal Euler equation \(\dot p=[p,Ap]\) on these three axes is the ordinary Euler top with common bracket factor \(\kappa\). To justify using it, extend the cometric by any positive invariant vertical form on \(\mathfrak h\). The left-invariant metric is right \(H\)-invariant, and the horizontal geodesic lift projects to the specified metric. These three axes remain horizontal by their bracket relations. With \(a_1<a_2<a_3\), take \(u=a_2-a_1,\ v=a_3-a_2\). The three momentum coefficients
\[
     \sqrt{v/(u+v)}\,\operatorname{sech}(\kappa\sqrt{uv}\,t),\quad
     -\tanh(\kappa\sqrt{uv}\,t),\quad
     \sqrt{u/(u+v)}\,\operatorname{sech}(\kappa\sqrt{uv}\,t)
\]
solve these equations. The norm of the middle component is a continuous function of the downstairs cotangent state, by \(H\)-invariance, and cannot recur. But [the finite-rank geodesic theorem](sumrank.md) forces recurrence, as in [FLG §4](review-sumrank.md). Explicitly, translates of a full-rank tuple give an equivariant immersion whose image is a homogeneous orbit and whose fibers form a finite cover. The trigonometric geodesic signal factors through the closure torus of its phases. Pulling the finite cover back gives on each connected component a finite covering torus, on which the phase line lifts and recurs together with its velocity. The induced state on \(G/H\) recurs as well. This contradiction proves WT, also after a finite free isometric quotient by lifting the original tuple first.

**Theorem W24.** On \(F_4/\operatorname{Spin}(8)\) an arbitrary invariant cometric is determined by three positive scalar weights. The reversible minimum is **25 if any two coincide and infinite otherwise**, under the stated measurement hypothesis. The corresponding concentrated directed minima are \(24\) and infinity.

Indeed the long roots \(\pm e_i\pm e_j\) of \(F_4\) form \(D_4\). The short roots split into the three weight sets
\[
 \{\pm e_i\},\qquad
 \left\{\tfrac12(\pm e_1\pm e_2\pm e_3\pm e_4)\right\}_{\text{even minus}},
 \qquad
 \left\{\tfrac12(\pm e_1\pm e_2\pm e_3\pm e_4)\right\}_{\text{odd minus}}.
\]
Each is one \(D_4\)-Weyl orbit of multiplicity-one root spaces and gives an irreducible module. The three sets represent the three different nonzero cosets of the \(D_4\) root lattice in its weight lattice. They therefore give inequivalent modules with the mixed bracket condition of WT, and a nonzero mixed bracket follows by taking short roots from different sets whose sum is another root. The scalar description follows by invariant orthogonal decomposition. Each individual set with the long roots generates \(B_4\), giving a subgroup \(\operatorname{Spin}(9)\) over the common \(\operatorname{Spin}(8)\). The three choices are equivalent under Weyl transformations preserving the long roots: short coordinate reflections interchange the two half-spin sets, and reflection in a half-sum exchanges the vector set with a half-spin set. These are also the usual triality summands in the [compact \(F_4\) bracket construction](https://arxiv.org/abs/0910.1828).

If two weights coincide, write the cometric on the three summands as the common multiple of the \(F_4\) form plus a correction on the exceptional summand. On the quotient the Laplacian is the common multiple of the full Casimir plus the difference coefficient times the corresponding \(\operatorname{Spin}(9)\) Casimir acting on the right. Indeed on right \(\operatorname{Spin}(8)\)-invariant functions the vertical derivatives vanish in the energy form. Integrating the remaining derivatives gives exactly this cometric and the invariant volume. The coefficient of the second summand need not be positive by itself.

The top \(F_4\)-labels with \(\operatorname{Spin}(8)\)-fixed vectors include \(26\) with multiplicity at least two and \(273\) with multiplicity at least one: in the restrictions of §2 the \(9\) contains a fixed line for \(\operatorname{Spin}(8)\), and \(26\) has another trivial summand. Hence before resolving the free top the bound \(2+1+21=24\) is saturated, by (CH1). All the top labels are supported on the two short-side nodes, and the fixed-vector ratio rank equals one. Resolve this fixed side through the subgroup \(\operatorname{Spin}(9)\) just selected. Every new factor has ratio rank at most one since together with any added list rank they replace that one unit. The free side restricts first to \(\operatorname{Spin}(9)\). Its rank-one bound from §2 is valid on the whole two-node face: the occurring labels there include both fundamental endpoints, and hence by the graded multiplication property include every nonnegative sum of them. Continue by orthogonal restrictions. This proves the reversible bound by RO, and the sharp directed result follows from [JC](normal.md). For three distinct weights apply WT.

The same repeated-weight classification holds for the smaller Wallach spaces \(Sp(3)/Sp(1)^3\) and \(SU(3)/T^2\), with sharp reversible minima **13** and **7**, respectively. Their off-diagonal quaternionic or complex block pairs give precisely the three irreducible summands. Mixed brackets are nonzero and land in the third by matrix multiplication. The subgroup combining the exceptional pair gives the Casimir correction when two weights coincide. On the quaternionic space use \(Sp(3)\) restricted to \(Sp(2)\times Sp(1)\) on both sides and then the multiplicity-free two-factor splitting of \(Sp(2)\); on the complex space use the unitary chains. The required bounds are those of [RO §4](reversible.md).


## 4. Three-frame restrictions in arbitrarily high rank

The first unrestricted \(3+2\) unitary split need not stay an obstacle if the experiment is on a quotient. In fact the selection of the **trivial** type on a large block changes the transverse count for every rank.

**Theorem ST3.** Restrict \(U(N)\) to \(U(N-3)\times U(3)\), or \(SO(N)\) to \(SO(N-3)\times SO(3)\). Among pairs of types with trivial first child, the local highest-function ratio rank is at most one. For the unitary case take \(N\ge5\); for the orthogonal case take \(N\ge7\). The resulting reversible models are sharp in the following cases.

* On the complex and real three-frame spaces the available dimensions are respectively \(6N-8\) and \(3N-5\) including the extra reversible coordinate.
* For normal metrics one can divide further by **any** closed subgroup \(K\) of the terminal \(U(3)\) or \(SO(3)\). The available dimension drops by \(\dim K\). These include the four-block complex flags of sizes \((N-3,1,1,1)\).
* For other metrics the same conclusion holds when the operator diagonalizes on this chain, with the indicated terminal refinement. In particular on real three-frames with a scalar horizontal cometric and arbitrary left-invariant vertical form on \(SO(3)\), the sharp minimum is \(3N-5\) precisely when two vertical principal values coincide, and is infinite otherwise.

As throughout, the lower and impossibility claims assume full measured differential rank somewhere.

**Unitary count.** First take \(U(N)/U(N-3)\), of dimension \(6N-9\). Leave the unrestricted side unresolved. On the fixed-vector side split off the last three coordinates. For \(j=1,2,3\) the \(j\)-th exterior power of the defining module and its dual have nonzero fixed vectors, namely the exterior powers of the last three coordinates and their duals. When \(N\ge6\) their highest weights give six independent parent directions. The active positive roots include every difference of two coordinates except for pairs internal to the central \(N-6\) slots. Thus at least \(6N-21\) roots are active. For \(N=5\) these same weights span rank five and activate all ten positive roots.

In each case the child \(U(3)\) has all three positive roots active. Moreover at fixed parent there are two independent **differences** of child weights. For the adjoint representation of traceless matrices the first-block invariants contain both a scalar and the adjoint of \(U(3)\), giving difference \((1,0,-1)\). For the kernel of contraction
\[
                   \bigwedge^2 V\otimes V^*\longrightarrow V,
                   \qquad V=\mathbb C^N,
\]
they contain the type of highest weight \((1,1,-1)\) and also the defining type \((1,0,0)\) of \(U(3)\). Indeed the former is the kernel using only the last three coordinates. The latter arises by canceling the contractions of two equivariant copies of the defining type, one using only those three coordinates and one using the invariant tensor of the first block. The kernel upstairs is irreducible: the Cartan highest weight \((1,1,0,\ldots,0,-1)\) has dimension \(N\binom N2-N\) by the Weyl formula, exactly the kernel dimension, and its highest tensor has zero contraction. The second child difference \((0,1,-1)\) is independent of the first.

The dimensions already charged by these list ranks and unresolved roots total
\[
         (6+2)+(6N-21)+3=6N-10
\]
for \(N\ge6\), and \((5+2)+10+3=20\) for \(N=5\). Exactly one unit at most remains in each case. This proves the ratio bound by (CH1); no Pieri assumption on the large block was used. Resolve the free side and the \(U(3)\)-factor by the ordinary unitary chains. This gives the stated frame bound by RO.

**Orthogonal count.** Use the dimension \(3N-6\) of \(SO(N)/SO(N-3)\). The first three exterior powers of the defining representation are irreducible for \(N\ge7\) and supply three independent parent weights \((1,0,\ldots),(1,1,0,\ldots),(1,1,1,0,\ldots)\). All positive roots except possibly those on the last \(\lfloor N/2\rfloor-3\) coordinates are active. In types \(B,D\) this counts at least \(3(N-4)\), by subtracting the positive-root count for \(SO(N-6)\) from that for \(SO(N)\). The \(SO(3)\) child of the defining representation activates its positive root. The traceless symmetric square at fixed parent has among its first-block invariants a scalar from the relative block traces and the traceless symmetric square of the last three coordinates. This supplies one additional independent child direction. The total charged is at least
\[
                      (3+1)+3(N-4)+1=3N-7 .
\]
Again at most one unit remains. Resolve both remaining orthogonal factors by their ordinary chains.

**Terminal quotients.** Taking further invariants cannot increase the original local ratio ranks. For a connected terminal subgroup of \(SO(3)\), the possibilities are the identity, a circle or the full group, all handled by ordinary chains. For \(U(3)\), consider the action of \(K^0\) on \(\mathbb C^3\).

* In the reducible case choose a preserved orthogonal splitting of type \(2+1\). If the action on the plane is irreducible its semisimple part contains the standard \(SU(2)\) there: a proper subalgebra of \(\mathfrak{su}(2)\) has dimension at most one, and a torus acts reducibly. Thus retaining the trivial semisimple type and the compatible central characters gives the invariants in the \(2+1\) chain. For three lines choose the torus chain and retain the characters trivial on \(K^0\).
* In the irreducible case the center is scalar and the effective semisimple algebra is simple, since three is prime and an irreducible of a product is a tensor product. In \(\mathfrak{su}(3)\) its rank is at most two. The rank-two simple possibilities of dimension at most eight give only \(\mathfrak{su}(3)\), by the rank-two root systems. The rank-one alternative is the irreducible three-dimensional \(SU(2)\)-type, conjugate to the real \(SO(3)\) inside \(U(3)\). For \(\mathfrak{su}(3)\) only determinant characters survive. For the \(SO(3)\) case the terminal fixed-vector space is multiplicity-free. Indeed \(U(3)/O(3)\) is a compact symmetric pair, or use the following elementary argument. Every \(g\in U(3)\) is \(o_1 a o_2\) with real orthogonal \(o_i\) and diagonal unitary \(a\), by simultaneous real orthogonal diagonalization of the commuting real and imaginary parts of \(g^\top g\). Sign corrections on the diagonal make both \(o_i\) special orthogonal. Hence transposition preserves each \(SO(3)\)-double coset and reverses convolution of bi-invariant functions. That convolution is commutative, so every fixed-vector multiplicity is at most one by Peter–Weyl. Further central conditions simply discard labels.

Thus there is an allowed terminal branching at each connected subgroup. For a disconnected \(K\), lift to \(K^0\) first. The remaining finite group acts freely on the frame quotient by freeness of the original frame rotation, and descent applies. The normal metric Casimir and its restriction give the ordinary quotient heat by the energy identity. This proves the claimed upper dimensions with their drop by \(\dim K\).

**Axial decision for real frames.** The isotropy \(SO(N-3)\) of the frame space acts with fixed tangent exactly the vertical \(\mathfrak{so}(3)\). Its fixed frame component is the fiber \(SO(3)\) at the chosen three-plane, hence totally geodesic. A triaxial vertical metric has the nonrecurrent Euler trajectory of WT on the fiber itself, impossible by the same recurrence test. Conversely a scalar horizontal cometric and an axial vertical cometric give a multiple of the full Casimir plus a correction by the terminal \(SO(3)\) Casimir and the square of a single axial generator. This is diagonal in the displayed chain using that last axis. The quadratic form is positive on the quotient by hypothesis, even if the correction coefficients have either sign. Thus the sharp comparison follows.

The theorem deliberately uses a constrained split. It does not turn the unrestricted \(U(5)\to U(3)\times U(2)\) multiplicities into rank-one layers.


## 5. All invariant metrics on the real three-frame manifolds

One can remove the horizontal-scale restriction in §4. Write \(m=N-3\), \(N\ge7\), and identify the three-frame manifold with
\[
                         X=SO(N)/SO(m).
\]
At the standard frame, the cotangent space has a vertical component \(\mathfrak{so}(3)\cong\mathbb R^3\) with axial momentum \(y\) and \(m\) horizontal rows \(h_\nu\in\mathbb R^3\). Use \(-\frac12\operatorname{tr}\) on skew matrices, so that each matrix unit difference has length one. Every invariant cometric takes the form
\[
                      y^\top B y+\sum_{\nu=1}^m h_\nu^\top A h_\nu
                                                                \tag{CH2}
\]
for two arbitrary positive symmetric \(3\times3\) matrices. Indeed the isotropy acts trivially on the first component and by the standard real representation on the row index. There is no intertwiner from that representation to the trivial one, and its commuting algebra consists of real scalars. Simultaneous oriented changes of the three frame axes act identically on \(y\) and on the rows.

**Theorem ST.** Both the existence of a finite reversible placement and the existence of a finite concentrated directed placement are equivalent to the following test.

1. \(A\) and \(B\) commute.
2. In simultaneous principal axes, give the complete graph on \(0,1,2,3\) colors \(a_i=A_{ii}\) on \(0i\), and \(b_k=B_{kk}\) on \(ij\) for \(\{i,j,k\}=\{1,2,3\}\). There is no rainbow triangle and no bicolored path of four vertices with all complementary edges in the other color.

On this locus the sharp reversible and directed dimensions are \(3N-5\) and \(3N-6\), respectively. Off it both are infinite, under the full differential-rank hypothesis. Further finite free isometric quotients are allowed. The test is independent of the choice of simultaneous eigenbasis since the multiset of paired eigenvalues is intrinsic.

### 5.1. A totally geodesic four-coordinate group forces commutation

Fix the first three frame axes and one external axis. Rotate the remaining \(m-1\) external axes. The fixed component consists of three-frames in the selected four-space, since there are no fixed vectors on the omitted coordinates. It is totally geodesic for every invariant metric by uniqueness of geodesics, and is the group \(SO(4)\) with a left-invariant metric. The two blocks of its cometric are exactly \(B,A\) in (CH2), with one horizontal row \(h\). The cometric restricts without a Schur correction because the omitted rows are orthogonal.

Under either finite placement, the geodesic theorem and transitivity give an equivariant immersive tuple on \(X\), as in WT. Restriction to this totally geodesic component and pullback to \(SU(2)\times SU(2)\) give an equivariant immersion there with trigonometric geodesic signals. The [finite-stabilizer lifting argument FL](review-triaxial.md) implies that both quaternion coordinates are trigonometric along every geodesic. Thus [CP](couplings.md), including its necessity argument via CP9, applies to this two-spin metric.

For explicit conventions let \(V_i\) rotate the two internal axes complementary to \(i\), cyclically oriented so \([V_1,V_2]=V_3\), and let \(H_i\) be the skew rotation from the external axis towards the \(i\)-th frame axis. Then \([V_i,H_j]=\sum_k\epsilon_{ijk}H_k\)
and \([H_i,H_j]=\sum_k\epsilon_{ijk}V_k\). Thus \((V_i\pm H_i)/2\) form two commuting standard triples. In the two dual spin variables proportional to \(y+h\) and \(y-h\), ignoring one common normalization, both diagonal blocks are \(D=A+B\) and the coupling is the **symmetric** matrix \(C=B-A\).

We spell out why CP implies \([D,C]=0\). If \(D\) is scalar there is nothing to check. Otherwise its repeated eigenvalue singles out a common axis line in these coordinates. For rank at most one, the CP weak coupling has both image and coimage in that line, so commutes with \(D\). In the strong case the independent oriented rotations putting the pair into CP3 take the respective simple eigenlines to the same axis. In those aligned frames the coupling is \(tI+\alpha zz^\top\), which carries the axis to the axis or zero and the perpendicular plane into the perpendicular plane. Returning to the original frames still preserves the original common line and plane. Hence \([D,C]=0\), giving \([A,B]=0\). A simultaneous orthonormal basis can be taken positively oriented.

### 5.2. Four vertices, and sharpness in every allowed tree

In these axes the \(SO(4)\) cometric is diagonal in the six coordinate rotation planes with exactly the colors of ST. A rainbow triangle gives a triaxial top on the indicated three axes. For a bicolored path the three-dimensional self-dual skew ideal sees the three averaged opposite-edge colors \(a,b,(a+b)/2\), as in [LT §2](Lie.md). The other ideal commutes with it. These three values are distinct, and the Euler motion inside that ideal is a triaxial top. Each forbidden pattern yields a nonrecurrent geodesic of the group metric, also after projection to the three-frame manifold since the selected group is itself embedded there. This proves necessity.

Conversely the two tests give a rooted hierarchy on the four vertices by LT §3. Vertex zero represents the entire external coordinate block. For each internal cluster use the quadratic Casimir of the orthogonal group on its coordinates with coefficient the node color minus its parent's color, the outer parent color being zero. On the frame quotient terms internal to the external block have zero energy form. Every remaining coordinate pair has telescoping coefficient equal to its edge color, giving exactly (CH2). Thus a chain which resolves this hierarchy diagonalizes the required Laplacian; the energy identity uses the invariant volume. Use the ordinary orthogonal chain on the free side. There are only three types of restrictions on the other side after refining the hierarchy to a binary tree.

* A root split separating vertex zero uses precisely the three-frame split of ST3. The remaining three internal vertices are resolved inside \(SO(3)\) by the appropriate axial subgroup.
* A root split removing one internal vertex is the multiplicity-free \(SO(N)\to SO(N-1)\) step. Further splitting off individual internal axes is ordinary orthogonal branching. If instead the two remaining internal axes form a pair, use \(SO(n)\to SO(n-2)\times SO(2)\), \(n=N-1\), with trivial first child. This is multiplicity-free on the indicated labels. Indeed \(SO(n)/SO(n-2)\) has dimension \(2n-3\), while the first two exterior powers give two independent parent labels and \(2(n-3)\) active roots, and the defining type has the two opposite \(SO(2)\) weights. These already use \(2+2(n-3)+1=2n-3\) dimensions in (CH1).
* The balanced split has children \(\{0,i\}\) and \(\{j,k\}\). Use \(SO(N)\to SO(N-2)\times SO(2)\), with the first child required to have an \(SO(N-3)\)-fixed vector. Its allowed types are ordinary spherical harmonics on \(S^{N-3}\), with degree \(l\), one fixed vector per degree. The defining representation supplies \((l,\text{circle weight})=(1,0),(0,1),(0,-1)\) at a single parent. The three independent original parent labels, the two added differences and \(3(N-4)\) active roots use \(3+2+3(N-4)=3N-7\) dimensions. Thus the transverse rank is at most one by (CH1). The remaining spherical fixed spaces are lines.

In each case RO supplies the reversible model at \(d+1\) with \(d=3N-6\). The same orthogonal labels give the directed model at \(d\) by [spectral locality](realization.md). The rank lower bounds finish ST.


## 6. Symplectic chains with bounded row support

For \(Sp(n)\), write a highest weight as an ordinary partition \(\lambda_1\ge\cdots\ge\lambda_n\ge0\). The following rank criterion makes no assumption that a hidden multiplicity-space action is unitary. It uses only dimensions.

**Proposition SY.** In the step \(Sp(n)\to Sp(n-1)\times Sp(1)\), suppose the occurring parents have at most three nonzero rows. Then the local ratio rank is at most one. All further restrictions of the same kind retain the bound.

Indeed, in the [Wallach–Yacobi rule, as given by Yacobi, Theorem 3.1 and Corollary 3.3](https://arxiv.org/pdf/0907.3247#page=8), a contributing \(Sp(n-1)\)-partition \(\mu\) satisfies \(\lambda_i\ge\mu_i\ge\lambda_{i+2}\), appending a zero to \(\lambda\). The corresponding multiplicity as a module for the last \(Sp(1)\) is a tensor product of spins. Sort the combined entries of \(\lambda,\mu\) and the extra zero in decreasing order, pair consecutive entries, and use their differences as the spin degrees. At most six entries are positive here, hence at most three nontrivial spins occur. The multiplicity of a prescribed final spin in their tensor product is \(O(1+|\lambda|)\), since one intermediate Clebsch–Gordan degree specifies a line and has this many possibilities. Two independent local ratios would give quadratic growth in one linear family of parent degrees by the common-denominator argument, a contradiction. The first interlacing inequality preserves the row bound. This proves SY. The proof deliberately does not orthogonalize the auxiliary tensor factors of the branching rule.

**Theorem SY4.** The normal quaternionic Grassmannian of two-planes in \(\mathbb H^4\),
\[
                     Sp(4)/(Sp(2)\times Sp(2)),
\]
has sharp reversible minimum **17** under the stated rank hypothesis. Its first free-side parent can have four rows.

To see this, let \(\omega_j\) denote the fundamental weight at node \(j\) of \(C_n\). The second and fourth primitive exterior powers for \(Sp(4)\), of highest weights \(\omega_2,\omega_4\), both have a nonzero \(Sp(2)\times Sp(2)\)-fixed vector. In degree two the two independent block symplectic bivectors give one primitive linear combination. In degree four their three quadratic products are independent, and contraction takes them to the span of the two bivectors, leaving a nonzero kernel. The primitive exterior power description follows from symplectic contraction: the top exterior vector is killed by contraction, and its Weyl dimension \(\binom{2n}j-\binom{2n}{j-2}\) is the kernel dimension for \(j\le n\). For the latter, contraction is surjective since its adjoint, wedging with the symplectic bivector, is injective below the middle degree by the usual exterior algebra commutator \([\text{contraction},\text{wedging}]=(n-\text{degree})I\).

These two independent labels activate all positive roots of \(C_4\) except the two isolated simple roots 1 and 3. Thus \(2+14=16\) already exhausts the quotient dimension in (CH1). The terminal fixed-vector spaces are lines. On the free side restrict to \(Sp(3)\times Sp(1)\). The exterior formulas give
\[
\begin{array}{c|l}
 \omega_2 & (\omega_2,0),\quad(\omega_1,1),\quad(0,0)\\
 \omega_4 & (\omega_3,1),\quad(\omega_2,0).
\end{array}
\]
Here the first column uses \(C_4\) notation and the child column \(C_3\) with an integer \(Sp(1)\) degree. For example the second row follows by expanding the exterior fourth power of \(6+2\) and subtracting its exterior second power. The displayed rows give three independent child differences, and all ten positive child roots are active. Thus at most \(16-(2+3+10)=1\) transverse coordinate remains at this step. Continue by SY and the circle chains. RO proves the claim.

The three-row bound cannot be used indiscriminately on the group \(Sp(4)\). In the unrestricted split take parent partition \(n(7,5,3,1)\) and child \(n(6,4,2)\). They satisfy the double interlacing rule and all four spin degrees in that rule equal \(n\). At final spin zero the multiplicity is only linear, but at final spin \(2n\) it is quadratic: pair the four spins first two and last two, and choose both intermediate degrees among the even integers from \(n\) through \(2n\). Their sum is at least \(2n\) and their difference at most \(2n\). Each admissible pair contributes once. Therefore the slice rank is at least two by the local polynomial upper count from §1. This is a limitation of this particular chain argument on the full group.
