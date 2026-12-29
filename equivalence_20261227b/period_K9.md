# A signature congruence at the second endpoint

Work at the equal triple of sixteens in dimension 41. By [DSE](singular_ends.md), pass to an orienting finite cover with infinite cyclic fundamental group. Use \(B=B_j\) for a closed nine-dimensional vertex, \(A=A_k\) for a 25-dimensional face containing it, and \(E=N_{A/M}\). Choose the orientation cover to orient all these manifolds and normal summands, using the fundamental group isomorphisms in DSE. Put \(\gamma\in H^1(B;\mathbb Z)\) equal to a generator and let \(W\) be an oriented transverse eight-manifold dual to \(\gamma\), obtained as a regular level of a circle-valued representative. Choose \(u\in H^8(B;\mathbb Z)\) with \(\langle u,[W]\rangle=1\), using integral duality. Use the same notation on other vertices and faces by lifting from \(M\). At each vertex this is a primitive element, with orientation chosen appropriately.

**Theorem K9.** The following conditions are necessary.

1. The signature satisfies \(\sigma(W)\equiv2\bmod4\).
2. For any integral degree-four classes \(a,b\) coming from the leading characters of complex \(K\)-classes of skeletal filtration four on \(B\), the pairing \(\langle ab,[W]\rangle\) is divisible by eight. This applies in particular to squares and pairs of first Pontryagin classes of oriented real bundles.
3. No vertex on any finite cover can be spin\(^{c}\).

These claims hold also after passing to any further connected finite cyclic cover. The calculation uses no assumption of finite-dimensional mod-two cohomology on the universal cover. It gives an obstruction within the possible two-ended topology.

## 1. A punctured vertex and the character lattice

The inclusions of the vertices and faces induce the required isomorphisms in degree eight with integer coefficients by the complementary relative sequences. The classes \(w_8\) of either adjacent normal bundle are the reduction of \(u\) by DSE, since restriction to the universal cover is nonzero and the base has \(H^8(B;\mathbb F_2)=\mathbb F_2\). As in [K8](period_K8.md), use the end map \(h:S^{15}\to B\) of one normal disk within \(A\) starting at the opposite vertex. The attaching map lifts to the universal cover. Passing to a sufficiently long cyclic cover ensures its image avoids a point. Indeed the compact lifted image projects into a proper subregion of all sufficiently long cyclic covers. The lifted \(u\) is still primitive since the pullback of \(\gamma\) is the degree of the covering times the new generator. The signature of a transverse level is unchanged by using a single lifted level: the restriction of the defining integral character to its fundamental group is zero. Equivalently this follows from the signature formula and evaluating the pullback Pontryagin numbers against the new generator. Consequently it suffices to prove the claims after such a passage.

Remove a small open ball avoiding \(h\) from \(B\), obtaining \(C\), and put \(Y=C\cup_hD^{16}\). The restriction on ordinary degree-eight cohomology from \(B\) to \(C\) is an isomorphism with integral and mod-two coefficients by the relative sequence at a point. The compact connected \(C\) has the homotopy type of an eight-complex, by taking a handle decomposition of a connected manifold with nonempty boundary without top handles. The map \(Y\to A\) of K8 detects the top class \(x\) of the attached cell by one transverse intersection. In particular we can use
\[
 H^8(Y;\mathbb Z)=\mathbb Z u,\qquad H^{16}(Y;\mathbb Z)=\mathbb Z x,
                      \qquad u^2=kx .
\]
The integer \(k\) is even by the indecomposable degree-16 period on the compact manifold, as in DSP. In fact \(q=16\) on each compact cover since \(q\mid16\), \(c=7\), and \(q=8\) would have \(c>q/2\) and \(m>8\). The restrictions of \(u\) and the mod-two degree-16 generator to \(Y\) are generators. The degrees 9 through 15 on \(Y\) vanish. Thus mod-two degree-16 decomposables vanish. The degree-eight universal relation of K8 gives
\[
                    p_2(E)=P u,\qquad P\equiv2\bmod4
\]
because \(w_1,\ldots,w_7\) vanish and \(w_8\) is nonzero.

On \(C\) choose a stable spin \(F_0\) with \(2\lambda(F_0)=\lambda(E|_C)\), as in K8. Extend it over \(Y\) by real Bott periodicity. The class \(G=E-2F_0\) is trivial through dimension seven on \(C\), and has nonzero \(w_{16}\) on \(Y\) by vanishing of all corresponding products. Write \(g\) for its reduced complexification.

If any two degree-four leading characters on \(C\) have product \(a b=t u\) with \(t\ne0\), then \(u^2=0\) integrally, since \(u a=0\) and \(H^{16}(Y;\mathbb Z)\) has no torsion. Now K8 (K8.1) applies and \(\operatorname{ch}_8(g)\) has 2-adic valuation \(-3\) on the top cell. Extend the two reduced complex classes to \(Y\) and multiply them. Their product has top character zero and on \(C\) belongs to \(F^8K^0(C)=\mathbb Z\), with leading character \(t u\). Comparing the restriction of \(t g\) to this integer multiple of the product as in K8, Section 3, gives \(t\operatorname{ch}_8(g)\) integral. Hence \(8\mid t\). If every such product is zero this divisibility is immediate. Restriction from \(B\) proves part 2.

In particular \(p_1(E)^2\) is divisible by eight, since the reduced complexification of an oriented bundle has filtration at least four. More precisely \(\lambda(E)=2\lambda(F_0)\) and twice any degree-four integral class on \(C\) occurs rationally as a leading character, by the \(d_3\) argument of K8. Thus \(\lambda(F_0)^2\) is even, and \(w_8(G)=w_8(E)+w_4(F_0)^2\) is nonzero. Write \(p_2(G)=P_G u,\ p_4(G)=L_G x\). Then \(P_G\equiv2\bmod4\), and \(L_G\equiv k+2\bmod4\) by the mod-four calculations of K8. Put \(a_0=-P_G/6\). It is an odd integer by the top filtration on \(C\). Newton's identities, including now the possibly nonzero square \(u^2\), give
\[
     \operatorname{ch}_4(g)=a_0 u,\qquad
     \operatorname{ch}_8(g)=\frac{P_G^2 k-2L_G}{10080}\,x .
\]
For a real bundle of signed rank zero, the same formulas apply with \((p_1^2-2p_2)/12\) in degree eight. Terms involving \(p_1^4,p_1^2 p_2,p_1p_3\) vanish in degree sixteen because \(H^{12}(Y;\mathbb Q)=0\). In particular
\[
         e=\frac{P_G^2 k-2L_G}{10080a_0},
       \qquad 8e\in\mathbb Z_{(2)},\qquad
                         8e\equiv 1+k/2\pmod2 .                 \tag{K9.1}
\]
Here \(\mathbb Z_{(2)}\) denotes rationals with odd denominator. For any reduced complex class \(Z\) on \(Y\) with restriction of filtration at least eight on \(C\), write \(\operatorname{ch}_4(Z)=r u,\operatorname{ch}_8(Z)=s x\). Then
\[
                           s-r e\in\mathbb Z_{(2)} .             \tag{K9.2}
\]
Indeed \(a_0 Z-rg\) restricts to zero on \(C\), so its top character comes from an integral multiple of the Bott generator on the quotient sphere.

## 2. The two real bundles

Put \(F=TA\) pulled back to \(Y\), \(p_2(F)=Q u,\ p_4(E)=L_E x,\ p_4(F)=L_F x\). The transverse manifold \(W\) has stably the restriction of \(TB\) as tangent bundle, since its normal line is trivial. Set \(\sigma=\sigma(W)\). From the signature theorem, using part 2,
\[
       7\langle p_2(TB),[W]\rangle=
                      45\sigma+\langle p_1(TB)^2,[W]\rangle
                       \equiv45\sigma\bmod8 .
\]
The splitting of \(TA|_B\) into \(TB\) and the other normal summand, of second Pontryagin coefficient two modulo four, therefore gives
\[
                   Q\equiv2+3\sigma\bmod4,\qquad P\equiv2\bmod4.
\]
All cross-products of first Pontryagin classes vanish modulo eight in degree eight by part 2. Also \(w_8(F)=(1+\sigma)\bar u\), where \(\bar u\) is the mod-two reduction, since the Euler characteristic and signature of \(W\) have the same parity and the other normal summand has zero lower Stiefel–Whitney classes. One has \(w_{16}(F)=0\): the Wu formula on \(A^{25}\) uses zero Wu class in degree 16 and only positive squares from lower degrees otherwise. Such squares cannot hit \(x\) on \(M\) by Kennard's Lemma 7 and minimality, and restriction from \(M\) to \(A\) is an isomorphism through these degrees. Consequently
\[
     L_E\equiv k+2\bmod4,\qquad
     L_F\equiv
       \begin{cases} k\bmod4,&\sigma\text{ even},\\
                      0\bmod4,&\sigma\text{ odd}.
       \end{cases}                                               \tag{K9.3}
\]

Take the reduced complexification \(V\) of \(F-E\), and put \(Z=(\psi^2-4)V\), where \(\psi^2\) is the second Adams operation. This class has filtration at least eight on \(C\). Indeed \(V\in F^4\), and
\[
              Z=V^2-2\big(\lambda^2 V+2V\big)
\]
by the exterior power identity, with \(\lambda^2\) here denoting the exterior square operation. The parenthesized class has filtration at least six. To check this without dividing any torsion, \(c_1(V)=0\) and the degree-four integral Chern class of \(\lambda^2 V\) is \(-2c_2(V)\) for virtual rank zero, by the splitting principle. Thus the first two Chern classes of the parenthesized class vanish. On a five-complex these classify a reduced complex bundle, by the Postnikov groups of \(BU\) through degree five. Conjugation fixes the parenthesized class and acts by minus one on \(F^6/F^8\), by its coefficient action on the Atiyah–Hirzebruch sequence. Hence twice this class belongs to \(F^8\), as claimed.

The Adams operation multiplies \(\operatorname{ch}_j\) by \(2^j\). Using the character formulas above,
\[
 r\equiv-2(Q-P)\equiv 2\sigma\bmod8,\qquad
              8s=\frac{(Q^2-P^2)k-2(L_F-L_E)}5 .                 \tag{K9.4}
\]
The standard Adams identities used here are in [Hatcher, *Vector Bundles and K-Theory*, §2.3](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf). Formula (K9.2) requires \(8s\equiv r(8e)\bmod8\).

If \(\sigma\) is odd, \(Q^2-P^2\) is odd. Thus \(8s\equiv k\bmod4\), whereas \(r(8e)\equiv2+k\bmod4\) by (K9.1). This is impossible. If \(\sigma\) is even, \(Q\equiv P\bmod2\) and both are even, so \((Q^2-P^2)k\) is divisible by eight. By (K9.3), \(8s\equiv4\bmod8\). This is impossible for \(4\mid\sigma\), leaving only
\[
                    \sigma\equiv2\bmod4,\qquad k\equiv0\bmod4 . \tag{K9.5}
\]
This proves part 1.

## 3. Why a spin\(^{c}\) vertex is impossible

If a finite cover of any vertex were spin\(^{c}\), we could pass to a further finite cover as at the start, keeping that structure. [Crowley and Yang, Theorem 1.6, Lemma 1.12 and §1.3](https://arxiv.org/pdf/2011.09809#page=4) show that the tangent bundle of an orientable closed spin\(^{c}\) nine-manifold has a stable complex structure over its seven-skeleton. The resulting stable complex bundle extends as a complex bundle over \(C\) of homotopy dimension eight, since \(\pi_7(BU)=0\). More explicitly homotope the inclusion of the seven-skeleton of an eight-dimensional spine into the seven-skeleton of \(B\), and extend over the remaining eight-cells there on the spine. Denote this bundle by \(D\). Its \(c_1,c_2\) reduce to \(w_2(TB),w_4(TB)\) in the indicated degrees.

The integral class \(a=c_2(D)+c_1(D)^2\) is the leading degree-four character of a complex class of filtration four on \(C\). Indeed subtract from \(D\) its determinant line and the remaining rank, and negate, giving \(c_2(D)\) as leading character. The square of the reduced determinant gives \(c_1(D)^2\). Choose the puncture disjoint from the transverse level as well as the attaching image, by a small further choice in the open complement. On \(W\), \(a\) reduces to \(w_4(TW)+w_2(TW)^2=v_4(W)\) by the oriented Wu identity. Thus \(a|_W\) is a characteristic element for the integral unimodular middle pairing modulo torsion, since the Wu formula evaluates its pairing with any degree-four integral class as the square of that class modulo two. By [van der Blij's characteristic vector formula](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/vdb.pdf#page=1), its square has residue \(\sigma(W)\) modulo eight. Part 2 on \(C\) makes this square divisible by eight, contradicting part 1. This proves K9. \(\square\)

This exclusion allows infinite Laurent-module tails on the universal cover. The congruence does not by itself exclude all oriented vertices lacking a spin\(^{c}\) structure.

## 4. The rational end form and the attaching functional

Two further consequences of K9 apply without finiteness of homology of the universal cover. In the notation above,
\[
                 u^2=0\ \text{in }H^{16}(M;\mathbb Z),\qquad
             H^4(\widetilde B;\mathbb Q)\ne0.                    \tag{K9.6}
\]
Here \(u\) on the left is the ambient lift. We give the end-pairing argument from [DSE](singular_ends.md). Lift the circle-valued map to the real-valued height on the universal cover. A regular level there is a compact copy of \(W\), since the defining character is an isomorphism on fundamental groups. The two closed half-spaces are denoted \(U_\pm\). In the nonsingular rational middle pairing of \(W\) let \(I_\pm\) be the restrictions of \(H^4(U_\pm;\mathbb Q)\), and \(K_\pm=I_\pm^\perp\). By field duality \(K_\pm\) corresponds to the kernel of the homology map from \(H_4(W;\mathbb Q)\) to the respective half. Each \(K_\pm\) is totally isotropic: take two bounding chains in the half, both compact, and include them in a compact truncation with additional boundary disjoint from the chains. In a compact oriented manifold the kernel from middle homology of the full boundary is isotropic by the relative sequence and duality. Extending by zero on the other boundary gives the assertion.

The sum \(K=K_++K_-\) has zero signature after removing its radical. Indeed the only nonzero blocks of the restricted form are the cross pairing of these isotropic spaces and its transpose, giving equally many positive and negative directions. The signature of the full pairing is the sum of the signatures on \(K\) and \(K^\perp\) modulo their common radical, as is seen by splitting off hyperbolic pairs for that radical. But \(K^\perp=I_+\cap I_-\) is exactly the restriction of \(H^4(\widetilde B;\mathbb Q)\) by Mayer–Vietoris. Thus its form has signature \(\sigma(W)\ne0\). The relative sequence gives a corresponding nonzero degree-four class \(a\) on \(\widetilde M\). Since \(\widetilde u\,a=0\) in the gap at 12, whereas multiplication by the face class \(\widetilde x\) is injective on degree four, the identity \(\widetilde u^2=k\widetilde x\) forces \(k=0\). The lifted integral face class is the generator by the relative Thom construction and connectedness of the lifted face. This proves (K9.6).

For every oriented stable real bundle \(R\) on \(B\) there is also the parity rule
\[
         \langle p_2(R),[W]\rangle\equiv 2\chi_h(R)\pmod4,       \tag{K9.7}
\]
where \(\chi_h(R)\) denotes the coefficient of \(w_{16}\) of a stable extension over \(Y\) after restriction to \(C\). Existence follows from real Bott periodicity. Independence follows either from the difference class on \(S^{16}\) as in DSE, or directly from the calculation below. Put \(Q_R=\langle p_2(R),[W]\rangle\) and let \(L_R\) be the coefficient of \(p_4\) on the attached cell. By \(k=0\) the Pontryagin square of any degree-eight class vanishes. Hence \(L_R\equiv2\chi_h(R)\bmod4\). Repeat Section 2 with \(V\) the reduced complexification of this single bundle. Part 2 gives \(r\equiv-2Q_R\bmod8\), and \(8s=-2L_R/5\equiv4\chi_h(R)\bmod8\). Since \(8e\) is odd by (K9.1), (K9.2) gives exactly (K9.7). In particular every oriented bundle of rank at most six must have \(Q_R\) divisible by four. Otherwise its pullback to \(S^{15}\) after padding to rank 15 would be nontrivial, as a trivial pullback would give an extension over the cell in rank 15. Such a nontrivial bundle is \(TS^{15}\) by [VF, Section 3](period_fields.md), yet would have at least nine independent fields, impossible. The tangent bundle of \(B\) has \(Q_R\equiv2\bmod4\) by the signature formula.
