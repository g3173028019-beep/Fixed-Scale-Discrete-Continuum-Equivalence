# Compact multiplication errors on a finite-dimensional Euclidean lattice

27 December 2026. This note refines the geometry of [K and K-flat](kernel_sparse.md), using the balanced lattice hierarchy of [D1–D2](duality_max.md). The stronger lower bound in [KF](kernel_freedom.md) applies to these realizations. This version treats long, individually fixed positive steps. [KT and KTQ](kernel_anytime.md) extend the construction to any specified positive time, with the same lattice dimensions.

**Theorem KL.** Let \(Y\) be a flat \(d\)-torus or its smooth quotient by a finite isometry group. Fix a complete finite Laplace cutoff \(s>0\) containing nonconstants. For every sufficiently large positive heat time, every \(a>0\), and each integer \(n\ge 8d+3\), there is a positive probability on all of \(a\mathbb Z^n\), and a reversible positive semidefinite stochastic matrix containing every nearest-neighbor edge and loop, with a uniform finite jump bound, having the following properties.

1. Its entire corresponding cutoff agrees with the prescribed one by a unital real isometry, with the correct restricted transition. Every stationary word, of every length in this band, agrees exactly for all strictly positive integer gaps.
2. All forced errors \(L_f=M_{Uf}U-UM_f\) are compact. More precisely \(s_j(L_f)\le C_f j^{-1/d}\). They belong to every Schatten class of index greater than \(d\).
3. If torus basis phases are visible, the necessary bound from KF is \(n\ge3d+1\). Thus for the first square four-torus band the least Euclidean dimension subject to compact errors lies between 13 and 35 inclusive at these times. For unrestricted errors the earlier threshold is 5. We make no claim of optimality for 35.

We replace the branching solver of K by one with recombination of equal heat products. A graph of polynomial growth on its own would not give the required placement. We give explicit integer coordinates with bounded fibers and bounded jumps, then use them as types in the hierarchy. All shifts below are at a fixed microscopic spacing.

## 1. The coefficient problem and its metric requirement

Use the notation and real form of K-flat. Write \(a_0(p)=p^\top A p\) for the positive-definite torus energy, \(a_0(p,q)=p^\top A q\) for its bilinear form, and \(\Omega=\{p:a_0(p)>s\}\). The covering torus high space includes all these frequencies. Its invariant part suffices for the quotient. Use a real orthonormal eigenbasis \(1,f_1,\ldots,f_m\) of the prescribed cutoff with energies \(0,\lambda_1,\ldots,\lambda_m\). Put
\[
  A_i=\Pi_H M_{f_i}|_H,\qquad
  f_i f_j=\delta_{ij}+\sum_k C_{ijk} f_k+E c_{ij},
\]
where \(H\) is the high space and \(E\) is the coordinate inclusion for a fixed finite symmetric subset of \(\Omega\). The \(A_i\) are sums of finitely many weighted shifts, with a fixed maximum shift length \(J_0\ge1\). There is no zero shift. Fix
\[
 s<l<h<\min_{\Omega} a_0(p),\qquad \Lambda_{pp}=\eta^{a_0(p)},\qquad
 0<\eta\le1/2 .
\]
The eventual heat time is \(-2\log\eta\). On the countable coefficient rows we need the exact identities
\[
 \begin{split}
  Q^*Q=I,\quad Q^*D_i Q=A_i,\quad Q^*J=E,\qquad
  SF=G,\qquad \|S\|\le C\eta^h,\\
  F=[Q,D_1Q,\ldots,D_mQ,J],\qquad
  G=Q\Lambda[I,A_1,\ldots,A_m,E].
 \end{split} \tag{KL1}
\]
Here the \(D_i\) are bounded real diagonals, \(J\) has finitely many anchor rows with \(D_i=0\), and \(S\) is Hermitian. Require \(S\) to have uniformly bounded row support and its indices to carry integer types in \(\mathbb N_0^r\), \(r=8d+2\), with uniformly bounded fibers, such that every nonzero \(S\)-entry has bounded type displacement. All anchors will have type zero. Uniformity in this coefficient construction includes the parameter \(0<\eta\le1/2\). The tail estimate needed in place of (K3) is
\[
 \|(D_iQ-QA_i)u\|\le C N^{-1}\|u\| \qquad
        (\operatorname{supp}u\subset\{|p|>N\},\ N\ge 2).
 \tag{KL2}
\]

## 2. Spatially local Fourier factors

Set \(b_p=(3+|p|)^{-1}\) outside a fixed large frequency ball and \(b_p=1\) inside it, enlarging the ball when specified below. We allow the fixed jump at its boundary. Use
\(\varphi_k(t)=\cos(\pi(t-k)/2)\) for \(|t-k|\le1\), zero outside. Then \(\sum_k\varphi_k(t)^2=1\). At dyadic radius \(R=2^j\) put \(M_0=\lfloor\delta R\rfloor\) with a small constant \(\delta>0\) to be chosen. Use windows indexed by \(\omega=(j,z)\), \(z\in\mathbb Z^d\), with
\[
 w_\omega(p)=\sqrt{1-b_p^2}\,
       \varphi_j(\log_2 |p|)\prod_{i=1}^d\varphi_{z_i}(p_i/M_0)
\]
outside the fixed ball, zero otherwise. Use only nonzero windows. On such a window \(|p|\in[R/2,2R]\) and \(M_0\ge1\) by the initial radius choice. Each window sits strictly inside an integer cube \(I_\omega\) of side \(M=4M_0\) about \(M_0 z\), with at least \(J_0+1\) guard positions in every direction. For sufficiently small \(\delta\), all slots \(k\in I_\omega\) satisfy \(R/3\le|k|\le3R\). Each integer slot belongs to boundedly many entire cubes, including guards, since \(R\) must be comparable to \(|k|\) and at a fixed scale the mesh is \(M_0\).

These profiles have \(\sum_\omega w_\omega(p)^2=1-b_p^2\). For \(|p-q|\le J_0\), \(\|w(p)-w(q)\|_2\le C b_p\) by the Lipschitz estimates at the two scales, and \(0\le1-\langle w(p),w(q)\rangle\le C b_pb_q\) by the squared difference. Fixed exceptional frequencies affect only the constants. Use the principal rows \(Q=F_0\operatorname{diag}(w_\omega)\) and \(D_i=f_i\) at the corresponding cyclic phase grid as in K. Here \(F_0\) denotes unitary Fourier synthesis on the \(d\)-fold cube with actual integer slot labels. The guard positions prevent wrap on nonzero profiles. As in K, the principal contribution to (KL2) follows by commuting the finitely many shifts past these profiles.

**Local factorization.** We use
\[
 F_\ell=B_\ell F_{\ell+1},\quad F_L=I,\quad 0\le\ell<L,\qquad
 L\le 2dM .
\]
Each \(B_\ell\) is unitary, connecting only equal or nearest slots in the cube. For a one-dimensional unitary matrix of size \(M\) eliminate entry \((i,j)\), \(i>j\), by a two-row unitary on rows \(i-1,i\), scheduling it at \(M-i+2j-1\), indices starting at one. Within one time the pairs are disjoint. In the same column the eliminations occur bottom up. For every earlier column both rows have already been cleared at this height, since the previous column at row \(i-1\) occurred one time earlier. Later eliminations rotating two already cleared rows preserve their zeros. The resulting upper triangular unitary is diagonal. Reversing the layers and including diagonal phases realizes the required factors. Apply the one-dimensional layers along each coordinate in turn. This uses linear depth, without a long-range permutation. If necessary add an identity layer to ensure \(L\ge2\), within the displayed bound for the large cubes used here.

## 3. Recombination of repeated high-frequency shifts

Fix one window temporarily and let \(k\) denote a raw frequency slot. A state consists of
\[
  (\zeta,b,v,T),\quad \zeta\in\mathbb Z^d,\quad
  b\in\mathbb N_0,\quad v,T\in\mathbb Z^d.
\]
The offset \(\zeta\) is zero or one of a fixed finite set of shifts of length at most \(J_0\). At depth \(\ell\) a row block with this state has
\[
 Q_{\ell,\gamma}=a_\ell F_\ell H_\gamma,\qquad a_\ell=R^{-B\ell},\qquad
 (H_\gamma u)_k=w_\omega(k+\zeta)\,
       \eta^{\,b(a_0(k)-cR^2)+2a_0(k,T)} u_{k+v}.
 \tag{KL3}
\]
Use a fixed \(B>0\) chosen later. At the root all state variables are zero, \(a_0\) in the amplitude notation is one, and the formula gives the principal block. To avoid confusion, \(a_0(k)\) with an argument always denotes energy. The constant \(c>0\) is small enough that \(a_0(k)\ge 4cR^2\) throughout the cube.

Right multiplication by \(\Lambda\) followed by one shift of input \(s'\), of length at most \(J_0\) and including zero, changes the state by
\[
 (\zeta,b,v,T)\longmapsto
        (\zeta,b+1,v+s',T+v)
 \tag{KL4}
\]
and contributes the scalar \(\eta^{cR^2+a_0(v)}\) times the shift coefficient. In this notation the shift evaluates at \(p+s'\) on row \(p\). This equality follows by expanding \(a_0(k+v)\). It is the reason repeated words need only polynomially many states. A reverse edge contribution copies the parent's state. The first reversal, from a child back to the principal block, may also use a grid multiplier on that principal block. After undoing \(F_0\) it is a sum of shifts of the raw slot \(k\), giving states \((s',0,s',0)\). There is no corresponding shift on later reversals because later \(D_i\)'s are constant within a block.

For precision, generate the possible state sets inductively. Start with the principal block, use the forward successors (KL4) for each current state, and include the states needed for the parent contributions, with the preceding first-reversal exception. Identify equal states at each new depth. At positive depths keep \(2m\) copies of each state, all with the same \(Q_{\ell,\gamma}\) and with \(D\)-vectors \(+e_i,-e_i\), \(1\le i\le m\). Each copy has \(J=0\). All these pairs contribute zero to every \(Q^*D_iQ\). Their ordinary Gram matrices are diagonal.

Every state generated by depth \(L\) has \(b\le L,\ |v|\le (L+2)J_0,\ |T|\le b(L+2)J_0\). Indeed each forward increment increases \(b\) by one and adds the old \(v\) to \(T\), and copying earlier states creates no new growth. Choose \(\delta\) sufficiently small in terms of \(A,d,J_0,c\). Since \(L\le8d\delta R\), and the initial ball may be arbitrarily large, we ensure simultaneously
\[
 |v|+J_0\le R/12,\qquad
 |2a_0(k,T)|\le c b R^2 .
\]
All state exponents in (KL3) are nonnegative, and all input frequencies have size between \(R/4\) and \(4R\), outside the finite set for \(E\) and inside \(\Omega\). The total number of individual scalar rows in one window is bounded by \(C R^{C_0}\) independently of \(B\), by counting the possible depths, \(b,v,T\), finitely many offsets and copies, and the \(M^d\) slots. At a specified \(p\) only boundedly many windows are possible even across different depths. The cube's mesh is comparable to \(R\), and \(|p|\) is comparable to \(R\). Since \(\|H_\gamma\|\le1\), the ordinary Gram contribution below the roots is at most \(b_p^2/8\) when \(B>C_0+10\) and the initial ball is sufficiently large.

### Choosing the sparse couplings

Allowed blocks between consecutive depths are scalar multiples \(x_{\alpha\beta}B_\ell\) and their adjoints, where \(\alpha,\beta\) denote actual state copies. Suppose all earlier edges have been chosen. For each copy \(\alpha\) at depth \(\ell<L\), subtract incoming parent terms from \(G_\alpha\), and multiply by \(F_\ell^*\) on the left. In each block \(0,\ldots,m\) the result is a linear combination of the \(H_\gamma\)'s at depth \(\ell+1\). This follows from (KL4), \(B_{\ell-1}^*F_{\ell-1}=F_\ell\), and the first-reversal rule. Its \(E\)-block vanishes. For a term \(u H_\gamma\) in block zero assign \(u/(2a_{\ell+1})\) to the two edges into the \(+e_1,-e_1\) copies of \(\gamma\). For a term in block \(i>0\) assign the same coefficients with opposite signs to the \(+e_i,-e_i\) copies. Add contributions if an edge is used more than once. This gives \(SF=G\) on that row block. Each parent's equation is independent at this stage. At the next stage every shared child sees the sum of its adjoint contributions.

The number of incident blocks is bounded in both directions. In fact write \(g=(b,v,T)\) in the discrete group
\[
 (b,v,T)(b',v',T')=(b+b',v+v',T+T'+v b').
 \tag{KL5}
\]
Every forward edge is right multiplication by one of \((1,s',0)\). A copied parent state requires the reverse of an existing edge displacement, and the first reversal changes \(g\) by one of a fixed finite set. Induction shows all edge displacements belong to a single fixed finite set closed under inverses. The offset and copy multiplicities are bounded. This proves the claim, including merged incoming edges.

Let \(x_\ell\) bound all coefficient magnitudes between \(\ell,\ell+1\) in this window and \(x_{-1}=0\). The construction gives
\[
 x_\ell\le C\left(R^B \eta^{cR^2}+R^{2B}x_{\ell-1}\right).
\]
The second term uses \(a_{\ell-1}/a_{\ell+1}\), and includes all incoming edges by the bound just proved. Thus
\[
 \max_\ell x_\ell\le \eta^{cR^2}\exp(C_B R\log R)
                      \le C_A\eta^h R^{-A'}
 \tag{KL6}
\]
for any fixed desired \(A'>0\), once the initial radius is large. The constant here is independent of small \(\eta\). Only the fixed inequality \(\eta\le1/2\) is used. The last layer \(L\) has single-frequency rows in raw slots. Every incoming parent term there also has single-frequency rows because \(B_{L-1}^*F_{L-1}=I\). Their frequencies differ by a bounded amount, by (KL5).


## 4. Local reservoirs in the polynomial state graph

Let \(\mathcal G=\mathbb Z\times G\), where the first factor records depth and \(G\) is (KL5) with all integer \(b,v,T\), including negative \(b\). Use the word metric with individual signed coordinate units. These generators suffice because after \(b,v\) are set, the central units correct any remaining \(T\). Its balls have at most \(C(1+t)^{2+3d}\) elements at radius \(t\), because the ordinary coordinates change by at most \(t\), and \(T\) is \(O(t^2+t)\). For each actual tree or recombination row at slot \(k\) and state \((\ell,\zeta,b,v,T)\) assign coordinates
\[
       (p,g)=(k+v,(\ell,b,v,T))\in\mathbb Z^d\times\mathcal G.
 \tag{KL7}
\]
This convention applies even to zero rows. Slots on a nonzero \(B_\ell\)-entry change by at most one. The state displacements in (KL5) are bounded, so the first coordinates change by a bounded amount too. The fibers of (KL7) are uniformly bounded because \(k=p-v\), there are boundedly many full cubes at \(k\), and only finitely many possibilities for \(\zeta\) and the copy label. Every such \(g\) lies in a word ball of radius \(C(1+|p|)\), by the depth bound and the state generation rules.

Use the two-row corrections of K Section 4 for every missing weighted Gram entry, with the current weights and the finite shift sets of the \(A_i\). The cost is at most \(b_p^2/8\) by taking the correction amplitude \(C_1\) large, as in K. Add the finite anchor blocks \(Q=E^*/4,\ J=4I\) and \(Q=0,\ J=I\), both with \(D_i=0\). Only the second is a reservoir. For ordinary frequencies \(p\) use a list of reservoir groups indexed by
\[
 \mathcal B_p=\{g\in\mathcal G: |g|_{\mathcal G}\le C_2(1+\|p\|_1)\}
                         \times\{1,\ldots,C_3\}.
 \tag{KL8}
\]
Take fixed positive integers \(C_2,C_3\) as specified below and write \(N_p=|\mathcal B_p|\). For each index use exactly the \(m+1\) rows of the simplex group from K Section 4, with their common amplitude \(b_p/(2\sqrt{(m+1)N_p})\) on \(p\). This spends a total \(b_p^2/4\) and adds no weighted Gram. Add the final single row \(D=0\) per frequency to fill the diagonal budget. The reservoir at \((p,g)\) uses that coordinate, and the added nonreservoir rows at frequency \(p\) or a bounded pair \(p,q\) use \((p,1_{\mathcal G})\). Anchors have a separate bounded location. The fibers remain bounded. We have \(Q^*Q=I,\ Q^*D_iQ=A_i,\ Q^*J=E\). Estimate (KL2) now follows because the entire nonprincipal Gram is \(\operatorname{diag}(b_p^2)\) and the \(A_i\) use finite shifts.

We spell out why the completion of K Section 5 can be done without long edges. As there, put \(H'=G-S^0F\) for the already chosen couplings \(S^0\) in Section 3. The nonzero blocks in any nonreservoir row of \(H'\) and \(F\) at a leaf are at frequencies within a bounded distance of the assigned \(p\). Parent contributions may involve several frequencies after merging. There are boundedly many, and each is nearby by the last-layer cancellation and (KL5). All exceptional columns for \(J\) are confined to bounded coordinates.

For each incidence with a frequency \(q\), choose a separate reservoir group at \(q\) **with the same \(g\)** as the leaf. Choose \(C_2\) large enough for this, using the linear bound on the reachable word length and the bounded distance from \(p\) to \(q\). Choose \(C_3\) larger than the total bounded multiplicity of incident leaves for any fixed \((q,g)\), by (KL7) and the bound on possible \(p\). Both choices are independent of \(\eta\). The correction \(X_{a,\alpha}=H'_{a,q}R_\alpha^{-1}\) and its adjoint solve the nonreservoir equations. Here \(R_\alpha\) is the square restriction of \(F\) on group \(\alpha\) to its own columns, as in K. This step has bounded propagation. The special reservoir is used only at bounded coordinates.

The remaining reservoir requirements \(H''=H'-XF\) obey \(F^*H''=(F^*H'')^*\). For each ordered pair of nearby frequency types use the row totals \(T_{\alpha q}=R_\alpha^*H''_{\alpha,q}\) as in K. We need to solve the Hermitian row-sum problem for \(Y_{\alpha\beta}\), using groups at bounded distances. To do this, consider two distinct ordinary types \(p,q\) with nonzero requirements. The two lists (KL8) are nested, and their radii differ by at most a fixed constant. Match the two copies of each index in the smaller list by a bipartite edge. The smaller list has a bounded-degree connected graph using word-generator edges and edges joining the finitely many copies at a given word. Take a spanning tree in this graph. For each tree edge add a cross edge between opposite lists at its endpoints. This makes a tree on the matched pairs. Attach each excess vertex in the larger list as a leaf to a nearest group of the other list, retaining its copy number. A geodesic to the identity shows the displacement is at most the difference of the radii. Bounded sizes of fixed-radius word balls give a uniform degree bound. For a single type use a spanning tree of its list. All special groups and the types meeting them lie in a bounded region.

Assign blocks by peeling off leaves in these trees. At distinct types the row and adjoint column totals agree in sum, by the displayed Hermiticity. Assign a leaf's outstanding total to its edge in the appropriate orientation, subtract it at the neighbor and continue. At a single type take the adjoint on the reverse edge when subtracting, leaving a Hermitian final total for the last diagonal. In either case no norm exceeds the sum of the norms of all prescribed totals. The final correction \(R_\alpha^{-*}Y_{\alpha\beta}R_\beta^{-1}\) is therefore Hermitian with bounded row count and propagation in (KL7). The norm estimate of K applies because \(N_p\) is polynomially bounded in \(1+|p|\), and \(\|R_\alpha^{-1}\|\le C\sqrt{N_p}/b_p\). The initial \(H'\) at high frequencies has entries bounded by \(C_{A'}\eta^h(1+|p|)^{-A'}\) for every fixed \(A'\), by (KL6) and the heat decay. The at most three inverse matrices and the summation over the two finite lists cost only fixed polynomial powers, absorbed by choosing \(A'\) large. At the finitely many small frequencies the bound is \(O(\eta^h)\) since all high energies exceed \(h\). This proves (KL1), with a uniformly bounded support radius in the product metric \(\mathbb Z^d\times\mathcal G\).

## 5. Explicit integer coordinates for the state graph

A polynomial count alone does not prove that the edges can be placed on a Euclidean lattice with bounded length. We give explicit coordinates. For \((\ell,b,v,T)\in\mathcal G\) retain \(\ell,b,v\) as \(d+2\) integer coordinates. We will use six further integer coordinates per central index \(i\) to separate the possible values of \(T_i\).

At scale \(L=2^k\), \(k\ge0\), let
\[
 \psi_0(x)=\min(1,\max(0,5-10|x|)),\qquad
 Z_{i,k}(b,v,T)=\sum_{j\in\mathbb Z}
  \psi_0(v_i/L-j)
  \exp\!\left(\frac{2\pi\mathrm i}{5L^2}(T_i-L j b)\right).
\]
At most one summand is nonzero. Along a positive \(b\)-generator, (KL5) gives \(b\mapsto b+1,\ T_i\mapsto T_i+v_i\). The phase numerator changes by \(v_i-Lj\), of absolute value at most \(L/2\) on the support. The negative generator obeys the same bound. Changing \(v_i\) by a unit at fixed \(b,T\) changes only the bump by \(O(1/L)\), using also its vanishing at the endpoints when the index changes. A central generator changes the phase by \(O(1/L^2)\). Hence all edge differences are bounded by \(C/L\).

For \(r=0,1,2\), put
\[
 W_{i,r}=\sum_{k\equiv r\pmod3,\ k\ge0}
       2^{\gamma k}\big(Z_{i,k}(b,v,T)-Z_{i,k}(0,0,0)\big),
                  \qquad \gamma=999/1000 .
\]
The series converge pointwise and have bounded edge differences by the geometric series of the preceding bounds along finite paths from the identity. We verify a uniform separation when two points agree on \(\ell,b,v\) but differ by \(\Delta\ge1\) in \(T_i\).

Choose \(k\) with \(L^2\le\Delta<4L^2\). Set \(x=\Delta/(5L^2)\in[1/5,4/5)\), \(q=2^{3\gamma}>7.98\), \(u=2^{3(2-\gamma)}>8\). If the bump at scale \(L\) is one, the difference in \(W_{i,k\bmod 3}\), divided by \(L^\gamma\), is at least
\[
 2\sin(\pi x)-2/(q-1)-2\pi x/(u-1)>1/10.
\]
The smaller scales cost at most their geometric sum of twice the amplitude, and the larger scales cost the sum of the phase differences. The last inequality follows by concavity on the displayed interval and evaluation at its ends.

Otherwise the distance of \(v_i/L\) to the nearest integer exceeds \(0.4\). Its half is within \(0.3\) of an integer, so the bump at scale \(2L\) is one. In its color, after division by \((2L)^\gamma\), retain the exact modulus bound at the first smaller scale instead of the bound by two. The difference is at least
\[
 2\sin(\pi x/4)
 -\frac{\pi x}{2(u-1)}
 -\frac{2|\sin(16\pi x)|}{q}
 -\frac{2}{q(q-1)} .
 \tag{KL13}
\]
If the first smaller scale is absent this is still a lower bound. For \(x\ge0.22\) the first two terms together are increasing on this interval and at \(0.22\) exceed \(0.294\), while the last two cost at most \(2/6.98\). For \(0.2\le x\le0.22\) the first two together are at least \(1.336x\) by the cubic sine bound. Put \(y=16\pi(x-7/32)\). Then \(|y|<1\) and \(|\sin(16\pi x)|=\cos y\le 1-y^2/3\). Thus (KL13) is at least
\[
 1.336x-\frac{2}{6.98}
       +\frac{2(16\pi)^2}{3\cdot7.98}(x-7/32)^2
      >0.003 .
\]
The last inequality follows by minimizing the quadratic. All numerical margins here also follow using \(3.14159<\pi<3.14160\). In both cases one complex coordinate differs by at least \(0.003\). Take the floors of 1000 times the real and imaginary parts of the three coordinates per central index. At least one integer differs, and jumps stay bounded.

Including \(p\) in (KL7) yields \(2d+2+6d=8d+2\) integer coordinates with bounded multiplicity. Fold each integer into \(\mathbb N_0\) by \(u\mapsto 2u\) for \(u\ge0\), \(u\mapsto-2u-1\) otherwise. This is injective with bounded unit jumps. For all nonanchor rows add one in the first coordinate to reserve the zero type for anchors. All edges meeting anchors still have bounded displacement because the original coordinates there and on their neighbors were bounded. Finally restrict to real inputs as in K, splitting each complex output into two real rows at the same type. This preserves all equations as real identities and at most doubles the fiber sizes. The required coefficient problem is solved.


## 6. Putting the coefficient rows on the entire lattice

Use [D1–D2](duality_max.md), with type dimension \(r=8d+2\), ambient \(n\ge r+1\), and a geometric location parameter \(\rho>0\) chosen below. The value \(1/16\) in D1–D2 is unnecessary here. D1 is geometric, and in D2 the sum (4) is \(O(\delta_{\rm type}^2)\) for each fixed \(0<\rho<1\) as \(\delta_{\rm type}\downarrow0\), so the same proof applies. We use different letters for the type parameter and the frequency mesh of Section 2. We recall exactly which properties are needed.

* There are clusters of every type \(u\in\mathbb N_0^r\) with total masses \(p_u\) proportional to \(\delta_{\rm type}^{\|u\|_\infty}\). Let \(\nu_u\) be the conditional cluster law at this type, with \(\pi=p_u\nu_u\) on it. Each cluster has a location in \(\mathbb Z^n\). There are uniformly boundedly many clusters per location, with total mass the product geometric probability \(\mu(y)\) proportional to \(\rho^{\|y\|_1}\). The head, of type zero, has conditional mass exactly \(p_0\) at each location.
* Conditional averaging at locations is \(E_*\). For each adjacent pair of types (one signed coordinate step) there is local group averaging \(E_{uv}\) with proportions \(p_u:p_v\) in every group, acting by zero elsewhere. Group diameters are at most five. Thus its block from \(v\) to \(u\), divided by \(p_v/(p_u+p_v)\), is a nonnegative map \(T_{uv}\) preserving constants, with adjoint \(T_{vu}\) between the two conditional cluster spaces. Both are contractions. Average these pair operators with factor \(1/(2r)\), adding holding to reach unit row sums, and denote the resulting reversible contraction by \(E_{\rm near}\). Types having no coefficient rows still have clusters and participate in this motion.
* For every pair of types used by \(S\), choose a shortest coordinate path in the type lattice, and in reverse direction use the reversed path. For these pairs denote by \(T_{uv}\) the corresponding ordered product, using \(T_{uu}=I\). Path lengths are uniformly bounded by some \(J_1\), because the type displacements in (KL1) are bounded. The products remain nonnegative contractions preserving constants, with the same adjoint rule. The type lattice does not need to contain a coefficient row at each intermediate type.

Let \(I_{\rm loc}\) lift functions of location to the cluster space. It is an isometry. Choose \(0<\alpha<1\) with \(\alpha l>s\), a small \(\epsilon>0\) with \(8\epsilon\le\epsilon^\alpha\), and \(0<\rho\) with \(2\rho\le\epsilon^2\). On the geometric line move from nonzero locations toward zero with probability \(1-3\epsilon\), to each child with probability \((1-3\epsilon)\rho\) and otherwise hold. The root only has child moves and holding. This reversible step has norm at most \(5\epsilon\) off constants by the parent estimate of K Section 6. Indeed the pullback to children has norm at most \(\sqrt{2\rho}\), and the diagonal off the root is at most \(3\epsilon\), leaving a positive rank-one diagonal. The same norm bound holds off constants for its \(n\)-fold product \(H_X\), which has positive entries on all sup-neighbor pairs and loops. Put
\[
 \begin{split}
 D&=(1-3\epsilon)I_{\rm loc} H_X I_{\rm loc}^*
                      +\epsilon(I+E_*+E_{\rm near}),\\
 N&=\lceil l\log\eta/\log\epsilon\rceil,\quad
 B_0=D^N,\quad B_1=E_*D^{N-2}E_* .
 \end{split}
\]
Use \(\eta\) so small that \(N\ge \max(3,J_1)\). The norm of \(D\) off constants is at most \(8\epsilon\), so \(B_0\) there has norm at most \(\eta^{\alpha l}\). Entrywise
\[
 B_1\le\epsilon^{-2}B_0,\qquad
 (B_0)_{uv}\ \ge\ c\,\epsilon^N T_{uv}
                \ \ge\ c\,\epsilon\eta^l T_{uv}
 \tag{KL9}
\]
for the required pairs. Indeed along each adjacent type move the fraction \(p_v/(p_u+p_v)\) is bounded below uniformly by a positive constant. Multiply these bounds along the chosen path and use the \(\epsilon I\) term for all remaining steps. The constants can be small but are independent of \(\eta\).

**Lifting the high coefficients.** A cluster of type \(u\) carries one real coefficient channel for each row index \(a\) with type \(u(a)=u\), a uniformly bounded number. In probability coordinates the isometric lift of a counting vector \(q\) is the channel function
\[
             (\mathcal I q)_a=q_a/\sqrt{p_{u(a)}}.
\]
Define a high block matrix on the channel functions by
\[
 \widehat S_{ab}=\sqrt{p_v/p_u}\,S_{ab} T_{uv},
               \qquad u=u(a),\ v=u(b).
\]
It is self-adjoint with respect to the cluster probabilities, and \(\widehat S\mathcal I=\mathcal I S\). Under conditional normalization of the channel spaces its blocks are \(S_{ab}T_{uv}\). Contractivity of \(T_{uv}\), bounded row and column counts, and the entry bounds give \(\|\widehat S\|\le C\eta^h\). This bound includes every extra high direction introduced by the lifting.

**Conditional laws.** At each cluster use orthonormal real labels \(1,g_1,\ldots,g_m,z_a\), with the \(z_a\)'s for its active channels. The \(g\)-tuple is centered with covariance \(I\) and third tensor \(C_{ijk}\). On a head require
\[
 \mathbb E(g_i g_j z_a)=(Jc_{ij})_a/\sqrt{p_0},
                 \qquad \mathbb E(g_i z_a z_b)=0 .
\]
These are exactly the finite joint moment prescriptions of K-flat. On a nonhead require
\[
          g_i z_a=(D_i)_{aa}z_a,\qquad
          \mathbb E(g_i g_j z_a)=0.
\]
For each channel reserve a disjoint pair of small equal masses at the two signed values \(\pm ((D_i)_{aa})_i\). On the designated positive outcome use an independent centered sign divided by the square root of its mass for that channel alone. Complete the remaining \(g\)-law to the desired covariance and third tensor by the finite third-moment construction in K-flat. The masses can be chosen uniformly small because channel counts and prescribed values are uniformly bounded. This also covers zero channels by omitting the pairs. At both kinds of clusters the labels and number of outcomes have uniform finite bounds independent of small \(\eta\).

## 7. Verification of the measured action

Use the real site Hilbert space with conditional probabilities at clusters. Define \(P\) by \(B_0\) on means, \(\eta^{\lambda_i}B_1\) on low coefficient \(i\), \(\widehat S\) on the high coefficients and zero on all remaining directions. The step is self-adjoint and fixes constants. In a row entry divided by the conditional mass at its destination the mean contribution is \(B_0\), and the low correction is bounded by \(C\eta^{\min_i\lambda_i}B_0\) by (KL9). For a high correction the ratios \(p_v/p_u\) are bounded since contributing pairs have bounded type distance. By (KL9) its absolute value is at most \(C\eta^{h-l} B_0\), summed over the uniformly bounded active channel pairs. Hence \(P\) is stochastic with exactly the support of the mean pairs, including all conditional pairs, for sufficiently small fixed \(\eta\). It has positive holding. On the complement of the constant and the global low labels the norm is below \(\eta^s\), using \(\alpha l>s,\ h>s\) and the bound \((8\epsilon)^{N-2}\le(8\epsilon)^{-2}\eta^{\alpha l}\) for \(B_1\) off constants.

Define \(U1=1,\ Uf_i=g_i\), and on the invariant high space use \(\mathcal I Q\) in the high channels. The map is an isometry and intertwines \(P\) with the half-time heat step \(K\). For products of two low labels the mean and low coefficients are exactly \(\delta_{ij},C_{ijk}\), constant over clusters. The high coefficient is exactly \(\mathcal I Jc_{ij}\), since only the heads contribute and they are type zero. Its image under \(\widehat S\) is \(\mathcal I Q\Lambda E c_{ij}\). For a high input \(u\), the mean after multiplication by \(g_i\) is zero, the high coefficient is \(\mathcal I D_iQu\), and the low coefficient \(j\) is supported at heads. At every head it equals
\[
         p_0^{-1}\langle J c_{ij},Qu\rangle
                 =p_0^{-1}\langle E c_{ij},u\rangle.
\]
The first \(E_*\) averaging sends this to the required constant across all clusters. The high image is \(\mathcal I Q\Lambda A_i u\). The prescribed low band and invariant high space contain every product used here since products of invariant functions are invariant. Thus \(P M_{g_i} U= UK M_{f_i}\).

Take \(P^2\) for the actual step. It is positive semidefinite and stochastic. The norm gap just proved gives the complete cutoff through \(\eta^{2s}\). The propagated multiplier identities for the square yield every positive-gap word by successive propagation. The anchors have zero coefficients on sufficiently high input frequencies. On every nonhead the displayed \(g_i z_a\) relation is pointwise. Hence on input frequencies of norm greater than \(N'\), for \(N'\) sufficiently large, the multiplier error has norm bounded by \(C/N'\) from (KL2), because \(\mathcal I\) is isometric. Discarding at most \(C(N')^d\) real dimensions gives the singular-value bound in KL. Restricting the constructed isometry to the forced reached space when necessary only improves this bound.

Finally use the placement of D Section 6. There are uniformly boundedly many atoms, and at least one, per location \(y\in\mathbb Z^n\). Duplicate conditional atoms by splitting positive masses to get the same number \(M_*^n\) at each location, for one fixed sufficiently large integer \(M_*\), and assign them bijectively to \(a(M_* y+\{0,\ldots,M_*-1\}^n)\). Conditional identities and operator arguments are unchanged. The displacement at cluster locations for one actual step is at most \(10N\) in sup norm. Thus the Euclidean jumps are bounded by \(a\sqrt n M_*(10N+1)\). Since \(D\) has all pairs between sup-neighbor locations, so do \(B_0\), \(P\), and \(P^2\) with every associated conditional pair. All nearest-neighbor lattice edges are present. This proves KL. \(\square\)


## 8. Sharp Lorentz endpoint on a lattice

A wider Fourier window improves the operator ideal. To keep the number of propagation layers small enough for recombination, the Fourier circuit must have more spatial directions. We use two per frequency axis.

**Theorem KL-log.** Under the same geometric, cutoff and time hypotheses as KL, for \(n\ge 9d+4\) there is a full-lattice comparison with every property of KL and the stronger estimate
\[
            s_j(L_f)\le C_f\,\frac{j^{-1/d}}{\log(2+j)} .
 \tag{KL10}
\]
In particular bounded Euclidean jumps on a fixed lattice permit the simultaneous Lorentz classes \(S_{d,q}\) for all \(q>1\). The first square four-torus band permits them in 40 Euclidean dimensions. If the retained evaluation has full rank somewhere the first-index endpoint \(q=1\) remains impossible by H3. These assertions concern one system at a fixed positive time, with the same step at all integer waits.

### 8.1. A compatible ordering of square grids

There is an injective map \(\psi:\mathbb Z\to\mathbb Z^2\) taking successive integers to nearest neighbors and, for every even \(s'\ge0\), taking
\([-4^{s'},4^{s'})\cap\mathbb Z\) bijectively onto a \(2L_0\)-by-\(L_0\) rectangle, \(L_0=2^{s'}\).

Here is a proof. Start with \(H_0\) the sole point of the unit square of lattice points. If \(H_j\) visits an \(L\)-by-\(L\) square from \((0,0)\) to \((L-1,0)\), define \(H_{j+1}\) by concatenating the following copies, where \((u,v)\) follows \(H_j\) in its original order:
\[
 (v,u),\quad (u,v+L),\quad (u+L,v+L),\quad
       (2L-1-v,L-1-u).
\]
The consecutive endpoints meet by one unit step, the quadrants are disjoint, and the new last point is \((2L-1,0)\). Since the first copy interchanges the axes, the first \(4^j\) entries of \(H_{j+2}\) are exactly \(H_j\). The even sequence therefore defines a map on nonnegative integers. For \(i\ge0\) put \(\psi(-i-1)=(-1-u,v)\) when \(\psi(i)=(u,v)\). This gives the desired rectangle and adjacency. Use \(\Psi=\psi^{\times d}\) on \(d\)-tuples.

### 8.2. Routing the Fourier transform

On a \(2L_0\)-by-\(L_0\) rectangle any permutation has a nearest-neighbor unitary circuit of depth \(O(L_0)\). Form the bipartite multigraph of starting rows and destination rows, each item giving one edge. All row degrees equal the common row length. A regular bipartite multigraph of positive degree has a perfect matching by counting edges out of any subset and applying Hall's theorem. Removing a perfect matching and repeating partitions the edges into as many matchings as columns. Use these matchings as intermediate columns. Permute within each starting row into intermediate columns, within each such column into the correct destination rows, then within the destination rows into their final columns. The one-dimensional unitary factorization of Section 2 implements each pass in depth \(O(L_0)\), all parallel rows or columns at once.

For \(M=2\cdot4^{s'}\) the cyclic Fourier transform uses \(O(\log M)\) layers of permutations and disjoint two-coordinate unitaries by the even-odd recursion in K Section 3. Route any required pairs to disjoint adjacent positions by the preceding permutation construction and undo the routing after their two-coordinate operation. This gives depth \(O(\sqrt M\log M)\) with every edge connecting equal or nearest \(\psi\)-slots. Perform the \(d\) coordinate transforms in succession on the product of rectangles, simultaneously on parallel copies at each stage. This yields the matrices \(F_\ell=B_\ell F_{\ell+1}\), \(F_L=I\), now with
\[
 L\le C_d\sqrt M\log M,\qquad
 (B_\ell)_{kk'}\ne0\ \Longrightarrow\
          \|\Psi(k)-\Psi(k')\|_1\le1 .
 \tag{KL11}
\]
The terminal ordering is the original raw frequency ordering, including the centered cyclic indexing. Any initial or final permutation is among the allowed routed permutations. Only these sparse layers enter the later coefficient equations.

### 8.3. Wide radial windows and recombination

Use \(b_p=((3+|p|)\log(3+|p|))^{-1}\) beyond the large fixed ball and one inside it. Put \(\kappa=5/4\) and
\[
 w_j(p)=\sqrt{1-b_p^2}\,\varphi_j(\log_\kappa\log|p|),\qquad
       R_j=\exp(\kappa^{j-1}).
\]
Again the profiles are zero inside the ball. Their supports satisfy
\[
          R_j\le|p|\le R_j^{\kappa^2},\qquad
                   \kappa^2=25/16<2 .
\]
The squared profile budget and the neighboring difference estimates are as in K, with \(b_p\) of the indicated order. In each window choose the smallest \(M=2\cdot4^{s'}\), \(s'\) even, greater than \(8R_j^{\kappa^2}\), and take the entire centered cube of side \(M\). Thus \(M\le C R_j^{\kappa^2}\). By (KL11) the required depth is \(o(R_j)\). This is the critical cost estimate. A linear-depth circuit on the same wide windows would not suffice for the preceding drift argument.

Run Section 3 with these windows, setting the raw row in (KL3) to zero wherever \(w_j(k+\zeta)=0\), without using a high-space coordinate at such a slot. For a nonzero raw row \(|k|\ge R_j/2\), where \(R_j\) is the lower radius of the window. Choose \(c\) as before so that \(a_0(k)\ge4cR_j^2\). Since \(a_0(k)\ge c_A|k|^2\) for some \(c_A>0\) and \(|T|\le b(L+2)J_0\), we have
\[
 |2a_0(k,T)|\le \tfrac12 b\,a_0(k)
\]
for large enough initial radius, by \(L=o(R_j)\). Thus every nonzero coefficient still has nonnegative exponent. The argument uses the actual \(|k|\), which may be much greater than \(R_j\). The input frequencies that occur obey \(R_j/3\le |p|\le 2R_j^{\kappa^2}\). All forward and reverse rules, including the grid multiplier on the first reversal, still hold. The number of slots and states per window is polynomial in \(R_j\). For any fixed \(p\) only boundedly many indices \(j\) have \(R_j/3\le |p|\le 2R_j^{\kappa^2}\), since the successive \(\log R_j\) grow by the factor \(\kappa\). Taking \(B\) sufficiently large makes the ordinary Gram below the roots at most \(b_p^2/8\), and (KL6) still gives arbitrary polynomial decay in \(1+|p|\).

### 8.4. Coordinates and completion

Enlarge \(\mathcal G\) by one independent integer coordinate recording \(j\), denoting the resulting group by \(\widetilde{\mathcal G}\). This coordinate distinguishes the large full cubes which now overlap at raw slots near the origin. Write \(g=(j,\ell,b,v,T)\). Assign every window row, including raw zero rows, the coordinates
\[
             (\Psi(k),g).
\]
The fibers are bounded since \(\Psi\) is injective and the state determines the window up to the bounded offset and copy labels. Edges between layers have bounded jumps by (KL11) and (KL5). For a frequency \(p\) and a reservoir group \(g\) of type \(p\), use
\[
                     (\Psi(p-v),g).
 \tag{KL12}
\]
Use the group identity for the other added rows as before. At a leaf with a nonzero requirement at \(p\) we have \(p=k+v+O(1)\). This follows by the same last-layer cancellation \(B_{L-1}^* F_{L-1}=I\), irrespective of the new intermediate ordering. At these incidences the word length of \(g\) is \(O(1+|p|)\) because \(j=O(1+\log\log |p|)\), \(L=o(R_j)\), and a nonzero incidence requires \(|p|\ge R_j/3\) up to a bounded correction. Zero requirements at dormant slots need no reservoir couplings.

Use the lists (KL8) with \(\widetilde{\mathcal G}\). They are still polynomially bounded. Distinct incident leaves per fixed \((p,g)\) are uniformly bounded, since \(k=p-v+O(1)\) and \(j\) is specified. The correction edges to the groups with this \(g\) are short by the nearest-neighbor property of \(\Psi\). In the reservoir trees an edge changes both \(p\) and \(v\) by bounded amounts, so (KL12) again has bounded displacement. The multiplicities remain bounded because \(p\) is determined by \(\Psi(p-v)\) and \(v\). All norm and algebraic estimates in Section 4 apply, and the modified (KL2) is now \(C/(N\log(2+N))\).

Use Section 5 on the group coordinates, retaining the additional window index as an ordinary integer. The resulting number of type coordinates is \(2d+(d+3)+6d=9d+3\), where \(2d\) comes from \(\Psi\). The remaining lifting and positivity argument in Sections 6–7 is unchanged. Discarding a Fourier ball in the new tail bound proves (KL10). This proves KL-log. \(\square\)




## 9. Verification

[The lattice checks](kernel_lattice_checks.py) test the neighboring Givens schedule on sizes 2, 3, 4, 7, 20 and 32 with maximum reconstruction residual below \(2.6\cdot10^{-15}\), and check nestedness, uniqueness and adjacency on 65,536 Hilbert slots. The quadratic lower bound for (KL13) evaluates above 0.00360. A sampled evaluation of the two separation inequalities over 30,101 values gives minima above 0.1709 and 0.00491 respectively. The proof uses the inequalities on the entire interval, independently of sampling. A two-shift scalar recursion with complex coefficients reached 1,180 state copies at depth seven and at most twelve merged parent contributions, with maximum residual below \(9\cdot10^{-16}\) in the equations after removing the unitary factors. This check isolates the recombination equations and uses finite nonasymptotic scales to avoid underflow. It does not test an infinite Euclidean placement by truncation. The separate [reservoir check](kernel_checks.py) tests the Gram and completion algebra.
