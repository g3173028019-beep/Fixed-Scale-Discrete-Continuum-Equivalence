# A vector-field obstruction for the remaining equal triples

27 December 2026. This uses the actual topology of the identifications in [DST](singular_triangle.md). Let \(m\) be divisible by sixteen and let \(c=3m-D>4\) be a putative saving in the least smooth dimension for the triple \((m,m,m)\). Write
\[
       t=v_2(m)=4a+b,\qquad 0\le b\le3,\qquad
                          \rho(m)=8a+2^b .
\]
Thus \(\rho\) is the Hurwitz–Radon number.

**Theorem VF.** In addition to the bounds in [DSP](singular_period.md), every such saving satisfies
\[
           c+(c\bmod 2)\le \rho(m),\qquad
           D_{\min}\ge 3m-\min\{2^{t-1},\,2\lfloor\rho(m)/2\rfloor\}.
                                                               \tag{VF1}
\]
The improvement over the previous general numerical bound is strict for every \(32\mid m\). Combined with Section 4 and the quaternionic upper construction, the intervals for \(m=32,64,128,256\) are respectively \([88,92]\), \([181,188]\), \([369,380]\), \([752,764]\). At \(m=16\), the independent [K-theory obstruction K8+](period_K8.md) gives \([41,44]\).

More precisely on a simultaneous finite orientation cover **each** bundle \(E_{jk}\) in DST can have at most \(\rho(m)\) linearly independent sections. The same is true after any connected finite cover of its base. If \(c=\rho(m)\), the top Stiefel–Whitney number \(\langle w_{m-c}(E_{jk}),[B_j]\rangle\) is one modulo two, on every such cover. Each edge map must also detect the unstable tangent class of the sphere, as detailed in Section 3.

## 1. The two integer rows of an angular transition

We first explain the covers used in the argument. All the spheres have dimension \(m-1\ge2\). Hence the projections of \(C_{ij}\) and \(L_i\) onto \(B_i\) induce fundamental group isomorphisms. Take on each connected base the connected finite cover corresponding to the intersection of the kernels of all characters of its fundamental group into \(\mathbb Z/2\). The intersection has finite index by finite generation, is characteristic, and is carried to its counterpart by any isomorphism of groups. This cover orients the base and the two bundles. The resulting pullback covers of the sphere bundles and double sphere bundles are connected. Each edge diffeomorphism \(\psi_{ij}\) lifts, and its orthogonal vector bundle isomorphism pulls back to the corresponding cover. The resulting \(\Phi_{ij}\)'s still have the required form.

Their cyclic product is isotopic to a deck transformation on the cover of \(L_0\), by lifting the original isotopy. A deck transformation acts on an angular fiber as the identity in the original underlying vectors over the base downstairs. Thus on the two oriented top cohomology generators of the two sphere factors it acts diagonally by signs. This is sufficient below. More generally one may start with any connected finite cover at one vertex, transport its subgroup to the other vertices via the induced fundamental group isomorphisms, and orient further if necessary. The cyclic product induces an inner automorphism, so the last subgroup returns up to conjugacy and the last arrow lifts as well. Equivalently in the smooth realization use the isomorphisms on fundamental groups induced by all three \(B_i\to M\), from transversality off the complementary face of codimension \(m\). Lifting a connected finite cover of \(M\) lifts the whole triangle. For the section obstruction, there is also a direct argument for arbitrary covers at one vertex in Section 2.

Suppress the covering notation. Since \(\dim B_i=m-c<m-1\), restriction to one fiber is an isomorphism
\[
 H^{m-1}(C_{ij};\mathbb Z)\cong\mathbb Z,\qquad
 H^{m-1}(L_i;\mathbb Z)
      \cong H^{m-1}(S^{m-1}\times S^{m-1};\mathbb Z)\cong\mathbb Z^2 .
\]
For the first use the oriented sphere-bundle exact sequence with \(H^{m-1}(B_i)=H^m(B_i)=0\). For the second the two projected generators restrict to the factor generators. The sphere-bundle exact sequence over \(C_{ij}\) shows these exhaust the group, since the kernel of restriction to the other sphere is the image of \(H^{m-1}(C_{ij})\) and the extra generator maps to one by fiber integration.

Use indices cyclically and write \(u_i\) for the generator toward \(i+1\), \(v_i\) for the one toward \(i-1\). For \(j=i+1\),
\[
 \begin{pmatrix}\Phi_{ij}^*u_j\\ \Phi_{ij}^*v_j\end{pmatrix}
   = M_i\begin{pmatrix}u_i\\v_i\end{pmatrix},\qquad
       M_i=\begin{pmatrix}t_i&\sigma_i\\ \varepsilon_i&0\end{pmatrix},
                \qquad \sigma_i,\varepsilon_i\in\{1,-1\}.       \tag{VF2}
\]
Indeed \(v_j\) pulls back from \(\psi_{ij}\) on the first sphere bundle, giving \(\varepsilon_i u_i\), and restricted to a second sphere fiber the other map is an orthogonal transformation. The product \(M_2M_1M_0\) is diagonal by signs, and its lower right entry is \(\varepsilon_2 t_1\sigma_0\). Cyclically the same reasoning holds at every start vertex. For clarity, the original cyclic composite starting at another vertex is conjugate to the first composite, hence still isotopic to the identity downstairs. Its lift is isotopic to a deck transformation at that vertex. Consequently
\[
                                  |t_i|=1                        \tag{VF3}
\]
for every arrow. Reversing the cycle gives the same conclusion using the inverse bundle identifications.

## 2. Tangent fields from sections

Fix a point of \(B_i\) and let \(U\) and \(V\) be the Euclidean fibers of \(E_{ij}\) and \(E_{ik}\) there. For \(x\in S(U)\) put
\[
             h(x)=\pi_{ji}\psi_{ij}(x)\in B_j,\qquad
         T(x):V\longrightarrow(E_{jk})_{h(x)}
\]
using the given orthogonal bundle isomorphism. If \(s_1,\ldots,s_l\) are orthonormal sections of \(E_{jk}\), set
\[
              F_\alpha(x)=T(x)^{-1}s_\alpha(h(x))\in S(V).
\]
The maps \(F_\alpha\) are pointwise orthonormal. Each has degree \(\pm1\). To see this, pull the first row of (VF2) back further to the graph \(x\mapsto(x,F_\alpha(x))\) in the fixed vertex fiber. The \(u_j\)-coordinate after transition is exactly the section \(s_\alpha\) at \(h(x)\), so it factors through the lower-dimensional \(B_j\). Hence
\[
                        0=t_i+\sigma_i\deg F_\alpha .
\]
This argument also works for sections on **any** connected cover of \(B_j\). Lift \(h\) there, possible because \(S(U)\) is simply connected. The composition into \(S(E_{jk})\) factors through that cover, still of dimension below \(m-1\), and the same degree computation applies.

The first map is a homotopy equivalence. The remaining \(l-1\) fields give a frame in its pullback of \(TS(V)\). Pulling back by a homotopy inverse gives \(l-1\) independent tangent vector fields on \(S^{m-1}\). By [Adams, Theorem 1.1, *Vector Fields on Spheres*](https://www.math.ens.psl.eu/~benoist/refs/Adams.pdf#page=1), \(l\le\rho(m)\). Reversing the cycle covers the other three bundles.

Every rank-\(m\) bundle over an \((m-c)\)-dimensional closed manifold has \(c\) independent sections. Choose nonzero sections successively by transversality to the zero section while the remaining rank exceeds the base dimension, taking orthogonal complements. If \(c\) is odd, the remaining oriented bundle has odd rank \(r=m-c\) on an oriented closed \(r\)-manifold. Its Euler class is killed by two by the automorphism \(-I\) and hence vanishes in the torsion-free group \(H^r(B_j;\mathbb Z)\). Here \(r\ge m/2\) by DSP. An oriented rank-\(r\) bundle on an \(r\)-dimensional complex admits a section without zeros when its Euler class vanishes, by the sphere-bundle section obstruction on the top cells. Thus \(c+1\) sections exist in this case, proving the first inequality of (VF1). The second follows together with DSP, since the left side of the first is the least even integer at least \(c\). For \(t\ge5\), \(\rho(2^t)\) increases by at most four when \(t\) increases by one, starting at 10 for \(t=5\), whereas \(2^{t-1}\) starts at 16 and doubles.

If \(c=\rho(m)\), then \(c\) is even by (VF1). If the top Stiefel–Whitney number in the statement were zero, split off \(c-1\) sections and choose one further unit section in the remaining rank-\((r+1)\) bundle. The oriented rank-\(r\) complement has even Euler number by reduction modulo two. Changing the last section on a trivializing disk, relative to its boundary, can change this Euler number by any even integer. In detail one can choose an orthonormal trivialization in which the old section is constant there. A new section agreeing near the boundary is represented, after collapsing the boundary, by a sphere map of arbitrary degree. The difference of the two Euler numbers is up to sign the Euler number of the new complement glued to the old one over the oppositely oriented disk. This follows by counting zeros of generic sections agreeing and nonzero on the common boundary. The glued bundle is the pullback of \(TS^r\) by the chosen map, and has Euler number twice its degree because \(r\) is even. Thus one can make the Euler number zero, producing an extra section and contradicting the vector-field bound. This proves the stated parity restriction. In particular, if the orienting cover is nontrivial of even degree, the top number there is automatically even, and equality \(c=\rho(m)\) is impossible. The same applies if any vertex admits a connected double cover.

## 3. A homotopy restriction, also when the numerical bound does not improve

Fix any unit section \(s\) and let \(E'\) be its orthogonal complement in \(E_{jk}\). Via \(T\) one obtains
\[
                        h^*E'\cong F_1^* TS^{m-1}.
\]
As an unoriented bundle this is isomorphic to \(TS^{m-1}\), since a map of degree \(1\) or \(-1\) is homotopic to an orthogonal sphere diffeomorphism. The bundle is nontrivial by the vector-field bound for \(16\mid m\).

In fact on the oriented covers the classifying map of \(E'\) sends \([h]\) to the nonzero element of
\[
                    \pi_{m-1}(BSO(m-1))\cong\mathbb Z/2.
\]
Here is a verification of this group and its generator in the required range. By [real Bott periodicity for spheres](https://pi.math.cornell.edu/~hatcher/VBKT/VB.pdf#page=5), \(\widetilde{KO}(S^{m-1})=0\) since \(m-1\equiv7\bmod 8\). Rank \(m\) is in the stable range on this sphere, as follows from the exact sequences of \(SO(j)\to SO(j+1)\to S^j\) for \(j\ge m\). Thus \(\pi_{m-2}(SO(m))=0\). The boundary from \(\pi_{m-1}(S^{m-1})\) onto \(\pi_{m-2}(SO(m-1))\) sends the identity to the clutching class of the tangent bundle. Its double vanishes. Indeed the map
\[
                       x\longmapsto 2x_1x-e_1
\]
lifts to \(SO(m)\) by multiplying \(2xx^\top-I\) on the right by a fixed reflection fixing \(e_1\). Its degree is two, since the two preimages of \(e_1\) are regular with the same positive sign, using that the antipodal map of an odd sphere has degree one. The tangent class is nonzero, proving the assertion.

It follows that \(\pi_{m-1}(B_j)\) must admit a nonzero homomorphism to \(\mathbb Z/2\) taking the edge projection class \([h]\) to one. In particular this map cannot be null-homotopic or twice another class. The restriction applies in either orientation of each edge, including the unresolved \(m=16\) cases.

There is a further useful exclusion independent of cohomology operations. If the fundamental group of a vertex base is infinite, its universal cover is a connected noncompact manifold of dimension \(r=m-c\). The rank-\(r\) complement after removing \(c\) sections has vanishing Euler class on that cover because ordinary top cohomology of a connected oriented noncompact manifold is zero. Equivalently, by duality with locally finite homology, the latter degree corresponds to locally finite homology in degree zero, which vanishes on a connected noncompact manifold. Thus one obtains at least \(c+1\) sections, again excluding \(c=\rho(m)\). If the fundamental group is finite of even order, the universal cover is a finite even-degree cover and makes the top Stiefel–Whitney number vanish. Equality therefore requires finite fundamental groups of odd order at all the vertices.

## 4. A further obstruction using the stable normal bundle of a vertex

Assume on the chosen realization the minimal mod-two period \(q\) from [DSP](singular_period.md) equals \(m\). In particular \(m\) is a power of two. Write \(\alpha(r)\) for the number of ones in the binary expansion of \(r\). Then
\[
                        c+\alpha(m-c)\le\rho(m).                 \tag{VF4}
\]
This improves the interval at \(m=32\) to \([88,92]\). Indeed if \(c=9\) or 10 then \(q\ge2c>16\) forces \(q=32\). But \(\alpha(23)=4\) and \(\alpha(22)=3\), so the left side is 13 in either case, whereas \(\rho(32)=10\).

**Proof.** Put \(B=B_j,\ A=A_k\) and \(r=m-c=\dim B\). Form \(Y=B\cup_hD^m\) by taking the end map of the polar disk of one fiber at \(B_i\) within \(A\), as in [K8, Section 1](period_K8.md). Write \(x\in H^m(M;\mathbb F_2)\) for the common Thom class image of the faces. It pulls back to the top generator on \(Y\), since the disk meets \(B_i=A\cap A_j\) once transversely. Every positive-degree product of degree \(m\) on \(Y\) vanishes. All input classes lift from \(M\), by the gap on \(Y\) and the isomorphisms below degree \(m-1\) from \(M\) to \(B\). A nonzero product would therefore factor \(x\), contradicting [Kennard, Lemma 5](https://arxiv.org/pdf/1203.3808#page=3).

The rank-\(m\) bundle \(N_{A_i/M}\) restricts to \(E_{ji}\) at \(B\). Its classifying map extends to a stable bundle on the \(m\)-skeleton of \(M\) relative to \(A_i\), since the inclusion \(A_i\to M\) is \((2m-1)\)-connected. Equivalently use a CW approximation of the pair with no relative cells through dimension \(2m-1\), obtained by the usual relative CW construction from its vanishing relative homotopy groups. More directly, the map \(Y\to M\) can be deformed relative to \(B\) to land in \(A_i\): perturb the attaching disk off the complementary vertex of codimension \(2m\), then use the complementary retraction. Thus \(E_{ji}\) has an extension \(F\) over \(Y\) with \(w_m(F)=x|_Y\), by the normal Thom identity on \(A_i\).

On the other hand \(w_m(TA)=0\). In the Wu formula on \(A^{2m-c}\), the degree-\(m\) Wu class is zero by instability and duality since \(2m-c<2m\). All other terms are images of positive squares of lower classes. Restriction \(M\to A\) in cohomology is an isomorphism through degree \(m\). Thus any nonzero such term would make \(x\) an image of a positive square, impossible by [Kennard, Lemma 7](https://arxiv.org/pdf/1203.3808#page=4) and minimality.

On \(B\) one has \(TA|_B=TB\oplus E_{ji}\). The stable normal class of \(B\) consequently has an extension over \(Y\) represented stably by \(F-TA|_Y\), where the second term means pullback through \(Y\to A\). Its \(w_m\) is the nonzero top class by the product vanishing above. This conclusion holds for **any** stable extension. Two extensions differ by the image from \(\widetilde{KO}(S^m)\). Every bundle on \(S^m\) has zero \(w_m\) for \(16\mid m\). Indeed reduce to rank \(m\) by transversality. If its Euler number were odd, the clutching matrix evaluated at a unit vector would give an odd-degree map of \(S^{m-1}\) to itself with a lift to \(SO(m)\). Its pulled-back tangent bundle would be trivial. Section 3 shows instead that the clutching class of the tangent bundle has order two and remains nonzero under odd degree. This proves the asserted independence.

By [Cohen's immersion theorem, Theorem 31 in his account](https://math.stanford.edu/~ralph/proofs%20for%20CMSA%20book.pdf#page=30), the stable normal class of this closed \(r\)-manifold has a representative \(\nu\) of rank \(r-\alpha(r)\). Put \(\zeta=\nu\oplus\mathbb R^{m-1-r+\alpha(r)}\). Then \(h^*\zeta\) cannot be trivial. Otherwise \(\zeta\) would extend over the disk in rank \(m-1\), contradicting the nonzero \(w_m\) on every stable extension. By Section 3 this nontrivial rank-\((m-1)\) bundle on \(S^{m-1}\) must be its tangent bundle. Its displayed trivial summand gives at least \(c-1+\alpha(r)\) independent vector fields. This proves (VF4). \(\square\)

If \(m/q\) is even, another exclusion applies when \(c=\rho(m)\). Work on the oriented cover and take \(q\) there. Write \(m/q=2^a b\) with \(a\ge1,\ b\) odd. The class \(x=z^{m/q}\) is a \(2^a\)-th power. By Cartan, \(\mathrm{Sq}^{m-c}x\) vanishes unless \(2^a\mid c\). Even then it is the \(2^a\)-th power of a class in degree \(2bq-c/2^a\), zero by the periodic gap since \(0<c/2^a<c\). The normal Thom identity and the relative isomorphism from degree \(m\) therefore imply \(w_{m-c}(E_{jk})=0\), contrary to the top number required in Section 2. In particular \(m\) a power of two never admits \(c=\rho(m)\), by considering this case or (VF4) on the orienting cover.
