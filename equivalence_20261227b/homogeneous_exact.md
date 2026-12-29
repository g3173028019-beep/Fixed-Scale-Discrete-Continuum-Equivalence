# Exact reversibility on restricted highest-weight faces

The [one-sided construction](homogeneous.md) gives a dimension-sized array without preserving high Hilbert norms. Here we obtain orthogonal arrays by restricting branching to the faces of the dominant cone that actually occur. This test permits growing multiplicities.

**Main examples.** On each compact space below take the simply connected presentation, the normal metric and any nonconstant complete finite cutoff. At one prescribed positive heat step, all word lengths and strictly positive integer gaps, the least separated Euclidean dimension with bounded jumps is as follows.

| Space | Real dimension | Least Euclidean dimension |
|---|---:|---:|
| \(F_4/\operatorname{Spin}(9)\), Cayley plane | 16 | 17 |
| \(F_4/\operatorname{Spin}(8)\), octonionic flag | 24 | 25 |
| \(E_6/F_4\), compact type E IV | 26 | 27 |
| \(Sp(4)/(Sp(2)\times Sp(2))\), quaternionic two-plane Grassmannian | 16 | 17 |

The flag has unbounded invariant-vector multiplicities. The [symplectic extension](homogeneous_exact_symplectic.md) also treats coupled products with arbitrarily many factors of unbounded symplectic rank.

All upper constructions are reversible positive semidefinite stochastic steps with exact band completeness and stationary records. They work on the full lattice \(a\mathbb Z^n\), \(a>0,\ n\ge d+1\), including all nearest-neighbor pairs. For a simultaneous uniform support-ball bound \(C(1+R)^d L(1+R)\) with finite nondecreasing \(L\ge1\), the additional necessary and sufficient condition is
\[
                              \sum_{j\ge0}1/L(2^j)<\infty .
\]
In that alternative the minimal full lattice suffices without requiring all nearest-neighbor pairs. We use [NH](../dimensions_20261227/duality_max_multiplicities.md) for necessity and [SF](../dimensions_20261227/duality_max_frame.md) for the spatial construction. No point matching is prescribed.

## 1. Detecting a face by counting

For a compact connected semisimple group \(G\), a closed \(H\) and the normal metric on \(X=G/H\), say that \(\lambda\) occurs if \(M_\lambda=V_\lambda^H\ne0\). The support of a dominant weight means the indices of its nonzero fundamental coefficients. Put
\[
   a(I)=\#\{\alpha>0:\operatorname{supp}(\alpha)\cap I\ne\varnothing\}
\]
using simple-root coordinates for the positive roots.

**Lemma HF1.** If \(t\) linearly independent occurring weights have combined support \(I\), then \(\dim X\ge t+a(I)\). If one of them has \(\dim M_\lambda\ge2\), then \(\dim X\ge t+a(I)+1\).

**Proof.** For a unit highest vector \(v_\lambda\), the analytic coefficients \(g\mapsto\langle v_\lambda,\pi_\lambda(g)u\rangle\) distinguish the vectors \(u\in M_\lambda\). Products belong to the corresponding spaces for sums of weights by the Cartan component. Nonzero products stay nonzero by analyticity and connectedness. Choose every integer coefficient in a combination of the fixed weights between \(K\) and \(2K\). This gives at least \(K^t\) distinct occurring weights. Weyl's dimension product has \(a(I)\) factors bounded below by a positive multiple of \(K\) and the remaining factors equal to one. Indeed the support of a positive coroot in simple coroots is that of its root. All these blocks have energies \(O(K^2)\) by the Casimir formula, giving the bound by Weyl counting.

If one selected weight occurs twice, take independent coefficients \(f,g\) there. The \(k+1\) functions \(f^j g^{k-j}\), \(0\le j\le k\), are independent for each \(k\). A nonzero homogeneous polynomial relation factors over \(\mathbb C\) into linear factors, contradicting analytic nonvanishing and independence. Multiplication by the other selected nonzero coefficients preserves independence. Thus the contributing multiplicities are at least \(K+1\). \(\square\)

Equality in either bound forces every occurring weight into the span of the list and hence into its coordinate face. In the first equality case all multiplicities are one: a nonzero weight of higher multiplicity could replace an element of the independent list without changing the span or combined support.

## 2. Orthogonal branching on the restricted face

Let \(K\subset G\) be connected compact. Fix compact choices of Cartans and positive systems. Put
\[
 \mathfrak p_I^-=\mathfrak b_G^-\ +\
   \sum_{\alpha>0,\ \operatorname{supp}(\alpha)\cap I=\varnothing}
                         \mathfrak g_\alpha .
\]
Use a positive Borel \(\mathfrak b_K^+\) of the subgroup. The test is
\[
      \operatorname{codim}_{\mathfrak g_{\mathbb C}}
         (\mathfrak p_I^-+\operatorname{Ad}_x\mathfrak b_K^+)
                                  \le 1
                         \quad\text{for some }x\in G.             \tag{HF1}
\]
This is a tangent calculation on a partial flag. Codimension zero is the familiar open-Borel-orbit mechanism for multiplicity-free restrictions. For context see [Avdeev and Petukhov on spherical actions and branching](https://arxiv.org/abs/1711.09801).

**Lemma HF2.** Under (HF1), on all \(V_\lambda\) supported on \(I\) the restriction to \(K\) can be resolved into orthogonal copies by the lower highest weight \(\mu\) and at most one additional nonnegative integer \(j\). The actual triples \((\lambda,\mu,j)\) add. For any fixed \(V_\nu\), a nonzero component of an intertwiner \(V_\nu\otimes V_\lambda\to V_{\lambda'}\) between specified copies changes \(\mu,j\) by bounded amounts independent of \(\lambda,\lambda'\) and the intertwiner. The labels are used where defined. No additional coordinate is needed in codimension zero.

**Proof.** For \(i\in\operatorname{Hom}_K(W_\mu,V_\lambda)\) use
\[
            F_i(g)=\langle v_\lambda,\pi_\lambda(g)i(w_\mu)\rangle ,
\]
with highest vectors \(v_\lambda,w_\mu\). This map is injective since the orbit of \(v_\lambda\) spans and \(w_\mu\) is cyclic for \(K\). Infinitesimal left multiplication by \(\mathfrak p_I^-\) acts on \(F_i\) by scalars. For the extra positive root spaces this uses \(\langle\lambda,\alpha^\vee\rangle=0\), so their adjoint lowerings kill \(v_\lambda\). Infinitesimal right multiplication by \(\mathfrak b_K^+\) acts by scalars as well. The tangent span at \(x\), in right trivialization, is the sum in (HF1).

Filter by vanishing order at \(x\), taking Hilbert–Schmidt orthogonal differences of successive subspaces. For order at least \(j\), the degree-\(j\) Taylor form vanishes on insertion of any vector of that tangent span. Differentiate the scalar first-order equations \(j-1\) times. All terms involving lower derivatives vanish. Order zero has a scalar value. The nonzero orthogonal differences are consequently lines, and in codimension zero only order zero is possible. The filtration ends by analyticity and finite dimension. Hilbert–Schmidt orthogonality of the lines gives orthogonal representation copies by Schur's lemma. Products of nonzero \(F_i\)'s are nonzero functions of the same kind at the sum labels, by projecting to the top component on the left and using the top inclusion on the right. The leading Taylor forms multiply without cancellation, giving additivity.

Here is a direct displacement proof, extending [TR](../dimensions_20261227/duality_max_transverse.md) and [SB](../dimensions_20261227/duality_max_strong_branching.md). Take chosen isometric copies \(i_1,i_2,i_3\) at the fixed, input and output weights. For a \(G\)-intertwiner \(T\) with \(S=i_3^*T(i_1\otimes i_2)\ne0\), the map
\[
                          i'=T(i_1\otimes i_2)S^*
\]
is a \(K\)-intertwiner with nonzero inner product \(\operatorname{Tr}(SS^*)\) against \(i_3\). In \(F_{i'}\), moving \(T\) to the highest slot gives \(T^*v_{\lambda'}\), while the other slot uses \(S^*w_{\mu'}\). In these two tensors the second factors have bounded depth below the respective highest weights \(\lambda,\mu\). Indeed the difference of output and input weights belongs to a finite list under tensoring by a fixed representation, for both groups, as in [L, Section 2](../dimensions_20261227/duality_max_groups.md). Subtracting any weight of the fixed factor still gives a bounded difference. Every vector at the resulting bounded root height comes from a bounded number of simple lowerings, in linear combinations. Thus the coefficient with both variable slots replaced is obtained by left \(G\)- and right \(K\)-derivatives of \(F_{i_2}\) of bounded total order. Fixed-factor coefficients are analytic. It follows that \(\operatorname{ord}_x F_{i'}\ge j_2-C_\nu\). The nonzero inner product gives \(j_3\ge j_2-C_\nu\). The reverse bound follows by inserting the dual of the fixed factor into the contraction of \(T^*\). Its component between copies \(i_3,i_2\) is nonzero as the corresponding contraction of \(S^*\). This proves the displacement assertion.

For a size estimate choose local product coordinates at \(x\) using exponentials of a basis of circle generators of the compact algebra, each of period \(2\pi\). Such elements span since every Lie element belongs to a compact torus algebra. In these coordinates \(F_i\) is a trigonometric polynomial of degree \(O(1+\|\lambda\|)\) in each variable, by the bound on weights of a compact irreducible. Multiplying by a monomial in the exponentials gives an ordinary polynomial of total degree \(O(1+\|\lambda\|)\). The exponential coordinates have invertible differential locally, so the vanishing order is no larger than this degree. \(\square\)

### From branching to the lattice

Apply HF2 successively on either side of a normalized coefficient in \(\overline V_\lambda\otimes V_\lambda^H\). On the left finish at torus lines, using the same chain in \(V_\lambda\) before conjugation. On the right a one-dimensional fixed space needs no resolution, or one can branch to the stabilizer and retain the trivial terminal type. The classical steps for spin and unitary groups are [L, Section 7](../dimensions_20261227/duality_max_groups.md). The actual arrays of all weight and order labels add because the successive restrictions admit the sums separately, with common parent rows. In a product of two matrix entries the output decomposes via a sum over intertwiners as in [FO, (6)](../dimensions_20261227/duality_max_fock.md). A nonzero coefficient between specified lines requires one term with nonzero components on both sides. Restrict each intertwiner to the chosen lower copies successively. This proves bounded displacement under every fixed finite observed set by HF2 and the ordinary tensor estimate.

If the integer span of arrays has rank \(s\), choose \(s\) independent actual arrays. Their nonnegative linear combinations of total degree at most \(K\) give \(\binom{K+s}{s}\) different orthogonal lines with energies \(O((1+K)^2)\). Hence \(s\le \dim X\). Conversely the size estimate of HF2 and the linear weight bounds at each restriction put every coordinate at most \(O(1+\|\lambda\|)\). The reverse inequality on the rank follows by Weyl counting. Use a lattice basis of the span. Coordinates still have bounded displacement, and size comparable to \(1+\sqrt{E_\lambda}\) up to additive constants since the top weight was retained. Fold signed coordinates by absolute value, keeping their uniformly finite multiplicities. Splitting real and imaginary coordinates gives the commuting self-adjoint extension in SF, with the real \(L^2\) space embedded isometrically. This avoids needing a conjugation rule for the order flags. It also allows normalized pullback from any same-dimensional finite quotient equipped with the compatible heat action, by SF, Section 7. The high blocks in this argument have the exact inner products.

## 3. The exceptional group \(F_4\)

Use the root realization in \(\mathbb R^4\) with roots
\[
        \pm e_i,\quad \pm e_i\pm e_j\ (i<j),\quad
                       (\pm e_1\pm e_2\pm e_3\pm e_4)/2 ,
\]
and simple roots \(e_2-e_3,e_3-e_4,e_4,(e_1-e_2-e_3-e_4)/2\). The first two sets are the \(B_4\) subsystem for \(K=\operatorname{Spin}(9)\). The long roots alone give \(D_4\) for \(H=\operatorname{Spin}(8)\). Here \(\omega_4=e_1,\ \omega_3=(3e_1+e_2+e_3+e_4)/2\). The occurrence of \(\omega_4\) for the Cayley plane follows from [Gindikin and Goodman, Case 5, pp. 18–20](https://sites.math.rutgers.edu/~goodman/pub/rest_root_abridged.pdf#page=18). Passing from the complexified stabilizer to the compact connected form preserves fixed spaces by complexifying the infinitesimal action. For \(I=\{4\}\), the number of active roots is \(24-9=15\), so HF1 with \(t=1\) is saturated in dimension 16. This proves multiplicity one and the stated top face for this space.

### Two invariants and another occurring weight on the flag

The representation \(V_{\omega_4}\) has dimension 26. Its weights contain the 24 short roots, the Weyl orbit of \(e_1\). Its two remaining weights are zero, since another nonzero orbit would span the irreducible four-dimensional weight space and have at least four members. The long-root generators annihilate this zero space because no long root is a weight. Thus \(\dim V_{\omega_4}^{H}=2\).

For completeness,
\[
                 \Lambda^2 V_{\omega_4}=\mathfrak f_{4,\mathbb C}
                                              \oplus V_{\omega_3}.
\]
The top vector wedged with its simple lowering at node four is highest of weight \(2\omega_4-\alpha_4=\omega_3\). The representation \(V_{\omega_4}\) is self-dual since its Weyl group contains \(-I\). It is of real type: a quaternionic structure would act on its one-dimensional \(K\)-fixed space, impossible for an antilinear operator squaring to \(-I\). Thus the infinitesimal orthogonal representation of the simple algebra gives the adjoint summand. The dimensions \(52+273=\binom{26}2\) exhaust the exterior square. The dimensions 26 and 273 can be checked directly as \(\prod_{\alpha>0}\langle \rho+\omega_i,\alpha\rangle/\langle\rho,\alpha\rangle\), \(i=4,3\), with \(\rho=(11,5,3,1)/2\) and the displayed roots. The adjoint contains no \(H\)-fixed line, since centralizing the common maximal torus puts a vector in the Cartan, then centralizing all the long roots forces zero. The wedge of the two invariant vectors therefore gives a nonzero \(H\)-invariant in \(V_{\omega_3}\).

For \(I=\{3,4\}\) the active root count is \(24-3=21\). Thus \(2+21+1=24=\dim F_4/H\) saturates the second bound of HF1. Only the indicated face can occur. The multiplicity at \(k\omega_4\) is at least \(k+1\).

### The partial flag calculation

We give a reusable verification method for (HF1). Modulo \(\mathfrak p_I^-\) use the positive active roots as coordinates. The positive active roots already in \(K\) give independent columns at \(x=1\). For the remaining columns take \(x=\exp(tX)\) in the compact group and use the first derivatives \([X,Y]\) of columns \(Y\in\mathfrak b_K^+\cap\mathfrak p_I^-\), projected to the missing roots. If their rank is \(r'\), a minor using these columns and the original pivots has a nonzero coefficient at order \(t^{r'}\). Thus some fixed group element gives at least that total rank. A complex root component in \(X\) is accompanied by its compact conjugate. Nonzero sums of roots give nonzero brackets whenever the sum is a root. No limiting metric or step is involved.

For either indicated face the missing roots are the eight half-roots with positive \(e_1\) coefficient. Label them by the three remaining signs. The negative half-root components in \(X\) cannot contribute to a missing row when the test columns have zero \(e_1\)-coefficient.

* For \(I=\{4\}\) use the two positive half-root components \(---,+++\) in \(X\), each with nonzero coefficient. Cartan columns span those two rows since the roots are independent. The six columns \(e_i,\ e_i+e_j\) for \(2\le i<j\le4\), using all three individual \(e_i\), reach the other six rows, by changing one or two of the minus signs. This gives full rank. The multiplicity-free restriction here is also contained in [Avdeev and Petukhov, Table 3, case 6.1](https://arxiv.org/pdf/1711.09801#page=20).
* For \(I=\{3,4\}\) take \(---,+++,--+,-++\). These four roots are independent, giving four Cartan pivots. The columns \(e_2-e_3,e_3-e_4,e_2-e_4\) belong to the overlapping \(A_2\). Their projections outside the four pivots are respectively supported on \(\{+-+\},\{-+-\},\{+--,++-\}\), with nonzero entries. Thus seven of the eight missing directions are independent. The codimension is one, since the active quotient has dimension 21 and the \(B_4\) Borel dimension 20.

For the Cayley plane this resolves the left factor. The right line is already unique. For the flag use the second calculation on both sides, continuing the right chain through \(\operatorname{Spin}(8)\) and retaining exactly its trivial type, and the left chain down to torus weight lines. This gives the upper bounds by Section 2, including the growing multiplicities.

The flag has full effective dimension at every nonconstant complete cutoff. Its lowest nonzero type is \(\omega_4\), since the Casimir \( \langle\lambda,\lambda+2\rho\rangle\) on the permitted face is minimized there by the displayed coordinates. The stabilizer of its evaluation fixes the entire two-dimensional \(H\)-fixed space pointwise. As an \(H\)-module the complementary algebra consists of three inequivalent eight-dimensional modules: the roots \(\pm e_i\), and the two parity classes of the half-roots. They are irreducible by the transitive long-root Weyl action on each list of eight distinct weights, and have disjoint weight sets. Each together with the algebra of \(H\) gives a conjugate of the algebra of \(K\), since the full Weyl group preserves the long-root subsystem and acts transitively on short roots. None of those larger subgroups fixes both vectors. Consequently the evaluation stabilizer has Lie algebra exactly that of \(H\). Any remaining finite identification leaves the effective dimension 24 unchanged.

## 4. The 26-dimensional symmetric space \(E_6/F_4\)

Use the simply laced diagram with edges \(13,24,34,45,56\), denoting simple-root tuples by six digits. The two endpoint weights \(\omega_1,\omega_6\) occur by [Gindikin and Goodman, Type E IV, p. 45](https://sites.math.rutgers.edu/~goodman/pub/rest_root_abridged.pdf#page=45). Here \(I=\{1,6\}\) has complementary subsystem \(D_4\), so \(a(I)=36-12=24\). Thus \(2+24=26\) in HF1 proves the face restriction and multiplicity one.

Take \(K\) the full-rank Levi with node 1 omitted, locally \(\operatorname{Spin}(10)\times U(1)\). This is a branching subgroup on the left, distinct from the right stabilizer. The identity pivots supply \(20-12=8\) directions. The sixteen missing roots, numbered from zero in the following row order, are
\[
\begin{array}{rrrr}
100000&101000&101100&101110\\
111100&101111&111110&111111\\
111210&111211&112210&111221\\
112211&112221&112321&122321 .
\end{array}
\]
These are the positive roots with first coefficient one. They can be verified by the simple reflection rule replacing entry \(d_i\) by \(\sum_{j\sim i}d_j-d_i\). Alternatively each has squared norm two in the diagram form. For the latter verification a nonnegative integral vector of squared norm two which is not simple has some positive simple pairing, necessarily one by strict Cauchy–Schwarz. The corresponding reflection decreases its height, proving by induction it is a root. The count \(36-20=16\) exhausts the missing roots.

Use for \(X\) positive components at rows \(0,3,4,5,15\) and their compact conjugates. The indicated five roots have determinant one on columns \(1,2,3,4,6\), so the Cartan supplies all five rows. In the following table the first line in each pair gives a positive \(D_4\) column and the second its projection support among the sixteen rows. Only positive components of \(X\) can reach a first coordinate of one. Column supports follow by adding each of the five roots, with every displayed component nonzero.
\[
 \begin{array}{c|ccccc}
    \beta&000010&001000&010000&000110&001100\\
    \text{rows}&6&1&6,7&8&2\\ \hline
    \beta&010100&001110&010110&011100&011110\\
    \text{rows}&8,9&3,10&11&4,10,12&6,13\\ \hline
    \beta&011210&&&&\\
    \text{rows}&8,14&&&&
 \end{array}
\]
In this order each column adds a new pivot after the previous ones are removed. Hence (HF1) has codimension zero. The left chain now continues by the ordinary spin chain and the torus character, allowing the finite central descent restriction on weights. The right space is already a line. This proves the upper bound.

## 5. The quaternionic two-plane Grassmannian in rank four

Use \(G=Sp(4)\) acting on its complex eight-dimensional defining module \(V\), and \(H=Sp(2)\times Sp(2)\) preserving the two symplectic blocks. The types \(\omega_2,\omega_4\) occur. In fact \(\Lambda^2 V\) contains the two invariant bivectors from the blocks, and \(\Lambda^4 V\) contains their two exterior squares and mixed product. The decompositions are
\[
        \Lambda^2 V=\mathbf1\oplus V_{\omega_2},\qquad
        \Lambda^4 V=\mathbf1\oplus V_{\omega_2}\oplus V_{\omega_4}.
\]
To see them, the wedges of the initial two and four isotropic basis vectors are highest of their respective fundamental weights. The invariant bivector gives the scalar, and wedging by that bivector maps the degree-two highest vector to a nonzero degree-four vector. Weyl's product gives dimensions 27 and 42, exhausting the two exterior spaces. The degree-two fixed space has exactly two dimensions by the block decomposition and Schur's lemma, so both fundamental types occur. For \(I=\{2,4\}\), the complementary roots form \(A_1+A_1\), and \(2+16-2=16=\dim X\). Thus HF1 again gives the restriction and multiplicity one.

Use \(C_4\) positive roots \(e_i\pm e_j\) for \(i<j\), and \(2e_i\), with last simple root \(2e_4\). Branch to \(Sp(1)\times Sp(3)\) by separating the first index. Of the six absent roots \(e_1\pm e_j\), one, \(e_1-e_2\), is already in \(\mathfrak p_I^-\). Take \(X\) with four independent positive components
\[
                  e_1+e_2,\quad e_1+e_3,\quad e_1-e_3,\quad e_1+e_4
\]
and their compact conjugates. These give four Cartan pivots. The common column \(e_3-e_4\) reaches the final root \(e_1-e_4\) from \(e_1-e_3\), nontrivially. Thus (HF1) has codimension zero. Complete the \(Sp(3)\) chain by [SB, Section 3](../dimensions_20261227/duality_max_strong_branching.md), and the \(Sp(1)\) chain by its weight lines.

## 6. Completeness, quotients and scope

For all three symmetric spaces in the table, every nonconstant complete band has full effective dimension. Indeed for a compact simple symmetric pair \(\mathfrak g=\mathfrak h+\mathfrak m\) the tangent representation is irreducible. If \(\mathfrak m_1,\mathfrak m_2\) are nonzero orthogonal invariant complements, then \([\mathfrak m_1,\mathfrak m_2]\subset\mathfrak h\) and its pairing against \(\mathfrak h\) is zero by invariance. The Jacobi identity then makes \(\mathfrak m_1+[\mathfrak m_1,\mathfrak m_1]\) a nonzero proper ideal. Hence a strictly larger stabilizer algebra would be all of \(\mathfrak g\), forcing every observation constant. For the flag the analogous check was made in Section 3. NH now supplies the lower bounds and the envelope necessity in the table.

The arguments also apply to products of the displayed spaces when the complete band sees each factor. The marginal bands at the same cutoff are included, and all coefficient arrays can be concatenated. An unseen factor contributes zero to the effective dimension since its first positive energy already exceeds the cutoff. Compatible finite quotients with unchanged effective dimension also inherit the upper bound by the pullback argument in SF. In each case the nonconstant comparison is exact at the fixed step and spacing. No limiting transition or approximate balance occurs.

These proofs address the price of resolving angular multiplicities in selected families. A group with unrestricted highest weights may have larger tangent codimension already in the first restriction. The order filtration then has growing pieces. No general reversible classification or obstruction to every alternative sparse extension follows from that failure.
