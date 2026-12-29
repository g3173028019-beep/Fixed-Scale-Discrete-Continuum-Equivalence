# Finite-dimensional Euclidean upper bounds for all compact normal homogeneous spaces

27 December 2026. The mechanism uses symmetric powers of fixed fundamental representations as a redundant Hilbert space. In normalized occupation-number coordinates, creation and annihilation involving a fixed number of factors are sparse. A polynomial in a difference of two suitably normalized Casimir operators removes leakage from the highest components. The normalization and difference are both needed to keep the extension bounded.

## 1. The result

Let \(X=G/H\) be a compact normal homogeneous space, with \(G\) compact connected and \(H\) any closed subgroup. Use a complete finite nonconstant heat band at a prescribed positive time and probability volume. Reduce, if necessary, to its separated quotient \(Y=G/J\) as in [NH](duality_max_multiplicities.md), with \(d=\dim Y\). One can take any connected normal homogeneous presentation of this effective space.

Write a finite cover of the acting group as
\[
             \widetilde G=\mathbb T^q\times G_1\times\cdots\times G_b,
\]
where the \(G_j\) are simply connected compact simple groups. Enumerate all fundamental weights of the semisimple part as \(\omega_i\), \(1\le i\le r\), and let \(U_i\) be their complex irreducible representations with dimensions \(m_i\). Define
\[
                      s=q+r+2\sum_{i=1}^r(m_i-1).                  \tag{1}
\]

**Theorem FO.** Every such \(X\), including all exceptional simple types and arbitrary multiplicities, admits a countably atomic reversible realization on a full Euclidean lattice of **finite** dimension. In particular \(a\mathbb Z^{s+1}\) suffices for every \(a>0\) with (1). The jumps have a fixed finite bound, the support can contain all lattice nearest-neighbor pairs, the operator is positive semidefinite, and the entire cutoff and every stationary word with one observed factor at each instant and arbitrary strictly positive integer waits agree exactly. The common-family and growth alternatives in [Theorem SF](duality_max_frame.md) are available. Section 7 gives smaller exponents in many cases.

The lower bound is \(n\ge d+1\) by NH. Formula (1) can be much larger. This theorem supplies a general finite upper bound rather than equality of those numbers for arbitrary \(G/H\). Its input is a normal metric induced by a bi-invariant metric of the compact acting group. No assertion for arbitrary Riemannian metrics is made.

The compact group representation inputs used below are the Peter–Weyl theorem, the highest weight description of irreducibles, and the Casimir eigenvalue formula. See [the Princeton representation notes, Theorems 1.6.9, 4.5.5 and 4.5.8](https://web.math.princeton.edu/~shouwu/publications/Note23.pdf) and [Schlichtkrull, Trapa and Vogan, (2.7)](https://math.mit.edu/~dav/spheres.pdf#page=6). The weight-lattice displacement estimate for tensoring with a fixed representation is derived from the character formula in [Theorem L, Section 2](duality_max_groups.md). The finite cover is the usual compact Lie group decomposition, obtained by multiplying the connected center and the simply connected compact groups of the simple ideals. The multiplication map is onto with discrete compact kernel, hence finite. Pull back the given metric to that cover. The torus and the distinct simple ideals are orthogonal by invariance. The scalar central frequencies are treated separately throughout.

## 2. Occupation coordinates and the top components

For the moment work on the simply connected semisimple part. Identify a dominant weight with its tuple \(a\in\mathbb N_0^r\) of fundamental coefficients, writing \(\lambda(a)=\sum_i a_i\omega_i\). Take unit highest vectors in all \(U_i\). The Hilbert space
\[
                     F_a=\bigotimes_{i=1}^r \operatorname{Sym}^{a_i}U_i
\]
contains the irreducible \(V_a\) of highest weight \(\lambda(a)\) exactly once, as the top component. Indeed the product of the chosen pure powers is the unique line of that weight, is killed by the raising operators and generates this component. All other weights are obtained by subtracting nonnegative integral sums of simple roots. We use the induced inner products on symmetric tensor powers. The unit highest vector in \(V_a\) will be written \(v_a\).

With orthonormal bases on the \(U_i\), use normalized monomials on each symmetric power. A basis vector has occupations \(\alpha_{ij}\ge0\) with \(\sum_{j=1}^{m_i}\alpha_{ij}=a_i\). For \(0\le b_i\le a_i\) the splitting map
\[
                J_{a,b}:F_a\longrightarrow F_{a-b}\otimes F_b
\]
groups the first \(a_i-b_i\) and the final \(b_i\) tensor copies of each color. It is an equivariant isometry with \(J_{a,b}v_a=v_{a-b}\otimes v_b\). For one color the coefficients from occupation \(\alpha\) to occupations \(\alpha-\gamma,\gamma\), \(|\gamma|=b_i\), are
\[
             \left(\frac{\prod_j\binom{\alpha_j}{\gamma_j}}
                              {\binom{a_i}{b_i}}\right)^{1/2}.
\]
These follow by grouping the normalized sums of elementary tensors. For bounded \(b_i\) both numbers of possible output indices and changes of occupations are uniformly bounded. The adjoint has the same displacement control, with one merged occupation per pair.

Fix a finite-dimensional irreducible representation \(U\), viewed as one observed tensor factor. The ordered pair of top labels \(a,a'\) will be relevant only if \(V_{a'}\subset V_a\otimes U\) in type. Its displacement \(e=a'-a\) belongs to a fixed finite list by the tensor displacement estimate. We seek bounded, finite-displacement linear maps \(F_a\to F_{a'}\) that realize a given matrix coefficient of an intertwiner on \(V_a\) and its adjoint on \(V_{a'}\). No preselected orthogonal bases in the \(V_a\)'s have to satisfy a sparsity condition.

## 3. All intertwiners from bounded initial splittings

**Lemma FO1.** For each relevant \(e\), there is a finite list of pairs \(b,b'=b+e\) of nonnegative tuples giving the following result. For every \(a'=a+e\) and every intertwiner \(T:V_a\otimes U\to V_{a'}\) of norm at most one, choose a pair on that list with \(b\le a\) componentwise. There exists an intertwiner \(T_0:V_b\otimes U\to V_{b'}\) of uniformly bounded norm such that, extending \(T_0\) by zero on the other components of \(F_b\otimes U\), the maps
\[
       R_a(u)=J_{a',b'}^*
             (I_{F_{a-b}}\otimes T_0(\,\cdot\,\otimes u))J_{a,b},
                    \qquad u\in U,                                \tag{2}
\]
satisfy
\[
                    P_{a'}R_a(u)|_{V_a}=T(\,\cdot\,\otimes u),
\]
where \(P_{a'}\) is projection onto the top component. Here and below a zero intertwiner may simply be represented by zero.

**Proof.** Let \(E_a=\operatorname{Hom}_{\widetilde G_{\rm ss}}(V_a\otimes U,V_{a'})\). Map \(E_a\) to \(U^*\) by the functional
\[
                        u\mapsto\langle v_{a'},T(v_a\otimes u)\rangle
\]
using the inner product linear in the second variable. This map, denoted \(\sigma_a\), is injective. Indeed a nonzero \(T\) gives a nonzero highest vector \(T^*v_{a'}\) in \(V_a\otimes U\). Group its summands according to the height of the difference between \(\lambda(a)\) and the first-factor weight, where height sums the coefficients in the simple-root basis. If the least height were positive, applying each simple raising operator and taking the part one height lower would use only its first-factor action on that least part. The latter would thus be killed by all the first-factor raising operators. The common kernel in \(V_a\) is exactly its highest line, contradicting positive height. The component of first-factor weight \(\lambda(a)\) is therefore nonzero. This proves injectivity, in particular \(\dim E_a\le\dim U\).

For \(b\le a\) with \(b'=b+e\ge0\), the compression of (2) is an intertwiner and has functional exactly \(\sigma_b(T_0)\), since both highest vectors split with the same \(v_{a-b}\). Hence the finite-dimensional subspaces \(\operatorname{im}\sigma_b\) are increasing under componentwise increase of the label. For each \(j=1,\ldots,\dim U\), consider tuples \(a\) with \(a+e\ge0\) and \(\dim E_a\ge j\). Each such set has finitely many minimal elements. This follows from the elementary well-quasi-order of nonnegative tuples. Every infinite sequence has an infinite coordinatewise nondecreasing subsequence, by successively restricting each coordinate to a constant or strictly increasing subsequence. In particular an infinite antichain of minimal elements is impossible.

Take the union of these finite minimal sets. At any \(a\) with \(\dim E_a=j>0\), a minimal \(b\le a\) for that \(j\) satisfies \(\operatorname{im}\sigma_b=\operatorname{im}\sigma_a\), by inclusion and dimension. Choose \(T_0\) by the inverse of \(\sigma_b\) on that range. The inverse norms are bounded over the fixed finite list, and \(\|\sigma_a(T)\|\le\|T\|\). Injectivity proves the required compression. \(\square\)

The maps in (2) have uniformly bounded norm and finite occupation displacement for \(\|u\|\le1\). They need not preserve the top components before projection. A direct top-component projection could be dense. We next replace that projection by a bounded operation on the maps themselves.

## 4. A uniform gap by ordering the colors

For a pair \(a,a'=a+e\) as above, order the colors \(i_1,\ldots,i_r\) so \(a_{i_1}\le\cdots\le a_{i_r}\). Use that same order on both sides and put \(s_j=1+a_{i_j}\). Because \(e\) is bounded, \(s_j\) is comparable to \(1+a'_{i_j}\), and the sum of the occupations through \(j\) on either side is at most \(C s_j\).

For \(t=a\) or \(a'\), denote by \(\lambda_j(t)=\sum_{l\le j}t_{i_l}\omega_{i_l}\) the highest weight of the first \(j\) colors. Let \(X_j^t(A)\) be the infinitesimal action of a Lie algebra element \(A\) on those colors jointly, summed over them. For a fixed orthonormal basis \(\{A_\alpha\}\) of the semisimple Lie algebra, the positive Casimir on the prefix is
\[
             C_j^t=-\sum_\alpha X_j^t(A_\alpha)^2 .
\]
It has eigenvalue \(c(\nu)=\langle\nu,\nu+2\rho\rangle\) on the summand of highest weight \(\nu\), where \(\rho\) is the positive half sum and the form is that of the fixed invariant metric. These prefix Casimirs commute. Indeed a smaller prefix Casimir commutes with the simultaneous Lie algebra action on any larger prefix. One can equivalently decompose the tensor product successively into irreducibles on these nested prefixes.

Define
\[
                     L_t=\sum_{j=1}^r
                  \frac{c(\lambda_j(t))I-C_j^t}{s_j}.             \tag{3}
\]

**Lemma FO2.** Each \(L_t\) is positive semidefinite with kernel exactly \(V_t\), and every nonzero eigenvalue is at least a common constant \(c_*>0\) independent of \(a,a'\). Its occupation displacement is uniformly bounded. No uniform upper norm for \(L_t\) is claimed.

**Proof.** For a prefix type \(\nu\ne\lambda_j(t)\) the weight loss \(\beta=\lambda_j(t)-\nu\) is a nonzero nonnegative integral sum of simple roots. Since both highest weights are dominant, the scalar loss
\[
        c(\lambda_j(t))-c(\nu)
                      =\langle\lambda_j(t)+\nu+2\rho,\beta\rangle
\]
is strictly positive. Thus every summand in (3) is positive semidefinite and the last one has kernel \(V_t\). The top component lies in the top component of every prefix tensored with the remaining colors, by generation from the tensor of highest vectors, so the joint kernel is as stated.

On a successive sequence of types outside this kernel take the **first** index \(j\) with nonzero loss. Put \(i=i_j\). The preceding prefix is in its top representation. Write the new loss as \(\beta=\sum_l b_l\alpha_l\) in simple roots. We claim \(b_i\ge1\). In \(U_i\) every weight other than the highest differs from the highest by a sum involving \(\alpha_i\). Indeed the simple lowering operators generate the module from its highest vector, and the first nonvanishing lowering on that vector must use its only positive fundamental coordinate. The same statement holds in \(\operatorname{Sym}^{t_i}U_i\), with a one-dimensional highest weight space. If \(b_i=0\), a highest vector of the new type would have to use the highest line of this last color alone. All raising operators kill that line, so its coefficient in the previous top representation would also have to be highest. This would give zero loss, a contradiction.

Consequently the contribution of \(\alpha_i\) alone to the scalar loss is at least \(\|\alpha_i\|^2(t_i+2)/2\), using dominance of \(\nu\) and \(\langle\rho,\alpha_i^\vee\rangle=1\). All other contributions are nonnegative. Dividing by \(s_j\) gives a uniform positive bound, also for \(t=a'\) since the coordinate difference is bounded. This proves the gap by the simultaneous decomposition. An infinitesimal action in occupations moves at most one particle within one color, as it acts by the sum of one-particle actions. Hence every Casimir changes at most two occupations by elementary moves. The stated displacement bound follows. \(\square\)

## 5. A polynomial filter on maps, with norm bounds

Write
\[
             \mathcal L(R)=L_{a'}R-R L_a\qquad (R:F_a\to F_{a'}).
\]
The following step preserves bounded norm despite potentially large upper spectra in (3).

**Lemma FO3.** For (2) with \(\|u\|\le1\), there is a polynomial \(p_{a,a'}\), of uniformly bounded degree and coefficients and with \(p_{a,a'}(0)=1\), such that
\[
                  S_a(u)=p_{a,a'}(\mathcal L)R_a(u)
\]
has uniformly bounded norm and finite occupation displacement. It has **both** exact restrictions
\[
  S_a(u)|_{V_a}=T(\,\cdot\,\otimes u),\qquad
  S_a(u)^*|_{V_{a'}}=T(\,\cdot\,\otimes u)^* .                     \tag{4}
\]

**Proof, finite list of leakage energies.** For each prefix, \(R_a(u)\) belongs to a family of tensor operators of bounded type under the corresponding simultaneous action on input and output. To see this, allow the middle factor \(T_0(\,\cdot\,\otimes u)\) in (2) to be any map \(B:F_b\to F_{b'}\) in the fixed finite-dimensional space \(\operatorname{Hom}(F_b,F_{b'})\). Under the product of independent group actions on the different colors, the splitting is equivariant and the common \(F_{a-b}\) factors cancel. The family transforms just as \(B\) does. Restriction to any diagonal group on a prefix therefore involves a fixed finite list of irreducible types, over the finitely many initial tuples and color orders.

The domain \(V_a\) lies in the top prefix representation of weight \(\lambda_j(a)\) tensored with the remaining factors. Applying the indicated tensor operators, its image can have on prefix \(j\) only highest weights occurring in \(V_{\lambda_j(a)}\) tensored with the fixed types just described. By [the tensor displacement bound in L, Section 2](duality_max_groups.md), there are at most a fixed number of these highest weights, since they lie within bounded lattice distance of \(\lambda_j(a)\). The same holds for the adjoint on \(V_{a'}\). Thus the simultaneous prefix Casimirs on \(R_a(u)V_a\) have at most a fixed number of possible tuples of eigenvalues in their spectral support, and likewise on \(R_a(u)^* V_{a'}\).

Collect every nonzero \(L_{a'}\) eigenvalue on that first spectral support, together with the negatives of the nonzero \(L_a\) eigenvalues on the second. Use the union over the whole finite-dimensional family of middle maps above. This set \(D_{a,a'}\) has uniformly bounded cardinality, and all its numbers have absolute value at least \(c_*\) by FO2. Use
\[
                        p_{a,a'}(x)=
                      \prod_{\xi\in D_{a,a'}}(1-x/\xi).
\]
All coefficients and the degree are uniformly bounded. In the decomposition between the eigenvectors of \(L_a,L_{a'}\), the operation \(\mathcal L\) multiplies a matrix entry by the output eigenvalue minus the input eigenvalue. Thus this polynomial kills precisely the unwanted transitions in the two required restrictions, leaving the top-to-top compression unchanged. This proves (4), and the degree bound gives bounded displacement by FO2 and the splitting formula.

**Proof, uniform norm.** It remains to prove \(\|\mathcal L^j R_a(u)\|\le C_j\) for every fixed \(j\). This does not follow just from the bounded coefficients. For a single color \(i\) and a fixed Lie algebra element \(A\), let \(X_{(i)}^t(A)\) denote its action on that color and set
\[
             \partial_{i,A} R=X_{(i)}^{a'}(A) R-R X_{(i)}^a(A).
\]
All fixed-order iterated derivatives of (2) are bounded uniformly. Indeed the equivariance of the splitting under independent color actions makes each derivative act on the middle finite map alone, with the norm of that map bounded by FO1. The same holds for any finite collection of fixed Lie brackets of the chosen basis elements.

Each \(X_j^t(A)/s_j\) is uniformly bounded because it sums at most \(C s_j\) one-particle actions. All of its fixed-order commutators with the individual \(X_{(i)}^t(B)\) are also uniformly bounded. Such a commutator is zero off the prefix and otherwise is the single-color action of a fixed Lie bracket divided by \(s_j\). In the difference of the two Casimir terms use
\[
  \frac{X_j^{a'}(A)^2 R-R X_j^a(A)^2}{s_j}
     = \frac{X_j^{a'}(A)}{s_j}\,\partial_{j,A}^{\rm pref}R+
             (\partial_{j,A}^{\rm pref}R)\,\frac{X_j^a(A)}{s_j},
   \qquad
       \partial_{j,A}^{\rm pref}=\sum_{l\le j}\partial_{i_l,A}.     \tag{5}
\]
The scalar difference \([c(\lambda_j(a'))-c(\lambda_j(a))]/s_j\) is uniformly bounded as a quadratic difference with uniformly bounded displacement and prefix sizes \(O(s_j)\). By the product rule for the derivatives \(\partial_{i,A}\), (5) shows that \(\mathcal L\) preserves the property of having all fixed-order derivatives uniformly bounded. More quantitatively each order \(b\) after one application is bounded by a constant times the bounds through order \(b+1\) before it. Induction proves the required estimate on all the finitely many powers. This proves FO3. \(\square\)

## 6. Multiplication on all matrix coefficients

For the full covering group use a character index \(k\in\mathbb Z^q\) for the central torus. The complex coefficient space of a representation \((k,a)\) is isometrically represented by \(\overline V_a\otimes V_a\) using normalized entries
\[
             \sqrt{d_a}\,e^{ik\cdot\theta}\langle v,\pi_a(g) w\rangle,
                            \qquad d_a=\dim V_a .
\]
This gives the Peter–Weyl isometry into the redundant Hilbert space
\[
                   \mathcal F=
          \bigoplus_{k\in\mathbb Z^q,\ a\in\mathbb N_0^r}
                          \overline F_a\otimes F_a .
\]
Assign every coordinate there the energy of its physical top component. The torus energy is a positive quadratic form in \(k\), and the semisimple contribution is \(c(\lambda(a))\). Consequently the diagonal heat on \(\mathcal F\) intertwines the actual heat step on the physical subspace.

Consider multiplication by one unnormalized coefficient \(e^{ik_0\cdot\theta}\langle v,\pi_U(g) w\rangle\) of a fixed representation. For a fixed incoming label \((k,a)\) the output torus label must be \(k+k_0\). On the output type \(a'\), let \(T_j:V_a\otimes U\to V_{a'}\) be adjoints of mutually orthogonal isometric copies of \(V_{a'}\) in the tensor product, over all its multiplicities. Decomposing that tensor product shows the multiplication block to be
\[
   \sqrt{d_a/d_{a'}}\ \sum_j
            \overline{T_j(\,\cdot\,\otimes v)}
                  \ \otimes\ T_j(\,\cdot\,\otimes w).               \tag{6}
\]
Indeed products of matrix entries are tensor-product entries, and the orthogonal decomposition has no cross terms between different summands. The ratio is bounded by \(\sqrt{\dim U}\), since \(V_a\) occurs in \(V_{a'}\otimes U^*\) by duality. The number of terms is at most \(\dim U\) by FO1. Both the number of possible output labels per input and the number of possible inputs per output are bounded by the finite list of shifts \(e\).

In (6) use the extensions \(S_a(v),S_a(w)\) of FO3 for each \(T_j\). Their tensor products give a uniformly bounded block extension with finite changes in occupations. By (4) both the physical subspace and its orthogonal complement are invariant under that block operator, in the sense that the physical action and the action of its adjoint are both exact. The bounded numbers of blocks per row and column give a bounded operator on \(\mathcal F\) by the elementary row and column norm estimate. For an observed real function lift it to the covering group and take the finite linear combination of these extensions corresponding to its coefficient expansion. Such an expansion is finite by the discrete heat spectrum. Replacing this operator by the average with its adjoint makes it self-adjoint without changing its physical action, because the two physical restrictions were already adjoints.

The pullback of \(Y\)-functions is an isometry into the covering group and preserves the heat action by normality of the metric. Multiplication by lifted \(Y\)-functions preserves this subspace. Restrict the physical isometry to the real \(L^2(Y)\) and split each ambient complex scalar into real and imaginary parts. The real representation of a Hermitian matrix is real self-adjoint, with each index replaced by at most two, and all identities continue to hold.

The labels consist of the coordinates of \(k\), all \(a_i\), and the first \(m_i-1\) occupations of each of the two symmetric tensors of color \(i\). Taking absolute values of signed coordinates introduces at most a fixed finite multiplicity. These labels have exactly \(s\) entries from (1). Their sup size is comparable to \(\|k\|_\infty+\|a\|_\infty\), so the energy relation (1) of SF follows. All displacements were bounded before taking absolute values. We have obtained the sparse self-adjoint extension with redundant eigenvectors required by SF. The observed image is algebraic by Section 6 of that theorem, since the band is invariant under the transitive compact group. Applying SF proves Theorem FO. \(\square\)

## 7. Dimension savings, including some sharp cases

The following reductions can be used separately or when compatible. They are statements about upper bounds. The measured dimension remains that of the effective quotient.

**A. Torus constraints.** Choose a maximal torus of the identity component of the lifted stabilizer \(J\), of dimension \(h\), and then a maximal torus of the covering group containing it. In the occupation construction take weight bases of the \(U_i\) for this latter torus. Every right coordinate of \(\mathcal F\) is a weight vector of weight
\[
                     \left(k,\sum_{i,j}\alpha_{ij}\chi_{ij}\right),
\]
where \(\chi_{ij}\) are the weights of the fundamental representations and \(\alpha_{ij}\) are the right occupations. Up to negation the sign depends only on the convention for translations. The image of \(L^2(Y)\) lies entirely among the coordinates whose right weights vanish on the chosen stabilizer torus. Indeed the Cartan inclusions intertwine the torus actions. Compress all the extended self-adjoint matrices to this subset of indices. This leaves the required action on the image exactly unchanged, even if the rest of that coordinate subset is not invariant.

Before taking absolute values, these are \(h\) independent integer-linear conditions on the combined labels. The map to the full weight space is onto over the reals, since the torus frequencies are free and one of the weights of each \(U_i\) is \(\omega_i\). In checking linear rank the last right occupancy can be replaced by the total \(a_i\) by an invertible change of variables. The left labels impose no additional linear constraint then. The condition of being zero on an \(h\)-dimensional subtorus has codimension \(h\). Express the resulting lattice in an integer basis and fold signed coordinates by absolute values. A fixed linear coordinate change on the span preserves bounded displacement and the norm comparison. The sparse extension thus has at most
\[
                                 s-h                              \tag{7}
\]
coordinates. This deduction does not require the stabilizer to be abelian.

**B. Replace the symmetric tensor construction on some factors by actual branching bases.** For compact simple factors of type \(A,B,D\), the two-sided matrix coefficient chains in [Theorem L, Section 7](duality_max_groups.md) already give an orthonormal eigenbasis with bounded changes under every fixed finite list of matrix entry multiplications. Thus one can use \(\dim G_j\) coordinates on such a factor instead of its contribution to (1). Tensoring these bases with the symmetric tensor extensions on the remaining factors works in (6), since irreducibles of a product are tensor products and the energy is additive. In estimating label sizes, every intermediate coordinate in a branching chain is \(O(1+\|\lambda\|)\) by interlacing and the fixed finite number of restrictions. Retaining the top row gives the converse norm bound on the label. The torus reduction A can be used on any subtorus whose right action is diagonal on these rows. In particular this holds for an entire maximal torus of a unitary or special unitary factor by the sums of the branching rows, as in [NH3](duality_max_multiplicities.md).

For example, with all simple factors of the acting group of type \(A\), writing \(h=\operatorname{rank}J\) gives
\[
                d+1\le n_{\min}\le \dim G-h+1
                                  = d+\dim J-h+1 .                 \tag{8}
\]
This applies to arbitrary closed \(J\), including nonabelian connected stabilizers. When \(J^\circ\) is abelian the endpoints coincide. With all simple factors of type \(A,B,D\) and \(J\) any finite subgroup, no torus restriction is needed and again \(n_{\min}=d+1\). In particular this covers finite nonabelian right stabilizers without any assumption that their fixed vectors form a subset of a branching basis.

**C. Intermediate subgroups.** More generally suppose \(H_0\subset J\) is a closed subgroup such that \(G/H_0\) admits the dimension-sized labels of D with sizes comparable to the square root of energy, up to additive constants. Take the covering Hilbert space to be \(L^2(G/H_0)\) and the lifted multipliers of \(Y=G/J\). The normalized pullback is isometric, preserves heat and pointwise products, and its complement is reducing under the lifted real multipliers. The sparse extension is immediate from these labels, independently of how densely inclusion of \(Y\) mixes them. Applying SF gives
\[
                  n_{\min}\le\dim(G/H_0)+1
                                =d+\dim J-\dim H_0+1 .             \tag{9}
\]
Here the labels on the covering space need bounded change only under the lifted observed functions. In particular one may use the branching constructions of MH and NH3 on an intermediate subgroup. The equal-dimension case of (9) includes arbitrary finite extensions of those stabilizers, even when \(H_0\) is not normal in \(J\).

The complementary directions in the sparse extensions are auxiliary. Simply using the ambient heat law on all of them could add unobserved low eigenvectors to the measured spectral band. The low-energy compression and positive conditional construction in SF are what prevent that failure.
