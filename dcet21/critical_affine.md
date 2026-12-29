# CA. A linewidth and jump alternative without a bound on the support

## 1. The result

Use the nonreversible Laurent row system of [CF](critical_frames.md) in critical dimension \(m=3d+1\). Every row \(u_y\) is nonzero. Occupancy in unit balls and physical jump lengths are uniformly bounded. At every letter choose any fixed local expansion of \(L_\nu u_y\) in neighboring rows. Count the associated directed edges \(y\to z\), with repetitions over the finitely many letters allowed. If useful, count all pairs within physical distance \(J\). The only multiplicity bound in the theorem is on spatial sites per unit ball. There is **no bound at all on the number of monomials, times, angular positions or central positions in a row**, and no coefficient bound.

Use a bi-invariant order with the time \(b\) compared first, and at each site write \(\hat g_y=\operatorname{lead}(u_y)\) for the greatest exponent. For any real functional \(\ell\) with \(\max_i|\ell(e_i)|=1\) and any real \(a\in[-1,1]\), put
\[
 p(b,v,w)=(b,\ell(v),\ell(w)),\qquad
 \xi(b,v,w)=a b+\ell(v),\qquad
 g_y=p(\hat g_y).
\]
Define the relative jump and linewidth
\[
   D(y,z)=\rho_{G_1}(g_y,g_z),\qquad
   W_y=\operatorname{diam}\xi(\operatorname{supp} u_y),
\]
using the right-invariant Carnot distance of CF. The map \(p\) is a homomorphism of the real groups. In particular \(D\) is unchanged by a common right monomial translation. Multiplication of the whole family on the right by a nonzero polynomial also preserves every \(D\) by the leading-product rule but may increase the widths.

**Theorem CA.** There are constants \(c>0,\ R_0<\infty\) depending only on the uniform bounds and \(d\) such that in any physical radius-\(R\) ball \(B\) centered on a nonzero row, \(R\ge R_0\), at least one of the following holds:
\[
 \begin{split}
  \#\{y\in B: W_y\ge cR\}&\ge cR^m,\\
  \sum_{y\to z\ {\rm inside}\ B}\min(R^2,D(y,z)^2)&\ge cR^{m+1}.
 \end{split}                                                        \tag{CA1}
\]
The directions and order can be chosen afresh for each test. Equations in the interior suffice. Equivalently, up to changes of constants, for each such test
\[
  R^{-2}\sum_{y\in B}\min(R^2,W_y^2)+
     R^{-1}\sum_{y\to z\ {\rm inside}\ B}\min(R^2,D(y,z)^2)
                                                        \ \ge\ c'R^m .
                                                                  \tag{CA2}
\]
The width alternative tests a single angular coordinate, including after subtraction of any time slope of absolute value at most one. In particular, exact time recoding alone cannot evade this result. Comparing to Theorem NT in [the earlier transport analysis](../equivalence_20261227b/next_transport.md), the new statement works at every large scale and for a single time-first order. Edge jumps may be unbounded. It is enough for their squared truncations to have mean \(o(R)\) in the tested ball to force macroscopic width on a positive density of rows.

### Horizontal packets with arbitrary gaps

If at most \(K\) values of \(\xi\) occur at each site, split the site by those values, retaining one packet per value. Projecting the original equations preserves the local equations of each packet, with edges chosen at the matching shifted values. Use the time-first greatest label of each nonempty packet. Their widths vanish. Then for every sufficiently large \(R\)
\[
                \sum_{y\to z\ {\rm inside}\ B}
                         \min(R,D(y,z))\ \ge\ c_K R^m\log R .
                                                                  \tag{CA3}
\]
No bound is imposed on the number of heat powers at fixed angular value when \(a=0\). This extends the packet hypothesis of CF. The same lower bound holds without splitting whenever the widths are bounded by a common constant. It also holds for the minimum group radius of coefficients giving a common left multiple for the two incident packets, up to a constant, since taking leading terms bounds the jump by twice that radius times the projection Lipschitz constant.

To see (CA3), sum the second alternative of (CA1) over disjoint radius-\(l\) balls at each dyadic \(l\le c'R\) as in [CF §4](critical_frames.md). The inequality \(\sum_l\min(l,D^2/l)\le4\min(R,D)\) proves the assertion. In general the same sum using (CA2) gives
\[
 \sum_{y\in B}\log\big(1+\min(R,W_y)\big)+
 \sum_{y\to z\ {\rm inside}\ B}\min(R,D(y,z))\ \ge\ c''R^m\log R
                                                                  \tag{CA4}
\]
for all sufficiently large \(R\). Indeed \(\sum_l\min(1,W^2/l^2)\le C\log(1+\min(R,W))\) for \(R\ge1\).

## 2. Small jumps along paths imply Lipschitz limit marks

Suppose (CA1) fails, with both normalized terms in (CA2) tending to zero along balls of radii \(R_i\to\infty\). Write \(R=R_i\). Work in a sufficiently small fixed inner concentric ball where [PV](../equivalence_20261227b/focus_pivots.md) applies. As in CF, over every physical ball of radius \(r\ge1\) there the marks are covered by at most \(M\) Carnot balls of radius \(Cr\) in \(G_1\). The constants are uniform for all projected directions of the stated norm. We use this with radii up to a fixed fraction of \(R\). All subsequent paths use less than this fixed fraction, including the initial displacements involved in selecting rows. Normalize physical length by \(R\), and use the corresponding group dilation after a common right translation.

For a path with all consecutive marked distances at most \(\epsilon R\), \(\epsilon=o(1)\), the marks of any \(s\) consecutive steps have diameter at most
\[
                          C_0 (s+1+\epsilon R).                    \tag{CA5}
\]
Indeed their physical locations lie in a ball of radius \(1+Js\), giving at most \(M\) covering balls. The path connects all the visited balls by successive jumps of length \(\le\epsilon R\). A simple chain through at most \(M\) balls proves (CA5). Upon interpolation by short Carnot curves this gives uniform convergence along subsequences to Lipschitz paths, with a common speed bound independent of how slowly \(\epsilon\) tends to zero. The physical speed bound is \(J\). Every subsequential Hausdorff limit of the compactly restricted position and mark sets has the same cover property at each small fixed radius after increasing \(C\) once. Write \(E\) for such a compact limit and \(\sigma=\mathcal H^m|_E\) in the product metric. Then \(\sigma\) is finite, by covering the physical box by \(O(r^{-m})\) balls of radius \(r\) and applying the mark cover. All path laws below have physical marginals bounded by a fixed constant times Lebesgue measure. Their joint marginals are therefore bounded by a fixed multiple of \(\sigma\).

## 3. The first family of paths

The projected coordinate \(\xi\) is additive on the group. Choose two signed unit letters with projected angular increments \(1,-1\). There is a sequence of these letters with the sum of their \(\xi\) increments bounded in absolute value by two at every prefix. For example, at step \(k\) arrange that the number of positive ones is \(\lfloor k(1-a)/2\rfloor\). The time increment is always one. A second, constant letter will be chosen with \(|\xi(s_\nu)|\ge1\). The parameters can vary with \(i\). Pass to a subsequence with \(a\) and those second increments convergent.

Fix a small constant \(T>0\) allowing two successive paths of \(\lfloor TR\rfloor\) steps deep in the interior. We need an initial set of order \(R^m\) with the time marks at the end of each first path larger by at least \(TR/2\) than at the start. We detail the choice of seed to avoid an implicit Lipschitz assumption on its neighbors. Take concentric physical balls of radii \(j\varepsilon R\) for \(j=0,1,\ldots,L\) in a further fixed interior subball of radius \(t_0 R\), with \(L=\lfloor t_0/\varepsilon\rfloor\). Write \(b_j\) for the greatest leading time in the \(j\)-th ball. All these times lie in a union of at most \(M\) real intervals of length \(O(t_0R)\) by the cover. If every increment were greater than \(TR/4\), at most \(M(1+C_1 t_0/T)\) members of this increasing list could occur. Choose \(\varepsilon>0\) small enough for a contradiction. Thus some \(j<L\) has \(b_{j+1}\le b_j+TR/4\). Use as seed a site of time \(b_j\) within the \(j\)-th ball.

Translate this row by distinct forward products through \(\lfloor\varepsilon R/(J+1)\rfloor\) steps. The resulting list has at least \(c_* R^m\) different leading labels by [CE5](../equivalence_20261227b/compact_equality.md), and belongs to the span of rows of the \((j+1)\)-th ball. All these leading times are at least \(b_j\). Divide the \(\xi\)-axis into half-open bins of length \(\delta_i R\), where \(\delta_i\downarrow0\) sufficiently slowly. Group the list by the bin containing the \(\xi\)-value of its leading label. The total number of used bins is \(O(\delta_i^{-1})\), because the seed is common and every forward increment of \(\xi\) is bounded.

For each bin separately, project the initial Laurent rows onto monomials with \(\xi\) in the bin and \(b\ge b_j\). The selected translated vectors are still linearly independent after projection, since their greatest monomials survive and are distinct. Hence we can choose the same number of physical rows with independent projections. At each new step shift the bin by the letter increment and raise the lower time threshold by one. Projection onto this new region intertwines the shift exactly. The exterior product of the independent projected vectors is nonzero after a letter, and expanding by the local equations gives a choice of one successor per row with independent projections. Within every bin the paths are disjoint at each time. At each path time the row has a monomial in the current projected region. In particular at the end its leading time is at least \(b_j+\lfloor TR\rfloor\), while each starting row has leading time at most \(b_j+TR/4\). Thus the claimed growth holds. The argument also works if there are other terms at its leading time.

Here is how to make the new choices of small parameters precise. Call sites of \(W_y>\delta_i R\) bad. Outside these sites each row meets at most a bounded number of the translated bins at a fixed step. On the bad sites the multiplicity is \(O(\delta_i^{-1})\). Choose \(\epsilon_i,\delta_i\downarrow0\) so slowly that
\[
 \delta_i^{-1} R^{-m}\#\{W_y>\delta_iR\}\longrightarrow0,\qquad
 \delta_i^{-1} R^{1-m}\#\{D(y,z)>\epsilon_i R\}\longrightarrow0 .
                                                                    \tag{CA6}
\]
The counts are over \(B\) and its directed edges. This follows from (CA2) at each fixed pair of tolerances. Thus only \(o(R^m)\) of the paths use any edge with jump exceeding \(\epsilon_i R\), even allowing \(O(\delta_i^{-1})\) visits per step on all \(\lfloor TR\rfloor\) layers. Discard those paths. At each time the number of visits to bad sites is \(o(R^m)\), and the others have bounded multiplicity. The same is true for every sublist. Restrict the starts to one of the boundedly many covering mark balls to retain a positive fraction, and recenter there. All the marked paths remain in a fixed compact set after scaling by (CA5).

Give each path mass \(R^{-m}\), and take weak limits of these measures on interpolated paths. Denote the first law by \(\Pi\). Its mass is bounded below by a positive constant. Marginal domination follows by the preceding counts and packing. In the limit,
\[
            b(T)-b(0)\ge T/2,\qquad a b(t)+v(t)
                           =a b(0)+v(0)\quad (0\le t\le T).       \tag{CA7}
\]
Indeed at every fixed time good visits have leading marks within \(2\delta_i R\) of the translated bin center. The bin motion is bounded along this sequence. The same approximation holds at time zero, and the exceptional mass tends to zero at either time. Check a countable dense set of times and use continuity. The rescaled \(b,v\) are evaluated after the common recentering, which preserves all horizontal differences.

## 4. Angular continuations

Launch the second constant letter from every first path at every step \(j<\lfloor TR\rfloor\). For a fixed launch step and bin, the actual current projected list is independent, since the exterior-product choices retained independence at every layer. Propagate again, shifting the projection region exactly as above for \(\lfloor TR\rfloor\) steps. For each fixed launch step the same bound on bin multiplicities holds and the discarded mass from long jumps tends to zero uniformly by (CA6). The launches use the first paths *after* all their previous restrictions. A subset of an independent list is independent.

Average the second path laws over the launch steps. The starting law in the limit is
\[
                 \mu=\frac1T\int_0^T (\operatorname{ev}_s)_\#\Pi\,ds .
\]
This follows by integrating continuous functions of the starting state, using uniform equicontinuity and the Riemann sums. The limit second path law has the same uniform domination of its marginals and
\[
                  a b(t)+v(t)=a b(0)+v(0)+h t,\qquad |h|\ge1  . \tag{CA8}
\]
This uses the second increment limit. The proof is the same as in (CA7). Thus the two path families have linked laws, even though their selection from a given row can differ.

## 5. Contradiction

Almost every first path has \(b'(s)\ge1/4\) on a set of positive length, uniformly from (CA7) and the speed bound. Every Carnot-Lipschitz path has a horizontal tangent almost everywhere as checked by the direct coordinate computation [NT, Section 4](../equivalence_20261227b/next_transport.md). Thus at these times its horizontal velocity \(X\) has \(X_b\ge1/4\), \(a X_b+X_v=0\). Shifting the first laws to these times gives a nonzero measure of short forward arcs with starting marginal bounded by \(\mu\). Shifting the second law to random times gives a law with starting marginal dominating \(\mu\) in the sense of absolute continuity, exactly as in [CF §3](critical_frames.md). Its horizontal velocities \(Y\) satisfy \(aY_b+Y_v=h\). Consequently all such pairs satisfy
\[
                  |X_b Y_v-X_v Y_b|\ge1/4 .
\]

Choose a finite net of physical and horizontal velocities of mesh sufficiently small in terms of \(M,C_2\) and the speed bound. Restrict both shifted path laws to a common set of positive starting measure where the two chosen velocity classes have positive starting densities, with a fixed positive lower bound on these densities relative to \(\sigma\). Restrict to a sufficiently short common duration, so the actual motions stay within \(\tau t\) of the predicted motions for every smaller \(t\), in the product Carnot metric. Here \(\tau>0\) can be chosen arbitrarily small before selecting the classes. This follows from differentiability and the same countable union argument in CF. The chosen net velocities have bracket of magnitude at least \(1/8\).

Apply the disintegration and concatenation argument of CF with the common restricted reference \(\sigma|_A\). The three consecutive short motions \(X,Y,X\) with durations \((1-\lambda)r,r,\lambda r\) can be realized from the same starting point for \(\lambda=0,1/M,\ldots,1\), for small \(r\). Their physical endpoints are within \(2\tau r\) of the common linear prediction. Their group endpoints are within \(o_{\tau\downarrow0}(1)r\) of the predicted products, uniformly in \(r\). Indeed right translate the start to the identity and dilate by \(1/r\), then use uniform continuity of multiplication on bounded sets for a product of three factors. The predicted group endpoints have common horizontal projection and pairwise central differences at least \(r^2/(8M)\). This contradicts the finite cover upon choosing \(\tau\) sufficiently small. The contradiction proves CA. \(\square\)

The statement concerns each choice of the row presentation or of its packet splitting. A common denominator can itself introduce large widths. The alternative (CA1) does not by itself rule out a critical comparison.
