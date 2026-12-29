# AS. Uniform drift, calibration and flatness from regular geodesic observations

## 1. A rank condition at one point

**Theorem AS.** Let \(M\) be closed, connected and positive dimensional with real analytic Riemannian metric. Let \(u=(u_1,\ldots,u_d)\) be analytic with rank \(d=\dim M\) somewhere. Write
\[
       a=\det(\langle du_i,du_j\rangle_g),\qquad F=(u,a).
\]
Assume \(F\) has finite real-frequency trigonometric expansions on all complete geodesics, with no initial common term bound required. Then the fundamental group is virtually free abelian of rank \(b\le d\). At \(b=d\) the metric is flat. In particular if \(M\) is aspherical, the metric must be flat. On a connected finite Riemannian cover whose fundamental group is free abelian the deck displacement along **every** geodesic differs by a uniformly bounded error from a linear displacement, as in (AS3) below. Over every regular point each stable boundary direction determines a unique calibrated unit velocity.

This applies with [V](lead_valence.md) and the analytic atlas of [AQ](lead_analytic.md) wherever the gradient algebra has differential rank \(d\) at a single point. A full-rank tuple from that algebra and its Gram determinant belong to the same algebra. The [row interpolation proof](../dcet2/duality_record.md) supplies the required hypothesis for the all-order high-time-rank question independently of multiplicities. Accordingly the flat versus infinite classification of [RF](../dcet2/review_frequency.md) on closed aspherical manifolds extends to these singular cutoffs. The lower bound \(d+1\) in the finite case uses [C](../dcet2/lead_cost.md), and the upper bound for any flat metric uses [D](../dimensions_20261227/duality_max.md). With a prescribed finite list of rank \(r\), the obstruction this gives for a nonflat aspherical metric concerns only dimensions \(n<r\).

No global immersion, global point separation, or finite quotient presentation is an input to this geometric proof. The arguments use the smooth embedding of a **generic geodesic state closure** into the cotangent bundle. A singularity of the position observables along that closure can be passed by a fixed translation of the phases to a regular patch.

## 2. Finite-sheet closure for every regular start

Use the unit tangent bundle \(SM\), with geodesic flow \(G^t\) and footpoint map \(\pi\). Dimension one is immediate by arclength coordinates, so assume \(d\ge2\). The set \(a>0\) is open dense. There is a uniform finite bound \(K\) on the number of distinct vector frequencies. Indeed for each scalar component, the leading \(l\)-by-\(l\) Hankel determinant of the time jets at zero is analytic on \(SM\). A sum with exactly \(k\) distinct nonzero amplitudes gives zero determinants at sizes above \(k\) and a nonzero one at size \(k\) by Vandermonde factorization. The closed sets where all determinants above size \(l\) vanish cover the connected compact analytic manifold \(SM\). One has interior by Baire, and the identity theorem gives a common bound. Sum over the components of \(F\).

Fix any \(w\in SM\) with \(a(\pi w)>0\), and write
\[
       F(\pi G^t w)=\sum_{j=1}^k A_j e^{it\omega_j},
       \qquad k\le K ,
\]
using distinct real frequencies and nonzero vector amplitudes. Let \(T\subset(S^1)^k\) be the actual phase closure of this numerical frequency list. Define a compact set
\[
 Z_w=\{(z,\xi)\in T\times SM:
        F(\pi G^t\xi)=\sum_j z_j A_j e^{it\omega_j}
                         \text{ for all }t\in\mathbb R\}.
\]
Equivalently impose only the time derivatives of orders \(0,\ldots,2K-1\) at zero. The difference is a sum with at most \(2K\) distinct frequencies. Its first \(2K\) jets determine it by Vandermonde inversion. The projection onto \(T\) is onto by density of the phase translation and compactness. Translation by \(e^{it\omega}\) and the flow \(G^t\) act together on \(Z_w\), bijectively between corresponding fibers.

Over the identity phase all candidate states have \(a>0\). There are finitely many of them. Indeed their positions form a subset of a compact fiber with prescribed \(u\) and prescribed positive \(a\), on which \(u\) is locally injective. At each such position the velocity is determined by its first \(u\)-jet. On a neighborhood of each state in this fiber the two jets \((u,\dot u)\) are local coordinates on \(TM\). Thus over phases close to identity the solutions are contained in a finite disjoint list of local analytic graphs in \(TM\), using compactness to exclude new branches. Initially parts of these candidate graphs might be absent. Translating by a **fixed** suitable time takes any specified phase into that neighborhood, hence gives the same local description at every phase. In particular the fiber count is upper semicontinuous. Its closed upper-level sets are invariant under a dense translation. Each nonempty such set is the entire torus, so the count is constant. The local graphs through every solution are now present in full, since each can contribute at most one point per phase and no other small branch can enter. This proves that \(Z_w\to T\) is a finite analytic covering.

Let \(C_w\) be the connected component containing \((1,w)\). As a connected cover of \(T\) it is a torus with this identity, and the lifted flow is a translation with dense positive trajectory. To check density, pull the translation back to the Lie algebra and note that any integral character of the covering torus has a positive power descending to the original torus. Thus a relation on the lifted velocity would give a relation downstairs. The map \(C_w\to SM\) to the second component is a smooth embedding. Each \(\xi\) determines every \(z_j A_j\) by Vandermonde inversion, so determines \(z\). The derivative is injective by the same formula. This proves recurrence of every state starting at a regular point, even one with nongeneric frequencies. The argument works identically after pullback to any finite cover of \(M\).

Identifying velocities with covectors, the symplectic form pulls back to a translation-invariant exact two-form on \(C_w\), hence vanishes. In fact it is constant by density and has zero periods on the coordinate two-tori. Thus
\[
                     \dim C_w=\dim T\le d.                      \tag{AS1}
\]


## 3. Uniformly short closing paths

The following estimates require only real analytic data in finitely many relatively compact charts. We use cell decomposition and uniform finiteness for the real field expanded by restricted analytic functions. For these inputs see [Scanlon, slides 14–19](https://math.berkeley.edu/~scanlon/papers/O-min-midrasha.pdf#page=14) and [slides 42–44](https://math.berkeley.edu/~scanlon/papers/O-min-midrasha.pdf#page=42). All uses below concern finite-dimensional families on bounded coordinate boxes, with freely varying coefficients as parameters. No global unbounded trigonometric function is introduced in a definable family.

Take the maximal vector term count \(k\) on \(SM\), and a real scalar linear combination detecting all the amplitudes at some maximizing state. The leading size-\(k\) determinant for that combination is nonzero on a dense open set. Intersect with \(a(\pi w)>0\). The simple frequencies can be ordered on each connected piece, and the amplitudes recovered by the recurrence and Vandermonde inversion. In finitely many small compact analytic coordinate boxes with open interiors covering \(SM\), this open set has finitely many connected pieces by cell decomposition. Their phase tori are fixed on dense full-measure subsets of the corresponding pieces, since an integer relation holds identically or on a proper analytic zero set. Restrict to these generic states. Only finitely many tori \(T\) occur as subgroups of \((S^1)^k\). The exceptional set here need not be definable. The estimates use definable families of the **finite jet equations** for arbitrary parameters.

For a fixed \(T\), the fiber count of \(Z_w\to T\) is bounded by a constant independent of the generic state. Indeed in each coordinate box only the finite jet equations with parameters \((z,A_j,\omega_j)\) are involved. The number of isolated solutions of such equations has a common bound by cell decomposition, and here every solution in the state fiber is isolated. This argument permits the coefficients and frequencies as arbitrary real parameters, without bounds on their sizes. Take a common \(P\ge1\) divisible by the factorial of the bound. In fixed integral coordinates \(T=\mathbb R^s/\mathbb Z^s\), the map \(z\mapsto Pz\) lifts to \(C_w\) taking zero to \((1,w)\). Denote by \(Q_w:T\to M\) its further projection to the base, and by \(P_w:C_w\to M\) the full phase projection. Both are based at \(\pi w\).

**Uniform length claim.** The projected lifts of straight segments in the universal phase coordinates starting at zero and with length at most \(P\sqrt{d}\) have length in \(M\) bounded by a single constant \(C\). In particular any point of \(C_w\) can be joined to its identity by a path whose projection has length \(\le C\). The image \( (P_w)_*\pi_1(C_w)\) is generated by based loops of uniformly bounded length.

Here are details avoiding any estimate on the inverse derivative of an almost singular coordinate tuple. Use the finite covering by analytic coordinate boxes of \(SM\), including their smooth compact closures in larger charts. In one such box consider the finite jet equations, along a straight segment of parameter time \(u\in[0,1]\) and vector of bounded length. The phase factors are sines and cosines of bounded linear forms in \(u\) and the segment parameters since the integral torus coordinates and the length bound are fixed. They are restricted analytic on a larger box. With the amplitudes and frequencies as additional parameters the solution set in the chart is definable. For each actual choice of the parameters of interest there are finitely many states in the chart at every \(u\). More generally one can restrict the parameter set to those with finite fibers at all \(u\), a definable condition by cell decomposition. Decompose with parameter coordinates first, then \(u\), then the state coordinates. Along each fixed parameter the solution set consists of a uniformly bounded number of graphs over intervals and finitely many points. The interval graphs may be taken continuous with each state coordinate monotone after a further uniform subdivision. This last refinement follows by applying cell decomposition to the sign of its \(u\)-derivative on the differentiability locus, and to the exceptional finite sets from one-variable monotonicity and piecewise differentiability.

Each graph therefore has length bounded by a constant depending on the chart, by summing the coordinate variations. A lifted segment cannot traverse the same point of such a graph twice in its \(u\)-parametrization. Summing lengths of all the graphs and charts bounds its length, including transitions through the boundaries of the charts. Projection to \(M\) adds at most a fixed factor. This proves the claim for segments. A fundamental cube \([0,P]^s\) contains representatives of all points of \(C_w\) since its lattice contains \(P\mathbb Z^s\). The corresponding sublattice of \(\mathbb Z^s\) is generated by \(P e_j\) and representatives of its residues in this same cube. Thus one may take the asserted loops to be the projections of such segments. All constants can be chosen simultaneously on the finite list of components and on any one fixed finite Riemannian cover.

## 4. Virtual abelianness

Fix a regular base point \(x\) above which globally generic velocities are dense on the unit sphere. Such points exist, and form a full-measure subset of \(M\), by the preceding determinant and integer-relation tests and fiber integration. The subgroups
\[
                 H_w=(P_w)_*\pi_1(C_w,1)\le\pi_1(M,x)
\]
are abelian of rank at most \(d\) by (AS1). They range over a finite list \(H_1,\ldots,H_l\) for generic \(w\) above \(x\). Indeed bounded-length based loops give finitely many based classes by properness of the universal Riemannian cover and discreteness of the orbit of a deck point. Section 3 supplies such generators.

Each element \(\gamma\) of \(\pi_1(M,x)\) is represented by a geodesic segment loop, by minimizing between the corresponding lifts of \(x\). Perturb its unit initial direction to a generic one, keeping its length fixed. The perturbed segment followed by a closing arc shorter than a fixed injectivity radius still represents \(\gamma\), by the deformation through corresponding unique short closing arcs. The projected phase path in Section 3 closes the same segment into an element of \(H_w\), and its length for the closing part is bounded independently of \(\gamma\). Thus
\[
                \pi_1(M,x)=\bigcup_{j=1}^l H_j E                  \tag{AS2}
\]
for one finite set \(E\).

For clarity the elementary finite-coset argument is as follows. Suppose a group is covered by finitely many right cosets of subgroups all of infinite index, and group the cosets by their subgroups. With one subgroup the assertion is impossible. If there are at least two, choose a right coset of the last subgroup unused in the cover. It is covered by cosets of the other subgroups. For every used coset of the last subgroup, right translate that covering to cover this coset instead. All translating cosets still belong to the same earlier subgroups. This eliminates the last subgroup, a contradiction by induction. Hence one \(H_j\) has finite index. Passing to a finite-index torsion-free subgroup of this finitely generated abelian group proves virtual free abelianness of rank \(b\le d\).


## 5. Uniform deck displacement and calibration

Take a connected finite Riemannian cover \(M'\) with deck group of its universal cover \(\mathbb Z^b\), passing also to the orientation cover if necessary. All previous geometric arguments apply with the same observables pulled back. Choose a smooth map \(A:M'\to\mathbb T^b\) inducing the chosen isomorphism of fundamental groups, and an equivariant lift \(\widetilde A\). The displacement \(a_t(w)\) of \(\widetilde A\) along a lifted unit-speed geodesic is continuous in \(w\) for fixed \(t\). For generic states, \(A\circ Q_w:T\to\mathbb T^b\) lifts in Euclidean coordinates as
\[
                        z\longmapsto B_w z+b_w(z).
\]
The matrix \(B_w\) is integral and the remainder is periodic. Its oscillation is uniformly bounded. Indeed a full fundamental cube for \(Q_w\) lifts to phase segments of length at most \(P\sqrt d\), so the entire lift has bounded oscillation on that cube by Section 3 and bounded derivative of \(A\). The matrix columns are bounded by the same estimate at the endpoints of the coordinate edges. Subtracting the matrix term gives the claim. Along the actual trajectory we therefore have
\[
             |a_t(w)-tD_{\rm dr}(w)|\le C_1                         \tag{AS3}
\]
with the drift \(D_{\rm dr}\) given by \(B_w\) on the torus velocity divided by \(P\) in period-one coordinates. This estimate on a dense set makes \(a_t/t\) uniformly Cauchy on the entire unit bundle as \(t\to+\infty\). Its continuous limit satisfies (AS3) everywhere, for all real times. It is invariant by the cocycle property. Rescaling gives (AS3) at all speeds. Unlike the immersion case we need recurrence below only for states with regular starting point, verified in Section 2.

Assume \(b>0\). Define \(\ell(k)=d(o,ko)\) at a fixed lift \(o\) and \(\nu(k)=\lim_{m\to\infty}\ell(mk)/m\). By subadditivity and the linear upper and lower bounds from generators and \(\widetilde A\), this extends from rational directions to a norm on \(\mathbb R^b\) as in RC §8. For any supporting functional \(h\) of its unit ball, normalized with dual norm one, \(h(k)\le\nu(k)\le\ell(k)\). There exists an equivariant 1-Lipschitz function on the universal cover with periods \(h\), for instance
\[
                   u_h(y)=\inf_{k\in\mathbb Z^b}(h(k)+d(y,ko)).
\]
It differs from \(h\widetilde A\) by a bounded amount. Thus \(hD_{\rm dr}\le1\) on all unit states. At a regular starting point, equality implies
\[
       u_h(\widetilde\gamma_w(t))-u_h(\widetilde\gamma_w(s))=t-s
                                                     \quad(t\ge s).
\]
Indeed (AS3) bounds the nonnegative additive loss on every interval. Any strictly positive loss on one interval would occur on infinitely many disjoint translates by recurrence and continuity, a contradiction.

Fix a unit stable direction \(z\), meaning \(\nu(z)=1\). For each regular \(x\), choose lattice elements with lengths tending to infinity and \(k/\ell(k)\to z\), first approximating by rational rays and then taking large multiples. Distances to deck translates from a lift of \(x\) differ by bounded amounts from those at \(o\). Initial unit velocities of those minimizing segments have a cluster point \(v_z(x)\) with \(D_{\rm dr}(x,v_z(x))=z\) by (AS3). Every unit velocity with that drift satisfies the preceding calibration equality for any fixed normalized support at \(z\). The two distance supports in [RC §3](rf.md) force differentiability of \(u_h\) at the lift of \(x\) and fix the velocity by its differential. There is therefore exactly one such velocity. At a fixed regular \(x\), \(z\mapsto v_z(x)\) is continuous by compactness and uniqueness and injective by the drift value.

## 6. Flatness at maximal virtual rank

If \(b=d\), the unit stable sphere is homeomorphic to \(S^{d-1}\). By invariance of domain the continuous injection \(z\mapsto v_z(x)\) into the unit tangent sphere at **each regular** \(x\) is open, and compactness makes it onto. All these geodesics minimize every segment on the universal cover by their respective calibrations. Since regular points are dense, continuous dependence of lifted geodesics and continuity of distance give the same conclusion for every initial state. Thus no conjugate points occur. This argument does not require a single phase chart to persist across the singular set.

It remains to obtain an actual torus cover. Apply Section 4 to the orientable \(M'\), now with \(\pi_1(M')=\mathbb Z^d\). One generic \(w\) has \(H_w\) of finite index, hence of rank \(d\). Then \(C_w\) is an embedded Lagrangian \(d\)-torus by (AS1) with the symplectic argument there. Its projection \(P_w\) induces an isomorphism on real first cohomology. Thus the restriction of the canonical one-form to \(C_w\) differs from the pullback of a smooth closed one-form \(c\) on \(M'\) by an exact form. Translating covectors by \(-c\) gives a smooth closed exact Lagrangian which is invariant for the conjugated Tonelli Hamiltonian \(\tfrac12|p+c|^2\).

By [Amorim, Oh and Oliveira dos Santos, Theorem 1.5](https://arxiv.org/pdf/1603.06966#page=4) this compact connected exact Lagrangian is a Lipschitz graph. The smooth exact embedding with primitive qualifies by the constant approximating sequence. Both the base and the torus are orientable, and translation preserves the graph property. A smooth curve tangent to a vertical vector would violate the Lipschitz estimate after differentiation. Thus the projection has no singular point and is a diffeomorphism to the base. Consequently \(M'\) is diffeomorphic to \(\mathbb T^d\). The [Burago–Ivanov flatness theorem](https://doi.org/10.1007/BF01896241) now gives flatness of \(M'\) and of \(M\).

When \(M\) is aspherical its cover \(M'\) is homotopy equivalent to \(\mathbb T^b\) by the map \(A\), since the map is an isomorphism on all homotopy groups and these manifolds admit CW structures. Nonzero top homology over \(\mathbb F_2\) forces \(b\ge d\), so \(b=d\). This finishes AS. \(\square\)

**Scope.** The proof of (AS3) uses definable one-dimensional graphs to control lengths uniformly, even near a degenerate position tuple. It does not claim a uniform inverse derivative bound on the position map. It only proves the regular-point calibration used here. The global smoothness and splitting argument of RC requires additional regularity in its full strength.


## 7. Polynomial first integrals with singular position data

**Theorem AS4.** In addition to the hypotheses of AS suppose that each cometric entry \(A_{ij}=\Gamma(u_i,u_j)\) has a finite trigonometric expansion on every geodesic. This holds for the gradient tuple supplied by [V](lead_valence.md). Use the augmented tuple \(F=(u,a,(A_{ij})_{ij})\) throughout. Then [AC1](audit_rc.md) holds with the generic phase dimension \(s\) for this tuple, in the following form:
\[
 \dim\mathcal I_{\le L}\asymp (1+L)^{2d-s},\qquad
 \dim\mathcal Z_{\le L}\asymp(1+L)^s .
\]
Here \(\mathcal I\) denotes the smooth polynomial first integrals and \(\mathcal Z\) their Poisson center. The corresponding transcendence degrees and maximal differential ranks are \(2d-s\) and \(s\), respectively. The algebra of polynomial first integrals is complete in the noncommutative sense. These conclusions hold on \(M\) and every connected finite Riemannian cover. Coefficients are analytic in the given analytic atlas. In the application of V they are Nash in regular \(u\)-charts. We do not claim that the polynomial integrals separate distinct sheets of a finite projection of an orbit torus.

### Local phase action and its momentum

The argument of AC §§3–4 giving polynomial recurrence coefficients uses analyticity of the metric and observable tuple, with no global embedding requirement. Use the simple-root locus of a maximal detecting scalar determinant, intersected with the open states of positive \(a\), and call this set \(O\) in \(TM\). Its complement is nowhere dense. As in AC §4, the integral relation lattices on different connected charts of simple ordered roots match up to root permutations by the splitting-field argument. The generic trajectories over \(O\) have common numerical phase rank \(s\), with only the identically valid relations holding on a dense full-measure set. Let \(Q\) be orthogonal projection onto the Lie algebra of the corresponding torus \(T\) in the ambient angular coordinates.

For phases \(z\) close to identity use the zeroth and first \(u\)-jets in the phase formula (AC2) and invert \((u,\dot u)\) on the **local sheet at the initial state**. This gives a smooth map \(\Phi_z(w)\) near each \(w\in O\) for \(z\) sufficiently close to identity. We justify that at generic \(w'\) nearby it is the local translation on the actual phase covering. Choose a relatively compact neighborhood of \(w\) where \((u,\dot u)\) is a diffeomorphism, and restrict \(w'\) to a smaller neighborhood with compact closure inside. The phased zeroth and first jets for all nearby \(w'\) and all phases in a small connected identity neighborhood stay strictly inside the first coordinate image. Starting at \(w'\) lift the short phase arc by the covering of Section 2. The lifted states cannot leave the larger neighborhood, since along the arc the specified jets determine a unique lift there staying in a fixed compact subset of that neighborhood. Thus the formula agrees with the phase action locally. All nearby nongeneric states satisfy the same identities by continuity. In particular these maps give a local action. Its infinitesimal generators are linearly independent by the jet argument in Section 2 and continuity of the identity for every time jet. All first integrals are invariant under this action, first at generic states by density of the lifted translation and then by continuity.

For generic \(w\), every nearby identity phase \(z\) has a sequence \(t_i\to\infty\) with \(G^{t_i}w\to\Phi_z(w)\) and \(z_{t_i}=e^{it_i\omega(w)}\to z\), by density of the trajectory in the lifted torus. For all sufficiently large \(i\), the identity
\[
             G^{t_i}w'=\Phi_{\exp(it_i\omega(w'))}(w')
\]
holds on some neighborhood of \(w\) depending on \(i\). Indeed both sides have the same zeroth and first \(u\)-jets and stay on the same regular patch near \(\Phi_z(w)\), by continuity at fixed \(t_i\). Differentiate as in (AC3), use \((G^{t_i})^*\alpha=\alpha+t_i dH\) for \(H=|v|^2/2\), divide by \(t_i\) and pass to the limit. The resulting coefficient identity holds for every small phase. Substitute it in the original differentiated identity for \(z_{t_i}\) and pass again to the limit. This gives \(\Phi_z^*\alpha=\alpha\) locally at every generic point, hence everywhere on the local action by continuity. Consequently the moment components \(I_j=\alpha(X_{Qe_j})\) have joint differential rank \(s\) and \(d\omega|_{\ker dI}=0\) as in (AC3).

### Removing the apparent noninvariant denominator

On the regular patch the infinitesimal phase variation of position has \(u\)-coordinate vector \(X_{Qe_j}u\). Thus
\[
            a I_j=(\dot u)^\top\operatorname{adj}(A) X_{Qe_j}u .
                                                                    \tag{AS4}
\]
The denominator \(a\) is not generally a first integral, so simply multiplying by it to clear denominators would be invalid.

Fix a generic state, and use its entire torus \(C_w\) in the cotangent bundle. The restriction of \(\alpha\) to this torus is translation invariant, since geodesic flow on a fixed energy shell preserves the restricted form and its restriction here is a dense translation. Thus \(I_j\) at the initial state equals the corresponding covector evaluation at every phase, using the lift of \(Qe_j\) along the covering. At a singular point of this torus (AS4) remains valid. In fact the matrix identity
\[
            (du)^\top\operatorname{adj}(A)\,du=a g
\]
holds everywhere by continuity from the dense full-rank locus. Average (AS4) on \(C_w\). The positive average \(\bar a\) of \(a\) is nonzero since \(a(\pi w)>0\). The mean on the right is the constant Laurent coefficient on \(T\) of the expression formed by substituting
\[
   u(z)=\sum_l A_l^u z_l,\quad
   \dot u(z)=\sum_l i\omega_l A_l^u z_l,\quad
   X_{Qe_j}u(z)=\sum_l iQ_{lj}A_l^u z_l,\quad
   A(z)=\sum_l A_l^{\rm met}z_l .
\]
Here \(A_l^u,A_l^{\rm met}\) denote the indicated parts of the vector amplitudes. Haar probability on \(C_w\) pushes forward to that on \(T\). Retaining the finitely many terms whose exponent lies in the relation lattice expresses \(\bar a I_j\) polynomially in these data. The identical averaging rule applies to \(\bar a\). These are local first integrals, including \(\bar a\), since initial phase shifts leave the averages unchanged.

For the global polynomial descent of AC §5 first take \(\Delta^N\bar a\) and \(\Delta^N\bar a\sum_j\omega_j^l I_j\), \(0\le l<k\), with \(k\) the maximum term count and \(\Delta\) the discriminant. The formulas just given show that these descend to global analytic polynomial first integrals for large \(N\). They recover all \(I_j\) locally on regular states by division and Vandermonde inversion. The integrals (AC6) also descend unchanged. Their joint annihilator there is exactly the infinitesimal phase distribution, since the \(u\)-jets give local coordinates on \(TM\). Thus the differential dimension is \(2d-s\) and the Poisson index is \(s\).

There is one further point for the **center**. An invariant denominator is not automatically central. To obtain polynomial central integrals, use the following observation. On the simple-root analytic set the \(I_j\) belong to the splitting field by (AS4), with a possible factor \(a\) in a denominator. Form the symmetric expressions \(J_l=\sum_j\omega_j^l I_j\). Global quotient formulas for \(\Delta^N J_l\) have analytic polynomial numerator \(U_l\) and denominator \(a\), for one fixed large \(N\), by (AS4) and the descent argument. They are first integrals on \(O\). We next remove this denominator without changing the quotient.

For any point \(w\) whose geodesic hits the regular locus, translate the polynomial numerator and denominator by a fixed time giving positive \(a\). The analytic identity
\[
         U_l(G^t w)\,a(\pi w)=U_l(w)\,a(\pi G^t w)
\]
holds everywhere by continuation, initially for small times on regular states. It follows also near every such point. Thus \(\Delta^N J_l\) has an analytic extension near each trajectory hitting the regular locus. In particular, over **every** base point \(x\) there is a dense open set of tangent vectors where the extension exists, since one can choose a velocity reaching a regular point at time one and the metric is analytic. Let \(m\) be the velocity degree of the homogeneous polynomial \(U_l\). At any fixed \(x\), choose a unisolvent list of such velocities for degree \(\le m\) polynomials. In a coordinate neighborhood use these same numerical velocities. At each the translated quotient extends analytically over that neighborhood, with a fixed translating time per velocity. Invert the evaluation matrix. This gives analytic coefficients of a polynomial of velocity degree \(\le m\) agreeing with \(U_l/a\) over the dense regular base locus. Thus the latter extends as an analytic polynomial everywhere. It is central since \(J_l\) and \(\Delta\) have differentials in the span of \(dI\) on the dense regular locus. This proves the full polynomial center conclusion without relying on centrality of \(\bar a\).

Finally the jet argument AC §6 proves the upper bounds for dimensions and transcendence degrees and gives analyticity. The Nash interpolation in AC §7 uses only the local phase maps in regular charts. For data in V, \(F\), the cometric and hence all time jets are Nash in those charts, so the coefficient conclusion holds there. All the local arguments lift to any connected finite Riemannian cover, using the frequency tuple pulled back to that cover and the finite covering argument of Section 2. This proves AS4.
