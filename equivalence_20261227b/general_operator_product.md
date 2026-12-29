# Strict dimension after adjoining independent homogeneous coordinates

The strict scalar obstruction can be amplified without any curvature, analyticity, spectral-width or simplicity assumption on the scalar factor. The main point is to compress the **row spans** to that factor before using the scalar proof. A one-factor theorem about the size of actual balls alone would not suffice.

## 1. Statement

Let \(X\) be an arbitrary closed connected smooth Riemannian manifold with a nonconstant real eigenfunction \(f\), and let \(Y\) be another such manifold with finitely many observed smooth functions. Use the product metric on \(X\times Y\), one prescribed positive time and stationary words of all lengths at strictly positive integer waits. It suffices to observe \(1,f(x)\) and the separate functions on \(Y\) in one common identification. No mixed product is required in the observed alphabet.

Take either one of the following \(Y\)-systems or a product of them with all individual letters available.

* A flat torus of dimension \(s\) with the real and imaginary parts of the phases at an integral basis of its dual lattice.
* A system with \(s\) algebraically independent observed functions and scalar heat layers \(H_j\) satisfying the hypotheses of [SF](singular_filter.md). Explicitly the reached space on \(Y\) is \(\bigoplus_{j\ge0}H_j\), \(H_0=\mathbb C1\), with multipliers \(b_j=e^{-Q_j}\), \(0=Q_0<Q_1<\cdots\). Every selected multiplication changes the index by at most one and the upward blocks jointly span the next level. The gaps \(g_j=Q_{j+1}-Q_j\) satisfy \(g_{j+q}-g_j\ge c>0\) eventually for a fixed positive integer \(q\). Use real letters and require that the algebraically independent functions have independent differentials somewhere. This includes the round spheres with the coordinate functions and the eigenmaps of SF1 of rank \(s\).

For a product let \(s\) be the sum of the indicated ranks. In particular the joint probe tuple on \(X\times Y\) has differential rank at least \(s+1\) somewhere.

**Theorem OP.** In every reversible countably atomic comparison of these records with common bounded representatives, the uniform bound
\[
               |B_R(x)|\le C(1+R)^{s+1}
                         \qquad(x\text{ arbitrary},\ R\ge1)       \tag{P1}
\]
is impossible. In particular every separated Euclidean realization with bounded jumps has \(n\ge s+2\). The same conclusion holds if the indicated product system is a reducing measured subrepresentation of the source and its separate words are observed. Neither a common physical space nor matching points on the two models are assumed.

One consequence in dimension four is that observing a single positive-energy eigenfunction of an arbitrary closed surface and the coordinates on a round two-sphere requires \(n\ge4\) at differential rank three. If the scalar words alone reach the full \(L^2\) of that surface then no additional regularity of this reached space is required. Extra observations do not invalidate the obstruction.

## 2. Tensor factors and a uniform support bound in the regular factors

Restrict to the stated alphabet, and write \(\mathcal H_X,\mathcal H_Y\) for its separate reached spaces. The joint smooth reached representation is their Hilbert tensor product. The tensor product contains the reached space by invariance under the letters and the heat. Conversely words on \(X\) from the unit give all the scalar half words tensored with \(1\). Applying any fixed word of length \(k\) on \(Y\) to this family gives the \(Y\) word from \(1\) tensored with the image of the scalar family under \(K_X^k\). This image has dense span by heat injectivity on the reducing space \(\mathcal H_X\). Iterating gives the product assertion also for several factors.

Take the isometry derived from positive-gap words and the rows \(h_x=U^*(\mathbf1_x/\pi_x)\). Multiplication by an observed function after one heat step acts on a row within its one-neighborhood by the adjoint identity. All rows have constant coefficient one. We may work on a single connected component after restricting the atomic law to that component, as follows by the component averaging argument in [Theorem LS](line.tex). A finite component is impossible by the infinite-dimensional reached space. Under (P1) every ball is finite.

We claim that, for each regular factor separately, the number of its spectral labels in any row is bounded by one fixed integer. The labels are individual frequencies on a torus and entire layer indices for SF. Other factors are regarded as vector-valued coefficients. Here are details of the transfer.

For a torus apply the fixed-length formula (21) of [D, Section 8](../dimensions_20261227/duality_max.md). If the row has \(k\) frequencies separated by more than \(4k\) in supremum norm, use the zero-endpoint part of the formula to interpolate on the union of their radius-\(2k\) cubes. At cost \(O(k)\) one gets a separate vector for each selected frequency, nonzero there and zero at all other frequencies in the union. All terms have the same length. On the remaining factors they therefore act by one common injective heat power, so the same assertions hold for vector coefficients.

For an SF factor use the fixed-length monotone words of [SF](singular_filter.md). If \(k\) occupied indices \(p_i\ge5k+m_1\) are separated by more than \(4k\), for each one choose \(k\) successive descending blocks with nonzero product on its component. This is possible by the joint spanning of the upward blocks, hence joint injectivity of the downward blocks by adjointness, also after tensoring with the identity. The interpolation in SF leaves a nonzero component at \(p_i-k\) and no other component in the union of the radius-\(2k\) windows there. The interpolation cost is \(O(k)\) and its fixed total length acts by one injective heat power on the complementary factors.

In both cases follow each isolated vector by all length-\(k\) joint words, retaining only the stated letters and using the unit for padding. The complementary uncontrolled components cannot reach the radius-\(k\) windows around the isolated outputs. Projecting there leaves precisely the action on the corresponding nonzero component, in disjoint windows for the different choices. By [CG](../dimensions_20261227/curvature_growth.md) each such action has rank at least \(\binom{k+s+1}{s+1}\), since the joint letter list has \(s+1\) algebraically independent members by the differential rank. Thus
\[
                   |B_{C_1 k}(x)|\ge k\binom{k+s+1}{s+1}.
\]
Choose \(k\) sufficiently large but fixed to contradict (P1). Covering the support by the neighborhoods of a maximal separated set of fewer than \(k\) points, together with the finitely many excluded low SF indices, gives the claimed uniform bound. This argument needs no spectral control on \(X\).

## 3. A uniform-length operation retaining just the constant of one factor

We give the detail that makes it possible to descend to the scalar row spaces. On any row with at most \(T\) labels in a given factor there is a linear combination of words on that factor, of total length \(l\) common to all terms and all rows, sending its coefficient at label zero to one fixed nonzero vector \(w\) on that factor and killing all its other occupied labels. The complementary factors acquire \(K_{\rm rest}^l\). The coefficients of the combination may depend on the occupied labels.

On a torus write \(Q(p)\) for the positive quadratic form in the heat exponent and \(D\) for its polarized form. In two letters, shifting by a basis frequency \(e_i\) and back multiplies frequency \(p\) by
\[
                      e^{-2Q(p)-Q(e_i)}e^{-2D(p,e_i)} .
\]
Two unit letters supply just \(e^{-2Q(p)}\). For any nonzero \(p\) at least one of the last exponential variables differs from one. Multiply together at most \(T\) linear factors, one for each undesired label, normalized to vanish there and take value one at \(p=0\). Use unit pairs to pad to \(2T\). This retains the constant and gives \(w=1\).

On an SF factor choose a fixed integer \(l_0\ge2\) divisible by \(q\) so large that \(g_{i+l_0}>g_i\) for every \(i\ge0\). Indeed the eventual gap condition forces divergence on each residue class, so the finitely many earlier indices can be included. Choose \(l_0\) marked letters with nonzero all-ascending product from \(1\), by the spanning assumption. The fixed-length polynomial
\[
               \prod_{i=1}^{l_0}(z_i-1)
                  \prod_{i=1}^{l_0-1}(z_i z_{i+1}-1)
\]
of SF eliminates stays and immediate reversals, where \(z_i\) is the ratio of the two successive heat multipliers. It is nonzero on monotone paths. From any initial label \(p\) the ascending ratio from start to finish is \(b_{p+l_0}/b_p\). For \(p>0\) it is strictly smaller than \(b_{l_0}\) since
\[
           Q_{p+l_0}-Q_p-Q_{l_0}
                             =\sum_{i=0}^{p-1}(g_{i+l_0}-g_i)>0 .
\]
Descending ratios, when defined, exceed one. Interpolate in this start-to-finish ratio to retain only the ascending path from zero among all occupied starts, requiring degree at most \(2T\). The polynomial is implemented by putting \(2T\) additional heat waits at the beginning and moving the chosen number to the end for each monomial, along with the three prepared waits per marked letter of SF. The scalar multiplier of the selected path is fixed and nonzero, so choose the same nonzero output \(w\in H_{l_0}\) after normalizing. All words have length \(3l_0+2T\).

Apply these operations successively to each regular factor. The remaining heat powers preserve the other labels, and each already selected output is a heat eigenvector. Normalizing fixed nonzero scalars, the conclusion is that for some fixed \(l\) and nonzero \(w\in\mathcal H_Y\), for every \(x\),
\[
          K_X^l h_x^X\otimes w
                \in \operatorname{span}\{h_y:y\in B_l(x)\},
             \qquad h_x^X=(I\otimes\langle1,\cdot\rangle)h_x .   \tag{P2}
\]

## 4. Linear scalar row growth and the last merge

Let \(E_R^X(x)=\operatorname{span}\{h_y^X:y\in B_R(x)\}\). These are exactly the row spaces of the restricted scalar comparison, since scalar half words map to themselves tensored with \(1\). Applying (P2) on the entire ball and following by length-\(k\) words using only \(Y\) gives an inclusion
\[
     K_X^{l+k}E_R^X(x)\ \otimes\
       \operatorname{span}\{B_{i_k}^Y\cdots B_{i_1}^Y w\}
            \ \subset\ \operatorname{span}\{h_y:y\in B_{R+l+k}(x)\},
\]
where \(B_i^Y=M_{g_i}K_Y\), including the unit. The first factor has dimension \(\dim E_R^X(x)\) by injectivity. The second has dimension at least \(\binom{k+s}{s}\) by CG. Setting \(k=R\ge1\) yields
\[
                         \dim E_R^X(x)\le C_2(1+R)
                                  \quad\text{uniformly in }x.    \tag{P3}
\]

We need the following precise consequence of the scalar proof. A connected locally finite scalar comparison satisfying (P3) has one common finite \(T_*\) with
\[
                                1\in E_{T_*}^X(x)
                                       \quad\text{for all }x.   \tag{P4}
\]
Here the linear estimate concerns dimensions, although support balls may grow much faster. To check the use of the scalar proof in [the integrated article](line.tex), apply Theorem L through the analytic reduction, using \(\dim E_R^X(o)\le C_2(1+R)\) at the chosen center. The two initial finiteness estimates use only the dimension increments of these spaces. All local elliptic, quotient and continued-germ arguments use those estimates and the smooth record. The spectral-cut proof needs a sequence of bounded differences \(\dim E_{R+1}^X(o)-\dim E_{R-1}^X(o)\), automatic by summation of (P3). For the lone scalar, a constant-density circle carrying only this eigenfunction always reduces by reflection to an interval, so the circle exclusion in the reduction does not need a graph-volume bound.

The infinite-tail contradiction in [the closing argument](line_final.tex) uses only that all constructed vectors lie in \(E_{R_0+5^i l_0}^X(o)\), where the rank lower bound grows like \(9^i\). Thus every row has finite spectral support, and multiplication has nonzero extreme displacement at high levels as proved there. The left side in (LO12) can be replaced by \(\dim E_{s_0}^X(x)\) since every filtered word lies in that space. Choose its single length \(l'\) so large that \(\lfloor((l')^2+1)/2\rfloor>C_2(1+(2H_0+2)l')\), with \(H_0\) the fixed filter degree there. Estimate (P3) now forces a uniform count of occupied spectral labels. Interpolation in the scalar heat yields (P4). No dyadic merging has yet been used in this reasoning.

Combining (P4) with (P2) on the rows of that ball puts the same nonzero \(1\otimes w\) in the joint row span on \(B_{T_*+l}(x)\) at every center. Apply the uniform common-subspace obstruction [CA](../dimensions_20261227/curvature_general.md) at rank \(s+1\) and constant envelope. Equivalently each merger of dyadic cells around such centers loses dimension of order the cell radius to power \(s+1\) by CG applied to \(1\otimes w\). This contradicts (P1) and proves Theorem OP. \(\square\)

The argument is unchanged for extra observables in a larger cutoff, or if one pulls the separate records back by a smooth map preserving the relevant joint heat and multiplication operations. In the latter statement one needs precisely a reducing tensor representation on the measured subspace. No splitting of the microscopic transition is assumed. The case of an arbitrary irreducible immersed metric without such a regular factor is not covered here.
