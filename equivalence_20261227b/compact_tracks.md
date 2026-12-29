# Compact errors in \(3d+5\) spatial dimensions

27 December 2026. This strengthens the compactness conclusion of [CF](compact_frames.md) by using smaller frequency windows. Its rate of compactness is weaker. The two estimates in CF remain separate.

**Theorem CT.** For any closed flat \(d\)-manifold, any specified complete finite Laplace cutoff containing nonconstants, any fixed heat time \(\tau>0\), and any fixed spacing \(a>0\), there is a reversible positive semidefinite probability step on the full lattice \(a\mathbb Z^n\), \(n\ge3d+5\), with strictly positive stationary masses, every loop and nearest-neighbor edge and a finite jump bound. It matches the complete cutoff, restricted transition, and every stationary word of the retained band with strictly positive integer waits. All the forced multiplier errors are compact on the whole reached space. In fact for some \(\sigma=\sigma(d)>0\) one has
\[
           s_j(M_{Uf}U-UM_f)\le C_f j^{-\sigma/d}
\]
for every retained \(f\).

Thus the least dimension with compact errors for the first four-torus phases belongs to **\([13,17]\)**, by [KF](../dimensions_20261227/kernel_freedom.md). This proof supplies no attainment at 13. It does not address the stronger weak Schatten or Lorentz exponents of CF.

## 1. The placement problem

We use [KT](../dimensions_20261227/kernel_anytime.md) with the recombination solver of [KL](../dimensions_20261227/kernel_lattice.md). In the original solver a whole \(d\)-dimensional Fourier cube moves through a sequence of unitary factors. Its slot \(k\) remains a separate part of the spatial address at every depth. We will let the slots move on paths inside an existing coordinate. There are two points to verify.

* When a unitary factor mixes slots, every nonzero matrix entry, including the adjoint contribution for the reverse step, must join nearby positions. Multiplicity at each position must stay bounded even at the mixing time.
* The solution at the last layer uses reservoir groups for the frequencies \(p=k+v+O(1)\), where \(v\) is the state displacement. Groups for one \(p\) must be connected, and lists at nearby frequencies must allow the bounded-degree bipartite trees for the Hermitian completion. A terminal slot ordering by itself gives none of these properties.

We solve the second problem by defining the reservoir sheet for \(p\) over a full finite box of auxiliary coordinates \(z\) by the formula \(v=p-\Phi(z)\). Only on the terminal slots need the common Lipschitz map \(\Phi\) recover \(k\). Throughout the proof the spatial geometry means an integer address for the coefficient problem. [KT Section 5](../dimensions_20261227/kernel_anytime.md) passes to the physical lattice with one extra dimension.

### A sublinear estimate for CF1

Use the group \(G\), the generators and \(\gamma\) of [CF1](compact_frames.md). Its integer central map, denoted here by \(J:G\to\mathbb Z^{2d+2}\), satisfies
\[
 \begin{split}
     J(0)&=0,\qquad \|J(g)-J(g')\|_\infty\le C(1+d_G(g,g'))^\gamma,\\
     g&\longmapsto (b,v,J(g))\quad\text{is injective}.
 \end{split}                                                     \tag{CT1}
\]
Indeed in (CF7) a single summand has norm at most \(C L_k^\gamma\) and generator differences at most \(C L_k^{\gamma-1}\). For two vertices at distance \(t\ge1\), sum the norm bounds twice for \(L_k\le t\) and the difference bounds times \(t\) for \(L_k>t\). Both sums are \(O(t^\gamma)\), uniformly over the finite truncations. The diagonal limit, fixed rescaling and integer floors preserve the displayed bound. We choose one sufficiently large frame base depending only on \(d\) and henceforth fix
\[
         \sigma=\frac{1-\gamma}{16d},\qquad 0<\sigma<1.
\]

## 2. Small windows with many layers

Use Euclidean frequency radius \(r=|p|\). At dyadic scales \(R=2^j\) sufficiently large put \(m_R=\lfloor R^\sigma\rfloor\). Take the profiles of KL Section 2 with mesh \(m_R\) in place of \(\lfloor\delta R\rfloor\). Explicitly, write
\[
 \varphi_l(t)=\begin{cases}\cos(\pi(t-l)/2)&|t-l|\le1,\\0&|t-l|>1,\end{cases}
 \qquad
 \phi_\omega(p)=\varphi_j(\log_2 |p|)
            \prod_{i=1}^d\varphi_{\nu_i}(p_i/m_R),\qquad
 \omega=(j,\nu).
\]
The profiles on the far region form a unit vector \(\phi(p)\) with
\[
       \|\phi(p)-\phi(q)\|_2\le C r^{-\sigma}
              \quad\text{for bounded observed shifts }q-p .
 \tag{CT2}
\]
Indeed there are boundedly many terms at both points, all relevant \(R\) comparable to \(r\), and each factor has bounded Lipschitz constant before scaling. Each active window uses a cube of side \(4m_R\) centered at \(c_\omega=m_R\nu\), with the same zero guards as in KL. Its \(M=(4m_R)^d\) slots all have radius between \(R/3\) and \(3R\). Here \(M\) counts slots, not sidelength.

Use these profiles in KT Section 3.1 with \(L(r)=r^\sigma\) in the radial amplitude formulas there. Retain the auxiliary cutoff \(H\), starting radius \(R_0=(16\sqrt d\,H)^{25/16}\), ramp \(\xi\), angle \(\theta_p\), and head amplitudes of KT. The principal and residual amplitudes in the notation of that proof are
\[
 t(r)=\arctan\!\left(\xi(r)r^\sigma/R_0^2\right),\qquad
 w(p)=\sin(t(r))\phi(p),\qquad b_p=\sin\theta_p\cos(t(r)).
\]
Set \(t=0\) below \(R_0\). The angle remains separate from all head transitions. The ratio bound \(1\le r_{pq}\le1+\delta\) of (KT3) is unchanged. In the far region, dividing a neighboring change of \(t\) by \(\cos t\), or taking the logarithmic derivative of \(\cos t\), costs \(O(R_0^{\sigma-3})\) on the ramp and \(O(1/r)\) beyond it. The profile variation times \(\tan t\) costs \(O(R_0^{-2})\) by (CT2). Thus the squared distance of neighboring \((w,b)\), divided by \(2b_p b_q\), is uniformly small there. The near-region argument of KT is unchanged. On the positive support
\[
                 b_p^{-1}\le C(1+|p|)^\sigma
\]
uniformly for large \(H\). For each finally fixed \(H\), \(b_p=O_H(|p|^{-\sigma})\) at infinity.

For each window prescribe the integral depth
\[
                         L=\lfloor R^{1/4}\rfloor .
\]
Factor the full \(M\)-by-\(M\) unitary Fourier synthesis matrix into at most \(M(M-1)/2\) successive two-row rotations of consecutive indices in an arbitrary ordering of the slots, and a diagonal unitary. This follows by eliminating below each diagonal entry from the bottom upwards. An upper triangular unitary is diagonal. Inverting the rotations gives the required product. We insert identity factors in this product to realize the prescribed depth. The schedule in Section 3 proves there is room.

Use precisely (KL3)–(KL5) with these factors, depth \(L\), state \(g=(b,v,T)\), finitely many offsets \(\zeta\), copies with values \(\pm c_0 e_i\) as in KT, and a sufficiently large constant amplitude exponent in \(a_\ell=R^{-B_0\ell}\). In a forward application of \(\Lambda\) followed by the shift \(s'\), the updates are
\[
       (b,v,T)\longmapsto(b+1,v+s',T+v).
\]
The reverse contributions copy the earlier state, with the exceptional first reversal allowing the finite observed offsets from the cyclic multiplier. The scalar block rule of KL depends only on unitarity, bounded row and column counts of the factors, \(F_\ell=B_\ell F_{\ell+1}\), and the Fourier identity at the root. All these hold with the new ordering. In particular adjacent state copies differ by a bounded word distance in \(G\), by the right increments in (KL5) and their inverses. Thus
\[
      d_G(g,0)\le C_1 L,\qquad |v|\le C_1 L,\qquad
      |T|\le b(L+2)J_0
 \tag{CT3}
\]
for every generated row, increasing \(C_1\) once. Here \(J_0\) bounds the observed shift lengths.

Since \(L=o(R)\), all nonzero raw frequencies and their finite shifts still have norms comparable to \(R\), beyond the outer split in KT. The exponent in (KL3) is nonnegative by the same quadratic estimate as in KL, using (CT3). The number of states and slots per window is polynomial in \(R\). Even a bound counting all windows at that scale is polynomial, because \(|c_\omega|=O(R)\) and the centers are distinct integer points. This coarser bound is needed here since the state displacement can exceed the small mesh. For a fixed input \(p\), only boundedly many dyadic \(R\)'s are possible, all comparable to \(|p|\). The ordinary Gram below the principal rows is diagonal by unitarity and the partial single-coordinate form of (KL3). Its contribution can therefore be made at most \(\nu b_p^2/8\) by increasing \(B_0\) and then \(H\), as all subprincipal amplitudes have the factor \(R^{-B_0}\) or smaller. The signed copies have zero weighted Gram. At the fixed positive time the analogue of (KL6) is bounded by
\[
            C\exp(-cR^2+C_{B_0}L\log R).
\]
This follows by iterating the same scalar recurrence, independent of the number of other windows. It decays faster than any inverse power. Thus the only issues remaining in the sparse solver are placement and reservoir completion.

## 3. Moving the slots along one central coordinate

Use \(3d+4\) integer coordinates \((z,v)\) with \(v\in\mathbb Z^d\), \(z\in\mathbb Z^{2d+4}\). Write \(z\) locally as the concatenation of \(\ell,b,J(g)\) plus an offset to be specified. By (CT1) and (CT3) choose \(C_2\ge1\) with \(\|J(g)\|_\infty\le C_2 L^\gamma\). Fix an integer
\[
                   D=\lceil 10(C_2+1)L^\gamma\rceil
\]
and let \(e\) be the first unit vector of the \(J\)-part of \(z\). Number the slots \(a=1,\ldots,M\) and call their raw frequencies \(k(a)\). At depth \(\ell\) place the row for slot \(a\) and state \(g\) at
\[
            z=o_\omega+(\ell,b,J(g))+y_a(\ell)e,\qquad v=v(g).
 \tag{CT4}
\]
The paths \(y_a\) normally have value \(Da\). For a rotation of slots \(a,a+1\), insert \(D\) identity layers while decreasing \(y_{a+1}\) one at a time to \(Da\). Apply the rotation in one layer while these two values agree at both ends of the layer. Use \(D\) more identity layers to reverse the motion. All other slots stay put. The diagonal factor needs no motion. Since
\[
     D M^2=O(L^\gamma R^{2d\sigma})=o(L),
\]
all operations fit, and we pad at the end with identities, in particular leaving the final layer an identity. At the last depth all paths are back at their original values. Also \(DM=o(L)\), so every local \(z\)-offset in (CT4) has norm at most \(C_3 L\).

Across any nonzero block entry, the two path values differ by at most one, since a change of slot occurs only at a meeting. This includes the adjoint entries. The other changes in (CT4) and in \(v\) are bounded by (CT1), (KL5) and the depth increment. For a fixed address inside a window, \(\ell,b,v\) are determined. Apart from at most the two slots involved in the current operation, all slot intervals of radius \(C_2L^\gamma\) about their path values are disjoint and disjoint from the moving pair. For each possible slot, \(J(g)\) and \(b,v\) determine the state by (CT1). This bounds the fiber by a constant after including the offsets and signed copies.

### Disjoint window locations

The offset \(o_\omega\) can be chosen with norm \(O(R)\) so that distinct windows have disjoint \(z\)-boxes of radii \(C_3 L\), and on the union of the terminal \(z\)'s the prescription \(\Phi(z)=k(a)\) is uniformly Lipschitz. Here are explicit choices. Use the first \(d\) coordinates of \(o_\omega\) for \(c_\omega\), the next \(d\) for
\[
                 P(c_\omega\bmod P),\qquad
        P=\lceil(10C_3+10)L\rceil
\]
with residues in \([0,P-1]\), one more coordinate for \(R\), and the rest zero. These are translations of the local coordinate vectors in (CT4), so the same coordinates may also carry depth, state or path values. There are enough coordinates since \(2d+1\le2d+4\). The extra offsets have size \(O(L^2)=O(R^{1/2})\).

At the same scale, if residues differ then offsets differ by at least \(P\) somewhere. If they agree then the different centers differ by at least \(P\). The boxes are disjoint and separated by at least \(P-2C_3 L\). For two terminal addresses in different windows at this scale, the difference of their raw frequencies is bounded by the distance of the addresses plus \(2C_3L+O(m_R)\), using the first \(d\) offset coordinates. The separation absorbs the additive error. For different dyadic scales the \(R\)-coordinate separates the boxes by at least a fixed multiple of the larger \(R\) once the initial radius is large. This also separates every terminal address from zero by a multiple of its \(R\).

Within one window the terminal paths of distinct slots differ by at least \(D\), so their terminal \(z\)'s are separated by at least \(D-2C_2 L^\gamma\), even for different \(v\)'s. The raw frequencies differ by \(O(m_R)\), which is \(O(L^\gamma)\) since \(\gamma\) in CF is chosen close to one. The same slot always has the same raw frequency. Thus the prescription on terminal \(z\)'s together with \(\Phi(0)=0\) is well-defined and Lipschitz. Extend it to a map
\[
                  \Phi:\mathbb Z^{2d+4}\to\mathbb Z^d
\]
by extending each component as \(\inf_y(\Phi_i(y)+C\|z-y\|_\infty)\) over the prescribed set with a common sufficiently large integer \(C\). Each infimum is an integer bounded below by \(-C\|z\|_\infty\) and gives the required Lipschitz extension.

## 4. Reservoir sheets and the Hermitian equations

Retain the finite-width correction blocks, paired corrections, and singletons of KT Section 3.2. Put each at \(z=0\), with \(v\) some frequency in its support. Zero rows with no required equations may be omitted. There are boundedly many such nonprincipal rows per frequency. All frequencies in any one such row or its required equation differ by a bounded amount.

For each ordinary high frequency \(p\) with \(b_p>0\), make the reservoir list
\[
 \mathcal R_p=\{(z,p-\Phi(z),c):\|z\|_\infty\le
              C_4(1+\|p\|_\infty),\quad 1\le c\le C_5\}.
 \tag{CT5}
\]
The last label is a finite copy number with no new spatial coordinate. Take \(C_4,C_5\) fixed sufficiently large integers. The address determines \(p=v+\Phi(z)\) uniquely. Every list is a full integer box with finitely many copies, of size polynomial in \(1+|p|\). Take the simplex group for each list element, with the same total ordinary Gram \(\nu b_p^2/4\) at \(p\) as in KT, divided uniformly over all groups. In particular the inverse group matrix norm is \(O(\sqrt{|\mathcal R_p|}/b_p)\). This is the only change of list sizes in the diagonal budget. Add the remaining singleton mass as in KT. The two exact Gram identities in (KT2) follow from the identical contributions of the same channel classes.

Write \(F=[Q,C'_1Q,\ldots,C'_m Q]\), \(G_{\rm out}=Q\Lambda_{\rm out}[I,A_1,\ldots,A_m]\) as in KT Section 4. Here \(m\) is the number of real probes. After the successive layer couplings the residual \(H'=G_{\rm out}-S^0F\) vanishes on all internal circuit rows. At a terminal row of slot \(a\), every incident frequency \(p\) in \(F\) or \(H'\) has
\[
                  p=k(a)+v+O(1)=\Phi(z)+v+O(1).
\]
Indeed the terminal raw coefficient uses \(k(a)+v\), the requested equations have bounded shifts, and the incident parents have bounded changes in \(v\) and the same slot after the final identity. This remains true if the terminal raw coefficient is zero. All nonzero incidences have \(|p|\asymp R\) and \(\|z\|_\infty=O(R)\). Thus there is a group of (CT5) with the same \(z\) and nearby \(v\) for each required \(p\), by the choice of \(C_4\). For a fixed \((z,p)\) there are boundedly many incident terminal rows, since their \(v\)'s belong to a bounded ball and (CT4) has bounded fibers. The added finite-width rows satisfy the same conclusions at \(z=0\). Hence \(C_5\) can assign distinct groups to all incidences.

For clarity, the remaining completion uses the following geometry. Within a single list, the coordinate grid on \(z\) together with the finite copy edges is connected with bounded degree and bounded jumps by Lipschitzness of \(\Phi\). For any interacting \(p,q\), \(\|p-q\|_\infty=O(1)\), and the two underlying boxes are nested with radii differing by \(O(1)\). Matching the common \(z,c\) uses bounded jumps. Taking a spanning tree of the smaller box with its copies, add one cross edge between the two lists for each tree edge at its two endpoints. This is a tree on all matched pairs, since contracting the matching gives the original tree. Attach the larger list's remaining vertices to the coordinatewise clamped positions of the smaller box with the same copy labels. Every added edge has bounded length and every clamped target has bounded multiplicity. This gives the required bipartite tree.

More explicitly the coupling from a nonreservoir terminal row \(a\) to its assigned group \(\alpha\) at \(p\) is \(H'_{a,p}R_\alpha^{-1}\), with \(R_\alpha\) the square restriction of \(F\) there. Include its adjoint. For the residual \(H''\) now on the groups, \(F^*H''\) is Hermitian because \(F^*G_{\rm out}\) is Hermitian by the Gram identities. The desired row totals \(R_\alpha^*H''_{\alpha,q}\) and the adjoint column totals therefore agree after summing in each frequency pair. Peeling the bipartite trees just described solves these row and column sums. For a single frequency peel its own tree, using adjoint reverse entries and a final Hermitian diagonal. Each assigned block \(Y_{\alpha\beta}\) costs at most the sum of the initial total norms. The final coupling \(R_\alpha^{-*}Y_{\alpha\beta}R_\beta^{-1}\) solves the equations. This is the Hermitian completion of [K Section 5](../dimensions_20261227/kernel_sparse.md) with the stated new geometry.

The outer system uses no head row or frequency with \(b_p=0\), by the separation of the near and outer regions in KT. Its matrix elements before reservoir completion decay faster than any inverse power of the incident frequency by Section 2 and the heat decay. The list lengths, inverse group matrices and bounded shift neighborhoods cost only polynomial factors. The same holds uniformly as \(H\) grows, since \(b_p^{-1}\le C(1+|p|)^\sigma\) on the positive support. The new completion has uniformly bounded degree, so the outer operator norm still satisfies (KT4). Address jumps are uniformly bounded as well.

## 5. Near frequencies, positive motion and compactness

For the near part \(S_{\rm in}=Q\Lambda_{\rm in}Q^*\) of KT Section 4, all contributing reservoir addresses satisfy \(\|z\|_\infty=O(1+H)\) by (CT5), and \(\|v\|_\infty=O(1+H)\) by \(\Phi(0)=0\) and its fixed Lipschitz bound. The other contributing rows have the same bound. No principal window meets the near range. The list lengths and the total near count remain polynomial in \(1+H\). Thus the coordinate contraction, folding to nonnegative types and reservation of the zero type for heads in KT Section 4 give bounded displacements independent of \(H\) and at most polynomially many channels per type. Restricting the complex identities to the real form changes the multiplicity bound only by a fixed factor.

The resulting number of type coordinates is \(2d+4+d=3d+4\). The balanced lifting and entrywise positivity argument of KT Section 5 apply with one extra dimension. They use the exact two Gram and two propagated identities (KT2), the polynomial channel bounds, and high matrix decay (KT4). In particular the fixed length of the positive motion dominating every required transfer can be chosen before the final choice of \(H\). The conditional angular laws are unchanged. The squared step has the full cutoff and all the asserted positive-gap words, nearest-neighbor edges and loops. For a flat quotient use the invariant low-sector projection of KT Section 6. The norm equivalence there changes only constants.

For the finally fixed \(H\), all nonprincipal high channels on a sufficiently distant tail have total Gram at most \(\operatorname{diag}(b_p^2)\), and the ordinary phases multiply the principal labels pointwise. The principal error for each observed shift is controlled by \(\|w(p)-w(p+s)\|_2=O_H(|p|^{-\sigma})\), by (CT2) and the radial bound of Section 2. The nonprincipal terms have the same operator bound on a tail, since the observed values are bounded, the missing Gram has that square-root bound, and the shifts have bounded length. Thus removing \(O(N^d)\) Fourier inputs leaves error norm \(O_H(N^{-\sigma})\). This proves the singular-value assertion, also upon restriction to the forced reached space. All constructions used one fixed time and one final lattice at the prescribed spacing. \(\square\)
