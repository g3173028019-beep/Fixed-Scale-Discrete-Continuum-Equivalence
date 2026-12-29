# A dimension-41 realization would require infinite homology on the universal cover

**Theorem DSC.** In the setting of [DSE](singular_ends.md), each lifted vertex on the universal cover has infinite-dimensional total homology over \(\mathbb F_2\). Equivalently, after passage to a finite cover with infinite cyclic fundamental group, each vertex has a universal cover with a nonzero free summand in some homology group over \(\mathbb F_2[t,t^{-1}]\), where \(t\) denotes the deck generator. In particular no fibration over the circle with compact simply connected vertex fiber can provide the dimensions in question.

This result uses ordinary cohomology on the universal cover and a compact transverse hypersurface. The hypersurface need not itself have the homology type of the cover. The argument excludes the case of finite mod-two homology. It leaves the case of free Laurent summands open.

## 1. Reduction to an eight-dimensional pairing

By DSE, pass to a connected finite cover \(M_0\) with fundamental group \(\mathbb Z\), taking further double covers to orient all the faces and vertices if necessary. The ambient orientation can be included. Use \(M,A_i,B_i\) for the **universal** covers as in DSE. The face and vertex inclusions induce the fundamental group isomorphisms downstairs, so the lifted pieces are connected and have the common cyclic deck group. The regular sphere-bundle retractions, or (1) of DSE, identify vertex cohomology through degree eight. All higher groups on the vertices vanish for every constant coefficient group. Suppose total mod-two homology of one lifted vertex is finite-dimensional. It follows that the same holds for every vertex.

Fix one lifted vertex \(B\) and the corresponding compact quotient \(B_0\). Put \(R_j=\mathbb Z/2^j\), \(R=\mathbb Z_2\) the ring of 2-adic integers, \(K=\mathbb Q_2\) its field of fractions. All \(H^i(B;R_j)\) are finite by induction on the coefficient sequence. For a fixed \(j\) take a cyclic quotient \(B_n=B/\langle t^n\rangle\) with \(t^n\) acting trivially on all these groups. This is possible by finiteness and bounded dimension. Let \(C\subset B\) be a lift of an oriented transverse hypersurface representing the dual of the primitive integral class of \(B_0\) in degree one. Concretely take a smooth classifying map \(B_0\to S^1\), a regular fiber and the level of a real lift of that map. Since the induced fundamental group map is an isomorphism, the real level projects bijectively to the chosen regular fiber. It is compact and possibly disconnected. It also projects to a single fiber of the lifted classifying map \(B_n\to S^1\) obtained by dividing the real coordinate by \(n\).

We claim the pairing
\[
        H^i(B;R_j)\times H^{8-i}(B;R_j)\longrightarrow R_j,\qquad
                      (a,b)\longmapsto\langle ab,[C]\rangle       \tag{1}
\]
is perfect for every \(j\). Use the fibration with fiber \(B\) over the circle given by the mapping torus of \(t^n\). Its total space maps to \(B_n\) with contractible real-line fiber and the degree-one base class identifies with the classifying class, up to sign. The two columns of the cohomology sequence over the circle give
\[
       0\longrightarrow H^{i-1}(B;R_j)
           \longrightarrow H^i(B_n;R_j)
           \longrightarrow H^i(B;R_j)\longrightarrow0.
\]
Here the left map is cup product of a lift with the base class \(\tau\), independent of lift. This follows by the two-column filtration, since multiplication by \(\tau\) identifies the invariant and coinvariant columns for the trivial monodromy. Equivalently use the mapping cylinder cut at a fiber and the relative cup product with the interval generator. Every nonzero \(a\) therefore has \(\tau\widetilde a\ne0\). Pair with a complementary class on the closed oriented \(B_n\) by Poincaré duality and restrict that class to \(B\). Evaluation is (1) by the description of \(C\). This proves nondegeneracy in both slots, hence perfection for finite modules over \(R_j\). The cohomology pairing on \(B_n\) is perfect over \(R_j\) since the \(R_j\)-dual of a finite \(R_j\)-module is its ordinary finite character group, via the embedding into \(\mathbb Q/\mathbb Z\).

The \(R\)-groups are inverse limits of these finite groups and are finitely generated over \(R\). For the first assertion use the cochain complexes, with the vanishing inverse-limit obstruction by finiteness, or take compatible cochains by compactness. For the second, the coefficient sequence gives an injection \(H^i(B;R)/2\hookrightarrow H^i(B;\mathbb F_2)\). A finite list of generators modulo two generates by successive lifting, as errors divisible by \(2^j\) vanish in the \(R_j\) reduction and the module is the Hausdorff inverse limit. In particular \(H^8(B;R)=R\), detected by evaluation on \(C\). This follows from (1) at \(i=0\), with a compatible generator restricting from \(H^8(B_0;\mathbb Z)\) by duality against the primitive degree-one class.

The pairing over \(R\) on the free quotients is unimodular. Indeed suppose an element \(a\) in one degree is primitive modulo torsion but its evaluations against every integral \(R\)-class in complementary degree are even. For large \(j\), its reduction has order \(2^j\), by the injection modulo \(2^j\) and primitivity. Perfection of (1) supplies a partner at that level with odd evaluation. Reductions to lower levels preserve oddness. Compactness of the product of the finite groups gives compatible partners at all levels, contradicting the original assertion. This proves perfection modulo two of the free pairings and hence unimodularity.

## 2. The cover must be a rational sphere with 2-adic coefficients

We use the denominator argument of [K8, Sections 2–3](period_K8.md) over \(R\). The following details explain its application to noncompact spaces. On any of the bounded-dimensional CW spaces used here take complex \(K\)-theory completed over compact subcomplexes, namely
\[
                    \mathcal K^i(X)=
            \varprojlim_{D\subset X\ {\rm finite}}\big(K^i(D)\otimes R\big).
\]
Use the corresponding definition for pairs. On finite subcomplexes tensoring is exact by flatness, and the groups are compact Hausdorff \(R\)-modules. Inverse limits of the compatible exact sequences remain exact. For an element in a kernel, the possible preimages at each level form nonempty compact sets. Compatibility for every finite sublist is obtained at a common larger level. This proves the assertion by compactness. The same argument on finite cellular cochains identifies ordinary \(R\)-cohomology with the analogous inverse limit. Skeletal filtrations have bounded length, giving the usual multiplicative Atiyah–Hirzebruch sequence with \(R\)-coefficients by taking limits of its exact couples. All constructions are natural for the maps in question, since a compact subset of a CW complex is contained in a finite subcomplex. One may use finite subcomplexes of a bundle base and the compact disk/sphere bundle pair over them for the Thom isomorphism. They form an exhaustive family, using finite triangulations or equivalent finite CW pairs there.

The rational character in this calculation takes values in
\[
                              H^*(X;R)\otimes_R K .
\]
Only finitely many degrees occur. In each degree a fixed integer multiple of the ordinary character is an integral characteristic class, so bounded denominators suffice to define this map on the inverse limits. Equivalently take the bounded-degree stable operations on each finite subcomplex. The spectral sequence differentials have torsion images with bounded exponent in each fixed bounded range. One way to check that point without interchanging an infinite limit and rationalization is to use the maps from \(K\)-theory to ordinary periodic cohomology given by a common denominator times the Chern character on that finite range. Alternatively, the Adams operation \(\psi^3\) on the finitely many coefficient rows of the spectral sequence acts by distinct scalars \(3^j\) on the different even rows (with Bott shifts chosen consistently). Commutation forces a fixed nonzero difference of scalars to annihilate each odd differential beyond \(d_1\). Even differentials have zero target. The same assertion for \(d_3\) with factor two follows by conjugation. The leading term of the character is the rationalized edge class by the normalization on relative cells.

If \(H^*(B;R)\otimes K\) has an intermediate nonzero group, choose a free pairing \(ab=u\), where \(u\) is a degree-eight generator and \(2\le\deg a\le4\). This uses Section 1 and simple connectivity. Let \(Y=B\cup_hD^{16}\) as in DSE. Then \(u^2=0\) in degree sixteen over \(R\), because \(a,b\) lift to \(Y\) and \(ua\) lies in the gap. Every positive-degree product of total degree sixteen vanishes over \(R\), and also over \(\mathbb F_2\) by DSE. The coefficient generator of \(H^{16}(Y;R)=R\) comes from the attached cell.

Use \(G=E-2F\) as in DSE, of rank zero after stabilization and trivial through dimension seven on \(B\). The mod-four computation of K8 applies on \(Y\) because the mod-two degree-eight generator has a lift with square zero modulo four, and \(w_{16}(G)\) is nonzero. Thus \(p_4(G)\equiv2\bmod4\). Its reduced complexification \(g\) has \(\operatorname{ch}_8(g)=-p_4(G)/7!\), of valuation \(-3\). Here and below \(\operatorname{ch}_j\) has cohomological degree \(2j\).

By the spectral sequence, there are classes of the appropriate parities with leading characters \(2a,2b\). Indeed degree two lifts by line bundles and limits on finite subcomplexes. The differential \(d_3\) is killed by two, \(d_5\) from degree three lands in the free top group, and higher targets vanish since the degree-nine cohomology is zero. Incoming differentials affect only torsion. On \(B\) the filtration-eight part of \(\mathcal K^0\) is exactly \(R\) with integral leading character, since the top group has no incoming torsion. Extend both classes over \(Y\). In even parity the obstruction on \(S^{15}\) is zero and in odd parity it lies in a free rank-one group and is zero on the character by dimension. Their product \(P\), using Bott periodicity, has zero character in degree sixteen by the product vanishing, and leading character \(4u\) on \(B\). The restriction of \(4g\) to \(B\) therefore equals an \(R\)-multiple of \(P|_B\). The difference comes from the sphere \(Y/B=S^{16}\), whose top character is integral over \(R\). This contradicts \(v_2(4\operatorname{ch}_8(g))=-1\).

We have proved
\[
                  H^i(B;R)\otimes_R K=0\qquad(0<i<8).           \tag{2}
\]
The assertion is about integral \(2\)-adic cohomology after inverting two. It does not assert that arbitrary ordinary rational cochains on an infinite complex have uniformly bounded denominators.

## 3. Tangent contribution of a transverse hypersurface

Write \(v_j\) for the ordinary universal Wu polynomials in the tangent Stiefel–Whitney classes, so their restriction to a two-sided hypersurface gives its Wu classes by stable naturality. The character of the middle pairing (1) over \(\mathbb F_2\) is \(v_4(TB)\). Indeed on \(C\) its product with any degree-four class has the evaluation of that class squared, by the Wu formula on the closed eight-manifold \(C\).

The reduction \(J\) of \(H^4(B;R)\) in \(H^4(B;\mathbb F_2)\) is totally isotropic by (2) and the torsion-free top group. It has half the dimension. To check this, let \(t_i\) count the nonzero cyclic torsion summands of \(H^i(B;R)\), and \(T_i\) be their total torsion submodule. For \(1\le i\le7\), the coefficient sequence and (2) give cardinality
\[
          |H^i(B;R_j)|=|T_i/2^j T_i|\,|T_{i+1}[2^j]|
\]
where \(T_8=0\). Perfection of (1) equates this with the cardinality for \(8-i\). Taking \(j=1\) and starting with \(t_1=0\), one gets \(t_2=t_7,\ t_3=t_6,\ t_4=t_5\). Hence \(\dim J=t_4\) and the full middle dimension is \(2t_4\).

It follows that the characteristic element \(v_4(TB)\) belongs to \(J=J^\perp\). Its restriction to \(C\) therefore lifts to a torsion class with \(R\)-coefficients. For any integral degree-four class of \(C\), its product with this lift is zero by the torsion-free top group of \(C\). The ordinary integral middle pairing on \(C\) modulo torsion is thus even and unimodular. Its signature is divisible by eight by [van der Blij's characteristic-vector congruence](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/vdb.pdf#page=1). In particular the Euler characteristic is even, since middle rank and signature agree modulo two. The argument uses the full pairing of \(C\) in this last step, since the Wu polynomial for \(C\) itself is the restriction of that on \(B\).

In the integral 2-adic top group of \(B\), evaluated on \(C\), we consequently have
\[
                 w_8(TB)=0,\qquad p_2(TB)\equiv0\pmod 8 .        \tag{3}
\]
The first identity uses the Euler number modulo two. For the second, the signature formula \(45\,\operatorname{sign}(C)=\langle7p_2(TC)-p_1(TC)^2,[C]\rangle\) has zero \(p_1^2\) term since \(p_1(TB)\) is torsion over \(R\) by (2). The evaluation of \(p_2(TB)\) on \(C\) detects its coefficient by Section 1. All calculations hold for the total transverse cycle even if it has several components.

## 4. A final incompatible denominator

Fix \(A=A_k\), \(E=E_k=N_{A/M}\), and use (1) of DSE with \(R\)-coefficients, valid on the oriented covers. In \(H^8(A;R)\) write \(u\) for a generator pulled back from \(M\), restricting to a generator on each vertex. Let \(x\) be the degree-sixteen Thom image of \(B_i\) in \(A\). Then \(xu\) generates the degree-24 group. In \(H^*(A;R)\otimes K\) the only nonzero degrees are \(0,8,16,24\), by the same relative argument at the two vertices. Write \(u^2=kx\) with \(k\in2R\), by DSE.

Write \(p_2(E)=P u,\ p_2(TA)=P'u\). The mod-four identity and (2) of DSE give \(P\equiv2\bmod4\) for every face normal, since the first seven classes vanish. Restricting \(TA\) to a vertex splits off its tangent bundle and the other face normal there. Thus (3) gives \(P'\equiv2\bmod4\) and \(w_8(TA)=w_8(E)\). The tangent class \(w_{16}(TA)\) vanishes. For instance on the finite quotient \(A_{k,0}\) of dimension 25 the Wu classes of degree above twelve vanish. Pull the Wu formula back to \(A\), where degrees nine through twelve vanish and the only possible remaining contribution is an eighth square of a degree-eight class, zero by DSE. But \(w_{16}(E)\ne0\). All decomposables of degree 16 vanish modulo two by DSE. Thus the same universal calculation as in [K8+](period_K8.md) gives
\[
                      p_4(TA)-p_4(E)=Lx,\qquad L\equiv2\bmod4.
\]

Put \(V=E_{\mathbb C}-16,\ V'=(TA)_{\mathbb C}-25\) and \(Z=V(V'-V)\). With \(p_4(E)=F x\), Newton's identities give
\[
 \begin{aligned}
   \operatorname{ch}_4(V)&=-P u/6,\\
   \operatorname{ch}_8(V)&=(P^2 k/2-F)x/7!,\\
   \operatorname{ch}_8(V'-V)&=((P'^2-P^2)k/2-L)x/7!.
 \end{aligned}
\]
The integer \(F\) is even by reduction to \(w_8(E)^2=0\). Consequently the valuations of the displayed coefficients are respectively \(0,\ \ge-3,\ -3\). The coefficient of \(\operatorname{ch}_4(V'-V)\) has valuation at least one. Multiplication now gives
\[
               \operatorname{ch}_8(Z)=\frac{P(P'-P)k}{36} x,\qquad
                   v_2\big([xu]\operatorname{ch}_{12}(Z)\big)=-3, \tag{4}
\]
where \([xu]\) denotes the coefficient. The first displayed coefficient has valuation at least two.

On \(B_i\) each reduced factor has first Chern class zero and filtration at least four, so their product lies in filtration eight. This group is torsion-free and the product vanishes after inverting two by (2). Hence \(Z\) comes from the spin Gysin map of the opposite vertex \(B_j\), with input \(W\in\mathcal K^0(B_j)\), as in [K8+](period_K8.md). The normal is \(E_i|_{B_j}\). The rank of \(W\) is, up to sign, the coefficient of \(\operatorname{ch}_8(Z)\), thus divisible by four. The only remaining rational character of \(W\) is \(\operatorname{ch}_4(W)\), of valuation at least \(-1\) by Newton's identity \(-c_4/6\) after vanishing of lower rational cohomology. This bound also holds for the completed theory, by taking limits of the integral Chern polynomials on finite subcomplexes. In detail the Chern classes of completed elements are defined by continuity in the 2-adic topology on each finite complex, using truncated total Chern classes and the integral binomial coefficients of a 2-adic integer. Naturality gives the compatible classes on the limit.

The spin Thom character is the ordinary Thom class times \(\widehat A^{-1}\), up to the orientation sign, by the product of the factors \(2\sinh(z_i/2)/z_i\) for the formal curvature roots. See [the spin Thom calculation](https://nigel.higson.ca/uploads/1/2/1/4/121496570/2016_09_impan_lectures.pdf#page=75). Its degree-eight correction is \((3p_1^2+4p_2)/5760\), here \(p_2/1440\), with valuation at least \(-4\) since \(p_2\) is even. The rank term of \(W\) therefore contributes valuation at least \(-2\) to the final coefficient in degree 24. The contribution from \(\operatorname{ch}_4(W)\) has valuation at least \(-1\). This contradicts (4), proving the asserted infinite-dimensional homology.

Finally the universal cover of a finite CW space with infinite cyclic fundamental group has a finite free cellular complex over \(\mathbb F_2[t,t^{-1}]\). A finitely generated torsion module over this Laurent polynomial ring is finite-dimensional over \(\mathbb F_2\), and the ring is a principal ideal domain. The equivalence in the theorem follows. \(\square\)
