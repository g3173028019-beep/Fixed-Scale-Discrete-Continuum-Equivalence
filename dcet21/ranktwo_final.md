# RMx. Exponential spectral incidence on a positive fraction of every critical ball

Work with the fixed 17-mode product of [U4+](../dcet2/upper_four.md) and a finite positive list of rational rank two at the original five-observation protocol. Let \(U\) be the measured pair isometry and \(h_x=U^*(\mathbf1_x/\sqrt{\pi_x})\) its rows. Use the union-support graph, fixed center \(o\), and constants allowed to depend on the comparison. The theorem involves no spectral hypothesis on hidden directions.

**Theorem RMx.** Suppose \(|B_R(o)|\le C(1+R)^3\). For unbounded integer radii \(R\), at least \(cR^3\) individual sites in \(B_R(o)\) have the following property. Their row \(h_x\) has nonzero components at **at least \(\exp(c\sqrt R)\) distinct energies** in one common octave up to fixed factors,
\[
             [B^2/2,\,6B^2],\qquad
                       e^{c\sqrt R}\le B\le e^{C'\sqrt R}.        \tag{RMx1}
\]
The components may be tested just on the even-even sector. At all sufficiently large radii the same conclusion holds if \(\log q'=O(q^2)\) for consecutive convergent denominators of one independent ratio. The result also holds in an annulus \(\{x:\eta R<d(o,x)\le R\}\) for fixed sufficiently small \(\eta>0\). In an irregular time list the unconditional all-scale version gives \(cR^2K_2(R)\) such sites in the ball, using [RK1](ranktwo.md).

In particular a candidate with a uniformly finite number of spectral entries per site, or even with \(\exp(o(\sqrt R))\) entries at all but \(o(R^3)\) sites per large ball, cannot realize the record. This rules out direct use of the incidence mechanism in [CT](cubic_time.md), [CP](cubic_packet.md) and [C1](cubic_line.md) on a cubic comparison at the original list. It does not establish impossibility when rows may have arbitrary spectral support.

## Proof

Use the \(k\asymp K_2(D)\) inputs of [RK, Section 6](ranktwo.md) at parameter \(D\), starting with \(z_0\), and write \(W\) for their span on the positive-in-both-factors even-even sector. Its entire unit sphere lifts to sup norm \(\le e^{C_1D}\) and has smooth spectral tail above \(D^2\) bounded by \(e^{-cD^2+C_1D}\). Let \(g\otimes1\) be the next even letter, with bounded representative \(\widehat g\). Take \(d=\lceil A D\rceil\) with \(A\) large and fixed. The map
\[
       Y=U^*\mathbf1_{B_d(o)}M_{\widehat g}U|_W
\]
approximates \(M_{g\otimes1}|_W\) with error \(\le e^{-c_2d}\) in operator norm, by the lazy stationary gap and the preceding supremum bound.

Choose the first UW stage \(B\ge\exp(\epsilon\sqrt D)\). Since the next stage is the preceding one to the fixed power \(K\), one has \(\log B\le K\epsilon\sqrt D\) for all large \(D\). Choose \(\epsilon>0\) so small that \(10K^2\epsilon^2<c_2 A/2\). Apply the U411 windows of U4+, tensored with the second-factor spectral cutoff through \(D^2\) and extended by zero off the even-even sector. Their enclosing total-energy intervals are disjoint and ordered since \(B^{3/2}\gg D^2\), and contained in (RMx1). There are at least \(c B^{1/16}\) such windows. On every window \(Q_j\), the map \(Q_j Y\) has least singular value \(\gtrsim e^{-10\log^2 B}B^{-2-1/128}\) and norm at most \(C B^{1/64}\) times its least singular value. Indeed U411 applies to the truncated smooth inputs since \(B^\delta>D^2\), and both truncation errors are negligible compared with that lower bound.

Put \(J=\binom{d+2}{2}\) and partition the ordered windows into disjoint groups of size
\[
                       m=\lceil C_3 J B^{1/64}\rceil ,
\]
discarding the last incomplete group. At least \(G\gtrsim B^{3/64}/J\ge \exp(c_4\sqrt D)\) complete groups remain. On **each** group the restrictions of the \(J\) heat translates of the \(k\) columns of \(Y\) through degree \(d\) are independent. To verify this, a relation on the spectral union of that group yields a nonzero real vector exponential polynomial \(p(\lambda)\) with at most \(J\) distinct rates, with \(\Pi_\lambda Y p(\lambda)=0\) on the tested sector. At most \(J-1\) windows contain a common zero. The sum of the variations of the normalized directions on ordered nonzero samples in the other windows is \(\le\pi(J-1)\), since each random Gaussian hyperplane detects sign changes with expected count equal to the angular variation divided by \(\pi\), and every nonzero scalar combination has at most \(J-1\) real zeros. Hence one window has variation at most \(2\pi J/m\). Telescoping from its initial unit direction bounds its image norm there by this variation times \(\|Q_jY\|\), by orthogonality of the tail spectral projections. For fixed \(C_3\) sufficiently large this contradicts the least singular estimate.

Each translated column belongs to the span of the rows on \(B_{2d}(o)\), by heat intertwining and self-adjointness. Thus every group must meet the spectral support of at least \(kJ\) distinct rows from this ball. Summed over the groups this is at least \(kJG\) incidences. Since the ball has size at most \(C_5 D^3\), at least \(kJ/2\) sites must each meet at least \(kJG/(2C_5D^3)\) groups. The latter number is \(\ge e^{c_6\sqrt D}\) even with only \(k\ge1\). Different groups use disjoint energy sets. This proves the general assertion with \(R=2d\), and arbitrary large \(R\) follow by rounding and the scale comparability of RK. At \(D=q^2\), or at every large \(D\) under the arithmetic condition, \(k\gtrsim D\). Removing the smaller ball then costs at most \(C(1+\eta R)^3\) sites, absorbed by taking \(\eta\) small. \(\square\)

The same argument is invariant under arbitrary orthonormal row changes within the tested ball in the following precise sense. Project the restrictions of \(U\) to that ball onto any fixed choice of an orthonormal basis of its counting coordinates, chosen even after the spectral groups are specified. The translated columns still belong to the span of the corresponding new rows. Hence the same fraction and incidence conclusions hold in that basis. In particular no choice of local coordinates on the whole ball, even one allowed to mix sites within it freely, can produce a sparse spectral frame there. The annulus version for such changes uses a basis respecting the inner ball and the annulus.
