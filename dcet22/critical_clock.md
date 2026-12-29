# KC. A single angular axis with the entire time variable hidden

## 1. Result

In the one-step compact-error problem let \(m=3d+1\) and use the notation
\[
   A_{b,v,w}=U^b X^w T_v,\qquad
   (b,v,w)(b',v',w')=(b+b',v+v',w+w'+b'v),
   \qquad L_\nu=T_\nu U,\qquad \nu=0,\pm e_i .
\]
The time-scaled positive definite quadratic form \(Q\) has polarization \(D_Q\). As in [KA](critical_axis.md), rows are at sites of bounded occupancy of unit balls, with bounded jumps. The idle \(U\) acts by a real reversible scalar matrix with positive reversing masses. We require only bounded-propagation scalar matrices for the other letters. It suffices to have the equations in the interiors of arbitrarily large physical balls centered on a nonzero row. The coefficient field is complex or a complex ultrapower.

Fix the first axis and let
\[
 H=\{(b,v,w):v_1=w_1=0\},\qquad
             u=v_1,\qquad c=w_1-bv_1 .
\]
The classes \(gH\) under right multiplication are exactly the fibers of the pairs \((u,c)\). Write \(\mathcal D_H\) for the Ore division ring of the twisted Laurent algebra on \(H\), which is the same algebra with one fewer angular axis, including the **entire** time variable. The domain and common multiple proofs in [KF](../dimensions_20261227/kernel_freedom.md) apply also to this subgroup. For \(d=1\) this is the ordinary rational field in \(U\). A polynomial in \(z=X_1\) is written to the left of its hidden coefficients. All visible denominators below are scalar Laurent polynomials in this convention.

**Theorem KC.** Suppose that each row admits an expression
\[
           a_y=\sum_{u\in I_y}T_{ue_1}
                  Q_{y,u}(z)^{-1}
                   \left(\sum_{c\in I_{y,u}} z^c a_{y,u,c}\right),
             \qquad 0\ne a_{y,u,c}\in\mathcal D_H,                \tag{KC1}
\]
where \(|I_y|,|I_{y,u}|\le K\) and each \(Q_{y,u}\ne0\) has exponent diameter at most \(D\), for fixed finite \(K,D\). There is no common denominator hypothesis, no bound on numerator gaps and no restriction to a diagonal \(Q\). Then
\[
                   n\ge 3d+3\quad\text{with a reversible idle},\qquad
                   n\ge 3d+2\quad\text{for directed equations}. \tag{KC2}
\]
The directed version requires only arbitrary local scalar actions of all the prescribed letters. All conditions may be imposed on local representatives, possibly different for every large ball, with uniform counts, occupancy and jump bounds. A finite number of copies of the hidden module can also be used. No positivity of the formal coefficients is needed.

Thus for the square four-torus a coding using finitely many pairs on **just one axis**, even after forgetting all heat times and all six transverse exponents, cannot attain dimension 13 or 14. Local bounded-degree rational denominators in the one visible central variable are permitted, even though clearing them on a whole ball can create large support. This strengthens the two-axis [VH](../equivalence_20261227b/focus_torus_currents_hidden.md) and the one-axis [KA](critical_axis.md) in the integer-coordinate case. Indeed each old visible triple contributes at most one new pair and finitely many denominators may be combined within one pair. The obstruction is sharp for the additional condition on the **formal** coefficient equations: the disjoint-label construction of [CL §5](../equivalence_20261227b/compact_sharp_loci.md) has this property at \(n=3d+3\) for the displayed coefficient relations. For the general stochastic comparison, the upper bound \(3d+3\) is known by [CU](../dcet2/circuits_upper.md), with no need for (KC1) as an extra assumption. We have not proved that every comparison must have representatives of the indicated form.

## 2. Raw coefficients and approximate propagation

A full monomial at a position \((u,c)\) is, up to a nonzero scalar, \(T_{ue_1} z^c A_h\), \(h\in H\), since the center cross term contributed by the right time \(b\) is \(bue_1\). Distinct \((u,c)\) give a right direct sum with coefficients in \(\mathcal D_H\), by common right clearing in the subgroup. To check independence under the additional scalar denominators in (KC1), first commute a common scalar Laurent factor through each \(T_{ue_1}\) on the left. Conjugation just rescales the scalar variable. Thus one can clear all the displayed denominators by a common nonzero left polynomial in \(z\). Right clearing then suffices. All equations at a finite test may equivalently be read as identities of scalar rational functions in \(z\) with vector coefficients in the \(\mathbb F\)-space \(\mathcal D_H\).

Write \(\nu=\nu_1e_1+\bar\nu\) and \(q_\nu=e^{-2D_Q(\bar\nu,e_1)}\). The action on a term \(T_{ue_1} C(z)\) is
\[
 L_\nu(T_{ue_1} C(z))
     = e^{-Q(ue_1)}q_\nu^{-u}\,
        T_{(u+\nu_1)e_1} z^{-u}
                       \mathcal H_\nu C(q_\nu z),\qquad
              \mathcal H_\nu a=T_{\bar\nu}U a\in\mathcal D_H.    \tag{KC3}
\]
Here \(\mathcal H_\nu\) acts only on the vector coefficients after bringing all visible powers to the left. The identity follows from
\(U T_{ue_1}=e^{-Q(ue_1)}T_{ue_1}X_1^{-u}U\)
and \(T_{\bar\nu}X_1=q_\nu X_1T_{\bar\nu}\). In particular on the idle we have \(q_0=1\) and \(\mathcal H_0=U\). Scalar twists depending on \(c\) never act on the hidden vector itself.

Normalize each denominator to exponents in \([0,D]\). As in [KA §2](critical_axis.md), isolate the target angular coordinate and clear only the denominators in the incident physical star. Comparing coefficients on connected components of the resulting bounded intervals and recovering the original input coefficients by triangular elimination gives
\[
       \mathcal H_\nu a_{y,u,c}\in
          \operatorname{span}\{a_{y',u+\nu_1,c'}:
                   |y'-y|\le J,\ |c'-c+u|\le C_0\}.               \tag{KC4}
\]
Indeed all shifted source terms have exponent \(c-u\) up to bounded enlargement by the product of the scalar denominators. Each interval component has bounded length, since the total number of intervals in the star is bounded. The source polynomial times a nonzero scalar polynomial inside that component determines each of its original coefficients. The substitutions in (KC3) only multiply by nonzero scalars. This proves (KC4) with fixed \(C_0\). In particular every entry has a successor with the indicated positional error for every letter.

## 3. Clock recovery by moving far along the one axis

Assume contrary systems exist on expanding physical balls. Take \(R\to\infty\) sufficiently slowly that \(R^{2m+10}\) is negligible compared to the available radii. From a nonzero entry follow (KC4) along \(+\!e_1\) or \(-e_1\) chosen to increase the absolute value of its angular coordinate. After \(\lceil R^{2m+8}\rceil\) steps reach a marked center \((u_*,c_*)\) with \(|u_*|\ge R^{2m+8}\). Use its physical location as origin. We will work on regions of size \(O(R)\) with arbitrarily large fixed constants. Recentering at a large angular label is possible whatever the original time powers were.

For a mark \((u,c)\) give it the following **lifted** positions in \(G_1\):
\[
                    (b,v,w)=(b,\ u-u_*,\ c-c_*+bu),
                               \qquad b\in\mathbb Z .             \tag{KC5}
\]
Retain only bounded scaled regions, with \(|b|,|v|=O(R)\), \(|w|=O(R^2)\). Each mark then has at most one retained lift, because increasing \(b\) by one changes \(w\) by \(u\) of magnitude much larger than \(R^2\). The chosen center has the identity lift. A successor as in (KC4) takes \(b\) to \(b+1\), \(v\) to \(v+\nu_1\) and
\[
                         w\longmapsto w+(b+1)\nu_1+e,
                                      \qquad |e|\le C_0 .          \tag{KC6}
\]
This is precisely the bounded central error of [KR5](critical_rational.md). These particular lifts recover the central displacement as well as the time. The projection to a single **integral** angular coordinate is what allows this finer rescaling. No choice of a second axis is involved.

In nearby portions of a bounded scaled region one may recenter (KC5) at any occupied lifted origin \((b_0,v_0,w_0)\) by group right translation. In fact \((b-b_0,u-u_0,c-c_0+(b-b_0)u)\) is exactly the right-relative label when \((u_0,c_0)\) was its packet. This formula implies closure of the resulting classes of pointed limits under further recenterings and blowups. One may initially impose only \(|u_*|/R^{m+3}\to\infty\) to allow all fixed rescalings with room to spare. Local Hausdorff convergence uses bounded physical and group windows. All marks in every such window are retained. Paths of length \(O(R)\) with bounded increments from one of these marks remain in a fixed larger scaled window independently of all coefficients.

## 4. The upper rank at a recovered clock

Call a list of entries independent when their coefficient vectors are independent over \(\mathbb F\) separately at each marked \((u,c)\). In dimension \(m\) the local rank bound \(O(R^m)\) follows from boundedly many entries per site. In dimension \(n=m+1\), the following argument gives this rank bound in every physical radius-\(R\) ball, restricting to the indicated large-angular part. It also works at any fixed positive fraction of \(R\), with an absolute constant times the corresponding radius to power \(m\).

For each retained \(u\), choose an integer \(r_u\) with
\(|r_u-c_*|\le |u|/8\). Partition the central powers at this angle according to the unique \(j\in\mathbb Z\) for which
\[
                      -|u|/2\le c+ju-r_u< |u|/2 .                \tag{KC7}
\]
This index increases by one under the true idle \(c\mapsto c-u\), for either sign of \(u\). Choose \(r_u\) so that no numerator exponent in the tested physical neighborhood is within \(2D_0+2\) of a partition wall, where \(D_0\) exceeds the total exponent width after star clearing. At most \(O(R^n)\) integer offsets are forbidden, by counting the finitely many marks of that neighborhood. This is less than the number of candidate offsets for large \(R\), uniformly over bounded scaled regions. Include the outermost needed layer. All retained (KC5) labels have \(j=b\), independently of which such \(r_u\) is chosen, since their corrected central displacements are \(O(R^2)=o(|u|)\).

The idle equation thus respects these clock bins exactly, by clearing star denominators before cutting and dividing afterward. For a packet cut to the \(j\)-bin define its aligned coefficient vector by removing its \(T_{ue_1}\), substituting the shifted exponent \(c+ju\) and applying \((e^{-Q(ue_1)}U)^{-j}\) on the hidden coefficient space. In other words the coordinate change is multiplication by \(z^{ju}\) and application of this inverse power to its vector coefficients. These operations turn the idle transfer from \(j\) to \(j+1\) in (KC3) into the identity on aligned coefficients. This is valid on the formal division module and all current charges use only finite vector lists over \(\mathbb F\). The scalar \(e^{-Q(ue_1)}\) is always nonzero, regardless of the size of \(u\). There is no passage to its ordinary limit.

The rank current of [KR §2](critical_rational.md) now applies with starting label \((u,j)\), using aligned vectors at \(j\pm i\) in layer \(i\). Every used physical edge marks one such bin at each endpoint, and their index difference \(2i+1\) determines the layer, then the starting index. The bounded packet count gives uniform aggregate congestion. The number of independent rational pieces in a radius-\(R\) ball is \(O(R^m)\). By the numerator extraction bound (KA3) the same holds for each list of independent entries there. In applying that bound use the independent changes of basis for each \((u,j)\) and the scalar denominator degree \(D\). All marks of one \((u,c)\) have the same clock index. Clock bins that contain no retained lifts may be used in these calculations if necessary. They are part of the exact recurrences, and all counts remain uniform.

## 5. Growth and vertical curves

From any retained mark the construction of [KA §3](critical_axis.md) produces \(\gtrsim l^m\) independent entries within physical and marked distance \(O(l)\), \(l\) any sufficiently large fixed fraction of \(R\). Here are the algebraic checks.

* For a true forward word, the projected motion of its lifted mark without the individual errors is left multiplication by its projection \((b,\nu_1^{\rm total},w_1^{\rm total})\). The hidden product is the product of the \(T_{\bar\nu}U\), hence the corresponding nonzero scalar times \(U^b X^{\bar w}T_{\bar v}\) on the hidden group. All data from the full group label are captured by these two quantities. At an identical nominal projected mark, distinct full products give distinct hidden monomials. Their left actions on the same nonzero hidden vector in \(\mathcal D_H\) are independent by division and the monomial basis, even for rational hidden coefficients.
* To correct the bounded accumulated visible error, restrict the additional letters to \(0,\pm e_1\) in the schedule of KR-A. Their hidden actions in (KC4) are all \(U\), so a correction block of prescribed length \(l'\) acts by the same invertible operator \(U^{l'}\) on every member of a common hidden list. It has no dependence on the individual choice of signs, apart from removable scalar factors in the expansions. As in KA, use a common residue class of nominal central endpoints to separate the final bounded allowances, then select independent actual terminal entries by the exterior product.

These estimates and the upper rank give the finite cover of marks by \(O(1)\) group balls of radius \(C l\) above each physical \(l\)-ball within bounded scaled windows, by the disjoint-list argument of KR-A. In the limit that estimate holds at all positive radii.

For vertical paths at \(n=m+1\) use the additional bins of length \(\lceil R^{3/2}\rceil\) on the aligned central coordinate \(c+ju\), with random common start. Only \(O(R^{m-1/2})\) bad sites and their neighbors are needed, by the same wall count as KR6. The idle exactly preserves \(c+ju\), hence these second bins agree along the idle equation away from bad sites. The two endpoints of a used directed edge for the refined current have clock difference \(2i+1\) as before. The second bin index is one of boundedly many occupied at the endpoints. Thus total congestion is bounded and the paths lost at all of the bad sinks together number \(o(R^m)\), with no additional factor for the number of layers. For any independent list in a bounded scaled region the greedy prefix choice using (KA3) captures a fixed fraction of any nonnegative weighted test. Its vertical paths stay on the same \(u\) with the same aligned bin. In particular every actual visited mark used as a plus representative, at level \(i\), has
\[
                  (b_{\rm rep},v_{\rm rep},w_{\rm rep})
                    =(b_{\rm start}+i+O(1),v_{\rm start},
                                          w_{\rm start}+O(R^{3/2})) .
\]
The adjacent-tick rule at a missing plus mark is the one in KR7. The second-bin bound ensures these lifts stay in the retained larger scaled region, including when the physical path reverses direction. This is the required pure-time vertical motion in the limit.

## 6. Final contradiction

All the hypotheses in [KA §§4–5](critical_axis.md) now hold in the pointed class of Section 3. In dimension \(m+1\) the vertical paths imply Ahlfors regularity in dimension \(m+1\) of the joint limits, using the lower lists at each fixed small radius. A maximal horizontal translation space is pure physical by the two projected arcs and the mark cover. Thus the limiting measures of independent lists are uniformly dominated on the quotient by that translation space, by the occupation proof of KA5. In dimension \(m\) the domination holds before taking a quotient by direct packing.

For the two incompatible horizontal motions, take precisely the idle and \(e_1\), in blocks of length \(\lfloor\sqrt R\rfloor\) with the common correcting schedule of KA. On a common nominal group all the actual entries go through the same invertible hidden operator at each main block and at its correction. Their individual coefficient scalars can be absorbed. Hence the independent lists at seams and their uniform marginal domination hold without any separation condition on the original central exponents. The limiting pure-time and mixed time-angular trajectories have nonzero bracket, so [CF §3](../dcet21/critical_frames.md) gives the contradiction in the quotient. This proves KC. \(\square\)

The appearance of a clock in this argument concerns the lifted labels on one test scale, not an eigenvalue of a microscopic step. Every placement and every original equation uses the fixed spacing and a prescribed positive time. In particular, a right-multiplier normalization changing the form of (KC1) can be used only if it is available simultaneously on the tested neighborhood.
