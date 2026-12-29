# A torsion restriction at the infinite cyclic endpoint

This strengthens [DSE](singular_ends.md) and [DSC](singular_cyclic.md) using the signature calculation in [K9](period_K9.md). In a putative 41-dimensional smooth model of the triple \((16,16,16)\), take any vertex \(B\) on the orienting finite cover with infinite cyclic fundamental group. Let \(U\) be its universal cover, \(T\) the deck generator and
\[
             T_i=\{z\in H_i(U;\mathbb Z): 2^e z=0
                                    \text{ for some }e\ge0\}.
\]

**Theorem DSL.** At least one of \(T_6\) and \(4T_4\) is infinite. In particular arbitrary free integral homology in the cover does not suffice to avoid the obstruction. Even infinite two-primary torsion in degree four of exponent at most four is insufficient if the two-primary torsion in degree six is finite.

The proof permits reduction modulo two of a compact torsion class to be deck periodic even when no integral periodic lift exists. The factor four in the theorem comes from pairing two such translation differences.

## 1. The pairing on the cover

Use a regular oriented level \(W\subset U\) of the lifted circle-valued classifying map, as in [DSC, Section 1](singular_cyclic.md). It is compact and separates the two ends. We write \(\tau\in H_c^1(U;\mathbb Z)\) for its compactly supported dual. Set
\[
               \delta a=\tau\smile a,\qquad
               (a,b)=\langle a b,[W]\rangle .
\]
We use these maps for any of the coefficient groups in the proof. The class \(\tau\) generates \(H_c^1(U;\mathbb Z)\cong\mathbb Z\), by the end calculation in DSE and the fact that the level separates the positive and negative ends with multiplicity one. In particular \(H_8(U;\mathbb Z)=\mathbb Z[W]\). For each finite ring \(R_j=\mathbb Z/2^j\), compact-support duality gives \(H_8(U;R_j)=R_j[W]\), and ordinary cohomology in degree eight is its dual by the character duality for \(R_j\)-modules. Explicitly, \(R_j\) identifies with the subgroup of elements killed by \(2^j\) in \(\mathbb Q/\mathbb Z\), so \(\operatorname{Hom}(-,R_j)\) on \(R_j\)-modules is exact. Hence for \(R=\mathbb Z_2\), the 2-adic integers,
\[
                           H^8(U;R)=R u,\qquad u[W]=1.
\]
Here the equality follows by inverse limits: for a given cohomology class in the limit, compatible cocycles can be selected by compactness on all finite subcomplexes and all \(j\), and the same argument for primitives gives injectivity. There is no finite homology assumption.

Let \(\rho\) denote reduction modulo two and let \(\beta\) be the Bockstein from \(0\to R\xrightarrow{2}R\to\mathbb F_2\to0\). Define
\[
            \mathcal D=\{\alpha\in H^4(U;R):
                           \beta\,\mathrm{Sq}^2\rho\alpha=0\}.
\]
Every \(\alpha\in\mathcal D\) satisfies
\[
                               (\alpha,\alpha)\in 8R.            \tag{1}
\]
Indeed \(\beta\,\mathrm{Sq}^2\rho\) is the [first differential of complex \(K\)-theory](https://math.stanford.edu/~galatius/283W18/Lecture%20Notes.pdf#page=14) in the Atiyah–Hirzebruch sequence. The formula persists under the compact inverse limits of [DSC, Section 2](singular_cyclic.md), by naturality and exactness on finite subcomplexes. The later possible targets from degree four vanish since \(U\) is a noncompact nine-manifold. There is no incoming differential from degree one, by simple connectivity. Hence \(\alpha\) is the leading class of a completed complex \(K\)-class of filtration four.

For precision, extend this class over the mapping cone \(Y=U\cup_h D^{16}\) of DSE. This is possible since \(\widetilde K^0(S^{15})=0\). Its square restricts to filtration eight on \(U\), with leading character \(\alpha^2=t u\) for \(t=(\alpha,\alpha)\). If \(t\ne0\), then \(u^2=0\) over \(R\) on \(Y\), since \(u\alpha\) has degree twelve and \(H^{16}(Y;R)\) is torsion-free. All positive-degree products of total degree sixteen vanish over \(R\), and they also vanish modulo two by DSE. The square thus has zero top character on \(Y\). As in [K8, Sections 2–3](period_K8.md), the stable real class \(G=E-2F\) of DSE is trivial through the seventh skeleton of \(U\), has \(w_{16}\) nonzero on the cell, and satisfies \(p_4(G)\equiv2\bmod4\). Its reduced complexification \(g\) therefore has top character of valuation \(-3\) on the cell. Filtration eight on \(U\) is \(R\) detected by the leading character, since the incoming differentials are torsion and degree eight is free. Thus \(tg\) restricts to an \(R\)-multiple of the square under consideration. The difference comes from the quotient sphere and has integral 2-adic top character, proving (1). This argument uses only the bounded-dimensional compact inverse limit description of DSC, not the finiteness hypothesis of its main theorem.

## 2. Two sources of an annihilating compact class

Work modulo two in the following pairing unless stated otherwise. Take \(a\in H^4(U;\mathbb F_2)\) such that
\[
                              (a,\rho\alpha)=0
                                      \quad(\alpha\in\mathcal D).
\]
There are integral two-primary torsion classes \(D\in H_c^5(U;\mathbb Z)\), \(z\in H_c^3(U;\mathbb Z)\) with
\[
                 \delta a=\rho D+\mathrm{Sq}^2\rho z+
                                      w_2(TU)\rho z .             \tag{2}
\]
Here is a finite-support proof. The functional \(\alpha\mapsto(a,\rho\alpha)\) on \(H^4(U;R)\) factors through the image of \(\beta\mathrm{Sq}^2\rho\) in \(H^7(U;R)\). The induced functional there is continuous, since the original domain is compact in the cohomology topology of finite-subcomplex restrictions, the target is Hausdorff, and the pairing uses the finite cycle \(W\). Its value consequently depends only on a restriction of the Bockstein to some finite subcomplex. More explicitly its kernel contains the elements of the image restricting to zero on that finite subcomplex.

For a finite complex \(L\) a mod-two class in degree \(i\) lifts to \(R\) if and only if it annihilates the reductions of the integral two-primary torsion cycles in degree \(i\). This follows from the universal coefficient sequences. On the homomorphism terms one lifts freely on the free quotient and must vanish on torsion. On the extension terms \(\operatorname{Ext}^1(H_{i-1},R)\to\operatorname{Ext}^1(H_{i-1},\mathbb F_2)\) is surjective by cyclic decomposition. Thus on the finite subcomplex just chosen the value of our functional is a linear combination of evaluations of \(\mathrm{Sq}^2\rho\alpha\) on such six-cycles. Push their sum to \(U\) and take the compactly supported Poincaré dual \(z\). Cartan and the Wu identity, using \(\mathrm{Sq}^1\rho z=0\) and orientability, give
\[
   \langle(\mathrm{Sq}^2\rho\alpha)\rho z,[U]\rangle
     =\langle\rho\alpha\,(\mathrm{Sq}^2\rho z+w_2(TU)\rho z),[U]\rangle .
\]
The evaluations on \(U\) have compact support. The Wu identity in this form follows also by restricting to a compact domain containing the supports in its interior and doubling.

Subtract the last two terms of (2) from \(\delta a\). Its dual is now a finite mod-two four-cycle annihilating all integral \(R\)-classes in degree four. Choose a finite subcomplex supporting this cycle. In a sufficiently large finite enlargement, the reductions of all \(R\)-classes there restrict on the initial complex to precisely those from \(U\). Indeed the images stabilize in a finite mod-two group, and compatible integral \(R\)-lifts exist by compactness of finite-subcomplex cohomology with \(R\)-coefficients. Applying the preceding universal coefficient observation and finite-dimensional duality in that enlargement shows the cycle is the reduction of an integral two-primary torsion cycle. Its pushforward has compactly supported dual \(D\). This proves (2).

## 3. Periodic compact classes and the self-linking calculation

Suppose now that \(T_6\) and \(4T_4\) are finite. Every element of either has finite orbit. In particular \(z\) is periodic by compact-support duality. It can be written
\[
                         z=\delta b,\qquad b\in H^2(U;\mathbb Z).
\]
To see this, use a locally finite deck-equivariant triangulation and a compactly supported integral cocycle \(Z\) for \(z\). For some \(n>0\), \((T^n-1)Z=dQ\) for a compactly supported cochain \(Q\), with \(T\) also denoting the induced translation of cochains. The locally finite sum \(\sum_{l\in\mathbb Z} T^{ln}Q\) is an ordinary cocycle. The sum over \(l\ge0\) has differential \(-Z\), agrees with the full sum near one end and vanishes near the other. This is the compact connecting representative for the product of the full class with the difference of the two end values, namely \(\pm\tau\). Change sign if needed. No assertion about torsion of \(b\) itself is required.

Write \(v_4=v_4(TU)\). Since \(\tau\) has degree one and is pulled back from the compactly supported degree-one class on \(\mathbb R\), all its positive squares vanish. Hence the last two terms of (2) together are \(\delta(\rho b^2+w_2\rho b)\), where \(\rho b^2\) denotes the reduction of \(b^2\). Their pairing with \(v_4\) is zero. Indeed the Wu formula on the closed transverse level gives the evaluation of
\[
                 (\rho b^2+w_2\rho b)^2=\rho(b^4+p_1(TU)b^2)
\]
on \(W\). Both integral numbers vanish since each equals an evaluation using the compact torsion factor \(\tau b=z\). Moreover \(\rho D\) is periodic. To check this, \(\delta a\) is periodic because \(\delta\) factors through the restriction to the finite-dimensional group \(H^4(W;\mathbb F_2)\) followed by the compact Gysin map. Its image is a finite deck-invariant subgroup since \(\tau\) is invariant. The terms determined by \(z\) are periodic as well.

For compactly supported integral torsion classes of degree five use the pairing
\[
               L(D,D')=\frac1m\langle Q\smile D',[U]\rangle
                        \quad\text{in }\mathbb Q/\mathbb Z,\qquad
                          dQ=mD,
\]
where the same letters stand for compact cocycle representatives and \(Q\) is compactly supported. It is well defined, bilinear and invariant under simultaneous deck translation. Changes of primitive pair trivially with torsion and changes of representatives give integral errors by the cochain product rule. Its value is zero when one input is periodic, since one can translate that input arbitrarily far off a fixed compact primitive for the other input, or translate both arguments inversely. It also vanishes on sufficiently far translates of a fixed pair.

In this dimension the self-pairing satisfies
\[
          L(D,D)=\tfrac12\langle\mathrm{Sq}^4\rho D,[U]\rangle
                           \qquad\text{in }\mathbb Q/\mathbb Z .    \tag{3}
\]
Indeed \(\mathrm{Sq}^4\rho D\) is represented by the reduction of \(D\smile_1D\). The integral cup-one homotopy between the cup product and its graded transpose, applied to \(Q,D\), gives after evaluation
\[
            m\langle D\smile_1D,[U]\rangle
               =\pm\langle Q\smile D-D\smile Q,[U]\rangle.
\]
The evaluation of \(d(Q\smile Q)\) gives \(\langle D\smile Q+Q\smile D,[U]\rangle=0\), since \(\deg Q=4\). This proves (3), independent of the cup-one sign convention.

Take a sufficiently large positive multiple \(n\) of a period of \(\rho D\). Then \(T^nD-D=2D'\) integrally by the coefficient sequence, with \(D'\) compact two-primary torsion since its double is. The class \(4D'\) is periodic by the hypothesis on \(4T_4\). Consequently
\[
 \begin{aligned}
  0&=L(4D',T^nD')\\
   &=L(T^nD-D,T^{2n}D-T^nD)=-L(D,D).
 \end{aligned}
\]
The last equality uses the disjointness for large translates of \(D\) with its original compact primitive. The auxiliary \(D'\) may depend on \(n\), which does not affect the first equality. By (3) and the compact-support Wu identity, \(v_4\) pairs trivially with \(\rho D\). Combining with (2) proves
\[
                      (a,v_4)=0 \quad\text{whenever }
                               (a,\rho\mathcal D)=0.             \tag{4}
\]

## 4. Passing from the radical to the signature

Let \(I\) be the image of \(H^4(U;\mathbb F_2)\) on \(W\). Equation (4) and finite linear algebra in \(I\) imply
\[
                   v_4|_W=\rho\alpha|_W+r,\qquad
                 \alpha\in\mathcal D,\quad r\in I\cap I^\perp .
\]
The Pontryagin square of \(r\) has zero evaluation modulo four. For the proof cut \(U\) along \(W\) into its two closed sides \(U_\pm\), and let \(K_\pm\) be the kernels of \(H_4(W;\mathbb F_2)\to H_4(U_\pm;\mathbb F_2)\), identified with middle cohomology by duality. The image from each side is \(K_\pm^\perp\) by field duality. Mayer–Vietoris gives \(I=(K_++K_-)^\perp\). A member of \(K_\pm\) is the restriction of a compactly supported class on that side by relative homology and Poincaré–Lefschetz duality. Its square and its Pontryagin square therefore evaluate to zero on \(W\), by naturality and the boundary formula on a compact portion containing its support. In the latter argument use relative cohomology vanishing near any artificial boundary. Decompose \(r=r_++r_-\) with \(r_\pm\in K_\pm\). Since \(r\in I\), the mixed pairing of \(r_+,r_-\) is zero as well. The quadratic identity for the Pontryagin square proves the assertion.

The mixed pairing of \(r\) and \(\rho\alpha\) vanishes. By (1) the Pontryagin square of \(\rho\alpha|_W\) evaluates to zero modulo four, using reduction of \(\alpha\) modulo four. Thus the Pontryagin square of \(v_4(W)=v_4|_W\) also evaluates to zero. This Wu class lifts integrally on the closed eight-manifold \(W\). In fact it pairs to zero on reductions of torsion middle cycles, since the dual torsion class has square zero in torsion-free top cohomology. The universal coefficient argument of Section 2 gives a lift, equally with integer coefficients on this finite complex. Its integral lift is a characteristic class of the middle unimodular form modulo torsion. By [van der Blij's congruence](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/vdb.pdf#page=1), its square is the signature modulo eight. We have therefore proved \(\sigma(W)\equiv0\bmod4\), contradicting [K9](period_K9.md). This proves DSL. \(\square\)

The finite-orbit requirement on \(4T_4\) was used only for the self-linking of the difference of two translates. The requirement on \(T_6\) was used to express compact degree-three torsion by a class at the ends. Neither implication follows just from finite generation over a Laurent polynomial ring.

## Why skew linking alone cannot remove the factor four

An algebraic test of the last step, also suggested in the independent review, uses the ideal \(I=(2,t-1)\) in \(A=(\mathbb Z/8)[t,t^{-1}]\), with involution \(t^*=t^{-1}\). Form in \(A[(t-1)^{-1}]\) the pairing
\[
                        Q(x,y)=\frac{t+1}{t-1}x y^*
                                \qquad(x,y\in I).
\]
The localization is injective because the monic polynomial \(t-1\) is a nonzero divisor. Every pairing value lies in \(A\): indeed \(xy^*\in(4,t-1)\) and \((t+1)/(t-1)=1+2/(t-1)\), so the potentially non-Laurent term vanishes modulo eight. The multiplier changes sign under the involution. Taking the constant coefficient and mapping its residue \(a\) to \(a/8\bmod\mathbb Z\) gives a skew pairing with the simultaneous translation invariance and eventual disjointness used above. Yet \(2\bmod 2I\) is a nonzero translation-fixed class, with self-pairing \(1/2\). The subgroup \(4I\) is infinite. This tests only what follows from the pairing identities. No realization of this module by a vertex manifold is asserted.
