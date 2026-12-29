# Fewer spatial coordinates for compact multiplication errors

27 December 2026. This note gives a new placement for the recombination states of [KL](../dimensions_20261227/kernel_lattice.md). The coefficient identities and positivity arguments of [KT and KTQ](../dimensions_20261227/kernel_anytime.md) apply at every specified positive heat time.

**Theorem CF.** Fix any closed flat \(d\)-manifold, a complete finite Laplace band containing nonconstants, heat time \(\tau>0\), and elementary spacing \(a>0\). There is a strictly positive stationary probability on all of \(a\mathbb Z^n\) and a reversible positive semidefinite stochastic step with bounded jumps, every nearest-neighbor edge and every loop, matching the complete cutoff, its restricted action and all stationary words at strictly positive integer gaps. For each retained \(f\), the multiplication error \(L_f=M_{Uf}U-UM_f\) on the reached space satisfies the indicated bound in the following dimensions
\[
\begin{array}{c|c}
 n\ge 4d+5 & s_j(L_f)\le C_f j^{-1/d} \\[2mm]
 n\ge 5d+6 & s_j(L_f)\le C_f j^{-1/d}/\log(2+j).
\end{array}
\]
For the first four-torus phase band these give upper bounds 21 and 26, respectively. The common lower bound 13 is [KF](../dimensions_20261227/kernel_freedom.md). The logarithmic estimate implies simultaneous membership in \(S_{d,q}\) for all \(q>1\). The result concerns fixed positive gaps. No equality of products at coincident times is asserted.

The proof replaces only the six central integer coordinates per direction in KL Section 5. It uses \(2d+2\) such coordinates in total. Distinct locations at different values of the central variable will be separated by a power of the central difference. The construction first uses finitely many scales with constants independent of their number. Passing to one map on a countable graph does not change the lattice spacing or time.

## 1. The group and the estimate required

Let \(G\) have elements \((b,v,T)\in\mathbb Z\times\mathbb Z^d\times\mathbb Z^d\), with multiplication
\[
 (b,v,T)(b',v',T')=(b+b',v+v',T+T'+vb').
\]
Use the Cayley graph given by right multiplication by the signed coordinate generators. Thus a forward \(b\)-step also adds \(v\) to \(T\). We retain \(b,v\) as ordinary coordinates. The following is the main geometric assertion.

**Lemma CF1.** There are a map \(F:G\to\mathbb R^{2d+2}\), an exponent \(\gamma\in(0,1)\) arbitrarily close to one and constants \(c,C>0\) such that \(F(0)=0\), every edge has image length at most \(C\), and
\[
 \|F(b,v,T')-F(b,v,T)\|\ge c\,\|T'-T\|_\infty^{\gamma/2}.
 \tag{CF1}
\]
Consequently there is an injection of this graph into \(\mathbb Z^{3d+3}\) taking all edges to bounded jumps. Here and below constants may depend on \(d\) and the chosen exponent.

We give a direct construction. At a scale \(L\), an oscillating torus in a \((d+2)\)-plane separates central differences comparable to \(L^2\). Its location depends on \(b,v\) to compensate for the central drift. A finer torus moves in the normal space of the preceding torus. This removes the largest possible interference from the next finer scale. Two scales down, only a particular coordinate of the torus can interfere in each tangent direction. The latter fact permits unequal radii of the constituent circles.

## 2. A torus with a smoothly varying frame

Write \(N=\mathbb R^{d+2}\), with orthonormal basis \(e_0,e_1,\ldots,e_d,e_*\). Let \(R_i(t)\) be rotation by \(2\pi t\) in the oriented \((e_0,e_i)\)-plane, taking \(e_0\) toward \(e_i\). For each \(i\) choose \(U_i\) an arbitrary rotation of \(\operatorname{span}(e_0,e_i,e_*)\) fixing its orthogonal complement. Define
\[
 P_j(t)=U_1R_1(t_1)\cdots U_jR_j(t_j),\qquad
 P(t)=P_d(t),\qquad
 h(t)=\sum_{j=1}^{d}r_jP_j(t)e_0,\qquad r_j=10^{-j}.
 \tag{CF2}
\]
Dependence on the rotations is implicit. For every fixed choice, \(h\) embeds \(\mathbb R^d/\mathbb Z^d\) into \(N\). In the expression for \(U_1^{-1}h\), the factor \(R_1(t_1)\) acts on a vector with zero \(e_1\) component and \(e_0\) component at least \(r_1-\sum_{j>1}r_j>0\). Its projection onto the first rotation plane therefore determines \(t_1\) modulo one. Undo the rotation and subtract \(r_1e_0\). The same recovery in succession proves injectivity.

For suitable scalars \(a_i(t)\) one has
\[
\partial_{t_i}h=2\pi a_i(t)P(t)e_i,\qquad
\tfrac89r_i\le a_i(t)\le\tfrac{10}9r_i,\qquad
 |\langle h(t),e_i\rangle|\le\tfrac{10}9r_i .
 \tag{CF3}
\]
Indeed all factors following \(R_i\) fix \(e_i\). Differentiation gives the \(e_0\) component of the remaining vector, whose difference from \(r_i\) has modulus at most \(\sum_{j>i}r_j\). The coordinate bound follows because terms \(j<i\) are perpendicular to \(e_i\). All first and second derivatives in \(t\) are uniformly bounded. In particular, for every \(0<\epsilon<3/4\),
\[
 \inf_{\epsilon\le \|u\|_\infty\le 3/4}
       \|h(t+u)-h(t)\|>0
 \tag{CF4}
\]
uniformly in \(t\) and the rotations. This follows by compactness of the parameter spaces and injectivity modulo the integer lattice.

### Compensating the \(b\)-drift

There are smooth rotations \(U_i(w,s)\) of the permitted three-space, \(2\)-periodic in \(w\), constant in \(s\) near both ends of \(0\le s\le1\), with
\[
 U_i(w,0)=I,\qquad U_i(w,1)=R_i(w).
\]
For an explicit construction identify that space with imaginary quaternions, and take the oriented axis \(A\) of \(R_i\) and a perpendicular imaginary unit \(D\). Join \(1\) to \(D\) independently of \(w\) by a quarter circle of unit quaternions. Then use
\[
 \cos\alpha\, D+\sin\alpha\,(\cos(\pi w)+A\sin(\pi w)),
 \qquad 0\le\alpha\le\pi/2 .
\]
Both paths may be parametrized smoothly, constant near their endpoints. The displayed quaternions have norm one by orthogonality. Conjugation on imaginary quaternions gives the desired rotations, as the endpoint rotates the perpendicular plane by \(2\pi w\). All derivatives on the compact parameter cylinder are bounded.

For real \(b,v,T\) and \(L\ge1\) write
\[
 b/L=j+s,\quad j\in\mathbb Z,\quad 0\le s<1,\qquad
 t=(T-(b-jL)v)/L^2,\qquad w=v/L .
\]
Use \(U_i(w_i,s)\) in (CF2), denoting the resulting objects by \(h_L,P_L\). They agree smoothly across the boundary of a strip because \(t\) increases by \(w\) when the strip index increases by one, and \(R_i(w_i)R_i(t_i)=R_i(t_i+w_i)\). The constancy near the endpoints gives equality of the formulas extended across each boundary.

Along \(X=\partial_b+v\cdot\partial_T\), \(t\) is constant inside a strip. Along each \(\partial_{v_i}\) its rate has norm at most \(1/L\). This proves the uniform estimates
\[
 \|X(h_L,P_L)\|+\max_i\|\partial_{v_i}(h_L,P_L)\|\le C/L,\qquad
 \|\partial_T(h_L,P_L)\|\le C/L^2,\quad
 \|\partial_T^2(h_L,P_L)\|\le C/L^4.
 \tag{CF5}
\]
Here \(\partial_T\) denotes the full derivative in the last variable, and analogous conventions apply to second derivatives. The first two bounds apply to the full generator segments, hence to the discrete steps.

## 3. Placing successive tori in normal planes

Take the ambient orthogonal sum \(A\oplus N\) with \(A=\mathbb R^d\), basis \(a_1',\ldots,a_d'\). At scale \(L\) define the orthogonal matrix \(G_L\) by
\[
 G_La_i'=P_L e_i,\qquad G_Le_i=a_i',\qquad
 G_Le_0=P_L e_0,\qquad G_Le_*=P_L e_* .
 \tag{CF6}
\]
It has the same derivative estimates as \(P_L\). Identify \(h_L\) with the vector in the summand \(N\).

Choose a large integer \(B\), put \(L_k=B^k\) and \(\gamma=1-1/(100\log B)\), so \(B^\gamma=B e^{-1/100}\). For now use only \(0\le k\le m\). All bounds below are uniform in \(m\) and sufficiently large \(B\) unless a dependence is indicated. Abbreviate \(h_k=h_{L_k}\), \(P_k=P_{L_k}\), \(G_k=G_{L_k}\) from now on. Put
\[
 W_m=I,\qquad W_k=G_mG_{m-1}\cdots G_{k+1}\quad(k<m),\qquad
 f_m=\sum_{k=0}^m L_k^\gamma W_k h_k .
 \tag{CF7}
\]
Each factor is evaluated at the same group point. Differentiating a product of orthogonal matrices costs at most the sum of the derivative norms. Thus \(W_k\) has first derivative at most \(C/L_{k+1}\) along \(X,\partial_{v_i}\), and at most \(C/L_{k+1}^2\) in \(T\), with zero derivatives for the empty product. The bound on a generator difference of \(f_m\) is at most \(C\sum_{k\ge0} L_k^{\gamma-1}<\infty\), independent of \(m\).

Fix \(z=(b,v,T)\) and \(z'=(b,v,T+\Delta)\) with \(1\le D=\|\Delta\|_\infty\le(3/4)L_m^2\). Take the smallest \(k\) with \(D\le(3/4)L_k^2\). Then \(k\ge1\) and
\[
 \frac{3}{4B^2}<x=\frac{D}{L_k^2}\le\frac34 .
\]
Measure all differences in units of \(L_k^\gamma\). The terms \(l>k\) have total difference bounded by \(Cx B^{\gamma-2}\), by the central derivative estimate and a geometric sum. In the \(k\)-th term, replacing \(W_k(z')\) by \(W_k(z)\) costs at most \(Cx/B^2\).

For any fixed small \(\epsilon>0\), if \(\epsilon\le x\le3/4\), (CF4) gives a uniform lower bound on the main difference. All finer terms together cost at most \(C B^{-\gamma}\). Thus this case is settled for sufficiently large \(B\).

For \(0<x<\epsilon\) choose \(i\) with \(|\Delta_i|=D\). Project onto the fixed unit direction
\[
       \xi=W_k(z)P_k(z)e_i .
\]
The unperturbed \(k\)-th difference has projected modulus at least
\[
      (16\pi/9)\,r_i x-C x^2
\]
by Taylor's formula and the orthogonal tangent directions in (CF3). Choose \(\epsilon\) so small that this is at least \(5r_i x\) for all \(i\).

The next finer term at \(z\) is orthogonal to \(\xi\), since \(W_{k-1}=W_k G_k\) and \(G_k N\) is perpendicular to every \(P_k e_i\). At \(z'\) the same holds with the primed direction, whose change is at most \(Cx\) by (CF5). The projected difference therefore costs at most \(CxB^{-\gamma}\).

If \(k\ge2\), at either evaluation point the projection of the twice-finer term, without its scalar weight, onto that point's own direction equals
\[
 \langle G_kG_{k-1}h_{k-2},P_k e_i\rangle
     =\langle G_{k-1}h_{k-2},a_i'\rangle
     =\langle h_{k-2},e_i\rangle .
\]
It is bounded by \((10/9)r_i\) by (CF3). Changing the primed direction to the unprimed one costs at most \(Cx\). The total bound for this term is consequently
\[
 B^{-2\gamma}\big((20/9)r_i+Cx\big)
 \le \frac{80}{27}e^{1/50}r_i x+Cx B^{-2\gamma}.
\]
This also bounds the absent term when \(k=1\). The numerical coefficient is less than \(3.1\). All still finer terms together cost \(C B^{-3\gamma}\), which is \(o(x)\) uniformly in the stated range as \(B\) increases. Here the lower bound on \(x\) is essential. With \(d\) fixed we have \(r_i\ge10^{-d}>0\). The small terms including the coarser and frame errors can therefore be bounded together by \(r_i x\) by choosing \(B\) large enough. This proves a projected lower bound of at least \(0.9r_i x\).

Fix any such \(B\). In both regimes the full difference is bounded below by \(c_B L_k^\gamma\ge c_B D^{\gamma/2}\) for a constant \(c_B>0\), since \(x>3/(4B^2)\). Taking larger \(B\) allows exponents arbitrarily close to one. Subtract \(f_m(0)\) from each map. The uniform edge bound gives pointwise boundedness on the connected countable group. A diagonal subsequence converges at every vertex. For each fixed central pair the preceding finite-scale estimate applies eventually and passes to the limit. This proves (CF1). Multiply \(F\) by a constant greater than \(\sqrt{2d+2}/c\) and take coordinate floors. Distinct \(T\)'s with fixed \(b,v\) then have distinct integer images. Appending \(b,v\) proves the last assertion of Lemma CF1. \(\square\)

## 4. Transfer to the exact comparison

The coefficient construction in KL Sections 2–4 uses the depth \(\ell\), the raw frequency plus displacement \(p\in\mathbb Z^d\), and a state \((b,v,T)\) as above. Each fixed tuple has uniformly bounded multiplicity. All couplings, including the reservoir trees, change \(p,\ell\) by bounded amounts and the state by a bounded word distance. The only use of KL Section 5 is to place these tuples in integer coordinates with bounded fibers and bounded displacement. Lemma CF1 gives precisely that with
\[
       d+1+(3d+3)=4d+4
\]
type coordinates. Its coordinates vanish at the identity and grow at most linearly in word distance. Folding the signs and reserving the zero type therefore work exactly as in KL.

For the logarithmic version KL Section 8 uses the two-dimensional ordering of each frequency coordinate, one further integer window index and the same depth and state. Its count is
\[
        2d+1+1+(3d+3)=5d+5 .
\]
The tail estimates, degrees, polynomial sizes of the original reservoir lists and all algebraic identities are unchanged, since no state was identified with a different one. In KT Section 4, the inner compression uses states a word distance \(O(1+H)\) from the identity, with \(H\) the auxiliary cutoff. Their new coordinates are \(O(1+H)\) by the Lipschitz bound. The coordinate contraction of that section can still collapse the required region with at most polynomial preimage size. All outer displacements remain bounded independently of \(H\).

The balanced cluster construction of [D1–D2](../dimensions_20261227/duality_max.md) and KT Section 5 takes one more ambient dimension than the number of type coordinates. Its constants are chosen for the new, fixed type dimension and bounded displacement. This includes the finite length of the paths used for the positive motion dominating the high block. The entry and norm estimates from KT then hold by increasing \(H\), since the polynomial losses and fixed constants are absorbed by decay faster than any inverse power. No changes to the angular law or compressed multiplication are required. KT Section 6 projects only the finite low block for a flat quotient, so both improvements carry over. This proves Theorem CF. \(\square\)

## 5. Finite checks

The [frame checks](compact_frame_checks.py) use 256 sampled configurations in dimensions one through four. The maximum residuals were below \(3.5\cdot10^{-15}\) for the strip boundary, \(1.6\cdot10^{-15}\) for orthogonality, \(5.6\cdot10^{-17}\) for both tangent projection identities and \(1.6\cdot10^{-12}\) for the finite-difference check of the tangent directions. These checks concern the rotation and projection formulas. The uniform lower bound over all scales and the subsequent infinite construction rely on the proof.
