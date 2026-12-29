# Ordered cosine words achieve the quadratic interpolation scale

27 December 2026. This strengthens the ordered-word lemma in [GC](growth_max_cosines.md). A position budget \(N\) admits diagonal interpolation through order \(cN^2\) even when the cosine is the only real nonconstant letter on a circle. All assertions concern spans of finite positive-gap words at one prescribed heat step.

## 1. Exact interior of the one-dimensional schedules

Use the notation \(C(a,b)=X^a Z^b+X^{-a} Z^{-b}\) of GC (27), \(ZX=\eta^2 XZ\), \(0<\eta<1\). The space \(\mathcal P_N\) is the span of ordered products \(C(1,t_1)\cdots C(1,t_k)\), \(0\le t_1<\cdots<t_k<N\), including the empty product. After multiplication on the right by \(K^N\), these are precisely the span of the \(N\)-position heat and single-cosine-after-heat words. A schedule translated by \(s\) positions sends a synthesized \(C(a,b)\) to \(C(a,b+as)\) up to a nonzero scalar. The weight \(a\) here denotes a signed Fourier shift, independently of physical spacing.

**Lemma GX1.** Write \(L_a=a(a-1)/2\). For integers \(a\ge1,\ N\ge a+12\),
\[
               C(a,b)\in\mathcal P_N
                 \qquad(L_a\le b\le a(N-1)-L_a).                 \tag{110}
\]
These endpoints are exactly the smallest and largest possible sums of \(a\) distinct nonnegative positions below \(N\).

**Proof.** Throughout, membership up to a nonzero scalar suffices. The ordered span is invariant under reflection of a synthesized index \(b\mapsto a(N-1)-b\). To see this put \(E(a,b)=\eta^{ab} C(a,b)\), for which (27) becomes
\[
   E(a,b)E(c,d)=\eta^{bc-ad}E(a+c,b+d)
                            +\eta^{ad-bc}E(a-c,b-d).
\]
Reflection of the two-dimensional index \((a,b)\) by \((a,a(N-1)-b)\) changes the sign of the alternating exponent, so applying it and reversing products preserves this rule. The \(E(a,b)\) form a basis modulo the simultaneous sign redundancy: for each shift the finite Laurent monomials in \(\eta^{2p}\) are independent on the integer frequencies. This defines an anti-automorphism. It sends an ordered schedule to the ordered reflected schedule in reverse order, proving reflection invariance.

For \(a=1\) the result is immediate. For \(a=2\), each \(b\) in the interval is the sum of two distinct positions \(t_1<t_2\). Their product gives the desired shift and a diagonal \(C(0,t_2-t_1)\), already available at length \(N\) by Step 1 of GC1. We will also use \(C(2,0)\in\mathcal P_{14}\) and \(C(1,-u)\in\mathcal P_{1+\max(12,u+1)}\) for \(u\ge1\) from Step 2 of GC1.

Proceed by induction on \(a\ge3\). By reflection assume \(b\ge a(N-1)/2\). The index \(b-(N-1)\) belongs to the interval for \(a-1,N-1\): its upper bound is exact at the top endpoint, and its lower bound follows from \((a-2)(N-1)\ge(a-2)(a-1)\). Thus form
\[
              C(a-1,b-(N-1))C(1,N-1)
\]
on disjoint positions. The second term in (27) has indices \(a-2,\ b-2(N-1)\). Its upper bound is at most \((a-2)(N-1)-L_{a-2}\). For \(a\ge5\), its lower bound is at least \((a-4)(N-1)/2\ge L_{a-2}\), since \(N\ge a+12\). For \(a=4\) the only extra case is \(C(2,0)\). For \(a=3\) a negative second index has absolute value at most \((N-1)/2\), so the negative one-shift schedule fits. Each unwanted term thus lies in \(\mathcal P_N\); subtract and divide by the nonzero remaining scalar. This proves (110). \(\square\)

**Lemma GX2.** The least length for \(C(0,l)\), \(l\ge1\), is of order \(\sqrt l\). Moreover \(C(a,b)\) with \(|a|\le R,\ |b|\le C R^2\) is available in \(O_C(R)\) positions. These schedules can be required to start after any prescribed \(O(R)\) number of earlier positions at a cost still \(O_C(R)\).

**Proof.** For \(l\ge100\) take \(a=\lfloor\sqrt l/2\rfloor\) and \(N=\lceil4\sqrt l\rceil+20\). For each \(u=a,a-1\), fixed for the moment, write \(b=u(N-1)-L_u\). The two products
\[
                  C(u,b)C(u,b+l),\qquad
                  C(u,b-1)C(u,b+l+1)
\]
use contiguous length-\(N\) blocks by (110). Indeed the unshifted second-block indices are \(l-u-L_u,\ l-u-L_u+1\), in the prescribed interval because \(u^2\le l\le uN-1\). Their sum terms have equal indices. Eliminating that common term as in GC (31) gives \(C(0,l)-\eta^{4u}C(0,l+2)\). The two distinct \(u\)'s give different coefficients, so \(C(0,l)\) is available in \(2N\) positions. Smaller \(l\) use the linear bound of GC1. Conversely \(N\) ordered positions give absolute second index at most \(N(N-1)/2\) by (27), so linear independence of the distinct Laurent monomials gives the lower order.

For the general shift use \(C(-a,-b)=C(a,b)\) to reduce to \(1\le a\le R\). Set \(H=\lceil C' R\rceil\) with \(C'\) sufficiently large and put a block of length \(\lceil R\rceil+12\) synthesizing \(C(a,L_a)\) immediately after \(H\) free positions. Its translated second index is \(b_0=aH+L_a\). Write \(l=|b-b_0|\). If \(l>0\), multiply by \(C(0,l)\) either in the left free block or in a new right block of the same length \(H\). This fits both ways: \(l\le (C+C'+3)R^2\) for \(R\ge1\) and one can choose \(C'\) larger than the fixed diagonal cost constant times \(\sqrt{C+C'+3}\) plus a fixed additive margin. The two orders isolate the two terms \(C(a,b_0\pm l)\) by (27), since the coefficient rows \((1,1)\) and \((\eta^{2al},\eta^{-2al})\) are independent. If the schedule starts after \(s=O(R)\) earlier positions, replace the target \(b\) by \(b-as\), still \(O(R^2)\). Padding gives a common final length. \(\square\)

## 2. Several cosine directions

Let \(Q(p)=D(p,p)\) be any positive definite heat form and use the graph joining axes with \(D(e_i,e_j)\ne0\). Its component sign group is \(\mathcal G\) as in GC §3. On the normalized Fourier-word side of the calculation use \(X_v\chi_p=\chi_{p+v}\), \(Z_b\chi_p=e^{-2D(p,b)}\chi_p\). The ordinary word equals its normalized expression times the rightmost fixed power of \(K\), up to a nonzero scalar. Use only finitely supported Fourier series for the normalization; the final rightmost Gaussian makes each actual operator bounded.

**Theorem GX.** In length \(O_{D,C}(R)\), a common ordered span of the letters \(K,M_{2\cos\theta_i}K\) supplies every operator
\[
             \left(\sum_{g\in\mathcal G}
                       X_{gv} Z_{gb}\right)K^N,\qquad
                 \|v\|_\infty\le R,\quad \|b\|_\infty\le C R^2,     \tag{111}
\]
where \(N\) is that common length or any greater integer. In particular the invariant diagonal filter bound in GC (32) improves to \(O_D(\sqrt{1+B})\) for an exponent box of radius \(B\).

**Proof.** It suffices to synthesize \(W(v,b)=X_v Z_b+X_{-v}Z_{-b}\) on each connected component separately, then multiply over components. Distinct components are \(D\)-orthogonal so their products are exactly (111), allowing the multiplicities from stabilizers. For a singleton component use GX2. As in (33), from \(W(v,b)\) and \(W(v',b')\) within a component one can isolate the sum and difference indices by taking the two orders whenever \(D(v',b)\ne D(v,b')\). Any bounded number of such operations with inputs of sizes \(O(R),O(R^2)\) costs \(O(R)\) by GX2, because the ordered blocks can be shifted after previously used \(O(R)\) positions by changing the requested local second indices. In a nested expression the number of factors and the depth are bounded in terms of \(d\). Both orders can be synthesized on separate schedules, padded to their common length.

For a connected component of higher dimension let \((v,b)\ne(0,0)\) be the target. Write \(v=v_1+v_2\) with both parts having no zero coordinate in this component and sizes \(O(R)\). If \(v=0\), require \(D(v_1,b)\ne0\). These choices exist by avoiding finitely many proper affine coordinate hyperplanes and, in the latter case, one further proper hyperplane. In fact one can take \(v_1\) in a fixed finite integer box, since each forbidden hyperplane meets at most \(L^{d'-1}\) points of a side-\(L\) grid in the component of size \(d'\). Next write \(b=b_1+b_2\). Choose \(b_1\) in a fixed sufficiently large integer box so that both parts can be assembled by summing their individual axis pairs in a connected ordering of the vertices. At each addition the forbidden equality in (33) excludes a proper affine hyperplane in \(b_1\): the new coordinate of the corresponding \(v_j\) is nonzero, and at least one earlier vertex has nonzero pairing with it. For the final addition of the two parts also require \(D(v,b_1)\ne D(v_1,b)\), a further proper hyperplane if \(v\ne0\) and already guaranteed otherwise. The finite grid count just used gives a permissible choice. All intermediate sizes are \(O(R)\) and \(O(R^2)\). This yields the required \(W\), with the zero pair requiring only \(2I\). The assertion about invariant Laurent polynomials follows by linear combinations at \(v=0\). \(\square\)
