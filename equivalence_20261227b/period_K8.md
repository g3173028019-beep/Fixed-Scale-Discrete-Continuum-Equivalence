# K-theory at the first unresolved endpoint

**Conclusion.** Section 4 excludes dimension 40 for the equal triple of sixteens. The first three sections give the intermediate reduction used there.

**Theorem K8.** For \((16,16,16)\) in dimension 40 every vertex base of [DST](singular_triangle.md), including on every connected finite cover, must be a rational homology eight-sphere with finite fundamental group of odd order. The universal cover cannot be a mod-two homology sphere.

## 1. Covers and the attachment

The cover argument uses the Thom-class observation of the author of [DSP](singular_period.md). Write \(M\) for the ambient manifold, \(A=A_k=\{X_k=0\}\) for one face and \(B_i,B_j\) for its two vertices. All three inclusions into \(M\) give fundamental group isomorphisms by the complementary retractions of DSP and transversality off the deleted sets of codimensions 32 or 16. Thus all preimages are connected on every connected cover of \(M\). Within \(A\) the two vertices have the complementary disk-bundle collars of rank 16 by the restricted polar flow.

With mod-two coefficients the sequence of DSP gives \(H^{16}(M)=\mathbb F_2\) on every connected cover, with the same generator \(x\) represented by each codimension-16 face. For \(E=N_{A/M}\), the class \(w_{16}(E)=x|_A\) is the Thom image of \(B_i=A\cap A_j\) within \(A\) by transversality. This is nonzero since \(A\setminus B_i\) retracts to the eight-dimensional \(B_j\). The relative sequences also give
\[
 H^h(A)=H^h(B_j)\quad(h\le14),\qquad H^{15}(A)=0.
\]
On \(M\), \(\mathrm{Sq}^h x=0\) for \(9\le h<16\) by the period-16 isomorphisms and the gap. The downward-half argument of DSP with \(q=16\) gives the same vanishing for \(1\le h<8\). It uses only the vanishing strictly above eight and injectivity of multiplication by \(x^2\) on these inputs. Neither compactness of a cover nor minimality of the period is needed for this step. The Thom identity and the relative-to-absolute isomorphism from degree 16 give \(w_h(E)=0\) for \(1\le h<8\).

If \(w_8(E)=0\), the degree-16 Thom class \(U\) is killed by the lower power-of-two squares. The [conditional Adams identity](https://arxiv.org/pdf/2412.16340#page=4) puts \(U^2\) in the sum of the images of squares of indices \(1,2,4,8\). The first three source groups vanish. The last term can only be \(\mathrm{Sq}^8(Ub)=Ub^2\), \(b\in H^8(A)\).

* On the universal cover if the fundamental group is infinite, the vertices are connected noncompact eight-manifolds with zero ordinary top cohomology. Thus \(H^8(A)=0\), contradicting \(U^2=Uw_{16}(E)\ne0\).
* On a connected finite cover the minimum period \(q\) from DSP divides 16, is at least eight, and cannot be eight by its secondary argument. Thus \(q=16\). If \(b^2\ne0\), then \(b^2=x|_A\). Restriction to \(A\) is an isomorphism in degrees eight and sixteen by complementary codimension 32. This would factor \(x\) as a square, contrary to [Kennard, Lemma 5](https://arxiv.org/pdf/1203.3808#page=3).

Therefore the fundamental group is finite and \(w_8(E)|_{B_j}\) is the nonzero top class on every connected finite cover. An even-order group would kill it on the universal cover. Pass to the closed simply connected universal cover and denote its lifted \(B_j\) by \(B\).

There is a map \(Y=B\cup_hD^{16}\to A\) restricting to the inclusion on \(B\) and pulling \(w_{16}(E)\) back to the generator of \(H^{16}(Y;\mathbb F_2)\). Extend one normal disk at a point of \(B_i\) in \(A\) radially to the opposite end at \(B\), with endpoint map \(h:S^{15}\to B\). The disk meets \(B_i\) once transversely at its center. The Thom description proves the assertion. Write \(E\) also for the pullback.

## 2. A denominator forced by the top class

Suppose \(B\) has a nonzero rational Betti number strictly between zero and eight. Integral duality on the free parts gives \(2\le j\le4\) and \(a\in H^j(B;\mathbb Z), b\in H^{8-j}(B;\mathbb Z)\) with \(ab=u\), a generator of \(H^8(B;\mathbb Z)\). They lift uniquely to the same degrees on \(Y\). Then \(u^2=0\) integrally since \(u a\) lies in the gap \(9,\ldots,15\). All degree-16 products of positive degrees vanish over \(\mathbb Z\) and \(\mathbb F_2\), since the only possible split is \(8+8\), and \(u\) generates over either ring. Also \(H^{16}(Y;\mathbb Z)\cong\mathbb Z\) by the top cell.

The bundle \(E|_B\) is spin and has zero \(w_4\). The stable space \(B\mathrm{Spin}\) is 3-connected with \(\pi_4=\mathbb Z,\ \pi_5=\pi_6=\pi_7=0\) by [Bott periodicity](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf#page=5). The degree-four integral generator \(\lambda\) is additive by Künneth and reduces to \(w_4\), since degree-four mod-two cohomology is one-dimensional and \(w_4\) evaluates nontrivially on the quaternionic Hopf line. The homotopy fiber of \(\lambda:B\mathrm{Spin}\to K(\mathbb Z,4)\) is 7-connected by Hurewicz and these homotopy groups. Thus every integral degree-four class on an eight-complex is \(\lambda(F)\) for a stable spin bundle \(F\), by obstruction theory. See also the [description of the string cover](https://arxiv.org/pdf/1704.06607#page=2).

Choose \(F\) with \(2\lambda(F)=\lambda(E|_B)\), possible by reduction modulo two. Extend it stably over \(Y\) since \(\widetilde{KO}(S^{15})=0\). The reduced real class \(G=E-2F\), with ranks subtracted, is trivial on the seven-skeleton of \(B\) by the 7-connected fiber statement. Its \(w_{16}\) is still the generator since \(w(2F)=w(F)^2\) and all positive-degree products in degree 16 vanish. Choose an actual representative after adding trivial bundles.

We claim that \(p_4(G)\) is twice an odd number on the top cell. Here is the needed part of the mod-four Wu formula. Universally \(\rho_4p_4-\mathcal P(w_8)\) is the image under \(1\mapsto 2\) of a polynomial of degree 16 in the Stiefel–Whitney classes. Indeed reduction modulo two gives zero by \(\rho_2p_4=w_8^2\) and the Pontryagin square identity. Use the coefficient exact sequence and [Hatcher, Theorem 3.9 and §3.2](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf#page=88). The coefficient of \(w_{16}\) must be one. Test on the sum of eight real two-planes underlying independent complex lines of first Chern classes \(t_i\). The difference is \(e_4(t_1^2,\ldots,t_8^2)-e_4(t_1,\ldots,t_8)^2\) modulo four, with \(e_j\) elementary symmetric. The coefficient of \(t_1\cdots t_8\) is \(-\binom84\equiv2\bmod4\). Odd Stiefel–Whitney classes vanish on this test, and any product of at least two elementary symmetric functions of total index eight contributes an even coefficient, since the corresponding multinomial is even. This determines the coefficient. On \(Y\), all decomposables of degree 16 vanish, and \(w_8(G)\) is zero or the reduction of \(u\), whose integral square vanishes. The Pontryagin square of a reduction is the mod-four integral square. Hence \(p_4(G)\equiv2\bmod4\).

Write \(g\in\widetilde K^0(Y)\) for the reduced complexification of \(G\), and \(\operatorname{ch}_j\) for the part in degree \(2j\). Newton's identity gives
\[
                  \operatorname{ch}_8(g)=-p_4(G)/7! .           \tag{K8.1}
\]
Indeed \(c_8(G_{\mathbb C})=p_4(G)\) and all other terms in degree 16 are products of positive-degree classes. Since \(v_2(7!)=4\), this character has reduced denominator divisible by eight.

## 3. A lower-degree pairing permits a denominator at most four

Use the [Atiyah–Hirzebruch spectral sequence on a finite complex](https://math.gmu.edu/~yloizide/Atiyah-Hirzebruch.pdf) for complex \(K\)-theory with its skeletal filtration. On the eight-manifold \(B\), the top filtration \(F^8 K^0(B)\) is infinite cyclic with leading character the integral top cohomology in degree eight. Indeed the \(E_2\) page has integral cohomology in even coefficient rows only. All differentials vanish rationally by the rational Chern character isomorphism. Every incoming differential to the top integral group is therefore zero by torsion-freeness, inductively on the pages. The leading character is the rationalization of the integral edge class by naturality on relative cells and Bott normalization on spheres.

For each positive-degree class \(a,b\) above, twice the class survives to the associated graded modulo incoming torsion. Every \(d_3\) is killed by two. Indeed conjugation acts on a coefficient row of even degree \(2k\) by \((-1)^k\), since it reverses the Bott generator, and the target row of \(d_3\) has opposite sign. Even differentials have zero target. A possible \(d_5\) from degree three lands in the free top group and vanishes, and degree two classes already lift using line bundles. From degree four and above there is no outgoing \(d_5\) or later differential in dimension eight. Thus there are classes \(\alpha,\beta\) of the respective filtrations and parities with leading rational characters \(2a,2b\). Their product, returning to degree zero by Bott periodicity if needed, has filtration at least eight and leading character \(4u\), up to sign. The filtration estimate follows by a cellular approximation to the diagonal into the product CW structure.

Both classes extend over \(Y\). The obstruction lies in reduced \(K\)-theory of \(S^{15}\). In even parity that group is zero, and in odd parity it is torsion-free while the restriction is rationally zero by dimension and the Chern character. The extensions can be reduced. Their product \(P\) has \(\operatorname{ch}_8(P)=0\) since the degree-16 products all vanish. The restrictions of \(4g\) and an integer multiple of \(P\) agree on \(B\), since \(g|_B\) has filtration at least eight by Section 2 and the top filtration has no torsion. Their difference on \(Y\) therefore comes from \(\widetilde K^0(S^{16})\) by the quotient \(Y/B\). The top character of this group is integral by Bott normalization. Hence \(4\operatorname{ch}_8(g)\) must be integral, contradicting (K8.1). This proves the rational homology sphere assertion for the universal cover, hence also on all intermediate covers by transfer and orientability.

Finally, a mod-two homology sphere at a vertex would leave only degrees \(0,8,16,24,32,40\) on \(M\) by the gap and periodicity. Put \(y\) for the degree-eight generator. Minimality gives \(y^2=0\), and \(w_8(E)\ne0\) implies \(\mathrm{Sq}^8 x=xy\) by Thom. By degrees and Cartan the class \(xy\) is killed by the four lower power-of-two squares, while \(\mathrm{Sq}^{16}(xy)=x^2 y\ne0\). The [conditional relation on this class in Harper and Kennard, §3, p. 6](https://arxiv.org/pdf/2412.16340#page=6) would put \(x^2y\) in the image of \(\mathrm{Sq}^8\) on the one-dimensional group generated by \(x^2\), since the other three source degrees vanish. But \(\mathrm{Sq}^8(x^2)=(\mathrm{Sq}^4x)^2=0\). Thus the potential vertex has actual two-primary torsion in its reduced integral homology below top degree. \(\square\)

## 4. The tangent and normal comparison excludes the endpoint

**Theorem K8+.** The triple \((16,16,16)\) cannot have a smooth realization in dimension 40. In particular the remaining numerical interval is
\[
                             41\le D_{\min}\le44 .
\]
This last step was found by the author of DSP following the reduction above. It uses the spin structure of one normal bundle only. Neither the eight-dimensional vertex nor the ambient manifold is assumed spin.

On the closed simply connected finite cover obtained above, all three \(B_i\) are rational homology spheres by Theorem K8. For each face \(A_i\) put \(E_i=N_{A_i/M}\), and again write \(A=A_k,\ E=E_k\). By the integral relative sequences the restrictions from \(M\) to each \(B_i\) and \(A_i\) in degree eight are isomorphisms. Fix \(u\in H^8(M;\mathbb Z)\) restricting to a generator at the vertices. Give these and the faces compatible orientations for computations up to sign. Use the same letter \(u\) for its restrictions. In degree 16 on \(A\), let \(x_{\mathbb Z}\) be an integral Thom image of \(B_i\). It generates \(H^{16}(A;\mathbb Z)\cong\mathbb Z\) and \(u x_{\mathbb Z}\) generates \(H^{24}(A;\mathbb Z)\), by the relative sequence and restriction of \(u\). The rational cohomology of \(A\) is one-dimensional in degrees \(0,8,16,24\), and zero otherwise.

First,
\[
                        p_2(TA)=p_2(E)=P u,\qquad P\equiv2\bmod4.
                                                               \tag{K8.4}
\]
Indeed \(p_2(TB_i)=0\) by the [eight-dimensional signature formula](https://ncatlab.org/nlab/files/Milnor_DifferentialTopology.pdf#page=9), since the signature and rational \(p_1\) vanish. Write \(p_2(E_i)=P_i u\) on \(A_i\). At \(B_i\), the restriction of \(TM\) splits into \(TB_i\) and the two normal summands \(E_j,E_k\). Their \(p_1\)'s vanish rationally. Consequently the coefficient of \(p_2(TM)\) relative to \(u\) is \(P_j+P_k\) for every \(i\). The three \(P_i\) are all equal to \(P\). The splitting of \(TA\) at \(B_i\) gives \(p_2(TA)=P u\) as well. All these degree-eight groups are torsion-free. The degree-eight analogue of Section 2 gives \(\rho_4 p_2-\mathcal P(w_4)=2w_8\) modulo decomposables. In the universal test use four complex lines and the coefficient \(-\binom42\equiv2\bmod4\). Apply it to \(E\), whose \(w_1,\ldots,w_7\) vanish and whose \(w_8\) is the reduction of \(u\), proving (K8.4).

Next write \(p_4(TA)-p_4(E)=L x_{\mathbb Z}\). We claim
\[
                              L\equiv 2\bmod4.                   \tag{K8.5}
\]
Restriction to \(B_i\) shows \(w_8(TA)=w_8(E)\), since the top tangent Stiefel–Whitney number of \(B_i\) is its Euler characteristic modulo two, zero here, and the lower normal classes vanish. Every positive-degree product of total degree 16 on \(A\) is zero modulo two by the gap and the square exclusion from Section 1. Therefore the degree-16 universal calculation of Section 2 applies to both bundles. Their equal \(w_8\)'s give equal Pontryagin squares, even if \(u^2\ne0\) integrally. But \(w_{16}(E)\ne0\) and \(w_{16}(TA)=0\). For the latter use the [Wu formula \(w(TA)=\mathrm{Sq}(v)\)](https://ncatlab.org/nlab/show/Wu%2Bclass). In dimension 24 the Wu classes above degree 12 vanish by instability and duality. The groups in degrees 9 through 12 vanish, and the only remaining possible term in degree 16 is \(\mathrm{Sq}^8 v_8=v_8^2=0\). This proves (K8.5).

Use the reduced complex \(K\)-classes
\[
        V=E_{\mathbb C}-16,\qquad V'=(TA)_{\mathbb C}-24,
                         \qquad Z=V(V'-V).
\]
On \(A\) their first possible positive rational character degree is eight. By (K8.4) the two degree-eight characters coincide at \(-P u/6\). The difference in degree sixteen is \(-L x_{\mathbb Z}/7!\) by Newton's identity, since the lower Pontryagin polynomials agree. Thus \(Z\) has just a top rational character
\[
           \operatorname{ch}_{12}(Z)=
                     \frac{P L}{6\cdot 7!}\, u x_{\mathbb Z}.    \tag{K8.6}
\]
Its coefficient has 2-adic valuation \(1+1-1-4=-3\).

Yet \(Z|_{B_i}=0\) integrally in complex \(K\)-theory. Each factor is reduced of first Chern class zero, since these are complexifications of oriented real bundles. Hence each has filtration at least four, by the first Chern classification over a three-complex. The product has filtration at least eight and vanishes rationally. The top filtration on \(B_i\) is torsion-free by Section 3. The relative sequence therefore expresses \(Z\) as the image from \(K^0(A,A\setminus B_j)\), since \(A\setminus B_j\) retracts onto \(B_i\). Equivalently one can use the compact disk bundle and its boundary around \(B_j\), by excision after a tubular retraction.

The normal bundle of \(B_j\) in \(A\) is \(E_i|_{B_j}\), spin by the vanishing of \(w_1,w_2\) in Section 1. The [spin Thom isomorphism in complex \(K\)-theory](https://ckottke.github.io/docs/index_theory.pdf#page=12) gives \(Z=\iota_! W\) for some \(W\in K^0(B_j)\), with \(\iota:B_j\hookrightarrow A\). The leading Chern character of the spin Thom class is an ordinary degree-16 Thom class up to sign by its Bott normalization on each fiber. Its absolute image is a primitive generator by the same relative sequence. Thus \(W\) has rank zero, since \(Z\) has vanishing degree-16 character. On a rational homology eight-sphere the only remaining rational character of \(W\) is \(\operatorname{ch}_4(W)=-c_4(W)/6\). Higher terms of the Thom character cannot contribute. Consequently \(\operatorname{ch}_{12}(Z)\) is the ordinary Thom image of this degree-eight character, up to sign. Its top coefficient has 2-adic valuation at least \(-1\), contradicting (K8.6). This proves K8+. \(\square\)
