# A fixed stencil bounds the dimension of every uniformly local commutant

27 December 2026. This explains the distinction between the commuting family with variable longer moves in [GU](growth_max_uniform.md) and the mixed-time family on fixed boxes in [GB](growth_max_stencil_box.md). At one step GB gives exact equality. An infinite family commuting on the full lattice with a uniform jump bound and a full-rank common stencil for even one member is impossible.

## 1. Propagation of a zero patch

Let \(P\) be a matrix on \(\mathbb Z^n\) with displacement set contained in a finite set \(S\). Suppose that there exist \(n\) linearly independent displacements \(z_1,\ldots,z_n\) with this property: for each sign and each \(i\), a real linear functional exposes \(\pm z_i\) uniquely in \(S\), and the move \(x\to x\pm z_i\) has a nonzero entry at every \(x\). In particular a reversible chain with a full-rank symmetric finite displacement set present at every site has this property. The vertices of the convex hull span \(\mathbb R^n\) and each is uniquely exposed. Uniform lower bounds on the nonzero entries are unnecessary.

Write \(C_j=\{x:\|x\|_\infty\le j\}\). Let \(\mathcal C_r\) be the real vector space of all real matrices \(B\) supported on displacements in \(C_r\) that commute with \(P\) and are symmetric after conjugation by the square root of the same strictly positive weight \(w\). The last assumption is used only to infer that a zero column gives a zero row. In particular it holds for real linear combinations of reversible transitions on the same probability space.

**Theorem GJ.** Put \(H=\lceil\tfrac12\sum_i\|z_i\|_\infty\rceil\) and \(L=nr+H\). Restriction to the rows in \(C_L\) is injective on \(\mathcal C_r\). Consequently
\[
                    \dim_{\mathbb R}\mathcal C_r
                           \le (2L+1)^n(2r+1)^n.                  \tag{108}
\]
The same statement holds with \(C_L\) translated to any lattice center. No irreducibility, gap or translation invariance of the coefficients is required once the specified exposed moves are available.

**Proof.** Let \(A\) be any set on which the rows of \(B\in\mathcal C_r\) vanish. Suppose \(x+kz_i+C_r\subset A\) for some integer \(k\). We claim the row at \(x\) also vanishes. The case \(k=0\) is immediate. Otherwise put \(z=\operatorname{sgn}(k) z_i\) and \(m=|k|\). Choose \(\ell\) with \(-z\) as its unique minimum on \(S\), and set \(g=B\mathbf1_x\), supported in \(x+C_r\). If \(g\ne0\), take a maximizer \(y\) of \(\ell\) on its support. A term of \((P^m g)(y+m z)\) traces \(m\) steps to a nonzero value of \(g\). Each step can decrease \(\ell\) by at most \(\ell(z)\) because \(-z\) is the unique minimizing move for \(\ell\). To reach the support it must decrease by the maximum at every step, hence must use \(-z\) throughout. The single resulting contribution is a product of nonzero entries times \(g(y)\). It is nonzero. But \(P^m g=B P^m\mathbf1_x\) vanishes at \(y+m z\in A\), a contradiction. Thus the column and then the row at \(x\) are zero.

Starting with \(A=C_L\), the claim gives zero rows on \(C_{L-r}+\mathbb Z z_1\). Iterating gives zero rows on
\[
            C_{L-jr}+\sum_{i=1}^j\mathbb Z z_i
                         \qquad (1\le j\le n).
\]
For the induction step any \(x\) of the displayed form can be moved by a multiple of \(z_j\) to a point with the entire cube of radius \(r\) inside the preceding set. Finally every \(x\in\mathbb Z^n\) is in \(C_H+\sum_i\mathbb Z z_i\): express it in the real basis \(z_i\) and round each coefficient to a nearest integer. This proves injectivity and then (108). \(\square\)

The proof uses only the specified extreme path. If \(S\) is not symmetric, the two-sign exposure hypothesis still lets one choose a functional with \(-z\) as the unique minimum for either sign.

## 2. Consequence for different positive times

**Corollary GJ1.** Let a common reached isometry \(U\) intertwine each \(P_\tau\) with \(e^{-\tau\Delta}\) for a set of distinct positive times \(\mathcal T\), where the continuum reached restriction has infinitely many distinct energies. Suppose the \(P_\tau\) are reversible for one strictly positive measure and have a common finite propagation bound \(r\) in lattice sup-norm. If they all commute with a single \(P\) as in GJ, then
\[
                         |\mathcal T|\le(2L+1)^n(2r+1)^n .
\]
This includes a pairwise commuting family with one member having its entire full-rank finite stencil at every site. The conclusion applies to all the torus character-basis protocols of GA and GB. A jointly propagated Gram construction gives the required common \(U\) when mixed positive-gap words are specified. More generally any infinite-dimensional reached space reducing a compact injective heat operator has the needed infinitely many distinct energies.

**Proof.** For any finite list of distinct times the restricted heat steps are linearly independent. In a relation \(\sum_j c_j e^{-\tau_j\lambda}=0\) on the unbounded sequence of reached energies, multiply by \(e^{\tau_{\min}\lambda}\) and let \(\lambda\) increase to obtain \(c_{\min}=0\). Repeat with the remaining times. Thus every finite subfamily of the \(P_\tau\) is linearly independent on the embedded space and belongs to \(\mathcal C_r\). Apply (108). \(\square\)

In particular the hidden-sector restriction omitted in GB is **impossible** for a nontrivial time interval at uniform finite range, even if one allows extra Euclidean dimensions. This does not affect a single reversible step with arbitrary positive integer waits: its powers can propagate farther with the length of the wait. The commutator of two members of GB vanishes on the embedded continuum sector, as both actions intertwine commuting heat operators. The obstruction concerns the full microscopic operators.

## 3. Pairwise commutation and rational rank of exact times

**Theorem GJ2.** If \(\mathcal A\subset\mathcal C_r\) is a real linear subspace of pairwise commuting operators which are bounded self-adjoint on \(L^2(w)\), then
\[
                       \dim\mathcal A\le (2L+2r+1)^n.              \tag{109}
\]
In particular, for a pairwise commuting family of finite-propagation realizations as in GJ1, **even allowing a different finite range for each individual time**, the rational vector-space dimension of the available times is at most \(n\).

**Proof.** Among vectors \(f\) supported on \(C_L\) choose one maximizing the rank of \(B\mapsto Bf\) on \(\mathcal A\). The rank is an integer bounded by the dimension of functions supported on \(C_{L+r}\), so a maximum exists. If \(0\ne B_0\) lies in the kernel, GJ and weighted symmetry give a vector \(g\) supported on \(C_L\) with \(B_0 g\ne0\). For every \(B\in\mathcal A\), \(B_0 B f= B B_0 f=0\), so the vector \(B_0 g\) is orthogonal to the whole image at \(f\). A basis of that image given by \(B_1 f,\ldots,B_k f\), together with \(B_0 g\), is therefore independent. This remains true if \(B_i f\) for \(1\le i\le k\) are replaced by \(B_i(f+t g)\) for sufficiently small real \(t\), by continuity of a finite Gram determinant. Since \(B_0(f+t g)=tB_0 g\), nonzero small \(t\) increases the rank, a contradiction. Evaluation at this \(f\) is injective, proving (109).

Take \(m\) rationally independent times in the family with maximum individual range \(r_0\). All products of the corresponding transitions with nonnegative total exponent at most \(k\), including the identity, have range at most \(kr_0\), are self-adjoint, and commute pairwise and with the exposed-move operator \(P\). Their restrictions to the common reached subspace are heat steps at distinct times, since the times are rationally independent. The same argument as in GJ1 gives linear independence, including the zero time. Thus
\[
                \binom{k+m}{m}\le
                       \big(2(n+1)kr_0+2H+1\big)^n .
\]
Letting the positive integer \(k\) grow forces \(m\le n\). This uses products on a single fixed system, with no limit defining the comparison. \(\square\)

In particular even a countable rationally independent sequence of times with arbitrary separate propagation bounds cannot share full microscopic commutation in this geometry. The conclusion is an upper bound, with no assertion that \(n\) independent times are attainable for the heat comparison.
