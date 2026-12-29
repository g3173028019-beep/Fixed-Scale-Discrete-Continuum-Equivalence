# ARQ. Quantitative regular maps, stationary transport and the role of averaging

**Audit.** [RQ1 and RQ2](regular_quantitative.md) hold, including the passage to finite boxes and the rate for signed transfers of uniformly bounded variation. [RT and RT4](regular_stationary.md) hold in their stationary and averaged regimes. The relevant pointed-limit passage in [RL and RL2](regular_lifts.md) is valid with the stated local component hypotheses. The signed lift in RL2 uses edges of nonzero weight of either sign, with the underlying bounded-degree graph retained. For RT the underlying graph must also be retained when positive edge probabilities tend to zero.

Sections 1–2 give an explicit polynomial exponent in RQ1 and a delocalization bound on growing location balls. Section 3 constructs point masses showing that an averaged Wasserstein bound in place of the uniform one in RQ2 can fail even for moments strictly greater than one. Sections 4–6 check the probabilistic and topological arguments and their distinct hypotheses. Section 7 extends the stationary dimensional inequality to every Carnot step.

## 1. An explicit finite-box exponent

Use the target of RQ1, a nonabelian torsion-free finitely generated nilpotent group of Hirsch length \(d\) and homogeneous growth degree \(Q>d\), or a fixed bounded-degree graph quasi-isometric to it. A map of the integer box \(\{0,\ldots,N\}^d\) has point multiplicities at most \(M\ge1\) and jumps at most \(J\ge0\) on coordinate neighbors. Write
\[
     H=M(1+J)^Q,\qquad
     \nu=1+\frac{(Q-d+1)(d+1)}{Q-d}.
\]
**Theorem ARQ1.** With a target-dependent constant,
\[
                              N\le C H^\nu .                         \tag{ARQ1}
\]
For the Heisenberg product of degree \(Q=d+1\), this gives
\[
                N\le C\big(M(1+J)^{d+1}\big)^{2d+3}.
\]
In particular for a four-dimensional box injected into the product of the integer Heisenberg group with a line, the largest edge jump is at least \(cN^{1/55}-1\). No optimality of these powers is asserted.

### Linear target filling radius

Use the cocompact Lie model with the lifted triangulation of RQ1, and the lower central coordinate facts recalled in [PD](../dcet2/placement_degree.md). The polynomial-radius contraction in RQ1 suffices for its conclusion. Here is the linear form needed for (ARQ1). In the simply connected nilpotent Lie group choose an adapted linear basis in exponential coordinates of the first kind, with a coordinate of weight \(i\) in a complement of the \((i+1)\)-st term in the \(i\)-th lower central term. A product of \(O(r)\) factors from a fixed compact set has weight-\(i\) coordinates \(O((1+r)^i)\). Indeed each nonlinear term of the finite Baker–Campbell–Hausdorff polynomial uses both arguments and has total input weight at most \(i\). A one-step increment at weight \(i\) is therefore \(O((1+r)^{i-1})\) by induction on the lower weights, giving the assertion by summation.

Conversely every box with coordinates of these orders lies within metric radius \(O(1+r)\) for a left-invariant Riemannian metric. For the first layer take products of the one-parameter groups in the complementary basis. At layer \(i\), modulo the next layer, iterated brackets of length \(i\) of first-layer vectors span the layer, by the definition of the lower central series and multilinearity. Choose a fixed basis of such brackets in the quotient. The corresponding nested group commutator of exponentials has these leading coordinates multiplied by the product of their \(i\) time parameters, as follows by the same finite bracket expansion. Given a desired coefficient of size \(O((1+r)^i)\), take \(i-1\) parameters equal to \(1+r\) and the remaining one of order at most \(1+r\), with its prescribed sign. There are boundedly many factors depending only on the group. All higher coordinate errors remain in the corresponding weighted box, by the bracket polynomial. Correct the layers in order. The resulting products have path length \(O(1+r)\), proving the converse.

Thus the linear contraction of exponential coordinates of a target ball stays in a metric ball of radius \(O(1+r)\). Translate the center to a fixed compact set before taking this contraction. The lifted simplices have bounded diameter and the one-skeleton is quasi-isometric to the Lie model. The finite subcomplex intersecting the enlarged metric ball therefore supplies simplicial fillings at graph radius \(O(1+r)\) by the homology argument of RQ1. This gives the target chain map \(P\) in RQ1 with
\[
                               R_0\le C(1+J)
\]
by induction through the fixed number of dimensions. Changing the target by its fixed quasi-isometry only multiplies \(1+J,M\) by constants. Take \(j_0\) a fixed sufficiently large constant times \(1+J\), rounded up, so \(R_0\le j_0\) and the graph jump bound is at most \(j_0\).

### Thickening the large tags

In RQ1 a large tag is a connected component of source vertices whose images are within \(R\) of every vertex of a target simplex. Its cardinality bound \(O(MR^Q)\) also bounds its intrinsic diameter. For the reverse chain map and its homotopy only **ambient** source diameter is needed.

Take \(R=j_0 t\) for integer \(t\ge 20\). If \(N<t\) the final bound below is already automatic. Otherwise let a tag have ambient diameter \(D\). Along a path in the tag between two extreme vertices, select successive vertices at source distances \(0,3t,6t,\ldots\) from the first. There are at least \(\max(1,D/(3t))\) selected vertices. Their disjoint ambient \(t\)-balls inside the source box have at least \(c_d t^d\) vertices each, even at the boundary, and map into the doubled target ball around any one vertex of the simplex. Therefore
\[
                      D\le C M R^Q t^{1-d}
                                   \le C H t^{Q-d+1}.             \tag{ARQ2}
\]
The reverse chain map has support bound \(O(Ht^{Q-d+1})\) by the coordinate bounding box argument of RQ1. An image of each face tag has this bound relative to any vertex of that tag, and all the face tags of a tagged simplex contain its tag. The same induction controls the homotopy to the identity on source cubes. These fillings use ambient coordinate boxes in the source, never a filling inside a tag.

If \(N>C_0Ht^{Q-d+1}\) with \(C_0\) sufficiently large, the coefficient of a central cube in \(Q_RP_R c_K\) is one. In top degree the homotopy term supported on the boundary cannot reach it, and the source has no higher chains. Some contributing tag \(C_*\) over a top simplex \(\sigma_0\) has nonzero coefficient in \(P_R c_K\). Its whole ambient support stays in the box interior by (ARQ2) and the support bound. As in RQ1, for each target top simplex in the dual ball of radius \(\lfloor R/2\rfloor\) the small \(R_0\)-tags selected inside \(C_*\) have odd parity. Indeed each small face tag in this dual ball meeting \(C_*\) is contained in \(C_*\), because the successive incident simplices move their vertices by at most one at each step and \(R/2+R_0+3<R\). It cannot receive a term from the boundary of the source box, since a contributing boundary face would have a source vertex in that interior tag. This proves the same adjacent-fiber parity equations as in RQ1. The cap on representatives per simplex is \(C H\).

### The thin tube about each target path

Take one path of adjacent top simplices from \(\sigma_0\) of length at most \(R/2\). Connect representatives across the adjacent pair of fibers, including on the same side, whenever their small tags lie in the same tag over the common facet. All selected representatives in each such facet tag have equal total parities on the two sides. Therefore in every component of this finite graph of occurrences the parity of the number of representatives is independent of position along the path. The central sum is odd, so some component connects the two endpoints. This step is the reason a single representative at \(\sigma_0\) need not work for all paths simultaneously.

Any two representatives joined by this rule are connected in the original source by a path within the corresponding small facet tag. Hence the chosen endpoint lift is connected to one of the at most \(C H\) initial representatives inside the preimage of a target tube of radius \(R_0+2\) around the dual path. Cover that tube by \(O(1+t)\) target balls of radius \(C j_0\) by sampling every \(j_0\) steps on the path. Its entire preimage has cardinality \(O(Ht)\). Therefore the endpoint lies in a source ball of radius \(C Ht\) about one of the initial representatives. No multiplication of two large path-length bounds is needed.

There are \(\gtrsim R^Q\) target top simplices in the dual ball, whereas each source vertex can represent only \(O(j_0^Q)\) such simplices within the allowed projection error. The endpoint count gives
\[
              (j_0t)^Q\le C j_0^Q H(Ht)^d,\qquad
                      t^{Q-d}\le C H^{d+1}.
\]
Choose an integer \(t\) of order \(H^{(d+1)/(Q-d)}\) violating this bound and satisfying the initial scale restrictions. Then \(N\le C_0Ht^{Q-d+1}\), giving (ARQ1). The original, less quantitative path estimate in RQ1 is valid as well. \(\square\)


## 2. Checking RQ2 and a growing-ball consequence

In RQ2 only a uniform bound on the expected transport cost **on each edge** is used. Finite first moment of each endpoint around one preferred location is not required. Concatenation of length \(l\) costs at most \(2Kl\), by choosing couplings through the conditional distributions at their common marginals. Discreteness avoids any measurability issue. RQ2's conversion from signed transfers with uniformly bounded variation uses the path construction checked in Section 5.

For \(\delta=\epsilon/8\), a nearly maximizing packing for \(E_r\) has at most \(1/\delta\) profitable sets. If a set \(D\) of diameter \(4T\) and mass \(\ge\epsilon/2\) meets \(q\ge1\) such sets, merging them with \(D\) gains the missed mass plus \((q-1)\delta\). If it meets none the gain is at least \(\epsilon/2-\delta\). Since the enlarged diameter is at most \(4T+2r\), a difference less than \(\epsilon/40\) at scale \(8T\) and approximation error at most \(\epsilon/200\) force one meeting set with missed mass strictly below \(\epsilon/30\). Intersect this one set with \(D\) to obtain the desired subset.

The atom propagation estimate actually gives \(4Kdl/T\le\epsilon/25000\) for the \(T/2\)-ball, leaving the stated slack. A coupling between neighboring labels loses at most \(2K/J_0\le\epsilon/500\) at the jump threshold. The compact high-mass choices therefore meet along a short transport, yielding the regular-map constants in RQ2. Either RQ1 or ARQ1 bounds the side of this label cube polynomially. In estimating the change in \(E_r\) at another label, one must merge overlapping \(T\)-neighborhoods of the \(8T\)-sets. Their merged diameters are at most \(10T/\delta\), and the total loss bound \(2Kdl/T\) is for the entire transport, without another factor of \(1/\delta\). These checks prove the minimum increase by \(\epsilon/50\) and the iteration count in RQ2. Its double-logarithmic estimate follows by iterating a fixed polynomial \(O(1/\epsilon)\) times. In the necessary lower bound on the variation for signed transports, the exponent may depend on the atom threshold.

**Corollary ARQ2.** In the hypotheses of (RQ3) with bounded \(C_*,K\), let \(b_N\ge1\), and assume \(\log(2+b_N)=o(\log N)\). Then
\[
          \min_{p\in K_N}\sup_{y\in Y}\mu_p(B_Y(y,b_N))
              \le \frac{C}{\log\big(\log(2+N)/\log(2+b_N)\big)}
                      \quad\text{for all sufficiently large }N .    \tag{ARQ3}
\]
For example one may take \(b_N=\exp(\sqrt{\log N})\), retaining order \(1/\log\log N\). In particular for a full angular operator system the corresponding bound on the amplitude norm in every such ball for some Fourier character is the square root of the right side. Moreover for every \(\epsilon>0\) there is \(\gamma(\epsilon)>0\) such that for large \(N\) some label places mass \(<\epsilon\) in every ball of radius \(N^{\gamma(\epsilon)}\).

**Proof.** Rerun RQ2 under the hypothesis of mass \(\epsilon\) on a radius-\(b_N\) ball about some \(y_0\) for each label. One may use any smaller threshold if a supremum is not attained. Start \(r_0=\lceil b_N\rceil\). In the first atom propagation argument transport this restricted mass, replacing the Markov threshold \(T/2\) by \(T/2-b_N\ge T/3\). The constants still leave the required \(99\epsilon/100\). No later argument uses the initial radius being zero. Consequently
\[
 \log(2+N)\le \exp(C_0/\epsilon)
                   \log\big(C_1(2+b_N+K+C_*+\epsilon^{-1})\big).
                                                                    \tag{ARQ4}
\]
With fixed \(K,C_*\), divide by \(\log(2+b_N)\) and take another logarithm. The right side is then bounded by \(C_2/\epsilon\), giving (ARQ3). For the final assertion take \(\gamma(\epsilon)<\tfrac12\exp(-C_0/\epsilon)\) and use (ARQ4) directly. \(\square\)

## 3. Why an averaged edge cost cannot replace the uniform one

**Theorem ARQ3.** Fix \(d\ge3\), \(Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3}\) and \(Q=d+1\). For every \(p<Q/d\) with \(p>0\), there exists an injective assignment \(u\mapsto y_u\) from \(\mathbb Z^d\) to \(Y\) with
\[
     \sum_{\substack{u,v\in[-N,N]^d\\\|u-v\|_1=1}}
                    d_Y(y_u,y_v)^p\le C_p(1+N)^d
                                  \qquad(N\ge1).                 \tag{ARQ5}
\]
It gives probability measures \(\mu_u=\delta_{y_u}\) of occupancy one having no delocalization whatsoever, although even the mean of some powers greater than one of their neighboring transport costs is bounded on all centered cubes. This does not satisfy the bounded-jump hypothesis in RT or the uniform edge bound of RQ2.

**Proof.** Write group coordinates \((x,y,z,w)\) with law given by addition and the term \(xy'\) in the central coordinate \(z\). The dilation \(\delta_B\) multiplies \(x,y,w\) by \(B\) and \(z\) by \(B^2\). Put \(B=3^d\), \(D=3^Q\), so \(B^Q=D^d\). Use balanced base-\(D\) digits for each source coordinate, the unique finite expansion with digits from \(-(D-1)/2\) to \((D-1)/2\). There are \(D^d\) digit vectors. Choose any bijection sending the zero digit to the identity from these vectors to the set \(S\) of group elements with horizontal coordinates \(x,y,w\) in the balanced base-\(B\) digit interval and \(z\) in the balanced base-\(B^2\) interval.

Each group element has a unique expression \(\delta_B(g)s\) with \(s\in S\). Reduce its horizontal coordinates first to determine the low horizontal digits. Subtract from the central coordinate the product of the high \(x\)-coordinate after scaling and the low \(y\)-digit, then reduce the result modulo \(B^2\). This determines the central digit and then \(g\). Given a source vector with digit images \(s_0,\ldots,s_l\), assign the product
\[
                       y_u=\delta_{B^l}(s_l)\cdots
                                      \delta_B(s_1)s_0 .
\]
The division property proves injectivity by successive stripping of low digits. The group word length of each factor at position \(j\) is \(O(B^j)\), since the central powers of size \(O(B^{2j})\) cost \(O(B^j)\) by a rectangular commutator and a remainder of size \(O(B^j)\). Horizontal moves cost \(O(B^j)\), and correcting their central error has the same bound.

For neighboring source vectors with highest differing digit \(j\), cancel the shared higher factors on the left. The jump is at most \(C B^j\) by a geometric sum. For \(j\ge1\) the incremented coordinate crosses a boundary in its balanced base-\(D\) residue interval modulo \(D^j\). Its absolute value before or after the move is at least \((D^j-1)/2\). In the centered cube the number of possible boundary crossings in that coordinate is at most \(C(1+N)/D^j\), since no crossing is possible for \(D^j>2N+1\). The other coordinates have at most \((2N+1)^{d-1}\) choices. Summing over all coordinates and signs bounds the total by
\[
                       C(1+N)^d\sum_{j\ge0}(B^p/D)^j .
\]
The series converges exactly for \(p<Q/d\). This proves (ARQ5). \(\square\)

With a point mass at each location this example permits a direct positive transfer of large jump length. It does not construct finite-propagation signed transfers with extra intermediate states and uniformly bounded occupancy of these intermediate states. Thus it does not decide the geometric existence question of NI.


## 4. Stationarity, drift, and the entropy estimate in RT

Stationarity in RT refers to the probability law on rooted marked configurations, with locations given relative to the root by left translation. For the finite-box sampling proof a bounded displacement mark from an edge lies in a fixed finite set, as do relative integer labels. Retain zero-probability edges when passing to a limit. Finite-ball incidence relations therefore stabilize and the row-sum and reversal identities pass by bounded continuity for each fixed local test. Reversal for the box average has a boundary error \(O(1/N)\) in the positive coupling case, since the mass per label is one and the allowed label steps have unit length. An orthant can use boxes contained in its interior. Regularity of the location map survives since any finite violation occurs in a finite rooted ball.

The initial conditional increment computation with weights \(1/(2d)\pm v_j/2\) gives label drift \(v\) and horizontal drift \(Bv\) after projection onto the common invariant sigma field \(\mathscr I\). A bounded invariant function times a bounded test may be moved through each stationary kernel, justifying even velocities depending measurably on \(\mathscr I\). All coefficients are positive in the allowed range, so this invariant sigma field remains the same. For a shift-invariant path event, the conditional probability \(u\) given its starting marked configuration satisfies \(K_v u=u\). By stationarity
\[
             \mathbb E|u(Z_1)-u(Z_0)|^2=0.
\]
The martingale of the event conditional on successive finite prefixes is \(u(Z_j)\), by invariance and the Markov property. Its limit equals the indicator, proving the identification of invariant events in RT. The centered edge increments have bounded martingale differences. Their averages vanish by Chebyshev and Borel–Cantelli on square lengths, then by boundedness on intervening lengths. Applying the stationary ergodic theorem to the conditional means proves the almost-sure horizontal and label velocity laws. If the rooted state does not distinguish symmetric edges, adjoin the relative marked edge increment on each transition. Endpoint displacements depend only on these data, and the argument on invariant events still applies.

In the central coordinate the area correction on a straight segment is \(o(R^2)\). Indeed \(x_j=jBv+e_j\) has \(\sup_{j\le R}|e_j|=o(R)\), and the bounded horizontal increments give this order for the terms \(\sum_j[e_j,x_{j+1}-x_j]\). The remaining sum \(\sum_j j[Bv,e_{j+1}-e_j]\) is bounded by \(O(R)\sup |e_j|\) by summation by parts, since the drift commutes with itself. These bounds hold for every prefix. Finite concatenations converge in probability by the same stationary starting law on each segment and continuity of the group law.

For (RT1), one may restrict to a positive-probability invariant set where a fixed list of brackets spans the offending dimension \(l\) with smallest singular value uniformly bounded below. The number of instructions is at least \(c a^{d+2l}\). The \(a^{-2}\) mesh for one side of each rectangle gives separation \(c/a\) in the square-root central metric when the label endpoints agree after scaling, and the label grid gives that separation in the remaining cases. The limit endpoints for a given instruction may depend on the marked root through the invariant matrix \(B\). This is allowed because the decoder conditions on the marked configuration. Taking \(H=\lceil C a\rceil\), the total remaining tail length of instructions is at most \(k R_j/(H-1)\); a uniform choice of \(C\) makes its displacement less than one fifth of the separation at each scale.

It is important that earlier random paths are revealed sequentially to the decoder. With \(U_j=(I_j,P_j)\), initial configuration \(\mathcal E\), and final endpoint \(Z\), one has
\[
 \mathsf H(Z\mid\mathcal E)\ge
    \sum_j \mathsf I(Z;U_j\mid\mathcal E,U_{<j})
       \ge\sum_j\mathsf I(Z;I_j\mid\mathcal E,U_{<j}) .
\]
Here \(\mathsf I\) denotes conditional mutual information. A path may be stored by its bounded displacements at fixed finite length. It need not be inferred from \(Z\). The magnitude of an individual instruction's average decoding error suffices by the elementary entropy bound using its error bit. No simultaneous high-probability event across all stages is required. At fixed graph the pair of relative endpoint label and location has at most \(C R_1^Q\) possibilities by the fixed location fiber bound. Integer scales, the order of limits in the proof and conditioning on the invariant event are all consistent. This verifies \(d+2l\le Q\).

The kernel-direction proof of (RT2) also works if the label drift is any invariantly chosen vector of fixed positive norm \(u\) with zero horizontal drift. For each fixed \(m\), the \(m\) centers spaced at \(L\) successive moves have pairwise label gaps at least \(uL/2\) with probability tending to one. They lie within location radius \(L\) from the initial location on the same event. The sum of volumes of their disjoint state balls of radius \(cL\) is at most \(C L^Q\), independently of \(m\). Outside this event use the bound \(m C L^Q\). Stationarity yields the required vanishing expectation by taking \(L\to\infty\) first. For \(Q=d+1\), the positive-mass event of an infinite component over a bounded label ball would yield order \(R^{d+1}\) expected volume by disjoint label neighborhoods from \(cR^d\) terminal labels. Positivity of transitions and stationarity at each label step suffice. The event of reaching distance \(l\) in the retained graph while staying in the prescribed label ball is a finite-ball event. The closed-event argument and the order of limits for the uniform density conclusion therefore hold even when some transition probabilities vanish in the limit.

## 5. Signed transitions in RT4

For a single pair of countable probability fibers with absolutely summable signed transport, the source-to-sink construction gives a coupling with expected number of traversed internal edges bounded by total variation. A precise induction is to let \(a_e(N)\) be the expected number of traversals of an oriented edge \(e\) in the first \(N\) steps. If the assigned nonnegative flow is \(c_e\), the source edges have \(a_e(N)\le c_e\). At an interior vertex \(z\), every departure is preceded by an arrival, and all outgoing choices are proportional to \(c_e\). Thus
\[
              a_e(N+1)\le
             \frac{c_e}{\sum_{e'\ {\rm out\ of}\ z}c_{e'}}
                        \sum_{e'\ {\rm into}\ z}a_{e'}(N)
                         \le c_e .
\]
Zero-flow vertices may be skipped. Summability bounds the expected path length including both external edges. Hence the path terminates almost surely, and the individual upper bounds on sink edges with total capacity one must all be equalities. This proves exact marginal matching and the expected cost estimate. It gives no uniform bound on path length.

At an interior label both incident signed margins in each coordinate sum to \(w_a\). Thus the row of \(J_i\) sums to zero, as does its column by antisymmetry. In the label drift the perturbation from the two orientations contributes \(2(w_a/D(a))v_i\), with the same sign from both. Scaling by the cutoff \(\theta_j\) in the box average perturbs the reversal of \(P_v,P_{-v}\) by at most a constant times the lattice Lipschitz constant of the cutoff. The absolute mass bound used here is the mean over the cube in (RT4), and both endpoints of every nonzero cutoff difference can be kept inside that cube. The lower normalization is of order the number of labels because \(\theta_j=1\) in the chosen inset and \(D(a)\ge w_a\). At the limit \(P_v\) and \(P_0\) have the same positive edges, including when some entries vanish in the limit. On \(\alpha=2\mathbb E[s\mid\mathscr I]\ge t>0\) choose velocities \(v=u/\alpha\) with \(\|u\|_\infty\le t/4\), strictly inside the allowed range. Conditioning on this invariant event preserves stationarity. On \(\alpha=0\), \(s=0\) almost surely, so restricting first to \(\alpha\ge t\) and then letting \(t\downarrow0\) proves (RT5) by the uniform volume bound.

For the final contradiction preserve the \(w\)-law on each intermediate label by using the genuine path coupling just proved. Each intermediate label in a prescribed coordinate path is a fixed translate of the starting label. Averaging over the inset of starting labels bounds total path cost by \(C_\eta R\), independently of the displacement of size at most \(R\), with the label side length sent to infinity at each fixed \(R\). The translated inset contains all but fewer than \(\delta |U_j|/2\) labels. Thus an asserted bad weight \(\delta |U_j|\) leaves at least \(\delta/2\) probability of a long component at the terminal state. The Markov bound loses at most \(\delta/4\) on imposing a sufficiently large fixed multiple of \(R\) as length cap. The disjointness comes from terminal label distance \(>2T\), not from any independence of these choices. The cutoff-weighted expectation of \(s\) times the retained graph ball volume dominates the inset contribution since \(sD=w\) and all contributions are nonnegative. This proves the contradiction for \(Q=d+1\).


## 6. The pointed-limit arguments in RL

The lifted flag-cycle construction in RL uses connected components defined by the nonzero coupling edges. Consequently a tag over a single label is a singleton. Extra edges of \(A\) contribute to the ambient metric and the box component in the proof. Even with signed edge weights, summing the margins over a finite component on a face gives the same positive total of state weights above all its vertices. It is this positive total which weights the projected cycle. Individual signed flows do not themselves enter the top coefficients. The required one-cube bound gives finite tags and a common small scale for the chain maps. At the second, larger box the use of the \(D\)-power of the ambient graph in a target tag causes no boundary leakage once the buffer includes \(D\operatorname{Lip}(\pi)\) in addition to the homotopy and reverse-map support radii.

The resulting transfer data live within a uniformly bounded distance of each state at every fixed radius. Their **existence**, rather than their actual coefficients, passes to a pointed limit. For fixed radius one retains a finite pattern of distances and incidences, so a solution to the signed equations with nonzero total on any representative of this pattern works on every copy. This avoids an unjustified positive lower bound on a coefficient going to a limit. Extraction with real totals is valid since if at least two separated components have nonzero totals and their sum is nonzero, one such component can be chosen with nonzero complement. A cut isolating that component propagates two nonzero totals and reduces the fiber cap. The resulting quasi-section has fixed projection error \(C_0\), even when its edge constant is larger, by the small-scale tag locations.

For the final choice of pointed limit minimize the integer
\[
                      \sup_y \# f^{-1}(B_Y(y,C_0))
\]
over all recentered limits. A violation of any proposed upper bound on this number is witnessed by a finite configuration, so the minimum persists under a further recentering limit, and iterated limits can be diagonalized back to the original class. If the quasi-section were not coarsely dense, recentering in arbitrarily large holes would reduce the integer. Indeed every fixed finite-radius neighborhood of such a center misses the section, while each \(C_0\)-ball in the target already has its section representative. If the limiting fiber ball attained the old maximum, its whole finite witness could be reproduced in such a hole and the section would add another representative to the same fiber ball. This contradiction gives coarse density. Path lifting in the label graph is local, so it passes to the limit and proves the large-scale quotient conclusion. In the nilpotent application the fixed additive errors in that quotient disappear on rescaling. Surjectivity on the appropriate balls survives at a differentiability point because witnesses stay in a common compact ball under the blowup.

For RL2 the use of [NC](nil_collapse.md) is only at a **fixed** label radius for each desired extraction scale. The bound on the distance to an appropriate finite box component need not be uniform in this radius. Its dependence is harmless because all limiting assertions first freeze the scale. For the signed variant the exterior application uses a path lift on the nonzero coupling edges, which follows from positive marginal sums, even for negative individual entries. This checks the interface to NC while taking its quantitative exclusion and the differentiation theorem in RL as input. The conclusion does not turn the weighted negligibility of bad components in RT into uniform boundedness of all components.


## 7. Stationary displacement in higher step

The information estimate gives a higher-step extension with the same hypotheses on positive stationary kernels. Use a cocompact lattice \(Y\) in a stratified nilpotent Carnot group \(G\) with layers \(V_1,\ldots,V_s\), dilations of weights \(1,\ldots,s\), and homogeneous dimension \(Q=\sum_j j\dim V_j\). Use first-kind exponential coordinates and the same regular location map and label moves as RT. Let \(B:\mathbb R^d\to V_1\) be the conditional horizontal drift map there. For \(j\ge2\) let \(l_j\) be the dimension of the span of length-\(j\) iterated brackets of its columns. In particular this span is contained in \(V_j\).

**Theorem ARQ4.** Almost surely
\[
                       d+\sum_{j=2}^s j l_j\le Q .               \tag{ARQ6}
\]
If \(\ker B\ne0\) almost surely then the ball volume estimate (RT2) holds in this generality. In particular if \(Q=d+1\) and the first layer has dimension \(<d\), the image of \(B\) is abelian and the fixed-label-radius infinite-component exclusion and weighted upper-density conclusion of RT hold unchanged. The signed bounded-mean version RT4 holds as well for the same \(Q=d+1\) and first-layer condition.

**Proof.** A homogeneous left-invariant Carnot distance at the identity is comparable to \(\max_j |x_j|^{1/j}\) on exponential coordinates, by dilating to the compact unit set of that expression. The number of lattice points in a ball of radius \(R\) is \(O((1+R)^Q)\) by disjoint translates of a small neighborhood of the identity and the volume scaling of dilations. The same arguments use a word metric on the lattice since the relative increments of one step form a fixed finite set and the word ball lies in a Carnot ball of comparable radius.

We give the deterministic estimate transferring a horizontal law of large numbers to all coordinates. A straight stochastic segment consists of bounded group increments \(g_i\) whose horizontal partial sums \(x_k\) satisfy \(\max_{k\le R}|x_k-ku|=o(R)\) almost surely, with \(u=Bv\). For the rescaled product write \(z_j(k)\) for its layer-\(j\) logarithm after \(k\) increments \(\delta_{1/R}g_i\). The first layer is \(z_1(k)=x_k/R\). In the finite bracket expansion of the logarithm of a product the change of the \(j\)-th layer at one step, \(j\ge2\), has the form
\[
 z_j(k+1)-z_j(k)
   =R^{-1}F_j(z_1(k),\ldots,z_{j-1}(k))\,X_{k+1}
       +O(R^{-2}),
\]
where \(X_{k+1}\) is the unscaled horizontal increment and \(F_j\) a polynomial linear operator on the horizontal variable. Indeed all contributions with a higher-layer new input, or at least two new inputs, cost \(O(R^{-2})\). The remaining brackets have exactly one new input of degree one and all earlier layers of degree \(<j\). The error is uniform once the earlier layers are bounded. Inductively each \(z_j\) is bounded uniformly and successive values differ by \(O(1/R)\). Thus the coefficient \(F_j\) has uniformly bounded total variation on the segment. Summation by parts against the partial sums of \(X_i-u\) permits replacing \(X_i\) by \(u\) with cumulative error \(o(1)\), uniformly over prefixes. If all intermediate layers below \(j\), other than the horizontal one, are \(o(1)\), then
\[
            F_j(z_1(k),\ldots,z_{j-1}(k))u
                     = F_j((k/R)u,0,\ldots,0)u+o(1)=o(1).
\]
All brackets of parallel vectors vanish. This starts with \(j=2\) and proves the uniform \(o(1)\) assertion for every higher layer. The scaled straight segment therefore converges to \(\exp(u)\). Fixed concatenations converge in probability as in RT.

If (ARQ6) fails on a set of positive measure, choose an invariant positive-measure subset where for every relevant \(j\) a fixed selected list of \(l_j\) brackets is independent, with coefficient map bounded below by a common positive constant. There are finitely many bracket words in each degree of a fixed generating list. Given a selected bracket, the nested group commutator of horizontal exponential segments, with the same bracketing, has no lower components and has exactly that bracket times the product of the scalar velocities in its first nonzero layer. This follows by the same finite bracket expansion. The label displacement of this instruction in the scaling limit is zero. Choose all velocities but one to be fixed small positive constants. Vary the last over a grid of mesh \(a^{-j}\) in a small interval, independently for all selected brackets. Every required inverse uses the reversed list with opposite velocities. Individual segments have the same fixed length \(R\). Prepend the \(d\)-dimensional horizontal label instruction of mesh \(1/a\) from RT. All velocities stay inside the stationarity range.

There are at least \(c a^{d+\sum_{j\ge2} j l_j}\) instructions with at most a fixed number of segments, independent of \(a\). Distinct initial label terms separate by \(1/a\). Otherwise take the first layer \(j\) where the grid choices differ. All earlier instructions agree. In the difference of the group endpoints the first possibly different layer is \(j\), and its difference is exactly the linear combination of the chosen independent brackets with the corresponding coefficient differences. Conjugation by fixed prefixes or suffixes cannot change this first differing layer. Its size is at least \(c a^{-j}\), giving Carnot separation at least \(c'/a\). Higher layers do not affect the lower bound.

Insert this alphabet and separation into the conditional entropy argument of RT verified in Section 4. The endpoint budget remains \(Q\log R_1+O(1)\). Letting the number of stages grow first and then increasing \(a\) and decreasing the tolerated error yields (ARQ6), a contradiction. The argument for (RT2) uses only straight motion in a horizontal kernel direction, now proved for every step, and upper volume \(O(R^Q)\). Thus the finite-component and upper-density arguments transfer verbatim. In the signed setting of RT4 repeat the construction for the conditional rescaled drift on \(\alpha\ge t>0\) and use the positive-path transfer of Section 5 to return to the original measures. \(\square\)
