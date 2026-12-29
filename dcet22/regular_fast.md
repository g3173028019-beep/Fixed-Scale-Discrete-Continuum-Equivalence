# EF. A translation with an infinite orbit is slow at almost every label

## 1. Geometric statement

Use the critical location group \(Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3}\), \(d\ge3\). The proof also works for any nonabelian torsion-free finitely generated nilpotent group of growth degree \(Q=d+1\). An incidence graph here has a regular location map \(f:A\to Y\) and a 1-Lipschitz label map \(\pi:A\to\mathbb Z^d\) lifting lattice paths at unit cost as in [EC](regular_escape.md). We require no weights, transport equations or endpoint congestion. Suppose \(g\) is a label-preserving automorphism with an infinite orbit. Fix any origin \(a\). For each fixed \(L\ge1\),
\[
  \#\{\pi(x):x\in B_A(a,R),\ d_A(x,gx)\le L\}=o(R^d).
                                                                    \tag{EF1}
\]
The same conclusion holds with the number of \(\langle g\rangle\)-orbits of such states on the left, and the number of individual states is \(o(R^{d+1})\). The statements are uniform for fixed upper bounds on \(d_A(a,ga)\), the location jumps and multiplicity. The bounded-displacement condition need not be realized near the origin for more than a single label.

## 2. A Euclidean factor at short orbits

Call \(x\) fast at level \(L\) when \(d_A(x,gx)\le L\). By [EC1](regular_escape.md), which only uses regularity, lifts and the automorphism, there exists a constant \(c>0\) independent of the origin, automorphism and state such that
\[
                       d_A(x,g^j x)\ge c|j| .
\]
All fast points have \(|B_A(x,r)|\ge c_L r^Q\) for \(r\ge1\). Indeed translate a lifted label ball of radius \(r/2\) through \(0,\ldots,\lfloor r/(2L)\rfloor\) powers of \(g\). Fast points are invariant under both signs of powers. Define an integer height
\[
                   H(x)=\left\lfloor\inf_{j\in\mathbb Z}
                             \{j+c^{-1}d_A(x,g^j a)\}\right\rfloor .
\]
The expression under the floor is finite by the lower displacement bound at \(a\). It is \(c^{-1}\)-Lipschitz and takes value zero at \(a\). Its floor is Lipschitz on the integer metric. We have \(H(gx)=1+H(x)\).

Let \(B=A/\langle g\rangle\) be the graph of orbits with edges induced by \(A\). Quotient distances are
\[
                  d_B([x],[y])=\min_{j\in\mathbb Z}d_A(x,g^j y)
\]
by successive path lifting. The label map descends to a 1-Lipschitz quotient \(\bar\pi:B\to\mathbb Z^d\) with the same path-lifting property. In particular \(|B_B(b,r)|\ge c_0r^d\) at every vertex. At the root \([a]\), the upper bound is \(C_a r^d\) for \(r\ge1\) by EC. Indeed every orbit meeting the radius-\(r\) ball has at least \(c_a r\) representatives within distance \(2r\) of \(a\), by translating with powers of cost at most \(r\) from \(a\). The constant only requires the specified bound on \(d_A(a,ga)\). At any fast orbit this gives the same upper bound with the common constant \(C_L\).

Above any fast orbit \(b\), let \(x_b\) be its unique representative with \(H=0\). The map
\[
                    (b,j)\longmapsto g^j x_b
\]
is uniformly bi-Lipschitz on the fast orbits times \(\mathbb Z\), with the sum metric. For the lower inequality use the Lipschitz projection and height. For the upper one take the nearest translate of \(x_{b'}\) to \(x_b\). Its height in absolute value is at most \(\operatorname{Lip}(H)d_B(b,b')\). Adjusting that height by one costs at most \(L\). This proves the upper bound at height zero, and equivariance gives it at all heights.


## 3. A blow-up on the fast set

Suppose along radii \(R_i\to\infty\) there are at least \(\epsilon R_i^d\) fast orbits in the quotient root balls of radius \(R_i\). Pass to a pointed limit of the orbit graphs at scales \(1/R_i\), centered at \([a]\), with label maps centered and scaled by the same factor. The needed compactness follows directly from the two volume bounds above. For each fixed \(S,r>0\), any \(rR_i\)-separated set in the ball of radius \(S R_i\) has cardinality at most \(C_a(1+S/r)^d\) for large \(i\), by disjoint balls at one third the separation. Stabilizing distance tables on nested finite nets and completing gives a proper limiting space \(Z\). The induced map \(P:Z\to\mathbb R^d\) is a Lipschitz quotient, by lifting approximate labels at every center with their required distance bounds. Simultaneously take the Hausdorff limit \(E\subset\overline B_Z(o,1)\) of the fast orbits inside the tested balls. Keep a weak local limit \(\mu\) of counting measures scaled by \(R_i^{-d}\), by extracting on increasing bounded neighborhoods with common mass bounds. In particular \(\mu(E)\ge\epsilon\), by testing closed neighborhoods of the limiting compact set.

On every fixed small ball centered on \(E\) there are two-sided bounds \(c r^d\le\mu(B(z,r))\le C_L r^d\), transferred from the discrete volume estimates by using slightly smaller and larger radii at approximating fast centers. The lower bound holds at every center of \(Z\). At \(\mu\)-almost every point of \(E\) the fraction of mass outside \(E\) tends to zero. For detail, a disjoint-ball selection at bad centers, using the upper estimate on fivefold enlarged balls and the lower estimate at the original radii, bounds the mass of bad centers by \(C\mu(O\setminus E)/\eta\) for any open neighborhood \(O\) and bad fraction \(\eta>0\). Taking decreasing open neighborhoods proves the density assertion. At such a density point the global lower bound implies that the fast set approximates every point in every bounded ball of the next rescaling, since an omitted relative ball would have a fixed positive proportion of the mass.

Pass jointly in the original scaling to the location maps on the fast orbits times \([-2R_i,2R_i]\), sending \((b,j)\) to \(f(g^j x_b)\) and translating the target to put \(f(a)\) at the identity. The scaled location group limits to its Carnot completion \(G\), by [Breuillard and Le Donne, Theorem 2.2](https://arxiv.org/pdf/1204.1613#page=5). The maps are uniformly Lipschitz at these scales. Their images stay bounded on bounded scaled sets since the height adjustment from the base ball is uniformly controlled on fast orbits. More explicitly, each such orbit has a representative within \(R_i\) of \(a\), with height at most \(\operatorname{Lip}(H)R_i\). Adjust its height at cost at most \(L\) per step. Taking limits on dense nets gives a Lipschitz map
\[
                     F:E\times[-2,2]\longrightarrow G .
\]
This map has a uniform packing bound. For any \(r>0\), any collection of points pairwise farther than \(r\) mapping into a single ball of radius \(r\) has bounded cardinality independently of \(r\). Indeed discrete representatives of any finite such list have mutual distances at least \(c' rR_i\) in \(A\) for large \(i\), by the bi-Lipschitz product bound. Each has \(\gtrsim_L (rR_i)^Q\) states in a ball of sufficiently small fixed relative radius by fastness. These balls are disjoint, but their images lie in a single radius-\(O(rR_i)\) group ball with uniformly bounded point multiplicity. The same argument works with fixed changes of either radius.

Take a further tangent at a density point of \(E\) and height zero, with target rescaled by Carnot dilations after translation. The two volume bounds above give compactness at this center by the same separation argument. The whole tangent space \(Z'\) is approximated by points of \(E\), as just proved. Thus the limiting maps are a Lipschitz quotient \(P':Z'\to\mathbb R^d\) and a Lipschitz map \(F':Z'\times\mathbb R\to G\) with the same packing bound up to fixed factors. The tangent has \(O((1+1/r)^d)\) balls of radius \(r\) covering its radius-two ball.

For almost every \(u\), the fiber of \(P'\) in the closed radius-two ball is finite. Cover that ball by \(O(r^{-d})\) balls of radius \(r\), count in label space the corresponding balls of radius \(\operatorname{Lip}(P')r\) containing \(u\), and apply Fatou as \(r\downarrow0\). The integrals are bounded and any finite sublist of a fiber is counted separately at small radii. The label image of the radius-one ball contains a Euclidean ball. For some \(\eta>0\) a positive-measure set of labels there has fibers in the larger ball separated by at least \(\eta\). Measurability follows by testing pair distances in closed intervals exhausting \((0,\eta)\) in the compact ball. Cover the smaller ball by finitely many compact pieces of diameter below \(\eta/4\). Choose one piece and a positive-measure set \(U\) of its labels with the separation condition and sufficiently small diameter. On this set the unique section \(s:U\to Z'\) into the piece is bi-Lipschitz. A nearby label has a lift within \(\min(1,\eta/2)\) of the original point, hence in the larger ball, and therefore equals the selected lift by separation. The other inequality follows by Lipschitz continuity of \(P'\).

Finally apply the derivative argument of [NC, Section 4](../dcet21/nil_collapse.md) to \(F'(s(u),t)\) on the positive-measure Euclidean set \(U\times[0,1]\) of dimension \(Q\). Extend the horizontal components as Euclidean Lipschitz functions and take a density point of differentiability. A subsequential blow-up has domain \(\mathbb R^Q\), since the domain becomes dense in bounded balls. It has uniformly finite fibers by the packing bound and horizontal projection equal to a linear map of rank less than \(Q\), by nonabelianity. A line in its kernel maps to a Lipschitz curve with constant horizontal projection. Such a curve is constant by the higher-layer Hölder argument in NC, contradicting finite fibers. This proves the orbit count \(o(R^d)\). Each orbit has \(O(R)\) states in the tested ball by (EC1), so both the state count and (EF1) follow. \(\square\)


## 4. A finite-mean multiplicity limit

Suppose in addition that \(A\) satisfies the finite-component balance of EC. Then existence of a single escaping \(g\) yields a random pointed limit graph \((A_\infty,o)\) with the same regularity and lifting bounds, whose label fibers are almost surely **all finite** and satisfy
\[
              \sup_{p\in\mathbb Z^d}\mathbb E
                           |\pi_\infty^{-1}(p)| <\infty .         \tag{EF2}
\]
Moreover, for some constant \(c'>0\) and \(E=Q(1+Q(2d+2))\),
\[
         \mathbb P\{|\pi_\infty^{-1}(0)|\ge t\}\ge c't^{-dE}
                           \qquad(t\ge1).                         \tag{EF3}
\]
In this statement including (EF3) take the Heisenberg product of EC. The assertions are about the random graph with the label origin re-centered at the chosen state. No invariance under an arbitrary selection of neighbors of a given label is assumed.

**Proof.** For every \(R\) choose the origin label \(p\) uniformly in \(\Lambda_R=\pi(a)+[-R,R]^d\) and a state \(x_p\) at distance at most \(dR\) from \(a\) above \(p\). Use the root \(x_p\), subtract \(p\) from the labels, and left-translate the locations to set the new origin to the group identity. Extract a distributional subsequential limit of these uniformly locally finite rooted graphs with finite edge marks for both types of increments. For every fixed integer \(s\), with probability tending to one no two states of \(B_A(x_p,s)\) belong to the same \(g\)-orbit. Indeed if \(x,g^j x\) belong, \(j\ne0\), then by (EC1) one has \(|j|\le 2s/c\). For each such fixed \(j\), (EF1) applied to \(g^j\) bounds by \(o(R^d)\) the possible labels of \(x\) inside \(B_A(a,dR+s)\). Each label leaves only boundedly many possibilities for \(p\).

Fix \(v\in\mathbb Z^d\). Except on this negligible event the number of states above \(p+v\) in \(B_A(x_p,s)\) is at most the number of orbits above that label meeting \(B_A(a,dR+s)\). Summing over \(p\) gives \(O(R^d)\) independently of \(v\) and of the fixed \(s\) when \(R\ge s\). On the rare event the count is bounded in terms of \(s\). Taking \(R\to\infty\) and then \(s\to\infty\) proves (EF2) by monotone convergence. The finite-component balance passes to this limit as in EC2. Since every label fiber is finite, all components over every fixed finite label box are finite.

To see the lower tail without any assumption on stationarity of the chosen lifts \(x_p\), fix \(t\ge1\). Choose \(l\le C(1+t)^E\) sufficiently large that any finite component of the incidences over a label cube of half-side \(l\) has at least \(t\) states at one of its labels, by [PF1](../dcet21/power_final.md). The number \(l\) is fixed while \(R\) tends to infinity. Use the component over the cube centered on \(p\) through \(x_p\). If its size exceeds \(t(2l+1)^d\) then its rooted ball up to radius \(\lceil t(2l+1)^d\rceil\) already contains \(t\) states at some label, by connectedness and counting. Otherwise the same radius covers the entire component and PF1 applies. Thus a deterministic bound \(s(t)\) works from every \(x_p\).

To obtain the lower tail at the **root label**, adjust the initial selection. A state chosen at a nearby label need not belong to the same finite component. For fixed dyadic \(j\) use \(t=j\) and choose disjoint cubes of half-side \(l\) inside \(\Lambda_R\), numbering at least \(cR^d/(1+l)^d\) for large \(R\). Each center has a lift within \(dR\) of \(a\). As proved above, the cube has a label with \(j\) witnesses within radius \(s(j)\) of this lift. Choosing one witness as the root costs at most \(dR+s(j)\) from \(a\) and puts all witnesses within \(2s(j)\) of it. Call this threshold available at such labels. The preceding mean estimate still holds for any selection of roots within \(2dR\) of \(a\), by using \(2dR+s\) in its proof.

For dyadic \(j\le j_{\max}(R)\) and each root label, choose a state satisfying the largest available dyadic threshold with its stipulated radius, whenever the state lies within \(2dR\) of \(a\). Take \(j_{\max}(R)\to\infty\) so slowly that \(s(j_{\max}(R))\le R\), increasing the radii to be nondecreasing. The number of labels where a much larger threshold \(j'\ge J\) can have been chosen is at most \(C R^d/J+o(R^d)\) for every fixed \(J\) if all witnesses are in distinct \(g\)-orbits. The radii can be made sufficiently slow that this distinctness fails for only \(o(R^d)\) labels: for each fixed maximal threshold it follows from (EF1) and (EC1), so diagonalize. Every label with a large chosen witness set then accounts for at least \(J\) orbits in \(B_A(a,(2d+2)R)\), proving the count.

For any fixed \(t\) choose the next dyadic threshold \(j\ge t\). At least \(c(1+t)^{-dE}R^d\) root labels have that threshold or a larger one available. Choose a fixed \(J\) so large that the preceding upper bound for thresholds exceeding \(J\) is smaller than half this number. On the remaining labels the selected witness list has at least \(t\) states and lies in radius \(2s(J)\), fixed before passing to the limit. This yields (EF3) by stabilization. \(\square\)
