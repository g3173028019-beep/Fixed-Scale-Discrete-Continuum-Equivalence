# When a separated comparison can be put on a full lattice

## 1. What the upgrade asks of the old model

Use a fixed smooth heat step \(K\) and all strictly positive-gap observations on the entire finite band \(V\), identified by a unital isometry with bounded real probes \(g_f\) on sites \(X\). In the stationary probability coordinates let \(U\) be the reached isometry. The only identities needed below are
\[
                 PU=UK,\qquad PM_{g_f}U=UKM_f
                                  \quad(f\in V).
 \tag{GF1}
\]
The reached space is invariant under the indicated multipliers. The old reversible stochastic \(P\) has the requested entire cutoff on \([\beta,1]\), with \(0<\beta<1\). The desired new system occupies all of \(a\mathbb Z^n\), with that same positive \(a\), finite jump radius allowed to change, and every loop and nearest-neighbor transition strictly positive. We keep the time and the cutoff unless explicitly discussing a later-time construction.

There are two distinct questions. Allowing new edges across previously distant graph regions can be essential even at the true minimum dimension. If operations are restricted to bounded-size fibers and bounded powers of the old support graph, a four-dimensional example in §5 rules out a universal upgrade. In contrast the exact change to the mean motion in §4 upgrades this very example at its original time, even with the original site masses, probes and reached isometry.

## 2. Placing bounded cells on the whole lattice

Call a family of cells a partition of \(X\) into nonempty sets of uniformly bounded finite cardinality. A sufficient geometric input is a surjective address map \(c\) from the cells to \(\mathbb Z^n\) with bounded fibers and bounded differences across old edges. Multiple cells can be assigned the same address. No inverse graph bound is needed.

With these addresses the atoms already fit a separated integer lattice with bounded jumps. To fill all positions, split positive atoms at each address so the number there is exactly one constant \(M\), assigning each copy the old probe values and dividing the mass of its atom into the chosen positive parts. If \(I\) denotes copying functions, replace any transition \(P'\) on the old atoms by \(I P'I^*\). This averages the copies on input and duplicates on output. It is reversible stochastic, carries the old nonzero spectrum with the same multiplicities, and is zero on the orthogonal complement. Multiplication by copied probes commutes with copying. Thus (GF1), the cutoff and any positive semidefinite requirement survive.

Number the outcomes at each address by \(j=0,\ldots,M-1\) and send them to
\[
                     a(M c_1+j,c_2,\ldots,c_n).
\]
This is the whole lattice and has bounded jumps whenever the address differences are bounded. If all pairs at equal or neighboring addresses communicate before duplication, all nearest-neighbor lattice edges and loops are present. The construction can leave the original law unsplit when each address already has the same number of atoms. It uses bounded fibers within the designated dimension.

**A criterion allowing unbounded holes.** For \(n\ge2\) the address hypothesis holds if cell representatives are uniformly separated in \(\mathbb R^n\), the old edges between cells have bounded representative distance, and the representatives are coarsely dense on some full-dimensional solid cone. Here coarse density on a cone means that every point of that cone is within one fixed distance of a representative. No density is assumed elsewhere. One may also start with bounded local multiplicity in place of separation.

Indeed the cone contains a translate of the positive orthant after an invertible linear change. Use one such change, subtract the vertex of the translated orthant, take absolute values in all coordinates, and apply the following folds. In the first coordinate plane send \(re^{i\theta}\) to \(r e^{4i\theta}\), fixing zero. This maps the quadrant onto the whole plane. For each further positive coordinate use the plane of that coordinate and the first now unrestricted coordinate and double the polar angle there. This opens the remaining half-plane at every step. The composition sends the chosen orthant onto \(\mathbb R^n\) and is globally Lipschitz on the original space. For a fold of order \(l=2,4\) this follows from the chord inequality \(|\sin(l\theta)|\le l|\sin\theta|\) and the radial distance formula.

Moreover a ball of radius \(b\) has preimage contained in a bounded number of balls of radius \(C b\). For a polar fold choose the preimage of the target center whose angle is closest to that of the source point. The smaller angular distance is the output angular distance divided by \(l\), so the radial distance formula gives the bound even with the unused coordinates included. There are at most \(l\) choices of lifted center, or just one at zero radius in the folding plane. Signs and the initial linear map have the same bounded-cover property. Hence folded representatives have bounded multiplicity on every fixed-radius ball and are coarsely dense everywhere. Partition the output into sufficiently large half-open cubes to get the desired surjective integer addresses. For \(n=1\) coarse density on the entire line suffices.

## 3. Local changes that keep the entire observed action

For a site \(x\) write \(h_x=U^*(\mathbf1_x/\pi_x)\), where \(\pi_x\) is its stationary mass. With an observed real basis \(1,f_1,\ldots,f_m\) define its marked row by
\[
          r_x=(h_x,g_{f_1}(x)h_x,\ldots,g_{f_m}(x)h_x).
\]
Let \(\mathcal V=UV\). Say that a set is a positive clique if every ordered pair in it, including every loop, has a positive old transition. No common probability floor is part of this definition.

**Theorem GF.** Use the addresses of §2. Suppose every individual cell is a positive clique. For each desired pair of sites \(x,y\) lying in different cells at equal or neighboring addresses, require probability vectors \(\mu,\nu\) supported in the respective cells, with \(\mu_x>0,\nu_y>0\), satisfying
\[
                         \sum_z\mu_z r_z=\sum_z\nu_z r_z .
 \tag{GF2}
\]
Then there is a full nearest-neighbor realization in the same dimension at exactly the same time, keeping the complete cutoff. One may keep the entire old measured isometry and observe the same probes up to the copying of §2. The change to the old step before copying can have arbitrarily small operator norm. No uniform separation of hidden eigenvalues from the cutoff is needed.

If \(P\ge0\) and for each requested change the density \((\mu-\nu)/\pi\) belongs to the range of \(P^{1/2}\), the upgrade can also be taken positive semidefinite. It is enough that the old step be bounded below by a positive multiple of the projection onto cell means, and that the witnesses be the conditional probability vectors on their cells.

**Proof.** Enumerate the desired cross-cell pairs once, writing \(w_j=(\mu_j-\nu_j)/\pi\) for their real signed density vectors. Each has finite support and is orthogonal to
\[
               U\mathcal H+\sum_i M_{g_{f_i}}U\mathcal H
\]
by (GF2), where \(\mathcal H\) is the reached space. In particular \(w_j\perp1\). Put
\[
                    P'=P-\sum_j\epsilon_j\, w_j w_j^*,
 \tag{GF3}
\]
where the adjoint is taken in \(L^2(\pi)\). Take all \(\epsilon_j>0\) sufficiently small to have summable norm costs \(\epsilon_j\|w_j\|^2\) with arbitrarily small total. On an ordered pair \(z,z'\) the \(j\)-th change is \(-\epsilon_j w_j(z)w_j(z')\pi_{z'}\). Its negative entries occur only in a positive clique. Shrink each coefficient separately so those losses are at most \(2^{-j-1}P_{zz'}\) on its finite support, numbering from one. The requested cross entry strictly increases and no cross entry is decreased. Thus all loops and all requested transitions are positive, while new entries occur only over equal or neighboring addresses.

The step remains self-adjoint and fixes the constant, hence is reversible stochastic. Each vector in the measured-action equations is unchanged under the perturbation by orthogonality. The order \(P'\le P\) preserves the closed cutoff, since for every nonzero \(v\perp\mathcal V\),
\[
           \langle v,P'v\rangle\le\langle v,Pv\rangle
                                          <\beta\|v\|^2 .
\]
The strict inequality is pointwise on vectors, including when the supremum of these quotients is \(\beta\). If \(w_j=P^{1/2}u_j\), additionally impose \(\sum_j\epsilon_j\|u_j\|^2<1\), giving \(P'\ge0\). For the stated cell-mean condition one can instead use directly that all \(w_j\) lie in that projected space and make their total norm cost smaller than the positive lower bound there. Now apply §2. \(\square\)

The hypotheses are local finite-dimensional convex feasibility tests on the old extended rows. A single positive common marked average in each cell works for all its adjacent pairs. In particular it suffices that the conditional averages of \(Uh\) and \(M_{g_{f_i}}Uh\) at each cell be the same for all cells and each \(h\). Stationarity then identifies these common averages with \(\langle1,h\rangle\) and \(\langle f_i,h\rangle\), respectively. The criterion does not require the cells to represent independent old copies of the smooth space.

## 4. A single change of the mean motion

There is a convenient stronger version when the conditional constant channel is a reducing summand. Let \(J\) lift a function of the cell to the sites of that cell without changing its value. Write \(\mu\) for the cell masses and use \(J^*\) for conditional expectation. Assume
\[
       J^*Uh=\langle1,h\rangle\,1,\qquad
       J^*M_{g_f}Uh=\langle f,h\rangle\,1,\qquad
       P=JBJ^*+P_\perp,\quad P_\perp J=0 ,
 \tag{GF4}
\]
with \(B\) a reversible stochastic motion on cells. Suppose the following two bounds hold for some \(c>0,\ b<\beta\):
\[
        P(x,y)\ge c B(i,j)\pi_y/\mu_j\quad
          (x\in i,\ y\in j),\qquad B|_{1^\perp}\le b I .
 \tag{GF5}
\]
Retain the address condition in §2.

**Proposition GFM.** Replace \(B\) by \((1-\epsilon)B+\epsilon C\), where \(C\) is any reversible positive semidefinite stochastic motion on the cells with law \(\mu\), positive on every pair over equal and neighboring addresses and having bounded address jumps. Choose
\[
            0<\epsilon<\min\{c,(\beta-b)/(1-b)\}.
\]
Then (GF1) and the whole cutoff are preserved. If the input was positive semidefinite so is the output. The resulting transition fills the lattice as in §2. The hypothesis about holding probabilities from the old model is unnecessary.

**Proof.** The new site matrix is bounded below entrywise by \(J((c-\epsilon)B+\epsilon C)J^*\). It fixes constants and is unchanged on both input families of (GF1) because the mean projections in (GF4) are constant. The complement of the constants in the mean channel has new spectral upper bound \((1-\epsilon)b+\epsilon<\beta\). The orthogonal block is unchanged, so even accumulation at the endpoint there is harmless. Positivity in quadratic form follows from the orthogonal decomposition. To obtain \(C\), join every distinct cell pair at equal or sup-neighbor addresses. The degree has a finite bound \(D\) by bounded fibers. Give every such directed edge probability \((2D+2)^{-1}\min(1,\mu_j/\mu_i)\), using the remaining probability to hold. This is reversible with holding at least one half, hence positive semidefinite. \(\square\)

The change can be made simultaneously on a finite family or a compact positive-time interval whenever the same basis, \(B\), and uniform margins in (GF4)–(GF5) are available. In that case if the original steps commute on the hidden space, so do the new ones, since the mean motion is still common. None of these statements asserts a uniform positive floor on the newly added edges.

## 5. A four-dimensional example separating changes of edge set from bounded graph powers

**Bounded-power obstruction.** Let \(G\) be any support graph. Suppose a proposed full nearest-neighbor realization in dimension \(n\) maps to the old sites with fibers of size at most \(D\), and each of its support edges projects to endpoints of old graph distance at most \(J\). Then
\[
           (2\lfloor R/n\rfloor+1)^n
                \le |B_R^{\rm new}(\widetilde x)|
                \le D |B_{JR}^{G}(x)|,\qquad x=\operatorname{image}(\widetilde x).
 \tag{GF6}
\]
The left inequality uses the ordinary lattice cube reachable by nearest-neighbor moves. The right one follows by projecting paths. In particular old uniform growth \(o(R^n)\) rules this out even after arbitrary repositioning and changes of all transition rates. If the new step projects exactly to a bounded power of the old Markov process, the graph condition follows automatically from nonnegativity.

Take the full first phase band of the square four-torus and any positive heat time. By [F2](../dimensions_20261227/duality_max_embedding.md) there is a reversible positive semidefinite realization with the entire cutoff, on all of \(a\mathbb Z^5\), and uniform support-ball growth of order \(R^{4+\epsilon_0}\) for every chosen \(0<\epsilon_0<1\). Five is the true minimum by the flat-torus lower bound. By (GF6) even allowing any fixed power of the graph and any uniformly bounded splitting, this particular realization cannot be made to contain all nearest-neighbor edges by a change of positions and rates on that enlarged graph.

**The same measured system does admit the stronger placement.** In F2 regard the auxiliary clusters before duplication as cells and keep their location addresses in \(\mathbb Z^5\), using the bijection of [F, §§4–5](../dimensions_20261227/duality_max_embedding.md). The conditional identities and mean motion are those of [D, §§4–6](../dimensions_20261227/duality_max.md), with the hierarchy and motion of [E](../dimensions_20261227/duality_max_growth.md). In particular every observed nonconstant mode is a conditional label with profile identically one. Conditional orthonormality gives (GF4), first on eigenfunctions and then by continuity. The original entry estimate from the positive minimum heat density gives (GF5) with a uniform \(c>0\) over cluster pairs. The chosen mean power has complementary norm strictly below the requested cutoff. Graph jumps give bounded address differences, and the address fibers are uniformly bounded. Thus GFM applies.

The existing atom splitting and full lattice arrangement in F2 can be kept exactly. The perturbation then preserves the stationary probabilities, assigned functions, isometry, entire cutoff and positive semidefiniteness on that lattice. Since all cluster pairs at equal or neighboring addresses now communicate, every ordinary nearest-neighbor pair does as well. The only changed quantities are the transition probabilities and the support graph. The new Euclidean jump bound remains finite in the same units. Necessarily some new edges have arbitrarily large distance in the old graph. This gives a positive upgrade and an obstruction to purely local changes of the old support for the same smooth four-dimensional example.

The same argument applies to any [SF](../dimensions_20261227/duality_max_frame.md) construction using the sparse spatial hierarchy of F, since the mean formulas and the uniform heat margin are preserved there. For a common box of prescribed sufficiently large even side radii the additional-coordinate construction in [GSB](stencil_general_homogeneous.md) has a different purpose. Here the conclusion concerns only loops and nearest-neighbor edges in the original dimension.

For an obstruction even to arbitrary-fiber projection of the old stationary process and a general exact criterion for that stronger requirement see [the dilation results](general_fill_dilation.md). The separate [phase criterion](general_fill_phase.md) allows a completely different extension of the same measured data.

## 6. A broader later-time consequence

**Proposition GFL.** Suppose a comparison at time \(s>0\) has a separated placement in dimension \(n\) and a uniform bound on the number of distinct energies in its reached rows. Suppose also that the old sites admit the surjective bounded-fiber address map of §2, with bounded image jumps. There is a full nearest-neighbor realization in the same dimension, at every sufficiently large time and with all mixed words on that ray. It uses one probability law and one unital band identification throughout. The resulting steps are reversible and positive semidefinite and have the full spectral cutoff at their respective times. Jump bounds are uniform on each compact subinterval. This includes the geometric cone hypothesis in §2 and requires no holding floor on the input.

**Proof.** Use [DH §§2–5](analytic_holding.md) through its unsquared transitions \(B_t\) for \(A\le t\le A+1\), representing times \(st\). The old sites are now cells carrying boundedly many outcomes at each. The common mean motion \(B\) satisfies, with \(\beta=e^{-s\Lambda}\), \(\epsilon=\beta^{A+1}/8\),
\[
 \| B|_{1^\perp}\|\le 2\epsilon,\quad
 B\ge \epsilon R_{5L}/(5L+1),\quad
 B_{xx}\ge \epsilon/(5L+1),
\]
where the entrywise bounds are in counting coordinates. The same \(B\) times the appropriate heat factor acts on the cell coefficients of each low mode. Change it simultaneously on the mean and **all** low coefficient channels to
\[
                    \bar B=(1-\epsilon')B+\epsilon' C ,
\]
where \(C\) is the cell motion of §4 and \(0<\epsilon'\le\epsilon\). This time use the symmetric counting matrices, so both fix the square root of the cell masses. All these channels in the measured identities before the motion are multiples of that vector by (DH3), (DH6) and (DH9). Thus the two exact operator identities are unchanged. The high block and all conditional laws remain as in DH.

On the complement to the cell constants the new norm is at most \(3\epsilon<\beta^{A+1}\). In (DH8) the absolute low correction remains at most \(\bar B/4\) and the old high correction is bounded by \(B/4\le \bar B/(4(1-\epsilon'))\) entrywise. These margins give positivity on every required pair, including pairs absent in the old powers. The strict absolute bound on the complementary spectrum permits squaring at time \(2st\). The old graph power and the new cell motion have bounded address jumps. Apply §2 on these addresses and then use the overlapping odd dilations of the interval as in [DI](degree_times_interval.md). Positive holding preserves every nearest-neighbor pair on powering. This proves GFL. \(\square\)

This assertion has a time restriction. In particular it does not imply that one can upgrade the initial record at its original time from sparse energy counts alone. The original-time result in §3 and the explicit four-torus example in §5 have no such change of time.

## 7. Fixed-frame rigidity

Identify the old sites and preserve the entire isometry \(U\), observed functions and probabilities. Put
\[
          \mathcal N=\left(U\mathcal H+
                       \sum_i M_{g_{f_i}}U\mathcal H\right)^\perp .
\]
If \(\mathcal N\cap c_{00}=\{0\}\), there is no nontrivial change of the old reversible finite-row transition preserving (GF1). Indeed \(P'-P\) is self-adjoint and annihilates all the indicated inputs, hence has range in \(\mathcal N\). Every one of its columns has finite support by reversibility and finite row supports. Thus it is zero. In marked-row notation this obstruction means that the vectors \(r_x\) are linearly independent on every finite list of distinct sites.

Even under copying there is a related necessary condition. Suppose the new probes and reached vectors are exact copies under a map \(\varpi\) from new sites onto old ones. Then for \(x=\varpi(\widetilde x)\),
\[
 \sum_{\widetilde y}P'(\widetilde x,\widetilde y)\,r_{\varpi(\widetilde y)}
                    =\sum_y P(x,y)\,r_y
\]
by (GF1). If each of these old finite convex representations is unique among all finitely supported probability vectors on the old indices, the new transition must project row by row onto the old one. In particular finite linear independence suffices. With uniformly bounded copy counts, (GF6) then applies even if the new support has not been required in advance to respect the old graph. This is a conditional obstruction for a fixed representation. The example in §5 uses conditional averages, so does not satisfy this extra uniqueness assumption.

**Finite arithmetic check.** I tested the change of conditional means at three equal cells with two equiprobable signs in each, mean motion \(B=\frac14\left(\begin{smallmatrix}3&1&0\\1&2&1\\0&1&3\end{smallmatrix}\right)\) and signed channel \((9/10)B\). Replacing only the mean by \((99/100)B+(1/100)\mathbf1\mathbf1^*/3\) removed all eight zero entries of the site matrix and gave minimum entry \(1/600\). The six row sums, detailed balance, sign eigen-equation and action on its square were exact over the rationals. The test exercises the mean perturbation only. The infinite support and dimension statements use the arguments above.
