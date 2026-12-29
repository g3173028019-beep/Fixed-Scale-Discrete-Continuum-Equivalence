# Sharp dimension bounds from the graph of the recovered operators

**Extension.** For bounded multiplicities the detection assumption in Corollary S2 can be dropped on replacing the energy graph volume by the actual projected orbit count of [M](lead_multiplicity.md) and [AM](audit_multiplicity.md). [AS](audit_spectral.md) gives one model on the full late ray.

## 1. Statement

Use the all-order framework of [F](lead_frame.md) at a fixed nonconstant complete cutoff on a closed connected smooth Riemannian manifold, with probability volume. Fix \(0<t_0\le t_1<\infty\). The reached space \(\mathcal H\) reduces the heat and all real observed multiplications. Use a real orthonormal eigenbasis \(1,\phi_i\) of \(\mathcal H\), adapted to the observed band, whose nonconstant indices form a finite set \(O\) within the list \(I\) of nonconstant indices. Write \(\Gamma\) for the graph on \(\{0\}\cup I\) joining distinct basis indices for which
\[
         T_{pij}=\int\phi_p\phi_i\phi_j\ne0
                       \quad\text{for some }p\in O,\qquad \phi_0=1 .
\]
This graph is connected by cyclicity of \(1\). The basis is a choice in the recovered system. Write \(V_\Gamma\) for supremal ball volume.

**Theorem S.** Suppose the reached kernel
\[
        1+\sum_{i\in I}e^{-t\lambda_i}\phi_i(x)\phi_i(y)
\]
has a positive minimum over the interval and the manifold square. This holds in particular for a reached space closed under absolute values, for [immersed bands](lead_immersions.md), and for arbitrary reached spaces on sufficiently late intervals, by [SG §4](../dimensions_20261227/spectral_graph.md). If for an integer \(n\ge1\) and some \(b>n+1\)
\[
          V_\Gamma(R)\le C (1+R)^n/\log^b(2+R),                  \tag{S1}
\]
there is one exact model on the entire lattice \(a\mathbb Z^n\) for every time in the interval, including all mixed positive gaps. Its commuting reversible stochastic steps are positive semidefinite with a common finite jump bound and precisely the designated closed cutoff. Every nearest-neighbor pair has a positive transition.

In particular \(n>\rho(\Gamma)\) always suffices, where \(\rho\) is the upper uniform polynomial growth exponent. This removes a coordinate from the combination of generic graph placement and the earlier [label construction D](../dimensions_20261227/duality_max.md) off the critical exponent. There is no restriction on spectral multiplicities in this upper theorem.

**Corollary S2.** Suppose each reached energy is simple. Let \(n_*\) be the least separated dimension for any fixed infinite time subset of the interval, with uniform jumps and the kernel hypothesis above. Then finiteness is equivalent to uniform polynomial growth of the intrinsic energy graph \(G\), and
\[
       \max(1,\lceil\rho(G)\rceil)\le n_*
                     \le\lfloor\rho(G)\rfloor+1.                \tag{S2}
\]
If (S1) holds at a positive integer \(n=k=\rho(G)\), the lower value is attained. If
\[
              \sum_{j\ge1} 2^{-jk}|B_G(0,2^j)|=\infty,           \tag{S3}
\]
the upper value is forced. Both lower bounds apply also against a fixed finite list of rational rank greater than the candidate dimension. In particular no kernel sign condition is needed for the two-sided bounds on the least dimension admitting some list of rank greater than that dimension when the times may be chosen freely, including arbitrarily late times outside the previously fixed interval.

Here \(G\) has one vertex per reached energy, with an edge for each nonzero block of an observed multiplication. The same conclusions hold with uniformly bounded multiplicities if a fixed length suffices from every nonzero vector of each energy to get a nonzero component in each adjacent energy, using words of observed multiplications followed individually by spectral projections. The basis graph then maps to \(G\) with uniformly bounded fibers, giving (S1) whenever its analogue holds for \(G\). Without the detection condition an abstract path of nonzero blocks may have zero product.

## 2. Necessity and the rooted obstruction

[SG §§2,5](../dimensions_20261227/spectral_graph.md) gives the packing bound, using [F](lead_frame.md) for the finite-list variant. More explicitly, let \(h_x\) be the evaluation rows of the recovered isometry, normalized by \(\langle h_x,1\rangle=1\). Each has at most \(K\) energies uniformly. Using any one step, each \(\Pi_\lambda h_x\) and \(M_p\Pi_\lambda h_x\) lies in the span of the rows of a ball of constant radius about \(x\), by interpolating on its energies with positive powers of that step and using (F1) by adjunction. Thus multiplication and projection each cost a fixed radius on spans of rows. Every such neighborhood contains \(1\) in its span. Detecting a neighbor in bounded length, then projecting once more, gives the volume bound at an arbitrary starting energy, since the number of different energies in a row is bounded.

Let \(b_i=|B_G(0,8^i)|\). In a ball of radius \(C8^i\) about **every** microscopic vertex there is a common subspace of dimension at least \(b_i\). Choose one nonzero vector at each target energy by a path from \(1\), using detection at each step. The same vectors work for all centers. A strengthening of [O9](orders_return.md) shows
\[
       \sum_{i\ge0} b_i\,8^{-in}<\infty                           \tag{S4}
\]
in any feasible dimension \(n\). Use the nested cubes of O9 with scales \(s_i=C'8^i\) and \(C'\) sufficiently large. Start at \(X_{-1}=X\), taking \(X_0\) a maximal \(C'\)-separated net so even the bottom cubes contain the requisite ball. Inside one level-\(m\) cube \(Q\), the numbers \(A_i\) of descendant cubes satisfy \(A_i\gtrsim |Q|s_i^{-n}\), \(A_m=1\). The defect inequality gives
\[
  |Q|\ge\sum_{i=0}^{m-1} b_i(A_i-A_{i+1})
       =b_0 A_0+\sum_{i=1}^{m-1}(b_i-b_{i-1})A_i-b_{m-1}.
\]
Since \(|Q|\ge b_{m-1}\), division and summation of the geometric tail prove (S4). The dyadic test is equivalent by monotonicity. The same proof works for the dimensions of the projected orbits of \(1\), without any multiplicity or detection assumption.

## 3. Placing cells near their original locations

Put \(X=\mathbb Z^n\). Let \(E\) be any finite core of \(\Gamma\) containing \(0\) and the observed indices. The moving types are the indices \(u\notin E\), with height \(h(u)=d_\Gamma(u,E)\). Keep one additional head type \(o\) and a buffer type \(v\), both based on singleton cells and initially at their base \(x\). For each moving type use the aligned dyadic partition of \(X\) of side \(2^j\) when \(2^j\le h<2^{j+1}\). Denote by \(C_u(x)\) its cell containing \(x\).

A cluster is a pair \((u,C)\) of a moving type and one of its cells. Make two clusters adjacent if their types are neighbors in \(\Gamma\) and their cells intersect. The height is 1-Lipschitz. The initial location \(f(u,C)\) is the linear interpolation from the center of \(C\) to the center of its dyadic parent with parameter \((h-2^j)/2^j\). This is Lipschitz along edges, including the step into the parent partition. Its distance from every \(x\in C\) is at most \(2h\) in sup norm.

The hypotheses for [anchored placement](placement_anchored.md) follow as follows.

* In a radius-\(R\) cluster ball starting at height \(h\ge 4R\), the number of types is bounded by \(V_\Gamma(R)\). The dyadic cells have comparable sides and are all inside one cell of the largest side encountered, since intersecting dyadic cells are nested. For each type only a bounded number of its cells occurs.
* Over a spatial cube of side \(R\), count clusters of heights \(R\le h\le T\). There are at most \(|E|V_\Gamma(\lceil T\rceil)\) possible types. For a fixed type only boundedly many cells can contribute, by the initial displacement bound and the cell side comparable to \(h\). On any fixed-ratio height annulus the bound is \(C'|E|(1+R)^n/\log^b(2+R)\).

Theorem PA and integer rounding give locations \(F_u(x)\) constant on cells, with bounded total occupancy, bounded distance between corresponding locations for adjacent types at the same \(x\), and
\[
                       \|F_u(x)-x\|_\infty\le 5h(u).             \tag{S5}
\]
The coefficient 5 is independent of \(E\). Local multiplicity and edge lengths may depend on \(E\). Different components use the same joint occupancy estimate, as in the finite-subset proof of PA with infinite distances between components. The head and buffer add two clusters per point.

For a set \(A\) of moving types all in a fixed radius \(L\) of an index \(i\) satisfying \(h(i)>L\), take the coarsest dyadic partition among these types. Group their clusters inside each coarsest cell. The number of cells per type is bounded in terms of \(L,n\), because \(h\) varies by at most \(2L\) with minimum one. The location diameter is bounded. Compare each cluster at an \(x\) in its own cell to the type of coarsest cell at that same \(x\), along paths via \(i\) avoiding \(E\). The coarsest location stays fixed throughout the cell. If all heights are bounded in terms of \(L\), one may include the head in \(A\), by (S5).


## 4. Balance and choice of profiles

For a large energy \(D>\Lambda\) take \(E=\{i:\lambda_i\le D\}\) including zero. Thus \(|E|\) grows at most polynomially in \(1+D\), by Weyl's law. Denote \(h(i)=d_\Gamma(i,E)\), zero on \(E\). Use product probability \(\mu(x)\propto \beta^{\|x\|_1}\) on \(X\), with \(\beta=1/32\). Give the types masses \(p_u\) by normalizing
\[
                 1,\qquad \delta,\qquad
                 \delta^{1+h(u)}/|E|
\]
for the head, buffer and moving types respectively, with small \(\delta>0\) independent of \(D\). Give a cluster of type \(u\) on a cell \(C\) mass \(p_u\mu(C)\).

Use the buffer to make the total mass at every location \(y\) equal to \(\mu(y)\), by the following form of [D2](../dimensions_20261227/duality_max.md). Before normalization route the base contribution of each moving type back from \(F_u(x)\) to \(x\) on a monotone lattice path. At any location \(y\) its total outgoing flow over all such paths is at most
\[
         \mu(y)\sum_{h\ge1} V_\Gamma(h)\delta^{1+h}
                        (10h+1)^n\beta^{-5nh}
                      \ \le\ \tfrac12\delta\mu(y)
\]
for sufficiently small \(\delta\), by (S5) and the bound \(|E|V_\Gamma(h)\) on the type count for height \(h\). Split the buffer at each base according to these outgoing amounts, moving only one edge and keeping the rest fixed. The net change is exactly the desired correction by cancellation on every path. The resulting clusters have law \(\pi\), bounded occupancy, and head mass fraction exactly \(p_o\) at each location. Both \(p_o\) and \(1-p_o\) are bounded below independently of \(D\).

Write \(w_*=(\sqrt{p_u})_u\) and \(e_o\) for the head unit vector in the type space. We need unit, nonnegative profiles \(w_i\) at each nonconstant basis index, with \(\langle w_i,w_j\rangle\) arbitrarily close to one on edges. All parameters controlling the approximation can be chosen independently of \(D\).

Choose \(\eta>0\) small and \(L\) large. For \(h(i)>L\) let \(\xi_i\) be the normalization of the vector on moving types with entries
\[
             \exp(-\eta d_\Gamma(i,u))\mathbf 1_{\{d_\Gamma(i,u)\le L\}} .
\]
Neighboring such vectors can be made arbitrarily close uniformly. For the untruncated exponentials on the entire graph the coordinate ratios are in \([e^{-\eta},e^\eta]\). The discarded squared norm is at most \(\sum_{l>L}V_\Gamma(l)e^{-2\eta l}\) and the retained norm at least one. Normalization distorts the difference by at most a factor two when measured relative to the smaller norm. Since \(h(i)>L\), the truncated vector has no entry in the core.

Use these successive definitions, with a large integer \(T>L+2\).

1. At \(h=0,1\) take \(w_*\). From \(h=1\) to \(h=T+1\) move on the shorter unit great-circle arc from \(w_*\) to \(e_o\) with constant speed.
2. Keep \(e_o\) to \(h=T+2\). For \(h\ge T+2\) put
\[
        w_i=\cos\theta_i\, e_o+\sin\theta_i\,\xi_i,\qquad
   \theta_i=\frac\pi2\min\{1,(h(i)-T-2)/T\}.
\]

Along an edge the difference is bounded by \(\pi/T\) plus the bound for the \(\xi_i\). Thus for any chosen \(\chi>0\), we can arrange
\[
            1\le\omega_{ij}:=\langle w_i,w_j\rangle^{-1}
                      \le 1+\chi\qquad(T_{pij}\ne0,\ i,j>0).      \tag{S6}
\]
If either index is observed and the triple is nonzero, the two profiles are both \(w_*\). Define \(\alpha_i(z)=w_i(u)/\sqrt{p_u}\) at a cluster \(z\) of type \(u\). Each has unit norm in \(L^2(\pi)\), and at most \(C|E|\) nonconstant indices are active at any cluster. Indeed all indices at height \(\le 2T+2\) number at most \(|E|V_\Gamma(2T+2)\) and every remaining active index must be within \(L\) of the type.

## 5. Local averaging and uniform domination

Let \(E_*\) average conditionally by location, and let \(J\) lift functions of the location to the clusters. For each distinct support \(A\) of a profile in stage 2, let \(E_A\) average on the groups of Section 3 and vanish on the other types. The conditional mass fraction of type \(u\in A\) is \(p_u/p_A\), \(p_A=\sum_{u\in A}p_u\), by additivity on the coarsest cell. These are orthogonal projections. In this part constants may depend on the profile precision but are independent of \(D\). We have
\[
       \sup_u\#\{A:u\in A\}\le C|E|,\qquad
       \sup_A p_A/\min_{u\in A}p_u\le C|E| .                      \tag{S7}
\]
For a moving type use the \(L\)-ball bound for incidence, and for the head use the \(2T+2\) height bound. Among moving types the height difference is \(\le2L\). When the head occurs all moving types present have bounded height, which costs the factor \(|E|\).

Take \(M\ge1\) an integer upper bound for the first quantity in (S7), of order at most \(C|E|\). Form a reversible positive semidefinite stochastic average \(E'\) by summing the \(E_A/M\) and filling the row deficits on the diagonal. Let \(H_X\) be the nearest-neighborhood product motion of [D §4](../dimensions_20261227/duality_max.md) for \(\beta=1/32\). It is positive semidefinite with norm \(\theta_0<1\) off constants. Put
\[
       B=\left((I+E_*+E'+JH_XJ^*)/4\right)^N,\qquad
             ((3+\theta_0)/4)^N< e^{-t_1\Lambda}.
\]
This is local, with norm off constants below the cutoff and all transitions between neighboring locations positive. It dominates \(4^{-N}\) times each summand entrywise. Define channel matrices by
\[
 W_i=
 \begin{cases}
 B & h(i)=0,\\
 M_{\alpha_i} E_* M_{\alpha_i}&1\le h(i)\le T+1,\\
 p_A M_{\alpha_i} E_A M_{\alpha_i} & h(i)\ge T+2,\quad A=\operatorname{supp}w_i .
 \end{cases}                                                     \tag{S8}
\]
They are positive semidefinite contractions, projections in the last two cases by conditional normalization. At stage 1 the ratio \(\alpha_i\) is constant separately on the head and its complement and uniformly bounded there. At stage 2 use (S7). This proves
\[
    0\le W_i\le C|E|^2 B\quad\text{entrywise},\qquad
     W_i\alpha_i=\alpha_i,\quad
     W_j\alpha_i=\omega_{ij}^{-1}\alpha_j\quad(T_{pij}\ne0).
                                                                    \tag{S9}
\]
For the last equality with \(h(j)=0\), both profiles are constant in the ratio coordinates. When \(j\) uses \(E_*\) the incoming profile also has just two head classes, including the one-step plateau at the head. When \(j\) uses \(E_A\) the conditional average of \(\alpha_i\alpha_j\) is \(\langle w_i,w_j\rangle/p_A\). This proves the formula even when the input vanishes on some of these types.


## 6. Turning the channel identities into the claimed exact model

Here are the choices in an order that avoids dependence on the growing core. Let \(M_i=\|\phi_i\|_\infty\ge1\) and \(c_*>0\) be the kernel minimum. Choose \(0<\epsilon\le 1/8\) with \(12\epsilon\sum_i e^{-t_0\lambda_i}M_i^2<c_*/4\). Put
\[
 c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
 \kappa=\frac{(1-c)^{3/2}\epsilon^3}{(1+\epsilon^2)^{3/2}}.
\]
Take \(\chi\) so small that \(\chi V_\Gamma(1)\sum_{p\in O} M_p<\kappa/2\), then make all profile choices in Section 4 and fix \(N\). Now choose \(D\) sufficiently large for
\[
          (1+4C|E|^2)\sum_{\lambda_i>D} e^{-t_0\lambda_i}M_i^2<c_*/4 . \tag{S10}
\]
Here \(C\) is the uniform constant of (S9). This is possible by the polynomial Weyl bound and the summability at \(t_0/2\), giving an exponential tail. In particular the graph distance to a low-energy state has not been estimated by its energy.

At each cluster use the finite probability construction [D, equations (14)–(16)](../dimensions_20261227/duality_max.md) on the active indices. For clarity take a cubature node \(y\) reproducing products through degree four, and independent symmetric signs \(Z,\xi_p'\) and \(\sigma_i\) for the observed and unobserved indices respectively, with \(Z\) shared. Put \(V_p=\xi_p'\). For the unobserved active indices put \(V=(I+F)^{1/2}\sigma\) with
\[
   F_{ij}=\kappa^{-1}\sum_{p:T_{pij}\ne0}
                          (\omega_{ij}-1)T_{pij}\xi'_p .
\]
Here the sum uses \(p\in O\). The absolute row sums are below \(1/2\) by (S6), so the variables have absolute value at most two by the binomial series. Then
\[
   A_i=\frac{(1+\epsilon\sqrt c\,Z)\phi_i(y)
                           +\epsilon\sqrt{1-c}\,V_i}{\sqrt{1+\epsilon^2}}
\]
are centered orthonormal variables with \(|A_i-\phi_i(y)|\le4\epsilon M_i\). Their conditional triples with an observed letter \(A_p\) are \(\omega_{ij}T_{pij}\) for nonzero triples and zero otherwise. Indeed the cubic coefficient of the cubature term is one by the choice of \(c\), and the noise correction follows by conditioning on the signs \(\xi'_p\). If \(i\) or \(j\) is observed no correction is needed. The constant and the linear and quadratic orthogonality relations follow by the centered signs, cubature and \(\mathbb EF=0\). The number of outcomes is uniformly bounded by finite-dimensional convex hull reduction and the active count.

With \(G_0,G_i\) the conditional coefficients of a site function against \(1,A_i\) (extend by zero for missing indices), set
\[
 P_t G=B G_0+\sum_i e^{-t\lambda_i}A_i W_i G_i,\qquad
                 U1=1,\quad U\phi_i=\alpha_i A_i .
\]
Orthogonality shows that \(U\) is isometric and the steps are commuting, reversible and positive semidefinite, with the asserted cutoff by the norm bound on \(B\) and \(\lambda_i>\Lambda\) for every non-designated index. On every positive cluster entry of \(B\), divide a transition by that entry and by the conditional destination mass. The mean and core contribution approximate the truncated kernel at the two cubature nodes to within \(12\epsilon\sum_i e^{-t_0\lambda_i}M_i^2\). The omitted and actual tails together are bounded by (S10), since \(|A_i|\le2M_i\). Thus the quotient exceeds \(c_*/2\). Elsewhere all terms vanish by (S9). The row sums are one.

Lastly (S9) cancels the triple correction and gives \(P_t U=UK_t\) and \(P_t M_{U\phi_p}U=U K_t M_{\phi_p}\). This proves all mixed words by induction. There are boundedly many sites at each integer location and at least one from the head. Splitting atoms to a fixed count \(m^n\) per location and filling \(a(my+\{0,\ldots,m-1\}^n)\) at location \(y\) gives the full lattice, adding only null channels. This finishes Theorem S.

## 7. Scope

The proof also accepts the iterated logarithm in PA, replacing the denominator in (S1) by \(\ell^{n+1}\ell_2^B\) as specified there. No example is claimed here of a smooth simple spectrum attaining every graph profile. A multiscale density cost is visible even when \(G\) itself fits in dimension \(n\). The rooted test and the upper theorem concern different ball counts. Resolving all critical cases would require controlling both the growth at the unit and the worst local concentration, or a different invariant.
