# Hiding the entire time variable in the dimension-fourteen obstruction

Fix \(d\ge2\), \(m=3d+1\). All notation and the local reversible polynomial equations (VC1) are as in [VC](focus_torus_currents.md). Fix an orthogonal projection \(E:\mathbb R^d\to\mathbb R^2\), written as a matrix with orthonormal rows. Give a monomial \((b,v,w)\) the position
\[
                    (u,z)=(Ev,E(w-bv)).                       \tag{VH1}
\]
These are the right heat-coset positions of [FL](focus_torus_lower_flow.md). In particular, any amount of mixing along right powers of heat is free in the position count.

**Theorem VH.** For \(n\le m+1\) and any \(K<\infty\) there is a uniform finite radius such that a nonzero Laurent row at the center and (VC1) throughout that physical ball force some site in the ball to have more than \(K\) distinct positions (VH1). The radius depends only on the usual packing and jump bounds, \(d,K\). All occupied positions of a row are counted here. This applies in dimension 14, one dimension above the critical transport argument of FL, for exact positions. We use no bound on the number of monomials in one position.

The relevant issue is loss of the time difference in (VC3). A sufficiently large angular displacement restores the layer from a transverse component of the two edge marks, including for a family of mixed words large enough to make terminal endings rare.

## 1. Packet equations and a distant angular origin

Write \(s_\nu\) for the left action of the usual letter. On positions and on the inverse backward steps the formulas are
\[
 s_\nu(u,z)=(u+E\nu,z-u),\qquad
 s_{-\nu}^{-1}(u,z)=(u+E\nu,z+u+E\nu).                         \tag{VH2}
\]
These follow from the group law. They are bijections of the set of occupied and potentially occupied labels understood as the image of the integer group. Packet projection therefore gives (VC2) with these permutations, and the rank and exterior product arguments work without any change. In particular each marked row has a successor at a neighboring site for every letter.

Assume counterexamples with physical radii tending to infinity. Take \(R\to\infty\) so slowly that \(R^4\) is negligible compared with the available radii. Some coordinate \(e_i\) has \(|Ee_i|\ge1/\sqrt d\). Apply the same letter \(e_i\) or \(-e_i\) successively \(\lceil R^3\rceil\) times from a starting mark, choosing the sign so that its angular increment has nonnegative dot product with the initial angular vector. Reach a marked physical center with angular part \(u_*\) satisfying \(s=|u_*|\ge R^3/\sqrt d\). The test region still contains physical balls of radius any fixed multiple of \(R\) about this center.

Rotate the two projection rows so that \(u_*=(s,0)\), writing the resulting linear forms as \(\ell_1,\ell_2\). Take subsequences where both converge. Use the physical and projected center as the origin. For positions near that center introduce coordinates
\[
        a=u_1-s,\qquad v'=u_2,\qquad
        b'=(z_{*,1}-z_1)/s,\qquad
        w'=z_2-z_{*,2}+b'v'.                                  \tag{VH3}
\]
Use the product \(\mathbb R\times G_1\) in coordinates \((a,(b',v',w'))\), with ordinary distance in the first coordinate and right-invariant Carnot distance in the other factor. The map is injective. Scale the coordinates by \(R,R,R,R^2\) respectively using division. A forward letter changes the unscaled coordinates by
\[
 \Delta a=\ell_1\nu,\quad \Delta v'=\ell_2\nu,\quad
 \Delta b'=1+a/s,\quad
 \Delta w'=(b'+1)\ell_2\nu+(a/s)(v'+\ell_2\nu).
                                                                  \tag{VH4}
\]
Indeed the raw second central component decreases by \(v'\). In the group difference from the old point, the central coordinate of the increment is \(\ell_2\nu+(a/s)(v'+\ell_2\nu)\). Thus the unscaled length of each letter and inverse letter on bounded scaled regions is bounded by an absolute constant for all sufficiently large \(R\). Bounds on a prescribed region may be used with a fixed larger margin since \(|a|,|v'|,|b'|=O(R)\) there and \(R^2/s\to0\).

Iterating a fixed letter for \(\lfloor tR\rfloor\) steps with \(t\) in a bounded interval gives the limiting action of left multiplication by
\[
        \big(t\ell_{1,\infty}\nu,\ \exp(tX_\nu)\big),\qquad
        X_\nu=(1,\ell_{2,\infty}\nu,0)
\]
on the product group. To check the error, at \(O(R)\) steps the accumulated deviation of \(b'\) from ideal time is \(O(R^2/s)\), and that of \(w'\) from the ideal iterated update is \(O(R^3/s)\). These errors vanish in scaled coordinates. The same comparison applies to products of bounded scaled length. Step lengths as well as the limiting action will be used.

## 2. Recovery of the layer and the word

Consider any bounded scaled product region. Initial packets there have \(u_1=s+O(R)\). Use a prescribed word of length \(N=O(t)\), with \(t=\lfloor R^\alpha\rfloor\), \(1/3<\alpha<1\), ending in the appended idle, and keep the notation \(A_j',B_j'\) of VC §2 for the two marks. At a forward-oriented edge the earlier \(z_1\) minus the later \(z_1\), divided by \(s\), equals
\[
                2j+1+O\big((Rt+t^2)/s\big).
\]
Indeed the \(j+1\) forward and \(j\) backward changes in (VH2) contribute initial angular first coordinate plus errors \(O(t)\) each. Rounding identifies \(j\) for all large \(R\). The earlier mark then gives the starting position by inverting the known backward permutation. Thus the \(K^2\) bound per physical edge in VC §2 remains valid, including for repeated visits at different layers.

Take \(i\) with \(|\ell_2 e_i|\ge1/\sqrt d\) and the forward products \(h=(b,0,l e_i)\) in the **full** group for \(b\) in an interval of \(t\) consecutive integers at a sufficiently large multiple of \(t\), \(|l|\le t^2\). Each is realized before the appended idle. A pure product \((b,0,w)\) acts on (VH1) by \((u,z)\mapsto (u,z+Ew-bu)\) using the rotated \(E\). Hence the terminal ordered positions at one site are exactly
\[
              \big((u,z-lEe_i+(b+1)u),\
                   (u,z+lEe_i-(b+1)u)\big).                   \tag{VH5}
\]
Their midpoint gives the initial position. The earlier minus later first central entry divided by \(2u_1\) is \(b+1+O(t^2/s)\), determining \(b\) by rounding. The nonzero vector \(Ee_i\) then determines \(l\). This is uniform on the specified bounded region of starts. There are \(\gtrsim t^3\) words, so VC's terminal averaging still leaves \(o(R^m)\) exceptions. The same argument works with \(t=\lfloor (rR)^\alpha\rfloor\) at any fixed positive local scale factor \(r\).

It follows that every bounded-region independent list has the disjoint escape property of VC §2 with the labels (VH1), including bounded occupation and \(o(1)\) scaled group displacement. The rank proof only needs invertibility of the monomial actions on packet spaces, the two-mark identities just proved and the positivity at layer zero of (VC3).

## 3. The limiting argument

We give details on stability of this variant under the maximal translation argument. Use the class of all local limits in VC §3 with label space \(\mathbb R\times G_1\), coordinates (VH3) and the condition \(R^2/s\to0\) at the marked origin. The original projections may vary. For recentering at an approximating point in a fixed bounded scaled region one can keep the rotated forms, allowing \(u_{*,2}=O(R)\), or rotate them by angle \(O(R/s)\) to restore the exact condition \(u_{*,2}=0\). With the latter convention the new label coordinates converge to **right translation of the old coordinates** by the inverse center, on bounded scaled sets.

In detail write the new center in raw coordinates as \((u_c,z_c)\), put \(s_c=|u_c|=s+O(R)\), and take the first new row of the rotation to be \((u_{c,1},u_{c,2})/s_c\) and the second to be \((-u_{c,2},u_{c,1})/s_c\). The new \(a,v'\) equal the old differences from the center up to \(O(R^2/s)\). With \(b_c',v_c',w_c'\) the old coordinates of the new center, the new \(b'\) equals \(b'-b_c'+O(R^2/s)\), since \(z_1-z_{c,1}=-s(b'-b_c')\) and \(z_2-z_{c,2}=O(R^2)\). The new second raw central difference is
\[
       z_2-z_{c,2}+v_c'(b'-b_c')+O(R^3/s).
\]
Adding the product of the new \(b',v'\) gives
\[
       w'-w_c'-b_c'(v'-v_c')+O(R^3/s),
\]
which is the required right difference. Conversely bounded new scaled coordinates give bounded old ones by the same computation reversing the centers. After scaling, the errors vanish uniformly on compact sets. For blow-ups and limits of members of the class, diagonal choices can keep the new denominators growing, their squares negligible compared with the new \(s_c\), and all needed physical margins tending to infinity. This proves closure of the class as required in VC §3.

The finite covering and two-sided measure conclusions of VC §3 now apply. The first uses disjoint translated packet lists at group-separated positions and the uniform step-length bound (VH4). The second uses the disjoint escape calculation of §2 above. The maximal-translation argument of VC §4 only uses the physical coordinates, the unchanged group label on each limiting vertical curve and closure under blow-ups. Thus the projected independent-list measures have the uniform domination (VC8). Finally the independent horizontal lists have the limiting motions of §1. The two orders of idle and a letter with \(|\ell_{2,\infty}e_i|\ge1/\sqrt d\) still give distinct commutator displacements in \(G_1\), with exactly the same \(\mathbb R\) coordinate. The contradiction of VC §5 proves VH. \(\square\)

## 4. Arbitrary rational coefficients in the hidden subgroup

Let \(H\) be the subgroup of integer labels satisfying \(Ev=Ew=0\), with no time constraint. Two labels have the same (VH1) exactly when they are in the same left coset \(gH\). The division ring \(\mathcal D_H\) of its twisted subgroup algebra embeds in the full ring. Indeed \(\ker E\cap\mathbb Z^d\) is a free abelian group of some finite rank. In a lattice basis the group \(H\) has the same law as in VC with this rank in place of \(d\). Boxes of widths \(T,T,T^2\) in its three coordinate blocks increase by a factor \(1+O(1/T)\) under enlargement by multiplication with a fixed finite set on either side. The common multiple proof in VC §6 applies.

Consequently in a nonzero localized row system with the reversible identities, any presentation as finite sums of \(A_g C\), \(C\in\mathcal D_H\), must have unbounded numbers of distinct cosets per row at \(n\le3d+2\). Clearing common right denominators in \(\mathcal D_H\) on a finite ball leaves each occupied coset intact. For the four-torus with a coordinate projection this allows arbitrary rational mixing of right heat time and the two omitted angular and central coordinates together. The theorem also tests every finite polynomial representative obtained by common right denominators of completely unrestricted rows, but imposes no upper bound on the number of occupied cosets.
