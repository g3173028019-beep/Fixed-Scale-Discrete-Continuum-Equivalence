# A product obstruction with just one controlled spectral decomposition

The main device here is that each row with a bounded number of occupied labels misses at least one member of a fixed list of widely separated scale intervals. On a missed interval, a low part of bounded dimension supplies independent vectors at every intermediate scale. This permits an arbitrary other factor, even when its own multiplier has no spectral bandwidth. It strengthens the product lower bound in [GS](general_slices_product.md) for normal homogeneous companions and also applies to the variable-curvature disks of [DK](singular_extension_disk.md).

## 1. The product estimate

Let \(X,Y\) be two independent compact probability models on their respective reached Hilbert spaces. Their positive heat steps \(K_X,K_Y\) are injective and fix simple constants. Use strictly positive-gap words at one fixed step for the product \(K_X\otimes K_Y\), with the unit and each factor's letters individually available. Only words in those letters are required. We assume a reversible atomic comparison with positive masses and bounded representatives. The proof applies also if the one-step adjoint row identities are obtained from absolute integrability as in GS.

For \(X\), suppose \(s\ge1\) observed functions are algebraically independent on a closed connected smooth source. In particular it suffices to have differential rank \(s\) at a point. The same argument works for coordinate probes on a weighted open domain with positive density and no boundary mass. For \(Y\), suppose \(p\ge1\) probes have the analogous independence property, and either

1. \(Y\) is a compact connected normal homogeneous model with a complete separating band and effective dimension \(p\), or
2. \(Y\) is a disk model of DK with the two coordinate letters, so \(p=2\), or
3. \(Y\) is the scalar Jacobi interval with its affine letter, so \(p=1\). More generally \(Y\) may have a polynomial degree decomposition as in [SF1](singular_filter.md), with the degree-space dimensions through \(j\) at most \(C(1+j)^p\), and with \(p\) algebraically independent letters in degree one.

All the conclusions require only the product data for the indicated probes, including when this record is a reducing sector of a larger smooth realization. There is no given decomposition of the microscopic sites.

**Theorem DP.** Put \(r=p+s\), \(V(k)=\sup_x |B_k(x)|\) for the support graph of the comparison. Then
\[
       \lim_{k\to\infty}\frac{V(k)}{k^r}=\infty,\qquad
       \sum_{j\ge0}\frac{2^{jr}}{V(2^j)}<\infty
                          \quad\text{if all } V(k)<\infty .       \tag{DP1}
\]
In particular an upper bound \(V(k)\le C(1+k)^r L(1+k)\), for \(L\ge1\) finite nondecreasing, implies \(\sum_j 1/L(2^j)<\infty\). Bounded jumps at positive Euclidean separation require \(n\ge p+s+1\).

For example one independent Jacobi coordinate accompanied by **any** nonconstant scalar eigenprobe on a closed connected smooth manifold requires \(n\ge3\). The other scalar need not be a polynomial coordinate, have a generic metric, or admit a finite support expansion under multiplication. The theorem does not assert that every such scalar has a finite-dimensional placement.

The hypotheses on \(X\) are used only through the [polynomial rank estimate CG](../dimensions_20261227/curvature_growth.md). For any nonzero \(v\) the exact-length \(k\) word span in \(M_fK_X\), including \(K_X\), has dimension at least \(\binom{k+s}{s}\). Likewise \(Y\) has the analogous estimate with \(p\), and the product with \(p+s\). On a smooth closed product this is CG directly, by independence of the two tuples on a product. For a disk or interval factor one may apply the same localization proof. A heat vector is analytic in the weighted-domain variable in its interior, with values in the other Hilbert space by the estimates in DK or the Jacobi expansion. In particular the product contains no nonzero heat vector killed by a nonzero polynomial in the two tuples. To see this, choose an open rectangle where the polynomial does not vanish. If the heat vector vanishes there, testing on functions supported on the smooth side of that rectangle gives analytic functions of the other variable vanishing on an open set. Thus it vanishes on the full domain above that smooth open set. Testing each domain eigenfunction then gives smooth heat vectors vanishing on a smooth open set, hence zero by the heat uniqueness proof of CG. For two coordinate domains ordinary almost-everywhere nonvanishing of a nonzero polynomial suffices. The polynomial shadow argument of CG gives exactly the stated ranks.

## 2. A general counting lemma for an uncontrolled partner

Suppose
\[
            L^2(Y)=\widehat\bigoplus_{\lambda\in\Lambda}H_\lambda,
                  \qquad |\lambda|\ge0 ,
\]
where each \(H_\lambda\) is finite-dimensional, reduces \(K_Y\), and \(K_Y\) is scalar on each \(H_\lambda\). The scalar assumption may be replaced by a choice of orthonormal heat eigenbasis within each \(H_\lambda\). The number of dimensions with \(|\lambda|\le t\) is at most \(C_Y(1+t)^p\), the unit belongs to a label of size zero, and all the selected \(Y\)-letters change size by at most a fixed \(b\ge1\).

The product reached space is the tensor product of the two reached spaces. It contains \(1\otimes1\), reduces the product heat and is invariant under each observed multiplication by heat injectivity. Acting first by the \(X\)-letters reaches \(\mathcal H_X\otimes1\) after closure. Induct on \(Y\)-words using the density of the range of \(K_X\) at each step to retain the entire first factor after closure. Conversely those two spaces are preserved by the respective operators. Hence if \(U\) is the product half-word isometry, the row \(h_x=U^*(\mathbf1_x/\pi_x)\) lies in the full tensor space and has constant coefficient one. Its \(Y\)-support is the set
\[
         \mathcal S_x=\{\lambda:(1\otimes\Pi_{H_\lambda})h_x\ne0\},
\]
where \(1\) in this operator denotes the identity on the other factor. Every word of cost at most \(j\) in \(M_fK\) applied to \(h_x\) belongs to the row span of \(B_j(x)\), by the one-step adjoint relations. If a ball is infinite there is already no finite Euclidean placement.

**Lemma DP2.** Assume all the counts \(V(k)\) are finite and \(|\mathcal S_x|\le T\) uniformly. Then the dyadic sum in (DP1) converges.

**Proof.** Write \(D(t)=\sum_{|\lambda|\le t}\dim H_\lambda\). Choose a small constant \(\epsilon>0\) so that for all sufficiently large \(k\)
\[
                       D(\epsilon k)\le\tfrac12\binom{k+p}{p}.
\]
For \(A\ge1\) consider any \(k\ge A\) large enough for this estimate. Suppose
\[
                   \mathcal S_x\cap\{\lambda:A<|\lambda|
                                             \le(2b+2)k\}=\varnothing .
                                                                 \tag{DP2}
\]
Split the row into its part of \(Y\)-size at most \(A\) and its part of size above \((2b+2)k\). The low part is nonzero by its constant coefficient. After any \(k\) words on \(Y\) only, the high part cannot enter the annulus
\[
                  \mathcal A_k=\{\lambda:\epsilon k<|\lambda|
                                                  \le(b+1)k\}.
\]
The low part stays below the upper annular bound. The common power \(K_X^k\) on the first factor keeps it nonzero and gives a first-factor coefficient span of dimension at most \(D(A)\) for the whole family of \(Y\)-words. Take a fixed partial inner product in \(X\) giving a nonzero \(Y\)-vector before applying those \(Y\)-words. Their images have dimension at least \(\binom{k+p}p\) by CG. Deleting all the low \(Y\)-coordinates of size \(\le\epsilon k\) loses at most \(D(\epsilon k)\) in this tested space. Thus the full vector-valued outputs projected to the annulus have dimension at least \(\frac12\binom{k+p}{p}\).

Order the scalar eigenbasis coordinates of the annulus. Project the resulting finite-dimensional span onto successive prefixes. Each prefix extension adds at most \(D(A)\) dimensions by the bounded first-factor span above. Consequently there are at least \(\binom{k+p}{p}/(2D(A))\) positions at which dimension increases. At each such position choose a combination with all previous coordinates zero in \(\mathcal H_X\) and that coordinate nonzero. This combination is obtained from actual words before annular projection. Now apply arbitrary \(k\) letters on \(X\) only. In the \(Y\) eigenbasis this multiplies each component by a nonzero heat scalar and never mixes coordinates. It preserves all preceding zeros and produces rank at least \(\binom{k+s}s\) in the chosen coordinate. The triangular vanishing proves independence across the chosen positions. Thus
\[
    \#\{y\in B_{2k}(x):\mathcal S_y\cap\mathcal A_k\ne\varnothing\}
                          \ge c_0 k^r/D(A)                       \tag{DP3}
\]
for a constant \(c_0>0\) independent of \(A,k,x\). The count follows since only those rows can contribute to the dimension of the annular projection. This step spends no simultaneous observation and never requires a projection on the atomic system.

Suppose \(\sum_{j}2^{jr}/V(2^j)\) diverges. Along arbitrarily large \(j\) we then have \(V(2^j)\le j^2 2^{jr}\). Work at dyadic \(k\). The sum of \(k^r/V(2k)\) still diverges by an index shift. Every \(Y\)-label belongs to at most a fixed number \(J\) of the annuli \(\mathcal A_k\), by their fixed ratio. Fix a number \(H>0\), to be chosen large. Starting with \(A_0=1\), choose \(T+1\) successive disjoint size intervals \((A_i,A_{i+1}]\). Once \(A_i\) is fixed, choose \(A_{i+1}\) sufficiently large that
\[
      \sum_{\substack{k\ {\rm dyadic},\ k\ge A_i,\ k\ {\rm sufficiently\ large}\\
                              (2b+2)k\le A_{i+1}}}
                      \frac{k^r}{V(2k)}\ \ge H D(A_i).
                                                                 \tag{DP4}
\]
The lower threshold on \(k\) in this formula is the fixed one for the bound on \(D(\epsilon k)\). Divergence permits this selection even when the \(A_i\) grow very rapidly. All chosen endpoints are now fixed independently of the later ball radius.

For any \(R\ge A_{T+1}\) and center \(o\), each \(x\in B_R(o)\) misses at least one of the \(T+1\) intervals because it has at most \(T\) occupied \(Y\)-labels. For at least \(|B_R(o)|/(T+1)\) centers a particular interval is missed. For every \(k\) in its sum (DP4), these centers satisfy (DP2). Count pairs from (DP3), observing that a fixed \(y\) can occur for at most \(V(2k)\) centers and lies in \(B_{2R}(o)\). Add over the selected \(k\)'s. Each \(y\) is charged at most \(J T\) times after the division by \(V(2k)\). Hence
\[
      \frac{|B_{2R}(o)|}{|B_R(o)|}
           \ \ge\ \frac{c_0}{(T+1)J T D(A_i)}
                           \sum_k \frac{k^r}{V(2k)}
           \ \ge\ \frac{c_0H}{(T+1)J T} .
\]
Choose \(H\) so the last bound exceeds \(2^{r+1}\). This holds at all sufficiently large dyadic radii, contradicting the arbitrarily large radii with \(V(2^j)\le j^2 2^{jr}\). This proves DP2. \(\square\)

## 3. Obtaining the uniform label count

We verify that if either conclusion of (DP1) were false, the uniform count of DP2 would hold. Failure of the first gives arbitrarily large \(R\) with \(V(R)\le C R^r\). Divergence of the second gives the corresponding subsequence with the extra factor \(j^2\) at \(R=2^j\). Unbounded label count is incompatible with either subsequence.

For a normal homogeneous companion use its full isotypic label \(\lambda\), with size the norm of its highest weight in a fixed Euclidean lattice metric. Normal heat is scalar on each whole block, and \(D(t)=O((1+t)^p)\) by Weyl counting and the quadratic Casimir bound. Tensoring by fixed letters has bounded displacement. The required separation argument is [GS, Section 3](general_slices_product.md), from [NH](../dimensions_20261227/duality_max_multiplicities.md). To state precisely the adaptation, if arbitrarily many labels occur in individual rows, for each \(k\) choose a row with \(k\) occupied shifted weights whose finite lattice-isometry orbits are mutually separated by more than a sufficiently large fixed multiple of \(k\). This is possible by finite lattice packing. The NH1 preparation by positive generators carries each to a regular center at displacement and cost \(O(k)\), separately for each center. All terms of a given preparation have the same length. The diagonal filters of NH2 then isolate a nonzero block on each tested window at cost \(O(k)\). Their terms also have a common length, so on lifting to the product the untouched \(X\)-factor advances by just one common injective heat power per operation. The matrix invertibility at the selected block is unaffected. For the initial preparation this can be checked by a partial inner product in \(X\) nonzero at the chosen occupied coordinate, and injectivity of the common power. Now append all words of length \(k\) in the joint letters, testing inside the smaller windows. The rank gain from CG is at least \(\binom{k+r}r\) on each window, giving \(V(C_1 k)\ge k\binom{k+r}r\) for every large \(k\), impossible on either subsequence. This part needs no bound on irreducible multiplicities independent of the label.

For a disk companion use the **total degree** as label. The angular energy need not be constant on that block, but each angular coordinate is a heat eigenvector. The alternating-path filters (D5)–(D6) of [DK](singular_extension_disk.md) have fixed length \(16k\), and (D4) gives displacement at most one. Their upward block is injective on a full degree, including all angular labels. Thus they apply after tensoring with the common \(K_X^{16k}\), and the same \(k\) disjoint-window tests using the product rank give \(V(17k)\ge k\binom{k+r}r\) under unbounded degree counts. Here \(D(t)=O((1+t)^2)\).

For the polynomial degree case use the common-length filters of [SF](singular_filter.md). In a nonzero vector-valued degree block, some downward marked block acts nontrivially by adjointing the spanning condition there and tensoring with the identity. Iterate it \(k\) times from a sufficiently high block. The fixed-length interpolation suppresses all other tested paths, including the opposite sign on that degree. The subsequent \(k\) letters give the same independent-window estimate. For a scalar Jacobi interval the degree dimensions are one and its positive off-diagonal recurrence supplies the spanning condition, with strictly quadratic energies. Thus its use requires no regularity of \(X\) beyond the stated rank test.

It follows that either failure supplies the uniform count. Divergence of the second sum is excluded by DP2. If the first failed, choose a dyadic radius between \(R/2\) and \(R\) on the successful subsequence. The corresponding terms of the second sum would be bounded below by a fixed positive constant, also impossible. This proves (DP1). For a prescribed envelope, \(\sum_j 1/L(1+2^j)\) diverges whenever \(\sum_j1/L(2^j)\) diverges by monotonicity and the shift by one. Packing on separated Euclidean sites gives \(V(k)=O((1+k)^n)\) for bounded jumps. This proves DP. \(\square\)

## 4. A rank-two record with a nonanalytic coordinate and minimum smooth dimension four

Here is a family in which one factor has no assumed spectral bandwidth. Start on \(S^2\) with the metric
\[
              ds^2+h(s)^2d\theta^2,\qquad
       0\le s\le\pi,\qquad h(s)=\sin s\,e^{b(s)} ,
\]
where \(b\) is a nonzero smooth bump compactly supported in \((0,\pi)\). Let \(F\) be the first nonconstant eigenfunction in the rotation-invariant sector and \(\lambda>0\) its energy. This sector is reducing by averaging the rotations. Its equation is \(-(h F')'=\lambda h F\) and its eigenfunctions extend evenly at the poles. Endpoint value zero would give the zero solution by the integrated equation and \(h(s)\asymp s\) near a pole, as in [RQ](review_lead_line.md). Consequently the radial eigenvalues are simple. Interior zeros are simple by the ordinary equation. The first nonconstant \(F\) has exactly two nodal intervals. If it had more, a mean-zero combination of restrictions to two such intervals, extended by zero, would attain its Rayleigh minimum in this sector while vanishing on an open interval. This contradicts ordinary uniqueness. Thus \(hF'\) varies with one strict sign of its derivative before the zero and the opposite sign afterwards, vanishing at the two endpoints. In particular \(F'\ne0\) throughout the interior.

The function \(F\) cannot be real analytic on the entire interior. Otherwise
\[
                        h'/h=-(\lambda F+F'')/F'
\]
would be analytic there, making \(b\) analytic and hence zero. Write \(|dF|^2=q(F)\). The coefficient \(q\) is smooth up to both endpoints with simple zeros. Indeed \(F''=-\lambda F/2\) at either pole by evenness and the equation, so \(F\) is smoothly invertible as a function of squared inward distance and the derivative square has a simple zero in that variable. The coefficient \(q\) cannot be analytic on the full interior of its value interval either, since the first-order equation with fixed sign and nonzero smooth square root would then make \(F\) analytic there.

On a second round \(S^2\), scale the metric so that \(G=\cos t\), \(0\le t\le\pi\), has energy \(\lambda\). In the product on \(S^2\times S^2\), the two-coordinate algebra has the product of the preceding radial law and the affine Jacobi interval with uniform \(G\)-measure. The angular fibers on the regular interior are connected two-tori, with conditional gap uniformly positive because both radii are bounded above. Use the metric perturbation proof of [DS3](singular_smooth.md) on the open product rectangle to raise the complementary spectrum strictly above \(\lambda\). The subspace of functions of \(F,G\) still reduces the Laplacian, since its product eigenbasis is preserved by the unchanged volume and the gradients of all basic functions. The result is a closed smooth four-manifold with the full first band spanned by \(1,F,G\). The starting individual first eigenfunctions needed only to be first in their respective radial sectors. No extra angular eigenfunctions enter the final cutoff.

Every smooth realization of the same words satisfies the two scalar gradient identities and the mixed gradient identity
\[
          |dF|^2=q(F),\qquad |dG|^2=(\lambda/2)(1-G^2),\qquad
                             \langle dF,dG\rangle=0.
\]
These follow by transport of polynomial products and their Laplacians, together with continuous functional calculus for \(q\), using heat injectivity. All corners of the product range are attained by compactness and full support. At any corner the Hessians are nonzero scalar multiples of orthogonal projections, each of rank two by the same scalar trace calculation as [Theorem I](../dimensions_20261227/intrinsic_scalar.md). Differentiating the mixed equation twice gives zero anticommutator and hence orthogonal images. Thus every smooth dimension is at least four, with equality attained above.

The unrestricted factor in DP may be taken to be the first surface, even though \(F\) was selected within its rotation-invariant sector. It is an actual eigenfunction on that surface. The companion is the one-dimensional Jacobi interval for \(G\). Hence any exact separated microscopic realization requires \(n\ge3\), with the stronger dyadic obstruction (DP1). No upper bound for these arbitrary bump profiles follows here. This family illustrates why one controlled spectral decomposition can suffice even when the joint record is not covered by the polynomial disk construction.
