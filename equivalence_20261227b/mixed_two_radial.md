# A support obstruction for every placement of the two squared radial motions

## 1. Statement

Consider the high-coordinate realization of [MD](mixed_device.md) at rank two and dimension four, with its [radial polynomial matrices](mixed_device_radial.md). A possible way to try to lower the upper bound from four to three is to fold the slots differently, using only the actual edges of the squared operators. This note proves a barrier even to such a placement. The mechanism uses two matrix entries of the squared motions. It does not assume locality on unused edges of the raw coordinate grid.

The angular basis is real, with functions \(1,\sqrt2\cos(\ell\theta),\sqrt2\sin(\ell\theta)\) for \(\ell\ge1\), and \(x_1=|x|\cos\theta,\ x_2=|x|\sin\theta\). We retain the labels of the radial construction. An input \(i\) uses all radial levels through \(L_i=Bq+(B+1)i\), with \(B\ge2\), and has a normalized evaluation column at \(x_i\) with constant-terminal factor \(F_i\). The active coordinate map at radial level \(m\) is the same on each angular slot and is denoted by \(V_m\) here. In MD,
\[
          V_m:(v,w)\longmapsto W_m(Ov+w),
\]
where the first component uses only \(i\) with \(L_i\ge m\) and \(w\) belongs to the complementary space. It is unitary onto the active row slots. For \(m=L_i\), \(V_m e_i\) is an isolated signed coordinate vector by construction. The argument works for any such maps, irrespective of the choice of rotation schedule.

Write \(S_1,S_2\) for the two high matrices obtained by the common change of coordinates from \(\eta^2 J_{1,i}^2,\eta^2 J_{2,i}^2\) and the infinite complement. Join slots whenever either matrix has a nonzero entry. Let \(Q\) be the input isometry in these coordinates. Fix \(z\) in the high space. Suppose a proposed placement assigns each slot to a cell with uniformly boundedly many slots. In the proposed graph of cells or atomic sites require only the following two conditions.

1. Each slot has a representative vertex. Each vertex represents boundedly many slots, and the endpoints of any slot edge are at bounded graph distance \(C_0\) from each other.
2. For a fixed center \(o\) and constants \(c,C>0\), every slot \(w\) obeys
\[
                  |(Qz)_w|\le C e^{-c\,\operatorname{dist}(o,w)} ,                \tag{R1}
\]
where the distance refers to its representative.

**Theorem TR.** For any fixed \(A>0\) put
\[
                   I_A(E)=\{i:\lambda_i\le E,\ |z_i|\ge e^{-AE}\}.
\]
There are constants \(C_A,c_A>0\) for which, for all sufficiently large \(E\),
\[
        |B_{C_A E}(o)|\ \ge\
               c_A E^2\big(|I_A(E)|-C_A E\big)_+ .             \tag{R2}
\]
Consequently a separated placement with bounded jumps in three dimensions requires \(|I_A(E)|=O_A(E)\) for every fixed \(A>0\). This restriction follows from the **support** of the actual squared radial motions. In particular the choice of no further edges between coordinate neighbors, or a much less regular assignment of slots to cells, cannot by itself remove this restriction.

For the conditional law of MD take \(z=V_0\Pi_H(f^2)\) with \(f\) any nonconstant observed eigenprobe as in that construction. The two assumptions hold under every regrouping retaining the prescribed conditional laws and their local-motion representation. In detail, the normalized extra coefficients of \(g^2\) on secondary cells are \(Qz\), by the strong pair identity (FE7) for an observed pair and (FE16). More generally the same is true if one imposes these coefficients directly in a new high-channel law. A slot housed in a cell \(x\) is paired with a unit vector supported there, so its coefficient is at most \(\|g\|_\infty^2\sqrt{\pi_{\rm cell}(x)}\). A gap on constants' orthogonal complement for a listed transition gives exponential stationary mass tails about any fixed site by the lazy contraction estimate of [FM](five_mixed_lower.md). Bounded graph diameters of the individual cells thus give (R1). The same reasoning works with \(g\in L^{4+\epsilon}\) by Hölder. A nonzero high matrix element between cells requires at least one atomic edge between them for that auxiliary step. Each auxiliary step has all loops positive, so every such edge persists in the support of any listed product containing that step, including the adjoint product. Both auxiliary directions occur since the time list has rank two. This proves the first condition as well, with a bounded change in graph distance inside cells. If considering a Euclidean placement alone, the same proof works with Euclidean distances and balls in (R1)–(R2), using the jump bound to pass from the graph tail estimate to a Euclidean one.

## 2. Distinguished endpoints of observable size

Use \(p_m=\epsilon e^{-\alpha\sqrt m}\) for \(m\ge1,\ p_0=1\) as in (D1)–(D6). At radial level \(L_i\) and angular degree zero the transformed input \(e_i\) occupies one row slot \(w_i\). All other inputs have zero entry there, by unitarity of \(V_{L_i}\) and isolation of \(e_i\). Its component is \(F_i P^0_{L_i}(\rho_i^2)\) up to sign. From (D6) and the estimates just before that equation the ratio to \(P_{L_i}^0(0)=p_{L_i}\) lies in \([1/2,1]\) for sufficiently large indices. The \(F_i\)'s have a common positive lower bound. Since \(\sqrt{L_i}\le C(1+\lambda_i)\) by (D1), we have
\[
                  |(Qz)_{w_i}|\ge c_1 e^{-C_1\lambda_i}|z_i|
\]
outside a finite initial list. By (R1), for \(i\in I_A(E)\) all these endpoint representatives are at distance at most \(C_2(A) E\) from the center. In the count below discard the indices with \(L_i<5E\) and the finitely many exceptions. At most \(C_3 E\) indices are discarded.

## 3. Transport inward without loss of rank

Consider only angular degree zero. Before any row coordinate change, the entry between levels \(m,m-1\), \(1\le m\le L_i\), of
\[
                         J_{1,i}^2+J_{2,i}^2
\]
is nonzero, with a common positive lower bound on its modulus after discarding sufficiently small input indices. To see this in the infinite uncorrected model, multiplication by \(x_1^2+x_2^2\) is multiplication by \(t\). Its angular-degree-zero entry is the Jacobi coefficient \(-b_m/4\) by the definition of the radial measure. These have modulus at least \(\epsilon e^{-\alpha}/4\). For a degree-zero row at level \(m\), the only neighboring angular degree is one, at radial level \(m\) or \(m+1\). The analogous possibilities from \(m-1\) are \(m-1,m\). Thus the only intermediate radial level for the displayed entry is \(m\). In particular truncating at \(L_i\ge m\) removes no such term. When \(L_i>m\) the boundary correction cannot affect this entry. When \(L_i=m\), (D9)–(D10) change the operator by a quantity tending to zero in norm as \(i\to\infty\). The same holds for the squares by the common norm bound. This proves the claim, and the complementary infinite copies retain the original coefficient.

Let \(H_m\) denote the rectangular block of \(S_1+S_2\) from the degree-zero rows at level \(m\) to those at \(m-1\). Every nonzero element of this block is an edge of at least one of \(S_1,S_2\). Unitarity on every level and the preceding scalar calculation give
\[
                    H_m V_m e_i= c_{m,i} V_{m-1}e_i,\qquad
                                c_{m,i}\ne0                    \tag{R3}
\]
for the retained \(i\) whenever \(1\le m\le L_i\), with the fixed scaling \(\eta^2\) absorbed in the coefficients. Neither a lower bound on the long product of these scalars nor nonvanishing of individual Givens angles is needed.

Put \(s=\lfloor E\rfloor\). For a target radial level \(m\) let \(I_m\) be the retained endpoint indices with \(L_i-s\le m\le L_i\). Starting from \(w_i\) for each such \(i\), at most \(s\) successive applications of (R3) give nonzero multiples of the pairwise orthogonal vectors \(V_m e_i\). It follows that at least \(|I_m|\) distinct degree-zero row slots at level \(m\) are reachable from these endpoints in at most \(s\) slot edges. Indeed their union of supports has at least that size by linear independence, and each output coordinate with a nonzero matrix product has a path of nonzero entries. Equivalently this argument can be made directly in the finite-propagation model, where every encountered row has finite support.

## 4. Angular directions on the same radial level

Keep only radial levels \(m\) for which neither \(m\) nor \(m+1\) equals an ending depth \(L_j\). In any consecutive \(s\) levels at least \(c_4 s\) such levels occur for large \(s\), because \(L_j\) have spacing \(B+1\ge3\). At every retained level \(m\), all active copies are unmodified through \(m+1\), including the rows used in the following square entries. Therefore the block of \(S_1-S_2\) at the same radial level from an even cosine angular degree \(\ell\) to \(\ell+2\), \(0\le\ell\le m-2\), is a nonzero scalar times the identity on the active row indices.

Indeed in the original coordinates the operator, divided by \(\eta^2\), is multiplication by \(x_1^2-x_2^2=t\cos(2\theta)\) on that block, since all intermediate levels are at most \(m+1\). Its cosine coefficient between \(\ell,\ell+2\) is nonzero, including the constant to degree two. For \(k=m-\ell\) its radial coefficient is
\[
              \int P_k^\ell(t) P_{k-2}^{\ell+2}(t)
                                              t^{\ell+2}\,d\mu(t).
\]
This is nonzero because \(t^2 P_{k-2}^{\ell+2}(t)\) has degree \(k\) and nonzero leading coefficient, so its projection onto the degree-\(k\) orthonormal polynomial for \(t^\ell d\mu\) cannot vanish. Every active copy has the same entry. Since the same \(V_m\) is applied at both angular degrees, the block remains a scalar identity. Each of its nonzero entries is an edge of at least one actual squared motion.

All the target levels in Section 3 are at least \(4E\) up to integer rounding. From each of the \(|I_m|\) reachable zero-degree slots at such a good \(m\), take at most \(s\) further steps along these cosine edges. This produces at least \(s|I_m|\) distinct slots at level \(m\), within distance \(2s\) of the selected endpoints. Different \(m\)'s give disjoint sets of slots. Summing first in \(m\) and then in \(i\),
\[
   \sum_{\text{good }m} s |I_m|
                  \ge c_4 s^2\big(|I_A(E)|-C_3 E\big)_+ .
\]
All these slots lie in a ball of radius \(C_A E\) after passing to their representatives. Dividing by the uniform multiplicity bound proves (R2). \(\square\)

## 5. Actual smooth sources to which the barrier applies

### A full open residual class in dimension four

Use the residual subset of the open set in [MA](lead_mixed.md) with its auxiliary input parameter \(r=3,d=4\). We use the smooth first-square property only. The actual two-step comparison at issue has rank two. The first probe alone already supplies the following fact on the metric, independent of which rank-two times are eventually tested.

For arbitrarily large \(R\), put \(S_R=R\log\log R\). At least \(c R\log R\) singular values of the operator of smooth canonical columns \(K_t f^2\) exceed \(e^{-C S_R}\), with \(O(R\log R)\) columns and all \(t\ge1\). This is test 1 in MA Section 2, obtained from [MV](mixed_volume.md). It also holds without restricting the coefficients to the smaller moment-zero space. Fix any full eigenbasis extending the observed eigenfunctions. Put \(z_i=\langle\phi_i,f^2\rangle\) on the high directions beyond the finite primary correction. For \(E=(C+2)S_R\), retain the directions through energy \(E\) where \(|z_i|\ge e^{-E}\), and also all the fixed low and primary directions. The omitted part of any of these columns has norm at most
\[
                         C'(1+E)e^{-E}.
\]
Above \(E\) this follows from \(t\ge1\), and through \(E\) from the threshold and the \(O(E^2)\) eigenvalue count. The operator norm of the omitted column map is at most a further factor \(O(\sqrt{R\log R})\) larger, still \(o(e^{-C S_R})\). Thus the retained projection has rank at least \(c R\log R\). The same argument applies on the active high space in spectral coordinates adapted to the projected pairs, since omitted inactive directions have zero square coefficient. Removing the finitely many primary slots, we obtain
\[
                      |I_1(E)|\ \ge\ c'R\log R
                                     \ \gg\ E .
\]
Here the ratio to \(E\) diverges. The mask \(V_0\) in MD is one past the primary block. No lower bounds on individual eigenvalue gaps or any specified ordering of the corresponding coefficient sizes are assumed.

It follows from (R2) that every placement of the squared radial motions satisfying the stated elementary representation conditions has
\[
             |B_{C_5 E}(o)|\ge c_5 E^3
                                          \frac{\log E}{\log\log E}
\]
along an unbounded sequence. Thus dimension four in MD is sharp on this class **for this array construction and every repacking satisfying the two conditions in Section 1**. This argument uses only the preexisting first-square spectral data of the smooth metric. No scalar test in the two-clock model requires a third heat time.

### A warped metric with a larger power obstruction

An explicit family with a larger power in (R2) follows from [Theorem J](five_joint.md). Its scalar product probe \(F\) on the smooth warped four-torus has coefficients \(\prod_{a=1}^3 c_{n_a}^{(a)}\) at distinct sector energies \(\sum_{a=1}^3 a_a\mu_{n_a}^{(a)}\). By [JW](five_joint_windows.md), for arbitrarily large \(R\) all \(1\le n_a\le R\) give coefficients of absolute value at least \(e^{-3\sqrt R}\). The energies lie below \(E=C R^2\) for a fixed \(C\), by \(\mu_n^{(a)}=n^2+O(1)\). Each sector direction gives the stated lower bound for the norm of the full eigenspace projection of \(F^2\). In any orthonormal basis of the full eigenspace some coordinate is at least \(e^{-3\sqrt R}/(C' E)\), by the full Weyl count. These coordinates occur at distinct energies. After omitting the finite initial part, \(|I_1(E)|\ge c E^{3/2}\) along this sequence. Thus
\[
                            |B_{C_6E}(o)|\ge c_6E^{7/2}.
\]
This is a geometric restriction on actual squared radial motions for the indicated smooth source at rank two. The known unrestricted lower bound in Theorem J uses other time lists, and is not invoked here.

## 6. Limitation

The argument is not a lower theorem for every realization of the same record. The isolated coordinate at the last radial level and the independent inward transport (R3) are particular features of the exact dilation in MD. A general conditional law need not exhibit them. The unrestricted rank-two question still asks whether three coordinates can be achieved by a different realization, or ruled out by an intrinsic argument. [TE](mixed_two_escape.md) instead gives an intrinsic necessary condition for any three-dimensional model, with no reliance on this dilation.

### Finite support check

At \(r=2,L=6\), radial profile \(\alpha=0.1,\epsilon=0.35\) and evaluation radius \(0.019\), I evaluated the 49-dimensional corrected coordinate pair by Fourier quadrature and weighted Jacobi QR as in MD. The squared sum gave all five nonterminal radial entries \(-b_m/4\) to error below \(10^{-8}\), and its ending radial entry was approximately \(-0.276\). The six nonterminal cosine-raising entries checked in the difference of squares had moduli between \(0.053\) and \(0.168\). The full eigen-equation residual was below \(1.1\cdot10^{-14}\). These checks are finite verifications of the two types of graph edges used in the proof.
